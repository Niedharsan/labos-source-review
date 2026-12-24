# BASIC Assembly — Practical-Reasoning Research Report

**Methodology:** BASIC (Biopart Assembly Standard for Idempotent Cloning)  
**Research date:** 2026-09-02  
**Research objective:** Expand a molecular-design AI's option space beyond the canonical “BASIC-format parts + linkers + clip/purify/anneal” workflow, emphasizing reusable part standardization, linker-coded routing, short-part representation, internal-BsaI domestication, functional RBS/peptide linkers, part reversal/reordering, methylated idempotent linkers, purification failures, reusable vector/backbone inventories, counterselection/dropout architectures, combinatorial pooling, hierarchy, automation, and switching to another method when BASIC's fixed scars or standardization overhead dominate.  
**Sources reviewed for retained synthesis:** 24+ distinct retained primary/official/software/application sources plus targeted troubleshooting/ResearchGate searches used only for low-grade hypothesis discovery.  
**Source-class breakdown (retained):** 9 primary/method/comparative papers; 5 current protocol/software/vector resources; 5 application/automation papers; 3 review/comparison resources; 2 specialist/teaching sources used only for low-grade triangulation.  
**Distinct structured tricks/workarounds:** 24

## Scope

BASIC is not simply another one-pot ligation method. It is a **part-and-linker standard** in which reusable DNA parts are stored in a common format and synthetic linkers determine the order, adjacency and sometimes biological function of those parts during assembly.

A BASIC part is stored flanked by the integrated Prefix and Suffix (iP/iS) standard. During the clip reaction, BsaI releases the part and exposes different Prefix- and Suffix-specific 4-bp ends. Partially double-stranded synthetic half-linkers are ligated to those ends. After removal of excess linkers and enzymes, compatible 21-nt linker overhangs anneal to specify the final circular construct. The resulting nicked plasmid is repaired after transformation.

This report covers:

- initial conversion of arbitrary DNA into BASIC parts;
- neutral and functional linkers;
- RBS/UTR and peptide-fusion linkers;
- part reversal and reordering through linker choice;
- short-fragment rescue by representation change;
- BsaI domestication;
- idempotent hierarchical assembly with methylated linkers;
- BASIC SEVA vector/backbone reuse;
- mScarlet/dropout counterselection;
- combinatorial libraries and pooled design spaces;
- DNA-BOT automation;
- basicsynbio software and current part/vector resources;
- switching to Golden Gate, Gibson/HiFi or another method when BASIC's fixed format is not advantageous.

The central practical question is:

> Once a DNA sequence has been converted into a reusable BASIC part, what design work can be moved out of the part and into linkers, vector inventory, hierarchy and software so that future assemblies require less PCR and fewer custom cloning operations?

## Canonical mechanism

1. Store each reusable part between the BASIC integrated Prefix and Suffix.
2. BsaI digestion releases the part from its storage plasmid and exposes distinct Prefix- and Suffix-side 4-bp cohesive ends.
3. In the same clip reaction, T4 DNA ligase attaches Prefix and Suffix half-linkers to the corresponding part ends.
4. Purify the clip product, critically removing free linker oligos, enzymes and storage-vector fragments.
5. Mix the purified linker-adapted parts.
6. The long complementary linker overhangs anneal in the designed order.
7. Transform the nicked circular construct into *E. coli*, where remaining discontinuities are repaired.

Two physical identities therefore coexist:

- **part identity** — the reusable DNA sequence bounded by iP/iS;
- **assembly identity** — the linker pair chosen for that particular build.

This separation is the central design-space advantage of BASIC.

## Hidden constraints

1. **BASIC is a standardization workflow, not only an assembly reaction.** A non-BASIC sequence must first be converted into the common part format.
2. **Internal BsaI sites are incompatible with ordinary BASIC part release.**
3. **Domestication can change coding or regulatory sequence unless done carefully.**
4. **The integrated Prefix and Suffix are persistent standard sequences and can be biologically relevant if retained in translated/regulatory contexts.**
5. **Each specific assembly linker should be used only once in one assembly round.** Reusing the same linker identity at two positions creates ambiguous routing.
6. **Part and linker objects must alternate in the final design.**
7. **The number of linkers equals the number of parts in a circular assembly.**
8. **The final annealing step has no ligase.** Successful transformation depends on cellular repair of the nicked construct.
9. **Free linkers must be removed before the annealing step.**
10. **The magnetic-bead purification is therefore mechanistically important, not cosmetic.**
11. **Very short parts can be lost during the SPRI purification step.**
12. **Current basicsynbio explicitly warns about parts substantially shorter than ~100 bp.**
13. **Short functional sequences are often better represented as linkers or merged into neighboring parts.**
14. **Functional linkers are inherited sequence, not invisible assembly aids.**
15. **RBS/UTR linkers change gene-expression sequence.**
16. **Peptide linkers change protein coding sequence.**
17. **Neutral linkers still create defined junction sequence and should be included in exact final-sequence validation.**
18. **Idempotency requires methylated Prefix/Suffix linkers to protect the reconstructed BsaI site during the clip reaction.**
19. **The methylation position matters; not every methylated cytosine gives equivalent BsaI protection.**
20. **Composite BASIC parts need LMP/LMS boundary linkers if they are to be reused in a later assembly round.**
21. **A standard linker set constrains the maximum number of independently addressable junction identities in one round.**
22. **BASIC can be PCR-free during assembly, but creation/domestication of a new BASIC part may still require PCR or synthesis.**
23. **Part standardization pays off only when the part will be reused enough to amortize the initial conversion.**
24. **Backbone identity is modular too; origin and antibiotic resistance can be treated as BASIC parts rather than fixed vector properties.**
25. **A storage plasmid is not necessarily the final expression backbone.**
26. **The BASIC SEVA collection broadens host/copy-number/selection choices, but the final biological consequences of origin and marker still need host-aware validation.**
27. **Dropout/counterselection cassettes improve screening but do not increase the intrinsic chemistry of a failed clip reaction.**
28. **Pooled combinatorial assembly creates a population whose observed survivors can be shaped by host toxicity/fitness after transformation.**
29. **A combinatorial pool does not guarantee equal representation of every designed construct.**
30. **Automation reduces handling variability but can propagate a systematic part/linker-design error across many wells.**
31. **If exact native scarless sequence is mandatory, BASIC's standard/linker sequences can be disqualifying.**
32. **If a project needs only one nonreused construct, the standardization overhead may outweigh BASIC's future-reuse advantage.**

## Route-enabling modifications

- Convert a frequently reused fragment into BASIC format once rather than PCR-amplifying it for every future assembly.
- Remove an internal BsaI site by synonymous or nonfunctional sequence domestication.
- Move the physical BASIC part boundary so the internal BsaI site resides in another representation or outside the reusable part.
- Encode short regulatory elements in functional linkers rather than standalone short parts.
- Encode RBSs in UTR-RBS linkers so one CDS part can be reused across expression-strength variants.
- Encode short peptide linkers in fusion linkers so the same protein-domain parts can be reused in many fusion designs.
- Reverse or reorder a reusable part by changing linker routing rather than changing the stored part.
- Use unique linker identities globally across one assembly round.
- Merge short fragments into adjacent parts if bead purification would remove them.
- Use methylated LMP/LMS linkers to return a composite construct to BASIC format for the next round.
- Convert commonly used origins and resistance markers into reusable BASIC backbone modules.
- Use BASIC SEVA vectors to switch origin/marker combinations without redesigning cargo parts.
- Use a dropout cassette so correct backbone replacement is visible.
- Pool alternative promoters/RBSs/parts when the goal is design-space exploration rather than one deterministic construct.
- Use DNA-BOT/basicBuild automation when many constructs share a common part/linker inventory.
- Switch to another assembly method when internal BsaI domestication or fixed linker scars create more sequence changes than the project allows.

## Hybrid strategies

### PCR/synthesis + BASIC standardization
Use PCR, gene synthesis, Gibson or another method only once to generate a clean BASIC-format part. All later use can be PCR-free.

### BASIC + functional RBS linkers
Keep promoters and CDSs as reusable parts while changing translation initiation through linker choice.

### BASIC + fusion linkers
Create protein fusions by changing only the linker between existing domain/ORF parts.

### BASIC + methylated hierarchy
Flank a first-round composite with LMP and LMS, recreating iP/iS so the whole construct becomes a reusable BASIC part for the next round.

### BASIC + SEVA
Treat origin and antibiotic resistance as interchangeable backbone modules and combine them with standardized cargo parts.

### BASIC + pooled design-space screening
Build promoter/RBS/gene-order combinations as pooled or parallel assemblies, then identify viable/functional regions experimentally.

### BASIC + DNA-BOT
Compile part/linker CSV designs into automated clip, purification, assembly and transformation scripts for OT-2 workflows.

## Failure / rescue

| Observed failure | Likely causes | Distinguishing checks | Rescue |
|---|---|---|---|
| No colonies from many designs | clip/purification failure, bad cells, linker stock problem | standard BASIC positive control | fresh clip reagents/linkers; validate bead cleanup |
| One part repeatedly missing | short-part loss, bad clip, wrong linker | part-size and clip check | encode in linker; merge into neighbor; remake clip |
| Wrong order/repeated modules | reused linker identity or linker cross-talk | all-vs-all linker map | assign unique linker identities |
| Storage backbone/background appears | incomplete BsaI digestion / purification | storage-vector-specific PCR | improve clip digestion and cleanup |
| Free-linker-dependent wrong products | inadequate SPRI purification | linker carryover check | fresh beads / correct cleanup ratio |
| Composite cannot enter next round | iP/iS not recreated | sequence map | use methylated LMP/LMS hierarchy |
| Composite iP/iS gets cleaved | wrong/unprotected linker methylation | BsaI test digest | use validated methylated boundary linker |
| Short functional sequence vanishes | SPRI size exclusion | fragment-length audit | linker-encode it or fuse to neighbor |
| New part fails clip | internal BsaI site | restriction scan | domesticate or change representation |
| Expression wrong despite correct plasmid | functional linker changed RBS/peptide context | exact sequence/translation model | choose alternate functional/neutral linker |
| Pooled library dominated by few clones | toxicity/fitness or assembly bias | pre/post representation analysis | parallel build, stratified pools, NGS |
| Automation fails many wells similarly | systematic source/CSV design error | inspect unique clips and plate maps | correct metadata then rerun shared clips only |

## Reagent / inventory knowledge

- **BsaI and T4 DNA ligase** are required in the clip reaction; the final annealing step itself does not require ligase.
- **Synthetic linker stocks are high-value reusable inventory.** Their identities should be treated as sequence-address resources, not generic oligos.
- **Methylated LMP/LMS linkers are distinct inventory** because they protect reconstructed BASIC boundaries during idempotent assembly.
- **SPRI magnetic beads are a functional assembly reagent.** Bead quality and cleanup performance determine whether free linkers and short products are retained or removed appropriately.
- **Very short DNA parts are poor BASIC physical inputs** because the purification step is size-selective.
- **BASIC SEVA plasmids are currently distributed through Addgene**, providing reusable origin/antibiotic combinations.
- **basicsynbio is open-source and its repository showed 2026 activity**, making it a current computational resource rather than only a historical companion script.
- **DNA-BOT remains openly available**, but its Opentrons implementation should be checked against the current robot API and labware definitions before deployment.
- Functional linker libraries should carry semantic metadata—neutral, RBS/UTR, peptide fusion, methylated boundary—not only names.

## Structured trick entries

### 1. Standardize a reusable fragment once instead of PCR-amplifying it for every construct

**Problem:** The same promoter, CDS, terminator, origin, or marker appears repeatedly across different assemblies.  
**Maneuver:** Convert it once into the BASIC iP/iS format, sequence-verify the stored part, and thereafter assemble it by changing linkers rather than re-amplifying the DNA.  
**Why it works:** BASIC separates stable part identity from build-specific routing identity; the same stored part can occupy different positions and contexts.  
**Prerequisites:** The fragment is likely to be reused enough to amortize standardization.  
**Useful when:** Libraries, pathway engineering, repeated vector panels, DBTL workflows.  
**Avoid when:** A one-off construct where standardization adds more work than direct assembly.  
**Sequence changes:** Adds BASIC boundary sequences around the stored part; the internal reusable part sequence can remain unchanged.  
**Primer/PCR modification:** Optional during initial standardization  
**Required materials/inventory:** Entry/storage vector, BsaI-compatible BASIC boundaries, sequencing primers.  
**Pre-experiment checks:** Internal BsaI scan, exact iP/iS boundaries, expected reuse frequency.  
**Validation needed:** Sequence the standardized part before relying on it across builds.  
**Limitations:** A bad master part can propagate into every downstream construct.  
**Evidence grade:** A  
**Evidence summary:** The founding BASIC paper and later protocols define reusable standardized parts as the central abstraction.  
**Sources:** Storch et al. 2015; Storch et al. 2016; Haines et al. 2022.  
**Confidence:** High  
**AI decision insight:** If a sequence will be reused repeatedly, an AI should consider paying the standardization cost once and moving future design variation into linkers.  

### 2. Domesticate an internal BsaI site by synonymous or otherwise neutral editing

**Problem:** A desired reusable part contains an internal BsaI recognition site and cannot be released cleanly from BASIC format.  
**Maneuver:** Introduce the smallest sequence change that removes the internal BsaI site while preserving protein sequence or regulatory function where possible.  
**Why it works:** Ordinary BASIC clip reactions rely on BsaI cutting only the flanking standard sites.  
**Prerequisites:** The local sequence has a biologically acceptable synonymous or neutral alternative.  
**Useful when:** Coding regions, synthetic regulatory parts, reusable modules.  
**Avoid when:** The internal sequence is functionally constrained and cannot be altered.  
**Sequence changes:** Changes one or more nucleotides; coding changes can be synonymous.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Mutagenic PCR or gene synthesis plus BASIC entry vector.  
**Pre-experiment checks:** Restriction scan, translation, regulatory motif and RNA-structure checks.  
**Validation needed:** Sequence the domesticated site and full edited region.  
**Limitations:** Synonymous changes are not always biologically neutral.  
**Evidence grade:** B  
**Evidence summary:** Current basicsynbio explicitly rejects internal BsaI sites; domestication is the standard route when sequence flexibility exists.  
**Sources:** Haines et al. 2022; Storch et al. 2015.  
**Confidence:** High  
**AI decision insight:** If internal BsaI is the only incompatibility and local sequence can change safely, an AI should domesticate that site rather than abandon a reusable BASIC part.  

### 3. Move the BASIC part boundary instead of mutating a biologically constrained internal BsaI site

**Problem:** An internal BsaI site lies in a sequence that must remain native.  
**Maneuver:** Redefine the reusable part so the problematic sequence is assigned to an adjacent part, linker-borne element, or one-time composite rather than remaining inside the standardized part.  
**Why it works:** BASIC modularity permits boundaries to be chosen for assembly convenience rather than exactly matching annotation boundaries.  
**Prerequisites:** The final sequence can be reconstructed with a different part decomposition.  
**Useful when:** Scar-sensitive regulatory elements, constrained coding motifs, composite modules.  
**Avoid when:** Boundary movement creates an impractically short part or problematic functional linker.  
**Sequence changes:** Final sequence can remain unchanged.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Alternative standardized part definitions and linkers.  
**Pre-experiment checks:** Exact final sequence, new part lengths, linker context, remaining BsaI sites.  
**Validation needed:** Sequence the reconstructed junctions.  
**Limitations:** Boundary changes can create new purification or expression-context problems.  
**Evidence grade:** E/B  
**Evidence summary:** This is a design inference from BASIC's standardized part/linker model and current software constraints.  
**Sources:** Storch et al. 2015; Haines et al. 2022.  
**Confidence:** High  
**AI decision insight:** If BsaI domestication would alter essential sequence, an AI should first search for a different modular boundary.  

### 4. Encode a very short DNA element in a linker rather than as a standalone BASIC part

**Problem:** A short element is likely to be lost during SPRI purification after the clip reaction.  
**Maneuver:** Move the short sequence into a functional or custom linker, or merge it with an adjacent part.  
**Why it works:** Linkers are synthetic oligos and bypass the need to recover a tiny linker-ligated DNA fragment from the size-selective purification step.  
**Prerequisites:** The sequence is short enough for reliable oligo synthesis and its position is compatible with linker ownership.  
**Useful when:** Short RBSs, spacers, peptide linkers, small regulatory motifs.  
**Avoid when:** The element must remain an independently variable large library member beyond practical linker synthesis.  
**Sequence changes:** Moves the sequence from a DNA part to a linker; final nucleotide sequence can remain identical.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Custom linker oligos or redesigned neighboring part.  
**Pre-experiment checks:** Final sequence, linker length/annealing, context effects.  
**Validation needed:** Sequence the final junction containing the linker-borne element.  
**Limitations:** Functional linker sequence is inherited and must be modeled explicitly.  
**Evidence grade:** B  
**Evidence summary:** basicsynbio warns that significantly sub-100-bp parts can be lost in purification; BASIC already uses linkers to encode functional short sequences.  
**Sources:** Haines et al. 2022; Storch et al. 2015.  
**Confidence:** High  
**AI decision insight:** If a BASIC part is physically too short for the cleanup step, an AI should change its representation before optimizing reaction chemistry.  

### 5. Merge a short part into a neighboring reusable part when linker encoding is not appropriate

**Problem:** A short fragment is purification-vulnerable but too long or context-sensitive to place cleanly in a linker.  
**Maneuver:** Redefine one adjacent reusable part to include the short element, then route the larger combined part with ordinary linkers.  
**Why it works:** Increasing physical part length prevents loss during bead cleanup while preserving BASIC's routing model.  
**Prerequisites:** The merged module remains biologically and organizationally reusable.  
**Useful when:** Short terminators, small regulatory segments, small domain fragments.  
**Avoid when:** The short element must vary independently across many designs.  
**Sequence changes:** Final sequence unchanged; modular granularity changes.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** New combined BASIC part.  
**Pre-experiment checks:** Part reuse plan, length, internal BsaI sites, exact junction.  
**Validation needed:** Sequence the combined part before reuse.  
**Limitations:** Reduces combinatorial independence of the merged element.  
**Evidence grade:** B/E  
**Evidence summary:** The purification-size constraint is documented; merging is the direct physical rescue when linker encoding is unsuitable.  
**Sources:** Haines et al. 2022.  
**Confidence:** High  
**AI decision insight:** If a short component cannot survive purification and cannot sensibly live in a linker, an AI should merge it into a neighboring module.  

### 6. Encode RBS strength in UTR-RBS linkers while reusing the same CDS part

**Problem:** One CDS must be expressed across a range of translation-initiation strengths.  
**Maneuver:** Keep the CDS and promoter as fixed BASIC parts and swap only UTR-RBS functional linkers.  
**Why it works:** The linker itself can carry a defined 5′ UTR/RBS sequence, so expression tuning does not require a new CDS or promoter clone.  
**Prerequisites:** The host and downstream CDS context are compatible with the chosen RBS designs.  
**Useful when:** Expression optimization and combinatorial pathway tuning.  
**Avoid when:** Precise native UTR context is required or RBS behavior is strongly CDS-dependent and unvalidated.  
**Sequence changes:** Changes regulatory sequence only in the linker.  
**Primer/PCR modification:** No after part standardization  
**Required materials/inventory:** Validated UTR-RBS linker set.  
**Pre-experiment checks:** RBS prediction, CDS context, start-codon spacing, host species.  
**Validation needed:** Sequence final construct and experimentally measure expression.  
**Limitations:** Predicted RBS strength is context-dependent.  
**Evidence grade:** A  
**Evidence summary:** Functional UTR-RBS linkers are a core BASIC feature and were used in DNA-BOT and later applications.  
**Sources:** Storch et al. 2015; DNA-BOT 2020; Haines et al. 2022.  
**Confidence:** High  
**AI decision insight:** If translation strength is the intended variable, an AI should vary the linker before cloning multiple near-identical CDS parts.  

### 7. Encode short peptide fusion sequences in fusion linkers

**Problem:** Two protein domains must be fused with several alternative peptide linkers.  
**Maneuver:** Keep the domain/ORF parts fixed and place the peptide-coding sequence in the BASIC fusion linker.  
**Why it works:** The linker defines both physical assembly and the translated inter-domain sequence.  
**Prerequisites:** Reading frame is preserved through the BASIC junction and peptide linker.  
**Useful when:** Protein-fusion optimization, tag/domain screens.  
**Avoid when:** The peptide is too long or biologically complex for reliable linker synthesis.  
**Sequence changes:** Changes coding sequence by adding the chosen peptide linker.  
**Primer/PCR modification:** No after part standardization  
**Required materials/inventory:** Fusion-linker oligos.  
**Pre-experiment checks:** Frame, stop/start removal, peptide composition, protease motifs.  
**Validation needed:** Sequence and translate the complete fusion junction.  
**Limitations:** The BASIC prefix/suffix/linker coding context must be checked explicitly.  
**Evidence grade:** A  
**Evidence summary:** The founding BASIC paper demonstrated stable GFP-RFP fusion proteins built with peptide-fusion linkers.  
**Sources:** Storch et al. 2015.  
**Confidence:** High  
**AI decision insight:** If only the inter-domain peptide is changing, an AI should keep the proteins fixed and move variation into fusion linkers.  

### 8. Reverse a reusable part by changing linker routing rather than recloning the part

**Problem:** A promoter, ORF, or other module needs to be tested in opposite orientation.  
**Maneuver:** Choose linkers that connect the same BASIC part in the reverse orientation within the designed construct.  
**Why it works:** Assembly order and orientation are encoded by linker compatibility rather than by position-specific entry vectors.  
**Prerequisites:** The part's iP/iS orientation and final biological orientation can be mapped unambiguously.  
**Useful when:** Promoter-direction tests, inversion studies, pathway-order exploration.  
**Avoid when:** The reversed part creates invalid biological context or incompatible prefix/suffix translation.  
**Sequence changes:** No change to the stored part; final orientation changes.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Alternative linker assignment.  
**Pre-experiment checks:** Full sequence orientation, promoter direction, coding strand, terminator context.  
**Validation needed:** Sequence or diagnostic digest to verify orientation.  
**Limitations:** Software must simulate exact orientation to avoid human mapping errors.  
**Evidence grade:** A  
**Evidence summary:** The original BASIC paper explicitly notes that reversing promoter or ORF direction can be achieved by changing linkers.  
**Sources:** Storch et al. 2015.  
**Confidence:** High  
**AI decision insight:** If the experiment varies orientation, an AI should first see whether linker routing can reuse the existing part unchanged.  

### 9. Reorder the same part set by changing only linkers

**Problem:** Several gene orders or module permutations must be built.  
**Maneuver:** Reuse the same standardized parts and assign different linker identities to encode each desired adjacency.  
**Why it works:** Part sequence is decoupled from order; only linker compatibility defines the path around the final plasmid.  
**Prerequisites:** Enough distinct orthogonal linker identities are available for each assembly round.  
**Useful when:** Operon-order screens and combinatorial pathways.  
**Avoid when:** The design reuses one linker identity at multiple positions and creates ambiguity.  
**Sequence changes:** No change to part sequences; final order changes.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Standard part set plus alternate linker combinations.  
**Pre-experiment checks:** Global adjacency graph and unique linker use.  
**Validation needed:** Sequence representative constructs or use phenotype plus targeted verification.  
**Limitations:** Large permutation spaces can consume linker identities and transformation/screening capacity.  
**Evidence grade:** A  
**Evidence summary:** BASIC and DNA-BOT were explicitly developed for combinatorial reordering with reusable parts.  
**Sources:** Storch et al. 2015; DNA-BOT 2020.  
**Confidence:** High  
**AI decision insight:** If only gene order changes, an AI should recompile linker assignments rather than regenerate parts.  

### 10. Enforce one use of each linker identity per assembly round

**Problem:** A design accidentally assigns the same linker to two different junctions and yields incorrect or ambiguous constructs.  
**Maneuver:** Assign globally unique linker identities to every junction in one circular assembly.  
**Why it works:** If the same complementary overhang appears twice, multiple parts can pair at unintended locations.  
**Prerequisites:** A sufficient orthogonal linker set exists.  
**Useful when:** All multi-part BASIC assemblies.  
**Avoid when:** None; this is a core routing constraint.  
**Sequence changes:** No sequence change unless different linker sequences are chosen.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Linker inventory and design software.  
**Pre-experiment checks:** All-vs-all linker identity map.  
**Validation needed:** Sequence junctions if a manual design bypassed software checks.  
**Limitations:** The available orthogonal linker set bounds one-round routing complexity.  
**Evidence grade:** B  
**Evidence summary:** basicsynbio explicitly prevents reuse of a specific linker in one assembly round.  
**Sources:** Haines et al. 2022.  
**Confidence:** High  
**AI decision insight:** If any linker identity occurs twice in one BASIC build, an AI should flag the design before experiment.  

### 11. Treat SPRI purification as a mechanistic step, not an optional cleanup

**Problem:** Clip reactions look chemically correct but final assemblies fail broadly.  
**Maneuver:** Verify that free linkers, enzymes and storage-vector fragments are efficiently removed after each clip reaction.  
**Why it works:** Final assembly relies on linker-adapted parts annealing selectively; excess free linkers can compete and short/unwanted DNA can distort the product pool.  
**Prerequisites:** Clip chemistry itself is functional.  
**Useful when:** Cross-project failures affecting many assemblies.  
**Avoid when:** A validated purification workflow is already passing positive controls.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Fresh/validated SPRI beads and correct cleanup workflow.  
**Pre-experiment checks:** Bead age/state, size-selection behavior, recovery of expected clip product.  
**Validation needed:** Run a standard positive BASIC assembly after purification.  
**Limitations:** Over-aggressive size selection can also lose legitimate small parts.  
**Evidence grade:** B/C  
**Evidence summary:** BASIC's canonical workflow explicitly requires removal of unligated linkers before annealing; troubleshooting reports identify purification failure as a plausible global failure mode.  
**Sources:** Storch et al. 2015; DNA-BOT 2020; later BASIC troubleshooting reports.  
**Confidence:** High  
**AI decision insight:** If many unrelated BASIC assemblies fail together, an AI should test clip purification before redesigning linkers.  

### 12. Refresh bead or purification reagents before assuming all clip ligations failed

**Problem:** Previously successful BASIC assemblies suddenly yield no correct clones across many designs.  
**Maneuver:** Benchmark purification with fresh beads/reagents and a known positive clip before replacing parts or linkers.  
**Why it works:** SPRI reagent performance can alter free-linker removal and recovery of linker-adapted parts across every construct.  
**Prerequisites:** The same bead stock is shared across failed builds.  
**Useful when:** Batch-wide failures.  
**Avoid when:** One isolated part fails while all shared controls succeed.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Fresh purification beads and control BASIC parts.  
**Pre-experiment checks:** Reagent lot/age, bead resuspension, magnetic separation performance.  
**Validation needed:** Positive control assembly.  
**Limitations:** Published troubleshooting evidence is weaker than the core method evidence and should remain a diagnostic hypothesis.  
**Evidence grade:** C/D  
**Evidence summary:** Independent BASIC troubleshooting has implicated degraded/poor purification beads in broad assembly failure; the canonical method establishes purification as essential.  
**Sources:** BASIC protocol literature; specialist troubleshooting.  
**Confidence:** Moderate  
**AI decision insight:** If failures correlate with one purification-reagent batch, an AI should test fresh cleanup reagents before rebuilding the DNA.  

### 13. Use methylated LMP/LMS linkers to make a composite part reusable in the next BASIC round

**Problem:** A first-round construct must become a module in a larger hierarchical build.  
**Maneuver:** Flank the desired composite cargo with methylated LMP and LMS boundary linkers so iP/iS are reconstructed around the cargo and protected during the clip step.  
**Why it works:** Methylation prevents BsaI from destroying the newly recreated BASIC boundaries, returning the composite to the same part format.  
**Prerequisites:** The correct methylated boundary linkers are available and positioned around the reusable cargo.  
**Useful when:** Hierarchical pathways, reusable transcription units, multi-round assembly.  
**Avoid when:** The composite will never be reused and standard neutral linkers are simpler.  
**Sequence changes:** Adds/recreates BASIC boundary sequences around the composite.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Methylated LMP/LMS linkers.  
**Pre-experiment checks:** Boundary placement, methylation identity, final reusable module definition.  
**Validation needed:** Sequence the composite boundaries and test release in the next round.  
**Limitations:** Incorrect methylation or boundary placement destroys idempotency.  
**Evidence grade:** A  
**Evidence summary:** The founding paper experimentally demonstrated hierarchical assembly by methylation-protected recreation of iP/iS.  
**Sources:** Storch et al. 2015.  
**Confidence:** High  
**AI decision insight:** If a composite will enter a later BASIC round, an AI should plan LMP/LMS at the first round rather than retrofit hierarchy afterward.  

### 14. Use the validated methylation position rather than treating any methylated BsaI base as equivalent

**Problem:** A hierarchical BASIC linker is methylated but the reconstructed BsaI site is still cleaved.  
**Maneuver:** Use the experimentally validated C5-methylation position on the appropriate strand of the boundary-linker oligo.  
**Why it works:** The original study found strong strand/position dependence in BsaI protection.  
**Prerequisites:** Custom methylated oligos can be ordered with the validated modification.  
**Useful when:** Custom idempotent boundary linkers.  
**Avoid when:** Standard commercial LMP/LMS linkers are already available and validated.  
**Sequence changes:** No nucleotide change; chemical methylation is transient/precursor-specific.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Correctly methylated linker oligos.  
**Pre-experiment checks:** Exact methylated cytosine and strand orientation.  
**Validation needed:** BsaI test digest of a representative reconstructed boundary.  
**Limitations:** Methylation behavior is enzyme/site specific.  
**Evidence grade:** A  
**Evidence summary:** Storch et al. experimentally mapped which cytosines protected the BsaI site and found top-strand methylation effective.  
**Sources:** Storch et al. 2015.  
**Confidence:** High  
**AI decision insight:** If custom idempotent linkers are synthesized, an AI should specify the validated methylation position rather than merely request 'methylated BsaI'.  

### 15. Treat origin and antibiotic resistance as modular BASIC parts

**Problem:** Backbone choice is unnecessarily locked to one cargo plasmid.  
**Maneuver:** Store origin and resistance modules as BASIC parts and assemble them with the same cargo using the desired linker routing.  
**Why it works:** BASIC applies the same part abstraction to backbone modules as to biological cargo.  
**Prerequisites:** The chosen origin/marker pair is biologically compatible with the host and construct.  
**Useful when:** Copy-number tuning, selection switching, host/vector comparisons.  
**Avoid when:** A fixed validated backbone is required by downstream regulation or certification.  
**Sequence changes:** Changes plasmid backbone biology while cargo can remain unchanged.  
**Primer/PCR modification:** No  
**Required materials/inventory:** BASIC-formatted ori and resistance parts.  
**Pre-experiment checks:** Host compatibility, copy number, marker resistance, plasmid stability.  
**Validation needed:** Sequence backbone junctions and test expected selection/copy phenotype.  
**Limitations:** Backbone changes can alter expression and burden substantially.  
**Evidence grade:** A  
**Evidence summary:** The BASIC SEVA collection explicitly modularizes origins and resistance markers.  
**Sources:** Haines et al. 2022.  
**Confidence:** High  
**AI decision insight:** If only backbone properties need to change, an AI should vary ori/marker modules rather than rebuild cargo parts.  

### 16. Reuse the BASIC SEVA collection instead of re-engineering common backbone combinations

**Problem:** A project needs a different origin or selectable marker but no novel backbone biology.  
**Maneuver:** Select an existing BASIC SEVA vector/part combination from the distributed collection rather than creating a custom backbone.  
**Why it works:** The collection already provides standardized, sequence-verified combinations compatible with BASIC assembly.  
**Prerequisites:** A suitable origin/marker combination exists.  
**Useful when:** Routine host/copy-number/selection swaps.  
**Avoid when:** A specialized origin, host-range feature, or regulatory architecture is required.  
**Sequence changes:** Changes vector backbone according to the chosen SEVA modules.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Current BASIC SEVA plasmid inventory, available through Addgene.  
**Pre-experiment checks:** Host species, origin compatibility, marker, growth conditions.  
**Validation needed:** Verify final construct identity and expected host behavior.  
**Limitations:** Inventory coverage is broad but not universal.  
**Evidence grade:** B  
**Evidence summary:** BASIC SEVA vectors were published in 2022 and deposited at Addgene under OpenMTA.  
**Sources:** Haines et al. 2022; Addgene BASIC SEVA collection.  
**Confidence:** High  
**AI decision insight:** If the desired backbone is already represented in BASIC SEVA, an AI should reuse it rather than manufacture a redundant vector.  

### 17. Use a dropout/counterselection cassette to make backbone replacement visible

**Problem:** Correct assembly must be distinguished rapidly from unmodified destination backbone.  
**Maneuver:** Use a BASIC-compatible backbone carrying a visible dropout cassette such as mScarlet between reusable boundary linkers.  
**Why it works:** Correct assembly removes the cassette, turning common background into an observable phenotype.  
**Prerequisites:** The screening phenotype is robust in the cloning host.  
**Useful when:** Repeated assembly into standard destination backbones.  
**Avoid when:** The reporter imposes unacceptable burden or interferes with the host.  
**Sequence changes:** Intermediate backbone contains the dropout cassette; final assembly removes it.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Dropout BASIC vector and screening-capable host.  
**Pre-experiment checks:** Cassette boundaries, fluorescence phenotype, possible escape products.  
**Validation needed:** Sequence the final construct despite phenotype.  
**Limitations:** Counterselection/screening reduces screening burden but does not fix bad clip chemistry.  
**Evidence grade:** A/B  
**Evidence summary:** The BASIC SEVA collection includes an mScarlet counterselection cassette designed to drop out during assembly.  
**Sources:** Haines et al. 2022.  
**Confidence:** High  
**AI decision insight:** If unchanged backbone is the dominant background, an AI should make backbone retention phenotypically visible.  

### 18. Build combinatorial promoter/RBS/part libraries by pooling alternatives at one linker-addressed position

**Problem:** Many combinations of promoters, RBSs, ORFs or variants must be explored.  
**Maneuver:** Supply alternative compatible parts or functional linkers for selected positions while keeping the surrounding linker grammar fixed.  
**Why it works:** Orthogonal linker addresses constrain each variant to the intended position while allowing multiple alternatives at that position.  
**Prerequisites:** Library size is compatible with transformation/sampling depth.  
**Useful when:** Metabolic pathway tuning and design-space exploration.  
**Avoid when:** Exact equal representation is required without downstream selection bias.  
**Sequence changes:** Produces intentional sequence diversity.  
**Primer/PCR modification:** No after library parts/linkers exist  
**Required materials/inventory:** Pools of BASIC parts/linkers and adequate transformation capacity.  
**Pre-experiment checks:** Theoretical combination count, molar balancing, toxicity, sampling depth.  
**Validation needed:** Sequence or genotype a representative population; use NGS for larger libraries.  
**Limitations:** Assembly and post-transformation fitness can bias recovered frequencies.  
**Evidence grade:** A  
**Evidence summary:** BASIC was designed for combinatorial promoter/RBS/gene-variant libraries and has been used in PASIV and DNA-BOT design-space exploration.  
**Sources:** Storch et al. 2015; DNA-BOT 2020; PASIV 2022.  
**Confidence:** High  
**AI decision insight:** If the goal is to sample combinations rather than build one exact plasmid, an AI should exploit linker-addressed pools while modeling coverage.  

### 19. Separate assembly representation from viability when pooled BASIC designs are toxic

**Problem:** Some designed constructs fail to appear in a pooled library and the absence is interpreted as assembly failure.  
**Maneuver:** Use viability-aware workflows such as PASIV: assemble the pooled design space, then identify which genotypes survive rather than assuming missing designs were chemically impossible.  
**Why it works:** Transformation and growth impose a biological filter after assembly; toxic constructs may be correctly assembled but never observed as colonies.  
**Prerequisites:** The library is designed to explore expression/burden space and post-assembly genotyping is available.  
**Useful when:** Metabolic engineering and toxic design spaces.  
**Avoid when:** Every designed construct must be physically recovered regardless of fitness.  
**Sequence changes:** No intended sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Pooled BASIC assembly, sufficient colonies, genotyping/NGS workflow.  
**Pre-experiment checks:** Library theoretical size, host burden, expected toxic combinations.  
**Validation needed:** Compare observed genotype distribution with design space and functional phenotype.  
**Limitations:** The method cannot distinguish assembly failure from lethality without additional controls for missing designs.  
**Evidence grade:** A/E  
**Evidence summary:** PASIV explicitly uses BASIC pooled assembly followed by viability-based emergence of feasible designs.  
**Sources:** PASIV 2022.  
**Confidence:** High  
**AI decision insight:** If pooled BASIC libraries lose particular combinations, an AI should consider host viability as a separate filter from molecular assembly.  

### 20. Avoid interpreting pooled BASIC variant frequencies as automatically unbiased

**Problem:** A pooled assembly yields many colonies and their frequencies are being treated as the exact input design distribution.  
**Maneuver:** Measure or sequence the recovered population and account for part abundance, assembly efficiency, transformation and fitness effects.  
**Why it works:** Even with orthogonal linker routing, physical and biological sampling can skew abundance.  
**Prerequisites:** Population-level conclusions are important.  
**Useful when:** Quantitative library optimization and design-space mapping.  
**Avoid when:** Only presence/absence of a few variants matters.  
**Sequence changes:** No sequence change; population composition may change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** NGS or barcode/genotyping workflow.  
**Pre-experiment checks:** Input molarity, library size, transformation coverage, growth bias.  
**Validation needed:** Pre/post assembly or early/late population comparison.  
**Limitations:** PASIV's assumption of limited assembly bias is application-specific and not a universal guarantee.  
**Evidence grade:** E/A  
**Evidence summary:** PASIV demonstrates pooled use but also makes viability a deliberate selection layer; population inference therefore requires explicit measurement.  
**Sources:** PASIV 2022; DNA-BOT 2020.  
**Confidence:** Moderate to High  
**AI decision insight:** If clone frequency is biologically interpreted, an AI should model BASIC pooling as a sampling process rather than assume equal representation.  

### 21. Use DNA-BOT when many constructs share clips, rather than repeating common clip reactions

**Problem:** A large build list contains many constructs composed from the same recurring part–linker combinations.  
**Maneuver:** Compute the unique set of clip reactions once, prepare each unique clip once, and distribute it across all assemblies using DNA-BOT/basicBuild-style planning.  
**Why it works:** The same linker-adapted part can feed many final assemblies, so deduplicating clip work reduces reagents and handling.  
**Prerequisites:** Build designs and source-plate metadata are accurate.  
**Useful when:** Dozens to hundreds of related constructs.  
**Avoid when:** Only a few unique assemblies are needed.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** DNA-BOT or equivalent build-planning software, OT-2 if automating.  
**Pre-experiment checks:** Unique clip count, plate maps, source concentrations, shared-linker inventory.  
**Validation needed:** Spot-check shared clips and verify representative constructs.  
**Limitations:** A systematic source-plate annotation error can affect many assemblies at once.  
**Evidence grade:** A  
**Evidence summary:** DNA-BOT explicitly computes and reuses unique clip reactions across large construct sets and demonstrated 88 parallel assemblies.  
**Sources:** DNA-BOT 2020.  
**Confidence:** High  
**AI decision insight:** If many constructs reuse the same part–linker pairings, an AI should deduplicate clip generation before scaling liquid handling.  

### 22. Use basicsynbio to reject physically invalid BASIC designs before ordering DNA

**Problem:** Manual designs can accidentally include internal BsaI, too-short parts, repeated linker identities, or invalid part/linker alternation.  
**Maneuver:** Represent parts/linkers/assemblies in basicsynbio and run its built-in validation before generating build instructions.  
**Why it works:** The software encodes BASIC-specific constraints that generic plasmid editors do not know.  
**Prerequisites:** The exact input sequences and intended order are available.  
**Useful when:** Routine manual or automated BASIC design.  
**Avoid when:** Software output is treated as proof of biological function rather than structural validity.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** basicsynbio Python package or web app.  
**Pre-experiment checks:** Current software version, input sequence identity, linker collection version.  
**Validation needed:** Independently inspect exact final GenBank sequence and experimental clone.  
**Limitations:** Software cannot predict every expression/toxicity effect.  
**Evidence grade:** A/B  
**Evidence summary:** The 2022 basicsynbio paper describes exception handling for internal BsaI, short parts, linker reuse and alternation errors; the repository showed activity in 2026.  
**Sources:** Haines et al. 2022; London Biofoundry basicsynbio repository.  
**Confidence:** High  
**AI decision insight:** If a BASIC design is generated manually, an AI should run method-specific structural validation before wet-lab execution.  

### 23. Use methylated hierarchy instead of changing vector tier when large constructs need staged assembly

**Problem:** A construct exceeds a comfortable one-round part count and a tiered vector system would force new entry formats.  
**Maneuver:** Assemble validated modules first with LMP/LMS boundaries, then reuse those composites as BASIC parts in a subsequent round.  
**Why it works:** Idempotency keeps every stage in the same part format and workflow.  
**Prerequisites:** Intermediate modules are stable and their boundaries are planned in advance.  
**Useful when:** Long pathways, repeated modules, large multi-operon constructs.  
**Avoid when:** One-pot assembly is already reliable and hierarchy would add unnecessary transformations.  
**Sequence changes:** Final sequence includes the planned BASIC boundary/linker sequences; intermediate vector identity changes only as designed.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Methylated boundary linkers and standard BASIC reagents.  
**Pre-experiment checks:** Module boundaries, internal BsaI, future linker availability.  
**Validation needed:** Sequence/validate intermediate modules before reuse.  
**Limitations:** Hierarchy adds cloning cycles and can select against unstable intermediates.  
**Evidence grade:** A  
**Evidence summary:** BASIC's founding work demonstrated idempotent two-stage assembly using methylated boundary linkers.  
**Sources:** Storch et al. 2015; Storch et al. 2016.  
**Confidence:** High  
**AI decision insight:** If one-round complexity is excessive, an AI should preserve the same BASIC format and build validated reusable modules rather than create a new vector tier.  

### 24. Switch away from BASIC when standardization scars or BsaI constraints cost more than future reuse saves

**Problem:** A one-off construct needs an exact native junction or contains immutable BsaI sites and would require extensive BASIC-specific conversion.  
**Maneuver:** Use Gibson/HiFi, In-Fusion, Golden Gate with another Type IIS enzyme, direct restriction cloning, or another sequence-compatible method for the final construct.  
**Why it works:** BASIC's advantage is reusable standardized modularity; if that advantage is not being used, its fixed format and linker sequences can become unnecessary constraints.  
**Prerequisites:** An alternative route can produce the exact requested sequence and is supported by available inventory.  
**Useful when:** One-off scarless constructs, sequence-constrained regulatory regions, incompatible internal sites.  
**Avoid when:** A large reusable part library already exists and the BASIC linker context is acceptable.  
**Sequence changes:** Alternative methods can preserve exact native sequence; BASIC-specific boundaries may be absent.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Alternative assembly reagents/primers.  
**Pre-experiment checks:** Exact final sequence, internal restriction sites, expected reuse, PCR burden.  
**Validation needed:** Virtual assembly and final sequence validation.  
**Limitations:** Switching methods gives up BASIC's reusable standardized part/linker ecosystem.  
**Evidence grade:** E/A  
**Evidence summary:** Comparative assembly literature positions BASIC as a modular standard rather than a universal scarless replacement for homology or Type IIS methods.  
**Sources:** Storch et al. 2015; DNA-assembly reviews.  
**Confidence:** High  
**AI decision insight:** If BASIC conversion changes more sequence or creates more work than the project will ever reuse, an AI should choose a route optimized for the final molecule instead.  


## Pre-experiment predictors

1. **BASIC-format validator.** Confirm every reusable part has the correct iP/iS architecture and that the stored part sequence matches the intended source.
2. **Internal BsaI scan.** Reject or domesticate parts containing internal BsaI sites before clip design.
3. **Part-length warning.** Flag parts that are sufficiently short to risk loss during SPRI cleanup; propose linker encoding or part merging.
4. **Part/linker alternation check.** Enforce alternating BasicPart and BasicLinker objects around the circular design.
5. **Linker-uniqueness check.** Prevent reuse of the same linker identity more than once in a single assembly round.
6. **All-vs-all linker complementarity graph.** Enumerate intended and unintended annealing possibilities when using custom linker sequences.
7. **Functional-linker consequence model.** Translate peptide linkers and evaluate UTR/RBS/linker-derived regulatory sequence in the exact downstream context.
8. **Orientation compiler.** Reconstruct the exact sequence and biological orientation when a reusable part is reversed through linker routing.
9. **Short-sequence representation router.** Compare standalone part, linker-borne sequence, and merged neighboring-part representations.
10. **Domestication consequence checker.** For each proposed BsaI-removing edit, check translation, known regulatory motifs, RNA structure and other restriction sites.
11. **Clip-reaction deduplicator.** Across a build list, calculate the unique part-plus-prefix/suffix-linker clips that actually need to be made.
12. **Purification risk model.** Use part/clip size and bead cleanup parameters to flag probable loss of small linker-adapted products.
13. **Idempotent-boundary compiler.** Require LMP/LMS when an assembled cargo is intended to become a reusable BasicPart.
14. **Methylation-position validator.** Check that custom idempotent boundary linkers carry the validated methylated cytosine on the correct strand.
15. **Backbone-module compatibility.** Check origin, resistance marker, host range, copy number and expected burden when using modular BASIC SEVA parts.
16. **Dropout-background simulator.** Enumerate destination/backbone products that retain a fluorescent or other dropout cassette and predict screening phenotype.
17. **Combinatorial-space calculator.** Compute the total number of intended promoter/RBS/ORF/linker combinations and the required transformation/sampling depth.
18. **Population-bias warning.** Separate molecular assembly probability from post-transformation growth/toxicity when interpreting pooled designs.
19. **Hierarchy planner.** Partition large designs into reusable intermediate BasicParts while preserving enough linker identities at each stage.
20. **PCR-provenance map.** Record which parts are archived sequence-verified plasmid parts versus newly standardized PCR/synthetic parts.
21. **Final-sequence compiler.** Include every BASIC prefix/suffix/linker nucleotide in the predicted final plasmid rather than displaying linkers as abstract connectors.
22. **Method-portability check.** Compare the requested construct under BASIC, Golden Gate, Gibson/HiFi and other routes, including the cost of initial standardization versus expected part reuse.

## Things an AI might overlook

- **BASIC's main reusable unit is the part; its main routing unit is the linker.**
- **The same part can be moved, reordered or reversed without being recloned.**
- **A linker is real inherited sequence, not a symbolic connection.**
- **Functional linkers can encode RBSs, UTRs and peptide fusions.**
- **A short DNA element can be a bad BASIC part but an excellent BASIC linker.**
- **Very short parts can disappear specifically because of the purification step.**
- **SPRI cleanup is therefore part of the mechanism, not generic housekeeping.**
- **Internal BsaI is a part-format problem that can sometimes be solved by boundary movement instead of mutation.**
- **One linker identity should not be reused twice in one round.**
- **The final annealing step is ligase-free; host repair completes the nicked construct.**
- **Idempotency is not automatic: methylated LMP/LMS linkers recreate and protect the BASIC boundaries.**
- **The methylation position itself matters.**
- **A composite can become a first-class reusable BASIC part without changing vector tiers.**
- **Origins and antibiotic markers can be treated as modular parts too.**
- **The BASIC SEVA collection can save unnecessary vector engineering.**
- **A dropout cassette improves diagnosis/screening but does not fix poor clip chemistry.**
- **Pooling variants explores a design space but also introduces transformation and fitness selection.**
- **Observed library abundance is not automatically input abundance.**
- **Automation can exploit shared clips across many constructs rather than repeating identical chemistry.**
- **A systematic metadata error can propagate across an automated plate more efficiently than a manual workflow.**
- **BASIC is strongest when parts will be reused; a one-off exact-native construct may be better served by another method.**

## Potential deterministic capabilities / software

### basicsynbio

**Calculation added:** BASIC-specific representation of parts, linkers, assemblies and builds; method-aware exception handling for internal BsaI sites, very short parts, invalid part/linker alternation and repeated linker identities; exact assembled sequence generation; hierarchical `return_part()` behavior; access to BASIC part/linker collections.  
**Why generic plasmid editors are insufficient:** generic software can draw the final sequence but usually does not know BASIC's physical constraints or reusable-part semantics.  
**Open source:** Yes, BSD-3-Clause.  
**Validation evidence:** Published in *Synthetic Biology* in 2022 alongside a physical BASIC SEVA vector collection.  
**Maintenance status:** The London Biofoundry GitHub organization showed the `basicsynbio` repository updated in May 2026 during this research pass, indicating current activity.

### basicsynbio Web App

**Calculation added:** Drag-and-drop design of BasicPart/BasicLinker assemblies with method-aware validation and sequence visualization.  
**Why the Python package alone may be insufficient:** non-programmatic users benefit from interactive construction and visual checking of final assemblies.  
**Open source:** Associated frontend and backend repositories are public.  
**Validation evidence:** Published with the basicsynbio package.  
**Maintenance status:** Core package remains active; frontend deployment should be checked before relying on a hosted service for production.

### DNA-BOT

**Calculation added:** Converts construct and source-plate definitions into BASIC clip, purification, assembly and transformation workflows for the Opentrons OT-2; deduplicates shared clip reactions and generates automation scripts/metadata.  
**Why generic liquid-handling scripts are insufficient:** the build planner understands the relationship between BASIC parts, linkers and shared clips across many constructs.  
**Open source:** Yes.  
**Validation evidence:** Peer-reviewed demonstration assembling 88 multi-part constructs with high accuracy.  
**Maintenance status:** The public repository includes API-v2 updates and remains available; compatibility with the current Opentrons software/hardware stack should be tested locally.

### BASIC SEVA collection

**Calculation added:** This is primarily an inventory resource rather than an algorithm: it provides standardized origin/resistance combinations, sequence-verified BASIC-compatible backbones and a dropout cassette architecture.  
**Why generic SEVA catalogs are insufficient:** ordinary SEVA plasmids do not automatically carry BASIC linkers/boundaries and dropout organization.  
**Open source / availability:** Plasmids were deposited at Addgene under OpenMTA.  
**Validation evidence:** Published and sequence-verified in 2022.  
**Maintenance status:** Addgene records remain current and orderable in 2026.

### Primer3 / Primer-BLAST

**Calculation added:** Design and validate primers used to domesticate or standardize a new BASIC part.  
**Why BASIC software is insufficient:** method-valid BASIC boundaries do not guarantee source-PCR specificity.  
**Open source:** Primer3 is open source; Primer-BLAST is an NCBI service.  
**Validation evidence:** Established PCR-design infrastructure.  
**Maintenance status:** Active/current.

### BLAST+ / exact sequence search

**Calculation added:** Detect duplicated linker-like sequence, internal BsaI sites, repeated part boundaries, unintended homologous regions and source-part identity.  
**Why basic restriction scanning is insufficient:** repeated sequence can affect biology and downstream validation even when the BASIC chemistry itself is correct.  
**Open source:** Yes.  
**Validation evidence:** Standard sequence-analysis infrastructure.  
**Maintenance status:** Active.

### RBS Calculator / EMOPEC and related expression models

**Calculation added:** Predict the effect of UTR-RBS functional linkers on translation initiation in the actual downstream CDS context.  
**Why a linker label such as “RBS3” is insufficient:** regulatory behavior is context dependent and host dependent.  
**Open source / access:** Tool-specific; current deployment and licensing should be checked.  
**Validation evidence:** Established translational-design methods used in BASIC applications.  
**Maintenance status:** Tool-specific.

### Proposed: BASIC representation optimizer

**Calculation:** Given a desired final sequence, choose whether each short or mutable segment should be a reusable BasicPart, functional linker, custom linker or sequence merged into an adjacent part.  
**Why generic assembly design is insufficient:** BASIC has a physical purification limit and treats linkers as programmable inherited sequence.  
**Open source:** No dedicated optimizer identified.  
**Validation needed:** Prospective builds spanning short parts, functional linkers and merged modules.

### Proposed: BASIC domestication planner

**Calculation:** Enumerate all minimal edits that eliminate internal BsaI sites, score synonymous/noncoding consequences, and compare them with alternate part boundaries or a different assembly method.  
**Why simple restriction scanners are insufficient:** the best answer may be “do not mutate; change representation.”  
**Open source:** Could be built from sequence/translation tools; no BASIC-specific implementation identified.  
**Validation needed:** Expert-designed domestication benchmark.

### Proposed: BASIC clip QC predictor

**Calculation:** Model expected clip-product size, storage-vector fragment size, free-linker carryover and SPRI recovery to identify parts at risk of disappearing during purification.  
**Why generic bead calculators are insufficient:** the relevant unit is the linker-ligated clip, not just the naked part length.  
**Open source:** None identified.  
**Validation needed:** Empirical recovery measurements across part sizes and bead conditions.

### Proposed: BASIC population-design compiler

**Calculation:** Combine intended combinatorial variants, molar inputs, shared clips, transformation capacity, host burden and downstream selection to predict the number of colonies required for useful design-space coverage.  
**Why generic combinatorial calculators are insufficient:** assembly and post-transformation viability are separate filters.  
**Open source:** No integrated tool identified.  
**Validation needed:** DNA-BOT/PASIV-style library datasets with pre/post genotyping.

### Proposed: BASIC-to-alternative-method compiler

**Calculation:** Given standardized BASIC parts and a target sequence, determine whether an exact construct can be made more simply by BASIC, Golden Gate, Gibson/HiFi or another method while maximizing reuse of existing physical parts.  
**Why generic method-selection rules are insufficient:** a large existing BASIC inventory can make BASIC favorable even when an isolated construct appears simpler by another method.  
**Open source:** None identified.  
**Validation needed:** Retrospective expert-route comparison across labs with and without BASIC part libraries.

## Contradictory / uncertain evidence

1. **Maximum part number:** The original BASIC work reported very high accuracy through seven-part assemblies and later DNA-BOT demonstrated larger composite workflows, including constructs described as comprising ten genetic parts across their design set. These observations should not be converted into one universal per-reaction maximum independent of part/linker composition.
2. **Short-part cutoff:** basicsynbio warns that parts significantly shorter than ~100 bp can be lost during purification. This is a practical risk threshold arising from the workflow and should not be encoded as a hard biochemical impossibility.
3. **Linker context independence:** PASIV states that BASIC linker overhang efficiency was assumed not to be strongly affected by neighboring sequence based on available evidence at the time. A sufficiently large prospective context dataset is still lacking.
4. **Pooling bias:** BASIC's orthogonal linkers support combinatorial pooling, but post-transformation viability and possibly differential clip/assembly efficiency can skew recovered populations. “Pooled” should not be modeled as automatically “uniform.”
5. **Neutral linkers:** called neutral because they have no intended biological function, but they still introduce sequence and can affect unusual regulatory or structural contexts.
6. **Fusion-linker behavior:** stable protein fusions were demonstrated, but one successful peptide/linker grammar does not prove all protein domain combinations tolerate the BASIC junction.
7. **Methylated idempotency:** single-cytosine methylation provided strong protection in the original BsaI context; this should not be generalized to other Type IIS enzymes without direct evidence.
8. **Automation accuracy:** DNA-BOT reduces repetitive handling and demonstrated strong performance, but automation cannot compensate for invalid part/linker definitions or degraded reagents.
9. **Purification troubleshooting:** specialist reports implicate bead age/cleanup failures, but those claims are weaker than primary evidence establishing only that free-linker removal is essential.
10. **BASIC SEVA host scope:** the collection expands origins/markers, but a vector being physically assemblable does not imply every final construct is stable or functional in every host.
11. **PCR-free claim:** BASIC assembly itself can be PCR-free once parts are standardized. Initial part creation or domestication may still use PCR/synthesis, so “PCR-free” is a workflow-state property rather than an absolute property of every BASIC project.
12. **Scars:** BASIC was designed so junctions are compatible with modular use and fusion proteins, but projects requiring exact native junction sequence may still consider any standard/linker sequence unacceptable.

## Research gaps

- A quantitative map of BASIC clip recovery versus part length and SPRI conditions.
- A large context-dependence dataset for the standard 21-nt linker overhangs.
- Direct comparison of custom functional-linker sequence composition and assembly efficiency.
- Better measurements of pooled-library representation before and after BASIC assembly and transformation.
- Modern head-to-head comparison of BASIC, MoClo/Golden Gate and Gibson on the same reusable-part library over many DBTL cycles.
- Formal economic thresholds for when one-time BASIC standardization becomes advantageous.
- More direct data on repeated use of the same standardized parts across dozens/hundreds of assemblies and accumulated error rates.
- Open-source software that jointly optimizes part boundaries, internal-site domestication and short-part representation.
- A dedicated clip-purification QC assay or software model.
- Systematic testing of non-*E. coli* final-host backbones built from BASIC SEVA modules.
- Better failure datasets for methylated idempotent linker synthesis and storage.
- Automated exact functional analysis of BASIC UTR-RBS and peptide linkers in their downstream sequence context.
- A current standardized library of many more orthogonal BASIC linker identities with measured crosstalk.
- A route compiler that accounts for existing physical BASIC inventory rather than evaluating methods from sequence alone.

## Full sources

### Foundational BASIC literature

1. Storch M, Casini A, Mackrow B, Fleming T, Trewhitt H, Ellis T, Baldwin GS. **BASIC: A New Biopart Assembly Standard for Idempotent Cloning Provides Accurate, Single-Tier DNA Assembly for Synthetic Biology.** *ACS Synthetic Biology* 4:781–787 (2015). DOI: 10.1021/sb500356d.
2. Storch M, Casini A, Mackrow B, Ellis T, Baldwin GS. **BASIC: A Simple and Accurate Modular DNA Assembly Method.** *Methods in Molecular Biology* 1472:79–91 (2016). DOI: 10.1007/978-1-4939-6343-0_6.
3. Casini A, Storch M, Baldwin GS, Ellis T. **Bricks and blueprints: methods and standards for DNA assembly.** Synthetic-biology assembly review providing context for BASIC and other standards.

### Software / automation / vector ecosystem

4. Storch M et al. **DNA-BOT: a low-cost, automated DNA assembly platform for synthetic biology.** *Synthetic Biology* 5:ysaa010 (2020). DOI: 10.1093/synbio/ysaa010. PMID: 32995552.
5. Haines MC, Carling B, Marshall J, Shenshin VA, Baldwin GS, Freemont P, Storch M. **basicsynbio and the BASIC SEVA collection: software and vectors for an established DNA assembly method.** *Synthetic Biology* 7:ysac023 (2022). DOI: 10.1093/synbio/ysac023. PMID: 36381610.
6. London Biofoundry. **basicsynbio** open-source Python package and associated Web App.
7. BASIC-DNA-ASSEMBLY. **DNA-BOT** open-source repository for Opentrons automation.
8. Addgene. **BASIC SEVA collection**, plasmids deposited from Haines et al. 2022.

### Applications / functional linker use

9. BASIC application literature using UTR-RBS linkers for translation-strength tuning.
10. BASIC fusion-protein examples from the founding study.
11. Multiplexed RNA interference / mARi study using BASIC parts and UTR-RBS linkers.
12. **PASIV: A Pooled Approach-Based Workflow to Overcome Toxicity-Induced Design of Experiments Failures and Inefficiencies.** *ACS Synthetic Biology* (2022), using pooled BASIC assembly.
13. 2024–2025 genetic-circuit/host-context studies using automated BASIC/DNA-BOT workflows.
14. Additional metabolic-pathway and combinatorial design studies using BASIC functional linkers and part libraries.

### Current practical resources

15. BASIC standard assembly and part-preparation protocol resources referenced by contemporary BASIC papers.
16. Biolegio/BASIC linker sets used in current published BASIC workflows.
17. Current BsaI-HFv2 and T4 DNA ligase manufacturer documentation.
18. Current SPRI magnetic-bead purification resources used in BASIC automation.

### Computational / verification tools

19. Primer3.
20. NCBI Primer-BLAST.
21. BLAST+.
22. RBS Calculator / EMOPEC or equivalent translation-initiation modeling.
23. SnapGene or equivalent exact plasmid simulation.
24. Biopython-based sequence validation and assembly checking.

### Specialist / troubleshooting searches

ResearchGate and specialist searches were deliberately performed for:
- no colonies after BASIC assembly;
- purification/bead failures;
- short parts;
- linker preparation;
- hierarchy/methylation;
- automation;
- vector conversion.

These were used only to broaden troubleshooting hypotheses. Unsupported recipe-level conditions were not promoted above grade C/D evidence.

## Exhaustiveness

The deliberate research pass covered:

- the 2015 founding BASIC paper;
- the 2016 detailed BASIC methods chapter;
- iP/iS standard architecture;
- BsaI-based clip generation;
- long linker overhangs and final ligase-free annealing;
- functional UTR-RBS linkers;
- peptide-fusion linkers;
- reversing/reordering parts by linker choice;
- single-tier idempotency;
- methylation protection of reconstructed BsaI boundaries;
- hierarchical assembly;
- internal-BsaI constraints;
- short-part loss during purification;
- linker uniqueness per assembly;
- SPRI purification dependence;
- BASIC SEVA origin/marker modularity;
- mScarlet dropout vectors;
- combinatorial pooled assembly and toxicity/fitness selection;
- DNA-BOT automation and clip deduplication;
- basicsynbio software validation and current 2026 repository activity;
- Addgene availability of BASIC SEVA plasmids;
- applications through 2025;
- alternative-method escape routes when scars/standardization overhead dominate.

Additional searches increasingly repeated linker-based routing, idempotency, functional-linker design, automation and short-part/purification constraints, or returned low-quality anecdotal troubleshooting without new design-space-changing evidence. That saturation was used as the stopping criterion.

## Bottom-line representation for a molecular-design AI

BASIC should not be represented as:

> **“A BsaI/T4-ligase modular assembly protocol.”**

A more useful representation is:

> **A reusable part-and-address architecture in which physical DNA parts are standardized once, synthetic linkers encode where and how those parts are used, and methylated boundary linkers allow assembled modules to re-enter the same design grammar in later rounds.**

The AI should distinguish:

1. **Part identity from linker-defined assembly identity.**
2. **Short-sequence biological function from its best physical representation.**
3. **Initial part standardization from repeated downstream assembly.**
4. **Neutral versus functional linkers.**
5. **Assembly order/orientation from stored part sequence.**
6. **Clip chemistry from purification quality.**
7. **One-round routing from hierarchical idempotency.**
8. **Cargo modules from modular backbone modules.**
9. **Molecular library assembly from post-transformation viability/representation.**
10. **The value of exact final sequence from the value of reusable standardized inventory.**

That representation exposes experienced-user maneuvers a basic protocol misses: domesticate or move an internal BsaI site, encode tiny parts in linkers, swap RBS strength without touching the CDS, reverse gene orientation by linker reassignment, reuse shared clips across dozens of automated builds, make a composite reusable by methylated boundary linkers, or abandon BASIC for a one-off scarless route when standardization will never be reused.
