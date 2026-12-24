# RestrictLM and RestrictNet · Technical context

The historical project files use RestrictLM for a family of experiments. RestrictNet appears in the proposal. The available records do not establish a single checkpoint corresponding to every use of that name. Cite the evaluated variant alongside each result.

## Components and evaluation

| Component | Role | Evidence boundary |
|---|---|---|
| C2 | Learned enzyme representations and a downstream selection system | The 707/720 paired-assembly result used exact input maps. Attributing this score to end-to-end learned map prediction would overstate the evidence. |
| N1-E | Learned-input comparison arm | The lineage audit reports 609/720 decisions on the paired task. |
| M1 | Frozen neural sensitivity classifier | Supplies probabilities over seven sensitivity categories to the context model. |
| M2 | Context classifier with 2,141 trainable parameters | A shared network processes each methylation context, sums the representations and predicts one of five statuses. The study used 191 saved C2 enzyme vectors. |

The paired study counted 120 substrate pairs in two directions across three seeds. Its 720 decisions include repeated cases. In a separate synthetic donor study, the original system scored 0/72 on the methylation-required condition, M2 scored 51/72 and M2 with an additional distance check scored 64/72. Each condition used 24 synthetic plasmids across three checkpoints sharing one M2 classifier. The distance check was added after error inspection. These are simulation results. They do not measure experimental cloning success.

A control using random enzyme representations also reached the reported classifier accuracy after learning sensitivity facts. That limits the evidence for a unique advantage of the learned representations. The archived rules and classifier also agreed on the assessed site decisions in the reported comparison.

## Relationship to LabOS

The IL6 trace contains no RestrictLM inference. The v2 source provides a general resource interface. A future adapter could expose prediction results with a checkpoint identifier, confidence, input provenance and limitations, allowing the existing event store to retain them for review. The handoff contains the interface and technical documentation. Model weights, training code and a deployed adapter are outside this source package.

Sources include the 9 December checkpoint lineage audit and the 17 December M2, donor and restriction-model control reports. These figures refer to those archived studies.
