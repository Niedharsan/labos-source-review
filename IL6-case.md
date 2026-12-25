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

## From the library search to a predicted plasmid

The user specified **restriction cloning** and clarified that the construct was for **in vitro transcription (IVT)**. LabOS selected the recipient plasmid and the restriction enzymes, designed two primers and simulated the assembly. The [execution trace](IL6-trace.csv) shows when it called each tool.

1. **Find the zebrafish il6 sequence.** The plasmid search returned no matches for `il6`. LabOS searched NCBI and retrieved the zebrafish transcript [RefSeq NM_001261449.1](https://www.ncbi.nlm.nih.gov/nuccore/NM_001261449.1). It used the annotated coding sequence as the reference for primer design. Whether the lab had matching zebrafish cDNA or a verified plasmid carrying that sequence remained unknown.
2. **Choose what to replace and what to keep.** Candidate A already contained the SP6 backbone and P2A–mTurquoise2 reporter cassette needed for the requested design. LabOS planned to replace the existing IRF8 coding region with zebrafish il6 while retaining those components.
3. **Select the enzyme pair and design primers.** LabOS examined the restriction maps and selected **AscI and EcoRI** for directional cloning. It generated forward and reverse PCR primers with regions matching the zebrafish il6 template and additional 5′ sequences carrying the restriction sites for digestion. The predicted PCR product included these added sequences.
4. **Check and revise the design.** Simulation revealed a reading-frame error at the junction and a predicted hairpin in the forward primer. LabOS revised the junction and primer design, then repeated the sequence and primer checks.

## What the simulation verified

The predicted PCR product was **727 bp** and the assembled plasmid was **5,582 bp**. Independent computational checks reproduced the predicted PCR product and reconstructed the saved plasmid from the simulated restriction fragments. The FASTA and GenBank files agreed, the reporter sequence was preserved and the combined coding region had a single terminal stop with no internal stops.

LabOS delivered the two primer designs, predicted PCR product and annotated plasmid files. The benchmark ended with an accepted computational design. It recorded no physical amplification, cloning or expression experiment.

## Run metrics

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
