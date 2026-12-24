# LabOS v2 · Astra review snapshot

LabOS v2 is a Python CLI and a persistent, model-driven scientific runtime. This review snapshot uses the current v2 working tree based on commit `a2f76998991a91fb076f260291336ade33a421ee` (package version 0.4.0), including its local source edits. It incorporates the GPT-6.3 Astra Hermes provider used in the 20 December 2026 benchmark and the bridge file pinned by that benchmark. The package factory and example configuration select Astra for Hermes; the Chat Completions provider remains configurable.

## Architecture

```mermaid
flowchart TD
    A["User request, imported files, session history"] --> B["Scientist runtime"]
    B --> C["Provider: Hermes bridge or Chat Completions"]
    C --> B
    B --> D["Resource catalog: tool schemas and advisory knowledge"]
    B --> E["Validation and dependency-aware execution"]
    E --> F["Local handlers, configured lookups and Docker runner"]
    F --> G["Observations, errors and provenance"]
    G --> H["Durable SQLite event log"]
    H --> B
    B --> I["Answer, clarification or resumable pause"]
```

- **Interpretation.** `cli.py` opens or resumes a session and passes the request and catalog to `runtime.py`. The model interprets the objective and constraints, can maintain structured working state or an ordered plan, and can request clarification. `task_contract.py`, `task_plan.py` and `session_state.py` define the persisted structures.
- **Selection and execution.** The model sees catalog metadata and can request exact schemas with `describe_tools`. `toolbox/registry.py` connects schemas to handlers, and `resources.py` validates arguments. `execution_round.py` resolves explicit references to stored results and schedules independent calls when allowed by resource metadata. `run_policy.py` applies execution budgets.
- **Feedback.** Structured outputs and errors return as observations with call and evidence identifiers. `store.py` persists the event sequence. The next provider turn uses that evidence to continue, ask for information or submit an answer. Compact context can substitute an evidence ID for a large payload while `read_evidence` retrieves the stored original.
- **Tool organization.** This v2 catalog registers 47 handler-backed resources. The registry classifies 28 as tools and 19 as database resources. Implementation modules contain sequence operations (11), molecular operations (9), public database lookups (8), workspace and container operations (7), inventory (4), molecular corpus access (4), external catalog access (3) and CRISPR coordinate analysis (1). The legacy v1 model-facing catalog had 96 definitions in the inspected working tree. That catalog belongs to the v1 dashboard runtime.
- **Knowledge.** `knowledge/library.py` and `knowledge/composable.py` load 36 method overviews and 12 composable guides. The same catalog exposes 860 source observations, 77 capability references and eight capability-family references, for 993 advisory entries. The model uses `list_skills` and `load_skill` to discover and load guidance. Corpus manifests and source hashes preserve provenance. The bundled reports and tables supply runtime knowledge content.

## Install and verify

Use Python 3.11 or newer. The review verification used Python 3.12. Run from the repository root in a fresh virtual environment.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install '.[science]' pytest
labos --help
labos-knowledge validate
python -m pytest -q
```

For the `run_code` resource, build the image from the repository root with `docker build -t labos-science:phase2 -f sandbox/Dockerfile .`. The image provides the scientific libraries and MAFFT/BLAST. Public lookups use the network through their resource handlers. Configure access only for the services your run needs.

## Configure inference and optional data sources

For Astra, copy `labos.toml.example` to `labos.toml` and set the Hermes executable path. The included bridge starts under Hermes's Python and needs `httpx` available there. It imports the Hermes auxiliary client and runtime-provider resolver. The benchmark used a local Hermes checkout with adapter changes and an authenticated `openai-codex` model entitlement. Reproduction requires a compatible Hermes installation and the reviewer's own authentication. The optional cache protocol also depends on the corresponding Hermes adapter support.

- `LABOS_CONFIG` selects the local TOML file. `LABOS_PROVIDER`, `LABOS_MODEL`, `LABOS_HERMES_CLI_PATH` and `LABOS_HERMES_BRIDGE_PATH` can override inference settings.
- For a compatible Chat Completions endpoint, set `LABOS_PROVIDER=chat-completions`, `LABOS_BASE_URL` and `LABOS_MODEL`. Supply `LABOS_API_KEY` through the environment if the endpoint requires it.
- `LABOS_LIBRARY_DATABASE_URL` supplies the read-only inventory connection. `toolbox/library.py` documents the expected tables and fields. `LABOS_EXTERNAL_PLASMID_CATALOG` and `LABOS_MOLECULAR_LIBRARY` designate independently provisioned local catalogs. Set `plannotate_adapter` in the TOML library section if using that adapter. The shipped code includes these interfaces; inventory rows, corpus databases and adapter installations must be provisioned by the operator.

With a configured provider, a simple CLI invocation is `labos --toolbox --knowledge --message 'Explain what information you would need to assess an unspecified sample.'` Use `--session UUID` to resume and `--history` or `--state` to inspect a session.

## RestrictLM extension

Prediction is a proposed integration. Implement a trusted module with a `resources()` function and load it with `--resource-module`. Model the predictor as a typed callable resource with a versioned input/output contract. Return the model and checkpoint identifiers, prediction, uncertainty, applicable input assumptions and a stable reference to the evaluated input. The existing execution loop can persist these outputs and make them available to subsequent turns. Verify the adapter with synthetic fixtures and compare its predictions with independent checks before making it available for routine use. The snapshot includes the resource interface and execution machinery. A RestrictLM adapter, weights, evaluation data and acceptance criteria remain separate work.

## Attribution and scope

Dependency references and upstream notices are recorded in `THIRD_PARTY_MOLECULAR_BACKENDS.md` and in the corpus bibliography. The inspected v2 checkout supplied no top-level LabOS license. The archived research results, local databases, provider credentials and source Git history are excluded from this review copy.

`tool-catalog.json` records the 47 registered callables and their input schemas. Verification of the review bundle yielded 256 passing tests, 51 passing subtests and three skipped Docker tests. The installed CLI, packaged corpus and a local registered tool also passed smoke checks. Six ancillary test files that depend on the original machine's probe scripts or Hermes internals were left outside the portable suite. Live Astra authentication, private data services and the Docker sandbox require separate setup and verification.
