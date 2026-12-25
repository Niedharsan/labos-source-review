# LabOS v2 · Reviewer guide

LabOS interprets an experimental request and decides which of its **47 tools** and **48 specialised scientific skills** to use. It reviews the results of each step and can revise the design or ask the researcher for clarification.

| What LabOS can use | What it provides |
|---|---|
| [47 tools](LabOS-v2-0.4.0-astra-review/tool-catalog.json) | Executable functions that perform calculations, retrieve data or work with files. These include 19 database and retrieval tools. |
| [36 method-specific skills](#36-method-specific-skills) | Structured text documents covering individual cloning methods, design constraints, common failure modes and exceptions. |
| [12 composable scientific skills](#12-composable-scientific-skills) | Shorter text guides that the AI can combine across tasks, covering topics such as molecular evidence, PCR and zebrafish expression. |

## How the AI uses skills

The AI interprets the request first. It can call `list_skills` to see available descriptions and `load_skill` to read a document it chooses. It can also execute tools directly. The knowledge library includes **860 observations** drawn from literature and protocols, indexed separately from the 48 skills.

### Cloning design example

In the [IL6 design](IL6-case.md), LabOS executed tools 19 times and loaded zero specialist skills. The [execution trace](IL6-trace.csv) records its actions. The archived runs reviewed so far leave open whether LabOS independently consulted a specialist skill during a completed cloning design.

[Architecture and installation](LabOS-v2-0.4.0-astra-review/README.md) · [Application source](LabOS-v2-0.4.0-astra-review/src/labos/) · [Tool implementations](LabOS-v2-0.4.0-astra-review/src/labos/toolbox/) · [Prediction models](Prediction-models.md)

## 48 specialised scientific skills

### 36 method-specific skills

- [Annealed-Oligo Insertion](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/annealed-oligo-insertion/SKILL.md)
- [BASIC Assembly](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/basic-assembly/SKILL.md)
- [BioBrick / 3A Assembly](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/biobrick-3a-assembly/SKILL.md)
- [Blunt-End Ligation Cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/blunt-end-ligation/SKILL.md)
- [Bxb1 Serine-Integrase Cloning / Cassette Exchange](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/bxb1-serine-integrase-cassette-exchange/SKILL.md)
- [Circular Polymerase Extension Cloning (CPEC)](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/cpec/SKILL.md)
- [Cre–loxP Recombinase-Mediated Cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/cre-loxp-univector-creator/SKILL.md)
- [CRISPR-Assisted DNA Capture / CATCH](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/crispr-assisted-dna-capture-catch/SKILL.md)
- [De Novo Synthetic Construction](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/de-novo-synthetic-construction/SKILL.md)
- [Enzyme-Free Cloning (EFC) / Staggered-Overhang PCR Cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/enzyme-free-cloning-efc/SKILL.md)
- [FastCloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/fastcloning/SKILL.md)
- [FEN1 / Flap-Endonuclease-Mediated Assembly (SureVector-style)](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/fen1-flap-endonuclease-surevector/SKILL.md)
- [Gateway Recombinational Cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/gateway-cloning/SKILL.md)
- [Gibson Assembly](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/gibson-assembly/SKILL.md)
- [Golden Gate Assembly / Type IIS Cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/golden-gate-assembly/SKILL.md)
- [In-Fusion Cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/in-fusion-cloning/SKILL.md)
- [Direct In-Vivo *E. coli* Assembly](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/in-vivo-e-coli-assembly-iva-aqua/SKILL.md)
- [Ligase Cycling Reaction (LCR)](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/ligase-cycling-reaction-lcr/SKILL.md)
- [MASTER Ligation](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/master-ligation-methylation-assisted-tailorable-ends/SKILL.md)
- [MetClo](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/metclo-methylase-assisted-hierarchical-type-iis/SKILL.md)
- [Nimble Cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/nimble-cloning/SKILL.md)
- [Overlap-Extension PCR / SOE-PCR](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/overlap-extension-pcr-soe-pcr/SKILL.md)
- [Pairwise Selection Assembly (PSA)](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/pairwise-selection-assembly-psa/SKILL.md)
- [PIPE Cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/pipe-cloning-polymerase-incomplete-primer-extension/SKILL.md)
- [Polymerase Cycling Assembly (PCA) / Assembly PCR](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/polymerase-cycling-assembly-pca/SKILL.md)
- [Recombineering (λ Red / RecET)](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/recombineering-lambda-red-recet/SKILL.md)
- [Restriction–Ligation Cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/restriction-ligation-cloning/SKILL.md)
- [RF Cloning / Megaprimer Cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/rf-cloning-megaprimer/SKILL.md)
- [Site-Directed Mutagenesis](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/site-directed-mutagenesis/SKILL.md)
- [SLIC / LIC](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/slic-lic/SKILL.md)
- [SLiCE (Seamless Ligation Cloning Extract)](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/slice-seamless-ligation-cloning-extract/SKILL.md)
- [Conventional TA Cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/ta-cloning-conventional-ligase/SKILL.md)
- [TEDA / T5 Exonuclease-Dependent Assembly](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/teda-t5-exonuclease-dependent-assembly/SKILL.md)
- [TOPO Cloning / TA-TOPO / Blunt-TOPO / Directional TOPO](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/topo-cloning/SKILL.md)
- [USER Cloning / USER Fusion](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/user-cloning-uracil-excision/SKILL.md)
- [Yeast Homologous Recombination / TAR Cloning](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/skills/yeast-homologous-recombination-tar-cloning/SKILL.md)

### 12 composable scientific skills

- [Exact molecular evidence and biological interpretation](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/molecular-core.md)
- [Construct architecture and cloning choices](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/cloning-core.md)
- [Restriction sites, ends and engineered primer tails](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/restriction-cloning.md)
- [Gibson, HiFi and In-Fusion homology geometry](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/seamless-cloning.md)
- [Gateway and MultiSite att-site roles](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/gateway.md)
- [Type IIS restriction/ligation and MoClo parts](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/golden-gate.md)
- [PCR boundaries and complete primer quality](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/pcr.md)
- [CRISPR target context and guide evidence](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/crispr-guide-design.md)
- [Knockout, deletion and transcript escape](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/knockout.md)
- [Insertion architecture, donor and edited allele](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/knockin.md)
- [Zebrafish expression modality and Tol2 boundaries](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/zebrafish-transgenesis.md)
- [In-vitro transcription templates and injected RNA](LabOS-v2-0.4.0-astra-review/src/labos/knowledge/data/composable/ivt.md)

## Benchmark context

The case was recorded on 6 October 2026 using GPT-6.1 Sol on v2 commit `a2f76998991a`. The accompanying 0.4.0 review source incorporates later local edits and the December Astra provider change. The historical case establishes behavior for the recorded configuration. Reproducing it would also require the original inventory, external services and inference access.

The CSV is an event summary derived from trace.json. Each model row gives provider usage and latency. Subsequent rows show the observed actions for that turn. Blank usage cells belong to actions covered by the model row. Inventory labels are consistent within this case. The handoff excludes private record identifiers, raw inventory notes, sequences, generated scripts, account details and private session logs.

[Benchmark scripts](LabOS-v2-0.4.0-astra-review/scripts/)

The historical scripts expect a configured provider and operator-supplied inputs. Phase 4 uses a separate benchmark suite. Run scripts from the application directory. Local experiments can generate private traces.

### Separate benchmark on evidence assessment

The [BioBrick registry assessment](BioBrick-case.md) asked whether standards compliance alone justified trusting a registry entry. The prompt explicitly required reference retrieval. The task involved no construct design or simulation.
