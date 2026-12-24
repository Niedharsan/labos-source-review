# MetClo — scientific reference

This is imported scientific knowledge, not an executable workflow. The persistent scientist interprets the objective, chooses methods and designs, evaluates exceptions, and reviews evidence. Preserve supplied design values.

Source report: `reports/method_metclo-methylase-assisted-hierarchical-type-iis_practical_reasoning.md` (SHA256 `f70b62dfdf3d0e5f64a317bcabab003157273fd5f14d4b4f2cade36f561d3bd0`). Research date: 2026-09-02.
The 24 practical observations are retrieved separately with `filters={"method_id":"metclo-methylase-assisted-hierarchical-type-iis","facet":"observation"}`.
Source grades/confidence and citations are inherited from the provided synthesis; primary documents have not been independently reverified by this import.

## Scope

MetClo is a Type IIS restriction-ligation system whose distinctive feature is **methylation-switching of selected recognition sites**. A single Type IIS restriction enzyme can therefore be reused across multiple hierarchy levels.

The canonical BsaI implementation uses:

- ordinary **unmethylated BsaI sites** around donor fragments so they are cut during the current assembly;
- **methylation-switchable BsaI sites** in the acceptor vector whose BsaI recognition sequence overlaps a recognition sequence for the M.Osp807II methylase;
- propagation of that acceptor in a **DH10B-M.Osp807II** strain so the outer sites are methylated and protected from BsaI during the current round;
- transformation of the completed plasmid into ordinary *E. coli*, where the next generation of plasmid DNA loses the M.Osp807II-specific methylation and the same outer BsaI sites become cuttable for the next assembly round.

The original paper also developed corresponding systems for:

- **BsaI + M.Osp807II**;
- **BpiI + M2.NmeMC58II**;
- **LguI + M.XmnI**.

MetClo therefore changes the state of a restriction site **without changing its nucleotide sequence**.

The central practical question is:

> Can methylation state be used as temporary routing metadata so that one Type IIS enzyme performs both the current assembly and the release of the completed intermediate in a later round?

## Canonical mechanism

A MetClo assembly vector carries two classes of sites for the **same Type IIS enzyme**:

1. **Inner always-cuttable sites**, typically flanking a LacZα dropout cassette.
2. **Outer methylation-switchable sites**, positioned closer to the vector backbone and engineered to overlap the switch methylase recognition sequence.

During vector preparation in the methylase-expressing strain:

- outer sites become methylated and resistant to the Type IIS enzyme;
- inner sites remain unmethylated and cuttable.

During the assembly reaction:

- donor plasmids release their inserts through unmethylated Type IIS sites;
- the acceptor releases LacZα through its inner sites;
- matching 4-nt cohesive ends ligate the donor fragments into the acceptor;
- the methylated outer sites survive the reaction.

After the product is transformed into ordinary *E. coli* lacking the switch methylase:

- plasmid replication produces DNA without the switch methylation;
- the flanking outer sites are again susceptible to the same Type IIS enzyme;
- the assembled insert can be released for another hierarchy round.

MetClo therefore uses **epigenetic state to distinguish “cut now” from “cut next round.”**

## Hidden constraints

1. **The nucleotide sequence alone does not determine whether a MetClo Type IIS site is active.**
2. **Host propagation history is part of plasmid identity.**
3. **An acceptor prepared in the wrong strain can have the correct sequence but the wrong methylation state.**
4. **Donor plasmids must generally be unmethylated at the release sites during the assembly round.**
5. **Accidentally propagating donors in the switch-methylase strain can protect sites that need to be cut.**
6. **A correctly assembled intermediate must normally be propagated in ordinary cells before its outer sites can be used for next-round release.**
7. **The classic method therefore intentionally alternates methylated acceptor preparation and unmethylated product propagation.**
8. **MetClo reduces, but does not eliminate, internal Type IIS site domestication.** Internal sites for the single enzyme used in the donor fragments remain problematic.
9. **Using only one enzyme reduces the number of forbidden-site families relative to multi-enzyme MoClo.**
10. **LguI's longer recognition sequence gives a lower expected internal-site burden than six-base Type IIS systems.**
11. **BsaI is the most interoperable MetClo implementation because it is compatible with many existing Golden Gate/MoClo part libraries.**
12. **Interoperability requires matching overhang grammar, not merely using BsaI.**
13. **The standard MetClo vector set encodes Start, Middle and End adaptor classes that determine next-round release geometry.**
14. **Choosing the wrong adaptor class may produce a correct current plasmid that is awkward or impossible to route into the intended next round.**
15. **Overhang identities still obey ordinary Golden Gate fidelity constraints.**
16. **Repeated, palindromic or cross-compatible 4-nt overhangs can create wrong-order products.**
17. **LacZα dropout is a screening layer, not proof of exact assembly.**
18. **Antibiotic marker and origin choice are part of hierarchy planning, especially for large constructs.**
19. **Large MetClo products can suffer dramatically lower transformation recovery even when the ligation itself is correct.**
20. **The original 218-kb demonstration required low-copy/F-origin BAC-like backbones and electrocompetent cells in the large-DNA stages.**
21. **The apparent white-colony fraction fell sharply for the 218-kb final stage because large recombinant molecules transformed less efficiently than small residual vector.**
22. **Large-product structural validation must go beyond junction PCR.**
23. **The original workflow requires special methylase-expressing *E. coli* strains—an inventory/operations burden.**
24. **Current 2025–2026 UniClo work shows that recombinant switch methylase can perform the acceptor methylation in vitro, bypassing the need to grow every acceptor in a special strain.**
25. **Classic MetClo cannot protect arbitrary internal BsaI sites in donor payloads; UniClo adds targeted methylation-protection to solve that larger sequence-constraint problem.**
26. **Methylase choice is enzyme-specific. M.Osp807II/BsaI logic cannot be copied directly to BpiI or LguI.**
27. **Methylation-switchable recognition-site design must keep the methylase-overlap sequence outside the intended 4-nt adaptor code so routing freedom is preserved.**
28. **A switch methylase must block the selected site strongly enough without broadly methylating sites that need to remain cuttable.**
29. **MetClo is still a ligation-based Type IIS method; GC, repeats, toxicity and host instability can limit the construct independently of methylation switching.**
30. **If the project is only one assembly round, the methylation infrastructure may provide little benefit over ordinary Golden Gate.**

## Route-enabling modifications

- Convert an existing BsaI Golden Gate/MoClo part library into a MetClo hierarchy without changing every donor part.
- Choose BsaI when interoperability with existing libraries matters most.
- Choose LguI when reducing internal-site domestication is more important than reuse of BsaI libraries.
- Choose the Start/Middle/End acceptor based on how the completed intermediate should enter the next round.
- Prepare frequently reused acceptors in bulk in the methylase strain and treat methylation state as qualified inventory.
- Verify acceptor methylation by diagnostic digestion before committing valuable donor libraries.
- Recover a wrongly unmethylated acceptor by remethylating it in the correct host rather than rebuilding the plasmid.
- Recover a wrongly methylated donor by retransformation/propagation in ordinary *E. coli*.
- Domesticate only the internal sites for the single chosen Type IIS enzyme, not the extra site family required by conventional MoClo hierarchy.
- Move part boundaries to avoid difficult internal sites before recoding functional sequence.
- Design a new MetClo acceptor whose adaptor overhangs match an existing species-specific Golden Gate grammar.
- Use low-copy/BAC-like acceptors once intermediates become large.
- Build large DNA in balanced groups instead of strict serial addition.
- Plan the release route of every intermediate before its current-round assembly.
- Use in-vitro recombinant M.Osp807II methylation when strain switching is the main operational burden.
- Upgrade to UniClo if arbitrary internal BsaI sites or scarless hierarchy—not merely single-enzyme hierarchy—become essential.
- Switch back to ordinary Golden Gate/MoClo for one-round constructs where methylation adds no value.
- Switch final large-DNA joining to yeast/Gibson/TAR if transformation/ligation—not enzyme-family compatibility—becomes limiting.

## Hybrid strategies

### Existing MoClo parts + MetClo acceptors
Reuse BsaI-formatted parts but route higher-order intermediates through methylation-switchable MetClo vectors.

### PCR/synthesis + MetClo
Use high-fidelity PCR or synthesis only for new parts or site domestication; retain standard Type IIS overhang grammar afterward.

### MetClo + large-DNA low-copy hierarchy
Move first-round products into F-origin/BAC-like acceptors as construct size increases.

### MetClo + in-vitro switch methylation
Use recombinant M.Osp807II to methylate outer BsaI sites directly rather than growing acceptors in DH10B-M.Osp807II.

### MetClo → UniClo
Preserve methylation-switching logic but add in-vitro targeted protection of internal donor BsaI sites and scar-trimming vector design.

### MetClo + conventional Golden Gate
Use ordinary BsaI assembly for simple/leaf-level modules and reserve MetClo only for hierarchy levels where same-enzyme re-release is valuable.

### MetClo + Gibson/yeast assembly
Assemble sequence-verified MetClo intermediates by homology for a final very-large-DNA step when transformation/ligation becomes the weak layer.

## Failure / rescue

| Observed failure | Likely causes | Distinguishing checks | Rescue |
|---|---|---|---|
| Acceptor backbone is cut apart | outer switchable sites not methylated | diagnostic BsaI digest | reprepare in methylase strain or methylate in vitro |
| Donor insert will not release | donor release sites accidentally methylated | donor BsaI digest | propagate donor in ordinary host |
| Current assembly works but next-round release fails | intermediate still methylated or wrong adaptor class | digest product from ordinary vs methylase host | propagate in normal cells; rebuild with correct Start/Middle/End geometry |
| High blue-colony background | inner-site digestion/ligation failure | vector-only reaction; digest QC | fresh acceptor/enzyme/ligase; validate methylation separately |
| White colonies wrong | overhang cross-talk / wrong donor order | junction map | redesign 4-nt grammar |
| New native part cannot enter system | internal chosen-enzyme site | restriction scan | domesticate; move boundary; choose LguI/UniClo |
| BsaI library not directly compatible | overhang grammar mismatch | compare 4-nt syntax | build compatible acceptor adaptors |
| Large stages yield few colonies | transformation and plasmid-size burden | intact large-plasmid transformation control | low-copy vector; electrocompetent cells; hierarchy |
| Large clone has rearrangements | repeats/toxicity/unstable backbone | long-read/restriction map | stable host; lower copy; alternate final method |
| Special strain unavailable | classic in-vivo methylation dependency | inventory audit | current Addgene strain; in-vitro M.Osp807II/UniClo route |

## Reagent / inventory knowledge

- The **MetClo DNA Assembly Kit remains available from Addgene in 2026** and contains 48 vectors plus the three methylase-expressing strains used for BsaI, BpiI and LguI implementations.
- **DH10B-M.Osp807II** is independently available from Addgene and carries the M.Osp807II methylase/zeocin cassette integrated at the arsB locus.
- The classic BsaI vector set includes different **origins, antibiotic markers and Start/Middle/End adaptor identities**.
- Methylation state should be recorded alongside plasmid sequence, concentration and host strain in inventory.
- A sequence-identical acceptor prepared in normal DH10B is functionally different from one prepared in DH10B-M.Osp807II.
- Current EcoFlex extension resources reuse MetClo-derived entry vectors and explicitly require DH10B-M.Osp807II propagation, demonstrating ongoing practical use of the strain-switching concept.
- Modern UniClo resources deposit recombinant switch methylase **M.Osp807II** and nonswitchable BsaI methylases at Addgene, providing an in-vitro route to methylation control.
- For very large products, low-copy F-origin or p15A-style backbones and high-quality electrocompetent cells become enabling inventory rather than optional optimizations.

## Pre-experiment predictors

1. **Methylation-state registry.** Store propagation host, methylase identity, last methylation-sensitive digest and intended role for every MetClo plasmid.
2. **Switchable-versus-always-cuttable site classifier.** Annotate each Type IIS site as methylation-switchable, always cuttable, protected by another strategy, or ordinary internal payload site.
3. **Host-route simulator.** For every plasmid, specify whether it must be grown in the switch-methylase strain or ordinary *E. coli* before the current and next assembly step.
4. **Single-enzyme domestication scan.** Search the entire donor/intermediate set for internal sites of only the chosen MetClo enzyme unless another planned method imposes additional constraints.
5. **Enzyme-choice comparator.** Compare BsaI, BpiI and LguI by actual internal-site count, library compatibility, reagent availability and overhang syntax.
6. **Overhang-fidelity matrix.** Score every four-base junction for intended ligation and cross-ligation against all other ends in the reaction.
7. **Adaptor-class compiler.** Map Start/Middle/End vector choice to the overhangs that the completed intermediate will expose after next-round release.
8. **Hierarchy optimizer.** Compare multiplicative/balanced hierarchy against linear addition according to part availability, intermediate size and number of cloning rounds.
9. **Intermediate exit planner.** Require a valid next-round release identity before accepting a current-round vector.
10. **Antibiotic-routing model.** Track markers on donors, intermediates and acceptors to identify parental plasmids capable of surviving selection.
11. **Origin/copy-number planner.** Escalate to p15A/F-origin or BAC-like acceptors as construct size and instability risk grow.
12. **Large-DNA transformation predictor.** Separate expected plasmid assembly from competent-cell uptake as final size increases.
13. **Dropout-background model.** Enumerate LacZ-positive parent vector, LacZ-negative wrong assemblies and correct constructs separately.
14. **Library-syntax interoperability check.** Verify actual four-base grammar when importing BsaI parts from EcoFlex/MoClo/plant/yeast systems.
15. **Part-boundary optimizer.** Move fragment boundaries before proposing biologically costly domestication.
16. **In-vitro methylation feasibility check.** Determine whether recombinant M.Osp807II can replace special-strain propagation for the current acceptor.
17. **UniClo escalation flag.** If immutable internal BsaI sites or hierarchy scars are the dominant constraints, compare UniClo before extensive recoding.
18. **PCR-provenance map.** Record which donor parts or acceptors were newly amplified versus preserved as sequence-verified plasmids.
19. **Large-construct validation planner.** Scale from junction Sanger sequencing to restriction-map, whole-plasmid or long-read structural validation as size grows.
20. **Method-portability check.** Recompile the same verified intermediate set for ordinary Golden Gate, MetClo, UniClo, Gibson/HiFi or yeast/TAR while preserving existing physical inventory wherever possible.

## Things an AI might overlook

- **A MetClo plasmid's functional identity includes methylation state, not only nucleotide sequence.**
- **The same acceptor sequence can be protected or cuttable solely because it was prepared in a different host.**
- **Donor and acceptor plasmids intentionally require opposite methylation states during one assembly round.**
- **A correct current assembly can still be poorly designed if its next-round release overhangs are wrong.**
- **Start/Middle/End vectors are future-routing devices, not merely alternative destination backbones.**
- **MetClo reduces forbidden-site burden by reducing the number of Type IIS enzyme families in the hierarchy; it does not make internal sites for the chosen enzyme disappear.**
- **BsaI's main advantage is ecosystem compatibility, whereas LguI's main advantage is lower expected site frequency.**
- **Four-base overhang fidelity remains ordinary Golden Gate physics; methylation does not solve bad overhangs.**
- **LacZ dropout is only a screen.**
- **Large-product colony loss can be primarily a transformation-size problem.**
- **A low-copy backbone can be a route-enabling change independent of restriction chemistry.**
- **Antibiotic marker routing can suppress parental background across hierarchy levels.**
- **Methylation-switching can be repaired by changing plasmid propagation host without changing sequence.**
- **Current UniClo work proves switch methylation can be moved in vitro, bypassing the special-strain step when that is the main burden.**
- **UniClo is not merely “better MetClo”; it adds targeted protection of internal donor sites and scar trimming at the cost of more reagents/complexity.**
- **A terminal one-round product may gain nothing from MetClo over ordinary Golden Gate.**
- **Current EcoFlex extensions still use MetClo-derived entry vectors, so methylation-switching remains practically relevant beyond the original kit.**
- **A large verified MetClo intermediate can remain valuable even if the final joining method changes.**

## Contradictory / uncertain evidence

1. **“One enzyme removes sequence constraints” is too strong.** Classic MetClo reduces the number of forbidden Type IIS site families but still requires donor fragments to be free of internal sites for the chosen enzyme. UniClo is the later system that explicitly addresses arbitrary internal BsaI sites.
2. **BsaI versus LguI:** the founding paper's expected site-frequency calculation favors LguI for fewer forbidden sites, but actual sequence distributions and library interoperability can reverse that practical preference.
3. **Large-DNA success rate:** the 218-kb construct was demonstrated, but the final assembly had far lower recoverable colony frequency and lower verified correctness than the small proof-of-principle assemblies. “218 kb demonstrated” should not become a universal scale claim.
4. **White-colony percentage:** small proof-of-principle assemblies produced overwhelmingly white colonies and high correctness, whereas large hierarchy stages showed that white fraction and structural correctness diverge as size grows.
5. **Special methylase strains:** classic protocols require them, but current UniClo experiments demonstrate in-vitro switch methylation. This is a validated modernization route, not evidence that classic in-vivo preparation was poorly designed.
6. **In-vitro methylation:** recombinant M.Osp807II works experimentally, but local methylase purification/QC introduces a different operational burden from simply ordering the Addgene strain.
7. **Antibiotic routing:** useful for suppressing parental background, but it cannot distinguish all wrong recombinant products and is not the defining mechanism of MetClo.
8. **Low-copy backbones:** essential in the original large-DNA demonstration, but unnecessary for routine small constructs and potentially inconvenient for DNA yield.
9. **Overhang design:** modern empirical Golden Gate fidelity datasets can improve MetClo overhang selection, but they were not generated specifically under every original MetClo cycling/vector condition.
10. **EcoFlex reuse:** current pMetBP resources demonstrate continuing practical use of MetClo switching, but this is local entry-vector infrastructure rather than evidence that whole EcoFlex hierarchies have migrated to MetClo.
11. **Recent DASH/plant reviews:** they correctly identify special-strain switching as a practical inconvenience, but the magnitude of that inconvenience depends on lab inventory and project scale.
12. **Forum/ResearchGate troubleshooting:** little independent high-quality troubleshooting was found; numerical condition changes were not promoted beyond primary protocols.

## Research gaps

- Independent replication of the original 218-kb MetClo hierarchy with current enzymes and competent cells.
- Direct matched comparison of classic in-vivo-methylated MetClo and in-vitro-M.Osp807II MetClo.
- A dedicated methylation-state-aware cloning simulator.
- Quantitative failure rates from accidental donor/acceptor propagation in the wrong host.
- Modern overhang-fidelity optimization under MetClo cycling conditions.
- Large datasets comparing BsaI, BpiI and LguI MetClo on identical native-sequence libraries.
- Better quantitative thresholds for when low-copy backbones become advantageous.
- Automated Start/Middle/End assignment for arbitrary hierarchy trees.
- Standardized plasmid inventory formats that capture methylation state.
- Prospective comparison of MetClo versus MoClo, GoldenBraid, Loop and BASIC over repeated DBTL cycles.
- Modern comparison of MetClo and UniClo on internal-site-rich fragments where recoding is biologically costly.
- Long-read validation datasets for very large MetClo products.
- An open current map of all 48 MetClo vectors including exact overhang grammar, antibiotic marker and origin in machine-readable form.
- Cost/time comparison of special-strain propagation versus recombinant methylase production.

## Full sources

### Foundational MetClo literature

1. Lin D, O'Callaghan CA. **MetClo: methylase-assisted hierarchical DNA assembly using a single type IIS restriction enzyme.** *Nucleic Acids Research* 46:e113 (2018). DOI: 10.1093/nar/gky596. PMID: 29986052. PMCID: PMC6212791.
2. Lin D, O'Callaghan CA. **Hierarchical Modular DNA Assembly Using MetClo.** *Methods in Molecular Biology* 2205:143–159 (2020). DOI: 10.1007/978-1-0716-0908-8_9.
3. MetClo-associated patent family describing methylation-switchable Type IIS sites and same-enzyme hierarchical assembly.

### Modern methylation-assisted successors / comparison

4. Flores-Fernández CN, Lin D, Robins K, O'Callaghan CA. **UniClo: scarless hierarchical DNA assembly without sequence constraint.** *Nucleic Acids Research* 53:gkaf548 (2025). PMID: 40548934.
5. Flores-Fernández CN et al. **UniClo technology exploits methylation for universal scarless DNA assembly.** *Biology Methods and Protocols* 11:bpag013 (2026). PMID: 41858718.
6. **Bacterial DNA methylases as novel molecular and synthetic biology tools: recent developments.** *Applied Microbiology and Biotechnology* (2025). PMID: 40047928. PMCID: PMC11885376.
7. Blake WJ et al. **Pairwise selection assembly for sequence-independent construction of long-length DNA.** *Nucleic Acids Research* 38:2594–2602 (2010).
8. Chen WH et al. **MASTER ligation: methylation-assisted tailorable ends rational ligation for seamless DNA assembly.** *Nucleic Acids Research* 41:e93 (2013).
9. Related methylation-assisted Type IIS systems including TNT, GreenGate/PODAC methylated-linker approaches and methylated Golden Gate BioBrick variants.

### Golden Gate / modular-assembly context

10. Engler C, Kandzia R, Marillonnet S. Foundational Golden Gate assembly literature.
11. Weber E et al. **A modular cloning system for standardized assembly of multigene constructs.** MoClo literature.
12. EcoFlex modular cloning system literature and current Addgene EcoFlex MoClo Extension.
13. GoldenBraid, Loop and plant modular-assembly comparison literature.
14. Zhao et al. **DASH: a versatile and high-capacity gene stacking system for plant synthetic biology.** *Plant Biotechnology Journal* (2025), discussing MetClo strain-switching in contemporary hierarchical assembly context.

### Current MetClo inventory / application resources

15. Addgene. **MetClo DNA Assembly Kit #1000000153**, current 2026 kit listing.
16. Addgene. **DH10B-M.Osp807II #114267**, current strain listing.
17. Addgene. DH10B-M2.NmeMC58II and DH10B-M.XmnI strains.
18. Addgene. MetClo article plasmid collection with BsaI Start/Middle/End vectors across multiple markers/origins.
19. Addgene. **EcoFlex MoClo Extension, Volume I**, current pMetBP/MetClo-derived entry vectors.
20. Recent MetClo-derived library-vector application in acoustic-reporter directed evolution (ACS Synthetic Biology, DOI: 10.1021/acssynbio.4c00283).

### Software / deterministic resources

21. OpenCloning / OpenCloning Assembler.
22. SnapGene Golden Gate Assembly and Golden Gate fidelity prediction.
23. NEBridge Golden Gate Assembly Tool.
24. NEBridge Ligase Fidelity / GetSet / SplitSet tools.
25. Primer3 / NCBI Primer-BLAST.
26. BLAST+ and standard restriction-site analysis software.
27. Addgene sequence/inventory metadata.
28. Exact plasmid/whole-plasmid or long-read sequencing workflows for large construct validation.
