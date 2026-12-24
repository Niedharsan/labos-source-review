# LabOS v2 · Reviewer guide

Open **IL6-case.md** for the design decisions and **IL6-trace.csv** for the event order, tool names and per-turn usage. **Prediction-models.md** describes the separate neural studies. The source directory contains its own README, architecture diagram, setup instructions, tests and tool-catalog.json with schemas.

The case was recorded on 6 October 2026 using GPT-6.1 Sol on v2 commit `a2f76998991a`. The accompanying 0.4.0 review source incorporates later local edits and the December Astra provider change. The historical case establishes behavior for the recorded configuration. Reproducing it would also require the original inventory, external services and inference access.

The CSV is an event summary derived from trace.json. Each model row gives provider usage and latency. Subsequent rows show the observed actions for that turn. Blank usage cells belong to actions covered by the model row. Inventory labels are consistent within this case. The handoff excludes private record identifiers, raw inventory notes, sequences, generated scripts, account details and private session logs.
