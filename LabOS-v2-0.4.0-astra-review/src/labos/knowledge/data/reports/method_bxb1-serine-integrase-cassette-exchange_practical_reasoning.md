# Bxb1 Serine-Integrase Cloning / Cassette Exchange — Practical-Reasoning Research Report

**Methodology:** Bxb1 serine-integrase-mediated site-specific integration, landing-pad cloning, and cassette exchange  
**Research date:** 2026-09-02  
**Research objective:** Expand a molecular-design AI's option space beyond “put attP in one molecule, attB in another, express Bxb1,” emphasizing intrinsic directionality, att-site identity and central dinucleotide routing, landing-pad orientation, single-copy promoter-trap design, donor-backbone exclusion, orthogonal site variants, RDF-controlled excision, host/chromatin context, large-payload delivery, nuclear localization, improved Bxb1 variants, off-target pseudosites, library bottlenecks, and when to switch to another integrase or homology-based route.  
**Sources reviewed for retained synthesis:** 29 distinct retained primary/official/repository/software sources plus specialist troubleshooting searches used only for low-grade hypothesis discovery.  
**Source-class breakdown (retained):** 16 primary/method/mechanistic papers; 5 current Addgene/repository resources; 4 review/protocol resources; 4 software/design/analysis resources.  
**Distinct structured tricks/workarounds:** 24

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

## Structured trick entries

### 1. Prefer a genomic attP landing pad with an attB donor when modern mammalian off-target data support it

**Problem:** A new mammalian landing pad can be designed either with attP or attB in the genome.  
**Maneuver:** Install attP in the genome and carry attB on the donor when using modern Bxb1 landing-pad systems where this orientation has been validated.  
**Why it works:** Recent data found lower off-target integration and often higher desired integration when attP—not attB—was installed genomically, likely because attB-like pseudosites are more common.  
**Prerequisites:** The system is being built de novo and current Bxb1 variants/donor designs are compatible.  
**Useful when:** New mammalian landing-pad platforms, prime-editing-assisted site installation.  
**Avoid when:** A legacy platform already has a validated genomic attB site or another host behaves differently.  
**Sequence changes:** Leaves attL/attR products after integration; no change to payload sequence.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** attP landing pad, attB donor, Bxb1 integrase.  
**Pre-experiment checks:** Genomic site orientation, donor att identity, off-target risk, host/locus.  
**Validation needed:** Sequence both integration junctions and assay off-targets when high-activity variants are used.  
**Limitations:** This is context-dependent evidence, not a universal biochemical preference.  
**Evidence grade:** A  
**Evidence summary:** Recent PASSIGE/evolved-Bxb1 work reported minimal off-target integration when attP was installed in the genome and detectable attB-like genomic off-targets when attB was genomic.  
**Sources:** Chen et al. 2024 Nature Biomedical Engineering; Singh et al. 2013.  
**Confidence:** High  
**AI decision insight:** If building a new mammalian landing pad, an AI should compare genomic-attP versus genomic-attB using current locus-specific evidence rather than inheriting a historical orientation by habit.  

### 2. Preserve the reciprocal architecture when a legacy genomic attB system is already validated

**Problem:** A lab has a well-characterized genomic attB landing pad and considers rebuilding it only because newer studies often favor genomic attP.  
**Maneuver:** Keep the validated attB landing pad and use attP donor plasmids unless actual efficiency/off-target data justify re-engineering the cell line.  
**Why it works:** Bxb1 recombination is biochemically compatible in either substrate placement; many historical systems successfully used chromosomal attB with donor attP.  
**Prerequisites:** The landing pad is single copy, sequence-verified and performs adequately.  
**Useful when:** Established Plasmodium, mammalian, microbial or industrial cell platforms.  
**Avoid when:** Off-target activity, integration efficiency or donor design is demonstrably unacceptable.  
**Sequence changes:** No payload-sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Existing landing-pad cells and attP donor.  
**Pre-experiment checks:** Historical integration performance, off-target evidence, selection architecture.  
**Validation needed:** Junction sequencing and locus-specific validation.  
**Limitations:** Modern attP-in-genome advantages do not erase the value of proven infrastructure.  
**Evidence grade:** A  
**Evidence summary:** Early Bxb1 systems, including Plasmodium integration and many mammalian platforms, used genomic attB successfully.  
**Sources:** Nkrumah et al. 2006; Russell et al. 2006.  
**Confidence:** High  
**AI decision insight:** If an existing attB landing pad already works reliably, an AI should require concrete benefit before rebuilding the infrastructure in the opposite orientation.  

### 3. Use the GT and GA central-dinucleotide variants as separate Bxb1 address channels

**Problem:** Two independent payloads or operations must occur in the same cell using one integrase enzyme.  
**Maneuver:** Assign one landing pad/donor pair the canonical GT central dinucleotide and the second pair the validated GA variant.  
**Why it works:** Matched central dinucleotides recombine far more efficiently than mismatched pairs, creating orthogonal routing channels with the same Bxb1 protein.  
**Prerequisites:** Both site pairs are constructed with matched attP/attB variants.  
**Useful when:** Dual landing pads, integration plus cleanup, paired library/biosensor experiments.  
**Avoid when:** Cross-talk tolerance is extremely low and the chosen host has not been validated.  
**Sequence changes:** Changes only attachment-site sequences; payloads can remain unchanged.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** GT and GA att-site plasmids plus one Bxb1 integrase.  
**Pre-experiment checks:** Pairwise site compatibility and orientation.  
**Validation needed:** Sequence attL/attR products and measure cross-talk experimentally.  
**Limitations:** Orthogonality is high, not absolute.  
**Evidence grade:** A  
**Evidence summary:** 2023 ACS Synthetic Biology work showed GT/GA matched recombination greatly exceeded mismatched recombination and enabled dual landing pads and self-excising donor designs.  
**Sources:** Roelle et al. 2023.  
**Confidence:** High  
**AI decision insight:** If two Bxb1-mediated operations must coexist, an AI should consider validated central-dinucleotide orthogonality before adding a second recombinase.  

### 4. Avoid palindromic central dinucleotides when deterministic orientation matters

**Problem:** A central-dinucleotide variant is selected solely for orthogonality and later produces mixed orientation products.  
**Maneuver:** Prefer a nonpalindromic matched central dinucleotide whose strand-exchange polarity remains encoded.  
**Why it works:** The asymmetric central dinucleotide is the sole determinant of integration polarity in Bxb1; palindromic choices can remove that directional cue.  
**Prerequisites:** Alternative nonpalindromic variants are compatible with the multiplex design.  
**Useful when:** Multi-site integration, synthetic circuits, dual landing pads.  
**Avoid when:** Orientation is biologically irrelevant.  
**Sequence changes:** Changes only the att-site core sequence.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Redesigned attP/attB variants.  
**Pre-experiment checks:** Central dinucleotide, predicted product orientation, pairwise cross-talk.  
**Validation needed:** Sequence both junctions and orientation.  
**Limitations:** Not every nonpalindromic dinucleotide has equally strong activity or orthogonality.  
**Evidence grade:** A  
**Evidence summary:** Primary Bxb1 work established central-dinucleotide control of polarity; later orthogonal-site work observed problematic mixed orientation for palindromic variants.  
**Sources:** Ghosh et al. 2003; Roelle et al. 2023.  
**Confidence:** High  
**AI decision insight:** If orientation must be deterministic, an AI should reject palindromic Bxb1 cores even when they appear orthogonal by sequence.  

### 5. Expand to additional central-dinucleotide channels only after all-by-all testing

**Problem:** More than two independent Bxb1 addresses are desired.  
**Maneuver:** Screen candidate central-dinucleotide variants in an all-by-all matrix rather than assuming every altered core is orthogonal.  
**Why it works:** Central-dinucleotide complementarity strongly constrains recombination, but mismatch leakage and activity differ among variants.  
**Prerequisites:** The application can empirically characterize the candidate site set.  
**Useful when:** Complex synthetic memory, multi-locus integration, multiplex cell engineering.  
**Avoid when:** A two-channel GT/GA system already meets the need.  
**Sequence changes:** Changes att-site sequence only.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Panel of attP/attB core variants and quantitative recombination assay.  
**Pre-experiment checks:** Matched activity, mismatched activity, orientation, host context.  
**Validation needed:** Sequence junction products and quantify cross-reactivity.  
**Limitations:** Published orthogonality varies by variant and assay.  
**Evidence grade:** A  
**Evidence summary:** Roelle et al. and later 2026 synthetic-circuit work demonstrated multiple central-dinucleotide variants but also showed unequal selectivity.  
**Sources:** Roelle et al. 2023; 2026 Nature synthetic circuits study.  
**Confidence:** High  
**AI decision insight:** If an AI wants more than two Bxb1 addresses, it should demand an empirical compatibility matrix rather than extrapolate orthogonality from sequence difference alone.  

### 6. Use a promoterless donor as a molecular gate for correct landing-pad integration

**Problem:** Transient donor plasmid expression or random integration obscures identification of correctly targeted cells.  
**Maneuver:** Keep the donor transgene promoterless and place the promoter upstream of the genomic landing-pad att site so only correct integration creates a functional expression cassette.  
**Why it works:** Correct Bxb1 integration physically places the donor behind the landing-pad promoter; episomal donor and many random integrations remain transcriptionally silent.  
**Prerequisites:** The payload can function under the landing-pad promoter.  
**Useful when:** Pooled variant libraries, MAVE/deep mutational scanning, clean stable-expression assays.  
**Avoid when:** The donor requires an autonomous promoter or the landing-pad promoter is unsuitable.  
**Sequence changes:** Payload sequence may remain unchanged; promoter ownership moves to the landing pad.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Promoter-containing landing pad and promoterless att donor.  
**Pre-experiment checks:** Promoter orientation, att junction, start/UTR context.  
**Validation needed:** Junction sequencing and expression-state validation.  
**Limitations:** Random genomic events near endogenous promoters can still occur rarely.  
**Evidence grade:** A  
**Evidence summary:** Matreyek-style Bxb1 landing pads use promoterless donor plasmids to enforce one integrated variant per cell and reduce background expression.  
**Sources:** Matreyek et al. 2017; current 2024 protocol.  
**Confidence:** High  
**AI decision insight:** If correct integration should be self-reporting, an AI should consider making donor expression dependent on the landing-pad promoter.  

### 7. Couple integration to loss and gain of orthogonal reporters

**Problem:** Selection enriches recombinants but gives limited information about unrecombined landing-pad state or mixed populations.  
**Maneuver:** Design the landing pad so integration turns off one marker and activates another marker carried by or coupled to the donor.  
**Why it works:** Two-state fluorescence or selection distinguishes unrecombined cells from correct recombinants and supports sorting without relying on colony formation.  
**Prerequisites:** The markers are compatible with host physiology and assay throughput.  
**Useful when:** Mammalian landing-pad libraries and clonal line generation.  
**Avoid when:** Marker burden materially alters the biology or final cells must be marker-free.  
**Sequence changes:** Adds transient or permanent reporter/selection sequences.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Landing-pad reporter cassette, donor marker and sorting/selection capability.  
**Pre-experiment checks:** Reporter orientation, promoter trap, expected post-recombination product.  
**Validation needed:** Junction PCR plus reporter-state validation.  
**Limitations:** Reporter state alone does not prove both recombination junctions are perfect.  
**Evidence grade:** A  
**Evidence summary:** Matreyek landing-pad systems and newer orthogonal Bxb1 platforms use marker loss/gain to recover correctly recombined populations.  
**Sources:** Matreyek et al. 2017; Roelle et al. 2023.  
**Confidence:** High  
**AI decision insight:** If recovery of correctly recombined cells is limiting, an AI should make the landing-pad state observable rather than increase integrase alone.  

### 8. Validate single-copy landing pads before using pooled libraries

**Problem:** A landing-pad line is assumed to integrate one library member per cell, but multiple genomic copies would break genotype–phenotype linkage.  
**Maneuver:** Perform copy-number and dual-donor validation before running the pooled experiment; rederive a clonal single-copy line if necessary.  
**Why it works:** A single recombination site limits each cell to one stably integrated donor, whereas multicopy landing pads can accept multiple variants.  
**Prerequisites:** The application requires one genotype per cell.  
**Useful when:** Deep mutational scanning, pooled reporters, protein-variant screens.  
**Avoid when:** Multiple integrated payloads are intentionally desired.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Clonal landing-pad line, copy-number assay, dual-color donor control.  
**Pre-experiment checks:** Landing-pad copy number and locus identity.  
**Validation needed:** ddPCR/qPCR or genomic sequencing plus dual-donor recombination assay.  
**Limitations:** Single-copy validation adds upfront cell-line work but prevents systematic library misassignment.  
**Evidence grade:** A  
**Evidence summary:** Matreyek and GPCR DMS platforms explicitly validated single-copy landing pads because one-variant-per-cell linkage was essential.  
**Sources:** Matreyek et al. 2017; Jones et al. 2020.  
**Confidence:** High  
**AI decision insight:** If pooled phenotyping assumes one donor per cell, an AI should treat landing-pad copy number as a hard pre-experiment requirement.  

### 9. Use one orthogonal Bxb1 pair to excise unwanted bacterial donor backbone after integration

**Problem:** Single-site integration brings bacterial plasmid backbone into the genome together with the desired payload.  
**Maneuver:** Flank the unwanted backbone with a second orthogonal attP/attB pair so the same Bxb1 integrase mediates donor integration through one site family and intramolecular excision through the other.  
**Why it works:** Central-dinucleotide orthogonality lets one enzyme perform two logically distinct recombination operations without requiring a second recombinase.  
**Prerequisites:** The two site families have validated low cross-talk and excision geometry is correctly oriented.  
**Useful when:** Mammalian transgenesis where bacterial backbone should not remain integrated.  
**Avoid when:** The added att sites or excision intermediate complicate the payload more than RMCE or minicircle donors.  
**Sequence changes:** Removes bacterial backbone and leaves the designed att product site(s).  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Dual-site donor and Bxb1 integrase.  
**Pre-experiment checks:** Site identities, orientations, backbone boundaries, all possible products.  
**Validation needed:** PCR for payload junctions and absence of bacterial backbone.  
**Limitations:** Excision and integration need not occur with identical efficiencies.  
**Evidence grade:** A  
**Evidence summary:** Roelle et al. used GT sites for landing-pad integration and an orthogonal GA pair to excise undesired bacterial sequences with the same Bxb1 enzyme.  
**Sources:** Roelle et al. 2023.  
**Confidence:** High  
**AI decision insight:** If bacterial backbone retention is the main drawback of single-site Bxb1 integration, an AI should consider an orthogonal self-excision architecture.  

### 10. Use two-site cassette exchange when donor-backbone exclusion must be intrinsic

**Problem:** A single crossover integrates the entire donor molecule but only the internal cassette should replace a resident landing-pad cassette.  
**Maneuver:** Flank the resident and donor cassettes with two compatible noncross-reacting serine-integrase sites so two recombination events exchange the cassette and exclude donor backbone.  
**Why it works:** Dual recombination can replace only the sequence between the sites, producing predictable junctions at both ends.  
**Prerequisites:** The landing pad and donor are pre-engineered with the matching two-site architecture.  
**Useful when:** Stable cell-line engineering and clean cassette replacement.  
**Avoid when:** Only a single pre-existing landing-pad site is available.  
**Sequence changes:** Replaces the resident cassette; donor backbone is excluded.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** RMCE-compatible landing pad and donor, integrase(s), selection.  
**Pre-experiment checks:** Both site identities/order/orientation and intermediate products.  
**Validation needed:** 5′ and 3′ junction PCR plus backbone-exclusion assay.  
**Limitations:** Two required recombination events reduce yield and can generate one-sided intermediates.  
**Evidence grade:** A  
**Evidence summary:** Serine-integrase RMCE has been demonstrated broadly, and recent stem-cell work confirms accurate two-junction Bxb1 cassette exchange.  
**Sources:** Serine integrase review 2018; 2024 RMCE optimization study.  
**Confidence:** High  
**AI decision insight:** If donor backbone must be excluded by topology rather than post hoc cleanup, an AI should compare dual-site RMCE with single-site integration.  

### 11. Avoid dual-integrase DICE when one-enzyme orthogonal Bxb1 architecture can achieve the same routing

**Problem:** A cassette-exchange design requires Bxb1 plus a less efficient second integrase and accumulates one-sided intermediates.  
**Maneuver:** Replace the second recombinase channel with an orthogonal Bxb1 central-dinucleotide site where experimentally validated.  
**Why it works:** Using one enzyme removes the requirement that two different recombinases be expressed and active in the same cell while retaining distinguishable site channels.  
**Prerequisites:** Orthogonal Bxb1 sites can encode both boundaries or one integration plus one excision event.  
**Useful when:** Landing-pad systems that can be redesigned from scratch.  
**Avoid when:** A proven two-integrase RMCE system already gives adequate yield and specificity.  
**Sequence changes:** Changes attachment-site grammar, not the payload.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Orthogonal Bxb1 site pairs.  
**Pre-experiment checks:** Cross-talk matrix, intermediate topologies, site orientation.  
**Validation needed:** Sequence both final boundaries and test residual intermediates.  
**Limitations:** One-enzyme designs can still require two independent recombination events.  
**Evidence grade:** A/E  
**Evidence summary:** Roelle et al. explicitly motivated orthogonal Bxb1 designs partly by limitations of DICE requiring Bxb1 plus PhiC31.  
**Sources:** Roelle et al. 2023.  
**Confidence:** High  
**AI decision insight:** If a dual-integrase architecture is bottlenecked by the weaker recombinase, an AI should consider replacing site diversity with orthogonal sites for one enzyme.  

### 12. Keep gp47 absent when stable one-way integration is the goal

**Problem:** A completed attP × attB integration must remain stable, but accessory directionality factor is being coexpressed or retained unnecessarily.  
**Maneuver:** Express Bxb1 integrase alone and exclude gp47/RDF from the stable integration workflow.  
**Why it works:** Integrase alone strongly favors attP × attB and does not efficiently recombine the resulting attL × attR pair.  
**Prerequisites:** Stable integrated product is desired.  
**Useful when:** Landing-pad cloning and permanent cassette insertion.  
**Avoid when:** Intentional excision or reversible switching is required.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Bxb1 integrase without RDF.  
**Pre-experiment checks:** Expression-vector contents, persistent helper genes.  
**Validation needed:** Long-term junction stability.  
**Limitations:** Residual rare genomic rearrangements are still possible through other mechanisms.  
**Evidence grade:** A  
**Evidence summary:** Primary Bxb1 directionality studies established that attL × attR excision requires gp47.  
**Sources:** Ghosh et al. 2006; Singh et al. 2013.  
**Confidence:** High  
**AI decision insight:** If a Bxb1 integration should be permanent, an AI should treat RDF absence as part of the design rather than an incidental omission.  

### 13. Add gp47 only when deliberate attL × attR excision is the desired operation

**Problem:** A stable Bxb1 integration must later be removed or reversed.  
**Maneuver:** Transiently supply Bxb1 integrase together with gp47/RDF to promote attL × attR recombination back to attP and attB.  
**Why it works:** gp47 changes integrase synaptic specificity, suppressing integration and activating excision.  
**Prerequisites:** Both attL and attR remain intact and correctly oriented.  
**Useful when:** Reversible switches, cassette removal, restoration of pre-integration architecture.  
**Avoid when:** The integrated cassette has been modified so one product site is missing or excision would recreate an undesirable donor topology.  
**Sequence changes:** Restores attP and attB and excises the intervening DNA according to site geometry.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Bxb1 integrase plus gp47.  
**Pre-experiment checks:** attL/R identity, orientation and expected excision product.  
**Validation needed:** PCR/sequence both restored junctions.  
**Limitations:** RDF-mediated excision is a different reaction state; persistent gp47 can oppose new integration.  
**Evidence grade:** A  
**Evidence summary:** gp47 was identified as the Bxb1 recombination directionality factor that switches the system from integration toward excision.  
**Sources:** Ghosh et al. 2006.  
**Confidence:** High  
**AI decision insight:** If a previously integrated Bxb1 cassette must be removed, an AI should invoke the RDF-controlled reverse reaction rather than redesigning the sites as Cre-lox.  

### 14. Improve nuclear localization before simply increasing Bxb1 expression in mammalian cells

**Problem:** Transfection is efficient but stable integration remains low, especially in a mammalian library workflow.  
**Maneuver:** Use a validated NLS-fused Bxb1 construct or otherwise improve nuclear delivery of the enzyme before increasing DNA dose indiscriminately.  
**Why it works:** Bxb1 must access chromosomal landing-pad DNA; nuclear localization can therefore limit the fraction of enzyme that reaches substrate.  
**Prerequisites:** A mammalian system is used and NLS-modified Bxb1 has been validated in a comparable cell type.  
**Useful when:** CHO/mammalian display, low-integration landing-pad systems.  
**Avoid when:** Integration is limited by donor delivery or poor chromatin accessibility rather than enzyme localization.  
**Sequence changes:** No payload-sequence change; integrase protein is modified.  
**Primer/PCR modification:** No  
**Required materials/inventory:** NLS-modified Bxb1 expression construct.  
**Pre-experiment checks:** Cell type, nuclear localization, integrase expression and toxicity.  
**Validation needed:** Compare matched WT/NLS Bxb1 integration and off-target profile.  
**Limitations:** NLS benefit is cell/system dependent.  
**Evidence grade:** A  
**Evidence summary:** A 2024 CHO study showed that optimized NLS fusion significantly enhanced stable Bxb1-mediated integration.  
**Sources:** Järvinen et al. 2024.  
**Confidence:** High  
**AI decision insight:** If Bxb1 is expressed but chromosomal recombination remains weak, an AI should test nuclear access before escalating integrase expression.  

### 15. Use evolved or hyperactive Bxb1 variants when enzyme activity—not donor delivery—is limiting

**Problem:** Wild-type Bxb1 gives low desired integration despite adequate donor delivery and a validated landing pad.  
**Maneuver:** Use a validated evolved/hyperactive Bxb1 variant and retune expression/delivery rather than redesigning the payload.  
**Why it works:** Engineered variants can increase recombination activity at the same att sites.  
**Prerequisites:** The variant has been characterized in the relevant host/site architecture.  
**Useful when:** Low-efficiency mammalian genome integration and large-payload workflows.  
**Avoid when:** Off-target risk is unacceptable or the integration is already delivery-limited.  
**Sequence changes:** No payload-sequence change; enzyme sequence changes.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Validated evoBxb1/eeBxb1 or other characterized variant.  
**Pre-experiment checks:** Desired-site activity, off-target pseudosites, genomic-att orientation.  
**Validation needed:** Target-junction and off-target assays.  
**Limitations:** More activity can broaden off-target integration at attB-like pseudosites.  
**Evidence grade:** A  
**Evidence summary:** Recent directed-evolution/engineering studies produced substantially more active Bxb1 variants and documented variant-specific off-target behavior.  
**Sources:** Chen et al. 2024; Addgene evolved-Bxb1 collection.  
**Confidence:** High  
**AI decision insight:** If donor delivery is adequate but wild-type Bxb1 remains the bottleneck, an AI should compare characterized hyperactive variants with an explicit off-target plan.  

### 16. Diagnose donor delivery before changing the att site or integrase

**Problem:** A landing-pad system gives low integration and the reaction is assumed to be enzymatically inefficient.  
**Maneuver:** Measure donor uptake/transfection and, where appropriate, improve delivery or repeat delivery before changing Bxb1 or attachment-site sequence.  
**Why it works:** Each recombination event requires donor DNA and integrase to reach the same cell/nucleus; donor delivery can dominate apparent recombinase performance.  
**Prerequisites:** A quantitative donor-delivery reporter/control is available.  
**Useful when:** Large donors, hard-to-transfect cells, landing-pad screens.  
**Avoid when:** Donor delivery is already near-saturating.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Delivery control and optimized transfection/electroporation.  
**Pre-experiment checks:** Donor uptake, cell viability, integrase expression.  
**Validation needed:** Compare integration at matched intracellular donor exposure.  
**Limitations:** Delivery optimization can increase toxicity and off-target exposure if pushed excessively.  
**Evidence grade:** A  
**Evidence summary:** A systematic 2023 recombinase-screen study showed dramatic gains from increased/repeated donor delivery, indicating delivery rather than recombinase chemistry was often limiting.  
**Sources:** Durrant et al. 2023.  
**Confidence:** High  
**AI decision insight:** If low integration tracks poor donor uptake, an AI should optimize delivery before altering a validated att pair.  

### 17. Choose landing-pad loci with accessible chromatin rather than treating locus as neutral

**Problem:** The same Bxb1 system integrates efficiently at one genomic site but poorly at another.  
**Maneuver:** Install/select the landing pad in a transcriptionally accessible locus and compare multiple clonal sites when possible.  
**Why it works:** Recent targeted-integration data correlate Bxb1-mediated integration efficiency with active chromatin marks and negatively with heterochromatin.  
**Prerequisites:** Multiple candidate loci or clones are available.  
**Useful when:** New landing-pad design and locus selection.  
**Avoid when:** The locus is fixed by disease biology or other experimental constraints.  
**Sequence changes:** No payload-sequence change; genomic landing-pad location changes.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Genomic locus information and epigenomic data.  
**Pre-experiment checks:** Chromatin accessibility, H3K27ac/H3K4me3/H3K9me3, nearby genes, safe-harbor constraints.  
**Validation needed:** Integration efficiency plus long-term expression/stability.  
**Limitations:** Chromatin correlations are host/cell-state dependent and not deterministic.  
**Evidence grade:** A  
**Evidence summary:** PASSIGE/evolved-Bxb1 work found positive correlations with active chromatin and negative correlations with heterochromatin-associated marks.  
**Sources:** Chen et al. 2024.  
**Confidence:** High  
**AI decision insight:** If a new landing-pad locus can be chosen, an AI should include chromatin accessibility in the design rather than ranking sites only by sequence safety.  

### 18. Use promoter-trap single-copy landing pads for pooled variant libraries

**Problem:** A pooled variant library must preserve a strict one-cell/one-variant genotype–phenotype relationship.  
**Maneuver:** Use a validated single-copy genomic landing pad with a promoter upstream of the Bxb1 site and transfect promoterless donor-library plasmids.  
**Why it works:** Only a single donor can occupy the single landing pad, and correct integration activates expression from a common genomic promoter.  
**Prerequisites:** Landing-pad copy number is one and library diversity is within transformation/integration coverage.  
**Useful when:** Deep mutational scanning, MAVE, mammalian display.  
**Avoid when:** Variable genomic copy number or autonomous donor expression is required.  
**Sequence changes:** Adds landing-pad-derived promoter context to every variant.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Single-copy landing-pad cells, promoterless att donor library, Bxb1.  
**Pre-experiment checks:** Library size, landing-pad copy number, donor representation, selection/sorting depth.  
**Validation needed:** Pre/post library sequencing and integrated-variant recovery.  
**Limitations:** Integration efficiency creates a population bottleneck that must be large enough for library coverage.  
**Evidence grade:** A  
**Evidence summary:** Matreyek-style Bxb1 systems have been used for libraries exceeding tens of thousands of variants with single-copy integration.  
**Sources:** Matreyek et al. 2017; 2024 protocol.  
**Confidence:** High  
**AI decision insight:** If a pooled mammalian assay requires one variant per cell, an AI should consider Bxb1 landing-pad infrastructure rather than random lentiviral copy-number control.  

### 19. Model integration-library coverage separately from single-donor recombination efficiency

**Problem:** A Bxb1 system gives a high percentage of recombinant cells but a large donor library loses rare variants.  
**Maneuver:** Calculate the number of independently recombined cells required to cover the donor library and preserve representation, then scale delivery/sorting accordingly.  
**Why it works:** A library is sampled through transfection, integration and recovery; single-clone efficiency does not guarantee population coverage.  
**Prerequisites:** Donor variant frequencies and expected recombinant-cell yield are known.  
**Useful when:** Deep mutational scanning and display libraries.  
**Avoid when:** Only one defined donor is being integrated.  
**Sequence changes:** No intended sequence change; population composition can change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Library quantification, adequate cell numbers, sequencing.  
**Pre-experiment checks:** Input diversity, bottleneck size, integration rate, post-selection growth.  
**Validation needed:** Pre/post NGS and replicate coverage statistics.  
**Limitations:** Selective growth after integration can further distort the library.  
**Evidence grade:** A/E  
**Evidence summary:** Landing-pad MAVE literature emphasizes the need for many independently recombined cells to preserve library-scale genotype–phenotype mapping.  
**Sources:** Matreyek et al. 2017; current 2024 protocol.  
**Confidence:** High  
**AI decision insight:** If the experiment is a library, an AI should size the recombined population from diversity requirements rather than from a convenient transfection scale.  

### 20. Use large-payload donor systems without assuming the recombinase itself is the size bottleneck

**Problem:** A large cargo is rejected from Bxb1 planning because it exceeds ordinary plasmid-cloning comfort zones.  
**Maneuver:** Keep Bxb1 as the site-specific integration step and solve large-DNA propagation/delivery separately using appropriate donor backbones, low-shear handling, or large-DNA delivery systems.  
**Why it works:** Bxb1 acts locally at att sites; payload size mainly burdens donor construction, delivery and cell recovery rather than the strand-exchange chemistry itself.  
**Prerequisites:** A suitable large-payload donor can be maintained and delivered.  
**Useful when:** Large gene circuits, multi-gene cassettes, iPSC engineering.  
**Avoid when:** Cargo instability or delivery makes another platform clearly superior.  
**Sequence changes:** No payload-sequence change except required att site and donor backbone.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Large-payload donor, Bxb1 integrase, appropriate delivery method.  
**Pre-experiment checks:** Payload size, repeats, plasmid stability, delivery efficiency.  
**Validation needed:** Long-read/whole-construct structural validation after integration.  
**Limitations:** Large-payload claims are platform-specific; delivery may dominate rapidly.  
**Evidence grade:** A  
**Evidence summary:** Recent Bxb1 landing-pad systems support tens-of-kb and larger payloads, with 2026 STRAIGHT-IN Dual and other SSR platforms emphasizing large-DNA integration.  
**Sources:** Blanch-Asensio et al. 2026; Chen et al. 2024.  
**Confidence:** High  
**AI decision insight:** If the Bxb1 junction chemistry is validated, an AI should diagnose large-DNA delivery/propagation before declaring the recombinase size-limited.  

### 21. Verify both attL and attR junctions rather than using marker selection alone

**Problem:** Cells survive selection and are assumed to contain a perfect targeted integration.  
**Maneuver:** Genotype both recombination junctions and, for clean integration, assay donor-backbone retention/copy number as appropriate.  
**Why it works:** Selection can be satisfied by aberrant integration or one-sided intermediates; conservative recombination predicts exact attL and attR products.  
**Prerequisites:** Genomic DNA can be sampled from the recombinant population/clone.  
**Useful when:** Stable cell-line generation and RMCE.  
**Avoid when:** High-throughput pooled assays where every cell cannot be individually genotyped; use population-level QC instead.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Junction PCR/ddPCR/sequencing assays.  
**Pre-experiment checks:** Expected attL and attR sequences, donor-backbone boundaries.  
**Validation needed:** Both junctions plus copy-number/structural assay.  
**Limitations:** Some off-target or structural abnormalities require genome-wide/long-read methods.  
**Evidence grade:** A  
**Evidence summary:** Comparative integrase and RMCE studies sequence both junctions because aberrant recombination can occur despite marker recovery.  
**Sources:** Xu et al. 2013; 2024 RMCE optimization.  
**Confidence:** High  
**AI decision insight:** If a Bxb1 event is used as a defined stable genotype, an AI should require both product junctions rather than equate selection with conservative recombination.  

### 22. Monitor pseudosite integration explicitly when using high-activity Bxb1 variants

**Problem:** An evolved integrase boosts target integration, but specificity is assumed to remain identical to wild type.  
**Maneuver:** Profile likely attB-like genomic pseudosites or use unbiased integration mapping when the application is sensitive to rare off-target events.  
**Why it works:** Hyperactive variants can increase recombination at partial genomic matches that wild-type enzyme uses only rarely.  
**Prerequisites:** Off-target consequences matter and genomic sequence is available.  
**Useful when:** Therapeutic, stem-cell, clonal production and long-term-expression workflows.  
**Avoid when:** A low-risk transient research assay where rare off-target integration is inconsequential.  
**Sequence changes:** No intended sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Targeted ddPCR/UDiTaS/long-read or other integration-site assay.  
**Pre-experiment checks:** Genomic att-like motifs, integrase variant, genomic att orientation.  
**Validation needed:** Quantitative off-target integration profile.  
**Limitations:** Detection sensitivity and cell type affect measured off-target frequency.  
**Evidence grade:** A  
**Evidence summary:** Recent evolved-Bxb1 studies detected attB-like genomic off-targets and showed variant/activity dependence.  
**Sources:** Chen et al. 2024.  
**Confidence:** High  
**AI decision insight:** If an AI chooses a hyperactive Bxb1 variant, it should increase specificity validation rather than assume wild-type off-target behavior.  

### 23. Preserve a validated landing pad and make donor construction modular upstream of the att site

**Problem:** Every new payload requires rebuilding the donor from scratch despite a stable reusable landing-pad cell line.  
**Maneuver:** Standardize the donor backbone and use Gibson, Golden Gate, BASIC or another convenient assembly method only to replace the payload inside the fixed Bxb1 donor architecture.  
**Why it works:** Bxb1 routing depends on the att site and landing-pad relationship, so payload-cloning chemistry can be modular and independent.  
**Prerequisites:** The donor backbone's att site, selection and bacterial propagation elements remain unchanged.  
**Useful when:** Repeated cell-line engineering and payload libraries.  
**Avoid when:** Each payload needs fundamentally different recombination-site architecture.  
**Sequence changes:** No additional att-site changes; payload sequence depends on upstream assembly method.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Reusable att donor backbone plus ordinary cloning reagents.  
**Pre-experiment checks:** Payload boundaries, promoter ownership, att orientation, bacterial-backbone cleanup design.  
**Validation needed:** Sequence donor before integration and validate target junctions afterward.  
**Limitations:** Upstream plasmid-cloning errors propagate into the landing pad.  
**Evidence grade:** A/E  
**Evidence summary:** Modern Addgene collections supply reusable empty Bxb1 donor vectors, and landing-pad workflows routinely separate donor cloning from recombination.  
**Sources:** Addgene Bxb1 donor collections 2023–2026.  
**Confidence:** High  
**AI decision insight:** If the landing pad is stable infrastructure, an AI should optimize payload swapping inside one donor backbone rather than redesign Bxb1 every experiment.  

### 24. Switch integrase or joining strategy when Bxb1 is locus/host limited rather than endlessly optimizing att sites

**Problem:** Bxb1 remains inefficient in a particular chromosomal locus or host despite good donor delivery, correct site design and adequate enzyme expression.  
**Maneuver:** Compare another serine integrase such as Pa01, phiC31, phiBT1, or a homology-based integration route while preserving the payload architecture where possible.  
**Why it works:** Serine integrase performance varies strongly by enzyme, cell type and genomic context; extrachromosomal activity does not predict chromosomal integration performance.  
**Prerequisites:** Alternative integrase sites can be installed or another editing route is feasible.  
**Useful when:** Locus-specific failures, difficult cell types, industrial cell engineering.  
**Avoid when:** A validated Bxb1 infrastructure already meets project requirements.  
**Sequence changes:** Changes recombination-site architecture and possibly landing-pad infrastructure; payload can remain unchanged.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Alternative integrase/landing pad or homology-editing system.  
**Pre-experiment checks:** Host/locus performance, off-target profile, payload size, existing infrastructure.  
**Validation needed:** Matched target integration and junction-integrity comparison.  
**Limitations:** Switching platforms can sacrifice a large existing donor/landing-pad ecosystem.  
**Evidence grade:** A  
**Evidence summary:** Comparative screens show strong integrase-by-context differences; newer screens identified recombinases outperforming Bxb1 at particular mammalian landing pads.  
**Sources:** Xu et al. 2013; Durrant et al. 2023.  
**Confidence:** High  
**AI decision insight:** If Bxb1 remains the weak layer after delivery, locus and enzyme controls are clean, an AI should compare another integration chemistry rather than keep altering a validated payload.  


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

## Potential deterministic capabilities / software

### Addgene Bxb1 landing-pad and donor collections

**Calculation added:** Primarily inventory rather than computation: current sequence-annotated donor, landing-pad and Bxb1 expression constructs, including GT/GA orthogonal systems and evolved integrase variants.  
**Why generic plasmid catalogs are insufficient:** a useful route planner must know the exact att identity, central dinucleotide, promoter state and cleanup architecture of each deposited plasmid.  
**Open source/access:** Public repository metadata; plasmid availability depends on depositor terms.  
**Validation evidence:** Constructs are linked to peer-reviewed primary papers.  
**Maintenance status:** Active/current in 2026, including 2026 STRAIGHT-IN Dual deposits.

### SnapGene / Benchling / exact plasmid and landing-pad simulation

**Calculation added:** Exact attP/attB placement, orientation, donor topology, predicted attL/attR products, promoter trap and residual bacterial backbone.  
**Why generic sequence viewing is insufficient:** Bxb1 cloning is topological and product-site identity matters.  
**Open source:** SnapGene/Benchling are commercial; alternatives exist.  
**Validation evidence:** Mature molecular-design platforms.  
**Maintenance status:** Active/current.

### BLAST+ / local genome search

**Calculation added:** Search host genomes for partial attB-/attP-like pseudosites and identify duplicated or unintended att sequences inside donor constructs.  
**Why simple exact motif scanning is insufficient:** off-target sites can be imperfect att-like sequences rather than exact canonical sites.  
**Open source:** Yes.  
**Validation evidence:** Standard alignment infrastructure; Bxb1-specific predictive scoring remains an open problem.  
**Maintenance status:** Active.

### Primer3 / Primer-BLAST

**Calculation added:** Design primers for landing-pad genotyping, attL/attR junction assays, donor construction and backbone-retention testing.  
**Why topology simulation is insufficient:** correct recombination models still require robust molecular assays.  
**Open source:** Primer3 is open source; Primer-BLAST is an NCBI service.  
**Validation evidence:** Established PCR-design ecosystem.  
**Maintenance status:** Active/current.

### ddPCR / UDiTaS / long-read integration analysis

**Calculation added:** Copy number, desired-junction abundance, donor-backbone retention and unbiased/targeted integration-site mapping.  
**Why ordinary Sanger sequencing is insufficient:** rare off-target integrations and multicopy events can be missed by validating only the target junction.  
**Open source:** Assay/tool dependent.  
**Validation evidence:** Used in modern Bxb1 specificity and PASSIGE studies.  
**Maintenance status:** Current.

### Public epigenomic tracks / ATAC/ChIP resources

**Calculation added:** Chromatin-accessibility evidence around proposed genomic landing-pad loci.  
**Why sequence-only site design is insufficient:** current data show substantial locus-dependent integration associated with chromatin state.  
**Open source:** Many datasets are public.  
**Validation evidence:** Modern Bxb1/PASSIGE studies correlate integration with active/heterochromatin marks.  
**Maintenance status:** Dataset dependent.

### Proposed: Bxb1 topology compiler

**Calculation:** Given any set of attP, attB, attL and attR sites, their central dinucleotides and orientations, enumerate all possible Bxb1-integrase and Bxb1+RDF products.  
**Why generic recombinase diagrams are insufficient:** orthogonal cores, RMCE and integration-plus-excision architectures create multiple competing topologies.  
**Open source:** No dedicated modern cloning-focused implementation identified.  
**Validation needed:** Reproduce canonical integration, gp47 excision, GT/GA orthogonality and RMCE products.

### Proposed: Bxb1 orthogonality knowledgebase

**Calculation:** Store experimentally measured matched and mismatched recombination rates for central-dinucleotide variants across host systems.  
**Why sequence difference is insufficient:** different cores show different activity, selectivity and orientation behavior.  
**Open source:** No comprehensive maintained database identified.  
**Validation needed:** Curated primary in-vitro and mammalian all-by-all site matrices.

### Proposed: genomic-att orientation router

**Calculation:** Compare genomic attP versus genomic attB for a chosen locus/integrase variant using pseudosite density, chromatin, desired-site efficiency and off-target evidence.  
**Why generic landing-pad software is insufficient:** recent evidence shows substrate placement changes specificity in ways not represented by simple topology.  
**Open source:** None identified.  
**Validation needed:** Multi-locus matched attP/attB landing-pad datasets.

### Proposed: landing-pad library coverage planner

**Calculation:** Combine landing-pad copy number, donor-library diversity, transfection rate, recombination rate, selection/sorting recovery and cell growth to estimate required starting population.  
**Why generic library calculators are insufficient:** one-copy Bxb1 integration introduces a specific recombination bottleneck after transfection.  
**Open source:** None identified as a Bxb1-specific tool.  
**Validation needed:** Retrospective MAVE/deep-mutational-scanning datasets.

### Proposed: donor-backbone-cleanup compiler

**Calculation:** Compare single-site integration, orthogonal Bxb1 self-excision, two-site RMCE, Flp/Cre cleanup and minicircle-like donor architectures for the same payload.  
**Why generic integration planning is insufficient:** the desired payload and the bacterial donor backbone are separate sequence objects with different retention requirements.  
**Open source:** None identified.  
**Validation needed:** Matched integration/cleanup experiments.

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

## Exhaustiveness

The deliberate search pass covered:

- Bxb1 attP/attB site mechanism and minimal-site identity;
- central-dinucleotide control of polarity;
- attL/attR product sites;
- gp47/RDF-controlled excision;
- mammalian codon-optimized Bxb1;
- Plasmodium integration;
- comparison of fifteen serine integrases;
- RMCE;
- genomic-attP versus genomic-attB orientation;
- Bxb1 pseudosites/off-target integration;
- evolved/hyperactive Bxb1;
- NLS optimization;
- donor-delivery bottlenecks;
- chromatin-accessibility effects;
- GT/GA orthogonal sites;
- additional central-dinucleotide variants;
- palindromic-core orientation problems;
- integration plus bacterial-backbone excision;
- dual landing pads;
- single-copy promoter-trap libraries;
- large-payload integration;
- 2026 STRAIGHT-IN Dual resources;
- current Addgene donor/landing-pad inventories;
- alternatives including phiC31, phiBT1, Pa01 and homology-based integration;
- software needs for topology, pseudosite scanning, library coverage and junction validation;
- specialist troubleshooting searches.

Additional searches increasingly repeated the same major themes—site identity, central-dinucleotide routing, landing-pad copy number, donor delivery, chromatin context and off-target pseudosites—or returned application-specific DNA-dose recipes without new generalizable design insights. That saturation was used as the stopping criterion.

## Bottom-line representation for a molecular-design AI

Bxb1 serine-integrase cloning should not be represented as:

> **“Put attP in one molecule, attB in another, express Bxb1, and the payload integrates.”**

A more useful representation is:

> **A directional site-addressed DNA-routing system in which att-site class, central-dinucleotide identity, landing-pad copy number and locus, donor topology, integrase state, RDF state, delivery, and selection architecture jointly determine which payload enters which genomic address and whether unwanted donor sequence remains.**

The AI should distinguish:

1. **attP/attB substrates from attL/attR products.**
2. **Integration state from RDF-enabled excision state.**
3. **Attachment-site sequence from central-dinucleotide routing identity.**
4. **Desired-site recombination from genomic pseudosite activity.**
5. **Single-site integration from two-site cassette exchange.**
6. **One integrated payload from one integrated library variant per cell.**
7. **Recombinase activity from donor-delivery and chromatin-accessibility bottlenecks.**
8. **Wild-type Bxb1 from NLS-modified and evolved variants.**
9. **Payload integration from donor-backbone retention.**
10. **A reusable landing-pad infrastructure from the ordinary cloning chemistry used to build each donor.**

That representation exposes experienced-user maneuvers a basic protocol misses: choose which att site lives in the genome, use GT/GA orthogonal channels, make donor expression promoter-dependent on correct integration, excise bacterial backbone with a second Bxb1 address pair, keep gp47 out of permanent integrations, improve nuclear localization before increasing integrase dose, preserve single-copy library linkage, or change integrase/locus only when delivery and site architecture have already been ruled out as the weak layer.
