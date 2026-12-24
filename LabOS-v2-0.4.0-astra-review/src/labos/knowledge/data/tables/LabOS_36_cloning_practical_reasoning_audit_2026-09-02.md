# LabOS molecular-cloning practical-reasoning capability audit — 2026-09-02

## Scope and inputs

- Current GitHub reviewed at the latest integrated PR48 head `414b4b940b311c73da9850c6cbf1b8697c7b38f3`. PR50 head `f3aae7b54d3c466699267eb2683654c03c6da241` is its merge base; GitHub reports PR48 **547 commits ahead** of PR50, so PR48 is the correct integrated current branch for this audit.
- Latest PR48 `Molecular LangGraph tests` workflow: **success**.
- Pre-update baseline: the five Markdown files in `LabOS_architecture_MD_updates_2026-08-26(2).zip`.
- Practical-reasoning corpus: **36 method reports** in `Archive(20260902-163804).zip`, containing **860 structured trick entries** (35 reports have 24 tricks; Gibson has 20).

The 860 entries are intentionally **deduplicated by underlying operation**, not copied verbatim. The useful software implications collapse to 77 normalized capability/trick patterns below.

## Executive findings

1. **Do not create 36 new top-level tools.** Most archive tricks are combinations of a small number of reusable primitives plus method-specific profiles.
2. The strongest current exact-method coverage is **Gibson/HiFi seamless assembly** and **Golden Gate**, with exact PCR, intermediate provenance, sequence repair, final exact validation, and inventory support around them.
3. **Gateway, USER and yeast HR are useful but correctly remain partial**: native pydna now helps Gateway/yeast exact product generation, while USER still begins from post-USER compatible end states.
4. The biggest broadly reusable missing primitive is a **strand-level DNA end-state engine**: sticky/blunt/A-tail/other overhang, phosphate state, end modification, compatible-end ligation, tandem/concatemer/self-ligation alternatives. This single primitive unlocks much of blunt, TA, annealed-oligo, LIC/SLIC, TEDA, LCR, MASTER/MetClo and restriction rescue logic.
5. The next major shared primitive is **parental-template/background state**: DpnI/methylation-dependent cleanup, competing source plasmids, selection/counterselection and survival. This covers recurring tricks in SDM, RF, FastCloning, PIPE, CPEC, BioBrick and EFC.
6. A **staged PCR reaction graph** would fill OE-PCR, RF/megaprimer and much of CPEC without inventing duplicate PCR tools; the current pydna PCR engine should remain the physical PCR authority.
7. A **generic site-specific recombination engine** should cover Cre/lox and Bxb1 (and later Flp/FRT etc.) rather than one tool per recombinase.
8. A small **host/vector/selection compatibility registry** would capture ccdB/F′/pir/antibiotic-marker/copy-number/stability logic now repeated across Gateway, TOPO, Nimble, BioBrick, Cre and large-DNA workflows.
9. Large-DNA workflows (TAR/CATCH/recombineering) should share a **large-DNA capture/stability/QC layer** rather than separate isolated planners.
10. Synthesis now has a useful **provider-independent advisory manufacturability lint**, but provider-specific acceptance/representation remains missing.

## Important current GitHub integration problem

The latest branch has a real **restriction-tool contract mismatch**:

- `capability_registry.py` advertises `virtual_restriction_assembly` with exact cut geometry, end compatibility, methylation blockers, optional partial digest, phosphorylation state and competing products.
- The autonomous executor routes that tool to `simulate_library_restriction_assembly()` in `restriction_ligation_simulation.py` and currently **does not forward** methylation, partial-digest or phosphorylation arguments.
- The pydna restriction wrapper contains no methylation/partial-digest/phosphate state model; it has only a limited self-ligation assessment and no explicit concatemer model.
- Meanwhile the older universal `restriction_engine.py` still contains methylation/partial-digest logic, and the legacy `course_gpt.virtual_restriction_assembly()` still exposes those fields, but its docstring calls it a deprecated compatibility path.
- `published_plasmid_curriculum/config/method_support.yaml` actually reflects the current autonomous limitation more accurately: sticky-end restriction is partial and blunt-end ligation is sequence-composition-only.

**Recommended fix:** make `restriction_engine.py` the single enzyme/site/cut/end-state authority, let the pydna adapter consume its canonical digest/end objects for physical product generation, add phosphate/competitor state there, migrate the save API to the same canonical path, then delete the deprecated duplicate reaction implementation. Add an end-to-end test that calls the public tool through the autonomous executor with methylation, partial-digest and phosphorylation inputs so registry/schema drift cannot recur.

## What changed relative to the Aug-26 architecture ZIP

| Area | Aug-26 baseline | Latest integrated branch | Audit |
|---|---|---|---|
| Tool surface | 114 registered contracts; 90 active capabilities; 88 normal frontier-visible | 114 `MolecularToolName` values; capability registry is 89 base rows + 25 generated PCR/qPCR/Sanger rows | Broad capability surface preserved/expanded |
| PCR physical products | Exact PCR + intermediate chaining already strong | Native pydna PCR, PCRSource provenance, specialized PCR modes | Strong |
| Same-tube cross-template PCR | Not in Aug-26 docs | Explicit `template_pool` cross-check only for physically co-present templates | Good addition |
| Raw ORF discovery | Not prominent | Six-frame ORFs, circular-origin aware, inside `characterize_sequence` | Good addition |
| Restriction chemistry | Described as native strong capability | Universal engine exists, but autonomous pydna path dropped some advertised state inputs | **Needs P0 unification** |
| Generic reaction validator | Separate validator concepts still existed around earlier architecture | `reaction_validation.py` removed; method-specific simulators are chemistry authority | Cleaner architecture |
| Golden Gate domestication | Listed as remaining gap | `minimal_domestication` + breakpoint/overhang planning available | Mostly filled |
| Synthesis manufacturability | Listed as gap | Advisory GC/homopolymer/repeat lint exists in `detect_construct_defects` | Partial, useful |
| Gateway/yeast exact products | Supported exact profiles | Native pydna Gateway and in-vivo homology assembly adapters added | Better physical authority, still partial method coverage |
| Intermediate material | Cross-reaction chaining already present | Temporary molecular products/provenance strengthened | Strong |

## Deduplicated practical tricks and capability mapping

Legend: ✅ already supported; 🟨 partial/composable; ⚠️ current wiring/contract bug; ❌ missing deterministic primitive; 🧠 should mainly remain AI reasoning/profile; 🧪 needs empirical evidence.

### Architecture

| # | Simplified trick | Current | Existing tool/logic | If missing / next implementation |
|---:|---|---|---|---|
| 1 | **Reuse intact existing receiver/donor architecture instead of decomposing it unnecessarily**  <br><sub>Archive: Gibson; Gateway; BASIC; Nimble; synthesis</sub> | ✅ Already | Library inventory + characterize_sequence + exact source intervals + cloning skill reuse guidance | Keep as AI reasoning; no new deterministic tool. Preserve intact cassettes unless a required function is disrupted. **[Keep]** |
| 2 | **Move the physical assembly seam/boundary while keeping the same final sequence**  <br><sub>Archive: Gibson; In-Fusion; Golden Gate; OE-PCR; BASIC; BioBrick; LCR; MetClo</sub> | 🟨 Partial | Golden Gate breakpoint optimizer; exact fragment boundary selection; seamless/PCR engines | Add a generic sequence-invariant seam optimizer that searches allowed boundary windows and scores exact ambiguity/primer feasibility without changing target sequence. **[P1]** |
| 3 | **Encode short additions (sites, tags, linkers, frame/start/stop fixes) in 5′ primer tails**  <br><sub>Archive: Restriction; Gibson; CPEC; FastCloning; OE-PCR; In-Fusion</sub> | ✅ Already | design_general_pcr_primers; design_cloning_primers; method-specific pydna primer generation; exact virtual PCR | No new tool. Ensure every reaction-specific tool owns its tail geometry and re-simulates the tailed PCR product. **[Keep]** |
| 4 | **Promote an overlong primer-tail insertion into a separate assembly fragment**  <br><sub>Archive: FastCloning; CPEC; Gibson; synthesis</sub> | 🧠 Reasoning | Assembly graph + hierarchy + PCR/synthesis tools | Keep as AI route reasoning; optionally expose a non-blocking oligo-length/tractability advisory, not a hard threshold. **[P3]** |
| 5 | **Split a difficult long/repetitive/high-GC PCR fragment into smaller fragments**  <br><sub>Archive: Gibson; Nimble; CATCH; synthesis; CPEC</sub> | 🧠 + executable | build_single_construct_assembly_graph; plan_selected_method_hierarchy; PCR + seamless/Golden Gate | Add only a fragment-tractability advisory/optimizer if desired; existing tools can execute the split once the AI selects it. **[P2]** |
| 6 | **Represent a deletion as a new junction between retained flanks**  <br><sub>Archive: FastCloning; inverse PCR; SDM; OE-PCR</sub> | ✅ Already | virtual_sequence_replacement; design_inverse_pcr; design_mutagenesis_pcr; exact PCR | No new tool. **[Keep]** |
| 7 | **Fold point mutations or small edits into assembly PCR rather than a separate reaction**  <br><sub>Archive: Gibson; CPEC; In-Fusion; SDM; RF</sub> | ✅ Already | design_mutagenesis_pcr; virtual_sequence_replacement; PCR tails; exact product verification | No new tool. **[Keep]** |
| 8 | **Resolve an amino-acid mutation to the exact reference codon and minimal nucleotide change**  <br><sub>Archive: SDM; synthesis</sub> | ✅ Already | design_mutagenesis_pcr amino-acid mode + exact mutated product verification | No new tool. **[Keep]** |
| 9 | **Remove forbidden restriction/Type IIS sites with the fewest safe sequence changes**  <br><sub>Archive: Golden Gate; BASIC; MetClo; synthesis; BioBrick</sub> | ✅ Already | optimize_coding_sequence(mode=minimal_domestication) with translated/protected ranges | No new tool; extend protected-range/function evidence rather than adding another domestication engine. **[Keep]** |
| 10 | **Prefer boundary movement or method change before mutating biologically constrained sequence**  <br><sub>Archive: Golden Gate; Gibson; BioBrick; BASIC; MetClo; synthesis</sub> | 🧠 + partial optimizer | Cloning skill policy + Golden Gate breakpoint mode + minimal_domestication fallback | Generalize the breakpoint search to sequence-invariant seams; sequence mutation remains an explicit later repair. **[P1]** |
| 11 | **Track whether a restriction site is preserved, destroyed, introduced, or rendered non-recleavable at a junction**  <br><sub>Archive: Annealed oligo; restriction; BioBrick; Golden Gate</sub> | 🟨 Partial | Universal restriction mapping + exact final sequence + restriction-site annotations | Add a junction-site fate report to the canonical restriction/end-state engine; compute pre/post recognition sites and recleavability. **[P1]** |
| 12 | **Use a short oligo/duplex/bridge instead of a standalone dsDNA fragment**  <br><sub>Archive: Annealed oligo; Gibson; LCR; yeast HR; BASIC</sub> | 🟨 Partial | Exact sequence composition can represent it; current annealed-oligo method is only sequence-level | Add a generic oligo-duplex/bridge material compiler with strand sequences, annealed end state, phosphate state and intended junctions. **[P1]** |
| 13 | **Choose a hierarchy when one-pot fragment count/repeats make ordering ambiguous**  <br><sub>Archive: Gibson; MoClo; BASIC; synthesis; CATCH</sub> | ✅ after route chosen | plan_selected_method_hierarchy; plan_hierarchical_moclo; exact intermediate propagation | Keep hierarchy planning method-agnostic after AI chooses route; do not turn it into an automatic route selector. **[Keep]** |
| 14 | **Check overlap/overhang orthogonality globally, not one junction at a time**  <br><sub>Archive: Gibson; Golden Gate; USER; LCR; CPEC; BASIC</sub> | 🟨 Strong for GG/Gibson | Golden Gate overhang-set optimization; seamless alternative-order/cross-hybridization analysis | Reuse a shared junction-interaction graph for USER/LCR/BASIC and other methods instead of separate pairwise checkers. **[P1]** |
### Sequence QC

| # | Simplified trick | Current | Existing tool/logic | If missing / next implementation |
|---:|---|---|---|---|
| 15 | **Validate the exact final molecule, junctions, ORFs and intended translation after repair/assembly**  <br><sub>Archive: All methods</sub> | ✅ Already | validate_final_construct_sequence; validate_construct_identity; exact junction/translated-region checks | No new generic validator. Method-specific simulator remains chemistry authority; exact integrity checks only where needed. **[Keep]** |
| 16 | **Find annotation-independent ORFs, including circular origin-spanning ORFs**  <br><sub>Archive: Synthesis; plasmid QC; hidden-feature detection</sub> | ✅ Newly integrated | six_frame_orfs inside characterize_sequence | No new tool. Keep it annotation-independent and non-interpretive. **[Keep]** |
### PCR

| # | Simplified trick | Current | Existing tool/logic | If missing / next implementation |
|---:|---|---|---|---|
| 17 | **Simulate the exact PCR product including 5′ tails and circular-template geometry**  <br><sub>Archive: Many</sub> | ✅ Already | native pydna PCR; simulate_virtual_pcr_product; enumerate_virtual_pcr_products | No new tool. **[Keep]** |
| 18 | **Cross-check primers against other templates only when those templates are physically in the same PCR**  <br><sub>Archive: Multi-template cloning/reactions</sub> | ✅ Newly integrated | check_primer_specificity(template_pool) + same-reaction pydna cross-check | No new tool; keep disabled for ordinary single-plasmid PCR. **[Keep]** |
| 19 | **Use genome/cDNA specificity only for complex biological templates, not isolated plasmids**  <br><sub>Archive: PCR cloning vs genomic/cDNA amplification</sub> | ✅ Policy | Cloning skill + BLAST specificity backend + native exact plasmid PCR | No new tool. **[Keep]** |
### PCR/background

| # | Simplified trick | Current | Existing tool/logic | If missing / next implementation |
|---:|---|---|---|---|
| 20 | **Model parental-template carryover/removal (DpnI or equivalent) explicitly**  <br><sub>Archive: SDM; RF; FastCloning; PIPE; CPEC; BioBrick; EFC</sub> | ❌ Missing universal state | Methylation-aware restriction primitives exist but are not a parental-template workflow model | Add a parental-template/background state model: source molecule, methylation state, cleanup action, survival/selection state; output which competing templates remain possible. **[P1]** |
| 21 | **Make PCR cleanup conditional on whether by-products can also become valid cloning substrates**  <br><sub>Archive: Gibson; FastCloning; EFC; TOPO; CPEC</sub> | 🟨 Partial | enumerate_virtual_pcr_products gives alternative amplicons | Add downstream-functional-competitor classification: feed each enumerated amplicon into the selected assembly/end-state contract and flag only clonable competitors. **[P2]** |
### PCR/end state

| # | Simplified trick | Current | Existing tool/logic | If missing / next implementation |
|---:|---|---|---|---|
| 22 | **Track polymerase-generated end state: blunt vs A-tailed/other terminal additions**  <br><sub>Archive: TA; TOPO; blunt; Gibson end failures</sub> | ❌ Missing | Exact sequence PCR exists, but polymerase terminal chemistry is not a canonical material state | Add polymerase/end-generation profiles to the generic end-state engine; avoid making a separate TA-only tool. **[P1]** |
| 23 | **Check polymerase compatibility with special bases/chemistry such as dU**  <br><sub>Archive: USER; TA; proofreading-dependent methods</sub> | ❌ Missing profile | Method profile research + PCR tools | Add a versioned polymerase capability registry (dU tolerance, proofreading/end behavior) consumed by USER/end-state planning. **[P1]** |
### PCR

| # | Simplified trick | Current | Existing tool/logic | If missing / next implementation |
|---:|---|---|---|---|
| 24 | **Whole-plasmid/inverse PCR plus circularization/KLD as a complete reaction state**  <br><sub>Archive: Inverse PCR; QuikChange; SDM</sub> | 🟨 Partial | design_inverse_pcr; design_mutagenesis_pcr; virtual_sequence_replacement | Add a KLD/whole-plasmid finishing profile using the shared end-state + parental-template model; do not duplicate PCR. **[P2]** |
| 25 | **Stage overlap-extension/SOE-PCR and materialize each intermediate amplicon**  <br><sub>Archive: OE-PCR</sub> | 🟨 Design exists, simulation incomplete | design_overlap_extension_pcr + native pydna PCR building blocks | Implement as a staged reaction graph of existing pydna PCR calls, with exact intermediate products fed to the fusion-PCR stage. **[P1]** |
| 26 | **CPEC cyclic extension on whole plasmid with strand/topology and parental-template state**  <br><sub>Archive: CPEC</sub> | ❌ Missing | General PCR/sequence tools only | Build a CPEC method adapter over a generic staged-PCR/strand-state engine; keep parental-template/background in shared module. **[P2]** |
| 27 | **PIPE incomplete-extension product population and host-repair dependency**  <br><sub>Archive: PIPE</sub> | ❌ Missing | None mechanistic | Add an incomplete-extension material-state generator plus host-repair profile; likely keep as method profile until experimentally grounded. **[P3]** |
| 28 | **RF/megaprimer/MEGAWHOP two-stage PCR with megaprimer and parental template**  <br><sub>Archive: RF cloning</sub> | ❌ Missing | Mutagenesis/general PCR primitives reusable | Implement as staged PCR composition: generate megaprimer -> whole-plasmid extension -> parental-template cleanup state -> exact intended molecule check. **[P2]** |
| 29 | **PCA/oligo stitching: tile oligos, check global cross-hybridization and assemble full sequence**  <br><sub>Archive: PCA</sub> | ❌ Missing | Primer/thermo components only | Create an oligo-tiling graph with global interaction checks, then staged assembly-PCR simulation; cumulative synthesis/error model stays advisory/empirical. **[P3]** |
### Restriction/end chemistry

| # | Simplified trick | Current | Existing tool/logic | If missing / next implementation |
|---:|---|---|---|---|
| 30 | **Resolve enzyme aliases, recognition sites and exact cut geometry through one universal engine**  <br><sub>Archive: Restriction; Golden Gate; CRISPR RFLP</sub> | ✅ Core exists | restriction_engine.resolve_enzyme / scan/predict digest; pydna exact cut products | Keep one engine as source of truth; remove duplicated scanners. **[Keep]** |
| 31 | **Block digestion when the declared methylation state blocks the enzyme**  <br><sub>Archive: Restriction; BioBrick; Nimble; Golden Gate; MASTER/MetClo</sub> | ⚠️ Wiring regression | Universal restriction_engine supports it; public autonomous restriction tool advertises it | Forward methylation state into the canonical autonomous path and make the same digest object feed pydna assembly; remove the legacy parallel execution path. **[P0]** |
| 32 | **Enumerate partial-digest fragment patterns when explicitly requested**  <br><sub>Archive: Restriction; large DNA; BioBrick</sub> | ⚠️ Wiring regression | Universal restriction_engine supports partial_digest; autonomous wrapper currently drops it | Wire partial_digest through canonical executor; represent cut-subset competitor states and propagate them to competing-product reporting. **[P0]** |
| 33 | **Track 5′ phosphate state and whether ligation is chemically possible**  <br><sub>Archive: Blunt; annealed oligo; LCR; restriction</sub> | ⚠️ Wiring regression / incomplete | Legacy universal model has phosphorylation fields; public registry advertises them; current pydna wrapper does not use them | Make phosphate state part of a universal DNA-end object and enforce it before ligation; then delete legacy duplicate logic. **[P0]** |
| 34 | **Apply explicit end modifications: PNK, phosphatase, fill-in, chew-back, polishing, adaptor conversion**  <br><sub>Archive: Blunt; restriction; TA; LCR; MASTER</sub> | ❌ Missing generic primitive | Restriction cut geometry exists | Add `transform_dna_ends` over strand-level end objects. Operations should deterministically transform sequence/end chemistry; method profiles call it. **[P1]** |
| 35 | **Enumerate empty-vector self-ligation, reverse orientation and insert multimers/concatemers**  <br><sub>Archive: Blunt; restriction; TA; annealed oligo</sub> | 🟨 Partial | Current pydna restriction path has product enumeration/basic self-ligation assessment | Add explicit candidate classes and concatemer enumeration bounded by topology; avoid relying on opaque product lists. **[P1]** |
| 36 | **Support mixed-end directional strategies (sticky+blunt, asymmetric ends/phosphates)**  <br><sub>Archive: Restriction; blunt</sub> | 🟨 Partial | pydna exact end compatibility can handle some sequence geometry | Complete through universal end-state objects plus phosphate logic; report directionality and alternative orientations deterministically. **[P1]** |
| 37 | **TA/UA/GC-overhang cloning end generation and vector compatibility**  <br><sub>Archive: TA cloning</sub> | ❌ Missing | PCR + end-state core reusable once added | Implement as method profiles over the generic end-state engine: polymerase-generated insert end + activated/prepared vector end + orientation/background model. **[P2]** |
| 38 | **TOPO activated-vector chemistry and directional CACC rules**  <br><sub>Archive: TOPO</sub> | ❌ Missing | Primer design reusable | Add a TOPO vector-state/profile: activated end type, directional overhang grammar, insert-end compatibility, contaminant competition. Do not simulate topoisomerase kinetics unless grounded. **[P2]** |
| 39 | **Annealed-oligo insertion with exact duplex ends, phosphate budget and tandem-insert alternatives**  <br><sub>Archive: Annealed oligo</sub> | 🟨 Partial | virtual_restriction_assembly sequence composition only | Use oligo-duplex compiler + universal end-state/ligation engine + competitor enumeration. **[P1]** |
| 40 | **Compatible-end junctions that deliberately destroy the original recognition site**  <br><sub>Archive: Restriction; BioBrick</sub> | 🟨 Partial | Restriction compatibility + exact final sequence can prove this | Add junction-site fate output to end-state engine; no separate tool. **[P1]** |
| 41 | **Distinguish incomplete digestion, star activity, sequential-digest compatibility and reagent state**  <br><sub>Archive: Restriction</sub> | 🧠/profile + partial deterministic | Exact site/digest models; protocol/profile evidence | Keep star activity/buffer compatibility as evidence-backed method profile unless quantitative data are reliable; partial digest itself is deterministic. **[P2]** |
### Assembly methods

| # | Simplified trick | Current | Existing tool/logic | If missing / next implementation |
|---:|---|---|---|---|
| 42 | **Gibson/HiFi exact n-fragment assembly with wrong-order/self-circularization checks**  <br><sub>Archive: Gibson</sub> | ✅ Strong | virtual_n_fragment_seamless_assembly + native pydna preparation/assembly | No new chemistry tool. **[Keep]** |
| 43 | **Empirically optimize Gibson/HiFi overlap length/yield rather than only validate exact sequence**  <br><sub>Archive: Gibson; In-Fusion</sub> | 🧪 Research gap | Exact simulator + Primer3 metrics | Add only after collecting provenance-labelled empirical overlap/yield data; keep as ranking evidence, never absolute success probability. **[Research]** |
| 44 | **In-Fusion-specific overlap/vector-preparation profile**  <br><sub>Archive: In-Fusion</sub> | 🟨 Partial | Shared pydna seamless engine | Add a method profile/adapter with In-Fusion constraints while reusing the same exact overlap simulator. **[P2]** |
| 45 | **Classical LIC/SLIC chew-back polarity and processing state**  <br><sub>Archive: LIC; SLIC</sub> | 🟨 SLIC sequence-level / LIC missing | virtual_n_fragment_seamless_assembly can validate resulting homology | Use `transform_dna_ends` with T4 polymerase/dNTP processing; then feed resulting exact ends/homology to shared assembly. **[P2]** |
| 46 | **SLiCE extract/strain-dependent feasibility**  <br><sub>Archive: SLiCE</sub> | ❌ Missing + empirical | Shared homology sequence checks reusable | Add versioned extract/strain profile and keep activity as empirical feasibility evidence; exact final sequence may reuse seamless assembly. **[P3]** |
| 47 | **TEDA/T5 exonuclease processing and over-chew substrate state**  <br><sub>Archive: TEDA</sub> | ❌ Missing | Shared homology assembly can validate desired final sequence | Add T5 exonuclease end-processing profile over generic end-state engine; host repair remains method evidence. **[P2]** |
| 48 | **USER from dU-containing primer design through uracil excision/nicking to exact compatible ends**  <br><sub>Archive: USER</sub> | 🟨 Partial | plan_user_assembly + virtual_user_assembly currently start from post-USER ends | Add dU primer compiler + polymerase compatibility + deterministic USER end-generation, then reuse existing USER assembly. **[P1]** |
| 49 | **Golden Gate full Type IIS digestion/ligation, overhang graph and breakpoint/overhang optimization**  <br><sub>Archive: Golden Gate</sub> | ✅ Strong | DnaCauldron + plan_golden_gate_assembly + virtual_golden_gate_assembly + minimal_domestication | No new core tool; expand data/profiles only. **[Keep]** |
| 50 | **MoClo/GoldenBraid/GreenGate/Loop/Mobius grammar and stage-wise fusion-site optimization**  <br><sub>Archive: Hierarchical Type IIS</sub> | 🟨 Partial | plan_hierarchical_moclo + virtual_hierarchical_moclo + current grammar registry | Add more versioned grammar profiles and stage-wise optimization without hard-coding biological part names. **[P2]** |
| 51 | **Gateway BP/LR and MultiSite exact recombination from complete att-bearing source molecules**  <br><sub>Archive: Gateway</sub> | 🟨 Partial but native backend exists | native pydna gateway_assembly; plan/virtual Gateway; MultiSite tools | Finish public input normalization, att compatibility/ordering matrix, ccdB/frame checks; remove string-composition fallback once complete-source path covers needed cases. **[P1]** |
| 52 | **Cre/lox, Bxb1 and other non-Gateway site-specific recombination topology**  <br><sub>Archive: Bxb1; Cre/UPS</sub> | ❌ Missing | Exact sequence + inventory tools reusable | Build one generic recombinase engine with site family, orientation, product topology, directionality-factor/profile and scar/product enumeration; add Cre/Bxb1 profiles. **[P1]** |
| 53 | **BASIC/MODAL/PaperClip linker-addressed assembly and reusable linkers**  <br><sub>Archive: BASIC</sub> | ❌ Missing | Inventory + PCR + generic sequence tools | Build linker-library/grammar profile on top of oligo-duplex + junction interaction graph; keep methylation state in shared end-state engine. **[P2]** |
| 54 | **BioBrick/3A/BglBrick/BioFusion prefix-suffix grammar, scar/frame and selection logic**  <br><sub>Archive: BioBrick</sub> | ❌ Missing | Restriction engine + inventory reusable | Implement a standard grammar/profile and selection-state compiler; exact digest/ligation remains canonical restriction engine. **[P2]** |
| 55 | **LCR bridge-oligo design, nick geometry and cross-ligation**  <br><sub>Archive: LCR</sub> | ❌ Missing | Primer/thermo and future oligo bridge primitive reusable | Create bridge-oligo compiler + global interaction graph + nick/ligation end-state model. **[P2]** |
| 56 | **FEN1/SureVector flap substrate processing**  <br><sub>Archive: SureVector/FEN1</sub> | ❌ Missing | PCR/overlap tools reusable | Add a FEN substrate profile over shared junction/strand-state representation; do not make a wholly separate planner. **[P3]** |
| 57 | **Nimble SfiI vector architecture/adaptor routing**  <br><sub>Archive: Nimble</sub> | ❌ Missing | Restriction engine + inventory + PCR reusable | Add Nimble profile: SfiI scan, destination-frame/adaptor grammar, ccdB/marker compatibility and multi-site routing. **[P3]** |
| 58 | **Enzyme-free cloning heteroduplex/stagger-tail assembly**  <br><sub>Archive: EFC</sub> | ❌ Missing | PCR + oligo/overlap primitives reusable | Represent long-primer/short-primer products as strand/end states; compile heteroduplex products and wrong-product alternatives. **[P3]** |
| 59 | **Bacterial in-vivo assembly / IVA / AQUA / FastCloning host-repair joining**  <br><sub>Archive: IVA/AQUA; FastCloning</sub> | ❌ Missing | Exact PCR fragments exist | Reuse a generic in-vivo homology assembly product engine but add E. coli host-genotype/linear-DNA survival profile; do not reuse yeast label/status semantics. **[P2]** |
| 60 | **Lambda Red/RecET recombineering with strand/MMR, selection and marker lifecycle**  <br><sub>Archive: Recombineering</sub> | ❌ Missing | Alignment, PCR, exact edit reconstruction reusable | Add recombineering profile + homology-arm compiler + selection/counterselection state; keep repair-efficiency predictions empirical unless validated. **[P2]** |
| 61 | **Yeast homologous-recombination exact DNA product**  <br><sub>Archive: Yeast HR</sub> | 🟨 Partial/strong sequence layer | native pydna in_vivo_assembly via plan_yeast_assembly / virtual_yeast_assembly | Keep exact DNA joining; add yeast host/vector maintenance, repeat/rearrangement and recovery profiles separately. **[P2]** |
| 62 | **TAR/CATCH large-DNA capture boundary, vector architecture and stability**  <br><sub>Archive: TAR; CATCH</sub> | ❌ Missing | CRISPR guide tools, alignment, inventory and yeast HR primitives reusable | Create large-DNA capture planner: boundary/hook uniqueness, capture-vector architecture, large-DNA material state, host/recovery and structural-QC plan. CATCH can add guide/cut boundary generation. **[P2]** |
| 63 | **MASTER/MetClo methylation-assisted Type IIS / tailorable-end methods**  <br><sub>Archive: MASTER; MetClo</sub> | 🟨 Reusable core, method missing | Universal restriction methylation model + Golden Gate/MoClo + PCR | After P0 restriction wiring, implement only method-specific methylated-primer/adaptor grammar and staged state transitions. **[P3]** |
### Operations/inventory

| # | Simplified trick | Current | Existing tool/logic | If missing / next implementation |
|---:|---|---|---|---|
| 64 | **Check ccdB/F′/pir/antibiotic-marker/host compatibility and selection logic before choosing a route**  <br><sub>Archive: Gateway; TOPO; Nimble; Cre/UPS; BioBrick</sub> | 🟨 Reasoning from annotations | Library metadata/annotations + cloning biological reasoning | Add a small versioned host/vector/selection compatibility registry; return factual compatibility, not route choice. **[P1]** |
| 65 | **Use low-copy/stable/recombination-reduced propagation context for large/repetitive/toxic constructs**  <br><sub>Archive: Gibson; CATCH; synthesis; yeast/TAR</sub> | 🧠 + missing registry | Biological reasoning only | Add host/vector maintenance facts to same compatibility registry; do not create a separate cloning tool. **[P2]** |
| 66 | **Reuse pre-linearized vectors, verified entry clones and validated intermediates**  <br><sub>Archive: Gibson; Gateway; Nimble; synthesis; BASIC</sub> | ✅ Mostly | Library inventory + exact intermediate/temporary-product provenance | Extend inventory physical-state metadata for prepared materials if needed (linearized, digested, methylated, phosphorylated) rather than new tools. **[P1]** |
| 67 | **Separate assembly failure from transformation/propagation failure**  <br><sub>Archive: Gibson; In-Fusion; blunt; MetClo; CATCH</sub> | 🧠/troubleshooting | method-specific exact simulator + troubleshoot_experiment | Keep as reasoning/troubleshooting; optional host/propagation profiles improve evidence. **[Keep]** |
| 68 | **Use selection/counterselection/dropout/split-marker logic to suppress wrong products**  <br><sub>Archive: Annealed oligo; BASIC; BioBrick; Gateway; EFC; LCR</sub> | 🟨 Partial | Annotations/inventory + PCR discrimination + exact candidate products | Add a generic selection-state evaluator that maps candidate products to selectable phenotypes/host constraints. **[P1]** |
| 69 | **Treat molarity/molecule count—not DNA mass alone—as the quantity relevant to fragment/oligo ratios**  <br><sub>Archive: Annealed oligo; blunt; CPEC; LCR</sub> | ✅ Basic computation / protocol layer | Molecular weight arithmetic can be deterministic; protocol generator | Add a small shared DNA molarity calculator only if not already exposed; no method-specific tool. **[P3]** |
| 70 | **Treat reagent stock/buffer/kit freshness and handling as evidence, not sequence geometry**  <br><sub>Archive: Restriction; BASIC; TOPO; SLiCE; TEDA</sub> | 🧪 Profile/troubleshooting | build_method_profile; retrieve evidence; troubleshoot_experiment | Store provenance/versioned reagent constraints in method profiles; never hard-code anecdotal forum heuristics as deterministic blockers. **[Keep]** |
| 71 | **Compare route burden (PCR count, stages, special reagents, transformations) without automating biological route selection**  <br><sub>Archive: Cross-method archive</sub> | ❌ Missing lightweight estimator | Assembly graph can count stages after route is defined | Optional route-burden estimator over AI-proposed candidate routes; transparent counts only, no opaque weighted “best method” score. **[P2]** |
| 72 | **Switch methods when the special chemistry adds no value or a different interface removes the bottleneck**  <br><sub>Archive: TOPO; Nimble; Gateway; SLIC; TEDA; BASIC</sub> | 🧠 Should remain AI reasoning | Cloning skill method-choice policy + deterministic method evidence | Do not add a deterministic router. Let AI compare bounded evidence and use method simulators as feasibility authorities. **[Keep]** |
### Synthesis/QC

| # | Simplified trick | Current | Existing tool/logic | If missing / next implementation |
|---:|---|---|---|---|
| 73 | **Provider-independent advisory synthesis lint for GC extremes, homopolymers and repeats**  <br><sub>Archive: De-novo synthesis</sub> | ✅ Newly integrated advisory | detect_construct_defects.manufacturability_lint | Update method-support metadata to acknowledge advisory lint; keep non-blocking unless selected provider says otherwise. **[P0 metadata]** |
| 74 | **Provider-specific synthesis acceptance/representation choice and boundary optimization**  <br><sub>Archive: De-novo synthesis</sub> | ❌ Missing | DNA Chisel/minimal domestication + order package + advisory lint | Add provider adapters/profile snapshots + representation compiler (oligo/gBlock/clonal/etc.) + boundary search; never silently mutate protected biology. **[P2]** |
| 75 | **Detect bacterial toxicity/cryptic expression or instability without confusing it with synthesis difficulty**  <br><sub>Archive: Synthesis; large/repeat constructs</sub> | 🟨 Mostly reasoning | ORF scan + annotations + host reasoning | Add only evidence-backed host-expression/stability warnings; avoid speculative toxicity scoring until trained/validated. **[Research/P3]** |
| 76 | **Whole-plasmid/long-read structural validation, especially for large or repetitive constructs**  <br><sub>Archive: Synthesis; CATCH; TAR; PSA</sub> | 🟨 Partial | validate_construct_identity handles reads/junctions; Sanger walking | Add minimap2-class long-read alignment/structural-variant mode and large-clone validation plan; PFGE remains protocol/QC planning. **[P2]** |
### Libraries

| # | Simplified trick | Current | Existing tool/logic | If missing / next implementation |
|---:|---|---|---|---|
| 77 | **Pooled/combinatorial/saturation library representation and coverage-aware assembly**  <br><sub>Archive: BASIC; PCA; SDM; Golden Gate; annealed oligo</sub> | ❌ Explicitly outside current single-construct model | Single-construct tools can validate individual variants only | Requires a separate variant-set/library data model, population representation metrics and library-aware assembly planning. Do not bolt it onto single-construct graph. **[Later]** |

## 36-method coverage summary

| Method report | Current status | Existing support | Main missing piece |
|---|---|---|---|
| Annealed oligo insertion | 🟨 Partial | virtual_restriction_assembly + primer/sequence tools | Needs oligo-duplex/end-state/phosphate/tandem-insert model. |
| BASIC assembly | ❌ Missing method layer | PCR + inventory + restriction pieces reusable | Add linker grammar/library + global linker interaction + methylated hierarchy profile. |
| BioBrick / 3A assembly | ❌ Missing method layer | Universal restriction engine reusable | Add standard prefix/suffix/scar/frame grammar + selection-state logic. |
| Blunt-end ligation | 🟨 Partial / current contract drift | pydna restriction products + universal restriction core | Finish phosphate/end-state/orientation/concatemer model and wire advertised arguments. |
| Bxb1 serine-integrase cassette exchange | ❌ Missing | Sequence/inventory/alignment reusable | Generic recombinase topology engine + Bxb1 site/orientation/profile. |
| CPEC | ❌ Missing mechanistic layer | PCR and exact sequence primitives reusable | Staged cyclic-extension/strand-state adapter + parental-template model. |
| Cre/lox Univector/Creator | ❌ Missing | Sequence/inventory reusable | Same generic recombinase engine + Cre/lox site compatibility and topology profile. |
| CRISPR-assisted DNA capture / CATCH | ❌ Missing | CRISPR guide/off-target + alignment reusable | Large-DNA capture planner + cut-boundary/hook/vector/stability/QC state. |
| De-novo synthetic construction | 🟨 Partial | optimize_coding_sequence + detect_construct_defects lint + build_order_package | Provider acceptance/representation/boundary adapters still missing. |
| Enzyme-free cloning (EFC) | ❌ Missing | PCR/overlap/thermo pieces reusable | Heteroduplex/strand end-state compiler + wrong-product enumeration. |
| FastCloning | ❌ Missing method mechanism | Exact PCR products reusable | E. coli in-vivo repair/host profile + parental-background model. |
| FEN1 / SureVector | ❌ Missing | PCR/overlap tools reusable | FEN flap/substrate state adapter over shared strand/junction model. |
| Gateway cloning | 🟨 Partial | native pydna Gateway + plan/virtual Gateway + MultiSite | Complete input normalization, att matrix, ccdB/frame/selection checks; retire fallback composition. |
| Gibson assembly | ✅ Strong | native pydna n-fragment seamless assembly | Only empirical yield/overlap optimization remains research. |
| Golden Gate assembly | ✅ Strong | DnaCauldron + GG planner/optimizer + minimal domestication | Expand grammar/data; empirical fidelity remains soft evidence. |
| In-Fusion cloning | 🟨 Partial | shared pydna seamless engine | Method-specific overlap/vector-prep profile. |
| In-vivo E. coli assembly / IVA / AQUA | ❌ Missing | PCR fragments reusable | Generic bacterial in-vivo homology engine + host-genotype/linear-DNA survival profile. |
| Ligase cycling reaction (LCR) | ❌ Missing | Primer/thermo pieces reusable | Bridge-oligo compiler + nick/ligation state + global interaction graph. |
| MASTER methylation-assisted tailorable ends | 🟨 Core pieces only | restriction methylation core + PCR | Method-specific modified-base/adaptor/end-state grammar after restriction P0 fix. |
| MetClo methylase-assisted hierarchical Type IIS | 🟨 Partial core | hierarchical MoClo + methylation restriction primitives | Add MetClo adaptor/hierarchy/state profile; current methylation wiring must first be fixed. |
| Nimble Cloning | ❌ Missing | restriction + PCR + inventory reusable | SfiI destination/adaptor grammar + ccdB/marker/host checks. |
| Overlap-extension / SOE-PCR | 🟨 Design only | design_overlap_extension_pcr + pydna PCR | Stage exact primary amplicons and fusion PCR as reaction graph. |
| Pairwise Selection Assembly (PSA) | ❌ Missing | restriction/selection primitives reusable | Hierarchy + selective ligation/phosphate/methylation + false-positive topology profile. |
| PIPE cloning | ❌ Missing | PCR reusable | Incomplete-extension product population + host-repair + parental-template state. |
| Polymerase cycling assembly (PCA) | ❌ Missing | Primer/thermo/sequence optimization reusable | Oligo tiling + global hybridization graph + staged assembly PCR. |
| Lambda Red / RecET recombineering | ❌ Missing | alignment/PCR/edit reconstruction reusable | Homology compiler + host/selection/MMR profile + marker lifecycle. |
| Restriction-ligation cloning | ⚠️ Partial due latest wiring mismatch | pydna restriction path + universal restriction engine | Unify methylation/partial digest/phosphorylation/competitor logic into canonical autonomous path; remove duplicate legacy engine. |
| RF cloning / megaprimer | ❌ Missing | mutagenesis/general PCR reusable | Two-stage megaprimer reaction graph + parental-template cleanup state. |
| Site-directed mutagenesis | 🟨 Strong sequence design, partial reaction chemistry | design_mutagenesis_pcr + exact sequence replacement | Whole-plasmid/KLD/parental-template finishing model still missing. |
| SLIC / LIC | 🟨 Partial | shared seamless assembly validates final homology product | Add T4-polymerase chew-back/end-state/polarity and SLIC host-repair profile. |
| SLiCE | ❌ Missing method layer | homology sequence checks reusable | Extract/strain activity profile + exact substrate/homology validation. |
| TA cloning | ❌ Missing | PCR + future end-state core reusable | A-tail generation/vector end-state/orientation/background model. |
| TEDA | ❌ Missing | shared homology assembly reusable | T5 end-processing state + substrate/host repair profile. |
| TOPO cloning | ❌ Missing | Primer3/PCR reusable | Activated-vector/end chemistry + directional CACC/vector-purpose profile. |
| USER cloning | 🟨 Partial | plan_user_assembly + virtual_user_assembly | Add dU-primer/polymerase/excision/nicking end-generation before current post-USER assembly. |
| Yeast HR / TAR cloning | 🟨 Yeast HR partial; TAR missing | native pydna in_vivo_assembly for exact yeast-HR product | Add host/vector/rearrangement/recovery profile; TAR hook/capture/large-DNA layer. |

## Recommended implementation order

### P0 — fix what is already claimed

1. **Unify the restriction path end-to-end.** Forward methylation, partial-digest and phosphorylation through the autonomous public tool; make one canonical restriction/end-state object feed both API and pydna product generation.
2. **Delete the duplicate deprecated restriction reaction path after migration.** Compatibility can be preserved at the API schema level without preserving a second chemistry engine.
3. **Add registry ↔ executor contract tests.** For every advertised argument, verify it reaches the implementation or is rejected explicitly. Add specific competing-product tests for blunt/restriction cases.
4. **Update method-support metadata.** Restriction support should match the fixed implementation; de-novo synthesis should explicitly mention the advisory manufacturability lint.

### P1 — highest-leverage universal capabilities

5. **Universal DNA end-state + end-transformation engine.** One strand-level representation for cut geometry, overhang, phosphate and transformations (PNK/phosphatase/fill/chew/A-tail/USER-generated ends).
6. **Parental-template/background + selection-state model.** DpnI/methylation cleanup, surviving source templates, empty-vector/background candidates and selection/counterselection compatibility.
7. **Staged PCR reaction graph.** Compose current pydna PCR to implement OE-PCR first, then RF/megaprimer and CPEC adapters.
8. **Generic recombinase topology engine.** Cre/lox + Bxb1 profiles first; site family, orientation, topology and exact products are generic.
9. **Host/vector/selection compatibility registry.** ccdB/F′/pir, antibiotic-marker orthogonality, maintenance/copy/stability facts.
10. **Oligo duplex/bridge compiler + shared junction interaction graph.** Reuse for annealed oligos, LCR, BASIC, USER and selected yeast/Gibson bridge tricks.

### P2 — valuable method layers built on the primitives

- TA/TOPO profiles; LIC/SLIC/TEDA end-processing profiles; Gateway input/att/selection completion; MoClo grammar expansion; bacterial in-vivo assembly; recombineering; large-DNA TAR/CATCH; provider-specific synthesis adapters; long-read structural QC.

### Keep as AI reasoning, not deterministic tools

- “Switch methods when this chemistry adds no value.”
- “Reuse a verified plasmid/intermediate instead of PCR when practical.”
- “Separate assembly failure from transformation/propagation failure.”
- “Choose a low-copy/stable host for difficult constructs” until host facts are supplied by the compatibility registry.
- “Split a difficult fragment” or “promote a long primer insert to a fragment.” Existing exact tools can execute these decisions; hard-coded thresholds would be brittle.

## What I would *not* implement

- 36 separate top-level method tools.
- A second generic biological/reaction validator duplicating pydna/DnaCauldron/method-specific chemistry.
- A fixed method-ranking score that decides the route before the AI evaluates inventory and biology.
- Hard-coded anecdotal forum conditions as blockers. Put them in sourced/versioned method profiles or troubleshooting evidence.
- Absolute “success probability” scores without an experimentally validated dataset.

## Source inventory checked

Pre-update ZIP:
- `LabOS_Cloning_Strategy_Taxonomy_and_Tool_Coverage_updated_2026-08-26.md`
- `LabOS_Molecular_Capability_Expansion_Plan_updated_2026-08-26.md`
- `LabOS_Tools_and_Softwares_capability_expanded_updated_2026-08-26.md`
- `Molecular_AI_System_Architecture_updated_2026-08-26.md`
- `addgene_training_curriculum_architecture_updated_2026-08-26.md`

36 practical-reasoning reports:
- Annealed oligo insertion
- BASIC assembly
- BioBrick / 3A assembly
- Blunt-end ligation
- Bxb1 serine-integrase cassette exchange
- CPEC
- Cre/lox Univector/Creator
- CRISPR-assisted DNA capture / CATCH
- De-novo synthetic construction
- Enzyme-free cloning (EFC)
- FastCloning
- FEN1 / SureVector
- Gateway cloning
- Gibson assembly
- Golden Gate assembly
- In-Fusion cloning
- In-vivo E. coli assembly / IVA / AQUA
- Ligase cycling reaction (LCR)
- MASTER methylation-assisted tailorable ends
- MetClo methylase-assisted hierarchical Type IIS
- Nimble Cloning
- Overlap-extension / SOE-PCR
- Pairwise Selection Assembly (PSA)
- PIPE cloning
- Polymerase cycling assembly (PCA)
- Lambda Red / RecET recombineering
- Restriction-ligation cloning
- RF cloning / megaprimer
- Site-directed mutagenesis
- SLIC / LIC
- SLiCE
- TA cloning
- TEDA
- TOPO cloning
- USER cloning
- Yeast HR / TAR cloning

Machine-readable companion files:
- `LabOS_cloning_tricks_capability_matrix_2026-09-02.csv` — 77 deduplicated trick/capability rows.
- `LabOS_36_method_coverage_2026-09-02.csv` — one row per practical-reasoning report.
- `all_36_structured_tricks.tsv` — raw structured trick headings extracted from the archive (860 rows).