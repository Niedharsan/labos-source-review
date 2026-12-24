# MetClo — Methylase-Assisted Hierarchical Type IIS Assembly Practical-Reasoning Report

**Methodology:** MetClo (methylase-assisted hierarchical DNA assembly using a single Type IIS restriction enzyme)  
**Research date:** 2026-09-02  
**Research objective:** Expand a molecular-design AI's option space beyond “propagate the acceptor in a methylase strain and run BsaI Golden Gate,” emphasizing methylation-switchable outer sites, same-enzyme hierarchy, Start/Middle/End exit geometry, BsaI/BpiI/LguI choice, reduced domestication burden, donor-versus-acceptor methylation state, vector conversion, large-DNA hierarchy, low-copy backbones, transformation bottlenecks, in-vitro methylase rescue/UniClo migration, and when ordinary MoClo/Golden Gate or homology assembly is simpler.  
**Sources reviewed for retained synthesis:** 28 distinct retained primary/official/current sources plus targeted troubleshooting/ResearchGate searches.  
**Source-class breakdown (retained):** 9 primary/method/application papers; 7 current Addgene/repository/protocol resources; 5 recent reviews/comparison papers; 4 software/design resources; 3 specialist/patent sources used for lower-grade route exploration.  
**Distinct structured tricks/workarounds:** 24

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

## Structured trick entries

### 1. Reuse an existing BsaI Golden Gate/MoClo part library instead of reformatting every donor

**Problem:** A lab already owns validated BsaI-formatted parts but needs hierarchical assembly without alternating to a second Type IIS enzyme.  
**Maneuver:** Keep the donor parts in their existing BsaI grammar and introduce MetClo-compatible acceptor vectors whose inner BsaI overhangs match that grammar.  
**Why it works:** MetClo changes the state of the acceptor's outer BsaI sites by methylation; it does not require donor parts to use a new cleavage chemistry.  
**Prerequisites:** The donor overhang syntax is known and can be matched by the MetClo acceptor.  
**Useful when:** Legacy MoClo/Golden Gate libraries and cross-project reuse.  
**Avoid when:** The existing BsaI library uses incompatible overhang semantics or contains many internal BsaI sites.  
**Sequence changes:** Donor-part sequences can remain unchanged; the acceptor vector architecture changes.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Existing donor library plus BsaI MetClo acceptors.  
**Pre-experiment checks:** Compare donor 4-nt overhangs with acceptor inner-site overhangs and next-round adaptor plan.  
**Validation needed:** Sequence junctions and verify the acceptor release pattern.  
**Limitations:** Using the same enzyme is not enough; overhang grammar must also match.  
**Evidence grade:** A/B  
**Evidence summary:** The founding paper explicitly describes BsaI MetClo as backward-compatible with many existing BsaI part libraries when suitable acceptor adaptors are used.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If a validated BsaI part library already exists, an AI should adapt the hierarchy vector before recapturing the parts.  

### 2. Choose BsaI when ecosystem compatibility is more valuable than minimizing internal-site frequency

**Problem:** A project can choose among the BsaI, BpiI and LguI MetClo implementations.  
**Maneuver:** Prefer the BsaI version when reuse of existing MoClo/EcoFlex/plant/yeast part libraries and reagent familiarity outweigh the extra domestication burden.  
**Why it works:** BsaI is used by many established Type IIS standards and therefore maximizes part-library interoperability.  
**Prerequisites:** The relevant source parts are already BsaI-compatible or cheaply domesticated.  
**Useful when:** Cross-platform modular libraries and standard synthetic-biology parts.  
**Avoid when:** Long native sequence contains many internal BsaI sites and library compatibility is not important.  
**Sequence changes:** No change unless BsaI domestication is required.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** BsaI MetClo vector set and M.Osp807II methylation system.  
**Pre-experiment checks:** Internal BsaI count, source-library grammar, overhang compatibility.  
**Validation needed:** Restriction-map and exact-junction validation.  
**Limitations:** This is an inventory/ecosystem tradeoff, not an intrinsic efficiency rule.  
**Evidence grade:** A/B  
**Evidence summary:** MetClo was designed in three enzyme versions; the authors specifically emphasized BsaI's compatibility with existing Type IIS part libraries.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If existing BsaI inventory dominates project value, an AI should rank interoperability above the theoretical rarity of another recognition site.  

### 3. Choose LguI when internal-site domestication is the dominant cost

**Problem:** A large or native-sequence-rich project contains too many internal six-base Type IIS sites for comfortable recoding.  
**Maneuver:** Use the LguI-based MetClo implementation with the matching M.XmnI switch-methylase strain when the seven-base recognition sequence substantially reduces forbidden-site burden.  
**Why it works:** A longer recognition sequence occurs less often in random sequence, so fewer payload sites need removal.  
**Prerequisites:** The project does not depend strongly on a BsaI-specific external part library.  
**Useful when:** Native promoters/enhancers, large sequence-rich fragments, low-recoding projects.  
**Avoid when:** LguI reagent/overhang ecosystem or source-library compatibility is worse than BsaI for the actual project.  
**Sequence changes:** May avoid otherwise necessary sequence domestication.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** LguI MetClo vectors and DH10B-M.XmnI.  
**Pre-experiment checks:** Internal-site counts for all candidate Type IIS enzymes, overhang grammar and reagent availability.  
**Validation needed:** Verify all donor fragments by LguI digestion and sequence.  
**Limitations:** Lower expected site frequency is statistical, not a guarantee for a particular sequence.  
**Evidence grade:** A  
**Evidence summary:** The original comparison estimated a substantially lower forbidden-site frequency for LguI and demonstrated a working LguI/M.XmnI MetClo system.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If internal-site removal dominates design effort and BsaI compatibility has little value, an AI should compare the LguI MetClo grammar.  

### 4. Choose the Start/Middle/End acceptor from the *next* assembly step, not just the current one

**Problem:** A current assembly can be cloned into several MetClo vectors, and all appear to accept the same current p-to-q insert.  
**Maneuver:** Select the Start, Middle or End adaptor class according to the outer cohesive ends the completed intermediate must expose after next-round BsaI release.  
**Why it works:** The inner acceptor sites handle the current assembly, while the protected outer sites encode the intermediate's future release identity.  
**Prerequisites:** The higher-level assembly order is known.  
**Useful when:** Hierarchical and linear-addition builds.  
**Avoid when:** The product is a terminal final construct and will not enter another MetClo round.  
**Sequence changes:** Current product sequence may be the same internally; outer vector/release adaptor identities differ.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Correct Start/Middle/End MetClo acceptor.  
**Pre-experiment checks:** Next-round neighbors, expected released overhangs, hierarchy tree.  
**Validation needed:** Digest the intermediate from ordinary cells and verify released-end class.  
**Limitations:** Choosing solely for current-round convenience can create a dead-end intermediate.  
**Evidence grade:** A  
**Evidence summary:** The standard vector set explicitly uses Start/Middle/End adaptor families to determine next-round release overhangs.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If an intermediate will be reused, an AI should design its exit overhangs before choosing its current acceptor.  

### 5. Reprepare an accidentally unmethylated acceptor instead of rebuilding its sequence

**Problem:** An acceptor sequence is correct but BsaI cuts its protected outer sites during the assembly reaction.  
**Maneuver:** Transform the same plasmid into the appropriate switch-methylase strain, regrow it, purify it and verify methylation by diagnostic digest.  
**Why it works:** Methylation-switching is an epigenetic state change; no nucleotide redesign is required.  
**Prerequisites:** The outer sites have the correct methylase-overlapping sequence.  
**Useful when:** Wrong-host plasmid preparations and transferred MetClo stocks.  
**Avoid when:** The vector sequence itself lacks a valid methylation-switchable site.  
**Sequence changes:** No nucleotide change; methylation state changes.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Correct methylase-expressing strain and acceptor plasmid.  
**Pre-experiment checks:** Sequence of outer sites, propagation host, methylation-sensitive digest.  
**Validation needed:** Diagnostic Type IIS digest before assembly.  
**Limitations:** The host switch adds a propagation cycle.  
**Evidence grade:** A  
**Evidence summary:** The founding mechanism directly shows that sequence-identical acceptors are cuttable or protected depending on propagation in normal versus methylase-expressing cells.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If an acceptor has the right sequence but wrong restriction phenotype, an AI should repair its methylation state before redesigning the vector.  

### 6. Reprepare an accidentally methylated donor in ordinary E. coli

**Problem:** A donor part refuses to release even though its flanking BsaI sites are intact by sequence.  
**Maneuver:** Move the donor plasmid into ordinary E. coli lacking the switch methylase and prepare fresh DNA.  
**Why it works:** Replication without the methylase removes the switch-specific methylation, making the release sites susceptible to the Type IIS enzyme again.  
**Prerequisites:** The donor release sites are methylation-switchable and no other methylation blocks the enzyme.  
**Useful when:** Donors accidentally maintained in DH10B-M.Osp807II or analogous strains.  
**Avoid when:** The donor contains a genuine sequence mutation or internal structural problem.  
**Sequence changes:** No nucleotide change; methylation state changes.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Ordinary DH10B/compatible host.  
**Pre-experiment checks:** Previous propagation host and diagnostic donor digest.  
**Validation needed:** Confirm complete donor release before the assembly.  
**Limitations:** Another host methylation system could affect a different enzyme in special cases.  
**Evidence grade:** A  
**Evidence summary:** Classic MetClo intentionally prepares donors in normal cells and acceptors in methylase-expressing cells for exactly this state separation.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If a donor's correct release sites are inexplicably protected, an AI should audit propagation host before changing primers.  

### 7. Batch-qualify frequently used methylated acceptors as inventory

**Problem:** Repeated projects remake the same acceptor and repeatedly risk wrong-host or incomplete state tracking.  
**Maneuver:** Prepare a large batch in the correct methylase-expressing strain, aliquot it, and qualify the lot by Type IIS digest and a standard assembly control.  
**Why it works:** The acceptor's functional state can be standardized as a reagent lot just like an enzyme or competent-cell batch.  
**Prerequisites:** The vector is reused frequently and storage preserves plasmid integrity.  
**Useful when:** Core MetClo backbones and high-throughput modular workflows.  
**Avoid when:** Every build requires a unique acceptor or methylation is being done freshly in vitro.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** MetClo acceptor, methylase strain, QC assay.  
**Pre-experiment checks:** Host provenance, methylation-sensitive digest pattern, vector concentration and marker.  
**Validation needed:** Periodic re-QC and positive-control assembly.  
**Limitations:** Batch errors can propagate widely if provenance is recorded poorly.  
**Evidence grade:** B/E  
**Evidence summary:** The method requires specially prepared acceptor DNA, making batch-qualified stateful inventory a direct operational extension.  
**Sources:** Lin & O'Callaghan 2018; 2020 MetClo protocol.  
**Confidence:** High  
**AI decision insight:** If the same acceptor recurs, an AI should store its methylation state as qualified inventory rather than treat every plasmid prep as interchangeable.  

### 8. Verify methylation state with a diagnostic digest before consuming valuable donor libraries

**Problem:** A costly multi-fragment assembly depends on a protected acceptor, but its methylation state is assumed from the tube label.  
**Maneuver:** Digest a small aliquot with the relevant Type IIS enzyme and compare the expected switchable versus always-cuttable site pattern before assembly.  
**Why it works:** Successful methylation selectively protects outer sites while inner control sites remain susceptible.  
**Prerequisites:** The vector contains an informative internal/outer site pattern.  
**Useful when:** Large libraries, large-DNA stages and old acceptor stocks.  
**Avoid when:** A freshly validated batch is already under strict provenance control.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Restriction enzyme and small amount of acceptor DNA.  
**Pre-experiment checks:** Expected fragment pattern for methylated and unmethylated states.  
**Validation needed:** Retain digest QC record with the plasmid lot.  
**Limitations:** A digest proves site protection, not full downstream assembly performance.  
**Evidence grade:** A/B  
**Evidence summary:** The primary work experimentally validated methylation switching by diagnostic restriction digestion, and the Addgene kit includes strain-verification resources.  
**Sources:** Lin & O'Callaghan 2018; Addgene MetClo kit.  
**Confidence:** High  
**AI decision insight:** If methylation failure would waste many donors, an AI should demand a small state-QC digest first.  

### 9. Domesticate only the single Type IIS enzyme used by the chosen MetClo branch

**Problem:** A hierarchical project is being recoded against two or three Type IIS enzymes because that is customary in MoClo.  
**Maneuver:** Remove internal sites only for the selected MetClo restriction enzyme unless another downstream method independently requires additional domestication.  
**Why it works:** MetClo reuses one enzyme across hierarchy levels, so the extra forbidden-site families of alternating-enzyme systems are unnecessary.  
**Prerequisites:** The project remains within one MetClo enzyme grammar.  
**Useful when:** Large native sequence and multi-level assembly.  
**Avoid when:** The construct will later enter a second method whose restriction sites impose additional constraints.  
**Sequence changes:** Reduces the number of sequence edits relative to multi-enzyme hierarchy.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Mutagenesis/synthesis only for true internal sites.  
**Pre-experiment checks:** Whole-project restriction scan across the actual planned methods.  
**Validation needed:** Sequence all domesticated sites.  
**Limitations:** Internal sites for the chosen single enzyme are still incompatible in classic MetClo.  
**Evidence grade:** A  
**Evidence summary:** Reduced internal-site-removal burden is one of MetClo's primary experimentally motivated advantages over multi-enzyme MoClo.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If hierarchy uses one MetClo enzyme end-to-end, an AI should not domesticate extra enzyme families without a concrete downstream reason.  

### 10. Move a fragment boundary before recoding a biologically constrained internal Type IIS site

**Problem:** An internal site for the chosen MetClo enzyme lies in a sensitive regulatory or coding region.  
**Maneuver:** Redefine the donor fragment boundary so the problematic site is outside that reusable fragment or contained in an alternative intermediate representation.  
**Why it works:** Assembly boundaries are design variables; not every biological annotation boundary must equal a donor boundary.  
**Prerequisites:** The final sequence can be reconstructed using a different fragment partition.  
**Useful when:** Regulatory sequence, constrained coding motifs, native DNA.  
**Avoid when:** Moving the boundary creates worse overhangs or an impractical fragment.  
**Sequence changes:** Final sequence can remain unchanged.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Redesigned donor parts and overhangs.  
**Pre-experiment checks:** New fragment lengths, overhang fidelity, next-stage compatibility.  
**Validation needed:** Sequence the shifted junction and full affected region.  
**Limitations:** Classic MetClo still cannot leave an active internal chosen-enzyme site inside a donor during its release step.  
**Evidence grade:** E/B  
**Evidence summary:** This is a direct design-space consequence of Golden Gate-style modularity combined with MetClo's reduced single-enzyme domestication burden.  
**Sources:** Lin & O'Callaghan 2018; Golden Gate design literature.  
**Confidence:** High  
**AI decision insight:** If a forbidden site is biologically costly to mutate, an AI should search for a different physical partition before recoding it.  

### 11. Build a MetClo acceptor whose inner overhangs match an external library grammar

**Problem:** A useful BsaI library uses a four-base syntax different from the standard MetClo p/q adaptors.  
**Maneuver:** Engineer the acceptor's always-cuttable inner sites to expose the library's first and last overhangs while preserving methylation-switchable outer sites for later release.  
**Why it works:** The switch methylase recognition can be placed outside the adaptor sequence, so inner assembly overhang choice remains flexible.  
**Prerequisites:** The custom overhangs have acceptable ligation fidelity and outer-site switch geometry remains intact.  
**Useful when:** EcoFlex, plant, yeast or custom Golden Gate libraries.  
**Avoid when:** The external grammar contains incompatible overhangs or the custom vector will not be reused.  
**Sequence changes:** Changes only acceptor adaptor sequence.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** Custom MetClo acceptor or vector-conversion PCR/synthesis.  
**Pre-experiment checks:** Inner overhangs, outer methylation-switchable site geometry, marker/origin.  
**Validation needed:** Sequence vector and test one known donor set.  
**Limitations:** Custom acceptors require independent validation.  
**Evidence grade:** A/E  
**Evidence summary:** The paper explicitly states that suitable MetClo assembly vectors can be designed for BsaI part libraries from multiple existing systems.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If part syntax is the only mismatch, an AI should alter the acceptor adaptors rather than recode the entire donor library.  

### 12. Use pMetBP/MetClo-derived entry vectors to extend an EcoFlex library without rebuilding EcoFlex hierarchy

**Problem:** An EcoFlex library needs new Level-0 parts but its extension vector needs protected BsaI sites during part capture.  
**Maneuver:** Use the MetClo-derived pMetBP entry vectors in DH10B-M.Osp807II to install new parts with the existing EcoFlex overhang grammar.  
**Why it works:** Methylation-switching protects the entry-vector architecture while ordinary BsaI cuts the part-capture sites.  
**Prerequisites:** The new part meets the EcoFlex syntax and internal-site requirements.  
**Useful when:** Extending current EcoFlex/MoClo part inventories.  
**Avoid when:** A completely different assembly syntax is desired.  
**Sequence changes:** Adds the part in the existing EcoFlex grammar.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** pMetBP vector, DH10B-M.Osp807II and EcoFlex-compatible donor DNA.  
**Pre-experiment checks:** Correct part type/overhangs and propagation host.  
**Validation needed:** Sequence the new entry clone.  
**Limitations:** MetClo is being used locally as infrastructure rather than as the whole hierarchy.  
**Evidence grade:** B  
**Evidence summary:** Current Addgene EcoFlex MoClo Extension resources explicitly use MetClo-derived pMetBP vectors and require DH10B-M.Osp807II.  
**Sources:** Addgene EcoFlex MoClo Extension, current 2026 listing.  
**Confidence:** High  
**AI decision insight:** If only new EcoFlex parts are needed, an AI should reuse MetClo entry infrastructure rather than redesign the mature EcoFlex workflow.  

### 13. Use low-copy/BAC-like backbones once intermediate size becomes a propagation problem

**Problem:** First-round assemblies work but larger intermediate plasmids become unstable or burdensome.  
**Maneuver:** Move higher-level MetClo acceptors to p15A- or F-origin low-copy/BAC-like backbones chosen for the expected construct size.  
**Why it works:** Lower-copy replication reduces burden and supports large plasmid maintenance; the MetClo switching logic is independent of copy-number choice.  
**Prerequisites:** A compatible low-copy acceptor with the required methylation-switchable sites is available.  
**Useful when:** Multi-tens-of-kb intermediates and very large hierarchical builds.  
**Avoid when:** Small routine constructs where low copy only complicates DNA preparation.  
**Sequence changes:** Changes vector backbone but not payload junctions.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Low-copy MetClo acceptor and appropriate host.  
**Pre-experiment checks:** Final/intermediate size, repeats, copy number and DNA-prep yield.  
**Validation needed:** Restriction/whole-plasmid validation of large intermediate.  
**Limitations:** Low-copy plasmids produce less DNA and may require larger cultures.  
**Evidence grade:** A  
**Evidence summary:** The 218-kb MetClo demonstration used p15A/F-origin donor/intermediate backbones and F-origin BAC-like final acceptors.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If plasmid burden grows with hierarchy level, an AI should change copy-number architecture before blaming the Type IIS chemistry.  

### 14. Treat large-product transformation as a separate bottleneck from assembly chemistry

**Problem:** A large MetClo reaction produces plausible product but very few colonies, while small-stage reactions are efficient.  
**Maneuver:** Benchmark transformation with a size-matched intact plasmid, use an appropriate low-salt cleanup and high-performance electrocompetent cells before redesigning overhangs.  
**Why it works:** Large circular DNA transforms far less efficiently than small residual acceptor molecules, which can distort observed colony fractions.  
**Prerequisites:** A large-DNA transformation workflow is available.  
**Useful when:** Final stages above ordinary plasmid sizes.  
**Avoid when:** Junction-specific assays show that the ligation itself failed before transformation.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Large-DNA competent cells and low-salt DNA cleanup.  
**Pre-experiment checks:** Final plasmid size, reaction salt, intact control-plasmid recovery.  
**Validation needed:** Validate correct large molecules among recovered colonies.  
**Limitations:** Transformation rescue cannot fix structurally wrong ligation products.  
**Evidence grade:** A  
**Evidence summary:** The founding 218-kb study attributed the much lower white-colony fraction in stage two largely to poor transformation of the large recombinant plasmid and used dialysis plus electrocompetent cells.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If MetClo performance drops only at very large plasmid size, an AI should separate transformation physics from assembly fidelity.  

### 15. Use a balanced hierarchy instead of linear addition when overall depth can be reduced

**Problem:** A many-part construct is being built by adding one part or one module per cloning round.  
**Maneuver:** Group compatible parts into parallel subassemblies and combine those verified intermediates in a shallower tree.  
**Why it works:** MetClo's same-enzyme re-release supports multiplicative hierarchy as well as linear addition.  
**Prerequisites:** Independent groups can be assembled and propagated stably.  
**Useful when:** Large pathways and many-part constructs.  
**Avoid when:** Biological dependencies require strict sequential construction or intermediates are unstable.  
**Sequence changes:** Final sequence unchanged.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Start/Middle/End vectors matched to the hierarchy tree.  
**Pre-experiment checks:** Number of parts, intermediate sizes, adaptor identities and marker/origin plan.  
**Validation needed:** Verify each intermediate and final construct.  
**Limitations:** Parallel hierarchy increases simultaneous work and intermediate inventory.  
**Evidence grade:** A  
**Evidence summary:** The founding MetClo architecture explicitly supports multiplicative assembly and demonstrated 28 fragments assembled as four seven-part groups followed by a four-way final assembly.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If a serial MetClo plan has many levels, an AI should optimize the assembly tree before adding more cloning cycles.  

### 16. Use linear addition when one repeatedly extended intermediate is more practical than a balanced tree

**Problem:** A project receives parts sequentially or needs to extend one existing construct without rebuilding parallel branches.  
**Maneuver:** Choose Start/Middle/End vector geometries that allow an existing MetClo composite to be released and joined to the next part/module in successive rounds.  
**Why it works:** The same methylation-switching mechanism supports iterative release and reassembly without introducing a second Type IIS enzyme.  
**Prerequisites:** Intermediate stability and vector-marker routing support repeated rounds.  
**Useful when:** Incremental pathway growth and evolving design projects.  
**Avoid when:** A complete part set is already available and a balanced hierarchy is substantially faster.  
**Sequence changes:** Final sequence follows the chosen overhang/scar grammar.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Standard MetClo vector set and planned adapter sequence progression.  
**Pre-experiment checks:** Next-round overhangs at every stage.  
**Validation needed:** Restriction-map and sequence validation each round.  
**Limitations:** Serial addition increases number of transformations and opportunities for propagation failure.  
**Evidence grade:** A  
**Evidence summary:** The MetClo vector set was deliberately designed to support both multiplicative and iterative linear-addition assembly.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If components arrive incrementally, an AI should exploit MetClo's linear-addition grammar instead of forcing a full hierarchy rebuild.  

### 17. Use in-vitro M.Osp807II methylation when the special propagation strain is the operational bottleneck

**Problem:** A lab has the MetClo acceptor sequence but cannot conveniently maintain or route plasmids through DH10B-M.Osp807II.  
**Maneuver:** Purify recombinant M.Osp807II or use a validated source and methylate the acceptor's switchable outer BsaI sites in vitro before assembly.  
**Why it works:** Later UniClo work experimentally showed that recombinant switch methylase reproduces the state-control function originally supplied by the special host.  
**Prerequisites:** The acceptor contains valid M.Osp807II-switchable BsaI sites and the methylase preparation is active.  
**Useful when:** Reviving MetClo workflows, centralized vector production, labs avoiding special strains.  
**Avoid when:** The classic Addgene strain is already simple and reliable or in-vitro methylase production/QC is more burdensome.  
**Sequence changes:** No nucleotide change; methylation state changes.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Recombinant M.Osp807II, SAM-containing methylation system, acceptor.  
**Pre-experiment checks:** Switchable-site sequence and methylation-blocking digest control.  
**Validation needed:** Diagnostic BsaI digest before assembly.  
**Limitations:** This is a modernized route demonstrated in UniClo rather than the original in-vivo MetClo protocol.  
**Evidence grade:** A  
**Evidence summary:** UniClo experimentally replaced special-strain preparation of MetClo-like acceptors with in-vitro M.Osp807II methylation.  
**Sources:** Flores-Fernández et al. 2025; UniClo protocol 2026.  
**Confidence:** High  
**AI decision insight:** If special-strain logistics—not assembly chemistry—are limiting MetClo, an AI should consider moving methylation in vitro.  

### 18. Upgrade to UniClo when internal BsaI sites in the payload—not hierarchy—are the real blocker

**Problem:** A BsaI MetClo hierarchy is attractive but the donor fragments contain many immutable internal BsaI sites.  
**Maneuver:** Use the UniClo methylation-protection architecture to methylate/protect internal BsaI sites while leaving the required outer donor sites cuttable.  
**Why it works:** UniClo adds nonswitchable methylases plus dCas9-mediated protection so internal Type IIS sites can be blocked selectively.  
**Prerequisites:** Recombinant methylases, dCas9/sgRNA and UniClo-compatible donor/acceptor vectors can be used.  
**Useful when:** Native/internal-site-rich DNA and scarless hierarchy.  
**Avoid when:** Only one or two internal sites can be domesticated more simply.  
**Sequence changes:** Can preserve otherwise forbidden internal sequence.  
**Primer/PCR modification:** Yes/Optional  
**Required materials/inventory:** UniClo methylases, dCas9/sgRNA and scarless vector set.  
**Pre-experiment checks:** All internal BsaI sites, protected outer sites, guide design and methylation state.  
**Validation needed:** Diagnostic digests and complete product sequencing.  
**Limitations:** UniClo is materially more complex than classic MetClo.  
**Evidence grade:** A  
**Evidence summary:** The 2025 UniClo paper assembled fragments containing many internal BsaI sites by targeted methylation protection and explicitly builds on MetClo.  
**Sources:** Flores-Fernández et al. 2025.  
**Confidence:** High  
**AI decision insight:** If immutable internal BsaI sites—not use of multiple hierarchy enzymes—are the principal problem, an AI should compare UniClo with recoding.  

### 19. Upgrade to UniClo when hierarchy scars are biologically unacceptable

**Problem:** A MetClo design is physically feasible but the standardized four-base grammar leaves sequence scars that alter the intended final molecule.  
**Maneuver:** Use the UniClo trimming-vector architecture or another scarless method so outer BsaI sites are removed at each hierarchy step.  
**Why it works:** UniClo redesigns vector boundaries so overhang-associated hierarchy sequence is trimmed rather than permanently inherited.  
**Prerequisites:** The project can adopt UniClo's more complex methylation/protection workflow.  
**Useful when:** Native regulatory sequence and scar-sensitive constructs.  
**Avoid when:** Standard overhang scars are biologically neutral and MetClo simplicity matters more.  
**Sequence changes:** Can remove MetClo/Golden Gate hierarchy scars from the final construct.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** UniClo scarless vectors and methylation system.  
**Pre-experiment checks:** Exact final nucleotide sequence and trimming geometry.  
**Validation needed:** Sequence all hierarchy junctions.  
**Limitations:** The rescue changes methods; it is not a parameter tweak to classic MetClo.  
**Evidence grade:** A  
**Evidence summary:** UniClo was explicitly developed as a scarless sequence-unconstrained successor to MetClo.  
**Sources:** Flores-Fernández et al. 2025; 2026 UniClo protocol.  
**Confidence:** High  
**AI decision insight:** If the inherited Type IIS grammar itself is unacceptable, an AI should change to a trimming/scarless architecture instead of optimizing MetClo ligation.  

### 20. Use ordinary Golden Gate for single-round builds when no future release is needed

**Problem:** A simple one-pot assembly is being routed through special methylase hosts even though the product will never become a higher-level insert.  
**Maneuver:** Use a conventional BsaI/BpiI/LguI Golden Gate acceptor without methylation-switchable outer sites.  
**Why it works:** MetClo's unique value is preserving same-enzyme release capacity for later rounds; a terminal single-round product does not require that state machine.  
**Prerequisites:** All parts are compatible with the chosen Type IIS enzyme.  
**Useful when:** Routine final constructs and one-off assemblies.  
**Avoid when:** The final plasmid may later be reused as a higher-order MetClo part.  
**Sequence changes:** Final sequence can be identical if overhang grammar is retained.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Ordinary Golden Gate vector and existing donors.  
**Pre-experiment checks:** Whether the product truly needs next-round release.  
**Validation needed:** Standard final-construct validation.  
**Limitations:** Giving up the switchable boundary reduces future hierarchy flexibility.  
**Evidence grade:** E/A  
**Evidence summary:** MetClo is built on standard Type IIS assembly; its distinguishing advantage is the same-enzyme hierarchical release step.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If the product is terminal, an AI should not add methylation logistics unless they solve another real constraint.  

### 21. Alternate antibiotic backbones deliberately when residual parent/intermediate background can survive

**Problem:** A higher-level assembly selects many colonies derived from undigested or carried-over source plasmids.  
**Maneuver:** Choose acceptor markers distinct from donor/intermediate markers where the MetClo vector set permits, and include vector-only/source controls.  
**Why it works:** Antibiotic orthogonality reduces the fraction of parental molecules that can survive the new assembly selection.  
**Prerequisites:** Alternative MetClo acceptors with suitable markers exist.  
**Useful when:** Multi-stage hierarchy and high-background reactions.  
**Avoid when:** Backbone/marker choice is constrained by the final host or application.  
**Sequence changes:** Changes only vector selection marker/backbone.  
**Primer/PCR modification:** No  
**Required materials/inventory:** MetClo acceptors with alternative ampicillin/kanamycin/chloramphenicol/gentamicin markers as appropriate.  
**Pre-experiment checks:** Marker map for every donor and acceptor.  
**Validation needed:** Source-only transformation controls and final digest/sequence.  
**Limitations:** Marker selection suppresses some background classes but cannot correct wrong ligations.  
**Evidence grade:** A/E  
**Evidence summary:** The published vector system intentionally uses multiple antibiotic backbones across proof-of-principle and large-DNA stages.  
**Sources:** Lin & O'Callaghan 2018; Addgene MetClo vector collection.  
**Confidence:** Moderate to High  
**AI decision insight:** If parental plasmid carryover survives the intended selection, an AI should change marker routing before increasing screening burden.  

### 22. Keep LacZα/dropout screening as triage, not proof of correct hierarchy

**Problem:** A white colony is automatically accepted as the correct multi-fragment MetClo product.  
**Maneuver:** Use LacZ loss to prioritize candidates, then verify expected junctions and overall restriction pattern; increase structural validation as product size grows.  
**Why it works:** Loss of the dropout cassette only proves that the acceptor cloning region changed, not that every donor is present in correct order.  
**Prerequisites:** The acceptor uses LacZα screening.  
**Useful when:** All standard MetClo assemblies.  
**Avoid when:** A more stringent genetic counterselection already excludes most wrong products.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Colony screening plus restriction/PCR/sequencing.  
**Pre-experiment checks:** Expected product size/order and alternative white products.  
**Validation needed:** Junction sequencing for small products; restriction/long-read/whole-plasmid validation for large ones.  
**Limitations:** White-colony percentages can look high even while very-large-product correctness is much lower.  
**Evidence grade:** A  
**Evidence summary:** The original study screened white colonies further by restriction digest and sequencing, and the 218-kb stage had a much lower verified-correct fraction.  
**Sources:** Lin & O'Callaghan 2018.  
**Confidence:** High  
**AI decision insight:** If a MetClo clone is white, an AI should treat that as a screening phenotype rather than construct identity.  

### 23. Preserve verified MetClo intermediates but switch the final join to Gibson/yeast/TAR when large-DNA transformation dominates

**Problem:** MetClo efficiently makes and verifies 40–60-kb intermediates, but a final very-large Type IIS ligation yields too few stable products.  
**Maneuver:** Add or expose terminal homology on the verified intermediates and perform the final join with Gibson/HiFi, yeast homologous recombination or TAR-style assembly.  
**Why it works:** The sequence-verification investment in the intermediates is independent of the chemistry used for the final physical join.  
**Prerequisites:** The final method can handle the size/repeats and preserve the desired sequence.  
**Useful when:** Very large constructs, repeated elements and final-stage transformation bottlenecks.  
**Avoid when:** The single-enzyme MetClo final stage already gives sufficient recovery.  
**Sequence changes:** Final sequence can remain identical.  
**Primer/PCR modification:** Optional  
**Required materials/inventory:** Verified MetClo intermediates plus homology-assembly reagents/host.  
**Pre-experiment checks:** Terminal homology, large-DNA host/vector capacity, repeats.  
**Validation needed:** Whole-construct structural and sequence validation.  
**Limitations:** Method switching requires new final-stage end preparation.  
**Evidence grade:** A/E  
**Evidence summary:** The original 218-kb study shows large-stage recovery becomes a major bottleneck; large-DNA homology methods are established alternative joining layers.  
**Sources:** Lin & O'Callaghan 2018; Gibson/yeast/TAR literature.  
**Confidence:** High  
**AI decision insight:** If verified MetClo intermediates exist but the last ligation/transform step is the weak layer, an AI should change only that layer.  

### 24. Treat methylation state as an explicit field in plasmid inventory and software

**Problem:** Two tubes carry the same plasmid sequence but only one works as a MetClo acceptor, and sequence-based inventory cannot explain the difference.  
**Maneuver:** Store propagation host, switch methylase, methylation status, last diagnostic digest and intended role (donor/acceptor/intermediate) alongside the sequence record.  
**Why it works:** MetClo intentionally gives identical nucleotide sequences different restriction behavior through epigenetic state.  
**Prerequisites:** Laboratory information systems or construct registries can store state metadata.  
**Useful when:** Any sustained MetClo program, shared plasmid collection or automation workflow.  
**Avoid when:** A one-off manual experiment with no repeated inventory.  
**Sequence changes:** No sequence change.  
**Primer/PCR modification:** No  
**Required materials/inventory:** Inventory/LIMS fields and QC records.  
**Pre-experiment checks:** Host provenance, methylase identity, intended cuttable/protected sites.  
**Validation needed:** Periodic state verification by digest.  
**Limitations:** Most generic plasmid formats do not encode methylation state robustly.  
**Evidence grade:** E/A  
**Evidence summary:** The core MetClo mechanism proves that host-derived methylation changes functional restriction state without sequence change; current kit resources separately distribute methylase strains for this purpose.  
**Sources:** Lin & O'Callaghan 2018; Addgene MetClo kit.  
**Confidence:** High  
**AI decision insight:** If an AI manages MetClo inventory, it should never infer cuttability from sequence alone.  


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

## Potential deterministic capabilities / software

### OpenCloning Assembler

**Calculation added:** MoClo/Golden Gate kit syntax representation, custom syntax definition, restriction/ligation simulation, circular-product enumeration and reusable cloning templates.  
**Why generic plasmid editing is insufficient:** MetClo requires explicit distinction between donor grammar, acceptor grammar and hierarchy state; a custom syntax can encode Start/Middle/End routing even though methylation state is not yet a native first-class feature.  
**Open source:** Yes.  
**Validation evidence:** Current public documentation and active open-source project; Golden Gate/MoClo assembler is deployed.  
**Maintenance status:** Actively developed in 2026, with repository/issues activity during this research pass.

### SnapGene Golden Gate Assembly

**Calculation added:** Exact Type IIS digestion/ligation simulation, primer design, overhang display, fragment order and empirical Golden Gate fidelity estimation.  
**Why MetClo-specific reasoning is insufficient:** methylation switching does not alter the ordinary overhang misligation problem.  
**Open source:** No; commercial.  
**Validation evidence:** Uses empirical Golden Gate ligation-fidelity data and provides a dedicated current Type IIS assembly tool.  
**Maintenance status:** Current support documentation updated in 2025.

### NEBridge Golden Gate / Ligase Fidelity Tools

**Calculation added:** Overhang fidelity scoring, GetSet optimized overhang sets and SplitSet/SplitSet-Lite fragmentation of longer DNA at high-fidelity fusion sites.  
**Why generic restriction scanning is insufficient:** four-base ends that are technically compatible can still cross-ligate at very different frequencies.  
**Open source/access:** Free web tools; underlying service is manufacturer-maintained.  
**Validation evidence:** Uses experimentally measured ligase fidelity matrices.  
**Maintenance status:** Active/current in 2026.

### Addgene MetClo DNA Assembly Kit inventory

**Calculation added:** Inventory/state lookup rather than sequence calculation: current availability of 48 MetClo vectors and BsaI/BpiI/LguI methylase strains.  
**Why a paper's supplementary table is insufficient:** practical route selection depends on which exact vector origins, antibiotic markers and adaptor classes are physically obtainable.  
**Open source/access:** Public repository catalog; academic/nonprofit distribution terms apply.  
**Validation evidence:** Direct deposit from the originating laboratory.  
**Maintenance status:** Kit and individual DH10B-M.Osp807II strain were orderable during this 2026 review.

### Primer3 / Primer-BLAST

**Calculation added:** Primer specificity and thermodynamics for donor standardization, site domestication, vector conversion or in-vitro methylation-vector engineering.  
**Why a Type IIS simulator is insufficient:** a valid overhang design can still fail at the source-fragment PCR step.  
**Open source:** Primer3 is open source; Primer-BLAST is an NCBI service.  
**Validation evidence:** Established PCR-design infrastructure.  
**Maintenance status:** Active/current.

### BLAST+ / restriction-site scanning

**Calculation added:** Internal-site detection, repeated overhang-context detection, exact sequence identity and verification of imported external-library parts.  
**Why kit metadata is insufficient:** physical or legacy parts can differ from intended sequences and may carry unexpected internal sites.  
**Open source:** Yes.  
**Validation evidence:** Standard sequence-analysis infrastructure.  
**Maintenance status:** Active/current.

### Proposed: methylation-state-aware MetClo compiler

**Calculation:** Add epigenetic state to each Type IIS site and simulate whether it is cut in the current reaction; propagate methylation loss or gain after each specified host/in-vitro-methylase step.  
**Why generic Golden Gate tools are insufficient:** sequence-identical plasmids can behave differently in MetClo.  
**Open source:** No dedicated implementation identified.  
**Validation needed:** Reproduce classic BsaI/M.Osp807II donor/acceptor digests and multistage release behavior.

### Proposed: MetClo hierarchy and adaptor router

**Calculation:** Given a final ordered part list, generate a minimal-round balanced or linear-addition hierarchy and assign Start/Middle/End vectors so every intermediate exposes the required next-round ends.  
**Why generic assembly-tree tools are insufficient:** vector choice determines future release geometry in MetClo.  
**Open source:** None identified.  
**Validation needed:** Reconstruct the original 28-fragment/218-kb hierarchy and standard vector-set examples.

### Proposed: MetClo-to-UniClo escalation analyzer

**Calculation:** Count immutable internal sites, expected domestication edits, scar-sensitive junctions and special-strain burden; compare classic MetClo with in-vitro-methylated MetClo and full UniClo.  
**Why generic method selectors are insufficient:** all three routes share BsaI methylation logic but solve different constraints.  
**Open source:** None identified.  
**Validation needed:** Expert-curated sequence-constrained case set.

### Proposed: stateful cloning inventory schema

**Calculation:** Store plasmid sequence plus propagation host, methylase, methylation-sensitive digest result, antibiotic marker, origin, adaptor class and hierarchy role.  
**Why ordinary GenBank is insufficient:** standard sequence files do not reliably encode the restriction phenotype generated by switch methylation.  
**Open source:** Could be implemented in open LIMS/LinkML systems; no MetClo-specific schema identified.  
**Validation needed:** Multi-round MetClo projects with shared plasmid stocks.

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

## Exhaustiveness

The deliberate research pass covered:

- the complete 2018 MetClo mechanism and vector design;
- BsaI/M.Osp807II, BpiI/M2.NmeMC58II and LguI/M.XmnI implementations;
- construction and chromosomal integration of methylase-expression cassettes;
- donor versus acceptor methylation states;
- LacZ dropout architecture;
- Start/Middle/End standard vector set;
- multiplicative and iterative linear-addition hierarchies;
- internal-site burden and enzyme-choice tradeoffs;
- compatibility with existing BsaI part libraries;
- 218-kb assembly from 28 × ~7.7-kb fragments;
- low-copy/BAC-like backbones and large-DNA electroporation;
- special methylase-strain inventory;
- current Addgene kit/strain availability in 2026;
- current EcoFlex pMetBP use of DH10B-M.Osp807II;
- recent criticism of strain-switching as an operational burden;
- 2025 UniClo in-vitro M.Osp807II methylation;
- UniClo targeted protection of internal BsaI sites and scar-trimming architecture;
- current Golden Gate overhang-fidelity software;
- software gaps around methylation-state tracking;
- ResearchGate/forum searches for MetClo failures and troubleshooting.

Additional searches increasingly repeated the founding strain-switching mechanism, vector grammar, internal-site advantage and large-DNA demonstration, or transitioned into UniClo rather than yielding new classic-MetClo failure modes. Independent anecdotal troubleshooting was sparse. That saturation was used as the stopping criterion.

## Bottom-line representation for a molecular-design AI

MetClo should not be represented as:

> **“Golden Gate with a methylase so you can use BsaI again.”**

A more useful representation is:

> **A stateful Type IIS hierarchy in which identical restriction-site sequences are deliberately switched between protected and cuttable states by methylation, while vector adaptor class determines the future release identity of each intermediate.**

The AI should distinguish:

1. **Sequence identity from methylation/restriction state.**
2. **Donor preparation state from acceptor preparation state.**
3. **Current-round insertion overhangs from next-round release overhangs.**
4. **Single-enzyme hierarchy from complete freedom from internal restriction sites.**
5. **BsaI ecosystem compatibility from LguI's lower expected internal-site frequency.**
6. **LacZ screening from actual construct identity.**
7. **Large-DNA ligation from large-DNA transformation/propagation.**
8. **Classic strain-based MetClo from in-vitro-methylated MetClo and full UniClo.**
9. **The value of existing Type IIS part inventory from the chemistry chosen for the final very-large-DNA join.**

That representation exposes experienced-user maneuvers a basic protocol misses: rescue the same plasmid by changing its propagation host, batch-qualify methylated acceptors, choose the vector from the next-round exit geometry, localize domestication to one enzyme family, swap to LguI when native sequence dominates, adapt MetClo acceptors to an existing BsaI syntax, use in-vitro switch methylation when special strains become the bottleneck, or preserve verified MetClo subassemblies and change only the final joining layer when large-DNA transformation becomes the true limit.
