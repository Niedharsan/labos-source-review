# Yeast Homologous Recombination / TAR Cloning — scientific reference

This is imported scientific knowledge, not an executable workflow. The persistent scientist interprets the objective, chooses methods and designs, evaluates exceptions, and reviews evidence. Preserve supplied design values.

Source report: `reports/method_yeast-homologous-recombination-tar-cloning_practical_reasoning.md` (SHA256 `1789cec426425bda6fb429620a06df74e510c33bb16cc52dcaf5cb143525dd47`). Research date: 2026-08-15.
The 24 practical observations are retrieved separately with `filters={"method_id":"yeast-homologous-recombination-tar-cloning","facet":"observation"}`.
Source grades/confidence and citations are inherited from the provided synthesis; primary documents have not been independently reverified by this import.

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
