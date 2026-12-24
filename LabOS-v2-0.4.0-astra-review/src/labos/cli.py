import argparse
import importlib
import json
from pathlib import Path
from .provider import provider_from_env
from .resources import Catalog, Resource
from .runtime import Scientist
from .store import Store


def load_catalog(path=None, module=None, toolbox=False, workspace=None, image="labos-science:phase2", knowledge=False, knowledge_dirs=()):
    import os
    resources = []
    if path:
        for row in json.loads(Path(path).read_text()):
            if "handler" in row:
                raise ValueError("Catalog JSON cannot supply executable handlers")
            resources.append(Resource(**row))
    if module:
        # Explicit operator-selected trusted code, not model-selected imports.
        resources.extend(importlib.import_module(module).resources())
    if toolbox:
        from .toolbox.registry import resources as science_resources
        from .toolbox.databases import PUBLIC_HOSTS
        extra_hosts = os.environ.get("LABOS_PUBLIC_HOSTS", "").split(",")
        resources.extend(science_resources(workspace, image=image, hosts=PUBLIC_HOSTS | {h.strip() for h in extra_hosts if h.strip()}))
    if knowledge:
        from .knowledge import resources as knowledge_resources
        resources.extend(knowledge_resources(knowledge_dirs))
    elif knowledge_dirs:
        from .knowledge import supplemental_resources
        for directory in knowledge_dirs:
            resources.extend(supplemental_resources(directory))
    return Catalog(resources)


def main():
    parser = argparse.ArgumentParser(description="One persistent LabOS AI scientist")
    parser.add_argument("--db", default=".labos/sessions.sqlite3")
    parser.add_argument("--session", help="Resume an existing scientist UUID")
    parser.add_argument("--message", help="New user message; omit to resume a paused run")
    parser.add_argument("--catalog", help="JSON resource metadata and skill content")
    parser.add_argument("--resource-module", help="Trusted Python module exposing resources()")
    parser.add_argument("--toolbox", action="store_true", help="Enable Phase 2 scientific, retrieval and sandbox resources")
    parser.add_argument("--knowledge", action="store_true", help="Enable the 36-method scientific knowledge corpus")
    parser.add_argument("--knowledge-dir", action="append", default=[], help="Load supplemental scientific SKILL.md files")
    parser.add_argument("--workspace-root", default=".labos/workspaces", help="Parent directory for per-session artifact workspaces")
    parser.add_argument("--sandbox-image", default="labos-science:phase2")
    parser.add_argument("--import-file", action="append", default=[], help="Explicitly copy an input file into this session workspace")
    parser.add_argument("--max-steps", type=int, default=20)
    parser.add_argument("--state", action="store_true", help="Read durable scientist state without inference")
    parser.add_argument("--history", action="store_true", help="Read session history without inference")
    parser.add_argument('--trace',action='store_true',help='Export lossless training trace without inference')
    parser.add_argument('--compact-context',action='store_true',help='Use evidence IDs for large observations; read_evidence restores originals')
    for name,default in [('max-model-calls',100),('max-tool-calls',300),('max-repairs',20),('max-total-tokens',2000000),('max-runtime-seconds',3600)]:
        parser.add_argument('--'+name,type=int,default=default)
    args = parser.parse_args()
    store = Store(args.db)
    if args.trace:
        if not args.session:parser.error('--trace requires --session')
        from .run_policy import trace
        print(json.dumps(trace(store,args.session),indent=2,ensure_ascii=False))
        store.db.close()
        return
    if args.state:
        if not args.session:
            parser.error("--state requires --session")
        from .session_state import snapshot
        print(json.dumps(snapshot(store.events(args.session)),indent=2,ensure_ascii=False))
        store.db.close()
        return
    if args.history:
        if not args.session:
            parser.error("--history requires --session")
        print(json.dumps(store.events(args.session), indent=2, ensure_ascii=False))
        return
    if not args.session and not args.message:
        parser.error("A new session requires --message")
    provider = provider_from_env()
    sid = args.session or store.create(provider.identity)
    if store.identity(sid) != provider.identity:
        raise ValueError("Session model/endpoint identity changed")
    workspace_path = Path(args.workspace_root).expanduser().resolve() / sid
    if args.import_file:
        import hashlib
        import shutil
        from .toolbox.workspace import Workspace
        workspace = Workspace(workspace_path)
        imported = []
        with store.lock(sid):
            for name in args.import_file:
                source = Path(name).expanduser().resolve(strict=True)
                if not source.is_file() or source.stat().st_size > 20_000_000:
                    raise ValueError("Input must be a regular file of at most 20 MB")
                target = workspace.path("inputs/" + source.name)
                target.parent.mkdir(parents=True, exist_ok=True)
                with source.open("rb") as incoming, target.open("xb") as outgoing:
                    shutil.copyfileobj(incoming, outgoing)
                imported.append({"workspace_path": "inputs/" + source.name,
                    "source_path": str(source), "sha256": hashlib.sha256(target.read_bytes()).hexdigest()})
            store.append(sid, "user", {"text": "Operator imported these input files into the scientist workspace: " + json.dumps(imported)})
    from .run_policy import Limits
    scientist = Scientist(store, load_catalog(args.catalog, args.resource_module, args.toolbox,
                                            workspace_path, args.sandbox_image, args.knowledge, args.knowledge_dir), provider,
        limits=Limits(args.max_model_calls,args.max_tool_calls,args.max_repairs,args.max_total_tokens,args.max_runtime_seconds),
        compact_context=args.compact_context)
    print(f"Scientist session: {sid}", flush=True)
    try:
        result = scientist.run(sid, args.message, args.max_steps)
    finally:
        close=getattr(provider,"close",None)
        if close:
            close()
        store.db.close()
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
