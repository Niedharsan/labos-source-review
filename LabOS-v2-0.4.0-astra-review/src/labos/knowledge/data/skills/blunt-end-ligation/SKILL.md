# Blunt-End Ligation Cloning — scientific reference

This is imported scientific knowledge, not an executable workflow. The persistent scientist interprets the objective, chooses methods and designs, evaluates exceptions, and reviews evidence. Preserve supplied design values.

Source report: `reports/method_blunt-end-ligation_practical_reasoning.md` (SHA256 `f0879d881e69a34fd410309232220801d64ef0f9287a5cac15123792f242a985`). Research date: 2026-09-02.
The 24 practical observations are retrieved separately with `filters={"method_id":"blunt-end-ligation","facet":"observation"}`.
Source grades/confidence and citations are inherited from the provided synthesis; primary documents have not been independently reverified by this import.

## Scope

Blunt-end ligation cloning joins double-stranded DNA molecules whose termini contain **no single-stranded overhang**. The classic reaction uses T4 DNA ligase to create phosphodiester bonds between juxtaposed blunt DNA ends.

Blunt ends can arise from several routes:

- a restriction enzyme that naturally cuts blunt;
- PCR with a proofreading polymerase that predominantly produces blunt products;
- fill-in of a 5′ overhang;
- removal of a 3′ overhang;
- nuclease removal of a 5′ overhang;
- mechanical/end-repair workflows that convert heterogeneous ends to blunt, phosphorylated DNA;
- synthetic duplex oligos or adapters prepared with blunt termini.

The method's unusual design property is that **all ordinary blunt ends are physically compatible with one another**. This creates route flexibility—two fragments do not need matching restriction overhangs—but it also removes sequence-encoded orientation and makes vector self-ligation, insert concatemers, and multi-insert products important competing topologies.

The central practical question is:

> When no convenient cohesive-end route exists, can the exact molecules be converted to a useful blunt-end/phosphate architecture that preserves the desired final sequence or acceptable sequence consequences, while suppressing empty-vector and wrong-topology products strongly enough that blunt ligation becomes a rational route?

This report deliberately separates blunt-end ligation from:

- **conventional sticky-end restriction cloning**, already covered separately;
- **TA cloning**, where complementary single-base A/T overhangs provide transient pairing;
- **TOPO blunt cloning**, where topoisomerase replaces conventional T4 ligase chemistry;
- **Gibson/HiFi/SLIC/TEDA**, where homology rather than blunt-end collision specifies the junction.

---

## Canonical mechanism

T4 DNA ligase catalyzes phosphodiester-bond formation between a **5′ phosphate** and adjacent **3′ hydroxyl** in duplex DNA. ATP and Mg²⁺ are required cofactors for the ligase reaction.

For ordinary blunt cloning:

1. Generate a linear vector with two blunt termini.
2. Generate a blunt-ended insert.
3. Ensure that ligatable junctions contain the necessary 5′ phosphate(s).
4. Mix insert and vector with T4 DNA ligase.
5. Productive intermolecular collisions create vector–insert junctions.
6. A circular recombinant plasmid is transformed into a host.
7. Remaining nicks can be repaired after transformation if at least one strand at each junction was covalently joined strongly enough to maintain a transformable circle.

Unlike cohesive ends, blunt ends do not have complementary single-stranded bases that transiently hold intended partners together. This is the core reason that blunt ligation typically requires more deliberate control of **DNA concentration, topology, ligase formulation, selection architecture, and background**.

A key bookkeeping rule is:

> A blunt DNA end can be geometrically correct yet chemically unligatable if the required 5′ phosphate is missing.

This matters especially for PCR products, because ordinary unmodified PCR primers generally create 5′-hydroxyl termini, whereas restriction digestion ordinarily produces phosphorylated DNA ends.

---

# Hidden constraints

1. **All blunt ends are compatible, so orientation is not encoded by end sequence.**
2. **The same compatibility permits insert–insert and vector–vector ligation.**
3. **A correct-size recombinant can contain multiple insert copies.**
4. **The number and orientation of inserts therefore require explicit validation.**
5. **A PCR product made with ordinary unphosphorylated primers can be blunt but still lack the 5′ phosphate needed for ligation to a fully dephosphorylated vector.**
6. **Vector dephosphorylation is a background-control maneuver, not a free default.** It changes which strands can be sealed.
7. **Residual phosphatase can destroy newly relevant phosphate groups or interfere with downstream ligation if not removed/inactivated appropriately.**
8. **Proofreading polymerases such as Phusion generate predominantly blunt products, whereas Taq-family products commonly carry non-templated 3′ additions and should not be assumed blunt.**
9. **“Polishing” ends changes sequence differently depending on end geometry.** Filling a 5′ overhang retains/adds sequence to the recessed strand; removing a 3′ overhang deletes the protruding sequence.
10. **Blunting can therefore alter a coding frame, regulatory spacing, restriction site, tag, or protein junction.**
11. **Native blunt restriction ends and polished ends are not necessarily equivalent in practical ligation behavior.** Older experimental work reported especially poor ligation for some blunt ends derived by polishing overhangs.
12. **Total DNA concentration is a topology variable.** Too little favors intramolecular events; too much can favor undesirable oligomers or inhibit recovery.
13. **Insert:vector molar ratio is not independent of total DNA concentration.**
14. **Published and manufacturer recommendations do not converge on one universal insert:vector ratio for blunt cloning.**
15. **A high insert excess can rescue poor collision probability but can also increase tandem/multiple-insert products.**
16. **Short adapters exist at extremely high molecule number per unit mass; mass-based mixing can therefore be misleading.**
17. **Large constructs can ligate correctly but transform poorly.** Ligation and transformation are distinct failure layers.
18. **PEG/macromolecular crowding can strongly stimulate blunt-end joining, but PEG-containing ligation mixtures can impair downstream transformation if used or carried over inappropriately.**
19. **ATP state matters more in blunt ligation than many users realize because the reaction is already kinetically disadvantaged.**
20. **High salt or EDTA carried from DNA cleanup can inhibit ligase even when the DNA ends are correct.**
21. **A vector-only background can come from undigested circular plasmid, self-ligated linear vector, or incompletely disrupted positive-selection cassette. These require different fixes.**
22. **ccdB-based positive-selection vectors require a ccdB-sensitive strain for selection but a ccdB-tolerant/survival context for routine propagation of intact lethal-vector stocks.**
23. **pJET-style positive-selection vectors use a different lethal-gene architecture; insert disruption, not end chemistry alone, provides background suppression.**
24. **Blunt-end T4 ligation can exhibit sequence-dependent bias.** This matters for pooled libraries even though any individual blunt pair is nominally compatible.
25. **Gel isolation can reduce undigested-vector background but introduces DNA-loss, UV-damage, and carryover risks.**
26. **One-blunt/one-cohesive cloning remains limited by the blunt junction.** The sticky end can encode orientation, but reaction conditions must still accommodate the slower blunt ligation.
27. **Blunt cloning can be sequence-neutral only when the two physical blunt boundaries are already the desired final boundaries.**
28. **Linkers/adaptors intentionally add sequence.** They expand the route space at the cost of a designed junction change.
29. **A reusable blunt vector is inventory.** It can be prepared once and used repeatedly, especially when positive selection suppresses recircularized-vector background.
30. **If exact sequence, directionality, or high fragment count are central requirements, converting to a different joining chemistry can be simpler than optimizing blunt ligation further.**

---

# Route-enabling modifications

High-value route changes found across the retained evidence:

- generate the insert directly with a proofreading polymerase rather than adding artificial restriction sites;
- convert an A-tailed/non-blunt PCR product to blunt only when TA/TOPO capture is not preferable;
- move a restriction boundary to a native blunt cutter if polishing would alter important sequence;
- fill in a 5′ overhang or remove a 3′ overhang to make otherwise incompatible restriction fragments joinable;
- blunt only one junction and preserve a cohesive end at the other junction to retain directionality;
- PCR-amplify the vector with ordinary unphosphorylated primers so the vector cannot efficiently self-ligate until a phosphorylated insert is supplied;
- add 5′ phosphates to the insert with T4 PNK or order one/both PCR primers 5′ phosphorylated;
- use asymmetric phosphorylation to make nominally blunt cloning directional;
- dephosphorylate only the vector and deliberately rely on insert phosphates to create a nicked but transformable recombinant circle;
- keep the vector's original blunt-cutting restriction enzyme in the ligation when self-ligation regenerates its site but insert ligation destroys it;
- use cycling restriction–ligation to repeatedly reclaim self-ligated vector;
- replace screening with positive selection by cloning inside ccdB or another lethal gene;
- reuse a prebuilt pCRZero/pJET-like positive-selection vector rather than regenerating a custom vector each time;
- use a blunt/TA ligase formulation or macromolecular-crowding formulation when end-joining kinetics are the bottleneck;
- clean up PEG/salt-containing ligation mixtures before electroporation;
- optimize total DNA concentration and molar ratio together rather than by mass alone;
- use high molar excess for short adaptors only with explicit multimer checking;
- reduce insert excess for large inserts/large final plasmids when concatemerization or circularization becomes limiting;
- convert a blunt end into a defined sticky/restriction end by ligating a phosphorylated adaptor/linker;
- use blunt capture only as an intermediate, then transfer the verified insert through flanking restriction or seamless-assembly interfaces;
- ligate individual library members separately and pool after ligation when equal representation matters and ligase sequence bias is suspected;
- switch to Gibson/HiFi, Golden Gate, TA/TOPO, or another route if blunt ligation is solving a problem that can instead be encoded deterministically by homology or overhangs.

---

# Hybrid strategies

## PCR + direct blunt ligation

Proofreading-polymerase PCR can create an insert whose final product is already blunt. If the vector is blunt as well, no restriction site has to be engineered into the insert.

This is especially useful when:

- no suitable restriction sites exist;
- the insert sequence must remain free of added restriction motifs;
- the vector already provides a blunt insertion locus.

The phosphate state still has to be compiled separately.

## PCR + PNK + dephosphorylated vector

A blunt PCR product can be phosphorylated after amplification or generated with 5′-phosphorylated primers. A dephosphorylated vector then has poor self-ligation ability while vector–insert joining remains possible through insert-derived 5′ phosphates.

## PCR-generated vector + phosphorylated insert

A particularly route-changing variant is to **PCR-generate the vector itself** with ordinary primers. The PCR vector lacks 5′ phosphate groups and is intrinsically resistant to self-ligation. A phosphorylated insert supplies the ligatable phosphate chemistry. A 2011 study reported high recombinant fractions using this architecture.

## Restriction digestion + polishing + blunt ligation

A sticky-ended restriction fragment can be converted to blunt with Klenow or T4 DNA polymerase. This expands the set of reusable existing fragments, but the exact sequence at the polished boundary must be recalculated.

## One cohesive end + one blunt end

If one useful directional restriction end already exists, keep it. Engineer or polish only the second end to blunt. This retains orientation information at one junction and avoids throwing away a useful cohesive interface.

Manufacturer guidance is explicit that such ligations should still be treated operationally as **blunt-end ligations**, because the blunt junction remains limiting.

## Blunt ligation + restriction selection

If empty-vector self-ligation regenerates the original restriction site but vector–insert ligation destroys it, the restriction enzyme can remain in the ligation reaction. Self-ligated vector is repeatedly reopened while recombinant products become resistant.

## Blunt ligation + positive selection

A blunt cloning site can be placed inside ccdB, a lethal restriction-enzyme gene, ParE, or another toxic cassette. Recombinant insertion disrupts the lethal gene; empty vector remains lethal in the selection strain.

This changes the problem from “make self-ligation impossible” to “make self-ligation biologically unrecoverable.”

## Blunt ligation + linkers/adaptors

A blunt fragment can first receive a phosphorylated adaptor or linker carrying a defined cohesive end or restriction site. The downstream cloning step then becomes directional/cohesive.

This is useful when a fragment is available only as blunt DNA but the final expression/vector junction benefits from a defined sticky interface.

## Blunt capture + downstream seamless assembly

Blunt ligation can be used only to capture, stabilize, or sequence a PCR product. Once verified, the insert can be transferred by Gibson/HiFi, Golden Gate, Gateway, restriction cloning, or another route.

---

# Failure / rescue map

| Observed failure | Causes worth separating | Discriminating checks | Rescue routes | Predictable pre-experiment? |
|---|---|---|---|---|
| No colonies, positive transformation control works | failed ligation, missing 5′ phosphate, inactive ATP/ligase, salt/EDTA inhibition, residual phosphatase | phosphate audit; ligase control; DNA cleanup review | phosphorylate required ends; fresh ligase buffer; remove inhibitors | Often |
| Many vector-only colonies | uncut parent vector, self-ligation, failed positive selection | vector-only transformation; restriction map; host genotype | gel/column isolate linear vector; dephosphorylate; restriction-selection; toxin vector | Often |
| Vector-only control gives zero colonies and ligation also gives zero | vector may be fully dephosphorylated while insert also lacks phosphate | end-state audit | PNK insert or 5′-phosphorylated primers | Yes |
| Correct number of colonies but low positive fraction | self-ligated vector, insert concatemerization, wrong ratio | vector-only control; colony PCR | change ratio; positive-selection vector; restriction-selection | Often |
| Multiple-insert clones | excessive insert molecule number | diagnostic digest / colony PCR | lower insert molarity; use directional method | Often |
| Approximately half inserts reversed | expected nondirectionality | orientation PCR | one-sticky/one-blunt; asymmetric phosphorylation | Yes |
| Wrong sequence at junction after polishing | fill-in/chew-back sequence consequence not modeled | compare predicted polished sequence to Sanger read | redesign boundary; different blunting enzyme; switch method | Yes |
| Taq PCR product does not blunt-clone | 3′ non-templated additions / ragged ends | polymerase/end-state audit | polish ends; reamplify with proofreader; TA/TOPO route | Often |
| Poor ligation after phosphatase treatment | phosphatase carryover, no insert phosphate | vector/insert phosphate inventory | remove/inactivate phosphatase; phosphorylate insert | Often |
| Ligation works on gel but transformation poor | PEG/salt carryover, large plasmid, poor cells | transform clean supercoiled control; purify ligation | cleanup/dialysis; electroporation-compatible ligase conditions | Partly |
| Large insert gives oligomers/low circular recovery | high DNA concentration, concatemerization, transformability | ligation gel; final plasmid size check | reduce insert excess; high-concentration ligase; cleaner transformation | Partly |
| Short insert absent or tandem | molar imbalance | molecule-count calculation | adjust ratio by fmol, not ng | Yes |
| Pooled library composition biased | ligase junction preference, input stoichiometry, amplification | NGS/variant count before and after ligation | individual ligations then pool; alternative assembly method | Partly |
| Positive-selection vector gives no colonies | lethal gene not disrupted, wrong strain, failed insert ligation | host genotype; vector control | use correct selection/propagation strain; verify insertion site | Often |
| pJET/pCRZero background unexpectedly high | incomplete lethal cassette function, vector preparation issue | empty-vector transform | regenerate/verify vector; use correct strain/selection | Often |
| Polished restriction fragment unexpectedly ligates poorly | damaged/incorrect end, over-processing, old observations of poor polished-end ligation | end-repair control | native blunt site; fresh end repair; adapter/cohesive route | Partly |

---

# Reagent / inventory knowledge

## T4 DNA ligase

T4 DNA ligase remains the core reagent because it efficiently joins blunt as well as cohesive DNA ends. Blunt joining is more demanding than sticky-end joining, so concentrated ligase or blunt/TA-optimized formulations can materially change feasibility.

## Ligase buffer

The buffer is an active reagent, not just solvent. ATP and Mg²⁺ are required. NEB specifically warns that ATP in old ligase buffer can degrade and that high salt or EDTA can inhibit ligation.

This creates a useful failure discriminator:

> A design can be chemically correct while the ligase buffer has become the failed component.

## T4 polynucleotide kinase (PNK)

PNK converts 5′-hydroxyl DNA ends to 5′-phosphorylated ends. It is especially useful for:

- blunt PCR products generated with ordinary unmodified primers;
- synthetic oligos/adaptors;
- deliberately asymmetric phosphorylation schemes.

PCR cleanup before PNK can matter because salts and other buffer components can inhibit kinase activity.

## 5′-phosphorylated primers

Ordering a PCR primer with a 5′ phosphate moves the phosphorylation operation into oligo synthesis. This can:

- eliminate a separate PNK step;
- encode directionality in asymmetric blunt-cloning schemes;
- reduce uncertainty about kinase completion.

## Phosphatases

Quick CIP, rSAP, Antarctic phosphatase, and related enzymes can suppress vector self-ligation.

But a phosphatase is only useful if:

- vector self-circularization is a real background path;
- at least one partner still supplies ligatable 5′ phosphate at each needed junction;
- phosphatase is removed or inactivated before ligation as required.

## Klenow / T4 DNA polymerase

Both are used to:

- fill a 5′ overhang, creating a blunt end;
- remove a 3′ overhang through 3′→5′ exonuclease activity.

The sequence consequence must be simulated before use.

## Mung bean nuclease

Mung bean nuclease can remove a protruding end when polymerase fill-in/chew-back would not produce the desired final sequence. This is especially relevant for 5′ overhang removal, which standard DNA polymerase cannot accomplish.

## Blunt/TA ligase master mixes and crowding formulations

Modern formulations use concentrated ligase and/or crowding agents to improve end joining. Primary biophysical work showed that macromolecular crowding strongly increases blunt-end ligation activity.

However, PEG-containing mixtures should not automatically be incubated for extended periods and transferred directly to electroporation without cleanup; manufacturer troubleshooting explicitly warns about transformation inhibition.

## Positive-selection vectors

Two useful inventory classes:

- **pJET1.2/blunt-style vectors:** a lethal restriction-enzyme gene is disrupted by insert ligation.
- **ccdB vectors such as pCRZero:** intact empty vector is lethal in ccdB-sensitive cells.

The value is architectural: a vector stock can be reused repeatedly so that blunt-end background is handled genetically rather than by repeated optimization of self-ligation suppression.

## Addgene pCRZero

pCRZero is currently available from Addgene as plasmid #120275 and is explicitly described as a blunt-end PCR-cloning vector using a zero-background system. Because the intact vector contains ccdB, propagation and positive selection require different host logic.

## In-house reusable pJET-style vectors

Recent studies demonstrated conversion of pJET1.2 into propagatable intermediates from which the blunt positive-selection vector can be regenerated. This is relevant to inventory-aware AI planning: a proprietary-style blunt-capture architecture can sometimes be maintained locally once an appropriate stock architecture exists.

---

# Pre-experiment predictors

## 1. Exact physical end state

For every fragment end, record:

- blunt;
- 5′ overhang;
- 3′ overhang;
- expected non-templated PCR addition;
- whether end repair is planned.

A design engine should never label a fragment merely “compatible” without showing the physical strands.

## 2. 5′ phosphate state

Record phosphate state separately for each strand/end:

- restriction-derived: typically 5′ phosphorylated;
- ordinary PCR primer-derived: typically 5′ hydroxyl;
- 5′-phosphorylated primer: phosphorylated;
- phosphatase-treated vector: dephosphorylated;
- PNK-treated product: intended phosphorylated.

This single bookkeeping capability predicts a large class of “no colonies” failures.

## 3. Polished sequence calculation

For every end-repair operation, compute the exact post-polish duplex.

A useful deterministic engine should distinguish:

- fill-in of a 5′ overhang;
- 3′ overhang removal;
- 5′ overhang nuclease removal;
- partial fill-in.

Then check:

- reading frame;
- start/stop;
- tag/linker residues;
- promoter/RBS spacing;
- restriction-site creation/destruction.

## 4. Self-ligation topology

Enumerate whether the vector can:

- self-circularize;
- dimerize;
- regenerate the restriction site;
- survive positive selection.

This predicts whether phosphatase, restriction-selection, or toxin-based selection is worth using.

## 5. Insert multimer topology

Because every blunt end is mutually compatible, enumerate:

- insert head-to-tail;
- head-to-head;
- tail-to-tail;
- multiple inserts in vector.

## 6. Molarity

Convert DNA mass to fmol. Do not infer molecule count from band intensity alone.

## 7. Total DNA concentration

Track total DNA separately from insert:vector molar ratio.

## 8. Orientation probability

If both ends are ordinary equivalent blunt ends and no asymmetric phosphate/selection is used, model both insert orientations as valid products.

## 9. Native blunt-site alternatives

Search the vector and source DNA for nearby native blunt cutters before committing to end polishing.

## 10. Restriction-selection feasibility

Simulate:

- empty-vector self-ligation;
- vector–insert ligation in both orientations;
- whether the original restriction site is recreated in each product.

## 11. Positive-selection host compatibility

For ccdB or other lethal-vector systems, check:

- propagation strain;
- selection strain;
- F-plasmid/ccdA context where relevant;
- antibiotic marker.

## 12. Transformation burden

Flag:

- very large final plasmid;
- repeats;
- potentially toxic expression;
- high salt/PEG ligation mix;
- electroporation incompatibility.

## 13. Library bias risk

If multiple blunt junction sequences compete in one pool, flag that T4 ligase end-joining is not guaranteed sequence-neutral.

---

# Things an AI might overlook

- A **blunt PCR product is not automatically ligatable**; 5′ phosphate state is a separate property.
- A **dephosphorylated vector plus unphosphorylated PCR insert** can be a perfectly designed sequence with essentially no productive ligation chemistry.
- Blunting is not sequence-neutral by definition. **Fill-in and chew-back create different final sequences.**
- Keeping **one sticky end** can preserve directionality while solving only the impossible side with blunt chemistry.
- A PCR-generated vector can suppress self-ligation **without phosphatase** because ordinary PCR ends are unphosphorylated.
- **Phosphate asymmetry can encode direction** even when both physical ends are blunt.
- Restriction enzymes can be used **during ligation as a selection mechanism**, not only before ligation.
- Positive-selection vectors can make empty-vector self-ligation biologically irrelevant.
- A blunt positive-selection vector is reusable **inventory**, not merely a kit consumable.
- Total DNA concentration and insert:vector molar ratio are different design dimensions.
- Short-fragment ligations should be reasoned about in **molecules**, not nanograms.
- PEG can improve ligation and simultaneously hurt transformation.
- Large-plasmid failure after ligation can be a transformation/propagation problem rather than a joining problem.
- For quantitative libraries, blunt ligation should not be assumed free of sequence bias.
- A blunt capture vector can be valuable even if blunt ligation is a poor final-expression-vector strategy.
- If end polishing creates an unwanted frame/scar, **changing method is often a cleaner route than “fixing” the ligation reaction.**

---

# Contradictory / uncertain evidence

## Insert:vector ratio

There is no single evidence-supported universal blunt ligation ratio.

- Bercovich et al. experimentally reported an optimum with an incoming-DNA:vector relationship around one or lower under their tested dephosphorylated-vector conditions.
- Current NEB guidance supports a broader vector:insert range corresponding to approximately 1:1 through 1:10 for single inserts.
- Thermo Fisher technical guidance commonly starts with insert excess and recommends trying multiple ratios.

These are not necessarily contradictory mechanistically because:

- vector phosphorylation differs;
- DNA concentration differs;
- insert/vector length differs;
- ligase formulation differs;
- transformation efficiencies differ;
- scoring of “recombinant yield” differs.

**AI representation:** ratio should be treated as a bounded experimental/design variable, not a rule.

## Phosphatase

Authoritative cloning guides support vector dephosphorylation when self-ligation is problematic. Specialist discussions also contain repeated reports that phosphatase treatment can make a difficult cloning worse.

The defensible interpretation is not “phosphatase is bad.” It is:

- useful when vector self-ligation is a real route;
- harmful when phosphate bookkeeping is wrong;
- harmful when residual phosphatase carries into ligation.

## PEG / crowding

Primary biophysical evidence strongly supports crowding as a stimulant of blunt-end joining. Manufacturer troubleshooting simultaneously warns that prolonged PEG-containing reactions or PEG carryover can suppress transformation/electroporation.

Therefore:

> Ligation optimization and transformation compatibility must be modeled as separate layers.

## Native blunt versus polished blunt ends

Loukianov et al. reported particularly difficult ligation for some blunt ends derived from overhangs compared with native blunt-cut ends. Modern end-repair systems are better standardized, so this should not be generalized into “polished ends are poor.”

**AI representation:** when polishing repeatedly fails, native blunt generation is a plausible rescue; not a universal preference.

## T4 ligase sequence neutrality

Blunt ends are structurally compatible regardless of sequence, but ProxiMAX work suggested sequence preferences in mixed blunt-end ligation. Large-scale ligase-bias studies have established strong sequence dependence for end joining generally, although the most comprehensive modern data focus largely on short overhangs rather than every blunt-end context.

**AI representation:** sequence bias is important for quantitative libraries; it is not a reason to predict that a specific ordinary two-fragment blunt clone will fail.

---

# Research gaps

1. Modern systematic datasets comparing **all blunt terminal dinucleotide contexts** under cloning-like T4 ligase conditions remain limited compared with cohesive-end datasets.
2. There is no universally validated algorithm that predicts blunt-ligation yield from terminal sequence, DNA concentration, topology, and ligase formulation.
3. Old observations that polished ends ligate worse than native blunt ends need modern comparative replication with current high-fidelity end-repair enzymes.
4. There is limited head-to-head evidence comparing toxin positive selection, phosphatase, and restriction-selection using the same blunt vector/insert system.
5. The transformation threshold at which PEG/crowding benefits become outweighed by carryover inhibition is formulation- and host-dependent.
6. Quantitative library bias from blunt-end ligation needs broader sequence-context profiling.
7. Asymmetric phosphorylation is experimentally established but underused; modern scalable design/automation studies are sparse.
8. Few contemporary tools explicitly model **phosphate state** despite its central role in blunt cloning.
9. The economics of maintaining reusable in-house positive-selection blunt vectors versus using direct seamless assembly depends strongly on local inventory and throughput.
10. A computational planner should be benchmarked on whether it correctly predicts when blunt-end capture is simpler than re-engineering cohesive/homology interfaces.

---

# Full sources

1. **Green MR, Sambrook J.** Cloning in Plasmid Vectors: Blunt-End Cloning. *Cold Spring Harb Protoc*. 2020. PMID 33139501. DOI: 10.1101/pdb.prot101246. https://pubmed.ncbi.nlm.nih.gov/33139501/
2. **Green MR, Sambrook J.** Cloning Polymerase Chain Reaction (PCR) Products: Blunt-End Cloning. *Cold Spring Harb Protoc*. 2021. PMID 33795461. https://pubmed.ncbi.nlm.nih.gov/33795461/
3. **Liu ZG, Schwartz LM.** An efficient method for blunt-end ligation of PCR products. *BioTechniques*. 1992. PMID 1734919. https://pubmed.ncbi.nlm.nih.gov/1734919/
4. **Weiner MP.** Directional cloning of blunt-ended PCR products. *BioTechniques*. 1993;15(3):502–505. PMID 8217165. https://pubmed.ncbi.nlm.nih.gov/8217165/
5. **Bercovich JA, Grinstein S, Zorzopulos J.** Effect of DNA concentration on recombinant plasmid recovery after blunt-end ligation. *BioTechniques*. 1992. PMID 1616707. https://pubmed.ncbi.nlm.nih.gov/1616707/
6. **Loukianov E, Loukianova T, Periasamy M.** Efficient cloning method that selects the recombinant clones. *BioTechniques*. 1997;23(2):292–295. PMID 9266085. DOI: 10.2144/97232st05. https://pubmed.ncbi.nlm.nih.gov/9266085/
7. **Russek SJ, Quirk JC, Farb DH.** Restriction selection cloning: a simple general method for the selection of recombinant DNA. 1993. PMID 8220586. https://pubmed.ncbi.nlm.nih.gov/8220586/
8. **Zimmerman SB, Pheiffer BH.** Macromolecular crowding allows blunt-end ligation by DNA ligases from rat liver or Escherichia coli. *PNAS*. 1983. PMID 6351067. DOI: 10.1073/pnas.80.19.5852. https://pubmed.ncbi.nlm.nih.gov/6351067/
9. **Hayashi K, Nakazawa M, Ishizaki Y, Obayashi A.** Influence of monovalent cations on the activity of T4 DNA ligase in the presence of polyethylene glycol. *Nucleic Acids Res*. 1985. PMID 2987879. https://pubmed.ncbi.nlm.nih.gov/2987879/
10. **Ferretti L, Sgaramella V.** Specific and reversible inhibition of the blunt end joining activity of T4 DNA ligase. *Nucleic Acids Res*. 1981. PMCID PMC327385. https://pmc.ncbi.nlm.nih.gov/articles/PMC327385/
11. **Hu LL et al.** The use of the ccdB lethal gene for constructing a zero background vector in order to clone blunt-end PCR products. *Molecular Biology*. 2010. PMID 20198872. DOI: 10.1134/S0026893310010206. https://pubmed.ncbi.nlm.nih.gov/20198872/
12. **Motohashi K.** A novel series of high-efficiency vectors for TA cloning and blunt-end cloning of PCR products. *Scientific Reports*. 2019;9:6417. PMCID PMC6478821. https://pmc.ncbi.nlm.nih.gov/articles/PMC6478821/
13. **Lan D, Yan H, Yang B, Wang Y.** Blunt-end vectors generated by polymerase chain reaction (PCR) for direct cloning of blunt-end DNA fragments. *African Journal of Biotechnology*. DOI: 10.5897/AJB10.1369. https://www.ajol.info/index.php/ajb/article/view/96091
14. **Inverse Fusion PCR Cloning.** 2012. PMCID PMC3328455. https://pmc.ncbi.nlm.nih.gov/articles/PMC3328455/
15. **Lohman GJS et al.** A single-molecule sequencing assay for the comprehensive profiling of T4 DNA ligase fidelity and bias during DNA end-joining. *Nucleic Acids Res*. 2018. PMID 29741723. https://pmc.ncbi.nlm.nih.gov/articles/PMC6061786/
16. **Mismatch discrimination and sequence bias during end-joining by DNA ligases.** *Nucleic Acids Res*. 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC9071435/
17. **ProxiMAX randomization: a new technology for non-degenerate saturation mutagenesis of contiguous codons.** *Biochemical Society Transactions*. 2013. https://portlandpress.com/biochemsoctrans/article/41/5/1189/66341/
18. **Nondegenerate Saturation Mutagenesis: Library Construction and Analysis via MAX and ProxiMAX Randomization.** 2022. PMID 35727442. https://pubmed.ncbi.nlm.nih.gov/35727442/
19. **Green MR, Sambrook J.** Attaching Phosphorylated Adaptors/Linkers to Blunt-Ended DNAs. *Cold Spring Harb Protoc*. 2019. PMID 31371475. https://pubmed.ncbi.nlm.nih.gov/31371475/
20. **Universal linker and ligation procedures for construction of genomic DNA libraries enriched for microsatellites.** PMID 10489609. https://pubmed.ncbi.nlm.nih.gov/10489609/
21. **NEB.** Tips for Maximizing Ligation Efficiencies. https://www.neb.com/en/tools-and-resources/usage-guidelines/tips-for-maximizing-ligation-efficiencies
22. **NEB.** T4 DNA Ligase troubleshooting FAQ. https://www.neb.com/en-us/faqs/what-are-some-potential-problems-with-the-ligation-reaction-using-t4-dna-ligase-that-can-lead-to
23. **NEB.** Cloning Guide / Blunting / Dephosphorylation. https://www.neb.com/en/tools-and-resources/usage-guidelines/cloning-guide
24. **NEB.** Troubleshooting Guide for End Modification. https://www.neb.com/en-us/tools-and-resources/troubleshooting-guides/troubleshooting-guide-for-end-modification
25. **Thermo Fisher Scientific.** T4 DNA Ligase FAQs. https://www.thermofisher.com/order/catalog/product/15224017/faqs
26. **Thermo Fisher Scientific.** Phusion High-Fidelity DNA Polymerase FAQs. https://www.thermofisher.com/order/catalog/product/F532S/faqs
27. **Thermo Fisher Scientific.** CloneJET PCR Cloning Kit / pJET1.2 blunt positive selection. https://www.thermofisher.com/order/catalog/product/K1231
28. **Addgene.** pCRZero plasmid #120275. https://www.addgene.org/120275/
29. **Nawawi et al.** A streamlined strategy for self-production of the pJET1.2/blunt positive selection vector. 2023. PMID 37292140. https://pubmed.ncbi.nlm.nih.gov/37292140/
30. **NEBioCalculator.** Ligation calculator. https://nebiocalculator.neb.com/
31. **SnapGene Support.** Edit DNA Ends. https://support.snapgene.com/hc/en-us/articles/10384287301780-Edit-DNA-Ends
32. **SnapGene Support.** Simulate Restriction Cloning / Blunt TOPO Cloning. https://www.snapgene.com/series/simulate-restriction-cloning
33. **ApE — A plasmid Editor.** Official site; v3.1.10.1 dated 2026-08-10. https://jorgensen.biology.utah.edu/wayned/ape/
34. **Nybo K.** DNA and general PCR methods: Blunt-end ligation. *BioTechniques*. 2010;48(4):273–275. DOI: 10.2144/000113397. Public ResearchGate record used only for historical troubleshooting context.
35. **ResearchGate specialist discussions** on failed blunt ligation, mixed blunt/cohesive ends, and phosphate/phosphatase troubleshooting. Used only as low-grade hypothesis discovery; no quantitative claim in this report depends on them.

---
