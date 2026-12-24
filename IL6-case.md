# How LabOS used the library in an IL6 design

The user requested a zebrafish IL6–P2A–mTurquoise2 overexpression design using restriction cloning. LabOS asked about species and expression context. The user replied “IVT zebrafish”. The session then completed without further user input.

## What the library returned

The model submitted four literal plasmid searches. Each result had no further page. Four returned rows represented **three distinct records**. The historical trace records the query results only. The size of the full library at that date is unknown.

| Search | Matches | Candidate labels |
|---|---:|---|
| il6 | 0 | — |
| mTurquoise | 1 | B |
| pCS2 | 0 | — |
| P2A | 3 | A, B, C |

The model inspected the sequence and feature annotations of **A**, the record whose name indicated the requested P2A–mTurq reporter. B and C were labelled with a different reporter, mScarlet. B also appeared in the mTurquoise search. The library searches multiple metadata fields, so a text match alone does not establish reporter identity. The trace shows no sequence-level comparison of B and C and gives no explicit rejection rationale for each. The model's final evidence review cited recorded availability for A and flagged the need to confirm stock.

The empty il6 result left physical template availability unresolved. LabOS obtained a public sequence reference and kept availability conditional. A public sequence establishes what was modeled. It cannot establish what was in stock.

## What happened after lookup

The trace records reference retrieval, computational checks, workspace writes and simulation. The benchmark report records a reading-frame issue and a predicted primer hairpin in the initial candidate. The model revised the design and repeated checks. The archived verification reports matching FASTA and GenBank outputs, reconstruction of the predicted product, retained reporter identity and agreement with the recorded computational checks. The final answer was accepted. Physical construction and expression were outside the benchmark.

| Measure | Recorded value |
|---|---:|
| Model calls | 12 |
| Executed resources | 19 |
| Schema requests | 3 |
| Clarifications / final submissions | 1 / 1 |
| Specialist skill loads | 0 |
| Failed observations | 0 |
| Input / output tokens | 413,216 / 5,508 |
| Total tokens | 418,724 |
| Reported resumed execution time | 239.76 s |

The duration comes from the runner's resumed_elapsed_seconds field. It excludes any earlier time waiting for clarification. Zero failed observations means the calls returned successfully. The model still identified problems in the candidate. This run illustrates feedback-driven revision. It cannot measure the contribution of the specialist modules because none was loaded.

Evidence sources are the archived result.json, trace.json and benchmark report for il6-source-material-2026-10-06. The companion CSV preserves all 12 model results and 24 observations in order.
