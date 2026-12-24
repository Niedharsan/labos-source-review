# Pairwise Selection Assembly (PSA) — scientific reference

This is imported scientific knowledge, not an executable workflow. The persistent scientist interprets the objective, chooses methods and designs, evaluates exceptions, and reviews evidence. Preserve supplied design values.

Source report: `reports/method_pairwise-selection-assembly-psa_practical_reasoning.md` (SHA256 `0d075bae55ee5a7e0c0a8d5cb3a1c55159aaab747740125ad3e758950369a964`). Research date: 2026-09-02.
The 24 practical observations are retrieved separately with `filters={"method_id":"pairwise-selection-assembly-psa","facet":"observation"}`.
Source grades/confidence and citations are inherited from the provided synthesis; primary documents have not been independently reverified by this import.

## Scope

Pairwise Selection Assembly is a **hierarchical ligation method in which correct pair formation activates vector-encoded selectable markers**.

The original system alternates between two vector families:

- **pCK / pCKBAC:** chloramphenicol + kanamycin activation cassette.
- **pTS / pTSBAC:** tetracycline + spectinomycin activation cassette.

Each assembly fragment is bounded by reusable **activation tags**. These tags are approximately 65 bp promoter-like sequences that both:

1. activate the otherwise promoterless selectable markers in the destination vector after correct pairing; and
2. carry Type IIS recognition sites used to release the assembled fragment for the next hierarchy round.

Because internal BsmBI/BtgZI sites would normally destroy “sequence independence,” PSA uses **RecA-bound blocking oligonucleotides plus CpG methyltransferase**:

- RecA protects the activation-tag restriction sites from CpG methylation;
- M.SssI methylates the rest of the plasmid;
- CpG-sensitive BsmBI/BtgZI then cut only the protected tag sites while internal methylated sites remain blocked.

The resulting pair is ligated into the alternate vector family. Correct placement of both outside activation tags reconstitutes promoter/start architecture for both selectable markers, strongly enriching the intended paired product.

The method was demonstrated by assembling **64 sequence-verified fragments into a 91,010-bp synthetic yeast chromosome arm through six PSA levels**.

The central practical question is:

> Can pairwise selection make a long hierarchical build easier by converting “correct topology” into a selectable phenotype at every stage, and does that screening advantage justify the RecA/methylation/tag/vector infrastructure?

## Canonical mechanism

For a pair of fragments A and B stored in pCK:

1. Both fragments carry upstream and downstream activation tags.
2. A is designated the **left (L)** subfragment and processed so its outer-left activation tag remains.
3. B is designated the **right (R)** subfragment and processed so its outer-right activation tag remains.
4. RecA-coated universal blocking oligos form D-loops at the activation-tag restriction sites.
5. M.SssI methylates CpGs elsewhere in the plasmid, including internal BsmBI/BtgZI sites.
6. RecA is removed/inactivated.
7. L is cut with BsmBI and R with BtgZI, releasing full-length fragments while internal methylated sites remain protected.
8. Their 4-nt internal junction ends are complementary.
9. A pTS vector is linearized so the retained outer activation tags ligate into its inactive tetracycline/spectinomycin cassette.
10. Correct A+B insertion activates both markers.
11. The resulting pTS product still carries two outer activation tags and can become L or R in the next PSA round.
12. The next round uses pCK, and the system alternates CK ↔ TS.

This is not simply Type IIS cloning with positive selection. The **selection cassette and activation tags are integral to the physical hierarchy grammar**.

## Hidden constraints

1. **Every starting subfragment must first be placed between PSA activation tags.**
2. **The activation tags are inherited infrastructure at intermediate stages.**
3. **PSA's “sequence independence” comes from methylation protection, not from absence of restriction sites.**
4. **Internal BsmBI and BtgZI sites can be tolerated only if the RecA/M.SssI protection step works.**
5. **BsmBI and BtgZI must remain CpG-methylation-sensitive under the chosen modern enzyme formulation.**
6. **Current BsmBI-v2 remains blocked by CpG methylation.**
7. **Current BtgZI remains blocked by CpG methylation.**
8. **M.SssI must methylate internal sites efficiently enough to prevent unwanted cutting.**
9. **RecA blocking must protect the tag sites from methylation efficiently enough that they remain cuttable afterward.**
10. **ATPγS stabilizes the RecA–oligo complex and is part of the classical blocking architecture.**
11. **The original method used different blocking oligos for L and R preparations.**
12. **The L and R subfragments are digested with different enzymes; mixing them before heat inactivation can cause unwanted cross-digestion.**
13. **Four-base junction design remains critical even though internal Type IIS sites are protected.**
14. **Junctions equal to constant destination-vector overhangs create a specific single-fragment false-positive route.**
15. **The primary authors explicitly identified TTCA/TGAG-class collisions in their vector grammar as avoidable failure cases.**
16. **Palindromic junction overhangs can titrate fragments into nonproductive species.**
17. **Inserted DNA can contain cryptic promoter activity that activates a nominally promoterless resistance gene when a single fragment misligates.**
18. **Positive selection is therefore highly selective, not logically infallible.**
19. **Antibiotic preparation/stringency matters; one low-performing PSA level was traced to incorrectly prepared low-concentration antibiotic.**
20. **Culture-level selection can eliminate clonal isolation for many intermediates, but not all.**
21. **Some failed pairings were rescued simply by size-purifying digested subfragments before ligation.**
22. **The hierarchy alternates CK and TS vector families; breaking that alternation breaks the selectable state machine.**
23. **High-copy pUC-style pCK/pTS vectors were used for smaller intermediates.**
24. **Single-copy BAC-derived pCKBAC/pTSBAC were required for larger intermediate/final constructs.**
25. **The high-copy-to-BAC transition must be planned before large intermediates become unstable.**
26. **Large-DNA transformation becomes a separate bottleneck from pairwise ligation.**
27. **The original method moved from chemical competence to electroporation at the largest levels.**
28. **Desalting was added for the large-DNA stages before ligation/electroporation.**
29. **PSA minimizes handling of large DNA by allowing culture selection and often avoiding gel purification, but occasional purification remains a rescue tool.**
30. **The final 91-kb product required size verification plus sequencing; marker activation alone was not accepted as identity.**
31. **One non-junction mutation appeared after intermediate sequence verification, showing that in-vivo propagation can create errors even without PCR.**
32. **The starting 64 fragments were sequence-verified before hierarchy; selection reduces topology screening, not sequence-verification requirements.**
33. **No current widely distributed PSA vector kit comparable to Addgene MetClo/BASIC collections was identified in this 2026 research pass.**
34. **The original pCK/pTS sequence architecture may therefore need reconstruction from the paper/supplement/patent rather than simple ordering.**
35. **Core enzymes remain commercially obtainable in 2026: RecA, M.SssI, BsmBI-v2 and BtgZI are all currently sold by NEB.**
36. **PSA is operationally elaborate relative to MASTER, MetClo or modern high-complexity Golden Gate.**
37. **Its strongest comparative advantage is stage-by-stage positive selection of very long hierarchical intermediates, not reagent simplicity.**

## Route-enabling modifications

- Add PSA activation tags by synthesis or PCR when converting a new starting fragment.
- Preserve sequence-verified starting fragments and avoid additional PCR during higher hierarchy levels.
- Design the complete binary assembly tree before adding activation tags.
- Assign each fragment as L or R based on its position in that tree.
- Exclude junction overhangs that match the constant vector overhangs.
- Exclude palindromic junctions where possible.
- Use modern ligase-fidelity data to rank alternative 4-nt junctions while retaining PSA cassette compatibility.
- Move a fragment boundary to obtain a safer junction without altering the final sequence.
- Use alkaline phosphatase on the specific fragment/vector ends when an unavoidable vector-overhang collision creates single-fragment background.
- Size-purify only failed/problematic subfragments rather than making gel purification routine.
- Maintain culture-level selection for easy intermediates and fall back to clonal screening only when needed.
- Treat antibiotic stocks as qualified reagents because selection strength is part of the assembly mechanism.
- Switch from pUC-style vectors to BAC/single-copy vectors before high-copy propagation becomes unstable.
- Use electroporation and low-salt DNA handling for large PSA levels.
- Step backward in the hierarchy to the last verified intermediate when a mutation/rearrangement is found.
- Reconstruct modern PSA vectors with current origins/markers if the legacy plasmids are unavailable.
- Replace antibiotic resistance with another vector-encoded selectable trait only when activation-tag transcription logic can be revalidated.
- Use PSA only for the long hierarchy while building leaf modules by synthesis, Golden Gate or Gibson.
- Switch from PSA to MASTER when sequence independence matters but recurrent selection cassettes are excessive.
- Switch to yeast/TAR/Gibson when host propagation, not pair-selection, limits the upper hierarchy.

## Hybrid strategies

### Synthetic/PCR leaf fragments + PSA hierarchy
Create and sequence-verify small leaf fragments once; use PSA only for the higher-order physical assembly.

### PSA + RecA-assisted restriction cleavage
Use RARE-style RecA D-loops not to create the desired cut, but to protect the **terminal activation-tag sites from methylation** so internal sites can be blocked.

### PSA + selective phosphatase rescue
When a junction matches a vector overhang, remove ligatable phosphates specifically from the problematic fragment/vector route to suppress single-fragment false positives.

### PSA + BAC hierarchy
Perform early pairings in high-copy pCK/pTS and later pairings in pCKBAC/pTSBAC.

### PSA + modern overhang fidelity tools
Keep the historical selection grammar but use contemporary empirical ligation matrices to avoid low-fidelity or palindromic junctions.

### PSA + final yeast/Gibson assembly
Build/verify large PSA subassemblies, then change only the final joining layer if E. coli/BAC propagation becomes the bottleneck.

## Failure / rescue

| Observed failure | Likely causes | Distinguishing checks | Rescue |
|---|---|---|---|
| Internal fragment is cut | incomplete CpG methylation or failed RecA protection logic | digest map; methylation control | remethylate; verify M.SssI/SAM/RecA |
| Tag fails to cut | tag site accidentally methylated | control tag digest | remake RecA blocking reaction |
| Single fragment survives dual selection | pair junction equals vector overhang; cryptic promoter | compare junction to constant vector ends | redesign seam; phosphatase; purification |
| Low culture selection but plate clones work | weak antibiotic selection | fresh antibiotic control | reprepare/select at validated stringency |
| Wrong pair order | poor 4-nt junction routing | all-vs-all overhang model | redesign junction |
| Poor yield with palindromic junction | nonproductive self-pairing | overhang structure check | move seam/use nonpalindromic end |
| Correct pair absent until purification | incomplete subfragment release / competing vector forms | gel digest | size-purify only failed fragments |
| Early rounds work, late rounds fail | plasmid size/high-copy burden | size-matched plasmid control | BAC vectors, electroporation |
| Large BAC product transforms poorly | salt + size burden | intact BAC transform control | desalting, electrocompetent cells |
| Correct topology contains sequence mutation | propagation/synthesis error | compare prior verified node | step back and rebuild from verified parents |
| Selection gives product of wrong size | marker activation not fully specific | restriction screen | clonal screen, junction PCR |
| Many unrelated failures | reagent/system problem | standard pair control | audit RecA, M.SssI, SAM, antibiotics, enzymes |

## Reagent / inventory knowledge

- **RecA protein is still commercially available in 2026.** Current NEB guidance explicitly supports RecA–oligonucleotide triple-strand/D-loop applications and recommends an approximate 3 nt:1 RecA molar coating ratio.
- **M.SssI CpG methyltransferase remains commercially available** and methylates CpG cytosines broadly.
- **BsmBI-v2 remains commercially available and is blocked by CpG methylation**, preserving the key PSA protection logic.
- **BtgZI remains commercially available and current NEB documentation states CpG methylation blocks cleavage.**
- T4 DNA ligase, SAM, ATPγS and competent DH10B-like cloning cells remain ordinary inventory.
- The special part of PSA inventory is therefore not the enzyme availability but the **activation-tag vectors and blocking-oligo grammar**.
- No current public PSA plasmid collection comparable to current Addgene standardized kits was identified; labs reviving PSA should reconstruct and sequence-verify pCK/pTS/pCKBAC/pTSBAC-equivalent vectors.
- Antibiotic stocks are functional assembly reagents because product enrichment depends on correct dual-marker stringency.
- High-copy and BAC/single-copy vector states should be treated as separate tiers of inventory.
- Large-DNA stages require appropriate purification/handling and electrocompetent-cell capability.

## Pre-experiment predictors

1. **Full binary-tree compiler.** Determine every L/R pairing, CK↔TS destination, intermediate size and high-copy/BAC transition before leaf construction.
2. **Activation-tag inheritance model.** Track which outer tag survives each pair and therefore how the resulting intermediate can be released in the next round.
3. **Constant-vector-overhang collision check.** Compare every pair junction with both fixed vector ends and reject known collision identities before synthesis.
4. **Palindromic-junction warning.** Flag any 4-nt junction equal to its reverse complement.
5. **Modern ligase-fidelity scoring.** Rank alternative sequence-preserving seams using empirical mismatch-ligation matrices while retaining PSA-specific forbidden vector-end matches.
6. **Cryptic-promoter risk check.** For unavoidable one-fragment/vector geometries, scan insert ends for potential transcription into promoterless selectable markers.
7. **Phosphorylation-state simulator.** For phosphatase rescue, explicitly model which junctions remain sealable in vitro and which nicks must be repaired after transformation.
8. **Internal BsmBI/BtgZI site inventory.** Enumerate all internal sites and their CpG methylation relationship without treating them as forbidden by default.
9. **RecA-blocking-site validator.** Confirm that universal blocking oligos exactly match the activation-tag regions and place the protected restriction site inside the stable RecA structure.
10. **Methylation-state simulator.** Predict tag sites as unmethylated/protected from M.SssI and internal payload sites as CpG-methylated where the enzyme sensitivity requires it.
11. **Enzyme-version compatibility audit.** Check modern BsmBI-v2/BtgZI methylation sensitivity and heat-inactivation conditions rather than importing 2010 reagent assumptions blindly.
12. **Culture-selection state machine.** Predict which incomplete, one-fragment, correct pair and parental-vector products can express each CK or TS resistance marker.
13. **Antibiotic QC gate.** Require known-positive and negative PSA controls when a new antibiotic lot or reconstructed cassette is introduced.
14. **Purification escalation rule.** Use digest patterns to identify pairings likely to benefit from selective size purification instead of applying it globally.
15. **Copy-number transition planner.** Move from pUC-style to BAC/single-copy backbones according to actual intermediate size/stability rather than fixed PSA level number.
16. **Large-DNA transformation predictor.** Model size, salt, competent-cell mode and intact-control recovery independently from ligation chemistry.
17. **Sequence-checkpoint planner.** Place sequencing checkpoints at hierarchy nodes that would otherwise propagate errors into many descendants.
18. **Ancestry/provenance graph.** Map every final coordinate back to the last verified intermediate so mutation rescue can rebuild only the affected branch.
19. **Structural-validation escalation.** Switch from junction PCR/Sanger to full restriction map, long-read or equivalent global validation as size/repeat burden increases.
20. **Reconstructed-vector validator.** For modern pCK/pTS equivalents, check cassette orientation, start-codon reconstruction, activation-tag promoters, constant overhangs, origin and marker behavior.
21. **Automation deduplicator.** Group identical RecA-blocking/methylation/digestion operations and normalize DNA inputs across plates while preserving L/R enzyme identity.
22. **Method-portability compiler.** Compare PSA, MASTER, MetClo/UniClo, high-complexity Golden Gate, Gibson/HiFi and yeast/TAR while maximizing reuse of verified fragments.

## Things an AI might overlook

- **PSA's main innovation is selectable topology at every pairwise stage.**
- **The two activation tags are not merely flanking adapters; they are promoters and recyclable hierarchy handles.**
- **CK and TS vector families form an alternating selection state machine.**
- **Sequence independence depends on RecA-guided methylation protection, not on the absence of Type IIS sites.**
- **Internal BsmBI/BtgZI sites are intentionally allowed if the methylation layer works.**
- **The *terminal* tag sites must remain unmethylated while the internal sites are methylated—the opposite local state is created by RecA protection.**
- **The same universal blocking oligos can protect many different payload sequences because the tags are standardized.**
- **A pair junction can accidentally imitate a constant vector overhang.**
- **That collision can yield a selectable single-fragment false positive through cryptic transcription.**
- **This known failure is predictable from sequence before experiment.**
- **Selective phosphatase treatment can suppress that route without changing the final nucleotide sequence.**
- **Palindromic sticky ends are another avoidable routing weakness.**
- **Positive selection can often eliminate both gel purification and clonal isolation, but neither is prohibited as a rescue.**
- **Antibiotic quality is mechanistically part of PSA because weak selection changes which DNA topologies survive.**
- **A correct selectable phenotype does not prove correct size or nucleotide sequence.**
- **The original build still used checkpoint sequencing and global size validation.**
- **Large-DNA hierarchy requires a vector-copy-number transition, not simply more ligase.**
- **Late-stage no-colony failures can reflect transformation physics rather than methylation/ligation failure.**
- **A hierarchy provenance graph can localize sequence errors and enable rebuilding only one branch.**
- **Current core enzymes remain available, while the original vector ecosystem appears much less readily distributed.**
- **Reviving PSA may therefore be more a vector-reconstruction problem than a reagent-availability problem.**
- **PSA can be localized to the long-DNA hierarchy while leaf modules are built by other methods.**
- **If stage-by-stage selectable pairing is not valuable, newer simpler methods may offer the same sequence freedom with less infrastructure.**

## Contradictory / uncertain evidence

1. **Sequence independence:** PSA is legitimately sequence-independent with respect to internal BsmBI/BtgZI sites in the demonstrated workflow, but only because the RecA/M.SssI protection system successfully changes restriction susceptibility. It is not restriction-site-independent chemistry.
2. **Purification-free operation:** the central workflow avoids routine fragment purification, yet seven difficult pairings in the synIXR build required size purification for rescue. “No purification” is therefore a strong default, not a hard property.
3. **Clonal-isolation-free operation:** many products were selected directly in culture, but others required plate screening. Direct culture selection is an efficiency feature rather than a universal guarantee.
4. **Selection specificity:** two activation tags and two markers provide strong selection, yet single fragments generated false-positive selectable products at certain junctions. The selection cassette should not be modeled as a perfect Boolean AND gate.
5. **Antibiotic dependence:** one low-yield culture stage improved when improperly prepared antibiotic was replaced. The result strongly supports antibiotic QC but does not define a universal concentration for reconstructed PSA systems.
6. **Internal site blocking:** the primary build successfully handled fragments with many internal sites, including up to 19 on one large fragment. This establishes feasibility but not an unlimited number of sites or all CpG contexts.
7. **Modern enzyme substitutions:** BsmBI-v2 and current BtgZI preserve the required CpG sensitivity, but their optimal buffers, activity and heat-inactivation properties are not identical to historical formulations. A reconstructed PSA workflow requires revalidation.
8. **Large-DNA upper limit:** 91 kb was experimentally assembled, with individual subfragments reaching about 45 kb. The authors suggested propagation host could become the limiting factor; this is not evidence that arbitrary >100-kb PSA products are routinely recoverable in E. coli.
9. **Culture selection of the final 91-kb product:** demonstrated, but one successful final product should not be treated as a robust universal success probability at that scale.
10. **Sequence errors:** PSA avoids PCR at higher levels and can use verified leaf fragments, yet one C→T mutation appeared after a verified intermediate. Propagation-associated mutation remains possible.
11. **Current vector availability:** current core enzymes are clearly commercially supported, but no obvious actively maintained PSA vector repository/kit was found. Absence from search results is not proof that no archived stocks exist.
12. **Modern relevance:** 2025 methylase reviews still cite PSA as an important methylation-assisted assembly concept, but most modern large-DNA practice has moved toward newer Type IIS, homology and synthetic-chromosome platforms. Contemporary use appears niche.
13. **Patent extensions:** patents generalize activation traits and multiplex architectures beyond the primary CK/TS system. Those routes should remain lower-grade evidence until independently reproduced.

## Research gaps

- A current independently maintained PSA plasmid/vector collection.
- Full machine-readable sequences for pCK, pTS, pCKBAC, pTSBAC and the universal activation tags.
- Modern replication of PSA with BsmBI-v2 and current BtgZI formulations.
- Quantitative M.SssI protection efficiency across different internal BsmBI/BtgZI CpG contexts.
- Modern comparison of RecA/M.SssI PSA with MASTER, MetClo/UniClo and high-complexity Golden Gate on the same 50–100-kb construct.
- Prospective use of current empirical overhang-fidelity matrices to redesign PSA junctions.
- A computational model of cryptic-promoter-driven false-positive marker activation.
- A dedicated methylation/RecA-aware restriction simulator.
- Current assessment of culture-level selection performance in modern cloning strains and media.
- Replacement of historical antibiotic cassettes with lower-burden or non-antibiotic selectable systems.
- Large-DNA PSA performance beyond 91 kb using modern BACs and long-read validation.
- Direct comparison of pUC→BAC switching versus using low-copy PSA vectors from the start.
- Automated robotic implementation using modern liquid handlers.
- Cost and time comparison of PSA vector reconstruction versus switching to a current commercial/open assembly ecosystem.
- A public provenance-aware hierarchy planner for rebuild-from-last-verified-node rescue.

## Full sources

### Foundational PSA literature

1. Blake WJ, Chapman BA, Zindal A, Lee ME, Lippow SM, Baynes BM. **Pairwise selection assembly for sequence-independent construction of long-length DNA.** *Nucleic Acids Research* 38:2594–2602 (2010). DOI: 10.1093/nar/gkq123. PMID: 20194119. PMCID: PMC2860126.
2. PSA supplementary data associated with the NAR paper: activation-tag sequences, blocking oligonucleotides, vector architecture and synIXR build-tree details.
3. PSA-related conference/application materials from Codon Devices on metabolic-pathway construction and engineering.

### RecA-assisted cleavage / methylation protection

4. Koob M and colleagues. Foundational **RecA-assisted restriction endonuclease (RARE)** cleavage literature, demonstrating oligonucleotide/RecA protection from methylation followed by selective restriction cleavage.
5. Lauer P, Schneider SS, Gnirke A. **Construction and validation of yeast artificial chromosome contig maps by RecA-assisted restriction endonuclease cleavage.** *PNAS* 95:11318–11323 (1998). PMID: 9736734.
6. Weinstock GM, McEntee K, Lehman IR. **Interaction of the RecA protein of Escherichia coli with ATPγS.** *Journal of Biological Chemistry* (1981). PMID: 6455430.

### Current reagent resources

7. New England Biolabs. **RecA Protein (M0249)** current 2026 product and FAQs, including oligo-length and coating guidance.
8. New England Biolabs. **CpG Methyltransferase (M.SssI, M0226)** current product documentation.
9. New England Biolabs. **BsmBI-v2 (R0739)** current product documentation; CpG methylation blocks cleavage.
10. New England Biolabs. **BtgZI (R0703)** current product documentation and methylation-sensitivity FAQ; CpG methylation blocks cleavage.
11. New England Biolabs. **BsaI-HFv2** current Type IIS product documentation.
12. NEB Dam/Dcm/CpG methylation sensitivity chart.

### Comparative methylation-assisted assembly

13. Chen WH, Qin ZJ, Wang J, Zhao GP. **The MASTER ligation method for seamless DNA assembly.** *Nucleic Acids Research* 41:e93 (2013).
14. Lin D, O'Callaghan CA. **MetClo: methylase-assisted hierarchical DNA assembly using a single type IIS restriction enzyme.** *Nucleic Acids Research* 46:e113 (2018).
15. Flores-Fernández CN et al. **UniClo: scarless hierarchical DNA assembly without sequence constraint.** *Nucleic Acids Research* (2025).
16. **Bacterial DNA methylases as novel molecular and synthetic biology tools: recent developments.** *Applied Microbiology and Biotechnology* (2025). PMCID: PMC11885376.
17. Other methylation-assisted assembly reviews covering PSA, MASTER, MetClo and related methods.

### Large-DNA and alternative assembly context

18. Gibson DG et al. **Enzymatic assembly of DNA molecules up to several hundred kilobases.** *Nature Methods* 6:343–345 (2009).
19. Synthetic-yeast/chromosome assembly literature associated with synIXR and later Sc2.0 work.
20. High-complexity Golden Gate literature and modern high-fidelity overhang design.
21. Sikkema AP et al. **High-Complexity One-Pot Golden Gate Assembly.** *Current Protocols* (2023). PMID: 37755329.
22. Yeast/TAR and other large-DNA homologous assembly literature.

### Patent / design-space extensions

23. **US20120270754 — Iterative Nucleic Acid Assembly Using Activation of Vector-Encoded Traits.** PSA-related vector/trait and hierarchical-assembly patent.
24. Related PSA/Codon Devices patent family describing activation tags, selectable traits and integration with multiplex assembly.

### Software / deterministic resources

25. OpenCloning / OpenCloning Assembler.
26. NEBridge Ligase Fidelity Viewer / GetSet / SplitSet.
27. Primer3 / Primer-BLAST / BLAST+.
28. Modern long-read/whole-plasmid structural sequencing workflows.
