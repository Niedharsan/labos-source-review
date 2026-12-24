# LabOS v2 · Reviewer guide

Open **IL6-case.md** for the design decisions and **IL6-trace.csv** for the event order, tool names and per-turn usage. **Prediction-models.md** describes the separate neural studies. The source directory contains its own README, architecture diagram, setup instructions, tests and tool-catalog.json with schemas.

The case was recorded on 6 October 2026 using GPT-6.1 Sol on v2 commit `a2f76998991a`. The accompanying 0.4.0 review source incorporates later local edits and the December Astra provider change. The historical case establishes behavior for the recorded configuration. Reproducing it would also require the original inventory, external services and inference access.

The CSV is an event summary derived from trace.json. Each model row gives provider usage and latency. Subsequent rows show the observed actions for that turn. Blank usage cells belong to actions covered by the model row. Inventory labels are consistent within this case. The handoff excludes private record identifiers, raw inventory notes, sequences, generated scripts, account details and private session logs.

## Source code and specialist knowledge

[Application source](LabOS-v2-0.4.0-astra-review/src/labos/) · [Tool implementations](LabOS-v2-0.4.0-astra-review/src/labos/toolbox/) · [Benchmark scripts](LabOS-v2-0.4.0-astra-review/scripts/)

The runtime loads the following 48 references. The example under `examples/knowledge/new-method` is a template for testing user-supplied skills.

### 36 method references

- [annealed oligo insertion](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/annealed-oligo-insertion/SKILL.md)
- [basic assembly](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/basic-assembly/SKILL.md)
- [biobrick 3a assembly](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/biobrick-3a-assembly/SKILL.md)
- [blunt end ligation](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/blunt-end-ligation/SKILL.md)
- [bxb1 serine integrase cassette exchange](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/bxb1-serine-integrase-cassette-exchange/SKILL.md)
- [cpec](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/cpec/SKILL.md)
- [cre loxp univector creator](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/cre-loxp-univector-creator/SKILL.md)
- [crispr assisted dna capture catch](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/crispr-assisted-dna-capture-catch/SKILL.md)
- [de novo synthetic construction](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/de-novo-synthetic-construction/SKILL.md)
- [enzyme free cloning efc](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/enzyme-free-cloning-efc/SKILL.md)
- [fastcloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/fastcloning/SKILL.md)
- [fen1 flap endonuclease surevector](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/fen1-flap-endonuclease-surevector/SKILL.md)
- [gateway cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/gateway-cloning/SKILL.md)
- [gibson assembly](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/gibson-assembly/SKILL.md)
- [golden gate assembly](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/golden-gate-assembly/SKILL.md)
- [in fusion cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/in-fusion-cloning/SKILL.md)
- [in vivo e coli assembly iva aqua](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/in-vivo-e-coli-assembly-iva-aqua/SKILL.md)
- [ligase cycling reaction lcr](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/ligase-cycling-reaction-lcr/SKILL.md)
- [master ligation methylation assisted tailorable ends](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/master-ligation-methylation-assisted-tailorable-ends/SKILL.md)
- [metclo methylase assisted hierarchical type iis](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/metclo-methylase-assisted-hierarchical-type-iis/SKILL.md)
- [nimble cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/nimble-cloning/SKILL.md)
- [overlap extension pcr soe pcr](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/overlap-extension-pcr-soe-pcr/SKILL.md)
- [pairwise selection assembly psa](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/pairwise-selection-assembly-psa/SKILL.md)
- [pipe cloning polymerase incomplete primer extension](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/pipe-cloning-polymerase-incomplete-primer-extension/SKILL.md)
- [polymerase cycling assembly pca](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/polymerase-cycling-assembly-pca/SKILL.md)
- [recombineering lambda red recet](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/recombineering-lambda-red-recet/SKILL.md)
- [restriction ligation cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/restriction-ligation-cloning/SKILL.md)
- [rf cloning megaprimer](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/rf-cloning-megaprimer/SKILL.md)
- [site directed mutagenesis](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/site-directed-mutagenesis/SKILL.md)
- [slic lic](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/slic-lic/SKILL.md)
- [slice seamless ligation cloning extract](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/slice-seamless-ligation-cloning-extract/SKILL.md)
- [ta cloning conventional ligase](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/ta-cloning-conventional-ligase/SKILL.md)
- [teda t5 exonuclease dependent assembly](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/teda-t5-exonuclease-dependent-assembly/SKILL.md)
- [topo cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/topo-cloning/SKILL.md)
- [user cloning uracil excision](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/user-cloning-uracil-excision/SKILL.md)
- [yeast homologous recombination tar cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/yeast-homologous-recombination-tar-cloning/SKILL.md)

### 12 composable guides

- [cloning core](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/cloning-core.md)
- [crispr guide design](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/crispr-guide-design.md)
- [gateway](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/gateway.md)
- [golden gate](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/golden-gate.md)
- [ivt](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/ivt.md)
- [knockin](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/knockin.md)
- [knockout](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/knockout.md)
- [molecular core](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/molecular-core.md)
- [pcr](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/pcr.md)
- [restriction cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/restriction-cloning.md)
- [seamless cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/seamless-cloning.md)
- [zebrafish transgenesis](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/zebrafish-transgenesis.md)

The historical scripts expect a configured provider and operator-supplied inputs. Phase 4 uses a separate benchmark suite. Run scripts from the application directory. Local experiments can generate private traces.
