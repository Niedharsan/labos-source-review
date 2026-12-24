# De Novo Synthetic Construction — scientific reference

This is imported scientific knowledge, not an executable workflow. The persistent scientist interprets the objective, chooses methods and designs, evaluates exceptions, and reviews evidence. Preserve supplied design values.

Source report: `reports/method_de-novo-synthetic-construction_practical_reasoning.md` (SHA256 `d4eff917c0873325113ea7f1f39238d3dbb2f9026125a91944e9b6692372e003`). Research date: 2026-09-02.
The 24 practical observations are retrieved separately with `filters={"method_id":"de-novo-synthetic-construction","facet":"observation"}`.
Source grades/confidence and citations are inherited from the provided synthesis; primary documents have not been independently reverified by this import.

## Scope

De novo synthetic construction begins from a **desired digital DNA sequence**, not from a pre-existing physical copy of that sequence.

The desired material may be realized as:

- individual synthetic oligonucleotides;
- annealed or extended oligo-derived synthons;
- linear double-stranded gene fragments;
- sequence-verified cloned genes;
- multiple verified synthetic blocks;
- a plasmid delivered with a synthetic insert already cloned into a specified vector;
- or, at larger scales, hierarchically assembled chromosome/genome segments.

This family is deliberately distinct from **PCA/oligo stitching**. PCA is one possible low-level method for converting overlapping oligos into dsDNA. De novo synthetic construction is the higher-level design decision that asks:

> What parts of the desired final construct should be synthesized from sequence information, in what physical form, with what sequence redesign, at what boundaries, and through which downstream assembly/propagation route?

It is also distinct from conventional cloning because the input DNA sequence need not exist in nature or in inventory.

Typical use cases include:

- a gene that is absent from available templates;
- a heavily mutated or recoded gene;
- a pathway containing many planned sequence edits;
- a fragment containing many distributed mutations that would be cumbersome to introduce serially;
- standardized coding sequences for heterologous expression;
- synthetic regulatory DNA;
- DNA with added/removal of restriction or Type IIS sites;
- variant libraries;
- entire redesigned plasmid payloads;
- synthetic chromosome/genome construction.

A useful conceptual hierarchy is:

**digital sequence → manufacturable sequence → physical synthetic units → verified blocks → assembled construct → propagated material → functionally validated construct**

Each arrow is a separate failure layer.

---

# Canonical mechanism

There is no single canonical enzyme reaction for de novo synthetic construction. The canonical workflow is instead a **materialization pipeline**.

1. **Specify the intended final sequence.**
2. **Annotate immutable versus editable sequence.**
3. **Screen the sequence for manufacturability and biological propagation risks.**
4. **Choose a physical representation**, for example:
   - oligos;
   - linear dsDNA fragment(s);
   - cloned synthetic gene;
   - synthetic blocks;
   - larger hierarchical assemblies.
5. **Compile assembly interfaces** directly into the synthetic DNA where useful.
6. **Synthesize and error-correct** the DNA units.
7. **Sequence-verify** either the individual units or a clonal construct.
8. **Assemble units into the desired destination** if the synthesis provider did not deliver the final construct.
9. **Propagate in a compatible host/vector system.**
10. **Validate the full final construct**, including biological sequence and physical identity.

At small scale, synthesis often starts from chemically synthesized oligonucleotides.

At gene scale, commercial workflows typically convert oligos into a linear dsDNA fragment or a clonal sequence-verified gene.

At pathway/chromosome scale, the workflow is typically hierarchical: shorter verified building blocks are assembled into larger blocks, which are then combined by in-vitro or in-vivo assembly.

The key practical insight is:

> The final biological sequence and the most manufacturable intermediate sequence representation are not always the same design problem.

---

# Hidden constraints

1. **Manufacturability is sequence-dependent.** Repeats, homopolymers, extreme or highly nonuniform GC, palindromes and stable secondary structures are recurrent synthesis liabilities.
2. **Vendor complexity rules differ.** A sequence rejected by one product class or provider may be accepted by another.
3. **A product-level rejection is not proof of physical impossibility.**
4. **Coding sequence creates design freedom through synonymous codons**, but synonymous changes are not automatically biologically neutral.
5. **Noncoding functional sequence often has much less redesign freedom.**
6. **Repeat-rich functional RNAs are a special case:** the very repetition that makes synthesis difficult may be required for function.
7. **Synthesis boundary placement matters.** A repeated or extreme-GC sequence at a fragment end can be more problematic than the same motif internal to a different fragment.
8. **Assembly boundary placement matters separately from synthesis boundary placement.**
9. **A fragment can be synthesis-compatible but difficult to clone or propagate.**
10. **A construct can be sequence-correct before transformation and then mutate under host selection.**
11. **Toxicity can arise from unintended expression in E. coli**, even when the final construct is intended for a eukaryotic host.
12. **Cryptic bacterial promoters, RBSs and internal translation starts can make synthetic eukaryotic DNA unstable in bacterial propagation.**
13. **High-copy vectors increase the selective burden of toxic or unstable inserts.**
14. **Direct and inverted repeats can recombine after delivery.**
15. **Long homopolymers can undergo synthesis, PCR, sequencing and propagation slippage.**
16. **The exact delivered fragment end state matters.** Some vendor fragments carry universal adapters; others can be ordered without them.
17. **Universal adapters can be useful primer handles but can become unwanted sequence if not removed.**
18. **A vendor's “gene synthesis” product may be delivered in a vector rather than as a free linear fragment.**
19. **A final plasmid-delivery service can bypass in-house cloning even when only the insert is chemically synthesized.**
20. **Custom-vector onboarding has its own sequence and architecture constraints.**
21. **The vendor's required insertion site may need unique flanking sequence.**
22. **Existing vector inventory can be more valuable than synthesizing an entire plasmid from scratch.**
23. **Whole-plasmid synthesis is often unnecessary when only a small region differs from an existing verified backbone.**
24. **Conversely, extensive distributed edits can make reuse of an old backbone more cumbersome than ordering a redesigned construct.**
25. **Error burden is representation-dependent.** Oligo pools require more error correction than sequence-verified clonal genes.
26. **A “sequence-verified insert” does not necessarily prove the entire vector backbone is correct.**
27. **Whole-plasmid validation is increasingly practical and should be considered for high-value constructs.**
28. **Large synthetic constructs are normally built hierarchically because it isolates errors and reduces combinatorial assembly burden.**
29. **Hierarchical construction creates reusable inventory if each block is verified and archived.**
30. **More levels of hierarchy add more interfaces and handling, so hierarchy should solve a real complexity problem rather than be added automatically.**
31. **Genome-scale projects require debugging after sequence assembly.** A sequence can be synthetically correct but biologically deleterious.
32. **Codon optimization for expression and codon redesign for manufacturability are different objectives.**
33. **A sequence can be optimized for synthesis while becoming worse for expression, RNA folding, cotranslational protein folding or regulation.**
34. **Restriction-site domestication is nearly free when performed during synthesis, but only if the nucleotide changes are biologically acceptable.**
35. **Type IIS assembly overhangs, Gibson homology, Gateway sites, recombination sites, barcodes and validation landmarks can be compiled into synthetic DNA at design time.**
36. **A synthetic fragment can remove several future cloning steps if downstream routing is planned before ordering.**
37. **Library synthesis has population-level constraints:** even when every sequence is digitally specified, amplification and synthesis can skew abundance.
38. **Synthetic DNA can be used as a repair template or intermediate without ever becoming a standalone plasmid.**
39. **A synthetic construct should be treated as material only after its physical identity and topology have actually been established.**
40. **The same intended sequence can have multiple valid physical construction routes.**

---

# Route-enabling modifications

High-priority transformations identified across the evidence:

- synthesize only the region that differs and reuse the verified backbone;
- order the synthetic insert directly in the final destination vector when the vendor supports it;
- move synthesis boundaries away from repeats, homopolymers or extreme-GC windows;
- place difficult motifs internally within a larger block rather than at PCR/assembly termini;
- split long targets into independently sequence-verified blocks;
- move assembly seams to unique, thermodynamically favorable sequence;
- synonymously recode only the local coding region causing synthesis complexity;
- preserve rare codons or synonymous patterns when translation kinetics may matter;
- remove unwanted restriction/Type IIS sites during synthesis rather than by later mutagenesis;
- add desired restriction/Type IIS sites during synthesis;
- add Gibson/HiFi homology directly to synthetic fragments;
- add Golden Gate overhang grammar directly to synthetic blocks;
- insert barcodes, watermarks or diagnostic restriction sites while sequence is already being redesigned;
- introduce or remove cryptic E. coli promoter/RBS/start-codon features if propagation instability is predicted;
- interrupt toxic cryptic bacterial translation with a biologically removable intron where the final host splices it appropriately;
- move a toxic sequence into a low-copy or specialized propagation vector rather than altering its biology;
- split fixed repetitive noncoding DNA into very short synthons and assemble locally by Golden Gate;
- use a different commercial product class when a linear fragment is rejected but a clonal gene is accepted;
- use an alternate supplier whose manufacturability model accepts the sequence;
- change physical representation from long oligos to shorter blocks;
- use mismatch-error correction when making DNA in-house from oligos;
- sequence-verify blocks before higher-order assembly;
- reuse already verified synthetic blocks rather than resynthesizing them;
- treat the final construct as a sequence object and compare it base-for-base to the design after all synthesis and cloning steps.

---

# Hybrid strategies

## Synthetic dsDNA + Gibson/HiFi

A linear synthetic fragment can be ordered with terminal homology to an existing vector or adjacent fragments.

Why this helps:

- no PCR is needed to add overlaps;
- multiple mutations or recoding changes are incorporated at once;
- boundaries can be selected for synthesis and assembly quality rather than natural restriction sites.

## Synthetic dsDNA + Golden Gate

Type IIS sites and overhangs can be compiled into the synthetic blocks.

Why this helps:

- difficult internal sequence can be divided into reusable modules;
- overhangs specify order;
- internal Type IIS sites can be removed during synthesis if biologically permissible.

## Synthetic dsDNA + restriction cloning

A synthetic fragment can arrive with planned restriction sites already present.

This remains useful when:

- an existing destination vector has robust unique sites;
- no seamless junction is required;
- the restriction sites provide future reuse/diagnostic value.

## Synthetic fragment + existing vector backbone

Only the changed region is synthesized. The rest of the plasmid comes from verified inventory.

This is often the highest-leverage route when:

- the backbone already exists;
- only the insert or a localized region changes;
- whole-plasmid resynthesis would add cost and introduce unnecessary uncertainty.

## Clonal synthetic gene delivered directly in final vector

Current providers allow synthetic genes to be delivered already cloned in standard or onboarded custom vectors.

This can bypass:

- fragment resuspension;
- in-house assembly;
- bacterial transformation;
- colony screening;
- insert sequencing.

It does **not** remove the need to verify the final plasmid map and, for important constructs, whole-plasmid identity.

## Synthetic blocks + yeast homologous recombination

Yeast can assemble many overlapping synthetic dsDNA blocks into very large constructs.

This has been central to synthetic-genome projects and is useful when bacterial in-vitro assembly is no longer the most convenient scale.

## Synthetic blocks + hierarchical chromosome construction

Sc2.0 and bacterial synthetic-genome projects demonstrate a recurring architecture:

**small verified blocks → intermediate chunks → larger chromosome sections → functional genome**

The main practical value is debugging locality: a bad sequence can be isolated to a particular block rather than rediscovered after whole-genome assembly.

## Oligo extension + Golden Gate for vendor-rejected repetitive genes

A 2024 study split difficult repetitive noncoding genes into short synthons, generated each synthon separately from oligos, then joined them with Golden Gate.

The method is valuable because it changes the interaction graph: repeated sequences that would misanneal in one large synthesis pool are handled in separate local reactions.

---

# Failure / rescue map

| Observed failure | Causes worth separating | Discriminating checks | Rescue routes | Predictable pre-experiment? |
|---|---|---|---|---|
| Vendor rejects sequence | repeats, GC extremes, homopolymer, hairpin, product-specific rules | vendor complexity report; independent sequence analysis | local recoding; move boundary; alternate product/supplier; local assembly | Often |
| One supplier rejects, another accepts | proprietary manufacturability models differ | run multiple supplier analyzers | switch supplier/product rather than redesign biology | Yes |
| Linear fragment rejected but gene service possible | fragment manufacturing limits, not sequence impossibility | product-class comparison | order clonal gene/vector product | Often |
| Coding sequence is “complex” | repeat/GC/homopolymer features | synonym-space scan | synonymous redesign with biological constraints | Often |
| Noncoding repeat cannot be recoded | exact sequence required | functional annotation | short-synthon Golden Gate / alternate physical representation | Yes |
| Synthetic fragment arrives but cloning fails | end design, adapters, vector incompatibility, concentration | full fragment/vector simulation; concentration check | remove adapters; change assembly; order directly in final vector | Often |
| Correct insert but plasmid unstable | cryptic bacterial expression, repeat recombination, high copy, toxicity | whole-plasmid sequence; cryptic-expression scan; host comparison | synonymous negative design; intron; low-copy vector; stable host | Often |
| Correct plasmid mutates after propagation | strong selective pressure or recombination | compare early vs later whole-plasmid sequence | lower copy; different host; cooler growth; redesign cryptic expression | Partly |
| Repeated one-base errors in in-house synthesis | oligo synthesis defects | map mutations to source oligos | reorder/purify culprit; mismatch correction | After sequencing |
| Random dispersed errors | oligo/PCR errors | multi-clone sequencing | error correction; verified commercial fragment | Partly |
| Multi-block assembly misses a block | poor junction, wrong stoichiometry, repeated overlap | assembly simulation and junction checks | move seam; reduce fragment count; hierarchy | Often |
| Large synthetic construct is sequence-correct but nonfunctional | biological design bug | compare with native/partial constructs; phenotype | revert/localize synthetic changes | Not fully |
| Whole construct differs from design outside insert | source vector was wrong or changed during propagation | whole-plasmid sequencing | rebuild from verified backbone; correct source inventory | Yes after sequencing |
| Library variants skew/drop out | synthesis/amplification bias, repeats, shared flanks | NGS representation | redesign flanks; subpool; reduce shared repeats; normalize | Partly |
| Long synthetic fragment difficult to amplify | GC/secondary structure/repeats | PCR simulation/structure scan | move boundaries; use fragment directly; split block | Often |
| Vendor-provided adapters interfere with cloning | adapter-aware end mismatch | inspect exact delivered sequence | order adapter-off or remove by PCR/restriction | Yes |
| Custom-vector onboarding fails | insertion site not unique, local repeats, vector architecture | provider intake requirements + full vector sequence | move insertion site; use standard vector; assemble in-house | Yes |

---

# Reagent / inventory knowledge

## Linear synthetic dsDNA fragments

Current 2026 offerings illustrate that “synthetic fragment” is not one standardized material.

### IDT gBlocks / gBlocks HiFi
Current IDT documentation lists:

- gBlocks as dsDNA fragments in the hundreds-to-low-thousands bp range;
- gBlocks HiFi as NGS-verified higher-fidelity fragments within a narrower long-fragment range;
- repeats, hairpins and GC extremes as manufacturability liabilities;
- support for splitting larger sequences into multiple fragments.

The important practical point is not the exact current size limit, which can change. It is that:

> **Fragment length and complexity are jointly constrained.**

### IDT eBlocks
eBlocks are positioned as higher-throughput short dsDNA fragments, emphasizing plate format and no mandatory universal flanking sequence.

### Twist Gene Fragments
Current Twist documentation offers linear dsDNA gene fragments and allows adapter-on or adapter-off configurations.

Twist explicitly warns that:

- repeats;
- homopolymers;
- global/local GC;
- sequence complexity

affect manufacture.

### Adapters
Vendor universal adapters are not always neutral.

They can be useful for:

- common amplification;
- pooled retrieval;
- standardized restriction processing.

They are undesirable when:

- the exact terminal sequence matters;
- homology assembly expects other ends;
- the fragment will be used directly without PCR.

## Clonal synthetic genes

A clonal gene product has an important practical advantage over a linear fragment:

- the supplier has already performed cloning/selection and sequence verification.

This moves effort from the user's lab to the manufacturing service.

Current IDT and Twist services support genes in standard or customer-provided/onboarded vectors, subject to vector requirements.

## Custom-vector onboarding

Custom vector onboarding should be treated as inventory infrastructure.

If many future genes will use the same destination:

- the one-time onboarding/validation burden may remove repeated in-house cloning steps.

Current vendor constraints include:

- bacterial replication origin;
- selectable marker;
- a defined insertion site;
- sufficient unique flanking sequence;
- compatible vector size/propagation behavior.

Different vendors impose different requirements.

## Synthetic oligos

For in-house construction, oligo synthesis quality remains the fundamental fidelity bottleneck.

Useful options include:

- shorter oligos;
- stronger purification for selected oligos;
- mismatch-removal steps;
- sequence verification before higher-level assembly.

## Mismatch correction

Primary studies demonstrate several viable error-correction concepts:

- MutS mismatch binding/depletion;
- consensus shuffling;
- mismatch-specific endonuclease cleavage such as T7 Endonuclease I.

These are especially relevant when building synthetic DNA from lower-fidelity oligo pools rather than buying a sequence-verified clone.

## Existing verified vector/backbone

The cheapest synthetic DNA is often the DNA that does **not** need to be synthesized.

If a verified vector already contains:

- origin;
- selectable marker;
- promoter;
- tag;
- regulatory context;

then synthesis can be limited to the changed payload.

## Specialized propagation hosts

Complex synthetic constructs may require host choice as part of inventory planning.

Useful properties include:

- reduced recombination;
- reduced insertion-sequence activity;
- lower plasmid copy;
- reduced basal expression.

The MDS42 work demonstrated that removal of mobile insertion sequences can improve maintenance of toxic synthetic constructs in an extreme instability case.

---

# Pre-experiment predictors

## 1. Manufacturability scan

For every prospective synthetic unit, calculate:

- global GC;
- sliding-window GC;
- longest homopolymer;
- direct repeats;
- inverted repeats;
- tandem repeats;
- palindrome/hairpin propensity;
- sequence similarity between fragments;
- difficult terminal motifs.

The AI should preserve provider-specific scores as evidence rather than translate them into one universal threshold.

## 2. Immutable/editable annotation

Every base region should be classified as:

- exact DNA required;
- protein sequence required but synonymous DNA editable;
- regulatory sequence with limited editability;
- assembly-only sequence;
- disposable intermediate sequence.

This determines which rescue routes are legal.

## 3. Local synonym search

For coding regions, enumerate synonymous variants that:

- preserve translation;
- remove local repeat/homopolymer/GC liabilities;
- avoid unwanted restriction sites;
- avoid cryptic bacterial expression where relevant.

Do not optimize outside the problematic window unless there is a separate biological objective.

## 4. Boundary optimization

Search candidate synthesis-block boundaries for:

- unique sequence;
- moderate GC;
- low secondary structure;
- absence of long repeats;
- downstream assembly compatibility.

## 5. Vendor/product feasibility comparison

Score the exact same sequence against:

- linear-fragment product;
- clonal gene product;
- complex custom synthesis;
- alternate supplier.

Represent different provider constraints independently.

## 6. Vector-reuse analysis

Compare:

- synthesize only changed region + reuse backbone;
- order final insert directly in custom vector;
- rebuild entire plasmid.

The AI should reason from the actual inventory rather than assume “de novo” means synthesize everything.

## 7. Adapter/end-state calculation

For every ordered fragment, record exact delivered sequence including:

- universal adapters;
- cloning flanks;
- restriction sites;
- homology arms.

## 8. Cryptic-expression risk

For DNA that will be propagated in E. coli, screen for:

- bacterial promoter-like elements;
- RBS-like elements;
- long unintended ORFs;
- internal translation starts;
- toxic membrane-protein-like ORFs.

## 9. Plasmid stability risk

Flag:

- long direct/inverted repeats;
- high copy;
- known toxic payloads;
- viral ITR/LTR-like elements;
- long homopolymers;
- sequence classes with known rearrangement risk.

## 10. Hierarchy decision

Estimate whether verification burden favors:

- one clonal gene;
- a few synthetic blocks;
- multi-level hierarchical assembly.

The number of levels should be justified by error localization and scale.

## 11. Library-representation model

For pooled synthesis, calculate:

- theoretical diversity;
- expected molecule copies per design;
- shared-flank homology;
- chimera risk;
- PCR recovery strategy.

## 12. Whole-final-sequence simulation

Before ordering, produce the exact final construct after:

- synthesis;
- adapter removal;
- cloning/assembly;
- site destruction/creation;
- frame/start/stop consequences.

---

# Things an AI might overlook

- **“Synthetic DNA” is not one material class.** Oligos, linear fragments, clonal genes and verified blocks have different error and handling profiles.
- A vendor rejection is a statement about a **specific manufacturing pipeline**, not necessarily about physical impossibility.
- The most powerful synthesis workaround can be **moving the boundary**, not changing the sequence.
- Exact repetitive noncoding DNA can sometimes be built locally even when standard commercial synthesis rejects it.
- Codon optimization for expression and redesign for synthesis are different objectives.
- Synonymous changes can alter RNA behavior, translation kinetics and protein folding.
- If only 10% of a plasmid changes, de novo synthesis does not imply rebuilding the other 90%.
- Conversely, many distributed edits can make a synthetic replacement cheaper and cleaner than serial mutagenesis.
- A synthetic fragment can arrive already carrying the next method's homology/sites/overhangs.
- Vendor universal adapters are part of the delivered molecule and must be modeled explicitly.
- A clonal gene can bypass a large amount of downstream lab work.
- Custom-vector onboarding is reusable infrastructure, not a per-gene nuisance, when many genes share the destination.
- A plasmid can fail after correct synthesis because of **bacterial propagation biology**.
- Cryptic bacterial expression is a pre-experiment-predictable instability risk.
- Low-copy/stable hosts can rescue biologically fixed sequence without altering the payload.
- Sequence verification of the insert is not the same as whole-plasmid verification.
- Error correction is useful only when heterogeneity is unintended.
- Hierarchical assembly is valuable because it localizes errors and creates reusable verified material.
- Synthetic blocks should become inventory once verified.
- At genome scale, a correct sequence can still be a bad biological design.
- De novo construction should therefore be modeled as **digital design + manufacturability + materialization + assembly + propagation + biological validation**, not as a single cloning reaction.

---

# Contradictory / uncertain evidence

## Codon optimization

Commercial synthesis resources frequently recommend codon optimization to reduce synthesis complexity and sometimes to improve heterologous expression.

However, peer-reviewed literature establishes that synonymous codon changes can alter:

- translation rate;
- mRNA stability;
- cotranslational folding;
- protein structure/function.

Therefore:

> Codon optimization is not a universal manufacturability rescue and should not be represented as biologically neutral.

The safer AI abstraction is to optimize only the necessary properties under explicit biological constraints.

## Vendor complexity thresholds

IDT, Twist and GenScript publish different thresholds and use different scoring systems.

This is not a contradiction in chemistry; it reflects:

- different synthesis platforms;
- product classes;
- proprietary empirical models;
- custom exception workflows.

An AI should never create a fictional “industry maximum repeat length” by averaging them.

## Linear fragment versus clonal gene

A sequence rejected as a linear fragment may still be manufacturable as a clonal custom gene because the production/selection workflow differs.

This means “not synthesizeable as fragment” and “not constructible” are not equivalent.

## Purification/error rate

Raw synthetic fragments, high-fidelity fragments and clonal genes have different QC models.

A single numerical “gene synthesis error rate” is therefore misleading.

## Repeat avoidance versus repeat function

Most vendor guidance correctly treats repeats as synthesis liabilities.

Yet the 2024 repetitive-gene assembly study shows that exact repeats can be essential functional sequence and can be constructed by changing the assembly architecture rather than redesigning the repeats.

## High-copy propagation

High-copy plasmids are convenient for DNA yield but can increase instability/toxicity for difficult inserts.

Low-copy vectors improve stability in many cases but reduce DNA yield and are not universally better.

## Whole-plasmid synthesis

Commercial services may deliver a final plasmid containing a synthesized insert, but this does not imply every base of the plasmid was synthesized de novo.

For LabOS reasoning, the important distinction is the **delivered physical final construct**, not marketing wording.

---

# Research gaps

1. No open universal manufacturability model matches the predictive power of multiple vendors' private manufacturing datasets.
2. Provider complexity scores are difficult to compare directly because features and thresholds differ.
3. There is limited public evidence on the exact crossover where ordering a clonal gene becomes more efficient than linear-fragment + in-house cloning.
4. Whole-plasmid error rates after vendor cloning/propagation are not consistently reported in directly comparable formats.
5. The best algorithm for minimal synonymous redesign that preserves expression/folding while fixing synthesis complexity remains unresolved.
6. Modern datasets linking specific vendor-rejection features to successful alternative assembly routes are sparse.
7. Noncoding repetitive DNA remains substantially harder to redesign because sequence freedom is limited.
8. Cryptic bacterial expression prediction is improving, but promoter/RBS models still have false positives/negatives.
9. A unified tool that optimizes both synthesis boundaries and downstream assembly boundaries was not identified.
10. Hierarchical assembly depth is usually chosen empirically rather than by an explicit error/cost model.
11. Synthetic blocks stored as lab inventory need better provenance/passaging/whole-sequence tracking.
12. Library-synthesis abundance bias needs better integration into ordinary cloning-design software.
13. New enzymatic DNA synthesis platforms may shift current sequence constraints, so provider-specific rules must be versioned by date.
14. Genome-scale synthetic construction still requires substantial biological debugging after the DNA itself is sequence-correct.
15. Open benchmarking of DNA Chisel, GeneDesign, vendor optimizers and newer design systems on the same difficult sequences would materially improve AI planning.

---

# Full sources

1. **Hughes RA, Ellington AD.** Synthetic DNA Synthesis and Assembly: Putting the Synthetic in Synthetic Biology. *Cold Spring Harbor Perspectives in Biology*. 2017;9:a023812.  
   https://pmc.ncbi.nlm.nih.gov/articles/PMC5204324/

2. **Gibson DG et al.** Complete chemical synthesis, assembly, and cloning of a Mycoplasma genitalium genome. *Science*. 2008. PMID 18218864.  
   https://pubmed.ncbi.nlm.nih.gov/18218864/

3. **Gibson DG et al.** One-step assembly in yeast of 25 overlapping DNA fragments to form a complete synthetic Mycoplasma genitalium genome. *PNAS*. 2008;105:20404–20409.  
   https://pmc.ncbi.nlm.nih.gov/articles/PMC2600582/

4. **Gibson DG et al.** Creation of a bacterial cell controlled by a chemically synthesized genome. *Science*. 2010;329:52–56. DOI 10.1126/science.1190719.  
   https://www.science.org/doi/10.1126/science.1190719

5. **Fredens J et al.** Total synthesis of Escherichia coli with a recoded genome. *Nature*. 2019;569:514–518.  
   https://pmc.ncbi.nlm.nih.gov/articles/PMC7039709/

6. **James JS et al.** The design and engineering of synthetic genomes. *Nature Reviews Genetics*. Published 2024; volume 26 (2025):298–319.  
   https://www.nature.com/articles/s41576-024-00786-y

7. **Koster CC et al.** De novo design of synthetic microbial genomes. *Nature Reviews Bioengineering*. 2026.  
   https://www.nature.com/articles/s44222-026-00410-0

8. **Zhang W, Mitchell LA, Bader JS, Boeke JD.** Synthetic Genomes. *Annual Review of Biochemistry*. 2020;89:77–101.  
   https://www.annualreviews.org/content/journals/10.1146/annurev-biochem-013118-110704

9. **Building genomes to understand biology.** *Nature Communications*. 2020.  
   https://www.nature.com/articles/s41467-020-19753-2

10. **Methods to Synthesize Large DNA Fragments for a Synthetic Yeast Genome.** *Cold Spring Harbor Protocols*. 2017.  
    https://cshprotocols.cshlp.org/content/2017/3/pdb.prot080978.full

11. **Richardson SM et al.** GeneDesign 3.0 is an updated synthetic biology toolkit. *Nucleic Acids Research*. 2010;38:2603–2606.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC2860129/

12. **Hoover DM, Lubkowski J.** DNAWorks: an automated method for designing oligonucleotides for PCR-based gene synthesis. *Nucleic Acids Research*. 2002;30:e43.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC115297/

13. **Carr PA et al.** Protein-mediated error correction for de novo DNA synthesis. *Nucleic Acids Research*. 2004;32:e162.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC534640/

14. **Binkowski BF et al.** Correcting errors in synthetic DNA through consensus shuffling. *Nucleic Acids Research*. 2005;33:e55.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC1072806/

15. **Wan W et al.** Error removal in microchip-synthesized DNA using immobilized MutS. *Nucleic Acids Research*. 2014.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC4081059/

16. **T7 Endonuclease I Mediates Error Correction in Artificial Gene Synthesis.** 2016. PMID 27334914.  
    https://pubmed.ncbi.nlm.nih.gov/27334914/

17. **Nguyen MTA et al.** Enzymatic Assembly of Small Synthetic Genes with Repetitive Elements. *ACS Synthetic Biology*. 2024;13:963–968. DOI 10.1021/acssynbio.3c00665.  
    https://pubs.acs.org/doi/10.1021/acssynbio.3c00665

18. **Csörgő B et al.** Reduced evolvability of Escherichia coli MDS42, an IS-less cellular chassis for molecular and synthetic biology applications. *Microbial Cell Factories*. 2010;9:38.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC2891674/

19. **Cryptic prokaryotic promoters explain instability of recombinant neuronal sodium channels in bacteria.** 2021.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC7948969/

20. **CryptKeeper: a negative design tool for reducing unintentional gene expression in bacteria.** *Synthetic Biology*. 2024.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC11398486/

21. **Prevalence of errors in lab-made plasmids across the globe.** *Nucleic Acids Research*. 2025;53:gkaf697.  
    https://academic.oup.com/nar/article/53/14/gkaf697/8222435

22. **Liu Y, Yang Q, Zhao F.** Synonymous but Not Silent: The Codon Usage Code for Gene Expression and Protein Folding. *Annual Review of Biochemistry*. 2021;90:375–401.  
    https://www.annualreviews.org/content/journals/10.1146/annurev-biochem-071320-112701

23. **Critical reflections on synthetic gene design for recombinant protein expression.** *Current Opinion in Structural Biology*. 2016;38:155–162.  
    https://pubmed.ncbi.nlm.nih.gov/27449695/

24. **IDT.** gBlocks and gBlocks HiFi Gene Fragments — current 2026 product/complexity guidance.  
    https://www.idtdna.com/pages/products/genes-and-gene-fragments/double-stranded-dna-fragments/gblocks-gene-fragments

25. **IDT.** gBlocks sequence motifs / complexity FAQ.  
    https://www.idtdna.com/pages/support/faqs/what-types-of-sequence-motifs-should-be-avoided-when-ordering-gblocks-gene-fragments-

26. **IDT.** Custom Gene Synthesis — clonal sequence-verified genes and custom-vector onboarding.  
    https://www.idtdna.com/pages/products/genes-and-gene-fragments/custom-gene-synthesis

27. **IDT.** eBlocks Gene Fragments.  
    https://www.idtdna.com/pages/products/genes-and-gene-fragments/double-stranded-dna-fragments/eblocks-gene-fragments

28. **Twist Bioscience.** Gene Fragment Cloning Guidelines.  
    https://www.twistbioscience.com/resources/protocol/gene-fragment-cloning-guidelines

29. **Twist Bioscience.** Gene Synthesis sequence design and complexity FAQ / Manufacturability Analyzer.  
    https://www.twistbioscience.com/faq/gene-synthesis/are-there-any-sequence-limitationsdesign-guidelines-genes-which-i-should-follow  
    https://www.twistbioscience.com/products/genes/manufacturability-analyzer

30. **Twist Bioscience.** Custom Vector Onboarding / Vectors.  
    https://www.twistbioscience.com/products/genes/vectors

31. **Twist Bioscience.** Multiplexed Gene Fragment design guidelines/FAQ.  
    https://www.twistbioscience.com/faq/multiplexed-gene-fragments

32. **GenScript.** Gene Synthesis and Complex Sequence Synthesis guidance.  
    https://www.genscript.com/gene_synthesis.html  
    https://www.genscript.com/complex-sequence.html

33. **Zulkower V, Rosser S.** DNA Chisel: a versatile sequence optimizer. *Bioinformatics*. 2020;36:4508–4509. Source repository:  
    https://github.com/Edinburgh-Genome-Foundry/DnaChisel

34. **Synthetic Genomics From a Yeast Perspective.** *Frontiers in Bioengineering and Biotechnology*. 2022.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC8979029/

35. **Yeast 2.0—connecting the dots in the construction of the world's first functional synthetic eukaryotic genome.** *FEMS Yeast Research*. 2018.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC5894084/

36. **Building a eukaryotic chromosome arm by de novo design and synthesis.** *Nature Communications*. 2023.  
    https://www.nature.com/articles/s41467-023-43531-5

37. **ResearchGate and specialist-forum searches** for vendor rejection, gene-synthesis difficulty, repetitive DNA, toxic synthetic genes and unstable plasmids. These were used only to identify hypotheses and confirm saturation; no quantitative recommendation above depends on untriangulated anecdotal evidence.

---
