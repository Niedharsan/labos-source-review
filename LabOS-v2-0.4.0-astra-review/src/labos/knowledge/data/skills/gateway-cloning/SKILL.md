# Gateway Recombinational Cloning — scientific reference

This is imported scientific knowledge, not an executable workflow. The persistent scientist interprets the objective, chooses methods and designs, evaluates exceptions, and reviews evidence. Preserve supplied design values.

Source report: `reports/method_gateway-cloning_practical_reasoning.md` (SHA256 `02168b674d983d9fa66d65d68ac8d2faab4b656b6eaf68b843fe6f576a670919`). Research date: 2026-08-14.
The 24 practical observations are retrieved separately with `filters={"method_id":"gateway-cloning","facet":"observation"}`.
Source grades/confidence and citations are inherited from the provided synthesis; primary documents have not been independently reverified by this import.

## Scope

This report treats Gateway as the bacteriophage-λ-derived site-specific recombination system commercialized by Invitrogen/Thermo Fisher. It covers:

- **BP recombination:** attB-flanked DNA × attP donor vector → Entry clone with attL-flanked insert.
- **LR recombination:** attL Entry clone × attR Destination vector → Expression/Destination clone with attB-flanked insert.
- **MultiSite Gateway:** compatible families of att sites that permit ordered assembly of multiple Entry clones.
- **Entry-clone alternatives:** BP, TOPO, and conventional restriction/ligation routes.
- **Workflow bypasses:** combined BP/LR, direct attL-PCR-to-LR variants, PCR-fusion/Gateway, and same-antibiotic-marker rescue strategies.
- **Hybrid strategies:** Gateway + PCR, overlap-extension PCR, In-Fusion/Gibson-like assembly, Golden Gate, and vector-cassette conversion.

The objective is not to declare Gateway “good” or “bad.” It is to represent which transformations can be changed while preserving the requested final biological function.

## Canonical mechanism

Gateway derives from λ phage integration/excision. In the standard cloning implementation:

1. A DNA fragment is given compatible **attB** sites, typically by PCR.
2. BP Clonase catalyzes recombination between matching attB and attP sites in a Donor vector, producing an **Entry clone** in which the insert is flanked by attL sites.
3. LR Clonase catalyzes recombination between the Entry clone's attL sites and matching attR sites in a Destination vector.
4. The resulting expression clone contains the transferred insert flanked by attB-derived junctions.
5. Donor/Destination vectors commonly contain a **ccdB** negative-selection cassette; recombination replaces the cassette in the desired plasmid.
6. Direction and MultiSite order are encoded by the identities/orientations of compatible att-site families rather than by homologous overlaps or restriction overhangs.

Unlike Gibson or Golden Gate, Gateway's recombination sites are not merely transient reagent-recognition sequences. **att-derived sequence generally persists at the transferred cassette boundaries**, and in protein fusions those bases can encode additional amino acids.

## Hidden constraints

1. **Destination architecture must be considered before Entry-clone primer design.** Whether the insert needs its own ATG or stop codon depends on N-/C-terminal fusion design and reading frame.
2. **att-site sequence is a final-sequence consequence.** Gateway does not generally produce a sequence-neutral junction.
3. **Entry clone ≠ obligatory BP product.** Thermo explicitly supports BP, TOPO, and restriction/ligation routes into Entry vectors.
4. **Long attB-tailed primers can become a PCR problem.** Thermo's attB Adapter PCR deliberately moves part of the att sequence into universal secondary primers.
5. **ccdB selection depends on host genotype.** Unrecombined ccdB vectors require ccdB-resistant propagation strains; recombinant-product selection should use a ccdB-sensitive host.
6. **F′/ccdA-containing strains can weaken negative selection.** Thermo troubleshooting specifically warns against inappropriate strains for LR product selection.
7. **Destination-vector integrity is not guaranteed forever.** Partial/full ccdB-cassette deletion can produce LR background even when the recombination design is correct.
8. **Entry and Destination antibiotic markers are part of selection logic, not merely inventory metadata.** Same-marker combinations complicate direct discrimination.
9. **However, antibiotic selection does not guarantee that only one plasmid is present in a colony.** A 2025 study documented cotransformation and persistence of the unselected pDONR Entry plasmid in a substantial subset of Gateway expression-clone colonies.
10. **MultiSite att sites are a formal grammar.** “Gateway-compatible” does not imply that arbitrary Entry clones can be mixed.
11. **Older three-fragment MultiSite and MultiSite Pro can be mutually incompatible at the vector/att-site level even though they use the same BP/LR enzyme families.**
12. **Large inserts and large vectors shift which step is limiting.** Thermo reports BP with pDONR to be more tolerant of large inserts than TOPO Entry cloning; large Destination vectors can benefit from linearization.
13. **TOPO entry cloning has its own end-chemistry constraints.** Directional pENTR/D-TOPO depends on its defined directional end architecture.
14. **Protein-fusion designs may inherit att-derived peptide.** Thermo notes that Gateway-derived residues can remain between tag and protein.
15. **“No colonies” can arise at three layers:** recombination chemistry, transformation/selection, or biological propagation of the final construct.
16. **MultiSite failure may be caused by one Entry clone, not the whole reaction.** Control-substitution logic can isolate the incompatible/bad component.
17. **Recombination is highly sequence-specific but PCR-derived payload sequence is only as accurate as the amplification step.**
18. **Gateway is proprietary at the recombination-reagent layer.** Existing Entry/Destination inventory can justify the dependency; greenfield designs may have sequence/scar or reagent alternatives.
19. **A useful Entry clone is inventory.** Its value rises when the same ORF/cassette will be transferred into many Destination vectors.
20. **Conversely, Entry-clone isolation can be unnecessary overhead** for one-off average-sized single-insert workflows.

## Route-enabling modifications

High-value route changes found:

- Add attB sites and desired start/stop/frame sequence in PCR primers.
- Use **attB Adapter PCR** to avoid very long gene-specific primers.
- Create an Entry clone with directional TOPO instead of BP.
- Create an Entry clone by conventional restriction/ligation into a pENTR vector.
- Use a **single-step combined BP/LR** reaction when Entry-clone isolation is unnecessary.
- Use **Rapid One-Step Gateway / attL-adaptor PCR** methods to create LR-ready linear substrates and eliminate the BP intermediate in specialized workflows.
- Build a fusion cassette by overlap-extension PCR from existing Entry clones, then LR it directly into a Destination vector.
- Convert an existing vector into a Gateway Destination vector with a reading-frame cassette.
- Choose among Gateway reading-frame cassettes rather than forcing the insert sequence into the wrong frame.
- For large Destination vectors, linearize within the Gateway cassette when manufacturer guidance indicates this is useful.
- For long inserts, prefer a BP/pDONR route over TOPO Entry cloning when TOPO insert-size tolerance is the bottleneck.
- When Entry and Destination vectors share the same antibiotic marker, use a **linear attL substrate** made by PCR or selective restriction digestion so the parental Entry backbone cannot simply survive selection.
- Use MultiSite Gateway to assemble promoter/ORF/terminator or other ordered modules when preserving reusable modules matters more than scarlessness.
- Combine Gateway with Golden Gate/Gibson/In-Fusion so Gateway handles vector-context transfer while another method handles sequence-scar-sensitive internal assembly.
- Add a protease-cleavage strategy to mitigate an unwanted Gateway-derived peptide in recombinant protein workflows when near-native protein termini matter.
- Reuse verified Entry clones rather than re-amplifying the same ORF for every expression context.

## Hybrid strategies

### PCR + Gateway
PCR can add attB sites, start/stop codons, reading-frame adjustments, linkers, cleavage sites, or mutations. Adapter PCR makes the long Gateway tails modular rather than fully gene-specific.

### TOPO + Gateway
Directional TOPO or TA-type Entry vectors can capture a PCR product directly into an attL-flanked Entry vector, bypassing BP chemistry for Entry-clone generation.

### Restriction/ligation + Gateway
pENTR vectors support conventional cloning into the Entry backbone. This is useful when a verified restriction fragment already exists or PCR is undesirable.

### Overlap-extension PCR + Gateway
Published PCR-fusion/Gateway workflows assemble multiple PCR fragments into an attL-flanked fusion product and then use LR for high-efficiency transfer into a Destination vector.

### In-Fusion / Gibson-like assembly + Gateway
Overlap-based methods can construct or modify Entry/Destination plasmids without introducing extra Gateway sites inside the payload; Gateway can then be reserved for the outer reusable transfer step.

### Golden Gate + Gateway
Golden GATEway and other hybrid systems use Golden Gate for modular internal construction and Gateway for recombinational movement into expression contexts. This is especially useful when internal junctions should avoid large att scars but the outer cassette benefits from Gateway's vector library.

### Gateway + protein-tag cleavage
If att-derived peptide between an affinity tag and target is undesirable, a protease-cleavage site can be included in an appropriate Entry/destination architecture so the tag/linker can later be removed.

## Failure / rescue map

| Observed failure | Causes worth separating | Discriminating check | Rescue routes | Predictable pre-experiment? |
|---|---|---|---|---|
| BP gives few/no colonies | bad attB PCR product, long/difficult insert, wrong donor/att pairing, poor transformation | PCR identity; positive BP control; exact att compatibility | adapter PCR; cleaner PCR product; pDONR instead of TOPO; alternate Entry route | Often |
| LR gives few/no colonies | bad Entry clone, damaged Destination cassette, wrong host, large construct, toxic/unstable product | LR positive control; vector integrity; host genotype; substitute control Entry clone | repair/replace destination; linearize large vector; change host; rebuild bad Entry clone | Often |
| High LR background without Entry clone | ccdB cassette deletion/instability, contamination, inappropriate host | transform Destination alone; sequence/cassette check; contamination controls | re-isolate intact Destination in ccdB-resistant host; change unstable backbone | Often |
| Correct-size expression clone gives unexpected extra plasmid band | Entry-plasmid cotransformation | Entry-backbone-specific PCR/digest/sequence | isolate a clean colony/subclone and explicitly screen for Entry backbone | No, but now known |
| Same antibiotic marker on Entry and Destination | parental Entry plasmid survives same selection | compare plasmid backbones or Entry-specific PCR | PCR-amplify attL insert cassette or restriction-remove Entry backbone before LR | Yes |
| Wrong fusion protein/frame | ATG/stop or frame incompatible with destination tags/reading-frame cassette | translate final in-silico product | redesign primer ends or choose another reading-frame/destination vector | Yes |
| Unexpected peptide between tag and protein | attB-derived coding sequence | translate exact junction | cleavage-site strategy; choose alternative cloning method when exact native sequence required | Yes |
| MultiSite gives no product | one incompatible Entry clone, wrong att family/order, wrong system version | replace one Entry at a time with validated control; att-site graph | rebuild only offending Entry clone or correct site family | Yes |
| TOPO Entry cloning fails for long insert | TOPO size sensitivity | compare insert length/route | use BP/pDONR or another Entry construction route | Yes |
| Large Destination vector LR performs poorly | topology/size burden | compare standard vs linearized recipient; positive control | manufacturer-supported linearization within Gateway cassette | Yes |
| Destination stock will not propagate | ccdB-sensitive host used | host genotype | propagate unrecombined vector in ccdB-resistant strain | Yes |
| Expression-clone selection background persists | host carries ccdA/F′ or cassette is compromised | host genotype + destination-only control | use ccdB-sensitive host and verified intact cassette | Yes |

## Reagent / inventory knowledge

- BP and LR Clonase are proprietary enzyme mixes; inventory matters because many practical shortcuts still depend on at least LR chemistry.
- **pDONR vectors, pENTR vectors, Destination vectors and MultiSite donor vectors are not interchangeable labels.** Their att-site pairs and resistance markers determine route compatibility.
- Directional pENTR/D-TOPO can be a fast Entry route but has a more limited practical insert-size range than pDONR/BP according to Thermo's current FAQ.
- Gateway Vector Conversion System cassettes are available in different reading-frame versions; the correct one depends on the intended fusion architecture.
- Unrecombined Destination/Donor plasmids carrying ccdB require a ccdB-resistant propagation host such as DB3.1 or a commercial ccdB Survival strain.
- Recombinant product selection needs a ccdB-sensitive host so negative selection actually works.
- Destination-vector stocks should be treated as functionally sensitive inventory: an unnoticed ccdB cassette deletion converts a normally low-background LR reaction into a high-background one.
- The chloramphenicol-resistance element linked to many Gateway ccdB cassettes can help maintain cassette integrity during propagation; exact selection requirements are vector/manual-specific.
- Existing sequence-verified Entry clones are high-value reusable inventory because an LR transfer does not require re-PCR of the payload.

## Pre-experiment predictors

1. **att-site grammar validator.** Parse every attB/attP/attL/attR identity and orientation and prove that the proposed BP/LR or MultiSite reaction has a unique compatible product.
2. **Final recombination simulation.** Do not stop at the Entry clone. Compute the exact expression-clone sequence after LR, including the precise att-derived boundary sequence.
3. **Translation/frame validation.** Translate across N-terminal tag → att junction → ORF and ORF → att junction → C-terminal tag. Check initiating ATG, stop ownership, fusion frame, and residual Gateway-derived amino acids.
4. **Entry-route comparison.** Given insert size and source, compare BP/pDONR, pENTR/TOPO, restriction/ligation pENTR, direct attL-PCR, and combined BP/LR rather than assuming BP is mandatory.
5. **Primer-complexity predictor.** Flag gene-specific Gateway primers that become very long; test whether adapter PCR can move most of the att sequence into universal primers.
6. **TOPO-vs-BP size flag.** If a long insert is being routed through a TOPO Entry vector, surface pDONR/BP as an alternative based on manufacturer size guidance.
7. **Destination-cassette integrity check.** Sequence/annotate both attR sites, ccdB and associated cassette marker before consuming LR reagent, especially when a no-Entry background control is high.
8. **Host-genotype check.** Distinguish ccdB-resistant propagation hosts from ccdB-sensitive product-selection hosts and flag F′/ccdA contexts that can compromise negative selection.
9. **Selection-marker compatibility.** Compare Entry and Destination antibiotic markers. If identical, generate a route to remove the selectable Entry backbone before LR.
10. **Cotransformation-risk-aware validation.** Design at least one Entry-backbone-specific diagnostic when clone purity matters; selection for the Destination plasmid is not proof that the Entry plasmid is absent.
11. **Large-vector topology flag.** If the Destination vector is unusually large, search for a safe cassette-local linearization site as a manufacturer-supported rescue.
12. **MultiSite positional compatibility.** Encode donor-vector type, att family, `r` orientation, position and Destination-vector outer sites as explicit metadata.
13. **Legacy-vs-Pro compatibility check.** Detect when a construct mixes old three-fragment MultiSite/Tol2kit architecture with MultiSite Pro.
14. **PCR-derived sequence-risk accounting.** Mark which regions were re-amplified during Entry generation, same-marker rescue, attL-direct routes, or PCR-fusion; increase validation burden accordingly.
15. **Scar acceptability check.** Decide whether the exact requested DNA/protein can tolerate Gateway boundary sequence before investing in Gateway-specific intermediates.
16. **Reusable-inventory search.** Query existing Entry clones before designing primers. An already verified compatible Entry clone can collapse a new build to an LR transfer.
17. **Destination-conversion feasibility.** Given a preferred non-Gateway vector, determine whether one Gateway cassette insertion plus the correct reading-frame version creates a reusable destination.
18. **Hybrid-route equivalence.** Prove whether Golden Gate/Gibson/In-Fusion inside the cassette plus Gateway outside yields the same requested biological payload with fewer problematic att scars.

## Things an AI might overlook

- **Gateway is a transfer system, not only an Entry-clone creation method.** The Entry clone may be created by BP, TOPO, or restriction/ligation.
- **The final Destination vector should influence the very first primer.** ATG, stop and reading-frame decisions are not safely deferred.
- **Long att primers have a manufacturer-supported workaround.** Adapter PCR turns most of the recombination site into reusable universal-primer sequence.
- **The Entry clone can be skipped.** Combined BP/LR and specialized attL-PCR workflows make that intermediate optional for some one-off builds.
- **But the Entry clone can also be the most valuable object in the workflow.** For a reused ORF, sequence verification is amortized over many LR transfers.
- **A large insert failing in TOPO does not mean it is too large for Gateway.** The BP/pDONR route has different size behavior.
- **The Entry backbone is not required for LR if a correct linear attL cassette can be supplied.** This unlocks same-antibiotic-marker rescues.
- **A custom vector can be made Gateway-compatible locally.** Whole-backbone replacement is usually unnecessary.
- **Reading-frame cassettes are vector-design tools.** Changing the Destination cassette can be cleaner than editing every ORF.
- **MultiSite Gateway is a grammar, not generic multiframe recombination.**
- **Old MultiSite and MultiSite Pro parts may use incompatible grammars despite sharing the Gateway name and enzyme families.**
- **att sequence can encode peptide.** “Recombination is precise” does not mean “the final protein has native junctions.”
- **Protease removal can solve a protein-product problem without solving the DNA-scar problem.**
- **High LR background may be a damaged Destination stock, not failed Clonase.**
- **The correct host changes by stage.** ccdB resistance is desirable while propagating the unrecombined vector and undesirable when using ccdB as product-selection logic.
- **An expression-clone colony can contain the Entry plasmid too.** Antibiotic selection and plasmid incompatibility do not guarantee a single plasmid species.
- **Gateway can be only the outer layer of a hybrid route.** Seamless assembly can construct the cassette; Gateway can transfer it.
- **When exact native junction sequence is non-negotiable, Gateway's persistent att boundaries are a design-level constraint, not a troubleshooting problem.**

## Contradictory / uncertain evidence

1. **“The Entry clone is mandatory.”** Canonically useful but false as a universal statement. Thermo supports combined BP/LR for ordinary single inserts, and peer-reviewed rapid-one-step attL-PCR methods bypass isolated Entry clones.
2. **“Gateway is sequence independent.”** It is independent of internal restriction sites, but not independent of **boundary sequence consequences**: att-derived sequence remains and can be translated.
3. **“Selection gives pure expression clones.”** ccdB plus differential antibiotic resistance strongly enriches desired products, yet Geer & Charette 2025 showed that an unselected Entry plasmid can coexist in selected colonies.
4. **“Same antibiotic marker makes LR unusable.”** It complicates selection, but PCR-generated or restriction-generated linear attL substrates provide experimentally supported workarounds.
5. **“TOPO and BP are equivalent Entry routes.”** Both can produce Entry clones, but Thermo reports different size tolerance; long inserts should not be assumed to behave identically.
6. **Large DNA limits are formulation- and route-dependent.** Thermo reports no theoretical BP limit and an in-house 12-kb BP test while separately stating that Gateway recombination can occur with much larger DNA; those statements should not be converted into a universal guaranteed maximum.
7. **Destination-vector linearization:** older Gateway practice often recommended it broadly, whereas current Thermo support states ordinary vectors do not require it and reserves the benefit mainly for large Destination vectors.
8. **att-derived peptide functional impact:** Thermo cites examples where Gateway-derived residues did not prevent correct localization of tested fusion proteins. That does not establish that such residues are neutral for all proteins.
9. **Protease cleavage:** can make the isolated protein more native-like, but the DNA remains non-native and cleavage can leave residues.
10. **MultiSite compatibility:** the underlying Clonase enzymes can be shared while individual Entry/Destination vector systems remain incompatible. Toolkit-level compatibility must be checked separately.
11. **Forum advice on enzyme amount, overnight reactions, and reagent thrift** was inconsistent and often anecdotal. Unsupported quantitative shortcuts were deliberately excluded from the structured recommendations.
12. **Homemade Clonase substitution:** searches found the biochemical components of the proprietary mixes but did not yield a sufficiently validated, maintained, drop-in open formulation to recommend as established practice.

## Research gaps

- A modern open-source Gateway design engine that fully models single-site plus every MultiSite att grammar and legacy-system compatibility.
- Comparative prospective data for BP, TOPO, direct attL-PCR, combined BP/LR, and seamless-hybrid routes on the same difficult inserts.
- Better quantitative models of Gateway performance as a function of plasmid size, topology, repeat content and host genotype.
- Independent replication and scope mapping of the 2025 Gateway Entry-plasmid cotransformation observation across different pDONR/Destination origins and transformation methods.
- A validated predictor for whether att-derived peptide will perturb a particular protein, tag, localization signal or disordered terminus.
- A database mapping common Addgene Gateway Entry clones to compatible Destination vectors while explicitly tracking ATG/stop/frame conventions.
- A deterministic route planner for same-antibiotic-marker Gateway pairs.
- Better guidance for exact-sequence constructs where Gateway inventory exists but final att scars are unacceptable.
- Open/reproducible alternatives to proprietary Clonase reagents with modern multi-lab validation.
- Comparative stability data for custom ccdB Destination cassettes across vector backbones and propagation hosts.
- Software that treats a selected bacterial colony as potentially containing **multiple plasmid species**, not automatically one construct.

## Full sources

### Primary / method / comparative literature

1. Hartley JL, Temple GF, Brasch MA. **DNA cloning using in vitro site-specific recombination.** *Genome Research* 10:1788–1795 (2000). DOI: https://doi.org/10.1101/gr.143000
2. Magnani E, Bartling L, Hake S. **From Gateway to MultiSite Gateway in one recombination event.** *BMC Molecular Biology* (2006). https://pmc.ncbi.nlm.nih.gov/articles/PMC1702363/
3. Petersen LK et al. **A Gateway MultiSite Recombination Cloning Toolkit.** (2011). https://pmc.ncbi.nlm.nih.gov/articles/PMC3170369/
4. Liang X et al. **Single Step BP/LR Combined Gateway Reactions.** *BioTechniques* (2013). DOI: https://doi.org/10.2144/000114101
5. Kumar K, Yadav S, Purayannur S, Verma PK. **An Alternative Approach in Gateway Cloning when the Bacterial Antibiotic Selection Cassettes of the Entry Clone and Destination Vector are the Same.** *Molecular Biotechnology* 54:133–140 (2013). DOI: https://doi.org/10.1007/s12033-012-9549-0
6. Xu R, Li QQ. **Protocol: Streamline cloning of genes into binary vectors in Agrobacterium via the Gateway TOPO vector system.** (2008). https://pmc.ncbi.nlm.nih.gov/articles/PMC2257932/
7. Atanassov II et al. **A simple, flexible and efficient PCR-fusion/Gateway cloning procedure for gene fusion, site-directed mutagenesis, short sequence insertion and domain deletions and swaps.** *Plant Methods* 5:14 (2009). https://doi.org/10.1186/1746-4811-5-14
8. Fu C et al. **Rapid one-step recombinational cloning.** (2008). https://pmc.ncbi.nlm.nih.gov/articles/PMC2396420/
9. Liao L et al. **Fusion-PCR generates attL recombination site adaptors and allows Rapid One-Step Gateway cloning.** *Biochimie* (2020). PubMed: https://pubmed.ncbi.nlm.nih.gov/32325113/
10. Park J, Throop AL, LaBaer J. **Site-Specific Recombinational Cloning Using Gateway and In-Fusion Cloning Schemes.** *Current Protocols in Molecular Biology* 110 (2015). https://pmc.ncbi.nlm.nih.gov/articles/PMC4492480/
11. Kirchmaier S et al. **Golden GATEway Cloning – A Combinatorial Approach to Generate Fusion and Recombination Constructs.** *PLoS ONE* (2013). https://pmc.ncbi.nlm.nih.gov/articles/PMC3792108/
12. Geer CL, Charette JM. **An artifact of recombinatorial cloning challenges established beliefs of plasmid cotransformation, selection, and maintenance.** *Biochemistry and Cell Biology* (2025). DOI: https://doi.org/10.1139/bcb-2025-0096
13. Reece-Hoyes JS, Walhout AJM. **Gateway Recombinational Cloning.** *Cold Spring Harbor Protocols* / methods resource (2018). https://pmc.ncbi.nlm.nih.gov/articles/PMC5935001/
14. Reece-Hoyes JS, Walhout AJM. **Using Multisite LR Cloning to Generate a Destination Clone.** (2018). https://pmc.ncbi.nlm.nih.gov/articles/PMC5934998/
15. Karimi M, Depicker A, Hilson P. **Recombinational Cloning with Plant Gateway Vectors.** (2007). https://pmc.ncbi.nlm.nih.gov/articles/PMC2151728/

### Manufacturer / authoritative technical resources

16. Thermo Fisher Scientific. **Gateway Recombination Cloning Technology.** https://www.thermofisher.com/uk/en/home/life-science/cloning/gateway-cloning/gateway-technology.html
17. Thermo Fisher Scientific. **Gateway Recombination and Seamless Cloning Support / Getting Started.** https://www.thermofisher.com/uk/en/home/technical-resources/technical-reference-library/cloning-technical-support-center/recombination-based-cloning/recombination-based-cloning-getting-started.html
18. Thermo Fisher Scientific. **Gateway Entry Clones.** https://www.thermofisher.com/uk/en/home/life-science/cloning/gateway-cloning/entry-clones.html
19. Thermo Fisher Scientific. **Gateway Vector Conversion System FAQs.** https://www.thermofisher.com/order/catalog/product/11828029/faqs
20. Thermo Fisher Scientific. **pENTR/D-TOPO Cloning Kit / FAQs.** https://www.thermofisher.com/order/catalog/product/K240020
21. Thermo Fisher Scientific. **pENTR/TEV/D-TOPO Cloning Kit.** https://www.thermofisher.com/order/catalog/product/K252520
22. Thermo Fisher Scientific. **LR Clonase II / BP Clonase II FAQs.** https://www.thermofisher.com/order/catalog/product/11791100/faqs
23. Thermo Fisher Scientific. **Clonase Enzymes selection guide.** https://www.thermofisher.com/uk/en/home/life-science/cloning/gateway-cloning/clonase-enzyme.html
24. Thermo Fisher Scientific. **Gateway Cloning Protocols.** https://www.thermofisher.com/uk/en/home/life-science/cloning/gateway-cloning/protocols.html

### Nonprofit / core-facility / community resources

25. Addgene. **Plasmids 101: Gateway Cloning.** https://blog.addgene.org/plasmids-101-gateway-cloning
26. Addgene. **Plasmids 101: CcdB – The Toxic Key to Efficient Cloning.** https://blog.addgene.org/plasmids-101-ccdb-the-toxic-key-to-efficient-cloning
27. EMBL Protein Expression & Purification Core Facility. **Recombination-based cloning: Gateway.** https://www.embl.org/groups/protein-expression-purification/services/strategy-and-construct-design/recombination-based-cloning-gateway/
28. Kwan Lab. **Tol2kit Protocols** — current note on old three-part MultiSite vs MultiSite Gateway Pro compatibility. https://tol2kitkwan.genetics.utah.edu/index.php/Protocols

### Software / design resources

29. SnapGene. **Gateway Cloning Technique / simulation.** https://www.snapgene.com/guides/gateway-cloning
30. Geneious Prime. **Single Site Gateway Cloning tutorial.** https://www.geneious.com/tutorials/gateway-cloning

### Forum / ResearchGate searches used for saturation, not promoted without stronger evidence

- ResearchGate: BP reaction troubleshooting; LR cloning failures; ccdB propagation questions; same-marker Gateway discussions; attL-PCR questions.
- Reddit / r/labrats: ccdB selection and LR troubleshooting threads.
- These sources were used to identify recurring practical hypotheses. Numerical reaction shortcuts, claims about “bad Clonase,” and one-off efficiency estimates were excluded unless matched by manufacturer or primary experimental evidence.
