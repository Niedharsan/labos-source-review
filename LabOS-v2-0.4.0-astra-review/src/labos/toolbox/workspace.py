"""An explicitly scoped artifact workspace and restricted Docker code runner."""
from pathlib import Path
import hashlib
import json
import os
import selectors
import subprocess
import time
import uuid
from .validation import integer


class Workspace:
    def __init__(self, root):
        self.root = Path(root).expanduser().resolve()
        self.root.mkdir(parents=True, exist_ok=True)

    def path(self, name):
        if not isinstance(name, str) or not name or Path(name).is_absolute() or ".." in Path(name).parts:
            raise ValueError("Use a relative workspace path without ..")
        path = (self.root / name).resolve()
        if not path.is_relative_to(self.root) or path == self.root:
            raise ValueError("Path escapes workspace")
        return path

    def read(self, path, max_bytes=1_000_000):
        integer(max_bytes, "max_bytes", 1, 20_000_000)
        p = self.path(path)
        if p.stat().st_size > max_bytes:
            raise ValueError("File exceeds requested read budget; no content was silently truncated")
        data = p.read_bytes()
        return {"path": path, "content": data.decode("utf-8"), "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(), "source": f"workspace:{path}"}

    def write(self, path, content, overwrite=False):
        if type(overwrite) is not bool or not isinstance(content, str) or len(content.encode()) > 20_000_000:
            raise ValueError("Invalid write options or content exceeds 20 MB budget")
        p = self.path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        mode = "w" if overwrite else "x"
        with p.open(mode, encoding="utf-8", newline="") as handle:
            handle.write(content)
        return {"path": path, "bytes": len(content.encode()),
                "sha256": hashlib.sha256(content.encode()).hexdigest(), "source": f"workspace:{path}"}

    def write_fasta(self, path, content, overwrite=False):
        # Format validation only; supplied headers, bases, case and line breaks
        # are saved verbatim. No sequence construction or model call occurs.
        if not isinstance(content, str) or not content.startswith('>'):
            raise ValueError('Supply exact FASTA content beginning with a header')
        # Validate in memory without using a model or a temporary file.
        header, bases, count = None, False, 0
        for line in content.splitlines():
            if not line:
                continue
            if line.startswith('>'):
                if header is not None and not bases:
                    raise ValueError('Empty FASTA record')
                if not line[1:].strip():
                    raise ValueError('Empty FASTA header')
                header, bases, count = line[1:], False, count + 1
            else:
                import re
                if header is None or not re.fullmatch(r'[A-Za-z*?.-]+', line):
                    raise ValueError('Invalid FASTA sequence line')
                bases = True
        if not bases:
            raise ValueError('Empty FASTA record')
        return {**self.write(path, content, overwrite), 'format': 'fasta', 'records': count}

    def write_csv(self, path, content, overwrite=False):
        import csv
        import io
        if not isinstance(content, str) or not content:
            raise ValueError('Supply exact CSV content')
        try:
            rows = sum(1 for _ in csv.reader(io.StringIO(content, newline=''), strict=True))
        except csv.Error as exc:
            raise ValueError('Invalid CSV content') from exc
        if not rows:
            raise ValueError('Empty CSV content')
        return {**self.write(path, content, overwrite), 'format': 'csv', 'rows': rows}

    def parse_sequence_file(self, path, format):
        from Bio import SeqIO
        from .sequence import parse_document, serialize_records
        p = self.path(path)
        if p.stat().st_size > 20_000_000:
            raise ValueError("Sequence file exceeds 20 MB input budget")
        data = p.read_bytes()
        if format == "snapgene":
            import io
            records = list(SeqIO.parse(io.BytesIO(data), "snapgene"))
            if not records:
                raise ValueError("No SnapGene records were parsed")
            result = serialize_records(records, hashlib.sha256(data).hexdigest(), format)
        else:
            result = parse_document(data.decode("utf-8"), format)
        return {**result, "source": f"workspace:{path}"}

    def list_files(self):
        return {"files": [{"path": str(p.relative_to(self.root)), "bytes": p.stat().st_size}
                          for p in sorted(self.root.rglob("*")) if p.is_file() and not p.is_symlink()],
                "workspace": str(self.root)}


class DockerRunner:
    def __init__(self, workspace, image="labos-science:phase2"):
        self.workspace = workspace
        self.image = image  # operator-configured, never model-controlled

    def command(self, name, language, code):
        if language not in ("python", "bash"):
            raise ValueError("language must be python or bash")
        if not isinstance(code, str) or not code or len(code.encode()) > 100_000:
            raise ValueError("Provide 1-100,000 bytes of code")
        uid, gid = os.getuid(), os.getgid()
        if uid == 0:
            uid, gid = 1000, 1000
        return ["docker", "run", "--rm", "--pull=never", "--name", name,
            "--network=none", "--read-only", "--cap-drop=ALL", "--security-opt=no-new-privileges",
            "--user", f"{uid}:{gid}", "--memory=512m", "--memory-swap=512m", "--cpus=1",
            "--pids-limit=64", "--ulimit", "fsize=67108864:67108864",
            "--tmpfs", "/tmp:rw,nosuid,noexec,size=64m", "--workdir", "/workspace",
            "--mount", f"type=bind,src={self.workspace.root},dst=/workspace",
            "--env", "HOME=/tmp", "--env", "MPLCONFIGDIR=/tmp/matplotlib",
            "--entrypoint", "python" if language == "python" else "bash",
            self.image, "-c", code]

    def run(self, language, code, timeout_seconds=30, max_output_bytes=100_000):
        integer(timeout_seconds, "timeout_seconds", 1, 120)
        integer(max_output_bytes, "max_output_bytes", 1, 2_000_000)
        name = "labos-run-" + uuid.uuid4().hex
        command = self.command(name, language, code)
        inspection = subprocess.run(["docker", "image", "inspect", "--format", "{{.Id}}", self.image],
                                    capture_output=True, text=True, timeout=15)
        if inspection.returncode != 0:
            raise RuntimeError(f"Sandbox image {self.image} is unavailable; build sandbox/Dockerfile explicitly")
        image_id = inspection.stdout.strip()
        command[command.index(self.image)] = image_id  # pin this execution to inspected image contents
        buffers = {"stdout": bytearray(), "stderr": bytearray()}
        termination = None
        proc = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        selector = selectors.DefaultSelector()
        for stream, label in ((proc.stdout, "stdout"), (proc.stderr, "stderr")):
            os.set_blocking(stream.fileno(), False)
            selector.register(stream, selectors.EVENT_READ, label)
        deadline = time.monotonic() + timeout_seconds
        try:
            while selector.get_map():
                if time.monotonic() > deadline:
                    termination = "timeout"
                    break
                for key, _ in selector.select(timeout=min(0.1, max(0, deadline - time.monotonic()))):
                    chunk = os.read(key.fd, 65536)
                    if not chunk:
                        selector.unregister(key.fileobj)
                        continue
                    used = sum(len(b) for b in buffers.values())
                    remaining = max_output_bytes - used
                    buffers[key.data].extend(chunk[:remaining])
                    if len(chunk) > remaining:
                        termination = "output_budget"
                        break
                if termination:
                    break
            if termination:
                proc.kill()
            proc.wait(timeout=5)
        finally:
            selector.close()
            if proc.poll() is None:
                proc.kill()
                proc.wait()
            proc.stdout.close(); proc.stderr.close()
            # Remove/kill the container even when the Docker CLI was interrupted.
            subprocess.run(["docker", "rm", "-f", name], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=15)
        return {"exit_code": proc.returncode, "termination": termination,
                "stdout": buffers["stdout"].decode("utf-8", errors="replace"),
                "stderr": buffers["stderr"].decode("utf-8", errors="replace"),
                "language": language, "code_sha256": hashlib.sha256(code.encode()).hexdigest(),
                "image": self.image, "image_id": image_id, "workspace": str(self.workspace.root),
                "network": "none", "output_truncated": termination == "output_budget"}
