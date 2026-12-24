# CRISPR-Assisted DNA Capture / CATCH — Practical-Reasoning Research Report

**Methodology:** CRISPR-assisted DNA capture, centered on Cas9-Assisted Targeting of CHromosome segments (CATCH), with CRISPR–TAR, Cas12a/ligation capture, CAPTURE, and related hybrid large-DNA retrieval routes  
**Research date:** 2026-09-02  
**Research objective:** Expand a molecular-design AI's option space beyond the canonical “embed cells in agarose, cut two sites with Cas9, Gibson into a BAC” workflow, emphasizing programmable capture boundaries, guide-pair redundancy, high-molecular-weight DNA preservation, PFGE as optional QC versus purification, vector-homology compilation, BAC/shuttle-vector reuse, target-size partitioning, high-GC and repeat-aware method switching, CRISPR–TAR hybrids, Cas12a/ligation alternatives, propagation-host constraints, clone-validation depth, and use of CRISPR excision as an enrichment layer even when cloning is bypassed.  
**Sources reviewed for retained synthesis:** 27 distinct retained primary/protocol/review/software/vector sources plus targeted troubleshooting/forum searches used only for saturation and low-grade hypothesis discovery.  
**Source-class breakdown (retained):** 13 primary/method/application studies; 4 authoritative protocols; 4 recent large-DNA cloning reviews/comparisons; 3 current software/design resources; 3 vector/host/large-DNA maintenance resources.  
**Distinct structured tricks/workarounds:** 24

---

## Scope

CATCH is a **programmable large-DNA excision-and-capture workflow**. Its key innovation is not that Cas9 assembles DNA; Cas9 is used as a programmable restriction enzyme to expose user-selected genomic boundaries in very high-molecular-weight DNA.

The canonical CATCH workflow has four conceptual layers:

1. **Preserve intact genomic DNA**, classically by embedding microbial cells in low-melting-point agarose and lysing them in situ.
2. **Excise a target chromosome segment** with two RNA-guided Cas9 cuts.
3. **Capture the released segment** into a vector carrying terminal homology, classically by Gibson assembly.
4. **Recover and propagate the recombinant** in a host suitable for a large BAC-like plasmid.

This report treats “CRISPR-assisted DNA capture” more broadly than one reagent recipe. The CRISPR cleavage step can be coupled to:

- Gibson assembly — canonical CATCH;
- yeast homologous recombination — CRISPR–TAR;
- RecET-based capture — CRISPR/ExoCET-type hybrids;
- Cre/lox — CAPTURE;
- direct ligation — Cas12a-based CAT-FISHING and related routes;
- targeted sequencing or optical mapping — where **no cloning step is required at all**.

The central practical question is:

> Given the exact genomic locus, physical state of the source DNA, available PAM sites, repeat/GC architecture, vector inventory, and desired downstream use, can programmable nuclease cleavage create a clean enough physical DNA object that the most appropriate capture or analysis chemistry can take over?

The most important design principle is therefore:

> **CRISPR cleavage and DNA capture are separable layers.**

A failure of Gibson does not mean the guide-defined capture strategy is wrong; a failure of one guide does not imply the vector architecture is wrong.

---

# Canonical mechanism

In original CATCH:

1. Cells are immobilized in low-melting-point agarose.
2. Cells are lysed in the agarose, leaving intact chromosomes physically protected from shear.
3. Two Cas9–sgRNA ribonucleoproteins cleave the chromosome at programmable loci bracketing the desired segment.
4. A small aliquot can be analyzed by pulsed-field gel electrophoresis (PFGE) to confirm cleavage.
5. The remaining Cas9-digested material is released from agarose.
6. A linear BAC vector with terminal sequences homologous to the two target ends is combined with the released genomic DNA in Gibson assembly.
7. Homology selectively circularizes vector + intended genomic fragment.
8. The resulting large recombinant is recovered by transformation, classically electroporation.
9. Clones are validated by junction assays and large-DNA sizing/sequence analysis.

The original study experimentally cloned microbial genomic segments up to 100 kb reproducibly, obtained a 150-kb clone at substantially lower efficiency, and failed to recover a 200-kb clone under its tested setup.

The founding study also showed that **PFGE size purification of the target was not required for cloning**: homology-directed Gibson capture could be performed from the Cas9-cleaved genomic mixture. PFGE was useful as a cleavage diagnostic.

---

# Hidden constraints

1. **CATCH is only as good as the physical integrity of the source DNA.** Mechanical shearing can destroy the target before guide cleavage matters.
2. **Agarose plugs are a DNA-preservation device, not merely a gel format.**
3. **Capture boundaries are nuclease-cut boundaries, not necessarily biological boundaries.**
4. **PAM availability constrains where the target can be released.**
5. **A nearby cut outside the desired locus can be acceptable if the extra flanking sequence is biologically tolerable or can be removed later.**
6. **The capture-vector homology must correspond to the actual fragment ends generated by the selected cuts.**
7. **Guide activity is an independent failure layer.** A perfect cloning design can fail if one boundary is not efficiently cleaved.
8. **Guide specificity matters differently in in-vitro capture than in genome editing.** Off-target cleavage does not mutate living cells, but it can fragment the desired locus, lower intact-target abundance, or create additional background substrates.
9. **Guide orientation was not a major determinant in the original CATCH tests**, but guide sequence/activity remains important.
10. **A strong guide at the wrong boundary can be worse than a slightly displaced guide that preserves an intact target.**
11. **PFGE is optional for canonical homology capture but valuable for cleavage QC.**
12. **PFGE purification becomes useful when the objective is physical enrichment, sequencing, or when background makes direct capture unreliable.**
13. **PFGE itself introduces handling and DNA-recovery burden.**
14. **Long DNA remains vulnerable during agarase digestion, cleanup and pipetting even after successful in-gel cleavage.**
15. **The target is present at low mass relative to an ordinary purified cloning fragment.**
16. **Gibson assembly efficiency becomes a distinct bottleneck as fragment size rises.**
17. **Large recombinant plasmids transform less efficiently than small plasmids.**
18. **Propagation/stability can fail after successful cleavage and assembly.**
19. **The original work concluded that the combined method, rather than any one individual step, becomes limiting above the most robust size range.**
20. **High GC can affect the joining layer even when CRISPR cleavage is fine.** Reviews and later methods specifically identify Gibson-based capture of large high-GC BGCs as problematic.
21. **Repeats create two different risks:** they can complicate guide uniqueness and they can destabilize homologous-recombination/capture or later propagation.
22. **A BAC vector is not merely a container.** Replicon, copy number, selectable marker, downstream-host elements and stability all affect route feasibility.
23. **Low-copy BAC maintenance improves stability in many workflows but reduces DNA yield.**
24. **Conditional BAC copy-up systems can separate stable maintenance from later high-yield DNA preparation.**
25. **Junction PCR does not prove internal integrity of a 50–200-kb clone.**
26. **A correct insert size by PFGE does not prove sequence identity or absence of internal rearrangements.**
27. **Complex eukaryotic loci are not automatically best handled by canonical bacterial CATCH.** CRISPR–TAR provides a different capture host and can handle much larger genomic regions.
28. **Solution-extracted genomic DNA can support CRISPR–TAR, but very large targets benefit from agarose-block DNA preparation.**
29. **Cas12a changes PAM grammar and cut geometry and can open routes unavailable to SpCas9.**
30. **CRISPR excision can be useful even when the final goal is not cloning.** CATCH-derived workflows enrich long loci for nanopore sequencing and optical mapping.
31. **The same CRISPR-defined locus can be routed to multiple capture chemistries without changing the biological target.**
32. **A “no colonies” outcome must be decomposed into cleavage, DNA recovery, assembly, transformation, and propagation layers.**

---

# Route-enabling modifications

High-value design transformations:

- embed source cells/DNA in agarose when target integrity is more important than handling convenience;
- move each capture boundary to the nearest high-quality PAM outside the required biological sequence;
- design more than one guide candidate per flank and experimentally or computationally rank them;
- reject guides with problematic matches inside the intended captured region;
- adjust vector homology to the **actual nuclease-generated ends**, not an idealized gene boundary;
- use PFGE only as a small-sample QC when direct homology capture is sufficiently selective;
- use PFGE target-band purification when physical enrichment is more valuable than maximum DNA recovery;
- skip PFGE and use homology as the selector when the target is scarce and background is tolerable;
- use a BAC/low-copy capture vector for large inserts;
- add downstream host-transfer/integration functions to the capture vector before capture when the final use is known;
- use a conditional-copy BAC when stable low-copy propagation and later high DNA yield are both needed;
- shorten a capture target by moving boundaries when nonessential flanks dominate size burden;
- split an oversized locus into two or more independently captured blocks;
- assemble verified captured blocks later by Gibson/HiFi, yeast HR, recombineering, or another large-DNA method;
- switch canonical CATCH to CRISPR–TAR when a complex/eukaryotic locus or larger target better suits yeast capture;
- use Cas9 pretreatment to make TAR hooks more recombinogenic by exposing DNA ends close to the hooks;
- switch from Gibson to RecET/ExoCET when in-vitro homology assembly gives excessive empty-vector background;
- switch to CAPTURE when Cre/lox in-vivo circularization is advantageous for high-GC/repeat-rich microbial BGCs;
- switch to Cas12a/ligation-style CAT-FISHING when very high-GC, >100-kb microbial DNA makes Gibson the weak layer;
- change nuclease from Cas9 to Cas12a when PAM availability or desired cut architecture favors Cas12a;
- use the Cas cleavage step only for target enrichment followed by long-read sequencing instead of cloning;
- select a recombination-reduced/stable propagation host when the captured locus contains unstable repeats;
- validate the full large-DNA architecture rather than only vector–insert junctions;
- treat an existing BAC/TAR/shuttle vector as reusable inventory and redesign only its targeting arms.

---

# Hybrid strategies

## CATCH + Gibson

Canonical route: programmable Cas9 excision followed by homology-based in-vitro circularization into a BAC.

This is strongest when:

- target size is within the empirically robust CATCH range;
- GC/repeat architecture is compatible with Gibson;
- a bacterial BAC is the desired immediate product.

## CATCH + PFGE QC without target purification

The founding workflow used PFGE to verify successful cleavage while preserving the majority of the sample for direct Gibson capture.

This separates:

- **diagnostic size verification**, and
- **preparative purification**.

They are not the same operation.

## CATCH + preparative PFGE

For sequencing/enrichment applications, or when genomic background is problematic, the cut fragment can be physically separated and recovered.

The tradeoff is increased manipulation of fragile long DNA.

## CRISPR + TAR

Cas9 cuts near TAR hook boundaries before yeast transformation. This creates free DNA ends near the homologous targeting sequences and substantially increases the fraction of region-positive TAR clones.

CRISPR–TAR is especially important when:

- source genome is complex/eukaryotic;
- target exceeds the comfortable bacterial CATCH range;
- yeast HR is a stronger capture engine than Gibson.

Updated TAR vectors can include both YAC and BAC cassettes so the captured region can later be moved directly to E. coli.

## CRISPR + ExoCET / RecET

If Gibson produces high empty-vector background or direct capture from complex genomes is inefficient, the nuclease-defined fragment can be routed through ExoCET/RecET-type recombination.

This changes the joining/recovery chemistry while keeping programmable cleavage.

## Cas12a + Cre/lox CAPTURE

CAPTURE uses Cas12a-based programmable excision combined with Cre/lox-mediated in-vivo circularization. Published comparisons emphasize its ability to retrieve large high-GC and repeat-containing microbial BGCs.

## Cas12a + direct ligation (CAT-FISHING)

CAT-FISHING preserves the in-gel programmable excision concept but replaces Gibson with direct ligation into a BAC. It has been demonstrated on large, high-GC BGCs beyond the common CATCH range.

## CATCH + nanopore sequencing / optical mapping

The nuclease step can be used solely as a targeted-fragment enrichment operation. No vector or cloning host is required if the scientific endpoint is direct structural or sequence analysis.

---

# Failure / rescue map

| Observed failure | Likely causes | Discriminating checks | Rescue routes | Predictable before experiment? |
|---|---|---|---|---|
| Expected PFGE target band absent | one/both guides inactive, poor RNP, incomplete diffusion/cleavage | single-guide/paired-guide cleavage controls | alternate guide pair; pretest RNP | Often |
| Heavy smear instead of long bands | source DNA sheared, incomplete lysis/protein removal, overheating/rough handling | undigested plug PFGE control | remake HMW DNA; gentler handling | Often |
| Target band present but no clones | assembly, transformation, vector or propagation failure | Gibson control; transform control; vector-only control | alternate assembly; better cells; different BAC/host | Partly |
| Junction-positive but wrong insert size | rearrangement, partial target, recombination | PFGE/restriction fingerprint/long-read sequence | stable host; recapture; alternate vector | Partly |
| Good Cas cleavage, high empty-vector background | Gibson vector recircularization/background | vector-only assembly | redesign vector ends; ExoCET/TAR/other capture layer | Often |
| High-GC BGC poorly recovered | Gibson/propagation bottleneck more than cleavage | Cas cleavage QC + assembly controls | CAPTURE or CAT-FISHING; alternate host/vector | Often |
| Very large target rarely recovered | shearing + assembly + transformation burden | PFGE shows intact target but few recombinants | split target; TAR; alternate capture | Yes by size risk |
| One guide repeatedly fragments desired locus | off-target site inside target | full target guide-match scan | alternate guide | Yes |
| Boundary cannot be cut exactly | no nearby suitable PAM | PAM scan | move boundary; add flanking DNA; use Cas12a | Yes |
| Complex-genome direct CATCH gives too much background | many DNA fragments / weak bacterial capture selectivity | PFGE and clone-screen profile | CRISPR–TAR; preparative PFGE | Often |
| TAR capture efficiency low | DNA ends far from hooks; weak guide | guide distance/activity | Cas9 pretreatment closer to hook | Often |
| Large clone unstable in E. coli | repeats/toxic loci/vector-host mismatch | compare passages/restriction patterns | stable host; lower-copy BAC; yeast maintenance | Partly |
| BAC DNA yield too low for downstream work | stable low-copy maintenance | copy-number/vector inventory check | conditional-copy BAC | Yes |
| Target purified by PFGE but DNA recovery poor | extraction/handling loss | band intensity before/after recovery | bypass preparative PFGE; agarase/gentler recovery | Partly |
| Sequencing enrichment succeeds but cloning fails | capture chemistry rather than target cleavage | direct sequencing/PFGE confirmation | use target for analysis or switch capture layer | Yes after diagnostic |
| Cas9 lacks usable PAM near boundary | nuclease grammar mismatch | PAM scan | Cas12a/alternate nuclease; move boundary | Yes |

---

# Reagent / inventory knowledge

## High-molecular-weight DNA / agarose plugs

Agarose plugs protect chromosomal DNA against shear during lysis, washing and nuclease treatment. Independent PFGE troubleshooting literature confirms that smearing can result from poor agarose mixing, incomplete proteinase digestion and excess heating.

For AI reasoning, HMW DNA quality is a **reagent state**, not merely a sample attribute.

## Cas9 + guide RNA

CATCH uses preassembled Cas9–guide complexes to create the two target boundaries.

Important inventory/state variables:

- nuclease identity and PAM;
- guide sequence;
- guide quality/activity;
- guide uniqueness;
- RNP preparation quality;
- whether a guide cuts inside the region to be captured.

Guide orientation was not a major efficiency determinant in the original CATCH tests, but guide sequence itself still affects cleavage.

## Capture vector

The founding CATCH protocol used a pCC1BAC-derived vector.

Large-DNA vector properties worth tracking:

- BAC/F-factor or other replication system;
- copy number;
- conditional copy-up capability;
- selectable marker;
- insert-stability history;
- downstream transfer/integration functions;
- homology arms matching exact capture ends.

## Gibson/HiFi chemistry

Gibson is the canonical joining layer, but it is not sacred to the CATCH concept.

The design AI should treat Gibson as one replaceable module among:

- Gibson/HiFi;
- yeast HR;
- RecET;
- Cre/lox;
- direct ligation.

## Electrocompetent host

Large recombinant DNA strongly benefits from high transformation competence. The final plasmid size, ionic carryover, DNA topology and host strain become part of effective method performance.

## Stable/recombination-reduced host

Repeated or unstable genomic regions can rearrange after successful capture. Host genotype should therefore be considered during route planning.

## Conditional-copy BACs

Conditionally amplifiable BAC systems separate two conflicting needs:

- low-copy maintenance for stability;
- higher copy yield for sequencing/manipulation.

This is a valuable inventory option for captures expected to be reused.

---

# Structured trick entries

## Trick 1 — Preserve the chromosome in agarose instead of purifying naked genomic DNA

**Problem:** The target is tens to hundreds of kilobases and is lost by mechanical shearing before capture.  
**Maneuver:** Immobilize cells or HMW DNA in low-melting-point agarose and perform lysis/cleavage in the matrix.  
**Why it works:** The gel physically restrains the chromosome during manipulations that would shear naked DNA.  
**Prerequisites:** Source material is compatible with plug preparation.  
**Useful when:** Capturing large intact genomic loci.  
**Avoid when:** Target is small enough that ordinary HMW extraction is reliable and plug handling adds no value.  
**Sequence changes:** None.  
**Primer/PCR modification:** No.  
**Required materials/inventory:** LMP agarose, lysis/protein removal reagents.  
**Pre-experiment checks:** expected target size; source-cell lysis compatibility.  
**Validation needed:** undigested HMW DNA / PFGE integrity check.  
**Limitations:** Adds sample-preparation time and diffusion constraints.  
**Evidence grade:** A  
**Evidence summary:** The founding CATCH paper attributes successful long-fragment handling to agarose protection; PFGE plug protocols independently identify shear-related smear failures.  
**Sources:** Jiang et al. 2015; Jiang & Zhu 2016; Kroll et al. 2019 PFGE plug protocol.  
**Confidence:** High  
**AI decision insight:** If the desired target is large enough that ordinary pipetting could break it, consider immobilization before optimizing the cloning chemistry.

## Trick 2 — Move capture boundaries to nearby usable PAMs

**Problem:** There is no suitable Cas9 PAM exactly at the desired biological boundary.  
**Maneuver:** Select a nearby high-quality cut outside the required sequence and capture a small amount of extra flanking DNA.  
**Why it works:** CATCH needs physical free ends; the exact biological boundary can be different from the cleavage boundary.  
**Prerequisites:** Extra flanking sequence is acceptable or can be removed downstream.  
**Useful when:** Exact boundary lacks a good guide.  
**Avoid when:** Even small flanking sequence is unacceptable and no downstream trimming is feasible.  
**Sequence changes:** Captured intermediate includes extra flank; final construct may later remove it.  
**Primer/PCR modification:** Vector homology must match the moved cut boundary.  
**Required materials/inventory:** Alternate guide and matching capture-vector arms.  
**Pre-experiment checks:** PAMs, nearby genes/regulatory elements, repeat uniqueness.  
**Validation needed:** final captured boundaries.  
**Limitations:** Larger captured segment slightly increases physical burden.  
**Evidence grade:** A/E  
**Evidence summary:** CATCH boundaries are guide-defined; CRISPR–TAR guidance likewise favors guides close to but outside the desired target.  
**Sources:** Jiang et al. 2015; Lee et al. 2015; Kouprina et al. 2021.  
**Confidence:** High  
**AI decision insight:** If an exact-end guide is poor, consider a nearby outside cut before abandoning capture.

## Trick 3 — Design multiple guide candidates for each flank

**Problem:** One chosen guide gives weak or inconsistent cleavage.  
**Maneuver:** Pre-design multiple guide candidates per boundary and rank/test them.  
**Why it works:** Guide sequence/activity is an independent variable from locus architecture.  
**Prerequisites:** Sufficient PAM choices around the boundary.  
**Useful when:** Capture material is precious or failure is costly.  
**Avoid when:** Only one possible guide exists.  
**Sequence changes:** None.  
**Primer/PCR modification:** Capture-vector homology changes only if the chosen cut position changes.  
**Required materials/inventory:** Alternative guide RNAs.  
**Pre-experiment checks:** guide score, uniqueness, internal off-targets, exact cut site.  
**Validation needed:** cleavage assay/PFGE.  
**Limitations:** Computational scores are not perfect predictors of in-vitro cleavage.  
**Evidence grade:** B/A  
**Evidence summary:** Updated CRISPR–TAR protocols recommend multiple guides per hook boundary and testing cleavage; CATCH itself notes guide design as a determinant.  
**Sources:** Jiang et al. 2015; Kouprina et al. 2021.  
**Confidence:** High  
**AI decision insight:** If source DNA is hard to replace, consider guide redundancy as insurance before committing the capture experiment.

## Trick 4 — Reject off-target guides that cut inside the intended locus

**Problem:** An otherwise active guide has a near-match inside the DNA to be captured.  
**Maneuver:** Choose an alternative guide whose significant matches do not lie within the target.  
**Why it works:** Internal cleavage converts one desired intact fragment into pieces that cannot be captured as intended.  
**Prerequisites:** Reference sequence is known.  
**Useful when:** Target contains paralogs/repeats or the genome is complex.  
**Avoid when:** No alternative guide exists and another nuclease can solve the boundary instead.  
**Sequence changes:** None.  
**Primer/PCR modification:** Optional if boundary changes.  
**Required materials/inventory:** Off-target search software/reference genome.  
**Pre-experiment checks:** Cas-OFFinder/BLAST-like search across the target and source genome.  
**Validation needed:** cleavage pattern.  
**Limitations:** Sequence databases may not exactly match the experimental strain/sample.  
**Evidence grade:** B  
**Evidence summary:** CRISPR–TAR protocols explicitly discard guides with off-target matches in the region of interest; Cas-OFFinder provides exhaustive candidate-site search.  
**Sources:** Kouprina et al. 2021; Cas-OFFinder.  
**Confidence:** High  
**AI decision insight:** For DNA capture, off-targets inside the intended segment deserve higher priority than generic genome-wide editing scores.

## Trick 5 — Do not over-prioritize guide orientation

**Problem:** A usable guide is rejected solely because its PAM orientation points the “wrong” way.  
**Maneuver:** Evaluate cut position/activity and resulting capture ends before discarding on orientation alone.  
**Why it works:** Original CATCH experiments found comparable cloning for opposite guide orientations.  
**Prerequisites:** Exact Cas9 cut site is compatible with the capture-vector homology.  
**Useful when:** PAM availability is sparse.  
**Avoid when:** A specific alternate nuclease or downstream chemistry imposes directional end requirements.  
**Sequence changes:** None.  
**Primer/PCR modification:** Homology arms match the selected cuts.  
**Required materials/inventory:** Standard Cas9/guide.  
**Pre-experiment checks:** cut coordinate, not just PAM orientation.  
**Validation needed:** cleavage.  
**Limitations:** Evidence is method/context-specific; guide activity still varies.  
**Evidence grade:** A  
**Evidence summary:** Jiang et al. directly tested opposite sgRNA orientations for the same-sized target and did not observe an orientation-dependent cloning penalty.  
**Sources:** Jiang et al. 2015.  
**Confidence:** High  
**AI decision insight:** If PAM orientation is the only objection to an otherwise good boundary guide, consider retaining it.

## Trick 6 — Compile capture-vector homology to the exact nuclease-generated ends

**Problem:** The vector homology is designed to the nominal gene boundary rather than the actual Cas cut.  
**Maneuver:** Derive the physical released-fragment terminal sequence from the guide/PAM/cut coordinate and design vector overlaps to that sequence.  
**Why it works:** Gibson capture is specified by terminal homology, not by gene annotations.  
**Prerequisites:** Nuclease cut geometry is known.  
**Useful when:** Guides are displaced from ideal boundaries.  
**Avoid when:** A non-homology capture method is used.  
**Sequence changes:** Vector-arm sequence only; target unchanged.  
**Primer/PCR modification:** Yes, vector linearization/amplification primers or synthetic arms.  
**Required materials/inventory:** Capture vector and primers/synthesis.  
**Pre-experiment checks:** exact cut simulation; uniqueness of each arm.  
**Validation needed:** both vector–insert junctions.  
**Limitations:** Does not solve internal target damage or low target abundance.  
**Evidence grade:** A  
**Evidence summary:** Canonical CATCH uses vector termini homologous to the released target ends.  
**Sources:** Jiang et al. 2015; Jiang & Zhu 2016.  
**Confidence:** High  
**AI decision insight:** If a guide boundary moves, automatically recompile the capture-vector homology rather than keeping the old arms.

## Trick 7 — Use PFGE as cleavage QC without purifying the target

**Problem:** The experiment needs proof that Cas cleavage worked, but preparative PFGE could lose scarce long DNA.  
**Maneuver:** Analyze only a small aliquot/fraction by PFGE and use the remaining cleaved genomic mixture directly for homology capture.  
**Why it works:** PFGE diagnoses fragment size while Gibson homology supplies target selectivity.  
**Prerequisites:** Background DNA does not overwhelm capture.  
**Useful when:** Target mass is scarce and canonical CATCH selectivity is adequate.  
**Avoid when:** Complex-genome background or downstream analysis requires purified target DNA.  
**Sequence changes:** None.  
**Primer/PCR modification:** No.  
**Required materials/inventory:** PFGE only for QC; Gibson capture vector.  
**Pre-experiment checks:** expected PFGE target size.  
**Validation needed:** cleavage band and final clone.  
**Limitations:** Background genomic fragments remain in the assembly mixture.  
**Evidence grade:** A  
**Evidence summary:** The original CATCH experiment used a fraction of plugs for PFGE while cloning directly from the remaining Cas9-cleaved material without target-band purification.  
**Sources:** Jiang et al. 2015.  
**Confidence:** High  
**AI decision insight:** If homology provides sufficient specificity, use PFGE diagnostically rather than automatically sacrificing target yield to purification.

## Trick 8 — Purify the PFGE target when physical enrichment is more valuable than yield

**Problem:** Genomic background is too complex, or the endpoint is direct long-read/structural analysis.  
**Maneuver:** Separate the Cas-cut fragment by PFGE and recover the desired band.  
**Why it works:** Physical size selection removes most non-target genomic DNA.  
**Prerequisites:** Target size is distinguishable and recovery preserves sufficient intact DNA.  
**Useful when:** Targeted sequencing, optical mapping, complex-genome enrichment, or very high background.  
**Avoid when:** Target amount is extremely low and direct homology capture already works.  
**Sequence changes:** None.  
**Primer/PCR modification:** No.  
**Required materials/inventory:** PFGE and gentle large-DNA recovery.  
**Pre-experiment checks:** predicted fragment sizes, nearby genomic bands.  
**Validation needed:** recovered-fragment size/identity.  
**Limitations:** Additional manipulation can shear or lose long DNA.  
**Evidence grade:** A  
**Evidence summary:** CATCH-derived nanopore enrichment workflows use PFGE target isolation; original cloning deliberately avoided it when unnecessary.  
**Sources:** Gaber et al. 2018; Jiang et al. 2015.  
**Confidence:** High  
**AI decision insight:** If the primary problem is background rather than target scarcity, consider making PFGE preparative instead of merely diagnostic.

## Trick 9 — Use a BAC/large-insert vector rather than a high-copy routine plasmid

**Problem:** A large genomic insert assembles but cannot be stably maintained.  
**Maneuver:** Capture into a BAC or other vector with demonstrated large-insert stability.  
**Why it works:** BAC architectures and appropriate hosts are designed for long genomic inserts and lower copy burden.  
**Prerequisites:** BAC carries suitable selection and capture arms.  
**Useful when:** Tens-to-hundreds-kb targets are captured.  
**Avoid when:** Target is small and high-copy plasmid is stable/useful.  
**Sequence changes:** Vector backbone only.  
**Primer/PCR modification:** Capture-arm design.  
**Required materials/inventory:** BAC vector and compatible host.  
**Pre-experiment checks:** vector capacity, selectable marker, downstream transfer needs.  
**Validation needed:** insert size and stability across propagation.  
**Limitations:** BAC DNA yield is lower.  
**Evidence grade:** A/B  
**Evidence summary:** Founding CATCH used pCC1BAC-derived capture; BAC literature documents stable maintenance of very large inserts.  
**Sources:** Jiang et al. 2015/2016; Shizuya/BAC literature; Tao & Zhang 1998.  
**Confidence:** High  
**AI decision insight:** If the captured locus itself is large enough to become a propagation burden, treat vector replicon choice as part of capture design.

## Trick 10 — Use conditional BAC copy-up only after stable capture

**Problem:** A low-copy BAC is stable but yields too little DNA for downstream sequencing/manipulation.  
**Maneuver:** Use a conditional single-copy/high-copy BAC system so the clone is maintained low-copy and amplified only when needed.  
**Why it works:** It separates stability from preparative DNA yield.  
**Prerequisites:** Compatible conditional BAC/vector-host system.  
**Useful when:** A validated large clone will be repeatedly purified.  
**Avoid when:** Copy induction risks instability of a toxic/repetitive locus.  
**Sequence changes:** None to insert.  
**Primer/PCR modification:** No.  
**Required materials/inventory:** Conditional BAC/host.  
**Pre-experiment checks:** insert size/stability and vector induction mechanism.  
**Validation needed:** compare restriction/sequence integrity before and after copy-up.  
**Limitations:** Amplification may be insert-size/context dependent.  
**Evidence grade:** A  
**Evidence summary:** Conditionally amplifiable BACs were designed specifically to maintain >100-kb inserts stably and later increase DNA yield.  
**Sources:** Wild et al. 2002.  
**Confidence:** High  
**AI decision insight:** If BAC yield—not capture—is the bottleneck, consider copy-control rather than moving the insert to a higher-copy plasmid.

## Trick 11 — Shorten the capture if nonessential flanks are driving the size burden

**Problem:** A target approaches the low-efficiency size range because large nonessential flanks are included.  
**Maneuver:** Move guide boundaries inward while preserving all biologically required elements.  
**Why it works:** CATCH recovery decreases as the captured molecule becomes very large.  
**Prerequisites:** Functional boundaries can be defined.  
**Useful when:** Regulatory or intergenic flanks are larger than needed for the experiment.  
**Avoid when:** Native long-range context is the scientific target.  
**Sequence changes:** Final captured content is intentionally reduced.  
**Primer/PCR modification:** New guide pair and capture arms.  
**Required materials/inventory:** Alternative guides.  
**Pre-experiment checks:** annotation, regulatory elements, operon/BGC boundaries.  
**Validation needed:** exact retained sequence.  
**Limitations:** Incorrect biological boundary assumptions can remove essential context.  
**Evidence grade:** A/E  
**Evidence summary:** Original CATCH showed a clear size-dependent decline beyond its robust range; using smaller biologically sufficient targets is the direct design consequence.  
**Sources:** Jiang et al. 2015.  
**Confidence:** High  
**AI decision insight:** If nonessential sequence is pushing the target beyond ~large-BAC territory, consider redesigning the biological capture scope before changing enzymes.

## Trick 12 — Capture an oversized locus as independently verified blocks

**Problem:** The intact locus is too large for reliable one-step bacterial CATCH.  
**Maneuver:** Use separate guide pairs to retrieve adjacent blocks, verify them independently, then join them with a large-DNA assembly method.  
**Why it works:** It converts one very fragile capture into several higher-probability captures.  
**Prerequisites:** Blocks can be reassembled without losing required sequence/architecture.  
**Useful when:** One-step recovery is limited by size rather than internal sequence.  
**Avoid when:** Native physical phasing or unmodified long-range structure must be preserved directly.  
**Sequence changes:** Can remain unchanged.  
**Primer/PCR modification:** Multiple vector-arm/assembly-interface designs.  
**Required materials/inventory:** Multiple capture vectors or reusable recipient plus downstream assembly system.  
**Pre-experiment checks:** block boundaries, repeats, final assembly route.  
**Validation needed:** each block and final construct.  
**Limitations:** Adds hierarchy and validation.  
**Evidence grade:** E/A  
**Evidence summary:** Original CATCH identifies combined size burden as limiting; hierarchical large-DNA assembly is established in synthetic genomics.  
**Sources:** Jiang et al. 2015; large-DNA assembly literature.  
**Confidence:** Moderate-High  
**AI decision insight:** If the intact target exceeds the empirically robust capture range but can be reassembled, consider partitioning rather than repeatedly forcing one huge capture.

## Trick 13 — Switch to CRISPR–TAR for very large or complex-genome loci

**Problem:** Bacterial CATCH/Gibson gives poor recovery from complex eukaryotic genomic DNA or for very large loci.  
**Maneuver:** Pretreat source DNA with Cas9 at both locus boundaries and capture by homologous recombination into a TAR vector in yeast.  
**Why it works:** Cas9 creates free DNA ends close to TAR hooks, greatly increasing recombination efficiency.  
**Prerequisites:** Yeast/TAR infrastructure and hook design.  
**Useful when:** Complex-genome targets, native regulatory regions, or very large loci are required.  
**Avoid when:** A straightforward microbial BAC CATCH route already works.  
**Sequence changes:** None to target.  
**Primer/PCR modification:** TAR hooks and guide design.  
**Required materials/inventory:** TAR/YAC or YAC/BAC vector, yeast host, Cas9 guides.  
**Pre-experiment checks:** hook uniqueness, guide distance, off-targets within locus.  
**Validation needed:** TAR junctions plus large-region identity.  
**Limitations:** More specialized host handling and longer workflow.  
**Evidence grade:** A  
**Evidence summary:** Cas9 pretreatment increased TAR target-positive colony fractions dramatically, and updated protocols report isolation of loci up to hundreds of kb.  
**Sources:** Lee et al. 2015; Kouprina et al. 2021.  
**Confidence:** High  
**AI decision insight:** If the locus is very large or comes from a complex genome, consider changing the capture host to yeast while keeping CRISPR boundary generation.

## Trick 14 — Put Cas9 cuts close to TAR hooks

**Problem:** Standard TAR yields many irrelevant clones because the homologous hook sequence is far from a free genomic DNA end.  
**Maneuver:** Choose Cas9 cuts close to the 5′ and 3′ hook boundaries.  
**Why it works:** Yeast HR is strongly stimulated when homologous target sequences lie near free DNA ends.  
**Prerequisites:** Suitable guide sites near both hooks.  
**Useful when:** TAR specificity/efficiency is low.  
**Avoid when:** A near-hook guide has problematic internal off-target cleavage.  
**Sequence changes:** None.  
**Primer/PCR modification:** TAR hook sequence may remain unchanged if cut is just outside it.  
**Required materials/inventory:** Guide pairs.  
**Pre-experiment checks:** guide distance to hook and uniqueness.  
**Validation needed:** target-positive TAR clones.  
**Limitations:** Exact optimal distance is context dependent.  
**Evidence grade:** A  
**Evidence summary:** CRISPR–TAR was developed specifically because DSBs near the targeting sequences make the locus much more recombinogenic.  
**Sources:** Lee et al. 2015; Kouprina et al. 2021.  
**Confidence:** High  
**AI decision insight:** If TAR hooks are correct but capture is rare, move the physical DNA ends closer to the hooks with CRISPR rather than lengthening hooks first.

## Trick 15 — Switch from Gibson to ExoCET/RecET when empty-vector background dominates

**Problem:** Cas cleavage works, but Gibson direct capture from complex genomic DNA yields excessive empty vector or low specificity.  
**Maneuver:** Retain programmable excision but use an ExoCET/RecET recombination layer for capture.  
**Why it works:** The selection/recombination mechanism differs from in-vitro Gibson and can be more effective for some direct-cloning contexts.  
**Prerequisites:** RecET-compatible host/vector workflow.  
**Useful when:** Joining chemistry—not target excision—is clearly the weak layer.  
**Avoid when:** Gibson works cleanly and simpler.  
**Sequence changes:** Can remain unchanged.  
**Primer/PCR modification:** Homology-arm architecture may need recompilation.  
**Required materials/inventory:** ExoCET/RecET system.  
**Pre-experiment checks:** homology arms, host genotype, vector background.  
**Validation needed:** insert identity.  
**Limitations:** Adds recombineering infrastructure.  
**Evidence grade:** A/C  
**Evidence summary:** ExoCET studies directly compared complex-genome capture and reported problematic empty-vector background with Gibson in their assay.  
**Sources:** Fu et al. 2018 ExoCET.  
**Confidence:** Moderate-High  
**AI decision insight:** If cleavage is proven but Gibson produces mostly empty vector, change the capture chemistry rather than redesigning guides first.

## Trick 16 — Use CAPTURE for high-GC/repeat-rich microbial BGCs

**Problem:** A large high-GC or repeat-containing BGC is released successfully but Gibson-based CATCH is inefficient.  
**Maneuver:** Use programmable Cas12a excision with Cre/lox-mediated in-vivo circularization (CAPTURE).  
**Why it works:** It avoids making long high-GC DNA depend on Gibson assembly as the critical joining step.  
**Prerequisites:** CAPTURE vector/Cre-lox infrastructure and suitable Cas12a PAMs.  
**Useful when:** Actinomycete-like high-GC BGCs or repeats challenge Gibson.  
**Avoid when:** Canonical CATCH is already efficient.  
**Sequence changes:** Capture-vector recombination-site consequences depend on architecture.  
**Primer/PCR modification:** Guide/vector design changes.  
**Required materials/inventory:** Cas12a/crRNA, Cre/lox capture system.  
**Pre-experiment checks:** PAMs, repeat structure, lox/vector compatibility.  
**Validation needed:** complete BGC architecture.  
**Limitations:** Different infrastructure and recombination-site logic.  
**Evidence grade:** A  
**Evidence summary:** CAPTURE was validated on numerous BGCs, including large high-GC and repeat-containing targets, and explicitly positioned as a rescue for limitations of Gibson-based CATCH.  
**Sources:** Enghiad et al. 2021 Nature Communications.  
**Confidence:** High  
**AI decision insight:** If high GC is breaking the joining layer rather than the CRISPR cut, consider a recombination-based capture chemistry.

## Trick 17 — Use Cas12a + ligation-style CAT-FISHING when direct ligation is preferable

**Problem:** Very large high-GC targets remain poor substrates for Gibson.  
**Maneuver:** Use paired Cas12a cuts in HMW genomic DNA and directly ligate the released fragment into a BAC-compatible vector.  
**Why it works:** The capture no longer depends on long homology annealing/polymerase fill-in.  
**Prerequisites:** Suitable Cas12a sites and compatible end/vector design.  
**Useful when:** >100-kb high-GC microbial BGC capture is required.  
**Avoid when:** Gibson CATCH is simpler and already validated.  
**Sequence changes:** Depends on ligation/end architecture.  
**Primer/PCR modification:** Vector-end design rather than Gibson homology.  
**Required materials/inventory:** Cas12a/crRNAs, ligase, BAC.  
**Pre-experiment checks:** PAMs, end compatibility, internal cut sites.  
**Validation needed:** full large-insert identity.  
**Limitations:** Different end chemistry and guide constraints.  
**Evidence grade:** A  
**Evidence summary:** CAT-FISHING has been demonstrated for high-GC large BGCs, including targets larger than typical robust CATCH captures.  
**Sources:** Liang et al. 2022; STAR Protocols 2023.  
**Confidence:** High  
**AI decision insight:** If Gibson is the dominant high-GC bottleneck, consider retaining CRISPR excision while switching the circularization step to ligation.

## Trick 18 — Change nuclease when PAM grammar is the limiting layer

**Problem:** SpCas9 has no useful PAM near one capture boundary.  
**Maneuver:** Evaluate Cas12a or another characterized programmable nuclease with a different PAM/cut geometry.  
**Why it works:** The biological target does not require Cas9 specifically; it requires programmable flanking cleavage.  
**Prerequisites:** Alternative nuclease is compatible with source DNA and downstream capture chemistry.  
**Useful when:** Cas9 would force excessive flanking sequence or impossible boundaries.  
**Avoid when:** Cas9 guides are already strong and convenient.  
**Sequence changes:** Target unchanged; physical fragment ends move.  
**Primer/PCR modification:** Capture arms/end design must be recompiled.  
**Required materials/inventory:** Alternative nuclease/crRNA.  
**Pre-experiment checks:** PAM scan, cut geometry, internal sites.  
**Validation needed:** cleavage pattern.  
**Limitations:** Enzyme-specific off-target/activity rules differ.  
**Evidence grade:** A/E  
**Evidence summary:** CAPTURE and CAT-FISHING demonstrate that Cas12a can perform the same programmable-excision role in large-DNA capture.  
**Sources:** Enghiad et al. 2021; Liang et al. 2022/2023.  
**Confidence:** High  
**AI decision insight:** If Cas9 PAM availability—not target biology—is the problem, change nuclease before changing the locus.

## Trick 19 — Use CATCH as an enrichment method and skip cloning entirely

**Problem:** The scientific goal is to sequence/map a long locus rather than maintain it as a plasmid.  
**Maneuver:** Excise and enrich the target with CRISPR/PFGE, then route directly to nanopore sequencing or optical mapping.  
**Why it works:** The vector, assembly and bacterial transformation layers are unnecessary if a physical target molecule is the endpoint.  
**Prerequisites:** Downstream platform accepts recovered HMW DNA.  
**Useful when:** Structural variants, long haplotypes or locus characterization are the goal.  
**Avoid when:** A reusable functional clone is required.  
**Sequence changes:** None.  
**Primer/PCR modification:** No cloning primers; guide design only.  
**Required materials/inventory:** HMW DNA, CRISPR, PFGE/target recovery, sequencing/mapping platform.  
**Pre-experiment checks:** target size and enrichment requirements.  
**Validation needed:** read mapping/coverage/structural confirmation.  
**Limitations:** Consumes target DNA and does not create a reusable clone.  
**Evidence grade:** A  
**Evidence summary:** CATCH was adapted to isolate large human and microbial targets for nanopore sequencing and optical genome analysis.  
**Sources:** Gaber et al. 2018 and related CATCH enrichment work.  
**Confidence:** High  
**AI decision insight:** If the downstream question is purely analytical, remove cloning from the route instead of treating it as mandatory.

## Trick 20 — Use direct sequencing as a diagnostic when cloning repeatedly fails

**Problem:** It is unclear whether failure occurs at CRISPR cleavage or downstream capture.  
**Maneuver:** Confirm the released target by PFGE and/or direct long-read sequencing before changing guides.  
**Why it works:** Demonstrating the correct intact fragment isolates the problem to assembly/transformation/propagation.  
**Prerequisites:** Enough target DNA for diagnostic analysis.  
**Useful when:** Repeated no-colony experiments are expensive.  
**Avoid when:** Diagnostic sampling would consume irreplaceable material.  
**Sequence changes:** None.  
**Primer/PCR modification:** No.  
**Required materials/inventory:** PFGE or long-read sequencing access.  
**Pre-experiment checks:** expected fragment map.  
**Validation needed:** diagnostic mapping.  
**Limitations:** Adds cost and may require extra sample.  
**Evidence grade:** E/A  
**Evidence summary:** CATCH sequencing workflows show the released fragment can be analyzed independently of cloning; using this as failure-layer discrimination is the direct practical consequence.  
**Sources:** Jiang et al. 2015; Gaber et al. 2018.  
**Confidence:** High  
**AI decision insight:** If cleavage cannot be distinguished from cloning failure, verify the physical target independently before redesigning the entire workflow.

## Trick 21 — Use a stable/recombination-reduced propagation host for repeat-rich captures

**Problem:** Correctly captured genomic DNA rearranges during bacterial propagation.  
**Maneuver:** Move the BAC/recombinant into a host chosen for repeat stability and lower recombination.  
**Why it works:** Post-capture rearrangement is a host-maintenance problem, not a capture-end problem.  
**Prerequisites:** Host supports the vector replicon/selection.  
**Useful when:** Target contains direct/inverted repeats or unstable viral/regulatory sequences.  
**Avoid when:** Standard BAC host already preserves the construct.  
**Sequence changes:** None intended.  
**Primer/PCR modification:** No.  
**Required materials/inventory:** Stable E. coli strain.  
**Pre-experiment checks:** vector-host compatibility, repeat map.  
**Validation needed:** compare large-fragment fingerprints across passages.  
**Limitations:** Some loci remain intrinsically unstable.  
**Evidence grade:** B/C  
**Evidence summary:** Addgene and BAC literature document strong host effects on repetitive plasmid stability; large-insert studies demonstrate host dependence.  
**Sources:** Addgene stable-strain guidance; Tao & Zhang 1998; BAC stability literature.  
**Confidence:** Moderate-High  
**AI decision insight:** If a clone is correct immediately after capture but changes on passage, change the maintenance host before recapturing the locus.

## Trick 22 — Build downstream transfer functions into the capture vector

**Problem:** A captured BGC/locus must later be moved to another organism or integration site.  
**Maneuver:** Start with a BAC/shuttle vector already carrying the required transfer, integration or alternate-host replication functions.  
**Why it works:** It avoids subcloning a fragile large insert after capture.  
**Prerequisites:** Vector functions do not interfere with capture or stability.  
**Useful when:** Heterologous expression or host transfer is already planned.  
**Avoid when:** A minimal BAC is needed for maximum stability.  
**Sequence changes:** Vector architecture only.  
**Primer/PCR modification:** Capture arms.  
**Required materials/inventory:** Shuttle/integrative BAC or BIBAC.  
**Pre-experiment checks:** host range, selection, integrase/oriT/ARS functions.  
**Validation needed:** large-insert integrity before/after transfer.  
**Limitations:** Larger/more complex vector can create its own stability constraints.  
**Evidence grade:** A/B  
**Evidence summary:** Large-insert BAC/BIBAC vectors have been engineered with transfer/integration functions; CRISPR–TAR vectors likewise combine YAC and BAC cassettes to avoid retrofitting.  
**Sources:** large-BAC vector studies; Kouprina et al. 2021.  
**Confidence:** High  
**AI decision insight:** If the captured locus has a known downstream host, consider solving transfer architecture before capture rather than subcloning later.

## Trick 23 — Validate internal structure, not just the two capture junctions

**Problem:** Both vector–insert junctions are correct but the huge insert contains an internal deletion/rearrangement.  
**Maneuver:** Add whole-insert validation: PFGE/restriction fingerprinting, tiled PCR, long-read sequencing, or equivalent coverage.  
**Why it works:** Junction assays only prove the ends.  
**Prerequisites:** Analytical access appropriate to insert size.  
**Useful when:** Captured DNA contains repeats, long clusters or will be used functionally.  
**Avoid when:** Never—validation depth can scale with project risk.  
**Sequence changes:** None.  
**Primer/PCR modification:** Optional diagnostic primers.  
**Required materials/inventory:** PFGE, restriction analysis, long-read sequencing or tiling assays.  
**Pre-experiment checks:** predicted digest/map.  
**Validation needed:** internal identity plus both junctions.  
**Limitations:** Full sequencing can be costly.  
**Evidence grade:** B/A  
**Evidence summary:** Original CATCH combined junction PCR with PFGE sizing; large-DNA cloning literature emphasizes internal stability validation.  
**Sources:** Jiang et al. 2015; BAC stability literature.  
**Confidence:** High  
**AI decision insight:** If the insert is too large to be inferred from two endpoints, require at least one orthogonal whole-insert validation.

## Trick 24 — Treat CRISPR excision as reusable routing metadata, not a commitment to one capture chemistry

**Problem:** A project keeps redesigning guides whenever Gibson/CATCH fails.  
**Maneuver:** Preserve a validated guide pair and recompile only the capture layer: Gibson, TAR, RecET, Cre/lox, ligation, or sequencing.  
**Why it works:** Guide pair defines the desired physical fragment; downstream methods solve a different problem.  
**Prerequisites:** Cas cleavage is experimentally validated and the released fragment is intact.  
**Useful when:** Failure is clearly after cleavage.  
**Avoid when:** Guide pair itself creates poor/incorrect fragment boundaries.  
**Sequence changes:** Can remain unchanged.  
**Primer/PCR modification:** Capture-vector interfaces may change by method.  
**Required materials/inventory:** Alternative capture system.  
**Pre-experiment checks:** compatibility of released ends with the new route.  
**Validation needed:** method-specific final construct/analysis.  
**Limitations:** Each route has its own host/vector constraints.  
**Evidence grade:** A/E  
**Evidence summary:** CATCH, CRISPR–TAR, CAPTURE, CAT-FISHING and CATCH sequencing all use programmable cleavage as the common layer while changing downstream handling.  
**Sources:** Jiang et al. 2015; Lee et al. 2015; Enghiad et al. 2021; Liang et al. 2022/2023; Gaber et al. 2018.  
**Confidence:** High  
**AI decision insight:** Once the desired fragment is proven to be released intact, change the downstream capture layer before discarding a good guide design.

---

# Pre-experiment predictors

## 1. Exact cut-coordinate simulation

For every guide:

- identify PAM;
- calculate nuclease cut coordinate;
- reconstruct the actual released fragment;
- report final target length;
- compare with desired biological boundaries.

## 2. PAM/boundary feasibility

Search a configurable flank window around each biological boundary and rank guides by:

- distance from desired boundary;
- predicted activity;
- uniqueness;
- whether any strong match occurs inside the target.

## 3. Off-target topology

For cloning, distinguish:

- off-target **inside the target** — potentially catastrophic;
- off-target outside the target — may increase genomic fragmentation/background;
- generic editing off-target risk — not biologically mutagenic here because cleavage is in vitro.

## 4. Repeat-aware boundary scan

Flag:

- repeated guide targets;
- duplicated vector-homology arms;
- internal repeats likely to rearrange during propagation.

## 5. Target-size risk

Compare target length against:

- original CATCH empirical range;
- chosen capture chemistry;
- vector capacity;
- transformation host;
- alternative TAR/Cas12a routes.

Do not encode a hard universal cutoff.

## 6. GC-window analysis

Calculate local and whole-target GC and use it mainly to predict:

- joining/assembly difficulty;
- secondary structure;
- propagation risk.

Cas cleavage and capture chemistry should be scored separately.

## 7. Capture-vector compatibility

Check:

- replicon/copy number;
- selectable marker;
- homology-arm sequence;
- vector linearization;
- downstream-host transfer modules.

## 8. HMW DNA feasibility

Estimate whether ordinary genomic extraction is sufficient or whether agarose-block preparation is warranted.

## 9. Fragment-background model

Enumerate other Cas-generated fragments and assess whether any share enough homology with the capture vector to become plausible false products.

## 10. Final-plasmid stability model

Flag:

- repeats;
- toxic genes;
- large operons/BGCs;
- high copy incompatibility;
- known unstable sequence classes.

## 11. Validation design before capture

Pre-design:

- left junction assay;
- right junction assay;
- internal/tiled assays;
- PFGE or restriction fingerprint;
- long-read sequencing if warranted.

---

# Things an AI might overlook

- The most fragile “reagent” in CATCH is often the **physical genomic DNA**, not Cas9.
- Agarose plugs protect DNA from shear; they are part of the method's reasoning, not cosmetic protocol baggage.
- The biological locus boundary and nuclease cut boundary can differ.
- A nearby outside PAM can create a perfectly valid intermediate.
- Capture-vector homology must follow the **actual cut**, not an annotation coordinate.
- Off-target logic differs between in-vitro capture and living-cell editing.
- Guide orientation is less important than guide activity/cut location in the original CATCH data.
- PFGE can be **diagnostic without being preparative**.
- Direct homology capture from a genomic mixture can preserve more scarce target DNA than gel purification.
- High GC can break Gibson even when Cas cleavage is successful.
- “CATCH failure” can actually be a Gibson, electroporation, BAC or propagation failure.
- The guide pair can be retained while the capture chemistry changes.
- CRISPR–TAR turns the same programmable boundary idea into a much larger/complex-genome capture route.
- Cas12a can expand the boundary/PAM option space and support non-Gibson capture.
- A capture vector can be designed for the **next host** before the locus is captured.
- Stable low-copy maintenance and high DNA yield are conflicting needs that conditional-copy BACs can decouple.
- A 100-kb junction-positive clone is not validated by two PCRs.
- If the endpoint is sequencing or structural analysis, cloning may be unnecessary.

---

# Potential deterministic capabilities / software

## 1. CRISPick

**Calculation added:** Current guide selection/ranking for several CRISPR nucleases and reference genomes.  
**Why generic sequence search is insufficient:** A guide must satisfy nuclease PAM/activity rules, not merely exact complementarity.  
**Open source:** Web service; source availability not established here.  
**Validation evidence:** Broad Institute tool backed by current guide-ranking work.  
**Maintenance status:** Active; site reports updates through June 2026.  
**CATCH-specific limitation:** It is optimized primarily for editing/screening contexts, so an AI still must separately optimize **cut distance from capture boundary** and off-targets within the target fragment.

## 2. Cas-OFFinder

**Calculation added:** Fast genome-scale search for potential CRISPR off-target sites with configurable PAM/mismatch rules.  
**Why generic BLAST is insufficient:** It is designed around CRISPR PAM and mismatch logic.  
**Open source:** Yes, BSD-licensed.  
**Validation evidence:** Peer-reviewed Bioinformatics publication.  
**Maintenance status:** Public repository remains available; repository warns that Cas-OFFinder 3 is not production-ready and recommends the latest v2 for production.  
**CATCH-specific use:** Rank off-targets inside the intended captured interval separately from generic genome-wide sites.

## 3. BLAT / BLAST / whole-genome alignment

**Calculation added:** Confirms guide and homology-arm uniqueness in the exact reference/strain.  
**Why guide scorers alone are insufficient:** Captured loci can contain paralogs, repeats, structural variants and strain-specific differences.  
**Open source:** Implementations vary.  
**Validation evidence:** Standard sequence-analysis infrastructure.  
**Maintenance status:** Active.

## 4. NEBcutter / SnapGene / ApE-style large-plasmid mapping

**Calculation added:** Capture-vector annotation, restriction map, arm placement, predicted plasmid size and diagnostic digest design.  
**Why generic CRISPR tools are insufficient:** They do not model BAC vector architecture or final construct identity.  
**Open source:** ApE is freely distributed; SnapGene/NEBcutter are proprietary/web tools.  
**Validation evidence:** Established molecular-cloning tools.  
**Maintenance status:** Current; ApE official site listed v3.1.10.1 in August 2026.

## 5. Missing capability — CATCH boundary compiler

Input:

- reference genome;
- desired biological interval;
- nuclease inventory;
- acceptable extra-flank limits.

Output:

- candidate guide pairs;
- exact released fragment coordinates;
- target length;
- vector homology arms;
- internal off-target warnings;
- alternate Cas9/Cas12a routes.

Generic guide-design software does not perform this end-to-end calculation.

## 6. Missing capability — large-DNA route comparator

For a released fragment, score candidate capture layers:

- Gibson/HiFi;
- TAR;
- RecET/ExoCET;
- Cre/lox CAPTURE;
- ligation/CAT-FISHING;
- direct sequencing.

Inputs should include:

- target size;
- GC;
- repeats;
- host/vector inventory;
- desired downstream host;
- whether a reusable clone is actually required.

## 7. Missing capability — HMW integrity / PFGE plan generator

Given genome size and target size, predict useful PFGE QC bands and whether preparative PFGE is likely to help or only waste material.

## 8. Missing capability — large-clone validation planner

Automatically propose orthogonal checks proportional to insert length:

- both junctions;
- internal tiled landmarks;
- predicted restriction fingerprint;
- PFGE size;
- long-read coverage.

---

# Contradictory / uncertain evidence

## Guide orientation

The original CATCH study found no important difference between opposite sgRNA orientations for a tested target.

This should not become “orientation never matters.” Alternate nucleases and downstream chemistries can generate different end requirements. The supported conclusion is narrower:

> For canonical SpCas9/Gibson CATCH, guide **position/activity** is more important than simply which strand the PAM lies on.

## PFGE is required versus optional

Both statements appear in the literature because “CATCH” has been adapted to different endpoints.

- Founding **cloning** CATCH did not require preparative PFGE target purification; PFGE was used as cleavage QC.
- CATCH-derived **sequencing enrichment** workflows use PFGE to physically isolate the target.

The correct representation is task-dependent, not contradictory.

## Size limit

The founding study robustly cloned up to 100 kb, recovered one 150-kb construct with difficulty, and failed at 200 kb in its setup.

This is **not** a biochemical upper limit for CRISPR-assisted capture in general:

- CRISPR–TAR captures substantially larger loci;
- CAT-FISHING and CAPTURE extend performance for large/high-GC microbial fragments.

Therefore an AI should model size as a rising burden specific to the combined route rather than a universal cutoff.

## High-GC compatibility

Original CATCH successfully captured a 36-kb high-GC Streptomyces cluster, showing high GC does not make CATCH impossible.

Later comparisons argue that **large** high-GC targets are a particular weakness of Gibson-based CATCH and motivate CAPTURE/CAT-FISHING.

These are compatible if target size and joining layer are considered together.

## Gibson versus alternative capture methods

ExoCET authors reported high empty-vector background with Gibson in their direct-cloning assay, whereas founding CATCH used Gibson successfully.

This likely reflects different source DNA, vector preparation and capture context. It should not be represented as “Gibson is poor for direct cloning” universally.

## Off-target scoring

Modern editing-oriented guide scores are useful but do not exactly match CATCH priorities. In CATCH, a rare off-target outside the target is often less consequential than a moderate off-target **inside the target interval** that destroys the desired molecule.

---

# Research gaps

1. There is no standardized modern benchmark comparing CATCH, CRISPR–TAR, ExoCET, CAPTURE and CAT-FISHING on the same loci.
2. The interaction between target size, GC, repeat burden and capture chemistry is incompletely quantified.
3. Modern high-fidelity Gibson/HiFi formulations have not been systematically re-benchmarked against the original CATCH size series.
4. Guide-design tools do not optimize directly for **capture-boundary quality**.
5. A strain-aware off-target tool that prioritizes internal-target destruction over generic genome-wide off-targets would be valuable.
6. Mechanical-shear risk is rarely integrated computationally into cloning route selection.
7. BAC host/vector choice remains under-modeled relative to cleavage design.
8. Full-length long-read validation of captured BACs should be more routinely benchmarked against PFGE + sparse PCR.
9. Conditional-copy BAC behavior with diverse captured BGCs/loci needs more systematic modern data.
10. Cas12a versus Cas9 boundary choice has not been comprehensively benchmarked for the same large targets.
11. Direct capture of long eukaryotic genomic regions into bacterial vectors remains less generally robust than microbial CATCH or CRISPR–TAR.
12. There is little rigorous forum-grade troubleshooting evidence beyond primary protocols; most useful practical knowledge remains concentrated in method papers and large-DNA handling literature.

---

# Full sources

1. **Jiang W, Zhao X, Gabrieli T, Lou C, Ebenstein Y, Zhu TF.** Cas9-Assisted Targeting of CHromosome segments CATCH enables one-step targeted cloning of large gene clusters. *Nature Communications*. 2015;6:8101. DOI: 10.1038/ncomms9101.  
   https://www.nature.com/articles/ncomms9101

2. **Jiang W, Zhu TF.** Targeted isolation and cloning of 100-kb microbial genomic sequences by Cas9-assisted targeting of chromosome segments. *Nature Protocols*. 2016;11:960–975. PMID 27101517.  
   https://www.nature.com/articles/nprot.2016.055

3. **Gaber R et al.** Selective nanopore sequencing of human BRCA1 by Cas9-assisted targeting of chromosome segments (CATCH). 2018. PMCID PMC6101500.  
   https://pmc.ncbi.nlm.nih.gov/articles/PMC6101500/

4. **Lee NC et al.** Highly efficient CRISPR/Cas9-mediated TAR cloning of genes and chromosomal loci from complex genomes in yeast. *Nucleic Acids Research*. 2015;43(8):e55.  
   https://academic.oup.com/nar/article/43/8/e55/2414177

5. **Kouprina N et al.** Highly Selective, CRISPR/Cas9-Mediated Isolation of Genes and Genomic Loci from Complex Genomes by TAR Cloning in Yeast. *Current Protocols*. 2021. PMID 34370406.  
   https://pmc.ncbi.nlm.nih.gov/articles/PMC8363120/

6. **Kouprina/Larionov group.** Selective isolation of large segments from individual microbial genomes and environmental DNA samples using TAR cloning in yeast. *Nature Protocols*. 2020. PMID 32005981.  
   https://pubmed.ncbi.nlm.nih.gov/32005981/

7. **Fu J et al.** ExoCET: exonuclease in vitro assembly combined with RecET recombination for highly efficient direct DNA cloning from complex genomes. *Nucleic Acids Research*. 2018.  
   https://pmc.ncbi.nlm.nih.gov/articles/PMC5861427/

8. **Enghiad B et al.** Cas12a-assisted precise targeted cloning using in vivo Cre-lox recombination. *Nature Communications*. 2021.  
   https://www.nature.com/articles/s41467-021-21275-4

9. **Liang et al.** Activating cryptic biosynthetic gene cluster through a CRISPR–Cas12a-mediated direct cloning approach / CAT-FISHING. 2022.  
   https://pmc.ncbi.nlm.nih.gov/articles/PMC8989516/

10. **An in vitro CRISPR-Cas12a-mediated protocol for direct cloning of large DNA fragments.** *STAR Protocols*. 2023. PMCID PMC10362190.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC10362190/

11. **A CRISPR-Cas9-Mediated Large-Fragment Assembly Method for Cloning Genomes and Biosynthetic Gene Cluster.** *Microorganisms*. 2024;12:1462.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC11279360/

12. **Recent advances in the direct cloning of large natural product biosynthetic gene clusters.** Review.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC11611023/

13. **Heterologous expression-facilitated natural products' discovery in actinomycetes.** Review/comparison of CATCH and other BGC capture methods.  
    https://academic.oup.com/jimb/article/46/3-4/415/5997222

14. **Kroll E et al.** Streamlined preparation of genomic DNA in agarose plugs for pulsed-field gel electrophoresis. 2019. PMCID PMC6706164.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC6706164/

15. **Bae S, Park J, Kim JS.** Cas-OFFinder: a fast and versatile algorithm that searches for potential off-target sites of Cas9 RNA-guided endonucleases. *Bioinformatics*. 2014;30(10):1473–1475.  
    https://academic.oup.com/bioinformatics/article/30/10/1473/267560  
    Source: https://github.com/snugel/cas-offinder

16. **Broad Institute.** CRISPick guide-design portal. Current update reported 2026-06-15.  
    https://portals.broadinstitute.org/gppx/crispick/public

17. **Tao Q, Zhang HB.** Cloning and stable maintenance of DNA fragments over 300 kb in *E. coli* with conventional plasmid-based vectors. *Nucleic Acids Research*. 1998.  
    https://academic.oup.com/nar/article/26/21/4901/1111945

18. **Wild J et al.** Conditionally amplifiable BACs: switching from single-copy to high-copy vectors and genomic clones. *Genome Research*. 2002. PMID 12213781.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC186656/

19. **A pair of new BAC and BIBAC vectors that facilitate BAC/BIBAC library construction and intact large genomic DNA insert exchange.** 2011.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC3213141/

20. **Addgene.** Preventing recombination / stable-strain guidance for repetitive plasmids.  
    https://blog.addgene.org/preventing-viral-plasmid-recombination

21. **Addgene.** General cloning guidance for large final plasmids and electrocompetent cells.  
    https://www.addgene.org/protocols/subcloning/

22. **ApE — A plasmid Editor.** Current official site; v3.1.10.1 dated 2026-08-10.  
    https://jorgensen.biology.utah.edu/wayned/ape/

23. **SnapGene.** Restriction/cloning simulation documentation.  
    https://www.snapgene.com/series/simulate-restriction-cloning

24. **Bioprospecting Through Cloning of Whole Natural Product Biosynthetic Gene Clusters.** Review. 2020.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC7290108/

25. **CaBagE: A Cas9-based Background Elimination strategy for targeted, long-read DNA sequencing.** *PLOS One*. 2020.  
    https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0241253

26. **NEB / general large-DNA and molecular cloning technical resources** used for enzyme/vector cross-checking.

27. **Targeted ResearchGate/forum searches** for CATCH no-colony, large-DNA shearing, guide failure, and Gibson background. These searches mainly repeated primary-source failure modes; no quantitative recommendation in this report relies on an untriangulated anecdote.

---

# Exhaustiveness

Before finishing, deliberate searches were performed for:

- canonical CATCH mechanism;
- original 2015 paper and 2016 protocol;
- guide design and guide orientation;
- off-target cleavage and capture-boundary placement;
- agarose-plug HMW DNA preparation;
- mechanical shearing and PFGE troubleshooting;
- preparative versus diagnostic PFGE;
- direct Gibson capture without target purification;
- BAC and conditional-copy BAC vectors;
- large-insert transformation and propagation;
- target-size failure above 100 kb;
- high-GC BGCs;
- repeat-rich capture;
- CRISPR–TAR;
- ExoCET/RecET alternatives;
- CAPTURE;
- CAT-FISHING;
- Cas9 versus Cas12a;
- targeted nanopore/optical-mapping CATCH;
- downstream shuttle/integrative BAC architecture;
- software for guide/off-target design;
- clone validation and long-read confirmation;
- forum/ResearchGate troubleshooting;
- old versus modern large-DNA capture variants.

Additional searches increasingly repeated the same route-changing concepts: **preserve HMW DNA, select high-quality flanking cuts, compile the vector to the actual physical ends, use PFGE only when its diagnostic or enrichment value exceeds its handling cost, and treat Gibson/TAR/RecET/Cre-lox/ligation/sequencing as interchangeable downstream modules around a validated programmable-excision step.**

> **Core design-space conclusion:** CRISPR-assisted DNA capture should be modeled as two separable decisions—**how to release the exact long DNA fragment intact, and how to recover/use that fragment afterward**. An AI that fuses those decisions into a single “CATCH protocol” will miss many of the strongest rescue and bypass routes.
