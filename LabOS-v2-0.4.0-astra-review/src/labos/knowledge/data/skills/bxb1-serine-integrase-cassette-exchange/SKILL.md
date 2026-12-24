# Bxb1 Serine-Integrase Cloning / Cassette Exchange — scientific reference

This is imported scientific knowledge, not an executable workflow. The persistent scientist interprets the objective, chooses methods and designs, evaluates exceptions, and reviews evidence. Preserve supplied design values.

Source report: `reports/method_bxb1-serine-integrase-cassette-exchange_practical_reasoning.md` (SHA256 `689e50526e339bb6f8df3189620cb399ab0551d9c6ce41434c67c1941656e799`). Research date: 2026-09-02.
The 24 practical observations are retrieved separately with `filters={"method_id":"bxb1-serine-integrase-cassette-exchange","facet":"observation"}`.
Source grades/confidence and citations are inherited from the provided synthesis; primary documents have not been independently reverified by this import.

## Scope

This report treats **Bxb1 integrase cloning** as a programmable site-specific transfer framework rather than a single protocol.

Core architectures include:

1. **Single-site integration:** an attP site in one DNA molecule recombines with attB in another, producing attL and attR.
2. **Genomic landing-pad cloning:** one attachment site is installed at a defined genomic locus and a donor plasmid carrying the complementary site delivers a transgene.
3. **Recombinase-mediated cassette exchange (RMCE):** two compatible recombination events replace a resident cassette with a donor cassette.
4. **Orthogonal Bxb1-site systems:** central dinucleotide variants such as GT and GA act as quasi-orthogonal address families, enabling multiple independent Bxb1-mediated integrations in one cell.
5. **Integration plus backbone excision:** one Bxb1 site pair mediates genomic integration while a second orthogonal pair excises unwanted bacterial plasmid sequence.
6. **RDF-controlled excision:** the attL × attR reverse reaction is activated only when the Bxb1 recombination directionality factor gp47 is supplied.

The central practical question is:

> Given a verified payload and a desired genomic/vector context, how can att-site identity, site orientation, landing-pad architecture, donor design, integrase state, and selection logic be manipulated so one-way integration becomes a reusable routing operation rather than a one-off genome-editing event?

## Canonical mechanism

Bxb1 integrase is a large serine recombinase that recognizes short but distinct **attP** and **attB** sites.

- attP and attB synapse.
- Each site is cleaved at a central dinucleotide.
- Strand exchange occurs through the serine-recombinase subunit-rotation mechanism.
- Products are **attL** and **attR**.
- In the absence of the Bxb1 RDF gp47, attL × attR excision is strongly disfavored.
- Addition of gp47 inhibits integration and stimulates the reverse excision reaction.

Primary biochemical work established minimal functional site lengths around **48 bp for attP and 38 bp for attB** and showed that the asymmetric central dinucleotide controls integration polarity.

Unlike Cre/loxP:

- the substrates and products are not the same site;
- attP × attB integration is intrinsically directional;
- the reverse reaction requires an accessory directionality factor.

Unlike Gateway:

- there is no proprietary BP/LR enzyme mixture;
- the core recombinase acts without host-specific accessory factors;
- orthogonal routing can be created by central-dinucleotide variants and/or other serine integrases.

## Hidden constraints

1. **attP and attB are not interchangeable labels.**
2. **The product sites attL and attR are chemically different substrates from attP/attB.**
3. **Without gp47, integration is effectively one-way; with gp47, the reaction logic changes.**
4. **The central dinucleotide is a routing determinant and polarity determinant, not a trivial internal base pair.**
5. **A palindromic or poorly chosen central dinucleotide can weaken orientation control.**
6. **GT and GA variants can function as orthogonal Bxb1 routing channels in mammalian cells, but orthogonality is high rather than absolute.**
7. **Additional central-dinucleotide families are possible, but their cross-reactivity differs and should be experimentally characterized.**
8. **attP is longer than attB and has distinct site-identity determinants.**
9. **Minimal sites are existence proofs, not universal optimal sites for every host/chromatin context.**
10. **The genomic versus donor placement of attP/attB can influence efficiency and off-target profile.**
11. **Recent mammalian data favor installing attP in the genome and using attB on the donor for some modern Bxb1 variants, but many historical systems successfully use the reverse arrangement.**
12. **attB-like pseudosites can exist in mammalian genomes and become off-target substrates.**
13. **Landing-pad chromatin context affects integration efficiency even when the attachment-site sequence is identical.**
14. **Landing-pad copy number matters critically for pooled single-variant assays.**
15. **One landing-pad molecule per cell is a biological requirement when genotype–phenotype linkage depends on one donor per cell.**
16. **Donor delivery can dominate apparent recombinase efficiency.**
17. **Integrase nuclear access can be limiting in mammalian cells.**
18. **NLS engineering can increase stable integration in specific cell systems.**
19. **Codon optimization and integrase-expression format matter in heterologous hosts.**
20. **Very strong or prolonged integrase activity can increase rare off-target integration rather than simply improve the desired reaction.**
21. **Evolved/hyperactive Bxb1 variants change the efficiency/off-target tradeoff and should not inherit wild-type assumptions automatically.**
22. **Large cargos can be integrated because the recombinase acts at the flanking attachment site rather than copying the entire insert, but DNA delivery and plasmid handling become dominant limits.**
23. **The donor bacterial backbone is not automatically excluded from a single-site integration product.**
24. **RMCE or orthogonal-site excision architectures are needed when bacterial backbone must be removed.**
25. **A promoterless donor plus promoter-containing landing pad can make correct integration self-reporting and suppress expression from random episomal donors.**
26. **Positive selection can enrich correct events but cannot prove both integration junctions are intact.**
27. **A fluorescence loss/gain landing pad can separate unrecombined and recombined states but still requires sequence validation.**
28. **Stable transgene expression depends on the genomic locus, promoter, chromatin and cargo—not only the integrase reaction.**
29. **In some mammalian comparisons, other serine integrases outperform Bxb1 at particular loci or cell types.**
30. **A landing-pad system is infrastructure: the cost of installing/validating the site must be amortized across repeated donor integrations.**

## Route-enabling modifications

- Install attP in the landing pad and place attB on the donor when current mammalian off-target/efficiency evidence supports that orientation.
- Reverse the site placement when a legacy system or host has already validated the opposite architecture.
- Use the GT/GA central-dinucleotide pair as two orthogonal Bxb1 address channels.
- Add additional central-dinucleotide variants only after pairwise compatibility testing.
- Avoid palindromic central dinucleotides when deterministic orientation matters.
- Use a promoterless donor so correct integration behind a landing-pad promoter activates expression.
- Build a landing pad with a fluorescent/selection cassette that is switched off or displaced upon integration.
- Validate single-copy landing-pad clones before pooled library experiments.
- Put one orthogonal Bxb1 site pair around unwanted bacterial backbone so the same integrase can integrate cargo and excise backbone.
- Use two heterospecific attachment-site pairs for true cassette exchange when donor backbone exclusion is mandatory.
- Keep gp47 absent for stable one-way integration.
- Add gp47 only when deliberate attL × attR excision is needed.
- Improve nuclear localization of Bxb1 in mammalian cells rather than merely increasing plasmid dose.
- Use evolved/hyperactive Bxb1 variants when delivery and wild-type activity are limiting, but pair them with off-target monitoring.
- Optimize donor delivery before redesigning the att site when integrase-positive cells receive too little donor DNA.
- Choose an accessible genomic landing-pad locus rather than assuming all chromosomal sites behave equally.
- Use single-copy promoter traps for deep mutational scanning and pooled variant libraries.
- Use large-payload donor backbones and low-shear handling when cargo size—not recombination chemistry—is the main burden.
- Preserve a validated landing pad and change only donor architecture for repeated experiments.
- Switch to another serine integrase or homology-based method when Bxb1 performance is locus/host limited.

## Hybrid strategies

### CRISPR/prime editing + Bxb1 landing pad
Use genome editing only to install the short att site; thereafter integrate large payloads by Bxb1 without repeated double-strand-break-dependent insertion.

### Bxb1 + promoter trap
Place a promoter in the landing pad and keep donor cargo promoterless so correct integration activates the transgene and preserves one-copy genotype–phenotype linkage.

### Bxb1 + orthogonal central-dinucleotide sites
Use GT and GA or other validated site variants so one Bxb1 enzyme can independently address multiple landing pads or perform integration plus excision.

### Bxb1 + Flp/Cre cleanup
Install payload by Bxb1, then remove temporary selection or landing-pad helper sequences with a different recombinase.

### Bxb1 + RMCE
Use two attachment-site pairs to replace a resident cassette and reduce donor-backbone retention.

### Bxb1 + pooled variant libraries
Integrate one promoterless library member per landing-pad cell, then phenotype and recover/sequence the integrated variant.

## Failure / rescue

| Observed failure | Likely causes | Distinguishing checks | Rescue |
|---|---|---|---|
| No targeted integration | wrong att pair, low donor delivery, weak integrase expression | plasmid/landing-pad sequence audit; transfection control | correct att pairing; improve delivery/integrase |
| Good transfection, low integration | chromatin context, weak nuclear localization, site orientation | alternate landing-pad clone; NLS/integrase comparison | better locus/clone; NLS or evolved integrase |
| Random stable expression | donor promoter or off-target integration | junction PCR; donor-backbone PCR | promoterless donor; attP-in-genome architecture |
| Multiple donor variants per cell | multicopy landing pad | single-cell dual-donor test; copy-number assay | rederive single-copy clone |
| Integration plus bacterial backbone | single crossover architecture | backbone-specific PCR | RMCE or orthogonal self-excision |
| Wrong orientation | central dinucleotide/palindromy problem | sequence attL/attR | nonpalindromic matched sites |
| Unexpected cross-talk | central-dinucleotide variants not fully orthogonal | all-by-all recombination assay | use stronger validated pair |
| Product excises later | RDF supplied or another directionality system active | gp47 expression audit | remove RDF; use stable attL/attR product |
| Correct junctions but poor expression | locus/promoter/cargo biology | independent expression control | change landing pad/promoter, not integrase |
| Large cargo underperforms | delivery/plasmid topology/shearing | size-matched donor control | improve delivery/handling; split strategy |
| Hyperactive integrase gives off-targets | broadened pseudosite activity | genome-wide/targeted off-target assay | lower activity, switch variant/site orientation |
| RMCE yields intermediates | two recombination events not equally efficient | 5′/3′ junction PCR | selection architecture; single-enzyme orthogonal scheme |

## Reagent / inventory knowledge

- Bxb1 integrase expression plasmids and landing-pad/donor systems are broadly available from Addgene.
- Current 2023–2026 repositories include **GT and GA orthogonal landing pads**, promoterless donor plasmids, hyperactive/evolved Bxb1 expression constructs, and dual-integration systems.
- A landing-pad clone is a high-value reusable reagent; its **copy number, genomic locus, att-site identity, central dinucleotide, promoter state and selection cassette** should be tracked as inventory metadata.
- Donor plasmids should be annotated with **attP versus attB**, central dinucleotide identity, promoter presence/absence, bacterial backbone boundaries, payload size and selection logic.
- Wild-type Bxb1, codon-optimized Bxb1, NLS-modified Bxb1 and evolved variants should be tracked as distinct reagents rather than interchangeable “Bxb1.”
- gp47/RDF is a separate functional reagent that changes reaction directionality.
- Current large-payload and dual-landing-pad systems increasingly deliver Bxb1 as mRNA or optimized transient expression rather than permanent integrase expression, reducing prolonged activity.
- A validated donor backbone can be reused repeatedly if payload cloning is modularized by Gibson, Golden Gate or another conventional method upstream of the Bxb1 site.

## Pre-experiment predictors

1. **Attachment-site identity validator.** Confirm attP versus attB, site length, central dinucleotide and orientation on every landing pad and donor.
2. **Product-site compiler.** Predict exact attL and attR sequences after recombination and verify that no coding/regulatory sequence is unintentionally altered.
3. **Central-dinucleotide compatibility matrix.** For GT, GA and other variants, store matched activity and mismatched cross-talk rather than treating variant names as automatically orthogonal.
4. **Orientation predictor.** Flag palindromic central dinucleotides and any att geometry that can yield orientation ambiguity.
5. **Landing-pad copy-number validator.** Require one genomic copy when one-variant-per-cell logic is assumed.
6. **Landing-pad locus registry.** Track genomic coordinate, local genes, chromatin state, promoter, marker cassette and prior integration performance.
7. **attP-versus-attB genomic-placement comparator.** Model current evidence on desired integration and pseudosite risk for each orientation.
8. **Pseudosite scanner.** Search the host genome for attB-like and attP-like motifs and rank candidate off-targets, particularly for hyperactive integrase variants.
9. **Promoter-trap simulator.** Reconstruct expression before and after integration and check that donor remains silent when episomal.
10. **Reporter-state compiler.** Predict fluorescence/selection state for unrecombined landing pad, correct integration, one-sided intermediate and random donor integration.
11. **Donor-backbone retention model.** Determine which single-site, RMCE or self-excising architectures leave bacterial backbone integrated.
12. **RMCE intermediate enumerator.** Model both one-sided recombination products and the desired two-junction exchange.
13. **RDF-state gate.** Distinguish Bxb1-alone integration from Bxb1+gp47 excision and reject workflows that inadvertently combine both goals.
14. **Nuclear-localization metadata.** Track wild-type, codon-optimized, NLS-fused and evolved Bxb1 as distinct enzyme states.
15. **Delivery bottleneck estimator.** Separate donor uptake, integrase expression and genomic recombination so poor transfection is not mistaken for poor site chemistry.
16. **Large-payload risk model.** Track donor size, repeat burden, plasmid stability, shear risk and delivery efficiency separately from att-site recombination.
17. **Library coverage calculator.** Given donor diversity and integration rate, compute the number of independent recombinants needed for desired representation.
18. **Copy-number and junction QC planner.** For clonal integrations, require both attL/attR junctions plus copy-number/backbone-retention checks.
19. **Chromatin-accessibility predictor.** Incorporate ATAC/ChIP or known safe-harbor activity when selecting a new landing-pad locus.
20. **Integrase-router.** Compare Bxb1, phiC31, phiBT1, Pa01 and other serine integrases according to host/locus-specific evidence rather than a universal ranking.
21. **Payload-cloning decoupler.** Keep donor-backbone/att architecture fixed while choosing the most suitable ordinary cloning method for the payload.
22. **Final construct identity checker.** Include residual attL/attR, selection markers, recombinase scars and cleanup sites in the exact post-integration genomic sequence.

## Things an AI might overlook

- **Bxb1 is directional because the substrates and products are different sites.**
- **attL and attR are not ordinary substrates for Bxb1 integrase alone.**
- **gp47 changes the directionality state of the entire system.**
- **The central dinucleotide determines polarity and can also encode orthogonal channels.**
- **A central-dinucleotide variant should be treated as a functional recombination address, not a synonymous site edit.**
- **Palindromic cores can destroy deterministic orientation.**
- **GT and GA are useful orthogonal channels, but cross-talk is not mathematically zero.**
- **Landing-pad copy number is part of the cloning design in pooled assays.**
- **A promoterless donor can make correct integration self-selecting at the expression level.**
- **A single crossover often integrates bacterial plasmid backbone too.**
- **Orthogonal Bxb1 sites can let one enzyme integrate cargo and excise unwanted backbone.**
- **Dual-site RMCE cleans topology but requires two successful recombination events.**
- **Recent mammalian work suggests genomic attP can reduce off-target risk relative to genomic attB, but established reciprocal systems remain valid.**
- **attB-like pseudosites become more relevant when using hyperactive enzymes.**
- **Donor delivery can be a bigger bottleneck than recombinase chemistry.**
- **Nuclear localization can be a practical integrase-limiting variable.**
- **Chromatin accessibility changes integration efficiency even with identical att sequence.**
- **Large cargo does not necessarily exceed Bxb1's catalytic capacity; delivery and plasmid handling often become limiting first.**
- **Single-clone integration efficiency and pooled-library coverage are different metrics.**
- **Selection-marker survival does not prove conservative recombination at both junctions.**
- **Bxb1 may not be the best integrase at every locus or in every cell type.**
- **A validated landing pad should be treated as reusable laboratory infrastructure, with donor assembly upstream kept modular.**

## Contradictory / uncertain evidence

1. **Genomic attP versus genomic attB:** many classic Bxb1 systems use genomic attB successfully, while recent mammalian PASSIGE work favors genomic attP for efficiency/off-target reasons. This should be modeled as system- and variant-dependent evidence, not a universal inversion of the canonical phage architecture.
2. **Orthogonal central dinucleotides:** GT/GA performs strongly in published mammalian work, but additional cores differ in selectivity and some palindromic variants compromise orientation.
3. **Minimal site length:** 48-bp attP and 38-bp attB are strong mechanistic minima in Bxb1 studies; adding flanking sequence can still matter in chromatinized or vector contexts. Minima should not become mandatory design optima.
4. **Bxb1 specificity:** older literature often describes Bxb1 as extremely specific with few/no mammalian pseudosites; modern high-sensitivity assays detect rare attB-like genomic off-target events, especially with hyperactive variants.
5. **Wild-type versus evolved Bxb1:** improved variants increase desired integration but can alter specificity. They should be treated as distinct reagents rather than upgrades with identical risk.
6. **Bxb1 versus other serine integrases:** 2013 comparative work ranked Bxb1 highest among the tested enzymes in vertebrate cells, while later screens found other integrases such as Pa01 can outperform it in particular landing-pad contexts.
7. **NLS optimization:** a 2024 CHO study found substantial benefit from NLS engineering; the exact best NLS placement is cell-system dependent.
8. **Large-payload capacity:** modern Bxb1 platforms support large cargos, including current tens-of-kb and >100-kb claims in landing-pad literature, but donor delivery and cell survival vary sharply by platform.
9. **RMCE efficiency:** two-site cassette exchange gives cleaner topology but can accumulate one-sided intermediates because two successful recombination events are required.
10. **Single-enzyme orthogonal cleanup:** integration plus backbone excision with GT/GA sites is elegant and experimentally demonstrated, but efficiency of the two operations need not be equal in every donor topology.
11. **Chromatin effects:** correlations with active histone marks are strong in recent targeted-integration datasets but are not deterministic enough to replace empirical landing-pad testing.
12. **Forum/troubleshooting evidence:** specialist discussions mostly repeated delivery, copy-number, reporter and site-orientation concerns; unsupported DNA-dose recipes were not promoted.

## Research gaps

- A comprehensive all-by-all activity matrix for all nonpalindromic Bxb1 central dinucleotide variants in mammalian cells.
- A validated computational score for genomic attB/attP pseudosites.
- Multi-locus matched comparisons of genomic-attP versus genomic-attB landing pads.
- Modern head-to-head comparison of wild-type, NLS-modified, evoBxb1 and eeBxb1 across several cell types.
- Better quantitative large-payload integration curves separating donor delivery from recombinase activity.
- Direct comparisons of single-site integration plus orthogonal self-excision versus dual-site RMCE for donor-backbone removal.
- Long-read structural maps of large Bxb1 integrants and rare aberrant products.
- Standardized copy-number and one-variant-per-cell validation workflows for landing-pad libraries.
- A unified landing-pad design tool combining att topology, promoter trap, marker state and central-dinucleotide orthogonality.
- Better current data on Bxb1 activity in bacteria, yeast, plants and non-mammalian eukaryotes relative to mammalian optimization literature.
- A curated registry of landing-pad loci with measured chromatin state, integration efficiency and long-term expression stability.
- Formal decision models for when a new landing pad is worth installing versus direct CRISPR/HDR integration for one construct.

## Full sources

### Foundational Bxb1 mechanism

1. Ghosh P, Kim AI, Hatfull GF. **The orientation of mycobacteriophage Bxb1 integration is solely dependent on the central dinucleotide of attP and attB.** *Molecular Cell* 12:1101–1111 (2003). PMID: 14636570.
2. Ghosh P, Pannunzio NR, Hatfull GF. **Synapsis in phage Bxb1 integration: selection mechanism for the correct pair of recombination sites.** *Journal of Molecular Biology* 349:331–348 (2005).
3. Ghosh P, Wasil LR, Hatfull GF. **Control of phage Bxb1 excision by a novel recombination directionality factor.** *PLoS Biology* 4:e186 (2006).
4. Singh S, Ghosh P, Hatfull GF. **Attachment Site Selection and Identity in Bxb1 Serine Integrase-Mediated Site-Specific Recombination.** *PLoS Genetics* 9:e1003490 (2013). DOI: 10.1371/journal.pgen.1003490.

### Mammalian / heterologous integration

5. Russell JP et al. **Phage Bxb1 integrase mediates highly efficient site-specific recombination in mammalian cells.** *BioTechniques* 40:460–464 (2006). PMID: 16629393.
6. Nkrumah LJ et al. **Efficient site-specific integration in Plasmodium falciparum chromosomes mediated by mycobacteriophage Bxb1 integrase.** *Nature Methods* 3:615–621 (2006).
7. Keravala A et al. **A diversity of serine phage integrases mediate site-specific recombination in mammalian cells.** *Molecular Genetics and Genomics* 276:135–146 (2006).
8. Xu Z et al. **Accuracy and efficiency define Bxb1 integrase as the best of fifteen candidate serine recombinases for the integration of DNA into the human genome.** *BMC Biotechnology* 13:87 (2013). PMCID: PMC4015280.
9. Matreyek KA, Stephany JJ, Fowler DM. **A platform for functional assessment of large variant libraries in mammalian cells.** *Nucleic Acids Research* 45:e102 (2017).
10. Jones EM et al. **Structural and functional characterization of G protein-coupled receptors with deep mutational scanning.** *eLife* 9:e54895 (2020).
11. Current 2024 protocol: **Multiplex Functional Characterization of Protein Variant Libraries in Mammalian Cells with Single-Copy Genomic Integration and High-Throughput DNA Sequencing.**

### Orthogonal sites / modern landing pads

12. Roelle SM, Kamath ND, Matreyek KA. **Mammalian Genomic Manipulation with Orthogonal Bxb1 DNA Recombinase Sites for the Functional Characterization of Protein Variants.** *ACS Synthetic Biology* 12:3352–3365 (2023). PMCID: PMC10661055.
13. Comparison study identifying the Bxb1-GA target-site variant as a highly efficient orthogonal mammalian system (2019). PMID: 30609349.
14. Chen et al. **Efficient site-specific integration of large genes in mammalian cells via continuously evolved recombinases and prime editing.** *Nature Biomedical Engineering* (2024). PMCID: PMC11754103.
15. Järvinen et al. **Increased stable integration efficiency in CHO cells through enhanced nuclear localization of Bxb1 serine integrase.** (2024). PMCID: PMC11210126.
16. Durrant et al. **Systematic discovery of recombinases for efficient integration of large DNA sequences into the human genome.** (2023). PMCID: PMC10083194.
17. **Optimizing approaches for targeted integration of transgenic cassettes by integrase-mediated cassette exchange in mouse and human stem cells.** (2024/2025). PMCID: PMC11740728.
18. Blanch-Asensio A et al. **STRAIGHT-IN Dual: a platform for dual single-copy integrations of DNA payloads and gene circuits into human induced pluripotent stem cells.** *Nature Biomedical Engineering* (2026).

### Current plasmid / inventory resources

19. Addgene 2023 orthogonal Bxb1 GT/GA landing-pad and donor collection from Roelle et al.
20. Addgene current Bxb1 landing-pad donor plasmids from the Matreyek laboratory.
21. Addgene 2024/2025 evolved/hyperactive Bxb1 expression and donor constructs.
22. Addgene 2026 STRAIGHT-IN Dual Bxb1-GT/GA donor and landing-pad plasmids.

### Reviews / RMCE context

23. **Serine Integrases: Advancing Synthetic Biology.** Review of RMCE, directional integration and heterologous applications.
24. **Recombinase-Mediated Cassette Exchange (RMCE): Traditional Concepts and Current Challenges.** *Journal of Molecular Biology* 407:193–221 (2011).
25. Current large-DNA / landing-pad reviews discussing Bxb1, phiC31 and newer serine integrases.

### Software / deterministic resources

26. SnapGene / Benchling or equivalent exact DNA-topology software.
27. Primer3 / NCBI Primer-BLAST.
28. BLAST+ / genome pseudosite scanning.
29. ddPCR, UDiTaS and long-read integration-analysis workflows.
