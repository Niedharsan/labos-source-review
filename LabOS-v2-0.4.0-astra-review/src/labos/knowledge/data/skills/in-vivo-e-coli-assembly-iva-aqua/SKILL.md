# Direct In-Vivo *E. coli* Assembly — scientific reference

This is imported scientific knowledge, not an executable workflow. The persistent scientist interprets the objective, chooses methods and designs, evaluates exceptions, and reviews evidence. Preserve supplied design values.

Source report: `reports/method_in-vivo-e-coli-assembly-iva-aqua_practical_reasoning.md` (SHA256 `14eae908dd6b1d3339fde35736e25711fa71569b8c889f73515d5eed83f34893`). Research date: 2026-09-02.
The 24 practical observations are retrieved separately with `filters={"method_id":"in-vivo-e-coli-assembly-iva-aqua","facet":"observation"}`.
Source grades/confidence and citations are inherited from the provided synthesis; primary documents have not been independently reverified by this import.

## Scope

This report covers plasmid assembly performed **inside ordinary laboratory *E. coli*** without a dedicated in-vitro assembly reaction. Linear DNA fragments carrying short terminal homology are introduced directly into competent cells, where endogenous DNA-processing and repair activities generate a circular recombinant plasmid.

Included variants:

- **IVA cloning:** one-tube PCR-based insertions, deletions, mutagenesis, subcloning, multi-site changes and multi-fragment assembly followed by DpnI and transformation.
- **AQUA cloning:** enzyme-free assembly of PCR- or restriction-derived fragments in ordinary *E. coli*, including combinatorial assembly and direct expression-host use.
- **DH5α-mediated assembly:** direct transformation of overlapping linear fragments into standard cloning strains.
- **iVEC:** mechanistic/host-optimized implementation emphasizing XthA-mediated end resection and PolA-dependent gap repair.
- **RLF and related high-throughput in-vivo homologous cloning:** reuse of homologous interfaces across multiple destination vectors.
- **Two-consecutive-PCR direct assembly:** a route for reducing parent-template background without relying primarily on DpnI.

It excludes λ Red/RecET recombineering as the primary mechanism; that has already been treated separately.

## Canonical mechanism

The practical canonical route is:

1. Generate two or more linear DNA fragments with homologous terminal regions.
2. If fragments were amplified from plasmids that could survive the final selection, suppress or remove parental template.
3. Transform the linear fragments directly into a competent *E. coli* strain.
4. Endogenous cellular activities process the DNA ends, allow complementary homologous regions to pair, fill gaps, seal discontinuities and propagate the circular plasmid.

### Mechanistic evidence

The pathway is **RecA-independent** in common cloning strains and does not require engineered λ Red or RecET.

Nozaki and Niki provided strong evidence that **Exonuclease III (XthA)** is a major factor: XthA resects 3′ ends to expose 5′ single-stranded overhangs, and the C-terminal region of DNA polymerase I contributes to repair/gap filling.

Later work by Jain et al. found that **RarA** also makes a substantial contribution to short-homology RecA-independent intermolecular recombination and in-vivo cloning, while residual recombination remains without RecA and RarA. Thus the safest representation is a **host repair network with multiple contributors**, not a single fully resolved pathway.

## Hidden constraints

1. **The competent-cell strain is part of the assembly chemistry.**
2. **Transformation efficiency and recombination efficiency are coupled.**
3. **A strain can be excellent for plasmid stability yet differ substantially in in-vivo assembly performance.**
4. **RecA deficiency does not abolish this cloning route.**
5. **RecET/λ Red are not required for ordinary IVA/AQUA/iVEC.**
6. **XthA is a major end-processing factor in one strong mechanistic model.**
7. **RarA contributes to RecA-independent cloning in later mechanistic work.**
8. **Residual pathways remain even when major factors are removed, so the mechanism should not be modeled as a single deterministic enzyme reaction.**
9. **Homology length is context-dependent.** Different studies successfully used different ranges; increasing overlap generally raises recovery until other constraints dominate.
10. **Homology thermodynamics matter in addition to raw length.**
11. **Short fragments can be disproportionately vulnerable to intracellular exonuclease processing.**
12. **Very small inter-edit fragments can make one-tube multi-site IVA fail even when each edit alone is easy.**
13. **Fragment count lowers overall recovery even when individual junctions are correct.**
14. **Final plasmid size lowers recovery and increases host-propagation burden.**
15. **Whole-vector PCR is still a hidden bottleneck in PCR-centric IVA.**
16. **Restriction-linearized vectors can bypass whole-vector PCR without giving up in-vivo assembly.**
17. **Repeat-rich vectors can self-recombine into unwanted circles after transformation.**
18. **AAV-type inverted repeats are a specific example where vector-only background can arise from the repeat architecture itself.**
19. **DpnI only removes appropriately methylated parent plasmid.**
20. **Parental background and assembly failure are different problems.**
21. **PCR artifacts bearing valid overlaps are genuine competing assembly substrates.**
22. **A correct in-vivo assembly can still fail to produce colonies because the final construct is toxic or unstable.**
23. **Chemical and electrocompetent cells should not be assumed interchangeable; the best route is strain/protocol dependent.**
24. **Direct in-vivo assembly is especially sensitive to the number of transformable DNA molecules because there is no pre-assembly enrichment step.**
25. **Multi-fragment library assembly adds a population-sampling bottleneck even when individual constructs are viable.**
26. **The same homologous ends can often be reused in Gibson/HiFi, In-Fusion or SLiCE if host assembly is the weak layer.**

## Route-enabling modifications

- Add homologous ends directly in PCR primer tails.
- Move the physical seam while preserving the exact final construct.
- Switch between asymmetric and symmetric distribution of the homology across primer pairs.
- Put short insertions into primer sequence rather than making separate fragments.
- Represent deletions as retained flanks joined by homology.
- Encode substitutions directly in the primer-defined homology.
- Combine insertion, deletion, mutation and subcloning operations in a single IVA design.
- Amplify insert and vector in the same tube when their PCRs are compatible.
- Restriction-linearize vectors that are not PCR-amenable.
- Reduce parental-template background with DpnI when methylation supports it.
- Use a second PCR to dilute/eliminate source plasmid template when an enzyme-free route is preferred.
- Use selection-marker logic when parent plasmids cannot survive final selection.
- Upgrade competent-cell quality before redesigning correct DNA.
- Use an iVEC-optimized strain when host activity is the limiting layer.
- Avoid known host deficiencies in major iVEC factors when direct assembly is critical.
- Merge very short fragments into adjacent fragments or encode them in primers.
- Move modification sites so inter-edit fragments are not excessively short.
- Reduce one-pot fragment count by hierarchical preassembly when complexity dominates.
- Reuse common vector interfaces for many inserts or many destination vectors.
- Switch to a defined in-vitro assembly chemistry when host-to-host variability is unacceptable.

## Hybrid strategies

### PCR + IVA
The most common route: PCR creates homology, sequence edits and exact fragment boundaries, while *E. coli* performs the final joining.

### Restriction digestion + IVA
A verified or difficult vector is cut physically and transformed with a homologous insert, preserving the backbone and bypassing whole-vector PCR.

### DpnI + IVA
DpnI removes methylated source plasmids after PCR, reducing false-positive parental colonies.

### Two-consecutive PCR + direct assembly
A second PCR uses the first PCR product as template, strongly diluting source plasmid and reducing parent background without depending solely on DpnI.

### IVA + multi-site mutagenesis
Multiple inverse-PCR primer pairs create several fragments and edits in one tube; the host assembles the edited fragments.

### AQUA + direct expression host
For compatible constructs, assembly and expression-host entry can be collapsed into one transformation rather than cloning in one strain and retransformation into another.

### IVA/RLF + vector panels
Homology interfaces can be standardized so one gene can be moved into many destination plasmids without restriction-site redesign.

## Failure / rescue

| Observed failure | Likely causes | Distinguishing checks | Rescue |
|---|---|---|---|
| No colonies | poor cells, wrong selection, no intact circular product, toxic construct | intact-plasmid transformation control; selection audit | better cells; change host; reduce complexity |
| Many parent colonies | residual methylated template or wrong selection logic | parent-only transform; parent-specific PCR | DpnI; second PCR; alternate marker logic |
| Vector PCR fails | size, repeats, GC, structure | independent vector-PCR test | restriction-linearize vector; defined assembly |
| Good PCR but few colonies | weak overlap, low molecule count, poor cells | overlap/Tm audit; transform control | stronger overlap; more competent cells |
| One edit fails in multi-site IVA | very short inter-edit fragment or bad junction | fragment-size map; single-edit controls | move edits; merge fragments; asymmetric primers |
| Multi-fragment product missing one part | low fragment molarity, weak overlap, degradation | fragment-by-fragment control | rebalance; strengthen/move overlap; hierarchy |
| Repeat-rich vector gives vector-only colonies | internal repeat recombination | vector-only transformation; structural analysis | change cut geometry; stable host; in-vitro assembly |
| Very short fragment disappears | exonuclease loss | fragment-length audit | embed in primer; merge with neighbor |
| Large construct gives few clones | lower transformation/repair/stability | intact plasmid of similar size; host comparison | fewer fragments; low-copy vector; better host |
| Correct sequence but no growth/expression | toxicity or basal expression | alternate promoter/host; lower temperature | propagation host/context change |

## Reagent / inventory knowledge

- The key reagent is not a proprietary enzyme mix but a **competent-cell preparation with known assembly behavior**.
- Cell competence should be recorded quantitatively or at least benchmarked with a control plasmid.
- DpnI is optional and only useful when parental templates are methylated and selectable.
- High-fidelity PCR remains important because most IVA/AQUA inputs are PCR-derived.
- A validated restriction-linearized backbone is valuable reusable inventory when vector PCR is difficult.
- An optimized iVEC strain can be an enabling reagent just as much as a commercial assembly mix.
- Primer designs should record **homology region (HR)** separately from **template-binding region (TBR)** because the two serve different functions.
- IVA Prime (2025) makes these two primer domains explicit and provides modern automated design.

## Pre-experiment predictors

1. **Host assembly-competence registry.** Record strain, recA/rarA/xthA/endA/hsdR-relevant genotype, competence method, control-plasmid transformation performance and prior direct-assembly success.
2. **Homology-region/TBR separation.** Treat the terminal homology and ordinary PCR-binding core as separate primer-design objects.
3. **Exact final-product simulation.** Reconstruct the intended plasmid base-for-base from the linear inputs before ordering primers.
4. **Overlap uniqueness.** Search each terminal homology against all fragments, the complete vector and repeated elements.
5. **Overlap thermodynamics.** Evaluate Tm/GC/secondary structure, not only raw length.
6. **Seam optimizer.** Slide boundaries through nearby sequence while preserving final sequence and ranking primer quality and homology behavior.
7. **Symmetric/asymmetric primer compiler.** Generate both ways of allocating homology across primer pairs for sequence-specific rescue.
8. **Short-fragment warning.** Flag physically small fragments and small inter-edit fragments that may be disproportionately degraded after transformation.
9. **Fragment-count penalty.** Treat each additional required linear molecule as an extra uptake/survival/recombination event.
10. **Final-plasmid-size penalty.** Model lower recovery and higher propagation/stability burden for large constructs.
11. **Whole-vector PCR feasibility.** Score vector size, repeats, secondary structure and GC before selecting PCR-centric IVA.
12. **Restriction-linearization alternative.** Search the vector for physical cut routes that preserve a verified backbone and expose usable homologous termini.
13. **Repeat-driven vector-background predictor.** Enumerate self-recombination products from direct/inverted repeats in linearized vector alone.
14. **Parental-template survival model.** Combine methylation, DpnI use, selectable markers, origins and final host/selection.
15. **PCR-off-target assembly graph.** Identify nonspecific amplicons that inherit one or both valid homologous ends.
16. **Transformation benchmark.** Record intact-plasmid performance for the exact cell batch and transformation method.
17. **Toxicity/stability screen.** Flag high-copy, strongly expressed, repetitive or potentially unstable final plasmids as downstream rather than assembly-only risks.
18. **Library coverage model.** For combinatorial builds, propagate the number of designed combinations through transformation and sampling depth.
19. **PCR provenance map.** Mark which final regions came from one versus two PCR rounds and scale sequencing accordingly.
20. **Method-portability check.** Recompile the same adjacency for Gibson/HiFi, In-Fusion, SLiCE or another homology method and identify which primers/fragments can be reused unchanged.

## Things an AI might overlook

- **Ordinary cloning strains can perform useful in-vivo assembly even when RecA-deficient.**
- **The host strain is effectively part of the assembly reagent mix.**
- **XthA is a major end-processing factor, but RarA and residual pathways mean the mechanism is not a one-protein system.**
- **Transformation efficiency can masquerade as recombination efficiency.**
- **A high nominal CFU/μg for supercoiled plasmid does not prove the best direct-assembly performance.**
- **Electroporation is not automatically superior to chemical transformation for linear-fragment assembly.**
- **Homology thermodynamics matter in addition to base count.**
- **The same final product may be reachable with asymmetric or symmetric homology allocation in the primers.**
- **Changing primer architecture can rescue a sequence-specific problem without changing the product.**
- **Very short fragments may be a biological substrate problem, not a primer problem.**
- **Closely spaced edits can unintentionally create a tiny physical fragment that becomes the weakest step.**
- **DpnI is background control, not assembly chemistry.**
- **A second PCR can solve parent-template contamination at the cost of more PCR-derived sequence.**
- **Genetic selection can sometimes solve parent-template background without DpnI.**
- **Whole-vector PCR is optional: restriction-linearized vector can still be assembled in vivo.**
- **Repeat-rich vector-only molecules can self-recombine into selectable backgrounds.**
- **AAV ITR-containing vectors are an experimentally documented example of that failure mode.**
- **Fragment count and final plasmid size independently reduce practical recovery.**
- **One-pot multi-site editing is best represented as fragment geometry, not as a special mutagenesis reaction.**
- **A combinatorial library requires a population model; high single-clone accuracy is not enough.**
- **The same homologous-end design can often migrate directly into an in-vitro assembly method if the host becomes the uncertain layer.**

## Contradictory / uncertain evidence

1. **Mechanism remains plural.** Nozaki & Niki provide strong XthA/PolA evidence; Jain et al. later show substantial RarA dependence. These findings are not mutually exclusive, but they prevent a single-factor model.
2. **Exonucleases can both enable and inhibit recombination.** XthA-mediated resection is productive in iVEC, while other exonucleases such as ExoI/RecJ can suppress RecA-independent recombination in other assays. “More exonuclease” is therefore not a useful general rule.
3. **Overlap length has no universal optimum.** IVA emphasized thermodynamic quality and found little extra benefit beyond a certain short-homology range in its test system; Huang et al. quantitatively found more colonies with increasing overlap over its tested range; AQUA commonly used longer overlaps. The correct abstraction is sequence- and complexity-dependent homology strength.
4. **Short overlaps can work on simple constructs.** Published lower-end successes are existence proofs, not deterministic defaults for multi-fragment or large-plasmid builds.
5. **Cell-strain ranking is protocol dependent.** Several ordinary strains work, but colony recovery varies strongly by strain and competence preparation.
6. **Chemical versus electrocompetent cells:** Kostylev et al. found chemical cells superior in their direct-assembly comparison; this should not be generalized into a universal statement about electroporation.
7. **Fragment-count limits differ by study.** Six- and seven-fragment examples exist, while Huang's quantitative study gives a more conservative practical envelope for its system. There is no universal hard ceiling.
8. **Large-plasmid limits are not single numbers.** Published successes up to the mid-teens kb range and large individual fragments demonstrate feasibility, but vector architecture, fragment count and host stability matter.
9. **Very short-fragment warning:** IVA Prime uses an empirically motivated warning around short fragments, but this should be treated as a risk band rather than an absolute cutoff.
10. **Repeat-rich vector rescue:** restriction linearization can solve vector-PCR failure but may expose new repeat-mediated self-recombination pathways.
11. **DpnI versus second PCR:** both can reduce parental template; one reduces enzyme use while the other increases PCR exposure. Neither is universally superior.
12. **AQUA troubleshooting advice on lower growth temperature for toxic constructs** is authoritative protocol experience but not a controlled comparative plasmid-stability study.
13. **Forum/ResearchGate advice** largely repeated competence, overlap and template-background issues; unsupported numerical recipes were not elevated.

## Research gaps

- A unified mechanistic model reconciling XthA, RarA, PolA and residual RecA-independent pathways.
- A large genotype-by-assembly benchmark across current commercial cloning strains.
- Quantitative prediction of fragment survival as a function of length and end sequence.
- Direct head-to-head comparison of IVA, AQUA, iVEC and Gibson/HiFi on identical constructs with identical competent cells.
- Better prediction of repeat-mediated vector-only circles.
- Prospective tests of symmetric versus asymmetric homology allocation across many sequence contexts.
- A public dataset linking overlap sequence/Tm/structure to in-vivo assembly success.
- Better data for very small fragments rather than only practical warnings.
- Systematic large-plasmid and high-fragment-count benchmarks using current high-fidelity polymerases.
- Population-level measurements for direct-assembly combinatorial libraries.
- A maintained host-genotype ontology that translates strain mutations into cloning-route implications.
- Software that jointly optimizes overlap, fragment size, parental-background logic and competent-cell choice.
- Better automated conversion of a failed IVA design to an in-vitro assembly route without reordering unnecessary primers.

## Full sources

### Foundational / primary direct-assembly literature

1. Bubeck P, Winkler M, Bautsch W. **Rapid cloning by homologous recombination in vivo.** *Nucleic Acids Research* 21:3601–3602 (1993). DOI: 10.1093/nar/21.15.3601.
2. Jacobus AP, Gross J. **Optimal Cloning of PCR Fragments by Homologous Recombination in Escherichia coli.** *PLOS ONE* 10:e0119221 (2015). DOI: 10.1371/journal.pone.0119221.
3. Kostylev M, Otwell AE, Richardson RE, Suzuki Y. **Cloning Should Be Simple: Escherichia coli DH5α-Mediated Assembly of Multiple DNA Fragments with Short End Homologies.** *PLOS ONE* 10:e0137466 (2015). DOI: 10.1371/journal.pone.0137466.
4. Beyer HM, Gonschorek P, Samodelov SL, Meier M, Weber W, Zurbriggen MD. **AQUA Cloning: A Versatile and Simple Enzyme-Free Cloning Approach.** *PLOS ONE* 10:e0137652 (2015). DOI: 10.1371/journal.pone.0137652.
5. García-Nafría J, Watson JF, Greger IH. **IVA cloning: A single-tube universal cloning system exploiting bacterial In Vivo Assembly.** *Scientific Reports* 6:27459 (2016). DOI: 10.1038/srep27459.
6. Huang F, Spangler JR, Huang AY. **In vivo cloning of up to 16 kb plasmids in E. coli is as simple as PCR.** *PLOS ONE* 12:e0183974 (2017). DOI: 10.1371/journal.pone.0183974.
7. Wang Y et al. **Restriction-ligation-free (RLF) cloning: a high-throughput cloning method by in vivo homologous recombination of PCR products.** *Genetics and Molecular Research* 14:12306–12315 (2015). DOI: 10.4238/2015.October.9.19.
8. Nozaki S, Niki H. **Exonuclease III (XthA) Enforces In Vivo DNA Cloning of Escherichia coli To Create Cohesive Ends.** *Journal of Bacteriology* 201:e00660-18 (2019). DOI: 10.1128/JB.00660-18.
9. Jain K, Wood EA, Romero ZJ, Cox MM. **RecA-independent recombination: Dependence on the Escherichia coli RarA protein.** *Molecular Microbiology* 115:1122–1137 (2021 issue; online 2020). DOI: 10.1111/mmi.14655.
10. Dutra BE, Sutera VA Jr, Lovett ST. **RecA-independent recombination is efficient but limited by exonucleases.** *PNAS* 104:216–221 (2007). DOI: 10.1073/pnas.0608293104.

### Reviews / methodological context

11. Watson JF, García-Nafría J. **In vivo DNA assembly using common laboratory bacteria: A re-emerging tool to simplify molecular cloning.** *Journal of Biological Chemistry* 294:15271–15281 (2019). DOI: 10.1074/jbc.REV119.009109.
12. 2023 review: **Applications of Programmable Endonucleases in Sequence- and Ligation-Independent Seamless DNA Assembly.**
13. Contemporary DNA-assembly reviews comparing IVA/AQUA, SLiCE, Gibson, LIC/SLIC and recombineering.
14. Current direct-assembly protocol/troubleshooting resources associated with AQUA and IVA.

### Software / deterministic resources

15. Leonte RC et al. **IVA Prime: automated primer design for in vivo assembly cloning.** *Nucleic Acids Research* 53:W330–W337 (2025). DOI: 10.1093/nar/gkaf386.
16. IVA Prime source repository / Zenodo release, GNU GPLv3.
17. **OpenCloning — In Vivo Assembly** current documentation.
18. Primer3.
19. NCBI Primer-BLAST.
20. BLAST+.
21. NUPACK or equivalent nucleic-acid thermodynamics.
22. SnapGene / exact plasmid simulation and read-to-reference validation.

### Adjacent comparative methods

23. Gibson DG et al. **Enzymatic assembly of DNA molecules up to several hundred kilobases.** *Nature Methods* 6:343–345 (2009).
24. Zhang Y, Werling U, Edelmann W. **SLiCE: a novel bacterial cell extract-based DNA cloning method.** *Nucleic Acids Research* 40:e55 (2012).
25. Li MZ, Elledge SJ. **Harnessing homologous recombination in vitro to generate recombinant DNA via SLIC.** *Nature Methods* 4:251–256 (2007).
26. García-Nafría / Watson references to older RecA-independent plasmid recombination and gap-repair studies.
27. High-throughput Campylobacter ORF cloning by in-vivo recombination in *E. coli* (Parrish et al., 2004).
28. Current 2025–2026 applied papers continuing to use ordinary *E. coli* in-vivo assembly with short terminal homology.

### Specialist discussion

ResearchGate and other specialist discussions were deliberately searched for IVA/AQUA no-colony failures, overlap length, transformation quality, toxicity and vector-PCR issues. They mainly repeated issues already covered by primary papers and published AQUA troubleshooting. Unsupported numerical advice was not promoted.
