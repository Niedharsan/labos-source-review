# TEDA / T5 Exonuclease-Dependent Assembly — scientific reference

This is imported scientific knowledge, not an executable workflow. The persistent scientist interprets the objective, chooses methods and designs, evaluates exceptions, and reviews evidence. Preserve supplied design values.

Source report: `reports/method_teda-t5-exonuclease-dependent-assembly_practical_reasoning.md` (SHA256 `7fc0ba3bfce9cc3fad1daafe7f5e3ea917bf5951e17f4a1e198a753c5294a6ef`). Research date: 2026-09-02.
The 24 practical observations are retrieved separately with `filters={"method_id":"teda-t5-exonuclease-dependent-assembly","facet":"observation"}`.
Source grades/confidence and citations are inherited from the provided synthesis; primary documents have not been independently reverified by this import.

## Scope

TEDA is a minimalist overlap-assembly method in which linear DNA fragments with terminal homology are treated with **T5 exonuclease alone**. T5 exonuclease resects 5′ termini, exposing complementary 3′ single-stranded regions. The partially annealed molecules are transformed into *E. coli*, where cellular polymerases and ligases complete gap repair and covalent closure.

This report covers:

- original TEDA;
- PCR- and restriction-generated vector substrates;
- one- and multi-fragment assembly;
- simultaneous multi-site mutagenesis;
- low-temperature T5-exonuclease cloning (TLTC/TLCL);
- controlled short-fragment rescue with phosphorothioate-protected DAPE;
- removal of modest nonhomologous vector-end sequence;
- transformation-host and competence effects;
- programmable-nuclease + T5-exonuclease hybrids;
- switching to Gibson/HiFi, SLIC, SLiCE, or direct in-vivo assembly where advantageous.

The central practical question is:

> How can a design exploit T5 exonuclease's ability to expose homologous 3′ ends without letting the same enzyme over-process the substrates that make the route possible?

## Canonical mechanism

1. Generate a linear vector and one or more inserts with terminal homology.
2. Mix the linear fragments.
3. Treat them with a low amount of T5 exonuclease.
4. T5 exonuclease removes nucleotides from 5′ termini and exposes complementary 3′ single-stranded regions.
5. Complementary regions anneal.
6. Transform the partially annealed DNA directly into *E. coli*.
7. Host enzymes fill gaps, repair discontinuities, and propagate the resulting plasmid.

Unlike Gibson Assembly, canonical TEDA omits the in-vitro DNA polymerase and ligase. Its defining tradeoff is therefore:

> **less reagent complexity, more dependence on precise exonuclease control and host repair.**

## Hidden constraints

1. **T5 exonuclease is both the enabling reagent and the main destructive reagent.**
2. **Excess enzyme or excessive incubation can over-digest assembly substrates.**
3. **Heat transfer is an experimental variable.** Later DAPE work found that nominally identical temperature conditions behaved differently in a heat block versus an air incubator.
4. **T5 exonuclease is not simply “heat-inactivated at 50°C.”** Manufacturer information and later studies show appreciable activity persists under conditions traditionally assumed to restrain it.
5. **TEDA product is not covalently completed in vitro.** Host repair and transformation quality therefore remain part of method performance.
6. **Overlap length is context-dependent.** Short overlaps can work for simple assemblies; more fragments usually benefit from more robust homology.
7. **More fragments reduce recovery even when correct-clone percentage remains high.**
8. **Fragment number and final-plasmid burden are separate costs.**
9. **Tiny DNA fragments are vulnerable to complete T5 digestion.**
10. **Small-fragment failure is not necessarily a homology-design problem.**
11. **Phosphorothioate-protected 5′ ends can convert uncontrolled chew-back into a more defined overhang-generation process.**
12. **Very long or highly exposed single-stranded regions can create secondary-structure and degradation problems.**
13. **Vector physical end topology matters.** In the founding study, blunt and 3′-overhang vector ends performed substantially better than 5′-overhang vector ends under tested TEDA conditions.
14. **A restriction cut does not have to coincide exactly with the final seam.** Some extra terminal vector sequence can be removed during T5-exonuclease-based assembly.
15. **The tolerable amount of nonhomologous terminal sequence is not unlimited and can differ between one-sided and two-sided heterology.**
16. **Whole-vector PCR is optional.** Restriction-linearized vectors can work well.
17. **PCR-linearized vectors carry parental-template background and whole-backbone PCR error risk.**
18. **Closed circular supercoiled DNA is not a normal substrate for T5 exonuclease, so residual intact parental vector can survive unless independently controlled.**
19. **Nicked circular DNA can be attacked by T5 exonuclease, unlike fully supercoiled closed circular DNA.**
20. **Host strain and competent-cell preparation strongly affect recovered colony counts.**
21. **High nominal plasmid transformation efficiency does not automatically predict the best TEDA recovery.**
22. **Electroporation was worse than the tested chemical Inoue preparation in the original TEDA benchmark.**
23. **Extreme insert:vector ratios can lower recovery rather than monotonically improve it.**
24. **PCR impurities that retain functional homology can become genuine competing assembly substrates.**
25. **Multi-site mutagenesis is best represented as fragment geometry, not as a separate chemistry.**
26. **If controlled end generation is the real need, low-temperature TEDA or phosphorothioate-protected variants may be more rational than simply lengthening overlaps.**
27. **If full in-vitro completion is important—for example, demanding large-DNA assembly—Gibson/HiFi may regain an advantage despite higher reagent complexity.**

## Route-enabling modifications

- Add TEDA homology in PCR primer tails.
- Move seams while keeping final sequence invariant.
- Restriction-linearize a verified backbone rather than PCR-amplifying it.
- Prefer blunt or 3′-overhang restriction substrates over problematic 5′-overhang substrates where the restriction map permits.
- Absorb a short restriction-generated overhang into the designed homology where compatible.
- Cut near rather than exactly at the final seam and let controlled T5 processing remove modest terminal heterology.
- Reduce enzyme exposure instead of lengthening homology when over-digestion is likely.
- Use low-temperature T5 processing to slow the enzyme and make overhang formation more predictable.
- Protect tiny inserts with 5′ phosphorothioates when ordinary T5 exposure would destroy them.
- Encode a very short insert in a primer instead of exposing it as a standalone exonuclease substrate.
- Promote larger insertions to normal dsDNA fragments.
- Split difficult long amplicons and reassemble the pieces.
- Fold substitutions/deletions/insertions into the assembly primers.
- Use programmable nuclease linearization when restriction sites are the only vector-access problem.
- Treat competent cells as part of the reagent set.
- Switch to Gibson/HiFi when host repair or exposed-ssDNA vulnerability becomes the limiting layer.

## Hybrid strategies

### PCR + TEDA
PCR adds terminal homology, mutations, tags, frame adjustments, and exact fragment boundaries.

### Restriction digestion + TEDA
A verified vector can be physically linearized and used directly, avoiding whole-vector PCR.

### TEDA + site-directed mutagenesis
Mutations are encoded in fragment-generation primers and assembled in the same T5-exonuclease reaction.

### TLTC / low-temperature T5 cloning
T5 exonuclease is deliberately slowed at very low temperature to limit chew-back and produce short usable single-stranded ends.

### DAPE / phosphorothioate-protected T5 cloning
5′ phosphorothioate linkages protect part of the DNA end so T5 processing stops at a designed position, enabling controlled overhang formation and much better retention of tiny fragments.

### Programmable nuclease + T5 assembly
Cas12a/Cas9/pAgo or another programmable nuclease generates the vector break; T5 exonuclease then creates assembly-ready single-stranded ends.

## Failure / rescue

| Observed failure | Likely causes | Discriminating checks | Rescue |
|---|---|---|---|
| No colonies | over-digestion, bad overlaps, weak cells | intact-plasmid transform control; enzyme/time control | reduce T5 exposure; change cells; switch TLTC |
| Tiny insert disappears | complete exonuclease digestion | size-specific comparison | primer-encode it; PT-protect it; pre-fuse it |
| Vector-only colonies | residual circular vector | vector-only transform; linearization QC | improve digest/PCR cleanup; use dropout selection |
| 5′-overhang vector performs poorly | end topology unfavorable to TEDA | compare blunt/3′ end route | choose different cut or PCR-linearize |
| Correct fragments but low recovery | weak host repair/transformation | cell-prep benchmark | use better chemical competent cells |
| Multi-fragment yield collapses | fragment count / one weak junction | subset assembly | strengthen/move seam; hierarchy |
| Wrong-size clones | off-target PCR with valid overlap | gel/virtual PCR | purify exact product; redesign primer |
| Long incubation worsens cloning | over-processing | enzyme/time series | shorten exposure; low-temperature variant |
| Good sequence design, variable day-to-day performance | heat-transfer / enzyme-dilution variation | matched heat-block control | standardize device and fresh dilution |
| Large demanding construct fails | incomplete host repair / transformation burden | smaller assembly control | Gibson/HiFi or hierarchical assembly |

## Reagent / inventory knowledge

- T5 exonuclease should be treated as a **high-activity end-processing reagent whose effective exposure matters more than nominal presence/absence**.
- T5 exonuclease activity varies with buffer; manufacturer data show substantial buffer-dependent activity differences.
- T5 exonuclease cannot simply be assumed to be irreversibly heat-inactivated under all assembly conditions.
- Freshly prepared dilution state can matter; manufacturer guidance for certain supplemented-assembly workflows recommends preparing diluted T5 exonuclease immediately before use rather than storing it in working buffer.
- Closed supercoiled plasmid is resistant to ordinary exonuclease initiation because it lacks an exposed end, so residual parental vector requires separate control.
- T5 exonuclease can act on nicked circular dsDNA and on ssDNA.
- High-fidelity polymerase remains important for generating the DNA substrates even though no polymerase is present in the TEDA reaction itself.
- Competent-cell preparation is part of effective TEDA inventory: the founding study found large strain- and preparation-dependent differences in recovered recombinant colonies.

## Pre-experiment predictors

1. **T5-exposure risk model.** Combine fragment length, overlap length, end topology, enzyme concentration, buffer, temperature and incubation time to flag over-digestion risk.
2. **Exact post-chew-back simulator.** Starting from each physical DNA end, model progressive 5′ resection and the resulting 3′ overhangs rather than assuming a single fixed exposed length.
3. **Tiny-fragment vulnerability flag.** Identify fragments whose total size is close enough to plausible T5 digestion distances that complete substrate loss is credible.
4. **Phosphorothioate-stop compiler.** For DAPE-style designs, explicitly model the protected 5′ region and the precise 3′ overhang expected after T5 processing.
5. **End-topology classifier.** Distinguish blunt, 3′ overhang, 5′ overhang, nicked circular and closed circular vector substrates before assessing TEDA compatibility.
6. **Restriction-linearization planner.** Search for vector cuts that preserve a verified backbone and produce favorable physical end structures.
7. **Cut-to-homology distance calculator.** Quantify extra nonhomologous sequence between the physical vector end and the true final seam.
8. **One-sided versus two-sided heterology warning.** Flag designs requiring substantial extra sequence removal on both vector ends.
9. **Primer-core/homology separation.** Evaluate the 3′ PCR-binding region independently from the 5′ TEDA-homology tail.
10. **Overlap uniqueness/Tm.** Search every overlap against all fragments and score nearest-neighbor stability and secondary structure.
11. **Multi-fragment weakest-junction analysis.** Rank all seams and identify the one most likely to dominate a complex TEDA build.
12. **Fragment-count penalty.** Treat each extra component as an additional chance for incomplete assembly and transformation loss.
13. **Molecule-ratio calculator.** Convert vector and insert masses to molar input and flag extreme stoichiometric imbalance.
14. **Residual circular-vector predictor.** Model which parent molecules can transform without exposure to T5 because they lack accessible ends.
15. **PCR-off-target substrate graph.** Enumerate wrong amplicons that retain one or both valid homology arms.
16. **Heat-transfer metadata.** Record device type, sample volume, block/air/ice contact and incubation history for low-enzyme reactions.
17. **Competent-cell benchmark.** Record intact-plasmid performance and, preferably, a standard TEDA control for each cell batch.
18. **Host-strain compatibility registry.** Track prior TEDA recovery in common cloning strains rather than assuming all high-competence strains behave equally.
19. **Mutagenesis geometry compiler.** Convert substitutions, deletions and insertions into exact fragment boundaries and homologous seams.
20. **Method-portability check.** Recompile the same target for TLTC, DAPE, Gibson/HiFi, SLIC or direct in-vivo assembly and identify which primers/fragments can be reused.

## Things an AI might overlook

- **T5 exonuclease is the method's main enabling reagent and its main failure source.**
- **More T5 is not automatically better.**
- **Longer incubation is not automatically better.**
- **Actual heat transfer can matter even when the instrument setpoint is identical.**
- **T5 activity persists under conditions sometimes casually described as 'heat-inactivating'.**
- **TEDA does not fill gaps or seal nicks in vitro; the host completes the molecule.**
- **Closed circular parental plasmid can survive because T5 needs an accessible end or nick.**
- **Nicked circular plasmid is a different substrate state from closed supercoiled DNA.**
- **Physical vector-end topology matters; 5′ overhangs can behave differently from blunt/3′ ends.**
- **The restriction cut can be near the final seam rather than exactly at it.**
- **One-sided and two-sided flanking heterology are not equivalent.**
- **Tiny inserts can be destroyed before they ever get a chance to anneal.**
- **Tiny-fragment loss is a representation/end-protection problem, not necessarily a weak-homology problem.**
- **Phosphorothioates can encode where T5 digestion stops.**
- **Low temperature is another way to regulate T5 kinetics without adding polymerase/ligase.**
- **The original one-fragment overlap regime should not be copied blindly into multi-fragment assembly.**
- **Insert:vector excess can become counterproductive.**
- **Electroporation can underperform a chemical competence method for TEDA despite strong intact-plasmid transformation.**
- **Reporter/dropout architecture can solve screening/background problems without changing the assembly chemistry.**
- **A programmable nuclease can replace vector PCR when the restriction map is the only obstacle.**
- **Restoring polymerase and ligase with Gibson/HiFi is a rational rescue when host completion—not end creation—is the bottleneck.**

## Contradictory / uncertain evidence

1. **Optimal T5 amount is not universal.** The original TEDA paper used a very low enzyme regime; later DAPE and TLTC papers used different amounts and temperatures. Effective exposure—not raw units—is the better abstraction.
2. **T5 'heat inactivation' is often oversimplified.** Gibson-style descriptions sometimes invoke progressive loss of activity at elevated temperature, while manufacturer guidance emphasizes that T5 is not simply inactivated by heating. The safe model is residual time- and temperature-dependent activity.
3. **Overlap length:** single-fragment TEDA worked with short arms; multi-fragment assembly used more robust overlaps; TLTC used its own range. No single length should be encoded independent of fragment count and end-processing regime.
4. **Vector end topology:** the original TEDA study found tested 5′ overhangs much worse than blunt/3′ ends. This is strong evidence for context sensitivity, not proof that all 5′ cohesive-end vectors will fail.
5. **Electroporation versus chemical transformation:** TEDA's founding comparison favored chemical Inoue cells, but this should not be generalized to every competent-cell preparation or electroporation platform.
6. **Insert:vector ratio:** Xia et al. and TLTC optimization support different best-performing ratios under different reaction conditions. A broad molar starting region is more defensible than one universal ratio.
7. **Tiny-fragment limit:** ordinary T5/Gibson-style processing can destroy very short DNA, but DAPE shows that chemical end protection changes the limit substantially. Fragment size should therefore be modeled together with end protection.
8. **Low-temperature cloning:** TLTC provides strong experimental evidence that T5 can be deliberately slowed near 0°C. This does not mean every complex TEDA design is improved by moving to ice.
9. **Flanking heterology:** TLTC removed modest nonhomologous vector-end sequence, with one-sided heterology more tolerant than two-sided heterology. These values should not become universal hard cutoffs.
10. **Full in-vitro completion:** the founding TEDA comparison showed excellent routine-cloning performance without polymerase/ligase, but its authors note that complete in-vitro assembly may matter more for demanding large constructs.
11. **Heat-block effect:** DAPE reported strong device-dependent results at nominal 30°C. This is important practical evidence but still needs broader replication across devices/labs.
12. **Forum troubleshooting:** anecdotal claims about old enzyme, exact storage lifetimes, arbitrary PEG additions and extreme DNA ratios were inconsistent and were not promoted without primary/manufacturer support.

## Research gaps

- A quantitative kinetic model of T5 chew-back under TEDA-scale enzyme concentrations.
- Systematic comparison of T5 formulations and buffers on actual assembly substrates.
- A public dataset linking fragment length and T5 exposure to complete-fragment destruction probability.
- Prospective comparison of TEDA, TLTC and DAPE on identical small/medium/large constructs.
- Better data for 5′-overhang restriction vectors across diverse cohesive-end sequences.
- A broad cut-to-homology heterology map beyond the TLTC proof-of-principle experiments.
- Systematic competent-cell benchmarking with matched TEDA product rather than only intact plasmid.
- Large-plasmid and high-fragment-count TEDA benchmarks with modern hosts and high-fidelity PCR systems.
- Better sequence-structure models for exposed TEDA 3′ overhangs.
- Automated T5 substrate-state representation in cloning software.
- Direct comparison of programmable-nuclease + TEDA versus programmable-nuclease + Gibson/HiFi.
- Library-scale TEDA data quantifying transformation/population bottlenecks.
- Better provenance-aware sequencing rules for PCR-linearized versus restriction-preserved backbones.
- A maintained TEDA-specific open design tool combining overlap design, vector-end topology and chew-back risk.

## Full sources

### Core TEDA literature

1. Xia Y, Li K, Li J, Wang T, Gu L, Xun L. **T5 exonuclease-dependent assembly offers a low-cost method for efficient cloning and site-directed mutagenesis.** *Nucleic Acids Research* 47:e15 (2019). DOI: 10.1093/nar/gky1169. PMID: 30462336. PMCID: PMC6379645.
2. Yu F, Li X, Wang F, Liu Y, Zhai C, Li W, Ma L, Chen W. **TLTC, a T5 exonuclease-mediated low-temperature DNA cloning method.** *Frontiers in Bioengineering and Biotechnology* 11:1167534 (2023). DOI: 10.3389/fbioe.2023.1167534. PMID: 37635997. PMCID: PMC10457141.
3. **DAPE cloning with modified primers for producing designated lengths of 3′ single-stranded ends in PCR products.** *PLOS ONE* (2024/2025 online/PMC record). PMCID: PMC11825038.
4. Fu C et al. **Hot Fusion: an efficient method to clone multiple DNA fragments as well as inverted repeats without ligase.** *PLOS ONE* 9:e115318 (2014).
5. Gibson DG et al. **Enzymatic assembly of DNA molecules up to several hundred kilobases.** *Nature Methods* 6:343–345 (2009).
6. Gibson DG. **Enzymatic assembly of overlapping DNA fragments.** *Methods in Enzymology* 498:349–361 (2011).

### Mechanistic / T5 exonuclease sources

7. Garforth SJ, Ceska TA, Suck D, Sayers JR. **Mutagenesis of conserved lysine residues in bacteriophage T5 5′-3′ exonuclease suggests separate mechanisms of endo- and exonucleolytic cleavage.** *PNAS* 96:38–43 (1999). PMID: 9874768.
8. Structure-specific T5 5′ nuclease / exonuclease biochemical literature establishing substrate-processing properties.
9. New England Biolabs. **T5 Exonuclease** product and FAQ resources, including activity in NEBuffers, inability to initiate on closed supercoiled dsDNA, activity on nicked circular DNA/ssDNA, and guidance for supplemented assembly workflows.
10. New England Biolabs. **T5 Exonuclease vs Lambda Exonuclease** technical FAQ.
11. New England Biolabs. **NEBuilder HiFi + supplemental T5 Exonuclease for distal vector homology** FAQ.

### T5-based mutagenesis / programmable linearization hybrids

12. She W et al. **Rapid and Error-Free Site-Directed Mutagenesis by a PCR-Free In Vitro CRISPR/Cas9-Mediated Mutagenic System.** *ACS Synthetic Biology* 7:2236–2244 (2018). DOI: 10.1021/acssynbio.8b00245. PMID: 30075075.
13. **FnCas12a and T5 exonuclease mediated site-directed mutagenesis (CT5-SDM).** *Applied Microbiology and Biotechnology* (2020). PMID: 32152687.
14. 2025 programmable pAgo nuclease study demonstrating pAgo-linearized vector insertion using a low-temperature T5-exonuclease cloning workflow. PMCID: PMC12657969.
15. CRISPR/programmable-endonuclease assembly reviews covering T5-exonuclease combinations.

### Competent-cell / host context

16. Xia et al. 2019 host-strain and competent-cell comparison within the core TEDA paper.
17. **Escherichia coli BW25113 Competent Cells Prepared Using a Simple Chemical Method Have Unmatched Transformation and Cloning Efficiencies.** (2022). PMCID: PMC8989280.

### Adjacent homology-assembly literature

18. Li MZ, Elledge SJ. **Harnessing homologous recombination in vitro to generate recombinant DNA via SLIC.** *Nature Methods* 4:251–256 (2007).
19. Zhang Y et al. **SLiCE: a novel bacterial cell extract-based DNA cloning method.** *Nucleic Acids Research* 40:e55 (2012).
20. In-Fusion cloning primary/proprietary-method literature and current manufacturer documentation.
21. MUPAC / patch-cloning T5-exonuclease mutagenesis literature.
22. Current programmable-endonuclease seamless-assembly review. PMCID: PMC10377497.

### Software / deterministic resources

23. OpenCloning.
24. Primer3 and NCBI Primer-BLAST.
25. BLAST+ / NUPACK or equivalent thermodynamics / SnapGene / NEB Enzyme Finder.
