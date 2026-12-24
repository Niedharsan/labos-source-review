# Yeast Homologous Recombination / TAR Cloning — Practical-Reasoning Research Report

**Methodology:** Saccharomyces cerevisiae homologous-recombination cloning, gap repair, DNA Assembler, and Transformation-Associated Recombination (TAR) cloning  
**Research date:** 2026-08-15  
**Research objective:** Expand a molecular-design AI's option space beyond basic yeast gap-repair cloning, emphasizing large-DNA capture, TAR hook design, vector-borne ARS rescue, CRISPR-assisted capture, oligo bridging, universal yeast-cloning cassettes, BAC/YAC shuttle architectures, multi-fragment pathway assembly, repeat-aware boundary movement, source-DNA quality, and transfer of yeast-assembled constructs into bacterial or other hosts.  
**Sources reviewed for retained synthesis:** 30+ distinct retained sources, plus additional ResearchGate/forum searches for saturation and troubleshooting discovery.  
**Source-class breakdown (retained):** 17 primary/method/comparative papers; 5 authoritative reviews/protocols; 3 nonprofit/community resources; 4 software/design resources; specialist discussion searches used only for anecdotal triangulation.  
**Distinct structured tricks/workarounds:** 24

## Scope

This report covers two overlapping but distinct uses of yeast homologous recombination:

1. **Yeast gap-repair / in-vivo assembly:** linear vector plus one or more overlapping DNA fragments are cotransformed into *S. cerevisiae*, which reconstructs a circular plasmid or integrated construct by homologous recombination.
2. **TAR cloning:** a vector carrying one or two sequence-specific targeting “hooks” captures a selected chromosomal region directly from genomic DNA, often as a large YAC/BAC-like molecule.

Also included are:
- DNA Assembler and related multi-fragment pathway methods;
- oligonucleotide/linker-mediated bridging of unrelated fragments;
- AGAP-style universal yeast-cloning cassettes;
- CRISPR-assisted TAR capture;
- direct capture of biosynthetic gene clusters;
- BAC/YAC shuttle recovery and downstream transfer;
- large-DNA iterative assembly in yeast.

The central design question is:

> Can yeast's native recombination machinery replace a difficult in-vitro assembly, subcloning, or long-fragment PCR step—and what vector, homology, source-DNA, host, and validation choices make that route reliable?

## Canonical mechanism

### Gap-repair / in-vivo assembly

A linearized plasmid and one or more DNA fragments sharing terminal homology are cotransformed into yeast. Double-strand-break repair pathways recognize homologous sequence and recombine the fragments into a circular replicating plasmid or into a chromosomal locus. The homology can be native or added by PCR primers/oligonucleotide linkers.

### TAR cloning

A TAR vector contains:
- yeast replication/segregation elements or an appropriate vector-borne origin strategy;
- a selectable marker;
- one or two targeting hooks homologous to the ends of the desired genomic region;
- often bacterial propagation elements for later recovery.

The TAR vector is linearized so the hooks are exposed. High-molecular-weight genomic DNA and the linearized vector are cotransformed into yeast. Homologous recombination between the hooks and the genomic target captures the desired chromosome segment as a circular recombinant molecule.

## Hidden constraints

1. **Yeast assembly needs a yeast-propagatable molecule.** An ordinary bacterial vector is not automatically selectable/replicable in yeast.
2. **AGAP/YCC-style cassettes can make a non-yeast vector temporarily yeast-compatible.**
3. **TAR capture depends on both recombination specificity and physical preservation of the source DNA.**
4. **Genomic DNA shearing can impose an upper practical capture-size limit even when recombination chemistry is capable of more.**
5. **Hook uniqueness is critical.** Repeated hooks can capture the wrong locus or create multiple valid products.
6. **One hook can sometimes be a common repeat while the other is locus-specific**, but this increases the need for target-specific screening/selection logic.
7. **Old TAR implementations depended on the captured genomic fragment containing a yeast ARS-like sequence.**
8. **Vector-borne ARS systems remove that target-genome requirement**, but can increase vector self-circularization background unless paired with appropriate selection logic.
9. **Non-homologous end joining can generate background TAR clones.**
10. **Positive/negative selection can convert low target frequency into a much cleaner recoverable population.**
11. **CRISPR cleavage of genomic DNA near target boundaries can substantially increase target-positive recovery.**
12. **The source DNA does not need to be PCR-amplified.** That is a major advantage for very large or repeat-rich regions.
13. **PCR-generated subfragments can still be assembled in yeast when direct capture is unnecessary.**
14. **Homology arms are movable.** The biological boundary need not be the recombination boundary.
15. **Synthetic oligonucleotide linkers can bridge fragments that otherwise share no homology.**
16. **Bridge oligos can also carry new sequence such as tags or restriction sites.**
17. **Multi-fragment assembly is powerful but wrong-order products increase when overlaps are repeated or non-orthogonal.**
18. **Yeast is both the assembly enzyme and the propagation host.** DNA toxicity, recombination instability, and copy number affect the usable route.
19. **Large constructs can rearrange during yeast propagation.**
20. **BAC/YAC shuttle vectors must be compatible with both the assembly host and the downstream host.**
21. **High-copy bacterial propagation can destabilize some large captured regions after transfer.**
22. **A clone that is correct by junction PCR can still carry internal deletions/rearrangements.**
23. **Direct assembly and direct genomic integration can be combined, removing the plasmid intermediate entirely in some yeast-engineering workflows.**
24. **Non-conventional yeasts can favor NHEJ over HR; host engineering such as NHEJ deficiency can change route feasibility.**
25. **Synthetic orthogonal linker DNA is not biologically neutral in every expression context.**
26. **TAR is a capture method, not necessarily the final destination.** The captured locus can later be transferred by BAC, cosmid, integration, Gibson, Golden Gate, or another method.
27. **Selection-marker logic is part of cloning architecture.**
28. **A successful yeast assembly may be difficult to recover in E. coli if the plasmid lacks bacterial replication/selection elements.**
29. **Repeated recombination sites inside large genomic fragments can cause rearrangement during assembly or propagation.**
30. **For large DNA, gentle handling and construct identity validation become as important as reaction design.**

## Route-enabling modifications

Highest-value route changes:

- Add homology by PCR primers rather than pre-modifying source plasmids.
- Use synthetic bridge oligos when adjacent fragments share no useful homology.
- Add a yeast-cloning cassette to an otherwise non-yeast plasmid to make it assembleable by gap repair.
- Restriction-linearize a verified backbone instead of PCR-amplifying it.
- Use inverse PCR when arbitrary vector boundaries are required.
- Capture large genomic DNA directly by TAR instead of amplifying or library-screening it.
- Move TAR hooks away from repeats into unique flanking sequence.
- Use vector-borne ARS when the target region lacks a yeast-compatible replication origin.
- Pair vector-borne ARS with counterselection/background-suppression logic.
- Use positive/negative TAR selection when non-homologous background dominates.
- Pretreat source genomic DNA with CRISPR/Cas near target boundaries.
- Pre-fragment source genomic DNA strategically when exposing clean target ends improves capture.
- Preserve high-molecular-weight DNA and avoid unnecessary shearing for large targets.
- Use BAC/YAC shuttle capture vectors when the final DNA must be recovered into *E. coli* or another host.
- Use pCAP-like multi-host vectors for direct capture plus downstream heterologous expression.
- Assemble multiple pathway fragments in one yeast transformation rather than serial cloning.
- Use orthogonal synthetic linkers when native overlaps are repetitive.
- Use hierarchy or iterative yeast-life-cycle assembly for extremely large/complex constructs.
- Integrate the assembled pathway directly into the yeast chromosome when a free plasmid is not needed.
- Switch to another host or NHEJ-deficient derivative when the target yeast species has weak HR.

## Hybrid strategies

### PCR + yeast homologous recombination
PCR primers add 30–50+ bp of terminal homology, mutations, tags, or vector-specific sequence.

### Restriction digestion + yeast gap repair
A validated vector can be cut once or twice, then repaired in yeast using an insert with homologous flanks.

### Oligonucleotide stitching + yeast recombination
Synthetic oligos bridge unrelated fragment ends, eliminating the need for long fusion PCR or prebuilt adapters.

### TAR + CRISPR/Cas
Cas cleavage of source genomic DNA near target boundaries enriches the desired physical fragment for TAR capture.

### TAR + BAC/YAC shuttle vectors
Assembly/capture happens in yeast; subsequent amplification, sequencing, or downstream manipulation happens in *E. coli*.

### TAR + heterologous expression vectors
Capture vectors such as pCAP-like systems combine yeast capture functions with bacterial propagation and transfer/integration features for downstream hosts.

### Yeast assembly + chromosomal integration
The same homologous recombination event can assemble fragments and integrate the finished pathway into the yeast genome.

### Yeast assembly + Golden Gate/Gibson
Large or repeat-rich blocks can be assembled in yeast, then modularized or transferred by a second method—or vice versa.

## Failure / rescue map

| Observed failure | Causes worth separating | Discriminating checks | Rescue routes | Predictable pre-experiment? |
|---|---|---|---|---|
| No yeast transformants | vector lacks yeast replication/selection; poor transformation; toxic construct | vector-map check, transformation control | add YCC/ARS/marker; change yeast strain; integrate instead of replicate | Often |
| Many vector-only colonies | self-circularization/NHEJ; incomplete linearization | vector-only transform; digest check | better linearization; counterselection; NHEJ-deficient host | Often |
| TAR clones but few target-positive | nonunique hooks; target DNA broken; no exposed target ends | hook uniqueness; source-DNA integrity | move hooks; CRISPR cut; improve HMW DNA handling | Often |
| Target absent only for large loci | DNA shearing/fragmentation | HMW DNA QC | gentler extraction; agarose-plug workflow; reduce manipulation | Often |
| Captured locus cannot replicate in yeast | no functional ARS in target | ARS-aware vector design | vector-borne ARS/counterselectable TAR system | Yes |
| Wrong locus captured | repeat hooks/paralogs | whole-genome hook search | move hooks to unique sequence; two unique hooks | Yes |
| Correct junctions but internal deletion | repeats/rearrangement in large insert | long-range restriction/long-read/PFGE | lower-copy vector, different host, shorter propagation | Partly |
| Multi-fragment assembly misses a piece | poor molar balance, bad overlap, too many fragments | fragment QC, overlap graph | rebalance, move seam, hierarchy | Often |
| Assembly works in yeast but cannot recover in E. coli | no bacterial ori/marker or instability | vector architecture | use shuttle BAC/cosmid vector or retrofit bacterial elements | Yes |
| Correct DNA but poor downstream expression | linker/scar/regulatory context | exact sequence/translation | use native overlaps, remove linker, refactor expression separately | Yes |

## Reagent / inventory knowledge

- A yeast recombination vector is defined by **replication/segregation + selection + downstream-host architecture**, not merely by a cloning site.
- YCC/AGAP-style cassettes can supply a yeast origin and selectable marker to otherwise incompatible bacterial plasmids.
- TAR capture vectors may include yeast CEN/ARS elements and bacterial BAC/cosmid elements.
- High-molecular-weight genomic DNA is a reagent state: physical shearing can determine which locus sizes remain capturable.
- CRISPR/Cas ribonucleoprotein or cleavage reagents can be used on source genomic DNA before yeast transformation.
- Counterselectable markers such as URA3/5-FO or CYH2/cycloheximide can be engineered to enrich desired recombinants.
- Shuttle vectors for large DNA should encode downstream bacterial replication at a copy number compatible with insert stability.
- Homology can be carried in PCR primers or synthetic oligos; short bridge oligos can eliminate customized targeting-plasmid construction.

## Structured trick entries

### 1. Add yeast-recombination homology directly in PCR primer tails

**Problem:** The insert and destination share no pre-existing homologous sequence.  
**Maneuver:** Amplify the insert with 5′ primer tails matching the linearized vector ends or neighboring fragments.  
**Why it works:** Yeast recombination acts on sequence identity at the exposed ends, so source DNA does not need to carry a pre-engineered cloning site.  
**Prerequisites:** The insert can be amplified accurately and the final seam sequence is acceptable.  
**Useful when:** Routine gap-repair cloning, pathway assembly, vector conversion.  
**Avoid when:** PCR of the insert is the dominant risk or a verified source fragment can be reused directly.  
**Sequence changes:** Can be scarless; primer tails can also intentionally add tags/linkers/mutations.  
**Primer/PCR modification:** Yes  
**Required materials/inventory:** High-fidelity PCR primers, linear vector, competent yeast.  
**Pre-experiment checks:** Overlap uniqueness, primer specificity, final frame/start/stop, vector linearity.  
**Validation needed:** Sequence both junctions and PCR-derived regions.  
**Limitations:** Long primer tails can create synthesis/secondary-structure problems.  
**Evidence grade:** A/B  
**Evidence summary:** Ma et al. established yeast plasmid construction by homologous recombination; later PCR-directed methods explicitly use primer-added homology.  
**Sources:** Ma et al. 1987; Oldenburg et al. 1997; Raymond et al. 1999.  
**Confidence:** High  
**AI decision insight:** If source DNA lacks useful cloning sites, an AI should first test whether terminal homology can be created in PCR primers rather than adding an intermediate vector.  

### 2. Restriction-linearize a verified vector instead of whole-vector PCR

**Problem:** A large or repeat-rich destination is difficult to amplify and already sequence-verified.  
**Maneuver:** Cut the vector at the intended insertion region and provide overlapping insert DNA for yeast gap repair.  
**Why it works:** Yeast only needs a broken replicating/selectable vector with homologous donor sequence; the backbone itself need not be PCR-generated.  
**Prerequisites:** A clean unique restriction route exists and uncut vector can be separated or controlled.  
**Useful when:** Large vectors, fragile backbones, constructs where whole-plasmid PCR error risk matters.  
**Avoid when:** Restriction sites delete required sequence or uncut-vector background remains excessive.  
**Sequence changes:** Final vector can remain unchanged apart from the intended insert.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Restriction enzyme(s), purified vector, insert fragments, yeast.  
**Pre-experiment checks:** Virtual digest, methylation sensitivity, vector-only background, exact final seam.  
**Validation needed:** Vector-only control plus junction sequencing.  
**Limitations:** Residual circular vector can transform without recombination.  
**Evidence grade:** A/B  
**Evidence summary:** Classical gap-repair cloning and modern yeast-assembly protocols use restriction-linearized vectors.  
**Sources:** Ma et al. 1987; Chino et al. 2010; Addgene yeast in-vivo assembly overview.  
**Confidence:** High  
**AI decision insight:** If vector PCR is the riskiest step, an AI should preserve the verified backbone with restriction linearization when a clean cut exists.  

### 3. Inverse-PCR linearize the destination when restriction sites are poorly placed

**Problem:** The desired insertion/deletion boundary is not near a usable unique restriction site.  
**Maneuver:** PCR-amplify the vector outward from arbitrary chosen boundaries and cotransform the linear product with homologous donor fragments.  
**Why it works:** PCR defines the break location independently of the restriction map.  
**Prerequisites:** The vector is amplifiable and parental-template carryover can be managed.  
**Useful when:** Arbitrary scarless edits and vector restructuring.  
**Avoid when:** Whole-vector PCR is difficult because of size, repeats, or extreme GC.  
**Sequence changes:** Can preserve exact final sequence or intentionally omit/replace the PCR-skipped region.  
**Primer/PCR modification:** Yes  
**Required materials/inventory:** High-fidelity inverse-PCR primers, parent-removal strategy, yeast.  
**Pre-experiment checks:** Full-backbone PCR feasibility, parent template, overlap design.  
**Validation needed:** Sequence PCR-derived vector sequence and both repair seams.  
**Limitations:** More of the final plasmid becomes PCR-derived.  
**Evidence grade:** B  
**Evidence summary:** Modern gap-repair and AGAP/YRBC workflows accept PCR-linearized plasmids and PCR-defined boundaries.  
**Sources:** Joska et al. 2014; Kilaru et al. 2015; Chino et al. 2010.  
**Confidence:** High  
**AI decision insight:** If only the restriction map blocks an otherwise simple yeast assembly, an AI should compare inverse-PCR vector linearization before replacing the backbone.  

### 4. Add a yeast-cloning cassette to make an ordinary bacterial vector assembleable in yeast

**Problem:** A valuable destination plasmid lacks yeast replication and selectable elements, so it cannot be recovered after yeast assembly.  
**Maneuver:** Co-transform a yeast-cloning cassette carrying a yeast origin and selectable marker together with the bacterial vector fragments and inserts.  
**Why it works:** The cassette transiently supplies the functions needed for the recombinant molecule to be selected and propagated in yeast.  
**Prerequisites:** The cassette can be incorporated at an acceptable site and the plasmid has a later recovery path.  
**Useful when:** Using arbitrary bacterial plasmids without first engineering permanent yeast shuttle versions.  
**Avoid when:** The yeast cassette would disrupt final function and cannot be removed or tolerated.  
**Sequence changes:** Adds yeast replication/selection sequence unless a later step removes/replaces it.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** YCC/AGAP cassette, bacterial vector fragments, yeast.  
**Pre-experiment checks:** Final cassette position, bacterial ori/marker, yeast ori/marker, downstream host compatibility.  
**Validation needed:** Sequence all cassette junctions and verify recovered plasmid in downstream host.  
**Limitations:** Creates an additional vector element that may need later cleanup.  
**Evidence grade:** A  
**Evidence summary:** Joska et al. demonstrated AGAP, in which a yeast-cloning cassette containing 2μm origin and URA3 makes multi-fragment assembly compatible with essentially any plasmid backbone.  
**Sources:** Joska et al. 2014.  
**Confidence:** High  
**AI decision insight:** If the desired destination is not a yeast shuttle vector, an AI should consider supplying yeast propagation functions as a modular cassette rather than redesigning the entire plasmid.  

### 5. Bridge two unrelated DNA ends with synthetic recombination oligos

**Problem:** Two fragments must be joined but they share no useful native homology and long fusion PCR would be cumbersome.  
**Maneuver:** Supply synthetic oligonucleotide linkers that contain homology to both adjacent molecules.  
**Why it works:** The linker acts as a sequence bridge, giving yeast recombination machinery the homology needed to connect otherwise unrelated DNA.  
**Prerequisites:** The linker length and sequence are sufficient for recombination and biologically acceptable.  
**Useful when:** Subcloning BAC regions, custom junctions, adding small adapter sequence.  
**Avoid when:** The final junction cannot tolerate the bridge sequence or the target is better synthesized directly.  
**Sequence changes:** Can be scarless if the linker reproduces the desired final sequence; can also add new sequence.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Synthetic linker oligos plus vector/target DNA.  
**Pre-experiment checks:** Both linker halves, strand orientation, off-target homology, final junction.  
**Validation needed:** Sequence the linker-mediated seam.  
**Limitations:** Very short or highly structured linkers may perform poorly.  
**Evidence grade:** A  
**Evidence summary:** Raymond et al. demonstrated efficient linker-mediated recombinational subcloning with synthetic oligonucleotides in yeast.  
**Sources:** Raymond et al. 1999; Raymond et al. 2002.  
**Confidence:** High  
**AI decision insight:** If two DNA pieces lack homology, an AI should consider creating a temporary or final homology bridge with oligos before adding a new cloning intermediate.  

### 6. Use bridge oligos to add tags, restriction sites, or other short sequence while subcloning

**Problem:** A large fragment must be moved and a small junction modification is also desired.  
**Maneuver:** Design the recombination linker with target/vector homology at its ends and the new sequence in its central region.  
**Why it works:** The linker simultaneously directs homologous joining and contributes new sequence without PCR-amplifying the large target.  
**Prerequisites:** The added sequence is short enough for oligo synthesis and is biologically acceptable.  
**Useful when:** Adding tags, linkers, restriction sites, barcodes to large BAC-derived fragments.  
**Avoid when:** The desired modification is too long or repetitive for reliable oligo synthesis.  
**Sequence changes:** Intentionally changes the final sequence at the junction.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Modified synthetic bridge oligos.  
**Pre-experiment checks:** Reading frame, regulatory context, new restriction sites, oligo secondary structure.  
**Validation needed:** Sequence entire oligo-derived region.  
**Limitations:** Oligo synthesis errors can be carried directly into the clone.  
**Evidence grade:** A  
**Evidence summary:** Raymond et al. explicitly proposed staggered recombination linkers with central novel sequence for restriction sites or peptide tags.  
**Sources:** Raymond et al. 2002.  
**Confidence:** High  
**AI decision insight:** If a large fragment is already available and only a small junction edit is needed, an AI should encode the edit in the bridge rather than PCR-amplifying the large insert.  

### 7. Capture a large genomic region directly by TAR instead of PCR or library screening

**Problem:** The desired locus is too large, repetitive, or structurally complex for convenient PCR amplification and is not already isolated in a useful clone.  
**Maneuver:** Build a TAR vector with targeting hooks flanking the locus, linearize between the hooks, and co-transform it with high-molecular-weight genomic DNA.  
**Why it works:** Yeast recombination can selectively recover the chromosome segment directly from genomic DNA.  
**Prerequisites:** Unique flanking sequence is known and source DNA can be prepared with sufficient integrity.  
**Useful when:** Large genes, haplotypes, regulatory loci, biosynthetic gene clusters.  
**Avoid when:** The target is small enough for simpler PCR/assembly or lacks a practical stable propagation context.  
**Sequence changes:** Captured genomic sequence can remain native; vector junctions are defined by the hooks.  
**Primer/PCR modification:** No/Optional  
**Required materials/inventory:** TAR vector, HMW genomic DNA, yeast, downstream shuttle elements if needed.  
**Pre-experiment checks:** Hook uniqueness/orientation, source-DNA integrity, target size, ARS/replication strategy.  
**Validation needed:** Junction PCR plus internal structural validation and full/long-read sequencing when feasible.  
**Limitations:** Large DNA remains susceptible to shearing and rearrangement.  
**Evidence grade:** A  
**Evidence summary:** Larionov and colleagues established TAR for selective direct cloning of large chromosomal regions from genomic DNA.  
**Sources:** Larionov et al. 1996; Kouprina & Larionov 2016; Kouprina & Larionov 2023.  
**Confidence:** High  
**AI decision insight:** If the target already exists as one long genomic segment but amplification/library subcloning is the obstacle, an AI should consider direct TAR capture.  

### 8. Move TAR hooks into unique flanking sequence rather than using the biological boundary literally

**Problem:** A target boundary lies inside a repeat or duplicated gene-family sequence, making hook specificity poor.  
**Maneuver:** Shift the capture boundary into nearby unique sequence and include the extra flanking bases in the captured fragment.  
**Why it works:** TAR specificity comes from hook homology; the hook does not have to coincide exactly with the minimal biological feature boundary.  
**Prerequisites:** Unique flanking sequence exists and the slightly larger captured region is acceptable.  
**Useful when:** Repeat-rich genomes, duplicated genes, paralog families, BGCs with repeated enzymes.  
**Avoid when:** Flanking sequence cannot be tolerated or makes the capture molecule too unstable.  
**Sequence changes:** Adds native flanking sequence only; target internal sequence remains unchanged.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Redesigned TAR hooks/vector.  
**Pre-experiment checks:** Whole-genome uniqueness search, repeats, paralogs, predicted captured interval.  
**Validation needed:** Sequence both TAR junctions and confirm target identity.  
**Limitations:** Extra flanking DNA can contain unwanted regulatory or repetitive elements.  
**Evidence grade:** A/E  
**Evidence summary:** TAR papers emphasize unique targeting hooks; moving the hook is a direct sequence-preserving design inference from that specificity requirement.  
**Sources:** Noskov et al. 2001; Noskov et al. 2002; Kouprina & Larionov 2023.  
**Confidence:** High  
**AI decision insight:** If a TAR hook is nonunique, an AI should move the physical capture boundary before merely lengthening the same repetitive hook.  

### 9. Put the ARS on the TAR vector when the target region lacks a yeast-compatible origin

**Problem:** A target genomic region cannot be maintained as a TAR clone because it lacks an ARS-like sequence functional in yeast.  
**Maneuver:** Use a TAR vector carrying a yeast ARS so replication no longer depends on the captured locus supplying one.  
**Why it works:** The recombinant molecule can replicate from the vector-borne origin rather than an origin fortuitously present in the target DNA.  
**Prerequisites:** Vector design includes a strategy to suppress the higher background that an ARS-bearing vector can create.  
**Useful when:** ARS-poor loci, heterochromatic or otherwise unusual genomic regions.  
**Avoid when:** Vector self-circularization/background cannot be controlled.  
**Sequence changes:** Target genomic sequence remains unchanged; only vector architecture changes.  
**Primer/PCR modification:** No  
**Required materials/inventory:** ARS-containing TAR vector plus selection/counterselection.  
**Pre-experiment checks:** Target ARS status where known, vector self-circularization route, selectable-marker logic.  
**Validation needed:** Confirm target capture and vector structure.  
**Limitations:** An ARS-bearing vector can increase vector-only background if not paired with appropriate selection.  
**Evidence grade:** A  
**Evidence summary:** Noskov et al. developed a general TAR system with a vector-borne ARS specifically to clone regions lacking native ARS-like sequences.  
**Sources:** Noskov et al. 2003.  
**Confidence:** High  
**AI decision insight:** If a target region appears unclonable because it cannot autonomously replicate in yeast, an AI should move the replication function onto the vector rather than modify the genomic target.  

### 10. Use positive/negative selection to enrich target-positive TAR clones when NHEJ background dominates

**Problem:** TAR yields many yeast transformants but only a small fraction contain the desired genomic locus.  
**Maneuver:** Use a capture vector whose correct homologous recombination event produces a selectable/counterselectable state that distinguishes target-positive clones from background.  
**Why it works:** Selection changes the recovery problem from screening every transformant to enriching the recombinant molecular architecture itself.  
**Prerequisites:** The host genotype and marker system support the positive/negative selection scheme.  
**Useful when:** Complex-genome TAR with high nonspecific end-joining background.  
**Avoid when:** Target frequency is already high enough that the extra vector architecture is unnecessary.  
**Sequence changes:** May add/remove vector marker sequence in the intermediate; target locus can remain native.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Positive/negative selectable TAR vector and matching yeast host/media.  
**Pre-experiment checks:** Marker genotype, loop/direct-repeat design if used, background recombination paths.  
**Validation needed:** Confirm selection phenotype and target sequence independently.  
**Limitations:** Marker behavior and spontaneous recombination create system-specific background.  
**Evidence grade:** A  
**Evidence summary:** Noskov et al. demonstrated direct genetic enrichment of TAR-positive clones using HIS3/URA3 and loop-sequence logic.  
**Sources:** Noskov et al. 2002.  
**Confidence:** High  
**AI decision insight:** If TAR produces many nontarget colonies, an AI should consider redesigning selection architecture before increasing screening scale.  

### 11. Use one unique hook plus a common-repeat hook only when unique two-hook design is impractical

**Problem:** One target boundary lacks a convenient unique sequence, but the opposite boundary is unique and a common repeat lies near the second end.  
**Maneuver:** Use a locus-specific hook on one side and a common repeat family on the other, then rely on the unique hook plus downstream screening/selection to define the desired capture.  
**Why it works:** One end provides locus identity while the repeat hook provides a second recombination entry point.  
**Prerequisites:** The repeat distribution and target geometry are compatible, and strong validation is planned.  
**Useful when:** Radial TAR, loci adjacent to common repeats.  
**Avoid when:** Two unique hooks are available or repeat-mediated alternative captures would be difficult to distinguish.  
**Sequence changes:** Captured locus may extend to the selected repeat boundary; target internal sequence remains native.  
**Primer/PCR modification:** No  
**Required materials/inventory:** TAR vector with one specific and one repeat hook.  
**Pre-experiment checks:** Genome-wide repeat distribution, unique-hook specificity, expected captured interval.  
**Validation needed:** Sequence both ends and validate internal locus identity.  
**Limitations:** Background and heterogeneous endpoints can be higher than with two unique hooks.  
**Evidence grade:** A  
**Evidence summary:** Classical TAR studies used one gene-specific hook plus an Alu/B1-like repeat hook for radial capture.  
**Sources:** Larionov et al. 1996; Noskov et al. 2002.  
**Confidence:** Moderate to High  
**AI decision insight:** If only one unique boundary is available, an AI may surface one-specific/one-repeat TAR as a specialized route rather than declaring the locus uncapturable.  

### 12. Pretreat genomic DNA with CRISPR/Cas near target boundaries before TAR capture

**Problem:** Target-positive TAR frequency is low because the desired locus is not liberated as a favorable recombination substrate within high-molecular-weight genomic DNA.  
**Maneuver:** Digest the genomic DNA with Cas nuclease programmed to cut near one or both capture boundaries before yeast transformation.  
**Why it works:** Creating targeted double-strand ends near the locus enriches physical DNA molecules whose ends align with the TAR hooks.  
**Prerequisites:** Suitable guide/PAM sites exist and cleavage does not remove required target sequence.  
**Useful when:** Large genomic capture from complex genomes where ordinary TAR screening is burdensome.  
**Avoid when:** CRISPR cleavage would cut within essential target sequence or introduces excessive DNA fragmentation.  
**Sequence changes:** Final captured target sequence can remain unchanged when cuts are outside the retained region.  
**Primer/PCR modification:** No/Optional  
**Required materials/inventory:** Cas nuclease/guide reagents, HMW genomic DNA, TAR vector.  
**Pre-experiment checks:** Guide uniqueness, PAMs, cut-to-hook geometry, off-target cuts within target region.  
**Validation needed:** Confirm exact capture boundaries and internal integrity.  
**Limitations:** Requires extra source-DNA handling and high-quality guide design.  
**Evidence grade:** A  
**Evidence summary:** Lee et al. experimentally showed CRISPR/Cas9 pretreatment greatly enriches TAR target-positive clones; the approach is now incorporated into updated TAR protocols.  
**Sources:** Lee et al. 2015; Kouprina et al. 2021.  
**Confidence:** High  
**AI decision insight:** If ordinary TAR has low target-positive recovery and clean boundary guides exist, an AI should consider pre-liberating the locus with CRISPR rather than expanding colony screening.  

### 13. Strategically pre-fragment genomic DNA when exposing target ends helps capture

**Problem:** Intact genomic DNA places the target inside very large molecules whose physical ends are poorly positioned for recombination.  
**Maneuver:** Use a restriction enzyme or other validated cleavage strategy that cuts outside the desired locus while preserving the target intact.  
**Why it works:** Pre-fragmentation can create more favorable target-containing molecules without PCR-amplifying the locus.  
**Prerequisites:** Cut sites can be chosen outside the desired capture region.  
**Useful when:** Microbial BGC capture and loci with convenient external restriction sites.  
**Avoid when:** The chosen digestion would cut inside or destabilize the desired locus.  
**Sequence changes:** Target sequence unchanged if cuts lie outside retained DNA.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Suitable restriction enzyme and gentle HMW-DNA handling.  
**Pre-experiment checks:** Complete restriction map of target and flanks, methylation sensitivity, expected fragment size.  
**Validation needed:** Long-range validation of recovered target.  
**Limitations:** Overdigestion or hidden internal sites can destroy the capture substrate.  
**Evidence grade:** A/B  
**Evidence summary:** Recent improved TAR work and earlier natural-product capture studies report improved recovery when genomic DNA is pretreated to generate favorable fragments.  
**Sources:** Kurylenko et al. 2024; TAR natural-product capture literature.  
**Confidence:** Moderate to High  
**AI decision insight:** If the target can be cleanly excised from surrounding genomic DNA without PCR, an AI should compare strategic source-DNA fragmentation with untreated TAR.  

### 14. Preserve source DNA physically when target size—not sequence—is the limiting factor

**Problem:** Small TAR targets work, but larger loci fail or are recovered with truncations.  
**Maneuver:** Use high-molecular-weight DNA preparation and gentle handling that minimizes shearing before transformation.  
**Why it works:** TAR cannot capture sequence that has already been physically broken between the two hooks.  
**Prerequisites:** The source material allows HMW DNA isolation.  
**Useful when:** Large genes, long haplotypes, BGCs, chromosome segments.  
**Avoid when:** The target is already available as intact cloned DNA or can be reconstructed from smaller fragments more reliably.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** HMW genomic DNA preparation, low-shear handling, appropriate transformation workflow.  
**Pre-experiment checks:** DNA integrity before transformation and expected target span.  
**Validation needed:** Internal long-range PCR/restriction/long-read validation.  
**Limitations:** Large DNA remains mechanically fragile throughout handling.  
**Evidence grade:** A  
**Evidence summary:** TAR studies explicitly identify genomic DNA breakage as a determinant of recoverable insert size.  
**Sources:** Noskov et al. 2002; Kouprina & Larionov 2016; Kurylenko et al. 2024.  
**Confidence:** High  
**AI decision insight:** If target recovery worsens with locus size, an AI should inspect source-DNA integrity before redesigning the hooks.  

### 15. Use a yeast–E. coli shuttle BAC/cosmid vector when the captured DNA must leave yeast

**Problem:** A large TAR clone assembles in yeast but the project requires bacterial amplification, sequencing, or downstream manipulation.  
**Maneuver:** Use a capture vector carrying both yeast maintenance/selection elements and a bacterial origin/selectable marker appropriate for the insert size.  
**Why it works:** The same recombinant molecule can be assembled in yeast and then recovered in a bacterial host without recloning the large locus.  
**Prerequisites:** The bacterial replicon can stably maintain the captured insert.  
**Useful when:** Large genomic regions, BGCs, sequencing and refactoring after TAR.  
**Avoid when:** The locus is unstable at the bacterial vector's copy number.  
**Sequence changes:** Target locus unchanged; shuttle-vector sequence is added.  
**Primer/PCR modification:** No  
**Required materials/inventory:** YAC/BAC or yeast–E. coli shuttle capture vector.  
**Pre-experiment checks:** Yeast CEN/ARS, bacterial ori/copy number, markers, insert stability.  
**Validation needed:** Verify full construct after bacterial recovery, not only in yeast.  
**Limitations:** Transfer can reveal instability that was absent in yeast.  
**Evidence grade:** A  
**Evidence summary:** TAR literature routinely retrofits/recoveries YACs as BACs; pCAP-class vectors directly combine yeast capture with bacterial propagation.  
**Sources:** Noskov et al. 2002; Yamanaka et al. 2014; Zhang et al. 2019.  
**Confidence:** High  
**AI decision insight:** If the captured locus will be manipulated outside yeast, an AI should make downstream-host replication part of the capture-vector design from the start.  

### 16. Use multi-host capture vectors when direct capture and downstream heterologous expression are both goals

**Problem:** A large biosynthetic cluster must be captured from a source genome and then moved into a production host.  
**Maneuver:** Use a shuttle capture vector that supports yeast TAR assembly, bacterial propagation, and transfer/integration in the intended heterologous host.  
**Why it works:** One vector architecture can preserve the intact cluster across capture, amplification, and downstream delivery.  
**Prerequisites:** Compatible replication/integration elements exist for all required hosts.  
**Useful when:** Natural-product BGC capture and heterologous expression.  
**Avoid when:** The vector becomes too large/complex or host-specific elements destabilize the insert.  
**Sequence changes:** Adds multi-host vector elements but can preserve the captured cluster unchanged.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Multi-host capture vector such as pCAP-class architecture.  
**Pre-experiment checks:** Origins, markers, integration sites, copy number, host-specific regulatory constraints.  
**Validation needed:** Sequence/structurally validate before and after host transfer.  
**Limitations:** Each host imposes different stability and expression constraints.  
**Evidence grade:** A  
**Evidence summary:** pCAP01 and related TAR capture vectors were developed to combine yeast capture, E. coli propagation, and downstream actinobacterial transfer.  
**Sources:** Yamanaka et al. 2014; Zhang et al. 2019.  
**Confidence:** High  
**AI decision insight:** If capture is only the first stage of a heterologous-expression workflow, an AI should optimize the vector for the entire host chain rather than for yeast alone.  

### 17. Assemble an entire multi-gene pathway in one yeast transformation

**Problem:** A pathway contains many genes/modules and serial pairwise cloning would create a long sequence of intermediates.  
**Maneuver:** Prepare overlapping fragments for all pathway components and a compatible vector or integration substrate, then co-transform them into yeast for one-step homologous assembly.  
**Why it works:** Yeast can recombine several overlapping fragments in vivo, allowing pathway-scale construction without serial ligation steps.  
**Prerequisites:** Each adjacent overlap is unique enough to specify order and the total DNA can be transformed efficiently.  
**Useful when:** Metabolic pathways, multi-gene expression cassettes, synthetic chromosomes.  
**Avoid when:** Repeated modules create ambiguous overlaps or library diversity requires a staged architecture.  
**Sequence changes:** Can be scarless or carry intentional overlap/linker sequence.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** All pathway fragments, vector/integration substrate, yeast.  
**Pre-experiment checks:** Overlap graph, fragment stoichiometry, repeated promoters/terminators, final expression architecture.  
**Validation needed:** Junction PCR across all seams plus structural/sequence validation of the whole construct.  
**Limitations:** Correct-junction PCR does not exclude internal rearrangements in large assemblies.  
**Evidence grade:** A  
**Evidence summary:** Shao and Zhao's DNA Assembler established one-step construction of complete biochemical pathways by yeast homologous recombination; later studies standardized multi-fragment workflows.  
**Sources:** Shao et al. 2009; Kuijpers et al. 2013; Chandran et al. 2016.  
**Confidence:** High  
**AI decision insight:** If the only reason a pathway is being built serially is the number of modules, an AI should compare a one-step yeast assembly before creating a chain of intermediate plasmids.  

### 18. Assemble and integrate the pathway into the yeast chromosome in the same design

**Problem:** A free plasmid intermediate is not required because the final application is stable chromosomal expression in yeast.  
**Maneuver:** Provide outer homology to the chosen genomic integration site(s) so the same in-vivo assembly event produces the multi-fragment construct and installs it into the chromosome.  
**Why it works:** Yeast homologous recombination can join internal fragments and repair chromosomal double-strand breaks using the assembled donor sequence.  
**Prerequisites:** A suitable integration site and selectable/CRISPR strategy are available.  
**Useful when:** Stable metabolic engineering and marker-free pathway installation.  
**Avoid when:** The assembled DNA must first be propagated or transferred to another host.  
**Sequence changes:** Final sequence becomes chromosomal; selectable markers can be omitted in CRISPR-assisted systems.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Assembly fragments, genomic homology, optional Cas9/guide system.  
**Pre-experiment checks:** Integration-locus essentiality, copy number, guide/PAM escape, repeated integration sites.  
**Validation needed:** PCR/sequence every integration junction and verify copy number/structure.  
**Limitations:** Chromosomal integration couples assembly success to genome-editing efficiency.  
**Evidence grade:** A  
**Evidence summary:** DNA Assembler and CasEMBLR demonstrate combined in-vivo assembly and chromosomal integration, including marker-free multi-locus workflows.  
**Sources:** Shao et al. 2009; Jakočiūnas et al. 2015; Kuijpers et al. 2013.  
**Confidence:** High  
**AI decision insight:** If the final product is a yeast genomic pathway, an AI should ask whether the plasmid stage can be removed entirely.  

### 19. Use orthogonal synthetic linkers when native overlaps are repeated across modular parts

**Problem:** Promoters, terminators, or repeated modules share native sequence, making wrong-order recombination likely.  
**Maneuver:** Attach designed orthogonal linker sequences to fragment ends so each end has only one intended partner.  
**Why it works:** Orthogonal overlaps decouple assembly order from repeated biological sequence.  
**Prerequisites:** Linker sequence is biologically tolerable in the chosen inter-part context.  
**Useful when:** Reusable pathway modules and repeated transcription units.  
**Avoid when:** Linkers would sit inside sensitive coding/regulatory junctions.  
**Sequence changes:** Adds synthetic linker DNA unless placed in a neutral intergenic region.  
**Primer/PCR modification:** Yes  
**Required materials/inventory:** Linker-adding primers; optional R2oDNA-designed linker set.  
**Pre-experiment checks:** Cross-homology among linkers, host-genome homology, secondary structure, forbidden motifs.  
**Validation needed:** Sequence linkers and measure expression when regulatory context is sensitive.  
**Limitations:** Synthetic linkers can alter expression or create unintended regulatory motifs.  
**Evidence grade:** A  
**Evidence summary:** Casini et al. designed R2oDNA linker sets and experimentally tested them in direct yeast assembly, showing the value of orthogonal interfaces and context dependence.  
**Sources:** Casini et al. 2014 NAR; Casini et al. 2014 ACS Synthetic Biology.  
**Confidence:** High  
**AI decision insight:** If native modular boundaries are repeated, an AI should consider orthogonal linkers only where their sequence is biologically neutral enough.  

### 20. Use hierarchical or iterative yeast assembly when one-pot complexity becomes the dominant risk

**Problem:** A very large construct or repeated architecture gives poor recovery when all parts are transformed at once.  
**Maneuver:** Build validated subassemblies first, then combine them in later yeast recombination rounds; for extreme scale, use iterative yeast-life-cycle assembly.  
**Why it works:** Reducing the number of simultaneous homologous choices lowers wrong-order competition while preserving yeast's ability to handle large DNA.  
**Prerequisites:** Intermediate subassemblies can be stably propagated and transferred between rounds.  
**Useful when:** Very large synthetic chromosomes, repeat-rich pathways, many-fragment builds.  
**Avoid when:** The desired output is a combinatorial library that would be bottlenecked by staging.  
**Sequence changes:** Final sequence can remain unchanged; only intermediate architecture changes.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Staged yeast assembly or YLC-style iterative system.  
**Pre-experiment checks:** Subassembly boundaries, repeated overlaps, copy number, transfer/selection between stages.  
**Validation needed:** Validate each stage and full final structure.  
**Limitations:** Hierarchy adds propagation time and can select against unstable variants.  
**Evidence grade:** A  
**Evidence summary:** Large-DNA yeast assembly and the 2023 YLC method demonstrate iterative in-vivo construction beyond simple one-pot assembly.  
**Sources:** Gibson et al. 2008; He et al. 2023.  
**Confidence:** High  
**AI decision insight:** If correct one-pot recovery falls as size/repeat complexity rises, an AI should reduce simultaneous recombination choices with hierarchy rather than only increasing transformation scale.  

### 21. Use an HR-favoring or NHEJ-deficient host when the chosen yeast species repairs breaks mainly by end joining

**Problem:** A homologous assembly design works in S. cerevisiae logic but fails in a non-conventional yeast that favors NHEJ.  
**Maneuver:** Use a strain with reduced NHEJ activity or another host engineered/selected for stronger homologous recombination.  
**Why it works:** Removing a competing double-strand-break repair pathway shifts repair toward homology-directed assembly/integration.  
**Prerequisites:** A validated NHEJ-deficient or HR-enhanced host exists for the species.  
**Useful when:** Non-conventional yeast engineering and direct genomic integration.  
**Avoid when:** Host engineering creates unacceptable phenotypes or the assembled plasmid can instead be built in S. cerevisiae and transferred.  
**Sequence changes:** No intended DNA-sequence change; host genotype is the variable.  
**Primer/PCR modification:** No  
**Required materials/inventory:** HR-favoring yeast strain.  
**Pre-experiment checks:** Species-specific HR/NHEJ balance, growth defects, final host requirement.  
**Validation needed:** Compare recombination controls and verify final genotype.  
**Limitations:** Host-specific; conclusions from S. cerevisiae cannot be universalized.  
**Evidence grade:** A  
**Evidence summary:** Studies in K. phaffii and other yeasts show that disabling NHEJ can markedly improve homologous multi-fragment assembly/integration.  
**Sources:** One-step K. phaffii assembly study 2022; Lu & Billerbeck 2024 review.  
**Confidence:** High within validated hosts  
**AI decision insight:** If the DNA design is sound but the host favors NHEJ, an AI should change the repair background before lengthening homology indiscriminately.  

### 22. Use counterselection against vector self-circularization in gap-repair/TAR workflows

**Problem:** Linear vector ends rejoin without the intended insert, creating a high background of selectable empty clones.  
**Maneuver:** Place a counterselectable marker/stuffer architecture so unwanted recircularization retains a disadvantage while the desired homologous replacement removes or destabilizes it.  
**Why it works:** Selection targets the background molecular pathway rather than trying to improve recombination chemistry alone.  
**Prerequisites:** A compatible counterselection system exists in the yeast strain.  
**Useful when:** Large-fragment subcloning and TAR with recurrent vector-only background.  
**Avoid when:** Vector background is already negligible.  
**Sequence changes:** Intermediate marker sequence is removed/disrupted in the desired clone.  
**Primer/PCR modification:** No/Optional  
**Required materials/inventory:** Counterselectable vector and appropriate media.  
**Pre-experiment checks:** All self-circularization/recombination paths, marker genotype, final vector structure.  
**Validation needed:** Verify target sequence independently of selection phenotype.  
**Limitations:** Counterselection can have escape mutants and background of its own.  
**Evidence grade:** A  
**Evidence summary:** Raymond et al. used CYH2/cycloheximide counterselection to enrich linker-mediated BAC subcloning; Noskov et al. used URA3/5-FO logic for TAR.  
**Sources:** Raymond et al. 2002; Noskov et al. 2002.  
**Confidence:** High  
**AI decision insight:** If empty-vector recovery is the dominant failure mode, an AI should make self-circularization selectable against instead of merely increasing donor DNA.  

### 23. Encode small edits during yeast assembly instead of mutating the finished large construct later

**Problem:** A large plasmid/BAC/TAR clone needs a small tag, site change, deletion, or substitution near an assembly seam.  
**Maneuver:** Put the edit in the PCR homology arm or recombination linker used during construction.  
**Why it works:** Yeast recombination installs the edited fragment while assembling the larger molecule, eliminating a separate post-assembly mutagenesis step.  
**Prerequisites:** The edit fits inside practical primer/linker sequence.  
**Useful when:** Refactoring captured BGCs, adding tags, removing sites, changing regulatory junctions.  
**Avoid when:** The edit is far from any practical assembly boundary and would require unnecessary fragmentation.  
**Sequence changes:** Intentional edit only; may be scarless.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Mutagenic overlap primers or linkers.  
**Pre-experiment checks:** Exact final sequence, reading frame, promoter/terminator effects, repeat creation.  
**Validation needed:** Sequence the edited region plus assembly junctions.  
**Limitations:** Primer synthesis errors can be propagated into a very large construct.  
**Evidence grade:** A/B  
**Evidence summary:** Yeast linker-mediated cloning explicitly supports adding sequence at junctions; TAR capture vectors have also been refactored after/during yeast manipulation.  
**Sources:** Raymond et al. 2002; Yamanaka et al. 2014; DNA Assembler literature.  
**Confidence:** High  
**AI decision insight:** If a small edit is known before large-DNA assembly, an AI should install it during the recombination step rather than reopen the completed construct.  

### 24. Keep large captured DNA at low copy when recombination/rearrangement risk is high

**Problem:** A large repeat-rich TAR clone assembles correctly but becomes unstable during propagation.  
**Maneuver:** Use a low-copy yeast/BAC architecture during capture and early validation, and only move to higher-copy contexts when the insert has proven stable.  
**Why it works:** Lower copy number reduces the number of simultaneously recombining plasmid molecules and lowers replication burden for very large inserts.  
**Prerequisites:** A low-copy shuttle vector compatible with downstream recovery exists.  
**Useful when:** Large BGCs, repeated loci, unstable synthetic chromosomes.  
**Avoid when:** High DNA yield is immediately required and the insert is demonstrably stable at higher copy.  
**Sequence changes:** Target sequence unchanged; vector copy-control elements differ.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Low-copy CEN/BAC or pCAP-like shuttle vector.  
**Pre-experiment checks:** Repeat content, plasmid copy number, host stability, downstream DNA-yield needs.  
**Validation needed:** Structural validation after every host/copy-number transition.  
**Limitations:** Low copy complicates DNA preparation and some downstream manipulations.  
**Evidence grade:** A/B  
**Evidence summary:** pCAP01 was deliberately maintained as a single copy in yeast to reduce unintended multiple recombination events during TAR; related capture vectors use low-copy large-DNA propagation principles.  
**Sources:** Yamanaka et al. 2014; Li et al. 2015; large-DNA vector literature.  
**Confidence:** High  
**AI decision insight:** If a large TAR clone rearranges during propagation, an AI should change copy-number context before altering the captured sequence.  


## Pre-experiment predictors

1. **Vector propagatability check.** Confirm that the assembled molecule will carry a yeast-compatible origin/segregation system and selectable marker, or intentionally integrate into the chromosome.
2. **TAR hook uniqueness.** Search each hook against the complete source genome and all known repeats/paralogs; enumerate alternative capture intervals.
3. **Captured-interval simulation.** Given hook coordinates/orientation, reconstruct the exact genomic segment expected in the TAR clone.
4. **ARS strategy.** Decide whether the target must supply a yeast ARS-like sequence or whether a vector-borne ARS/counterselection design is required.
5. **Vector-self-circularization model.** Enumerate NHEJ or homologous recircularization products and ask whether they remain selectable.
6. **Source-DNA integrity requirement.** Compare target span with the molecular-length distribution expected from the planned genomic-DNA extraction/handling method.
7. **CRISPR boundary-cut design.** If CRISPR-assisted TAR is considered, validate guide uniqueness, PAMs, exact cut position relative to hooks, and absence of internal target cleavage.
8. **Restriction pre-fragmentation check.** Search for enzymes that liberate the target without internal cleavage and account for methylation sensitivity.
9. **Gap-repair overlap validation.** For every adjacent pair, check overlap length, uniqueness, orientation, Tm/GC, and secondary structure.
10. **Synthetic-linker orthogonality.** For modular assemblies, ensure no linker cross-hybridizes with another linker, the yeast genome, vector, or biological part.
11. **Biological neutrality of linkers.** Scan inserted linker sequence for ORFs, splice motifs, promoters, terminators, RNA structures, restriction sites, and protein-junction consequences.
12. **Fragment-molarity check.** For multi-fragment assembly, reason in molecule count rather than equal DNA mass.
13. **Repeat-rearrangement risk.** Detect direct/inverted repeats capable of recombining during yeast propagation.
14. **Copy-number risk.** Flag large repeat-rich constructs for low-copy CEN/BAC-style maintenance.
15. **Downstream-host compatibility.** Check whether the yeast-assembled molecule carries an appropriate bacterial ori/marker and whether that copy number is compatible with insert stability.
16. **Multi-host transfer logic.** For pCAP-like vectors, verify all integration/replication elements required by the final heterologous host.
17. **Assembly-vs-integration choice.** Determine whether the final application requires a plasmid at all or whether direct chromosomal integration can eliminate an intermediate.
18. **Essentiality/regulatory check.** If the assembly modifies the yeast genome, verify target-locus essentiality, promoter/terminator effects, and copy-number consequences.
19. **Large-clone validation plan.** Preselect assays that interrogate both junctions and internal structure: long-range PCR, diagnostic restriction, long-read sequencing, PFGE/size analysis where appropriate.
20. **Wrong-product enumeration.** Predict vector-only, partial capture, repeat-mediated deletion, wrong-order multi-fragment, and alternative-locus products before choosing screening primers.

## Things an AI might overlook

- **Yeast is not merely the host; it is the assembly reagent.**
- **A bacterial plasmid can become yeast-assemblable by adding a yeast-cloning cassette.**
- **The biological boundary does not have to be the recombination boundary.**
- **Synthetic bridge oligos can create homology between DNA pieces that never shared sequence.**
- **Those same bridges can carry a tag, restriction site, or other short edit.**
- **TAR can capture DNA directly from a genome without PCR or construction of a random genomic library.**
- **Source-DNA physical integrity can determine whether a large locus is capturable.**
- **The target does not have to contain a yeast ARS if the vector supplies one.**
- **But vector-borne ARS changes the background model by making empty vector more capable of propagation.**
- **Positive/negative selection can be more valuable than merely increasing transformation yield.**
- **One TAR hook can be locus-specific while another is a repeat in specialized radial-capture designs.**
- **CRISPR can be used on the source DNA, not just on the final host genome.**
- **Strategic source-DNA fragmentation can improve capture without amplifying the target.**
- **A captured YAC should often be designed from the beginning as a yeast–bacterial shuttle molecule.**
- **Large DNA may be stable in yeast but unstable after transfer to a high-copy bacterial vector.**
- **Low copy is sometimes a feature, not a limitation.**
- **A pathway can be assembled and integrated into the yeast genome in the same conceptual operation.**
- **Repeated native modules may need synthetic orthogonal interfaces.**
- **Synthetic interfaces can perturb biology, so modularity is not automatically neutral.**
- **For extreme size/complexity, hierarchical or iterative yeast assembly expands the route space beyond one-pot transformation.**
- **If a non-conventional yeast favors NHEJ, changing the host repair background may be more effective than lengthening homology arms.**
- **Junction PCR is insufficient validation for a large captured locus.**
- **A TOPO/Gibson/Golden Gate step after TAR is not a failure of TAR; TAR may only be the large-DNA capture layer.**

## Potential deterministic capabilities / software

### BLAST+ / whole-genome aligners

**Calculation added:** test TAR hooks and gap-repair overlaps for unique genomic placement and identify paralog/repeat matches.  
**Why generic cloning software is insufficient:** TAR specificity is defined relative to the entire source genome, not just the local target sequence.  
**Open source:** Yes (BLAST+ and several modern aligners).  
**Validation evidence:** standard sequence-alignment infrastructure.  
**Maintenance status:** active/current.

### j5 DNA assembly design automation

**Calculation added:** multi-fragment overlap design, primer construction, cost-aware assembly planning, and scarless fragment-boundary optimization.  
**Why generic sequence editors are insufficient:** high-part-count yeast assemblies benefit from global boundary/primer optimization.  
**Open source:** original academic implementation was openly released; current deployment status should be checked.  
**Validation evidence:** peer-reviewed design-automation framework and later yeast-HR papers referencing it.  
**Maintenance status:** documentation remains available; active maintenance should be audited.

### R2oDNA Designer

**Calculation added:** generate sets of orthogonal synthetic overlap/linker sequences while constraining GC, secondary structure, forbidden motifs, and chassis homology.  
**Why generic primer design is insufficient:** modular yeast assembly needs an orthogonal *set* of interfaces, not one individually acceptable overlap.  
**Open source/public availability:** published web-based design system; current service status should be checked before production dependency.  
**Validation evidence:** experimentally validated in direct yeast assembly, Gibson, and CPEC by Casini et al.  
**Maintenance status:** publication remains authoritative; hosted-service maintenance was not established here.

### Primer3 / Primer-BLAST

**Calculation added:** design and specificity validation for PCR primers carrying long yeast-homology tails.  
**Why generic overlap design is insufficient:** an excellent recombination overlap can still be attached to a poor PCR primer.  
**Open source:** Primer3 is open source; Primer-BLAST is an NCBI service.  
**Validation evidence:** established PCR-design ecosystem.  
**Maintenance status:** active.

### SnapGene / sequence-aware plasmid simulation

**Calculation added:** exact plasmid reconstruction, feature annotation, primer design, restriction maps, translated junctions, and shuttle-vector architecture.  
**Why generic TAR literature is insufficient:** the final recombinant molecule must be proven to contain all yeast and downstream-host replication/selection elements.  
**Open source:** No; commercial.  
**Validation evidence:** mature molecular-cloning platform.  
**Maintenance status:** active/current.

### Long-read mapping / assembly tools (minimap2-class, assemblers)

**Calculation added:** verify structural integrity of large TAR/YAC/BAC clones, detect deletions, inversions, duplicated segments, and unexpected junctions.  
**Why generic Sanger/junction PCR is insufficient:** large captured loci can be correct at both ends and wrong internally.  
**Open source:** many options are open source.  
**Validation evidence:** standard long-read genomics practice.  
**Maintenance status:** active.

### Proposed: TAR hook compiler

**Calculation:** Given a source genome and desired captured interval, generate candidate 5′/3′ hooks, rank them for uniqueness/repeats, predict the exact captured product, and propose alternate shifted boundaries when a hook is ambiguous.  
**Why generic BLAST is insufficient:** the AI needs paired-hook logic and predicted *capture products*, not just local sequence hits.  
**Open source:** no general validated TAR-specific implementation identified.  
**Validation needed:** benchmark against published TAR captures and negative-hook controls.

### Proposed: ARS-aware TAR route planner

**Calculation:** Estimate whether a target is likely to provide a usable ARS-like sequence, compare no-ARS vector versus vector-borne-ARS designs, and explicitly model vector-only propagation/background.  
**Why generic cloning tools are insufficient:** ARS location changes whether the target or vector supplies the replication function and therefore changes selection/background logic.  
**Open source:** no dedicated TAR planner identified.  
**Validation needed:** historical TAR datasets including ARS-poor targets.

### Proposed: source-DNA captureability model

**Calculation:** Combine target size, expected genomic-DNA fragment-size distribution, planned CRISPR/restriction cuts, and hook coordinates to estimate whether intact target-spanning molecules will exist.  
**Why generic sequence tools are insufficient:** TAR feasibility depends on physical DNA molecule length, not merely sequence.  
**Open source:** none identified.  
**Validation needed:** HMW-DNA/TAR datasets across target sizes.

### Proposed: large-clone rearrangement predictor

**Calculation:** Identify direct/inverted repeats and alternate homologous recombination paths within a TAR/YAC/BAC clone; score risk under different copy-number/host contexts.  
**Why generic repeat masking is insufficient:** the relevant question is whether recombination between two repeats yields a selectable, propagatable rearranged clone.  
**Open source:** no validated general implementation identified.  
**Validation needed:** sequenced rearranged TAR/BAC datasets.

### Proposed: yeast-to-downstream-host vector compiler

**Calculation:** Given the required host chain (yeast → E. coli → Streptomyces/Bacillus/etc.), verify origins, markers, copy numbers, integration elements, and whether each element remains functional after capture.  
**Why generic plasmid maps are insufficient:** multi-host capture vectors are feasible only if every intermediate host can maintain the same large recombinant molecule.  
**Open source:** no dedicated implementation identified.  
**Validation needed:** pCAP01/pCAPB/pTAR-like vector families.

## Contradictory / uncertain evidence

1. **Homology length is not a universal constant.** Generic yeast assembly literature often uses ~30–50 bp overlaps, whereas TAR hook lengths can be substantially longer. Required homology depends on whether the task is local gap repair, multi-fragment assembly, or selective capture from a complex genome.
2. **Two unique TAR hooks versus one unique + repeat hook:** two unique hooks offer cleaner specificity, but radial TAR using a common repeat as one hook is experimentally established for specialized loci.
3. **ARS strategy has changed historically.** Original TAR often relied on ARS-like sequence in the captured genomic fragment; later vector-borne-ARS systems expanded the target range but introduced more need to suppress vector-only background.
4. **Large-size limits are physical and system-dependent.** TAR reviews report capture of very large loci, but source-DNA shearing, vector type, yeast host, and downstream propagation can dominate. This report does not encode one hard maximum.
5. **CRISPR-assisted TAR:** strong primary evidence supports improved target-positive recovery, but magnitude depends on target, guide placement, source-DNA quality, and background.
6. **Restriction pre-fragmentation:** recent natural-product TAR studies report benefit, but the effect depends on whether the target remains intact and whether favorable fragment ends are actually generated.
7. **Single-copy capture vectors:** pCAP01 was intentionally single-copy in yeast to reduce unintended recombination, but lower copy is not universally necessary for all gap-repair plasmids.
8. **Orthogonal synthetic linkers:** they can improve assembly order, but Casini et al. showed that linker sequence can affect expression when placed in sensitive biological contexts.
9. **NHEJ-deficient hosts:** valuable in non-conventional yeasts that favor end joining, but not a universal requirement for S. cerevisiae gap repair.
10. **One-step versus hierarchy:** yeast can assemble many fragments in one transformation, but repeated parts, construct size, and need to preserve library diversity determine whether hierarchy is preferable.
11. **Recovery into E. coli:** a structurally correct yeast clone may rearrange or be unrecoverable in a bacterial host because of copy number or toxic sequence. Yeast success should not be generalized to downstream propagation success.
12. **Forum advice on LiOAc versus spheroplast/electroporation, homology length, and DNA ratios was inconsistent.** Quantitative anecdotal recipes were not promoted without stronger evidence.

## Research gaps

- A maintained open-source TAR hook design and capture-product simulator.
- A quantitative model connecting HMW genomic-DNA fragment distribution to TAR success by target size.
- Head-to-head data for standard TAR, CRISPR-TAR, and restriction-prefragmented TAR on identical targets.
- Better prediction of ARS functionality from arbitrary genomic sequence in the exact TAR host.
- Large datasets of yeast-assembled plasmid rearrangements tied to internal repeat architecture and copy number.
- Software that distinguishes *target-specific hook uniqueness* from generic sequence uniqueness by considering paired capture endpoints.
- A universal vector-architecture planner for yeast → E. coli → heterologous-host TAR workflows.
- More prospective tests of low-copy versus high-copy propagation for the same large TAR insert.
- Better quantitative guidance on when bridge oligos outperform PCR-added homology for large-fragment subcloning.
- Comparative assembly data for yeast HR, Gibson/HiFi, LCR, CPEC, and Golden Gate on the same high-part-count repeat-rich designs.
- Better automated validation plans for large constructs: which restriction patterns, long-range PCRs, and long-read coverage best distinguish likely rearrangements.
- More evidence on HR/NHEJ engineering across non-conventional yeast species.
- Integrated planning of direct assembly + genomic integration so plasmid intermediates are eliminated only when selection and copy-number requirements permit.

## Full sources

### Primary / method / comparative literature

1. Ma H, Kunes S, Schatz PJ, Botstein D. **Plasmid construction by homologous recombination in yeast.** *Gene* 58:201–216 (1987). DOI: https://doi.org/10.1016/0378-1119(87)90376-3
2. Larionov V, Kouprina N, Graves J, Chen XN, Korenberg JR, Resnick MA. **Specific cloning of human DNA as yeast artificial chromosomes by transformation-associated recombination.** *PNAS* 93:491–496 (1996). DOI: https://doi.org/10.1073/pnas.93.1.491
3. Larionov V et al. **Highly selective isolation of human DNAs by circular TAR cloning.** *PNAS* 93:13925–13930 (1996).
4. Oldenburg KR, Vo KT, Michaelis S, Paddon C. **Recombination-mediated PCR-directed plasmid construction in vivo in yeast.** *Nucleic Acids Research* (1997). PubMed: https://pubmed.ncbi.nlm.nih.gov/9016579/
5. Raymond CK, Pownder TA, Sexson SL. **General method for plasmid construction using homologous recombination.** *BioTechniques* (1999).
6. Raymond CK, Sims EH, Olson MV. **Linker-Mediated Recombinational Subcloning of Large DNA Fragments Using Yeast.** *Genome Research* 12:190–197 (2002). https://pmc.ncbi.nlm.nih.gov/articles/PMC155262/
7. Noskov VN et al. **Defining the minimal length of sequence homology required for selective gene isolation by TAR cloning.** *Nucleic Acids Research* 29:e32 (2001).
8. Noskov VN et al. **A genetic system for direct selection of gene-positive clones during TAR cloning.** *Nucleic Acids Research* 30:e8 (2002). DOI: https://doi.org/10.1093/nar/30.2.e8
9. Noskov VN et al. **A general cloning system to selectively isolate any eukaryotic or prokaryotic genomic region in yeast.** *BMC Genomics* 4:16 (2003). https://pmc.ncbi.nlm.nih.gov/articles/PMC156606/
10. Shao Z, Zhao H, Zhao H. **DNA assembler, an in vivo genetic method for rapid construction of biochemical pathways.** *Nucleic Acids Research* 37:e16 (2009). DOI: https://doi.org/10.1093/nar/gkn991
11. Kuijpers NGA et al. **A versatile, efficient strategy for assembly of multi-fragment expression vectors in Saccharomyces cerevisiae using 60 bp synthetic recombination sequences.** *Microbial Cell Factories* 12:47 (2013). https://pmc.ncbi.nlm.nih.gov/articles/PMC3669052/
12. Joska TM et al. **A universal cloning method based on yeast homologous recombination that is simple, efficient, and versatile.** *Journal of Microbiological Methods* 100:46–51 (2014). https://pmc.ncbi.nlm.nih.gov/articles/PMC4521215/
13. Yamanaka K et al. **Direct cloning and refactoring of a silent lipopeptide biosynthetic gene cluster yields the antibiotic taromycin A.** *PNAS* 111:1957–1962 (2014). https://pmc.ncbi.nlm.nih.gov/articles/PMC3918841/
14. Casini A et al. **One-pot DNA construction for synthetic biology: the MODAL strategy.** *Nucleic Acids Research* 42:e7 (2014). DOI: https://doi.org/10.1093/nar/gkt915
15. Casini A et al. **R2oDNA Designer: computational design of biologically neutral synthetic DNA sequences.** *ACS Synthetic Biology* 3:525–528 (2014).
16. Lee NCO et al. **Highly efficient CRISPR/Cas9-mediated TAR cloning of genes and chromosomal loci from complex genomes in yeast.** *Nucleic Acids Research* 43:e55 (2015). DOI: https://doi.org/10.1093/nar/gkv112
17. Jakočiūnas T et al. **CasEMBLR: Cas9-Facilitated Multiloci Genomic Integration of in Vivo Assembled DNA Parts in Saccharomyces cerevisiae.** *ACS Synthetic Biology* 4:1226–1234 (2015).
18. Kilaru S et al. **Yeast recombination-based cloning as an efficient way of constructing vectors for filamentous fungi.** (2015). https://pmc.ncbi.nlm.nih.gov/articles/PMC4502459/
19. Li Y et al. **Directed natural product biosynthesis gene cluster capture and expression in the model bacterium Bacillus subtilis.** *Scientific Reports* 5:9383 (2015).
20. Zhang JJ et al. **Direct cloning and heterologous expression of natural product biosynthetic gene clusters by TAR-based capture vectors.** (2019). https://pmc.ncbi.nlm.nih.gov/articles/PMC6555405/
21. He B et al. **YLC-assembly: large DNA assembly via yeast life cycle.** *Nucleic Acids Research* 51:8283–8297 (2023). https://pmc.ncbi.nlm.nih.gov/articles/PMC10450165/
22. Kurylenko O et al. **An Improved Transformation-Associated Recombination Cloning Approach for Direct Capturing of Natural Product Biosynthetic Gene Clusters.** *Microbial Biotechnology* (2024). https://pmc.ncbi.nlm.nih.gov/articles/PMC11626649/

### Reviews / protocols / authoritative resources

23. Kouprina N, Larionov V. **Transformation-associated recombination (TAR) cloning for genomics studies and synthetic biology.** (2016). https://pmc.ncbi.nlm.nih.gov/articles/PMC5025352/
24. Kouprina N, Larionov V. **TAR cloning and its applications for gene function, genome architecture/evolution, biotechnology and biomedicine.** *Oncotarget* (2023). https://pmc.ncbi.nlm.nih.gov/articles/PMC10750837/
25. Kouprina N et al. **Highly Selective, CRISPR/Cas9-Mediated Isolation of Genes and Genomic Loci from Complex Genomes by TAR Cloning in Yeast.** *Current Protocols* (2021). PubMed: https://pubmed.ncbi.nlm.nih.gov/34370406/
26. Addgene. **Simplify Cloning with in vivo Assembly.** https://blog.addgene.org/plasmids-101-simplify-cloning-with-in-vivo-assembly
27. Addgene. **Molecular Cloning Techniques — yeast homologous recombination overview.** https://www.addgene.org/mol-bio-reference/cloning/

### Software / computational resources

28. JBEI **j5 DNA Assembly Design Automation Software.** https://j5.jbei.org/
29. **R2oDNA Designer** (Casini et al. associated web/design resources).
30. Primer3. https://primer3.org/
31. NCBI Primer-BLAST. https://www.ncbi.nlm.nih.gov/tools/primer-blast/
32. NCBI BLAST+. https://blast.ncbi.nlm.nih.gov/
33. SnapGene. https://www.snapgene.com/

### Specialist discussion / anecdotal triangulation

34. ResearchGate discussions on TAR transformation, LiOAc versus spheroplast workflows, BGC capture, and gap-repair troubleshooting were deliberately searched. They were used to identify recurrent hypotheses—source-DNA quality, transformation mode, vector background, and hook design—but unsupported numerical conditions were not promoted.

## Exhaustiveness

The final deliberate search pass covered:

- classic 1987 yeast gap-repair cloning;
- PCR-directed recombination in yeast;
- synthetic oligo/linker-mediated recombination;
- direct TAR capture from genomic DNA;
- TAR hook length and uniqueness;
- one-unique/one-repeat radial capture;
- ARS-dependent versus vector-borne-ARS TAR;
- positive/negative selection and NHEJ background;
- CRISPR-assisted TAR;
- genomic-DNA pre-fragmentation;
- HMW DNA/shearing constraints;
- YAC/BAC and multi-host shuttle vectors;
- pCAP-like natural-product capture systems;
- one-step multi-gene/pathway assembly;
- direct assembly + chromosomal integration;
- orthogonal synthetic linkers/R2oDNA;
- hierarchical and yeast-life-cycle assembly;
- non-conventional yeast HR/NHEJ balance;
- low-copy propagation and rearrangement risk;
- Addgene/community workflows;
- current software/design resources;
- ResearchGate troubleshooting and old-versus-modern TAR variants.

Additional searches increasingly repeated the same route-changing concepts—hook specificity, source-DNA quality, vector replication background, multi-fragment overlap design, and shuttle-vector architecture—or returned unsupported protocol anecdotes. That saturation was used as the stopping criterion.

## Bottom-line representation for a molecular-design AI

Yeast homologous recombination / TAR cloning should not be represented as:

> **“Transform overlapping DNA fragments into yeast and let homologous recombination join them.”**

A more useful representation is:

> **An in-vivo large-DNA construction and capture framework in which homology ownership, physical DNA boundaries, vector replication, target replication, selection logic, source-DNA integrity, host repair pathway, copy number, and downstream-host compatibility are all adjustable variables.**

The AI should distinguish:

1. **Assembly mode:** gap repair from prepared fragments versus direct TAR capture from genomic DNA.
2. **Replication source:** target-borne ARS versus vector-borne ARS versus chromosomal integration.
3. **Specificity source:** two unique overlaps/hooks, one unique + repeat hook, or orthogonal synthetic linkers.
4. **Background mechanism:** vector self-circularization/NHEJ versus wrong homologous pairing.
5. **Physical feasibility:** whether an intact target-spanning source DNA molecule actually exists.
6. **Downstream route:** keep as YAC, recover as BAC/cosmid, transfer to another host, or integrate directly.
7. **Validation burden:** large DNA requires internal structural verification, not only junction PCR.

That representation exposes non-obvious routes such as adding a temporary yeast-cloning cassette to an arbitrary plasmid, using oligo bridges instead of fusion PCR, moving TAR hooks away from repeats, putting the ARS on the vector, cutting source genomic DNA with CRISPR before capture, maintaining large recombinants at low copy, and using yeast only for the assembly layer while another host performs the downstream biology.
