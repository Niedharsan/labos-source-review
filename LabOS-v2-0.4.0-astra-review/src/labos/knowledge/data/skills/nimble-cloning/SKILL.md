# Nimble Cloning — scientific reference

This is imported scientific knowledge, not an executable workflow. The persistent scientist interprets the objective, chooses methods and designs, evaluates exceptions, and reviews evidence. Preserve supplied design values.

Source report: `reports/method_nimble-cloning_practical_reasoning.md` (SHA256 `a6af399be13e2c9ce4d44e98d0fde30d9a34f772d82b1eae6a2e8c6c2fea8f14`). Research date: 2026-09-02.
The 24 practical observations are retrieved separately with `filters={"method_id":"nimble-cloning","facet":"observation"}`.
Source grades/confidence and citations are inherited from the provided synthesis; primary documents have not been independently reverified by this import.

## Scope

Nimble Cloning is a standardized homologous-end cloning system built around a reusable vector cassette rather than a new final-junction chemistry.

The canonical destination vector contains the **NC frame**:

> **adapter 1 – SfiI – ccdB – SfiI – adapter 2**

The standard adapters are two unique 21-bp sequences designed as reusable homologous arms. A PCR product carrying those adapters, or a DNA sequence already stored in a compatible entry clone, can be transferred into a circular destination plasmid.

The reaction uses:

- **SfiI** to open the circular NC destination vector inside the reaction;
- **T5 exonuclease** to expose complementary single-stranded regions and enable homologous-end assembly;
- bacterial repair after transformation to finish the product.

Nimble Cloning is therefore best viewed as:

1. a **vector standardization layer**;
2. a **T5-exonuclease overlap-assembly layer**;
3. a **positive-selection layer** based on replacement of ccdB;
4. an **inventory-reuse layer** because the same adapterized fragment or entry clone can move among many NC-compatible destinations.

The method is experimentally demonstrated for:

- single-fragment cloning;
- multi-fragment assembly;
- multi-site cloning;
- scarless cloning;
- prokaryotic expression;
- plant expression;
- RNAi;
- BiFC;
- VIGS;
- CRISPR–Cas9 plant genome-editing vectors;
- reusable entry-to-destination transfer.

The central practical question is:

> Once a laboratory has an NC-frame destination inventory, what can be standardized, reused, bypassed, or recompiled so that new constructs require only the minimum new PCR/adapter work—and what observations should make an AI leave the one-pot Nimble route while preserving the same vector system?

---

## Canonical mechanism

### Destination vector

A compatible destination vector contains:

**adapter 1 – SfiI site – ccdB – SfiI site – adapter 2**

The vector is used **circular**, not pre-linearized, in the standard Nimble reaction.

### PCR-insert route

The gene/fragment is amplified with primers whose 5′ tails carry the two standard NC adapters. In the reaction:

1. SfiI cuts the two SfiI sites flanking ccdB in the circular destination.
2. T5 exonuclease processes linear DNA ends in the 5′→3′ direction.
3. Complementary homologous adapter regions anneal.
4. The assembled product is transformed.
5. Host repair completes the recombinant plasmid.
6. Loss/replacement of ccdB allows recovery in an ordinary ccdB-sensitive cloning strain.

### Entry-clone route

The original system also defines entry vectors containing:

**SfiI – adapter 1 – XcmI – ccdB – XcmI – adapter 2 – SfiI**

A DNA fragment can first be captured into an entry vector by TA cloning or Gibson-style cloning. That verified entry clone can later be transferred directly into an NC destination reaction without re-amplifying the insert.

The original study explicitly states that when an entry clone is used, its antibiotic-resistance marker should differ from the destination vector's marker so surviving entry plasmid does not masquerade as a destination recombinant.

### Multi-fragment route

Only the **outermost vector-facing junctions** need the standardized adapters. Internal fragment–fragment junctions use fragment-specific homologous overlaps.

This is one of the most important design consequences of Nimble Cloning:

> Standardization is strongest at the vector interface; internal assembly seams remain flexible.

### Multi-site route

The original study also showed that multiple NC frames can be placed in one destination:

- two inverted NC frames can receive one fragment simultaneously in sense and antisense orientation for hairpin RNA;
- distinct NC-frame adapter pairs can route different genes into separate positions in one vector.

---

# Hidden constraints

1. **Nimble Cloning requires compatible destination architecture.** A random plasmid is not automatically an NC destination.
2. **The vector backbone must normally be free of susceptible SfiI sites** for the standard one-pot reaction.
3. **Vector domestication can be real work.** The 2023 pNC toolkit removed one native SfiI site from pBI121 and five from pCAMBIA backbones before constructing compatible vectors.
4. **An internal SfiI site in an insert is also a one-pot liability.** Because SfiI is present in the reaction, a susceptible internal insert site can be cleaved.
5. **Internal SfiI does not necessarily invalidate the overall vector system.** The original authors explicitly proposed pre-linearizing the destination with SfiI and switching to Gibson assembly when the fragment of interest contains SfiI.
6. **SfiI is a multi-site enzyme.** NEB notes that efficient cleavage requires two copies of its recognition sequence, which may be on the same or different DNA molecules.
7. **Methylation can matter.** SfiI is not blocked by Dam methylation, but NEB reports impaired cleavage from overlapping Dcm methylation and blocking by some overlapping CpG-methylation contexts.
8. **SfiI is not heat-inactivated under standard NEB guidance.** Reaction termination is therefore not equivalent to simply assuming SfiI is gone.
9. **T5 exonuclease is the assembly-enabling and potentially destructive reagent.** It resects linear/nicked dsDNA and also has ssDNA endonuclease activity.
10. **Supercoiled circular DNA is resistant to T5 exonuclease until SfiI opens the vector.** This is why the circular destination can coexist with T5 in the one-pot reaction.
11. **T5 over-processing is a general risk in T5-only assembly chemistry.** TEDA/TLTC studies show that too much enzyme or prolonged exposure can reduce useful assembly.
12. **The standard 21-bp adapters are sequence in the standardized product.** They are not inherently scarless.
13. **Scarless Nimble is a different primer design.** The original paper placed homology outside the adapters so T5 could remove SfiI/adapter sequence during assembly.
14. **“Adapter-neutral expression” was tested in specific contexts, not universally.** GFP and selected fusion-protein experiments showed no detected expression difference, but this should not be extrapolated blindly to every promoter, UTR, coding junction, or RNA element.
15. **Coding fusions require frame-aware placement of the NC frame/adapters.**
16. **An adapter can be biologically benign in a noncoding junction but unacceptable inside an exact coding or regulatory boundary.**
17. **Entry-clone antibiotic identity matters.** If entry and destination share the same selectable marker, surviving entry plasmid becomes selectable background.
18. **ccdB vector propagation and recombinant selection require different host logic.** Intact ccdB NC vectors should be propagated in a ccdB-resistant strain such as DB3.1/ccdB Survival; finished recombinants can be selected in ordinary sensitive strains.
19. **F′ strains can undermine ccdB counterselection** because F-plasmid ccdA can confer resistance.
20. **Short reaction times are not equally suitable for all assembly complexities.** In the original study, single-fragment cloning tolerated very short reactions, whereas three-fragment fidelity increased with longer incubation.
21. **Vector self-ligation is a documented failure mode.** At short multi-fragment reaction time, incorrect clones were vector self-ligation products involving the residual “GGCC” overlap.
22. **Multi-fragment internal junctions are not standardized by the NC adapters.** Their overlap uniqueness, GC content, repeats, and fragment balance still require normal overlap-assembly reasoning.
23. **The original system only demonstrated a limited number of fragments.** It should not be assumed to scale like high-order Golden Gate without new evidence.
24. **Large final plasmids introduce an independent transformation/propagation burden.**
25. **The NC frame itself can be inserted into many existing vectors, but this is a one-time engineering task that must preserve local biology.**
26. **Insertion of the NC frame can replace existing reporter/MCS sequence.** That can be beneficial or destructive depending on the backbone.
27. **A standardized entry clone is reusable only if the desired final destinations use compatible boundary semantics.**
28. **Start codon, stop codon, N-terminal fusion, C-terminal fusion, and untranslated boundaries must be designed before adapter primers are ordered.**
29. **Direct-PCR and entry-clone routes have different error burdens.** Direct PCR can be faster; a verified entry clone avoids repeatedly re-amplifying the insert.
30. **Scarless mode gives up some of the fixed-primer standardization advantage** because the homology becomes destination-specific.
31. **If SfiI sites are numerous in the backbone, domesticating the whole vector may be less attractive than using Gibson/HiFi directly.**
32. **The method's ecosystem is strongest in plant vectors.** The 2023 public toolkit is extensive for plant applications, but the same depth of public inventory is not established for every organism/vector family.
33. **Current commercial Nimble Mix availability appears through NC Biotech and recent papers, but long-term global availability should be treated as inventory-dependent rather than assumed.**
34. **A method can be “Nimble-compatible” without using Nimble Mix for every build.** Once NC adapters/frames are present, the same DNA can often be rerouted through ordinary overlap assembly.

---

# Route-enabling modifications

High-value route changes found:

- insert the NC frame into a frequently used vector **once**, then reuse that destination repeatedly;
- domesticate backbone SfiI sites only during vector conversion, not for every insert;
- use an already SfiI-free backbone as the starting point for new NC destination families;
- use standard adapter-tailed PCR for routine direct transfer;
- capture a valuable/difficult insert into an entry clone once, sequence-verify it, then reuse it without repeated PCR;
- choose an entry-vector antibiotic different from the destination antibiotic;
- create the entry clone by TA capture when PCR end chemistry makes that convenient;
- create the entry clone by Gibson/HiFi using the NC adapters as homology;
- skip the entry clone entirely when a clean PCR product is already available;
- move the biological fragment boundary while retaining the same standardized outer adapter;
- use fragment-specific internal overlaps for multi-fragment assembly;
- split a difficult long amplicon into easier fragments and assemble them directly into the NC destination;
- use distinct NC adapter pairs to route different genes to separate positions in one plasmid;
- use inverted NC frames to place the same fragment into sense/antisense positions in one step;
- use the scarless Nimble design when fixed adapter sequence is biologically unacceptable;
- if the insert contains SfiI, pre-linearize the destination and switch to Gibson/HiFi rather than mutating the insert;
- if the vector contains many SfiI sites, consider bypassing full domestication and use a non-Nimble overlap route for that destination;
- convert a legacy plant/viral/CRISPR vector into NC format by replacing its existing MCS/reporter with the NC frame;
- select an existing public pNC vector from Addgene instead of rebuilding a destination that already exists;
- use ccdB as the positive-selection architecture rather than adding a separate screening cassette;
- use the same adapterized insert across expression, localization, BiFC, RNAi, VIGS and genome-editing-related destinations when boundary semantics match;
- treat the pNC vector library as inventory metadata in route planning;
- move a Nimble-compatible insert to TEDA/Gibson/HiFi when T5-only one-pot digestion becomes the weak layer;
- preserve the same final sequence while changing only the assembly chemistry.

---

# Hybrid strategies

## Nimble + PCR

This is the standard route for a new insert. The two standard adapters are carried as 5′ primer tails.

PCR can simultaneously:

- define the fragment boundaries;
- add NC adapters;
- add/remove start or stop codons;
- add short linkers/tags if biologically appropriate;
- split a difficult region into multiple pieces.

## Nimble + TA entry cloning

The original entry-vector architecture can receive a fragment by TA cloning. This is useful when a PCR product is already in an A-tailed form or when capture/sequence verification is valuable before destination transfer.

## Nimble + Gibson/HiFi entry cloning

An entry vector linearized at XcmI can receive a fragment by Gibson-style assembly using the standard NC adapters as homology. This creates a verified reusable entry clone.

## Nimble + Gibson/HiFi as an internal-SfiI bypass

This is an explicitly described hybrid route:

1. pre-linearize the destination vector with SfiI;
2. do not leave SfiI active in the assembly reaction;
3. assemble the insert by Gibson/HiFi using the same intended homologous boundaries.

This bypasses the need to domesticate an internal SfiI site in the insert.

## Nimble + scarless overlap assembly

The destination remains an NC vector, but primers use sequences outside the standard adapters as homology. T5 processing removes the SfiI/adapter region so the final junction can omit the standard adapter sequence.

## Nimble + modular multi-fragment assembly

Only the outer fragments use the NC adapters. Internal fragments use custom homology, so PCR boundaries can be moved away from repeats, difficult regions or undesirable seams.

## Nimble + multi-site vector engineering

More than one NC frame can be installed in a vector:

- inverted frames for hairpin RNA construction;
- different adapter pairs for routing different genes into distinct expression positions.

## Nimble + viral vector conversion

The pCsCMV-NC work inserted the NC frame into a cassava virus-derived VIGS vector so target fragments could be inserted rapidly into a circular viral plasmid.

## Nimble + CRISPR destination systems

The 2023 pNC vector set includes several CRISPR–Cas9 plant genome-editing-compatible backbones. Nimble is used here as the transfer layer into the editing-vector architecture rather than as the guide-nuclease chemistry itself.

---

# Failure / rescue map

| Observed failure | Causes worth separating | Discriminating checks | Rescue routes | Predictable pre-experiment? |
|---|---|---|---|---|
| No colonies | failed SfiI opening, poor T5 processing, bad cells, toxic/unstable plasmid | vector digest control; transformation control; sequence scan | verify SfiI sites; alternate cells; pre-linearize + HiFi | Often |
| Mostly empty/incorrect vector | NC-frame self-ligation, surviving parent vector | colony PCR; ccdB/host audit | longer multi-fragment reaction; verify ccdB-sensitive host | Often |
| Vector cuts unexpectedly in multiple places | hidden SfiI sites in backbone | restriction scan / virtual digest | domesticate vector sites; choose SfiI-free backbone; bypass Nimble | Yes |
| Insert disappears or fragments | internal SfiI site in insert | whole-insert SfiI scan | pre-linearize destination + Gibson/HiFi; domesticate insert only if acceptable | Yes |
| Entry clone colonies survive but destination insert is absent | same antibiotic marker or entry carryover | compare resistance markers / plasmid map | use different entry/destination markers; direct PCR route | Yes |
| Intact NC vector cannot be propagated | ccdB-sensitive host used | host genotype check | DB3.1 / ccdB Survival-like host | Yes |
| Empty vector also survives ccdB selection | F′/ccdA-containing host or defective ccdB cassette | host genotype; sequence cassette | use ccdB-sensitive non-F′ host; rebuild/verify NC frame | Often |
| Standardized insert expresses poorly | adapter affects frame/regulatory context | compare translation/junctions; scarless control | scarless Nimble; move NC frame boundary | Often |
| One fragment missing in multi-fragment build | weak/ambiguous internal overlap or poor fragment balance | fragment-specific junction audit | move seam; redesign overlap; split hierarchy | Often |
| Wrong fragment order | repeated internal homology | overlap uniqueness scan | redesign internal overlaps | Yes |
| Three-fragment reaction gives short-time background | incomplete productive assembly + vector self-ligation | sequence wrong clones | longer reaction / improve overlap design | Partly |
| SfiI digestion incomplete | methylation/context/site-count issue | virtual methylation check; direct digest | prepare DNA in suitable host; pre-digest under validated SfiI conditions | Often |
| Correct reaction but few colonies with large plasmid | transformation/propagation bottleneck | transform supercoiled control; final size/repeat check | higher-quality cells; stable host; lower-copy destination | Partly |
| Scarless route fails while standard route works | scarless homology is destination-specific/poor | overlap Tm and uniqueness check | move boundary; return to standard adapter if acceptable | Often |
| Repeated PCR mutations | direct-PCR route re-amplifies valuable insert | sequence multiple clones / compare entry clone | create verified entry clone once and reuse | Yes after first occurrence |
| NC-frame conversion disrupts vector function | cassette inserted at wrong biological boundary | full architecture/translation simulation | move NC frame; preserve native regulatory elements | Yes |
| SfiI-clean conversion requires many mutations | legacy backbone has many sites | SfiI site count | select another backbone; use HiFi without NC conversion | Yes |
| Nimble Mix performance differs between batches | reagent state / commercial mix / T5 activity | positive-control NC reaction | validated aliquots; rebuild self-mix from active SfiI/T5 | Partly |

---

# Reagent / inventory knowledge

## SfiI

NEB currently lists SfiI recognition as:

**GGCCNNNN/NGGCC**

and notes:

- optimum reaction temperature: 50°C;
- no standard heat inactivation;
- not sensitive to Dam methylation;
- impaired by overlapping Dcm methylation;
- blocked by some overlapping CpG methylation contexts;
- cleavage behavior depends on the presence of two SfiI recognition sites, which can be on the same or different DNA molecules.

For Nimble reasoning, SfiI is therefore not merely a sequence scan. The AI should track:

- number of sites;
- location;
- source DNA methylation;
- whether sites occur in vector, insert, or entry plasmid.

## T5 exonuclease

NEB describes T5 exonuclease as:

- 5′→3′ exonuclease on linear/nicked dsDNA;
- capable of initiating at 5′ termini, gaps, and nicks;
- possessing ssDNA endonuclease activity;
- not normally degrading intact supercoiled dsDNA.

This explains a major Nimble design feature:

> The vector can enter the reaction as a supercoiled circle because T5 becomes relevant after SfiI opens it.

TEDA/TLTC/DAPE studies provide useful general troubleshooting evidence that T5 activity is a dose/time/temperature tradeoff; excessive processing can reduce useful assemblies.

## Nimble Mix

The original paper demonstrated a self-prepared mix from SfiI + T5 exonuclease in a PEG/Tris/Mg²⁺/DTT buffer and reported storage of aliquots at −20°C.

Recent independent papers continue to cite a commercial **Nimble cloning kit / Nimble Mix** from NC Biotech, including catalog NC001 in a 2023 application and kit use in later plant studies.

The practical inventory point is:

- the method can be self-prepared from non-proprietary core enzymes;
- a commercial mix also exists in the recent literature;
- an AI should check local reagent inventory rather than assuming one supply route.

## ccdB destination vectors

The NC frame contains ccdB. Intact NC vectors should be propagated in a resistant host such as DB3.1 or ccdB Survival. Addgene explicitly lists current pNC vectors as propagated in **ccdB Survival**.

Finished recombinants in which ccdB has been replaced can be selected in ordinary sensitive cloning strains.

## Entry vectors

The original system included both ampicillin- and kanamycin-resistant entry vectors specifically to support marker compatibility with different destinations.

A verified entry clone should be treated as reusable inventory, not as an obligatory transient intermediate.

## Public pNC vector inventory

The 2023 toolkit deposited **55 Nimble Cloning-compatible plant vectors** at Addgene, IDs **193384–193438**.

The collection includes destination types for:

- ectopic expression;
- RNAi;
- VIGS;
- localization;
- BiFC;
- promoter analysis;
- CRISPR–Cas9 genome editing.

Examples currently visible in Addgene include:

- pNC-Green-SubC (#193407);
- pNC-TRV2 (#193402);
- pNC-HSE401 (#193434);
- pNC-KSE401 (#193435);
- pNC-BSE401 (#193436);
- pNC-BiFC-VD1 (#193418).

This is high-value inventory knowledge because the best route may be **use an existing NC destination**, not construct one.

---

# Pre-experiment predictors

## 1. Whole-vector SfiI scan

Count and locate every SfiI recognition site.

The canonical NC destination should have the two intended NC-frame SfiI sites and no unwanted susceptible backbone sites.

## 2. Whole-insert SfiI scan

Do not assume the rare-cutter frequency makes an internal site impossible.

If one exists, compare:

- sequence domestication;
- boundary change;
- pre-linearized-vector + Gibson/HiFi bypass.

## 3. SfiI methylation-context check

For each site, determine whether its propagation source could place overlapping Dcm/CpG methylation in a context reported to impair/block SfiI.

## 4. NC-frame architecture check

Verify:

- adapter 1 orientation;
- first SfiI;
- intact ccdB;
- second SfiI;
- adapter 2 orientation.

For multi-site vectors, verify each frame independently.

## 5. ccdB host check

Classify the planned host as:

- ccdB resistant for empty-vector propagation;
- ccdB sensitive for recombinant selection;
- F′/ccdA-containing and therefore potentially inappropriate for ccdB counterselection.

## 6. Resistance-marker compatibility

If using an entry clone, compare its selectable marker with the destination marker before running the reaction.

## 7. Standard versus scarless junction

Generate the exact final nucleotide sequence under both choices:

- standard NC adapter;
- scarless external homology.

Then check coding frame, translation, UTRs, promoter spacing, tags and fusion residues.

## 8. Primer compilation

Separate:

- 3′ target-binding core;
- 5′ NC adapter/homology tail;
- optional start/stop/linker/frame changes.

## 9. Multi-fragment overlap graph

For internal fragments, calculate:

- overlap uniqueness;
- repeat conflicts;
- GC/Tm;
- alternative wrong orders.

## 10. Self-ligation path

Simulate the processed vector ends and ask whether a residual GGCC-compatible self-ligation product is possible.

## 11. Entry-clone reuse score

If the same insert is planned for multiple destinations, compare the burden of:

- repeated PCR + sequencing;
- one verified reusable entry clone.

## 12. Destination-inventory lookup

Before constructing a new vector, search:

- Addgene pNC collection;
- local plasmid stocks;
- published GenBank NC destinations.

## 13. Final-plasmid biology

Independently assess:

- size;
- repeats;
- inverted repeats;
- toxic expression;
- copy-number burden;
- host stability.

---

# Things an AI might overlook

- **Nimble's main innovation is the standardized vector interface, not a fundamentally unique junction chemistry.**
- A compatible vector can be worth far more than a single successful reaction because the NC frame is reusable infrastructure.
- The **vector**, not only the insert, has a SfiI-domestication burden.
- Internal SfiI in an insert is **not** a reason to automatically mutate the insert; the original method explicitly supports a pre-linearized-vector + Gibson bypass.
- The standard adapters are not inherently scarless.
- Scarless Nimble keeps the vector but gives up some universal-primer standardization.
- Multi-fragment Nimble standardizes only the **outer** boundaries; internal junctions remain conventional overlap-design problems.
- One PCR fragment can be routed into two inverted positions if the vector is engineered that way.
- Different adapter pairs can act as **addresses** for different vector positions.
- The entry clone is optional, not mandatory.
- Conversely, a verified entry clone can eliminate repeated PCR of a valuable insert.
- Entry and destination antibiotic markers must be treated as part of reaction logic.
- ccdB host genotype is part of the cloning chemistry in practice.
- F′ strains can defeat ccdB counterselection.
- Short multi-fragment reaction failures can be a specific processed-vector self-ligation route, not generic “low efficiency.”
- SfiI methylation context can invalidate an otherwise correct restriction map.
- SfiI requires multi-site interaction; its cleavage behavior is not identical to a simple one-site cutter.
- T5 activity is a balance between useful overhang exposure and substrate destruction.
- The 55-vector pNC Addgene collection changes the economics of route planning: **search inventory before engineering a vector**.
- The strongest public ecosystem is plant-focused; do not assume equivalent destination coverage in every organism.
- A vector can remain NC-compatible even when a particular construct is assembled by HiFi/Gibson instead of Nimble Mix.

---

# Contradictory / uncertain evidence

## “SfiI rarely occurs, so internal sites are not a limitation”

The original discussion emphasizes that SfiI is much rarer than common Type IIS sites and states that occasional SfiI sites do not limit utility because the destination can be pre-linearized and the insert assembled by Gibson.

This should **not** be represented as “internal SfiI is harmless in the one-pot reaction.”

The more precise representation is:

- internal SfiI is a predictable one-pot incompatibility;
- the Nimble **system** remains usable because the reaction can be hybridized/bypassed.

## Adapter neutrality

The original study found no detected difference in selected GFP/fusion expression experiments between standardized and scarless constructs.

This is strong evidence for those tested contexts but not proof that the adapters are biologically neutral in:

- every ORF;
- every UTR;
- every promoter;
- RNA-processing elements;
- exact protein fusions.

## Nimble versus Gibson efficiency

The original study reported higher efficiency than its Gibson comparison under the tested conditions.

This should not become a universal rule because:

- vector preparation differs;
- fragments differ;
- modern HiFi mixes differ from the exact comparator;
- the one-pot circular-vector advantage is workflow-specific.

## T5 reaction behavior

The original Nimble chemistry was optimized as a particular mix. Broader T5 literature shows strong dose/time/temperature effects, but not every TEDA/TLTC observation can be quantitatively transferred to Nimble Mix.

Use this evidence qualitatively for troubleshooting unless directly tested in Nimble.

## Commercial kit availability

Recent papers report use of an NC Biotech Nimble cloning kit/Nimble Mix, including catalog NC001 in a 2023 study, and later studies continue to cite the kit.

However, no authoritative globally indexed current manufacturer manual was located in this research pass.

**AI representation:** commercial availability is plausible/current in published use, but local procurement should be verified rather than assumed.

---

# Research gaps

1. Independent head-to-head benchmarks against modern NEBuilder HiFi, current Gibson mixes, Golden Gate and In-Fusion across diverse insert sizes are limited.
2. The maximum practical fragment count for Nimble has not been established with the depth available for Golden Gate systems.
3. Large-plasmid and large-insert performance is under-characterized.
4. Internal-SfiI behavior is logically predictable and the bypass is explicitly described, but controlled experiments comparing domestication versus pre-linearized-Gibson bypass are sparse.
5. There is little systematic evidence on adapter effects in sensitive regulatory/UTR/RNA contexts.
6. No dedicated open-source Nimble Cloning primer/vector compiler was identified.
7. No standard software automatically checks ccdB host genotype, antibiotic-marker compatibility and SfiI constraints together.
8. Current public vector coverage is extensive for plants but much thinner for bacterial, mammalian, yeast and other application ecosystems.
9. Self-prepared Nimble Mix long-term storage/batch robustness has limited independent validation.
10. SfiI methylation effects should be integrated into design software rather than discovered experimentally.
11. The best threshold for creating an entry clone versus repeatedly using direct PCR is inventory/project dependent and lacks formal quantitative modeling.
12. Multi-site adapter-pair orthogonality has not been systematically expanded into a large routing grammar comparable with mature MoClo standards.

---

# Full sources

1. **Yan P, Zeng Y, Shen W, Tuo D, Li X, Zhou P.** Nimble Cloning: A Simple, Versatile, and Efficient System for Standardized Molecular Cloning. *Frontiers in Bioengineering and Biotechnology*. 2020;7:460. DOI: 10.3389/fbioe.2019.00460.  
   https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2019.00460/full

2. **Yan P, Tuo D, Shen W, Deng H, Zhou P, Gao X.** A Nimble Cloning-compatible vector system for high-throughput gene functional analysis in plants. *Plant Communications*. 2023;4(2):100471. PMID 36352791.  
   https://pmc.ncbi.nlm.nih.gov/articles/PMC10030367/

3. **Tuo D et al.** A cassava common mosaic virus vector for virus-induced gene silencing in cassava. 2021.  
   https://pmc.ncbi.nlm.nih.gov/articles/PMC8273954/

4. **Xia Y et al.** T5 exonuclease-dependent assembly offers a low-cost method for efficient cloning and site-directed mutagenesis. *Nucleic Acids Research*. 2019;47(3):e15. DOI: 10.1093/nar/gky1169.  
   https://academic.oup.com/nar/article/47/3/e15/5193337

5. **TLTC, a T5 exonuclease–mediated low-temperature DNA cloning method.** 2023.  
   https://pmc.ncbi.nlm.nih.gov/articles/PMC10457141/

6. **DAPE cloning with modified primers for producing designated lengths of 3′ single-stranded ends in PCR products.** 2025.  
   https://pmc.ncbi.nlm.nih.gov/articles/PMC11825038/

7. **NEB — SfiI product documentation.** Recognition, temperature, methylation sensitivity, multi-site requirement.  
   https://www.neb.com/en/products/r0123-sfii

8. **NEB — recognition specificity table.** SfiI: GGCCNNNN/NGGCC.  
   https://www.neb.com/en-us/tools-and-resources/selection-charts/alphabetized-list-of-recognition-specificities

9. **NEB — T5 Exonuclease product documentation.**  
   https://www.neb.com/products/m0663-t5-exonuclease

10. **Addgene — A Nimble Cloning-compatible vector system article/plasmid collection.**  
    https://www.addgene.org/browse/article/28236298/

11. **Addgene pNC-Green-SubC #193407.**  
    https://www.addgene.org/193407/

12. **Addgene pNC-TRV2 #193402.**  
    https://www.addgene.org/193402/

13. **Addgene pNC-HSE401 #193434.**  
    https://www.addgene.org/193434/

14. **Addgene pNC-KSE401 #193435.**  
    https://www.addgene.org/193435/

15. **Addgene pNC-BSE401 #193436.**  
    https://www.addgene.org/193436/

16. **Addgene pNC-BiFC-VD1 #193418.**  
    https://www.addgene.org/193418/

17. **Addgene — Plasmids 101: CcdB, The Toxic Key to Efficient Cloning.**  
    https://blog.addgene.org/plasmids-101-ccdb-the-toxic-key-to-efficient-cloning

18. **PtrABR1 Increases Tolerance to Drought Stress by Enhancing Lateral Root Formation in Populus trichocarpa.** 2023. Includes contemporary Nimble kit use.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC10530772/

19. **Superoxide dismutase gene family in cassava revealed their involvement in environmental stress via genome-wide analysis.** 2023. Reports Nimble cloning kit NC Biotech NC001.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC10638475/

20. **Genome-Wide Identification of the Glycosyl Hydrolase Family 1 Genes in Brassica napus and Functional Characterization of BnBGLU77.** 2025. Includes Nimble Mix use.  
    https://pmc.ncbi.nlm.nih.gov/articles/PMC12430181/

21. **ApE — A plasmid Editor.** Official site; current v3.1.10.1 dated 2026-08-10.  
    https://jorgensen.biology.utah.edu/wayned/ape/

22. **SnapGene — Restriction cloning simulation/current support documentation.**  
    https://www.snapgene.com/series/simulate-restriction-cloning

---
