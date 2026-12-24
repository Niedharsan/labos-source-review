# Third-party molecular backends

This file records external molecular-design packages installed behind the platform's swappable backend adapters. It is an engineering compliance record, not legal advice. Before a commercial release, review the exact packaged versions, transitive dependencies, trademarks, patents and distribution model with qualified counsel.

Mature native scientific engines are authoritative for the operations they implement. Production scientific paths fail closed when a required native engine is unavailable; project-owned code may provide orchestration, material-state/provenance overlays, or explicitly labelled partial models only where no equivalent native operation is being claimed. Backend implementations may be replaced behind stable LangGraph tool contracts without changing the model-facing surface.

## pydna

- Repository: https://github.com/pydna-group/pydna
- Package: `pydna`
- Integrated adapter capability: n-fragment homologous/Gibson/HiFi/In-Fusion assembly verification
- Reviewed package version: `5.5.16`
- Declared licence: BSD 3-Clause style licence
- Commercial-use engineering policy: permitted, subject to the licence conditions below

Copyright (c) 2013-2026 Björn Johansson,
Centro de Biologia Molecular e Ambiental (CBMA)/Department of Biology,
University of Minho, Braga, Portugal
All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that:

1. Source redistributions retain the copyright notice, licence conditions and disclaimer.
2. Binary redistributions reproduce those notices in documentation or other supplied materials.
3. Contributor or institution names are not used for endorsement without written permission.

The software is provided by its copyright holders and contributors "as is"; consult the packaged pydna licence for the complete disclaimer.

## DnaCauldron

- Repository: https://github.com/Edinburgh-Genome-Foundry/DnaCauldron
- Package: `dnacauldron`
- Integrated adapter capability: full-source Type IIS restriction/ligation simulation, unique-product validation and hierarchical MoClo AssemblyPlan execution
- Reviewed package version: `2.0.12`
- Declared licence: MIT
- Commercial-use engineering policy: permitted, subject to retention of the copyright and permission notice
- Runtime behavior: optional dependency; raw-source Golden Gate/MoClo simulation fails explicitly when it is absent
- Adapter version: `1.0.0`

The v3 Golden Gate engine uses `Type2sRestrictionAssembly` for complete source molecules. Hierarchical raw-source MoClo uses `AssemblyPlan`, allowing actual intermediate products to become inputs to dependent stages. A separate project-owned mode remains available when the caller supplies already-cleaved payload sequences and explicit fusion sites; that mode does not pretend to simulate enzyme cleavage.

Copyright (c) Edinburgh Genome Foundry, University of Edinburgh and contributors. The MIT copyright and permission notice distributed with the exact dependency version must be retained in applicable source or binary distributions.

## DNA Chisel

- Repository: https://github.com/Edinburgh-Genome-Foundry/DnaChisel
- Package: `dnachisel`
- Integrated adapter capability: host-aware codon adaptation, translation-preserving motif removal, GC constraints and protected sequence ranges
- Reviewed package version: `3.2.16`
- Declared licence: MIT
- Commercial-use engineering policy: permitted, subject to retention of the copyright and permission notice
- Runtime behavior: optional dependency; absence returns an explicit backend-unavailable result rather than silently pretending optimisation occurred

The adapter accepts DNA Chisel's built-in species tables, a manually versioned offline Danio rerio table and validated user-supplied codon-usage tables. It independently post-checks translation, forbidden motifs, protected ranges and every requested GC window.

Copyright (c) Edinburgh Genome Foundry, University of Edinburgh and contributors. The MIT copyright and permission notice distributed with the exact dependency version must be retained in applicable source or binary distributions.

## Biopython

- Repository: https://github.com/biopython/biopython
- Package: `biopython`
- Integrated adapter capability: pairwise construct/read alignment, orientation selection, aggregate coverage, substitution/indel reporting and quality-aware construct-relative QC
- Reviewed package version: `1.87`
- Declared licence: Biopython License Agreement plus bundled third-party notices
- Commercial-use engineering policy: permitted under the declared licence, subject to retaining applicable notices
- Runtime status: core backend dependency rather than an optional molecular add-on

## seqfold

- Repository: https://github.com/Lattice-Automation/seqfold
- Package: `seqfold`
- Reviewed package version: `0.10.2`
- Declared licence: MIT
- Active scope: permissive single-strand DNA/RNA minimum-free-energy fallback when the isolated ViennaRNA environment is not installed
- Important boundary: seqfold is not used for RNA heterodimer/cofold or ensemble accessibility and does not substitute for ViennaRNA in those operations

## ViennaRNA

- Repository: https://github.com/ViennaRNA/ViennaRNA
- Isolated package pin: `ViennaRNA==2.7.2`
- Runtime state: optional local isolated environment created by `scripts/setup_rna_science_sidecar.command`; not installed in `backend/.venv`
- Active scope: RNA MFE, partition-function ensemble accessibility and RNA-RNA cofold calculations
- Licence boundary: ViennaRNA uses its own redistribution/commercial-product terms rather than the permissive LabOS-core licences. Do not vendor its source into LabOS; review the upstream terms before distributing a product that includes it.
- Execution boundary: local subprocess only; no network egress

## OSTIR

- Repository: https://github.com/barricklab/ostir
- Isolated package pin: `OSTIR==1.1.3`
- Declared licence: GPL-3.0-or-later
- Runtime state: optional local isolated environment; not linked/imported by the LabOS core process
- Active scope: calibrated bacterial translation-initiation/RBS prediction; it uses ViennaRNA for thermodynamics
- LabOS design scope: bounded candidate-sequence search only; every candidate is scored by OSTIR
- Execution boundary: local subprocess only; no network egress

## mappy / minimap2

- Repository: https://github.com/lh3/minimap2
- Package: `mappy`
- Reviewed package version: `2.31`
- Declared licence: MIT
- Runtime state: active inside `VALIDATE_CONSTRUCT_IDENTITY` for Nanopore/full-plasmid reads
- Active scope: read-to-reference mapping, long-read coverage and structural alignment evidence
- Circular plasmids: LabOS maps against a doubled reference, then normalizes all reported coordinates back to one canonical plasmid copy

## pyspoa

- Repository: https://github.com/nanoporetech/pyspoa
- Package: `pyspoa`
- Reviewed package version: `0.3.2`
- Declared licence: MIT
- Runtime state: active inside `VALIDATE_CONSTRUCT_IDENTITY` when multiple compatible noisy long reads require consensus
- Active scope: partial-order consensus only; mappy remains the read-to-reference authority and every consensus is remapped to the expected construct before identity claims

## pySBOL3 / SBOL-utilities

- Repository: https://github.com/SynBioDex/pySBOL3
- Packages: `sbol3`, `sbol-utilities`
- Reviewed package versions: `sbol3==1.2.0.post0`, `sbol-utilities==1.0a17`
- Declared licence: MIT for the reviewed packages
- Runtime state: pySBOL3 is active through `app.services.sbol_interop`; SBOL-utilities remains installed for standards-compatible conversion/utility support where needed
- Active scope: exact DNA Sequence/Component interchange and coordinate-preserving SequenceFeature import/export
- Authority boundary: SBOL is an interchange representation, not biological evidence and not proof that a physical molecule exists
- Persistence boundary: imported exact bases use the existing `SequenceRecord` and `ExternalSequenceRef` registry; LabOS does not maintain a competing SBOL-specific molecular identity database

## External reference services

### NCBI E-utilities

- Access method: official NCBI E-utilities `EFetch` against `nuccore`
- Active scope: explicit nucleotide accession/version resolution to FASTA sequence
- Persistence: the exact sequence is checksum-deduplicated into `SequenceRecord`; accession/version/retrieval provenance is retained in `ExternalSequenceRef`
- Boundary: this is retrieval of an explicitly requested public accession, not a biological architecture selector

### Ensembl REST

- Existing active scope: gene/transcript/CDS/cDNA/genomic-region reference resolution
- P12 boundary: Ensembl remains authoritative for biological gene/transcript/genomic context; the molecular reference layer does not reproduce that logic

### Addgene

- Active P12 scope: resolve exact Addgene-linked records already stored in LabOS
- Boundary: no undocumented scraping or guessed plasmid map is used when an exact Addgene sequence is absent; an authoritative map must be imported first

## Project-owned deterministic engines

The following capabilities do not depend on proprietary TeselaGen code:

- explicit-cleaved-fragment Golden Gate simulation with exact fusion-site sequence construction;
- empirical ligation-fidelity calculation from a supplied, provenance-labelled ligation matrix;
- biological-context reconciliation using sequence/annotation evidence and relevance-aware blocking;
- versioned offline zebrafish codon-use data and custom-table validation;
- FASTQ text parsing, Phred trimming, junction mutation rejection and construct-relative VCF-like reporting;
- typed single-construct assembly reporting that returns `assembly_report_incomplete` when required evidence is absent.

## Active isolated backend

- OpenCloning-LinkML `1.0.0` — MIT; installed for construction-lineage interchange.
- OpenCloning `1.9.5` — MIT; installed in `~/.venvs/opencloning-labos` and served by the LabOS launchd sidecar on `127.0.0.1:8020`. OpenCloning is the required LabOS backend for fixed-boundary and Gibson reaction-primer generation. The sidecar is isolated because its web-stack requirements conflict with LabOS runtime pins; pydna remains the LabOS PCR and assembly simulator, and primer generation fails closed when the sidecar is unavailable.

The registry also contains placeholders that are not current runtime dependencies:

- DNAWeaver — MIT
- DNA Features Viewer — MIT

No package with an unknown or non-commercial licence is approved by the runtime commercial policy. Public availability without an explicit licence is treated as `unknown`, not as permission to use or redistribute.
