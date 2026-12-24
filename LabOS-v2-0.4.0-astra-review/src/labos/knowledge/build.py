"""Deterministic importer of the supplied research corpus; no inference calls."""
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import zipfile
from .taxonomy import ALIASES, FAMILIES, RELATED_TOOLS

RAW = "LabOS_36_raw_structured_tricks_2026-09-02.tsv"
MATRIX = "LabOS_cloning_tricks_capability_matrix_2026-09-02.csv"
AUDIT = "LabOS_36_cloning_practical_reasoning_audit_2026-09-02.md"
PRIMARY = {"scope", "canonical mechanism", "hidden constraints", "route enabling modifications", "hybrid strategies",
           "failure rescue", "failure rescue map", "reagent inventory knowledge", "pre experiment predictors",
           "things an ai might overlook", "contradictory uncertain evidence", "research gaps", "full sources"}
EXCLUDED = {"potential deterministic capabilities software", "exhaustiveness", "bottom line representation for a molecular design ai"}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.casefold()).strip("-")


def norm(text):
    return " ".join(re.findall(r"[a-z0-9]+", text.casefold()))


def digest(data):
    return sha256(data).hexdigest()


def fields(content):
    matches = list(re.finditer(r"^\*\*([^*\n]+):\*\*\s*(.*)", content, re.M))
    result = {}
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(content)
        result[match.group(1).strip()] = content[match.start():end].split("**", 2)[-1].strip()
    return result


def header(line):
    match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
    return (len(match.group(1)), match.group(2)) if match else None


def excerpt(lines, start, end):
    return "\n".join(lines[start - 1:end]).rstrip() + "\n"


def compile_corpus(reports_dir, audit_zip, summary_path, output):
    reports_dir, audit_zip, summary_path, output = map(Path, (reports_dir, audit_zip, summary_path, output))
    if output.exists() and any(output.iterdir()):
        raise ValueError("Output must be an empty directory; build a new version instead of overwriting a corpus")
    files = sorted(reports_dir.glob("method_*_practical_reasoning.md"))
    if len(files) != 36:
        raise ValueError(f"Expected the supplied 36-method corpus, found {len(files)} reports")
    with zipfile.ZipFile(audit_zip) as archive:
        tables = {name: archive.read(name) for name in (RAW, MATRIX, AUDIT)}
    raw_rows = list(csv.DictReader(io.StringIO(tables[RAW].decode()), delimiter="\t"))
    capabilities = list(csv.DictReader(io.StringIO(tables[MATRIX].decode())))
    if len(raw_rows) != 860 or [int(c["id"]) for c in capabilities] != list(range(1, 78)):
        raise ValueError("The provided corpus must have 860 observations and the original 77 capability IDs")
    if len(FAMILIES) != 8 or {c for _, _, ids in FAMILIES for c in ids} != set(range(1, 78)):
        raise ValueError("Engineering cross-reference must retain all original capability IDs")
    source_files = {slug(p.stem.removeprefix("method_").removesuffix("_practical_reasoning")): p for p in files}
    if set(source_files) != set(ALIASES) or {slug(r["method"]) for r in raw_rows} != set(source_files):
        raise ValueError("Report names, corpus observations and method metadata disagree")
    # Validate every observation before writing anything.
    methods, observations = [], []
    report_data = {}
    for mid, p in source_files.items():
        data = p.read_bytes()
        lines = data.decode("utf-8").splitlines()
        rows = sorted([r for r in raw_rows if slug(r["method"]) == mid], key=lambda r: int(r["number"]))
        expected = 20 if mid == "gibson-assembly" else 24
        if [int(r["number"]) for r in rows] != list(range(1, expected + 1)):
            raise ValueError(f"Observation numbering is incomplete for {mid}")
        for r in rows:
            line = int(r["line"])
            if not 1 <= line <= len(lines) or r["trick"] not in lines[line - 1] or not header(lines[line - 1]):
                raise ValueError(f"Source observation does not match TSV index: {mid}:{line}")
        main_headers = [(i + 1, header(line)[1]) for i, line in enumerate(lines)
                        if header(line) and norm(header(line)[1]) in PRIMARY | EXCLUDED | {"structured trick entries"}]
        sections = []
        for i, (start, title) in enumerate(main_headers):
            end = main_headers[i + 1][0] - 1 if i + 1 < len(main_headers) else len(lines)
            # TOPO entries sit under reagent knowledge; keep them in observation units.
            in_section = [int(r["line"]) for r in rows if start < int(r["line"]) <= end]
            if in_section:
                end = min(in_section) - 1
            if norm(title) in PRIMARY:
                sections.append({"title": title, "start_line": start, "end_line": end,
                                 "text": excerpt(lines, start, end)})
        if not {"canonical mechanism", "hidden constraints", "full sources"} <= {norm(s["title"]) for s in sections}:
            raise ValueError(f"Missing essential scientific sections: {mid}")
        report_relative = "reports/" + p.name
        title = lines[0].lstrip("# ").split(" — ")[0]
        title = title.removesuffix(" Practical-Reasoning Report")
        dates = re.search(r"\*\*Research date:\*\*\s*([^\n]+)", data.decode())
        method = {"id": mid, "title": title, "aliases": ALIASES[mid], "report": report_relative,
                  "report_sha256": digest(data), "research_date": dates.group(1).strip() if dates else None,
                  "observation_count": expected, "sections": [{k: v for k, v in s.items() if k != "text"} for s in sections],
                  "skill_file": f"skills/{mid}/SKILL.md"}
        methods.append(method)
        report_data[mid] = data
        method["_skill_content"] = (f"# {title} — scientific reference\n\n"
            "This is imported scientific knowledge, not an executable workflow. The persistent scientist interprets the objective, chooses methods and designs, evaluates exceptions, and reviews evidence. Preserve supplied design values.\n\n"
            f"Source report: `{report_relative}` (SHA256 `{digest(data)}`). Research date: {method['research_date']}.\n"
            f"The {expected} practical observations are retrieved separately with `filters={{\"method_id\":\"{mid}\",\"facet\":\"observation\"}}`.\n"
            "Source grades/confidence and citations are inherited from the provided synthesis; primary documents have not been independently reverified by this import.\n\n" +
            "\n".join(s["text"] for s in sections))
        for i, row in enumerate(rows):
            start = int(row["line"])
            end = int(rows[i + 1]["line"]) - 1 if i + 1 < len(rows) else len(lines)
            level = header(lines[start - 1])[0]
            # End at the first outside heading of equal/higher level.
            for candidate in range(start + 1, end + 1):
                h = header(lines[candidate - 1])
                if h and h[0] <= level:
                    end = candidate - 1
                    break
            text = excerpt(lines, start, end)
            parsed = fields(text)
            if not parsed or not any("source" in key.casefold() for key in parsed):
                raise ValueError(f"Observation has no structured fields/source labels: {mid}:{start}")
            observations.append({"id": f"observation.{mid}.{int(row['number']):02d}", "method_id": mid,
                "number": int(row["number"]), "title": row["trick"], "report": report_relative,
                "report_sha256": digest(data), "start_line": start, "end_line": end,
                "excerpt_sha256": digest(text.encode()), "fields": parsed,
                "search_text": " ".join(parsed.values())})
    # Use only original class names/examples, not obsolete legacy coverage or proposed controllers.
    classes = []
    for row in capabilities:
        cid = int(row["id"])
        classes.append({"id": cid, "title": row["simplified_trick"], "category": row["category"],
            "original_method_examples": row["archive_examples"], "source_row": cid + 1,
            "family_ids": [fid for fid, _, members in FAMILIES if cid in members],
            "related_resource_ids": RELATED_TOOLS[cid],
            "execution_coverage": "Related calculations only; not a complete implementation of this capability",
            "decision_owner": "persistent AI scientist"})
    output.mkdir(parents=True, exist_ok=True)
    (output / "reports").mkdir()
    (output / "tables").mkdir()
    for mid, data in report_data.items():
        (output / "reports" / source_files[mid].name).write_bytes(data)
    for name, data in tables.items():
        (output / "tables" / name).write_bytes(data)
    (output / "tables" / summary_path.name).write_bytes(summary_path.read_bytes())
    for method in methods:
        path = output / method["skill_file"]
        path.parent.mkdir(parents=True)
        content = method.pop("_skill_content")
        path.write_text(content, encoding="utf-8")
        method["skill_sha256"] = digest(content.encode())
    manifest = {"schema_version": 1, "corpus_id": "cloning-research-36-2026-09-02", "methods": methods,
        "observations": observations, "capabilities": classes,
        "families": [{"id": fid, "title": title, "capability_ids": ids,
                      "membership_origin": "v2 editorial engineering cross-reference; not a workflow"} for fid, title, ids in FAMILIES],
        "counts": {"methods": len(methods), "observations": len(observations), "capabilities": len(classes), "families": len(FAMILIES)},
        "tables": [{"file": "tables/" + name, "sha256": digest(data)} for name, data in tables.items()] +
                  [{"file": "tables/" + summary_path.name, "sha256": digest(summary_path.read_bytes())}],
        "input_archive_sha256": digest(audit_zip.read_bytes()),
        "source_status": "Provided research synthesis; citations and grades retained, external source documents not independently verified"}
    (output / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest["counts"]
