# TEDA / T5 Exonuclease-Dependent Assembly — Practical-Reasoning Research Report

**Methodology:** T5 exonuclease-dependent assembly (TEDA), with low-temperature TLTC/TLCL and phosphorothioate-protected DAPE variants  
**Research date:** 2026-09-02  
**Research objective:** Expand a molecular-design AI's option space beyond the canonical “overlapping DNA + dilute T5 exonuclease + transform” workflow, emphasizing controlled 5′ chew-back, exonuclease-dose and time sensitivity, vector-end topology, tiny-fragment protection, low-temperature variants, flanking-heterology removal, multi-fragment assembly, mutagenesis, host/transformation effects, vector-linearization choices, and migration to Gibson/HiFi or other homology methods when exonuclease control becomes limiting.  
**Sources reviewed for retained synthesis:** 25+ distinct retained primary/official/software sources plus additional troubleshooting/forum searches.  
**Source-class breakdown (retained):** 12 primary/method/comparative papers; 6 authoritative manufacturer/protocol resources; 4 software/design resources; 3 review/troubleshooting sources.  
**Distinct structured tricks/workarounds:** 24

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

## Structured trick entries

### 1. Add TEDA homology directly in PCR primer tails

**Problem:** The insert and vector do not naturally share the terminal sequence needed for T5-exonuclease assembly.  
**Maneuver:** Append vector-adjacent homology to the 5′ ends of insert primers while keeping the 3′ primer-binding cores optimized for PCR.  
**Why it works:** T5 exonuclease exposes the primer-added homologous regions as complementary 3′ single-stranded ends that can anneal before transformation.  
**Prerequisites:** The source fragment is cleanly amplifiable and the intended seam is biologically acceptable.  
**Useful when:** Routine seamless subcloning, fusion construction, and mutagenesis.  
**Avoid when:** The source PCR is the dominant risk or a verified physical fragment can be reused without amplification.  
**Sequence changes:** Can leave the final sequence unchanged.  
**Primer/PCR modification:** Yes  
**Required materials/inventory:** High-fidelity PCR primers, linear vector, T5 exonuclease, competent cells.  
**Pre-experiment checks:** Primer-core specificity, homology uniqueness/Tm, exact final junction.  
**Validation needed:** Sequence both junctions and all PCR-derived insert sequence.  
**Limitations:** Longer primer tails do not rescue poor 3′ primer cores and increase oligo cost.  
**Evidence grade:** A  
**Evidence summary:** The founding TEDA method uses short terminal homology introduced by PCR and demonstrates efficient direct assembly after T5 treatment.  
**Sources:** Xia et al. 2019.  
**Confidence:** High  
**AI decision insight:** If only terminal compatibility is missing, an AI should create it in primer tails rather than add a restriction-cloning intermediate.  

### 2. Move the physical seam while preserving the exact final construct

**Problem:** The obvious biological boundary gives weak homology, repeats, hairpins, or poor PCR primer sites.  
**Maneuver:** Shift the fragment boundary upstream or downstream and reassign displaced bases to the neighboring fragment while keeping the final plasmid sequence identical.  
**Why it works:** TEDA acts on terminal homology; the physical precursor boundary need not coincide with an annotation boundary.  
**Prerequisites:** Nearby sequence gives more unique, thermodynamically favorable homology and tractable primer cores.  
**Useful when:** Repeated domains, fusion proteins, GC-rich terminal sequence.  
**Avoid when:** The nucleotide boundary itself must remain fixed for biological or provenance reasons.  
**Sequence changes:** Final sequence unchanged.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Redesigned primers or altered vector cut.  
**Pre-experiment checks:** Exact sequence equivalence, overlap Tm/uniqueness, PCR feasibility.  
**Validation needed:** Sequence the moved seam.  
**Limitations:** Boundary movement can relocate rather than eliminate PCR difficulty.  
**Evidence grade:** A/E  
**Evidence summary:** TEDA's sequence-independent homology mechanism makes seam ownership flexible; modern overlap-assembly design principles support boundary optimization.  
**Sources:** Xia et al. 2019; overlap-assembly design literature.  
**Confidence:** High  
**AI decision insight:** If one seam is a thermodynamic or primer outlier, an AI should search nearby sequence-equivalent seams before changing enzyme conditions.  

### 3. Restriction-linearize a verified vector instead of PCR-amplifying the whole backbone

**Problem:** A large or already verified plasmid is difficult or undesirable to amplify end-to-end.  
**Maneuver:** Digest the vector at a suitable site and use the restriction-linearized DNA directly in TEDA.  
**Why it works:** TEDA accepts restriction-generated vector substrates and does not require vector PCR.  
**Prerequisites:** A clean restriction route yields the desired linear substrate with manageable end topology and low residual circular vector.  
**Useful when:** Large, repeat-rich, or sequence-sensitive backbones.  
**Avoid when:** No suitable cut exists or the chosen end geometry performs poorly under TEDA.  
**Sequence changes:** Can preserve the verified vector sequence exactly.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Restriction enzyme(s), purified vector, homologous insert, T5 exonuclease.  
**Pre-experiment checks:** Digest completeness, end topology, methylation sensitivity, vector-only background.  
**Validation needed:** Vector-only control and junction sequencing.  
**Limitations:** Residual uncut circular plasmid can dominate because closed circular DNA is not a normal T5 substrate.  
**Evidence grade:** A  
**Evidence summary:** The founding TEDA study explicitly tested restriction-linearized vectors and showed that end topology matters.  
**Sources:** Xia et al. 2019.  
**Confidence:** High  
**AI decision insight:** If whole-vector PCR is the highest-risk operation, an AI should first look for a clean restriction-linearization route.  

### 4. Prefer blunt or 3′-overhang vector ends over 5′ overhangs when the restriction map allows

**Problem:** A restriction-linearized vector gives unexpectedly poor TEDA recovery despite correct insert homology.  
**Maneuver:** Choose an alternative cut producing blunt or 3′-overhang ends, or PCR-linearize, instead of using a problematic 5′-overhang substrate.  
**Why it works:** T5 exonuclease processes different physical end structures differently; the original TEDA comparison found much lower recovery from tested 5′-overhang vectors.  
**Prerequisites:** An alternative cut or PCR-linearization route exists.  
**Useful when:** Restriction-linearized TEDA where vector-end topology is adjustable.  
**Avoid when:** The current 5′ overhang is unavoidable and empirically works in the construct.  
**Sequence changes:** Final sequence can remain unchanged if the seam is recompiled correctly.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Alternative restriction enzyme or vector PCR.  
**Pre-experiment checks:** End type, cut-to-homology geometry, final seam.  
**Validation needed:** Compare matched vector-end substrates and sequence final junctions.  
**Limitations:** The magnitude of the end-topology effect is construct-specific and should not become a universal ban on 5′ overhangs.  
**Evidence grade:** A  
**Evidence summary:** Xia et al. experimentally compared blunt, 3′-overhang and 5′-overhang vector substrates and observed substantially poorer performance for the tested 5′-overhang case.  
**Sources:** Xia et al. 2019.  
**Confidence:** High  
**AI decision insight:** If a restriction-vector TEDA route uses 5′ overhangs and underperforms, an AI should change end geometry before increasing exonuclease exposure.  

### 5. Include the restriction-generated overhang inside the designed homology when useful

**Problem:** A vector restriction cut leaves a short overhang whose sequence can either help or interfere with the intended TEDA junction.  
**Maneuver:** Design insert homology so the vector's terminal overhang is explicitly included in the matching sequence where that preserves the desired final construct.  
**Why it works:** Making the physical vector end part of the intended homologous region reduces unmatched sequence that must be processed or repaired.  
**Prerequisites:** The overhang sequence is compatible with the requested final junction.  
**Useful when:** Restriction-linearized vectors with short cohesive ends.  
**Avoid when:** The overhang sequence must be removed from the final construct.  
**Sequence changes:** May preserve or intentionally incorporate the restriction-derived bases.  
**Primer/PCR modification:** Yes  
**Required materials/inventory:** Insert primers designed to the actual physical vector end.  
**Pre-experiment checks:** Exact end sequence and orientation, final sequence consequences.  
**Validation needed:** Sequence the full seam.  
**Limitations:** This does not solve unfavorable end topology in every 5′-overhang context.  
**Evidence grade:** A/E  
**Evidence summary:** The founding TEDA experiments explicitly compared insert arms that did or did not include restriction-overhang bases.  
**Sources:** Xia et al. 2019.  
**Confidence:** Moderate to High  
**AI decision insight:** If a short restriction overhang is already compatible with the target seam, an AI should model it as part of the homology rather than ignore it.  

### 6. Let controlled T5 processing remove modest nonhomologous vector-end sequence

**Problem:** A convenient vector cut lies near, but not exactly at, the desired final junction.  
**Maneuver:** Place insert homology internal to the physical vector end and rely on controlled T5 processing plus cellular repair to discard a modest terminal nonhomologous flank.  
**Why it works:** T5 exonuclease exposes internal homology; annealing can occur beyond short extra vector-end sequence, which is then removed/repaired.  
**Prerequisites:** The unmatched terminal sequence is within a range shown to be tolerable for the chosen low-temperature/T5 architecture.  
**Useful when:** Vectors with a nearby unique restriction site but no exact cut.  
**Avoid when:** Long heterology on both ends or poorly controlled T5 exposure.  
**Sequence changes:** Final sequence can be exact and scarless.  
**Primer/PCR modification:** Yes on insert  
**Required materials/inventory:** Restriction-linearized vector, homology-tailed insert, T5 exonuclease.  
**Pre-experiment checks:** Cut-to-homology distance on each end.  
**Validation needed:** Sequence exact final junctions.  
**Limitations:** The tolerable flank length is asymmetric and method-specific; no universal maximum should be hard-coded.  
**Evidence grade:** A  
**Evidence summary:** TLTC experiments showed removal of modest extra terminal vector sequence, with greater tolerance for one-sided than two-sided heterology.  
**Sources:** Yu et al. 2023.  
**Confidence:** High  
**AI decision insight:** If a unique restriction site is close to the desired seam, an AI should test internal homology before defaulting to whole-vector PCR.  

### 7. Reduce T5 exposure before increasing overlap length when over-digestion is plausible

**Problem:** Fragments have valid overlaps but cloning worsens with more enzyme or longer incubation.  
**Maneuver:** Lower the effective T5 exposure—enzyme amount, incubation time, or both—within a validated regime rather than compensating with longer overlaps.  
**Why it works:** Excessive 5′→3′ resection destroys substrate and exposes unnecessary ssDNA; longer homology does not fix missing physical DNA.  
**Prerequisites:** The assembly already has adequate unique homology.  
**Useful when:** Low-yield reactions with small/medium fragments and excessive T5 treatment.  
**Avoid when:** The real problem is weak or nonunique overlap rather than substrate loss.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Same fragments, reduced enzyme exposure.  
**Pre-experiment checks:** Fragment size, overlap length, enzyme dilution, reaction-time history.  
**Validation needed:** Compare product recovery/correct-clone rate under matched conditions.  
**Limitations:** The correct exposure depends on enzyme formulation, buffer, temperature and reaction geometry.  
**Evidence grade:** A  
**Evidence summary:** The original TEDA optimization and later DAPE work independently found that excessive T5 treatment reduces cloning efficiency.  
**Sources:** Xia et al. 2019; DAPE 2024/2025.  
**Confidence:** High  
**AI decision insight:** If more T5 or longer incubation makes cloning worse, an AI should diagnose over-processing instead of lengthening primers.  

### 8. Standardize heat transfer, not just nominal temperature

**Problem:** Replicate TEDA reactions give different outcomes despite the same temperature setting and nominal incubation time.  
**Maneuver:** Use a validated heat block or device with known tube-to-block thermal coupling and avoid assuming an air incubator reproduces the same reaction temperature history.  
**Why it works:** T5 activity is highly temperature-dependent; later experiments showed strong performance differences attributable to heat-transfer mode.  
**Prerequisites:** The reaction is sensitive enough that device differences could alter actual sample temperature.  
**Useful when:** Low-enzyme TEDA and DAPE-style optimization.  
**Avoid when:** A robust low-temperature ice-water method is being used instead.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Standardized heat block/incubation device.  
**Pre-experiment checks:** Device type, tube geometry, actual sample-temperature behavior.  
**Validation needed:** Run a fixed positive-control assembly when changing equipment.  
**Limitations:** The observed effect was shown in one later study and should not be universalized to every instrument.  
**Evidence grade:** A  
**Evidence summary:** DAPE optimization reported dramatically worse cloning when nominal 30°C incubation was performed in an air-circulating incubator instead of a heat block.  
**Sources:** DAPE 2024/2025.  
**Confidence:** Moderate to High  
**AI decision insight:** If TEDA becomes device-dependent, an AI should treat heat transfer as a reagent-state variable rather than redesigning DNA first.  

### 9. Use low-temperature T5 processing to slow chew-back and shorten the reaction

**Problem:** Ordinary 30°C TEDA is difficult to control because T5 exonuclease is too active for the chosen fragments.  
**Maneuver:** Use a validated TLTC/TLCL-style low-temperature reaction that deliberately exploits residual T5 activity at near-ice temperature.  
**Why it works:** Lower temperature sharply slows T5 exonuclease, making short overhang generation more predictable while preserving enough end processing for assembly.  
**Prerequisites:** The lab can reproduce the validated low-temperature handling and the fragments have suitable short homologies.  
**Useful when:** Routine cloning, short primers, over-digestion-prone substrates.  
**Avoid when:** The construct requires a more fully processed in-vitro assembly or the low-temperature variant has not been validated for its complexity.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** T5 exonuclease, ice-water/low-temperature setup, compatible buffer.  
**Pre-experiment checks:** Overlap length, fragment count, exact low-temperature handling.  
**Validation needed:** Sequence final construct and compare with ordinary TEDA control.  
**Limitations:** TLTC conditions are a distinct validated method, not a universal substitute for every TEDA reaction.  
**Evidence grade:** A  
**Evidence summary:** Yu et al. measured low-temperature T5 activity and established TLTC for single- and multi-fragment cloning.  
**Sources:** Yu et al. 2023.  
**Confidence:** High  
**AI decision insight:** If ordinary TEDA is over-digestion-limited, an AI should consider slowing the enzyme rather than adding more assembly enzymes.  

### 10. Protect tiny inserts with 5′ phosphorothioates when ordinary T5 treatment would consume them

**Problem:** A very short dsDNA insert disappears during T5-exonuclease assembly.  
**Maneuver:** Use primers carrying consecutive 5′ phosphorothioate linkages so T5 resection stops at a designed position and exposes a controlled 3′ overhang.  
**Why it works:** Phosphorothioates make the protected portion resistant to T5 cleavage, preventing complete consumption of the short fragment.  
**Prerequisites:** The oligo vendor can supply the modification and the designed protected/unprotected boundary generates a useful complementary end.  
**Useful when:** Short tags, guide sequences, tiny regulatory parts, small synthetic fragments.  
**Avoid when:** A simple primer-encoded insertion or annealed-oligo route is cheaper and cleaner.  
**Sequence changes:** No unintended sequence change; adds chemical modifications only to the transient PCR substrate.  
**Primer/PCR modification:** Yes  
**Required materials/inventory:** Phosphorothioate-modified primers, T5 exonuclease.  
**Pre-experiment checks:** PT position/count, exact exposed 3′ overhang, insert length.  
**Validation needed:** Sequence both junctions and the tiny insert.  
**Limitations:** This is DAPE rather than canonical TEDA and requires specialty oligos.  
**Evidence grade:** A  
**Evidence summary:** DAPE experimentally rescued very short fragments that ordinary T5/Gibson treatment could not retain.  
**Sources:** DAPE 2024/2025.  
**Confidence:** High  
**AI decision insight:** If a short insert is destroyed rather than misassembled, an AI should change end protection or fragment representation before changing homology length.  

### 11. Primer-encode an oligo-scale insert instead of exposing it as a standalone T5 substrate

**Problem:** A short sequence would be physically vulnerable as an independent fragment.  
**Maneuver:** Embed the sequence in the 5′ tail of an adjacent primer and assemble one fewer physical fragment.  
**Why it works:** PCR synthesis protects the new sequence inside a larger DNA molecule before T5 exposure.  
**Prerequisites:** The insertion is short enough for reliable primer synthesis.  
**Useful when:** Tags, spacers, short linkers, small regulatory elements.  
**Avoid when:** The primer becomes excessively long or error-prone.  
**Sequence changes:** Adds the intended sequence.  
**Primer/PCR modification:** Yes  
**Required materials/inventory:** Longer overlap-tailed primer.  
**Pre-experiment checks:** Primer synthesis quality, frame/regulatory context, hairpins.  
**Validation needed:** Sequence the complete primer-derived region.  
**Limitations:** Long oligos introduce synthesis-error risk.  
**Evidence grade:** B/E  
**Evidence summary:** This is a direct representation rescue for the experimentally documented small-fragment vulnerability of T5-based assembly.  
**Sources:** DAPE 2024/2025; TEDA mechanism.  
**Confidence:** High  
**AI decision insight:** If a tiny fragment exists only to carry a few bases, an AI should consider absorbing it into a primer before protecting it chemically.  

### 12. Promote larger insertions to ordinary dsDNA fragments rather than extreme primer tails

**Problem:** A desired insertion is too long for reliable oligo synthesis.  
**Maneuver:** Generate the inserted sequence as its own PCR or synthetic dsDNA fragment with TEDA homology on both ends.  
**Why it works:** TEDA naturally assembles multiple dsDNA fragments; insertion length no longer depends on oligo length.  
**Prerequisites:** The insert can be generated cleanly and the new junctions are unique.  
**Useful when:** Domains, cassettes, multi-gene elements.  
**Avoid when:** Fragment count becomes the dominant bottleneck and Gibson/Golden Gate is cleaner.  
**Sequence changes:** Adds only the intended insertion.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Additional dsDNA fragment and primer pair.  
**Pre-experiment checks:** Both insertion junctions, fragment molarity, multi-fragment order.  
**Validation needed:** Sequence both seams and the insert.  
**Limitations:** Every extra fragment lowers overall recovery in the founding data.  
**Evidence grade:** A  
**Evidence summary:** TEDA experimentally assembled multi-fragment constructs and therefore supports representing larger insertions as normal fragments.  
**Sources:** Xia et al. 2019.  
**Confidence:** High  
**AI decision insight:** If primer synthesis—not biology—is limiting an insertion, an AI should convert it into a normal TEDA fragment.  

### 13. Split a difficult long amplicon into easier fragments and reassemble them

**Problem:** A source fragment is too long, GC-rich or structurally difficult for reliable single-amplicon PCR.  
**Maneuver:** Partition it at unique internal seams, PCR-amplify the smaller pieces, and assemble them with TEDA.  
**Why it works:** TEDA supports multi-fragment assembly, trading one hard PCR for more homologous junctions.  
**Prerequisites:** Added seams are unique and the increased fragment count remains manageable.  
**Useful when:** Long genes, operons, difficult vector regions.  
**Avoid when:** The added junction complexity is worse than using a long-range polymerase or another assembly method.  
**Sequence changes:** Final sequence unchanged.  
**Primer/PCR modification:** Yes  
**Required materials/inventory:** Additional primer pairs and TEDA assembly.  
**Pre-experiment checks:** PCR feasibility per fragment, all-vs-all overlap graph, final fragment count.  
**Validation needed:** Sequence every added seam and PCR-derived region.  
**Limitations:** Positive colony number falls as fragment count increases.  
**Evidence grade:** A/E  
**Evidence summary:** Multi-fragment assembly is experimentally established in TEDA; fragment splitting is the direct route-level use of that capability.  
**Sources:** Xia et al. 2019.  
**Confidence:** High  
**AI decision insight:** If one long PCR is the sole bottleneck, an AI should compare fragmenting it before abandoning T5-based assembly.  

### 14. Use longer/more robust homology for multi-fragment assembly rather than copying single-fragment overlap rules

**Problem:** A one-insert TEDA overlap design is being reused unchanged for a higher-fragment-count assembly and recovery collapses.  
**Maneuver:** Increase homology robustness for the multi-fragment build, using the published multi-fragment design regime as a starting point rather than the minimum single-fragment overlap.  
**Why it works:** Every extra junction must anneal correctly, so the weakest homology becomes more consequential as fragment count rises.  
**Prerequisites:** Primer synthesis remains practical and the end set is unique.  
**Useful when:** Three- or four-piece TEDA assemblies.  
**Avoid when:** Longer primers create worse PCR or secondary-structure problems.  
**Sequence changes:** No sequence change if native sequence supplies the overlap.  
**Primer/PCR modification:** Yes  
**Required materials/inventory:** Longer overlap-tailed primers.  
**Pre-experiment checks:** All-vs-all overlap uniqueness, Tm, fragment count.  
**Validation needed:** Sequence all seams and compare subset assemblies if needed.  
**Limitations:** No universal multi-fragment overlap length should be encoded.  
**Evidence grade:** A  
**Evidence summary:** The founding TEDA paper recommended a more robust overlap regime for multiple-fragment assembly than for simple one-fragment cloning.  
**Sources:** Xia et al. 2019.  
**Confidence:** High  
**AI decision insight:** If TEDA complexity increases, an AI should strengthen the weakest junctions rather than assume single-insert overlap minima scale unchanged.  

### 15. Fold point mutations directly into TEDA assembly primers

**Problem:** A plasmid needs a substitution and a separate cloning or mutagenesis step is being planned.  
**Maneuver:** Place the desired mutation in the primer-defined homologous region or adjacent PCR sequence and assemble the edited fragments by TEDA.  
**Why it works:** The mutated DNA is physically present in the PCR substrate before T5 assembly.  
**Prerequisites:** The edit lies within a tractable primer region.  
**Useful when:** Point mutations, restriction-site domestication, codon changes.  
**Avoid when:** The mutation is far from any useful fragment boundary.  
**Sequence changes:** Introduces only the intended substitution.  
**Primer/PCR modification:** Yes  
**Required materials/inventory:** Mutagenic overlap-tailed primers.  
**Pre-experiment checks:** Mutation position, primer specificity, final translation/regulatory effects.  
**Validation needed:** Sequence the mutation and adjacent PCR-derived region.  
**Limitations:** Parent-template background can mimic wild-type failure if vector PCR is used.  
**Evidence grade:** A  
**Evidence summary:** TEDA was experimentally demonstrated for simultaneous site-directed mutagenesis.  
**Sources:** Xia et al. 2019.  
**Confidence:** High  
**AI decision insight:** If a point mutation can be compiled into a TEDA junction, an AI should combine editing and assembly rather than mutate the finished clone later.  

### 16. Represent deletions as new adjacency rather than a separate SDM chemistry

**Problem:** A deletion is being implemented through a separate whole-plasmid mutagenesis protocol.  
**Maneuver:** Generate the retained left and right flanks as adjacent TEDA fragments and give them complementary homology at the new deletion seam.  
**Why it works:** The deleted interval never enters the assembly.  
**Prerequisites:** Both retained flanks are amplifiable and the new junction is biologically valid.  
**Useful when:** Domain deletions, regulatory deletions, removal of internal sites.  
**Avoid when:** The deletion creates a repeat-rich or functionally invalid seam.  
**Sequence changes:** Scarless deletion.  
**Primer/PCR modification:** Yes  
**Required materials/inventory:** Flank-specific primers and TEDA reagents.  
**Pre-experiment checks:** Exact deletion coordinates, frame, regulatory spacing.  
**Validation needed:** Sequence across the new seam.  
**Limitations:** Additional fragmentation may reduce colony recovery.  
**Evidence grade:** A/E  
**Evidence summary:** TEDA multi-site mutagenesis and general overlap-assembly geometry support deletion-as-adjacency.  
**Sources:** Xia et al. 2019.  
**Confidence:** High  
**AI decision insight:** If the desired allele is simply two retained flanks joined together, an AI should model the deletion as a TEDA seam.  

### 17. Combine multiple mutations in one TEDA assembly when the fragment geometry remains tractable

**Problem:** Several changes are being introduced serially despite being representable in one fragment set.  
**Maneuver:** Partition the construct so each mutation is encoded in one or more assembly primers and combine all edited fragments in one TEDA reaction.  
**Why it works:** T5-generated homologous ends allow edited fragments to assemble while host repair completes the plasmid.  
**Prerequisites:** The fragment count, PCRs and overlaps remain manageable.  
**Useful when:** Multi-site mutagenesis and clustered construct redesign.  
**Avoid when:** Edits create tiny vulnerable fragments or too many simultaneous junctions.  
**Sequence changes:** Introduces only the programmed changes.  
**Primer/PCR modification:** Yes  
**Required materials/inventory:** Multiple mutagenic primer pairs and TEDA reagents.  
**Pre-experiment checks:** Fragment lengths, edit positions, overlap graph, final exact sequence.  
**Validation needed:** Sequence every edit and the complete set of seams.  
**Limitations:** Recovery declines as fragment count increases; one-pot editing should not be assumed to scale indefinitely.  
**Evidence grade:** A  
**Evidence summary:** The founding TEDA paper experimentally demonstrated simultaneous mutagenesis at multiple sites.  
**Sources:** Xia et al. 2019.  
**Confidence:** High  
**AI decision insight:** If several edits can be represented in a small number of robust fragments, an AI should compare one TEDA build with serial mutagenesis.  

### 18. Treat insert:vector ratio as an optimization variable rather than maximizing insert excess

**Problem:** Low TEDA recovery leads to adding ever more insert DNA.  
**Maneuver:** Normalize by molecule count and avoid extreme insert excess; start from a balanced or modest-excess regime supported by the chosen TEDA/TLTC architecture.  
**Why it works:** Too much insert can increase competing annealing species and did not monotonically improve TEDA in the founding experiments.  
**Prerequisites:** Fragment concentrations and lengths are known.  
**Useful when:** Unequal fragment sizes and one-insert cloning.  
**Avoid when:** A validated construct-specific ratio already exists.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Quantified vector and insert DNA.  
**Pre-experiment checks:** Molarity calculation, fragment purity, total DNA input.  
**Validation needed:** Compare correct colonies, not only total colonies.  
**Limitations:** Optimal ratio differs between TEDA and TLTC studies and should remain method/context specific.  
**Evidence grade:** A  
**Evidence summary:** Xia et al. observed reduced TEDA efficiency at high vector-to-insert imbalance; TLTC separately found a broad workable range with a different optimum.  
**Sources:** Xia et al. 2019; Yu et al. 2023.  
**Confidence:** High  
**AI decision insight:** If insert excess is being increased reflexively, an AI should normalize molecules and test whether stoichiometry—not homology—is the problem.  

### 19. Treat competent-cell preparation as part of the TEDA chemistry

**Problem:** Two labs or cell batches give very different colony counts with the same T5 reaction.  
**Maneuver:** Benchmark the actual competent-cell preparation with a control plasmid and use a preparation empirically validated for TEDA rather than ranking cells solely by vendor CFU/μg.  
**Why it works:** TEDA relies on intracellular gap filling and ligation after transformation; cell state therefore affects both uptake and completion of the partially annealed product.  
**Prerequisites:** A control plasmid and alternative competent-cell preparation are available.  
**Useful when:** Low-recovery TEDA and multi-fragment work.  
**Avoid when:** No annealed product exists because substrates were over-digested.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Validated competent cells.  
**Pre-experiment checks:** Cell-preparation method, host strain, intact-plasmid transformation benchmark.  
**Validation needed:** Compare correct TEDA colonies in addition to plasmid transformation efficiency.  
**Limitations:** An intact supercoiled plasmid control is not quantitatively equivalent to a nicked/gapped TEDA product.  
**Evidence grade:** A  
**Evidence summary:** The founding TEDA paper found large differences between competent-cell preparation methods and strains despite similar intact-plasmid transformation performance in some cases.  
**Sources:** Xia et al. 2019.  
**Confidence:** High  
**AI decision insight:** If TEDA products are plausible but colony recovery is poor, an AI should test cell state before redesigning overlaps.  

### 20. Do not assume electroporation is superior because its nominal plasmid efficiency is high

**Problem:** A lab chooses electroporation automatically for TEDA because it performs well with intact plasmid.  
**Maneuver:** Benchmark TEDA product directly in the available transformation modes; prefer the one that recovers annealed/gapped products best.  
**Why it works:** Linear/partially annealed TEDA products are not equivalent to supercoiled plasmids, and the founding comparison found electroporation markedly poorer for TEDA despite good plasmid transformation.  
**Prerequisites:** Matched competent-cell preparations and transformation controls are possible.  
**Useful when:** Troubleshooting low TEDA recovery.  
**Avoid when:** One transformation route is already validated for the exact lab system.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Chemical and/or electrocompetent cells.  
**Pre-experiment checks:** Reaction salt carryover, intact-plasmid control, TEDA product state.  
**Validation needed:** Compare correct recombinant recovery.  
**Limitations:** The result is protocol-specific and should not be generalized to all electroporation systems.  
**Evidence grade:** A  
**Evidence summary:** Xia et al. directly compared Inoue, KCM and electroporation preparations and found electroporation worst for TEDA under their conditions.  
**Sources:** Xia et al. 2019.  
**Confidence:** High  
**AI decision insight:** If transformation mode is being changed as a rescue, an AI should benchmark TEDA product itself rather than infer performance from supercoiled-plasmid specifications.  

### 21. Use programmable nuclease linearization when restriction sites are the only access problem

**Problem:** The desired vector break is inaccessible by convenient restriction enzymes and whole-vector PCR is undesirable.  
**Maneuver:** Linearize the plasmid at the desired locus with a programmable nuclease, then add matching homology to the insert and perform T5-exonuclease assembly.  
**Why it works:** Programmable cleavage decouples vector access from the restriction map while preserving a physical verified backbone.  
**Prerequisites:** A suitable nuclease/guide system can cut the target specifically and produce a usable linear substrate.  
**Useful when:** Large or sequence-sensitive vectors; precise insertion sites.  
**Avoid when:** Guide/nuclease setup is more cumbersome than simple vector PCR or a restriction cut.  
**Sequence changes:** Can preserve exact final sequence.  
**Primer/PCR modification:** Optional on insert; vector need not be PCR-amplified.  
**Required materials/inventory:** Programmable nuclease, guide(s), insert PCR, T5 exonuclease.  
**Pre-experiment checks:** Cut specificity, end structure, off-target plasmid cleavage, final seam.  
**Validation needed:** Sequence the insertion junctions and verify vector structure.  
**Limitations:** This is a hybrid route with additional specialized reagents.  
**Evidence grade:** A  
**Evidence summary:** Cas12a/T5 mutagenesis and recent pAgo/T5 cloning studies show programmable vector cleavage can feed T5-exonuclease-based assembly.  
**Sources:** She et al. 2018; CT5-SDM 2020; GgeAgo study 2025.  
**Confidence:** High  
**AI decision insight:** If the restriction map is the only reason vector PCR is required, an AI should consider programmable physical linearization.  

### 22. Use a dropout or visible screening architecture to distinguish assembly chemistry from vector background

**Problem:** TEDA produces many colonies but it is unclear whether they are correct recombinants or residual/self-repaired vector.  
**Maneuver:** Place a removable stuffer/reporting cassette at the insertion site so correct replacement changes an easily scored phenotype.  
**Why it works:** Screening makes vector-only and correct-replacement products distinguishable without changing the T5 chemistry.  
**Prerequisites:** The destination can tolerate an intermediate dropout cassette.  
**Useful when:** Repeated cloning into one destination and method optimization.  
**Avoid when:** The cassette changes the final biology or one-off cloning makes conversion not worthwhile.  
**Sequence changes:** Intermediate-only vector change; final insert can be exact.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Dropout vector and appropriate screening substrate.  
**Pre-experiment checks:** Enumerate vector-only and partial-repair products.  
**Validation needed:** Sequence positive clones despite phenotype.  
**Limitations:** Screening improves diagnosis, not molecular assembly efficiency.  
**Evidence grade:** A/B  
**Evidence summary:** The original TEDA study used reporter/phenotypic assays extensively to distinguish correct assembly; dropout-vector logic is a direct reusable extension.  
**Sources:** Xia et al. 2019; general cloning-vector screening practice.  
**Confidence:** High  
**AI decision insight:** If background colonies dominate the screening burden, an AI should make common failure products phenotypically visible rather than simply increase T5.  

### 23. Switch to Gibson/HiFi when host completion or exposed-ssDNA vulnerability is the weak layer

**Problem:** TEDA generates valid homology but large/complex constructs remain unreliable because gaps/nicks must be completed after transformation.  
**Maneuver:** Use the same or minimally adjusted homologous fragments in a defined in-vitro assembly that adds polymerase and ligase before transformation.  
**Why it works:** Gibson/HiFi completes more of the molecule in vitro, reducing dependence on host repair of partially annealed substrates.  
**Prerequisites:** The overlaps and fragment sizes are compatible with the alternative method.  
**Useful when:** Large, high-fragment-count, or transformation-sensitive constructs.  
**Avoid when:** TEDA already works and low reagent cost is the main priority.  
**Sequence changes:** Final sequence can remain identical.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Gibson/HiFi mix plus existing or redesigned fragments.  
**Pre-experiment checks:** Overlap length/Tm, tiny-fragment vulnerability, final plasmid size.  
**Validation needed:** Virtual assembly and full construct validation.  
**Limitations:** Gibson's T5 component can still threaten tiny fragments unless their ends are protected or representation changes.  
**Evidence grade:** A/E  
**Evidence summary:** TEDA was explicitly derived by removing polymerase and ligase from Gibson; the founding discussion notes that full in-vitro completion may matter for demanding large assemblies.  
**Sources:** Xia et al. 2019; Gibson et al. 2009.  
**Confidence:** High  
**AI decision insight:** If TEDA failure tracks host repair or construct complexity rather than overlap design, an AI should restore in-vitro completion rather than merely increasing T5 exposure.  

### 24. Use DAPE when controlled overhang length—not minimalist reagent count—is the actual requirement

**Problem:** Ordinary TEDA repeatedly over-processes small or sequence-sensitive substrates, and low-temperature handling is inconvenient or insufficient.  
**Maneuver:** Protect the 5′ ends with a defined phosphorothioate pattern so T5 exonuclease generates a predetermined 3′ overhang length.  
**Why it works:** Chemical protection converts an uncontrolled kinetic endpoint into a substrate-encoded stopping point.  
**Prerequisites:** Modified primers are available and the exact protected/unprotected geometry is compatible with all fragment ends.  
**Useful when:** Tiny-fragment assembly, precise short-overhang engineering, multi-fragment builds with vulnerable parts.  
**Avoid when:** Ordinary TEDA/TLTC works well or primer modification cost outweighs the problem.  
**Sequence changes:** No intended nucleotide change; transient phosphorothioate chemistry alters only precursor resistance.  
**Primer/PCR modification:** Yes  
**Required materials/inventory:** PT-modified primers, T5 exonuclease, high-fidelity PCR.  
**Pre-experiment checks:** PT positions, desired overhang length, fragment orientation, all-vs-all end compatibility.  
**Validation needed:** Sequence all seams and confirm no small-fragment loss.  
**Limitations:** DAPE is a distinct advanced T5 architecture and should not be treated as ordinary TEDA with 'better primers'.  
**Evidence grade:** A  
**Evidence summary:** DAPE experimentally showed that phosphorothioate-protected primers can produce controlled 3′ overhangs and rescue very short DNA fragments in T5-based assembly.  
**Sources:** DAPE 2024/2025.  
**Confidence:** High  
**AI decision insight:** If TEDA's uncertainty is the amount of chew-back rather than the final sequence, an AI should consider substrate-encoded T5 stopping rather than more kinetic tuning.  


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

## Potential deterministic capabilities / software

### OpenCloning

**Calculation added:** Model homologous-end assembly from linear fragments, exact product sequence, fragment orientation and PCR-added overlaps. Although it does not currently expose a TEDA-specific kinetic T5 model, it can represent the same adjacency graph and final construct used by TEDA.  
**Why generic sequence editing is insufficient:** TEDA design depends on the relationship between the physical linear input ends and homologous final seams.  
**Open source:** Yes.  
**Validation evidence:** Current open cloning-workflow framework with method-specific overlap assembly support.  
**Maintenance status:** Active/current in 2026.

### Primer3 / Primer-BLAST

**Calculation added:** Template-binding primer specificity, Tm, hairpins/dimers and predicted source PCR products.  
**Why TEDA-specific reasoning is insufficient:** a strong assembly overlap attached to a poor 3′ primer core still fails at fragment generation.  
**Open source:** Primer3 is open source; Primer-BLAST is an NCBI service.  
**Validation evidence:** Established PCR-design infrastructure.  
**Maintenance status:** Active/current.

### BLAST+ / local alignment

**Calculation added:** Overlap uniqueness, repeated-end detection, off-target PCR homology and alternative fragment-pairing analysis.  
**Why raw overlap length is insufficient:** repeated homologous sequences can create valid but incorrect assemblies.  
**Open source:** Yes.  
**Validation evidence:** Standard alignment infrastructure.  
**Maintenance status:** Active/current.

### NUPACK / nearest-neighbor thermodynamic tools

**Calculation added:** Secondary structure and competing hybridization of exposed 3′ overhangs.  
**Why simple Tm is insufficient:** long exposed single-stranded regions can fold or anneal internally rather than pair with the intended neighbor.  
**Open source/licensing:** Check current terms for deployment.  
**Validation evidence:** Established nucleic-acid thermodynamics; direct quantitative TEDA prediction remains unvalidated.  
**Maintenance status:** Current.

### SnapGene / exact end and plasmid simulation

**Calculation added:** Restriction-end topology, exact vector/insert sequence, physical linearization route, final circular construct, feature/frame checks and alternative homology assembly.  
**Why generic primer design is insufficient:** TEDA may begin from blunt, 3′-overhang or 5′-overhang restriction products whose physical end sequence differs from the final seam.  
**Open source:** No; commercial.  
**Validation evidence:** Mature molecular-cloning platform.  
**Maintenance status:** Active/current.

### NEB Enzyme Finder / restriction resources

**Calculation added:** Search restriction sites by recognition sequence and overhang type, enabling selection of vector cuts compatible with a preferred TEDA end topology.  
**Why ordinary plasmid annotation is insufficient:** the method may benefit from choosing among different physical end classes, not merely finding a unique cut.  
**Open source:** No; free online service.  
**Validation evidence:** Manufacturer-maintained restriction-enzyme database.  
**Maintenance status:** Active/current.

### Proposed: TEDA chew-back simulator

**Calculation:** Predict a distribution of exposed 3′ overhang lengths from T5 enzyme amount, buffer, temperature, time, substrate end type and DNA length.  
**Why generic assembly tools are insufficient:** existing software assumes a designed overlap is exposed but does not model whether T5 will expose too little, the right amount, or consume the fragment.  
**Open source:** No validated implementation identified.  
**Validation needed:** Fit to Xia TEDA, Yu TLTC and DAPE time/enzyme/temperature datasets.

### Proposed: T5 substrate-state compiler

**Calculation:** Label every input DNA molecule as closed circular, nicked circular, blunt-ended linear, 3′ overhang linear, 5′ overhang linear, ssDNA or phosphorothioate-protected and enumerate allowed T5 processing routes.  
**Why generic plasmid software is insufficient:** T5 accessibility depends on physical DNA state, not just nucleotide sequence.  
**Open source:** None identified.  
**Validation needed:** Manufacturer substrate panels plus TEDA vector-end experiments.

### Proposed: tiny-fragment representation router

**Calculation:** For every short sequence, compare:
- standalone TEDA fragment;
- primer-encoded insertion;
- pre-fused OE-PCR fragment;
- DAPE/PT-protected fragment;
- Gibson/HiFi with PT protection;
- annealed-oligo/other route.

Score oligo cost, fragment survival, fragment count and validation burden.

**Why generic cloning planners are insufficient:** short DNA creates a method-specific destruction risk that changes the optimal representation.  
**Open source:** None identified.  
**Validation needed:** Prospective short-fragment benchmark.

### Proposed: vector-cut / flanking-heterology optimizer

**Calculation:** Search all available restriction or programmable-nuclease cuts near a requested junction; calculate end topology, cut-to-homology distance, one-/two-sided heterology and predicted T5-processing burden.  
**Why generic restriction scanning is insufficient:** the best TEDA cut is not necessarily the closest or the only unique site.  
**Open source:** None identified.  
**Validation needed:** Reproduce TEDA/TLTC end-topology and heterology experiments.

### Proposed: TEDA-to-Gibson/TLTC/DAPE route compiler

**Calculation:** Starting from one homologous fragment set, determine which designs can move unchanged among TEDA, TLTC, DAPE and Gibson/HiFi, and which require different overlap length or chemical end protection.  
**Why generic method-selection tools are insufficient:** these methods share T5-style end exposure but differ in how precisely that exposure is controlled and where repair occurs.  
**Open source:** None identified.  
**Validation needed:** Matched multi-method constructs, especially tiny and multi-fragment inputs.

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

## Exhaustiveness

The deliberate final research pass covered:

- the founding TEDA paper and full optimization results;
- comparison with Gibson, Hot Fusion and In-Fusion;
- overlap length;
- fragment number;
- multi-site mutagenesis;
- plasmid origins;
- insert:vector stoichiometry;
- host strains and chemical versus electrocompetent cells;
- blunt, 3′-overhang and 5′-overhang vector substrates;
- PCR versus restriction vector preparation;
- T5 exonuclease substrate and manufacturer guidance;
- over-digestion and heat-transfer failures;
- TLTC low-temperature kinetic control;
- flanking heterology removal;
- DAPE phosphorothioate protection and tiny-fragment rescue;
- programmable Cas/pAgo linearization hybrids;
- large/difficult constructs;
- software for overlap, end topology, restriction scanning and final sequence validation;
- specialist/forum searches for enzyme-age, storage, no-colony and over-digestion anecdotes.

Additional searches mostly repeated T5 exposure, homology length, competent-cell quality, end topology, tiny-fragment vulnerability and low-cost reagent themes, or yielded unsupported recipe-level anecdotes. That saturation was used as the stopping criterion.

## Bottom-line representation for a molecular-design AI

TEDA should not be represented as:

> **“Treat overlapping DNA with a tiny amount of T5 exonuclease and transform.”**

A more useful representation is:

> **A controlled-end-destruction assembly framework in which T5 exonuclease creates the necessary 3′ homology by consuming 5′ DNA, while fragment length, physical end topology, enzyme exposure, temperature, end protection, vector linearization and host repair determine whether that consumption creates a useful intermediate or destroys it.**

The AI should distinguish:

1. **Homology design from physical end-processing kinetics.**
2. **End topology from final sequence.**
3. **Ordinary TEDA from low-temperature TLTC and chemically protected DAPE.**
4. **Tiny-fragment destruction from weak-overlap failure.**
5. **Vector linearization failure from assembly failure.**
6. **Exonuclease over-processing from insufficient homology.**
7. **Annealed-product formation from transformation/host repair.**
8. **Minimal reagent count from deterministic end control.**

That representation exposes experienced-user maneuvers a basic protocol misses: change the restriction end, cut near rather than exactly at the seam, reduce T5 exposure, move the reaction to low temperature, protect tiny DNA chemically, encode tiny elements in primers, preserve a verified backbone, or restore polymerase/ligase with Gibson/HiFi when incomplete host-side repair—not homology itself—is the weak layer.
