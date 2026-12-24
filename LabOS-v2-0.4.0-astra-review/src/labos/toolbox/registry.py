"""Catalog metadata and schemas, not a biological planner or method router."""
import inspect
import os
from importlib.metadata import version
from ..resources import Resource
from . import sequence, molecular, crispr
from .databases import Databases, PublicHTTP, PUBLIC_HOSTS
from .workspace import Workspace, DockerRunner

MOLECULE = {"oneOf": [
    {"type": "object", "properties": {"sequence": {"type": "string"}, "circular": {"type": "boolean"}},
     "required": ["sequence", "circular"], "additionalProperties": False},
    {"type": "object", "properties": {"watson": {"type": "string"}, "crick": {"type": "string"}, "ovhg": {"type": "integer"}},
     "required": ["watson", "crick", "ovhg"], "additionalProperties": False}]}

INTEGERS = {"start", "end", "frame", "table", "minimum_aa", "max_alignments", "max_products", "max_results", "max_characters", "timeout_seconds", "max_output_bytes", "max_bytes", "sequence_id", "limit", "offset", "boundary", "left_bases", "right_bases", "guide_length", "cut_offset"}
BOOLEANS = {"both_strands", "reverse_complement_equivalent", "circular", "allow_blunt", "allow_partial_overlap", "circular_only", "greedy", "multi_site_only", "overwrite"}
NUMBERS = {"match_score", "mismatch_score", "open_gap_score", "extend_gap_score", "mv_conc", "dv_conc", "dntp_conc", "dna_conc", "temp_c"}
ARRAYS = {"enzymes", "fragments", "overlaps", "start_codons", "stop_codons"}


def schema(handler):
    properties, required = {}, []
    for name, parameter in inspect.signature(handler).parameters.items():
        if name in INTEGERS or parameter.annotation is int:
            spec = {"type": "integer"}
        elif name in BOOLEANS:
            spec = {"type": "boolean"}
        elif name in NUMBERS:
            spec = {"type": "number"}
        elif name in ARRAYS:
            spec = {"type": "array", "items": {"type": "string"}}
        elif name == "molecules":
            spec = {"type": "array", "items": MOLECULE, "minItems": 1, "maxItems": 8}
        elif name == "features":
            spec = {"type": "array", "items": {"type": "object"}}
        else:
            spec = {"type": "string"}
        if parameter.default is None:
            spec = {"anyOf": [spec, {"type": "null"}]}
        elif parameter.default is not inspect.Parameter.empty:
            spec = {**spec, "default": parameter.default}
        if parameter.default is inspect.Parameter.empty:
            required.append(name)
        properties[name] = spec
    return {"type": "object", "properties": properties, "required": required, "additionalProperties": False}


def resources(workspace_root=None, image="labos-science:phase2", hosts=None):
    workspace = Workspace(workspace_root or ".labos/workspace")
    runner = DockerRunner(workspace, image=image)
    db = Databases(PublicHTTP(hosts or PUBLIC_HOSTS), workspace)
    definitions = [
        ("analyze_sequence", sequence.analyze_sequence, "Sequence length, base counts, GC, reverse complement and exact identity", "sequence dna gc identity"),
        ("extract_sequence", sequence.extract_sequence, "Extract exact 0-based half-open unwrapped interval on supplied strand; never clip boundaries", "sequence feature coordinate circular"),
        ("junction_window", sequence.junction_window, "Extract an explicitly supplied junction boundary and flanks with exact strand/circular coordinates; no biological validation inferred", "junction sequence coordinates orientation"),
        ("map_crispr_pam", crispr.map_crispr_pam, "Map all local protospacer/PAM geometries with explicit length, PAM side and cut offset; no guide selection, ranking or off-target claim", "crispr pam guide coordinates"),
        ("find_motif", sequence.find_motif, "Map exact/IUPAC motifs and unresolved substrate matches", "motif annotation restriction site"),
        ("translate", sequence.translate, "Translate supplied frame, strand and genetic code; report residual bases and stops", "translation orf frame protein"),
        ("scan_orfs", sequence.scan_orfs, "Enumerate complete ORFs using explicitly supplied start/stop codons and code table", "orf frame coding translation"),
        ("align_sequences", sequence.align_sequences, "Pairwise alignment with supplied mode and scores; alternatives remain visible", "alignment mutation comparison"),
        ("compare_sequences", sequence.compare_sequences, "Compare exact construct identity with explicit topology and strand-equivalence rules", "construct compare mutation sequence identity"),
        ("parse_sequence_document", sequence.parse_document, "Parse supplied FASTA or GenBank document, retaining feature qualifiers and coordinates", "sequence plasmid annotation genbank fasta"),
        ("annotate_features", sequence.annotate_features, "Inspect supplied feature coordinates and exact strand-oriented sequences; no biological features inferred", "plasmid annotate feature coordinate"),
        ("export_sequence", sequence.export_sequence, "Export exact sequence and supplied features to FASTA or GenBank text", "sequence export genbank fasta plasmid"),
        ("restriction_map", molecular.restriction_map, "Map supplied enzymes with exact strand cut coordinates and overhangs; no enzyme suitability decision", "restriction enzyme site digest overhang"),
        ("digest", molecular.digest, "Simulate supplied restriction digest and return all native duplex fragments and end geometry", "restriction digest enzyme fragment"),
        ("ligate", molecular.ligate, "Enumerate ligations of supplied duplexes under explicit blunt/partial-overlap/topology options", "ligation sticky blunt overhang assembly"),
        ("restriction_ligation", molecular.restriction_ligation, "Enumerate products of a supplied enzyme/duplex restriction-ligation operation", "restriction ligation assembly enzyme"),
        ("golden_gate", molecular.golden_gate, "Simulate supplied Type IIS restriction-ligation substrates and enzymes, preserving byproducts and sites", "golden gate typeiis bsai bbsi assembly"),
        ("gateway", molecular.gateway, "Enumerate native Gateway BP/LR products with explicit greedy/multisite/topology options", "gateway recombination bp lr multisite assembly"),
        ("overlap_assembly", molecular.overlap_assembly, "Construct supplied ordered fragments with exact explicit overlaps; never resize overlaps", "gibson infusion in-fusion seamless overlap oligo assembly"),
        ("simulate_pcr", molecular.simulate_pcr, "Enumerate exact-match PCR products using explicitly supplied annealing sequences, tails and topology", "pcr primer template clamp scar spacer"),
        ("primer_thermodynamics", molecular.primer_thermodynamics, "Calculate Primer3 Tm, hairpin and homo/heterodimer thermodynamics under supplied conditions", "primer oligo tm thermodynamics dimer hairpin"),
        ("workspace_read", workspace.read, "Read exact UTF-8 file from this scientist workspace with SHA256 provenance", "file workspace inspect read"),
        ("workspace_write", workspace.write, "Write supplied exact UTF-8 text deterministically; no inference in file saving", "file workspace write script export"),
        ("write_fasta", workspace.write_fasta, "Save your exact FASTA content unchanged, with syntax checks and SHA256; no extra inference", "file fasta write export"),
        ("write_csv", workspace.write_csv, "Save your exact CSV content unchanged, with syntax checks and SHA256; no extra inference", "file csv write export"),
        ("parse_sequence_file", workspace.parse_sequence_file, "Parse explicit workspace FASTA/GenBank/SnapGene file and retain compound features without format guessing", "file workspace plasmid annotation snapgene genbank fasta"),
        ("workspace_list", workspace.list_files, "List scientist workspace artifacts and file sizes", "file workspace list artifact"),
        ("run_code", runner.run, "Run supplied Python or Bash in network-disabled restricted Docker; Biopython, pydna, primer3, MAFFT and BLAST available", "python bash cli code script sandbox biopython software alignment"),
        ("ncbi_fetch", db.ncbi_fetch, "Fetch explicit NCBI nucleotide accession with exact identity, annotations and provenance", "ncbi sequence database accession plasmid genbank"),
        ("ncbi_search", db.ncbi_search, "Run supplied exact Entrez search query in explicitly selected database", "ncbi entrez search protein gene assembly sra database"),
        ("pubmed_search", db.pubmed_search, "Search supplied PubMed query and retrieve actual article abstracts and attribution", "pubmed literature article research search"),
        ("ensembl_lookup", db.ensembl_lookup, "Retrieve exact Ensembl species/gene symbol metadata and expanded transcripts", "ensembl gene species database lookup"),
        ("ensembl_sequence", db.ensembl_sequence, "Retrieve supplied stable ID and explicit genomic/cDNA/CDS/protein sequence type", "ensembl sequence database transcript protein"),
        ("ensembl_region", db.ensembl_region, "Fetch exact Ensembl assembly and 1-based inclusive interval with identity checks", "ensembl genomic chromosome region sequence"),
        ("ucsc_sequence", db.ucsc_sequence, "Fetch exact UCSC genome/chromosome 0-based half-open interval without alias guessing", "ucsc genomic chromosome genome region sequence"),
        ("fetch_document", db.fetch_document, "Retrieve supplied public literature/vendor/protocol/plasmid URL; source bytes/hash retained on explicit download", "vendor manufacturer neb protocol plasmid snapgene literature document url database"),
    ]
    # Independent inventories. The scientist chooses the exact tool/source; no
    # component resolver, suitability ranking, automatic fallback or API writes.
    import tomllib
    from pathlib import Path
    from .library import LabLibrary, database_url
    from .external_catalog import ExternalPlasmidCatalog
    config_path = Path(os.environ.get('LABOS_CONFIG', 'labos.toml'))
    config = tomllib.loads(config_path.read_text()).get('library', {}) if config_path.is_file() else {}
    library = LabLibrary(database_url(config.get('database_env_file')))
    external = ExternalPlasmidCatalog(os.environ.get('LABOS_EXTERNAL_PLASMID_CATALOG') or config.get('external_plasmid_catalog'))
    definitions += [
        ('search_library', library.search_library, 'Read-only literal search of existing LabOS library: plasmid, sequence, component, feature, enzyme, primer, oligo or reagent; stored ID order, no automatic selection', 'library inventory search'),
        ('get_library_item', library.get_library_item, 'Read one existing LabOS library item by exact type and ID, including stored availability and provenance; sequence-record bodies fetched separately', 'library inventory item'),
        ('get_sequence', library.get_sequence, 'Read exact stored LabOS sequence by sequence_id with metadata and sequence SHA256; no redesign or cleanup', 'library sequence read'),
        ('get_features', library.get_features, 'Read stored annotations and qualifiers by LabOS sequence_id; retain native 1-based inclusive coordinates unchanged', 'library sequence features'),
        ('external_plasmid_catalog', external.search, 'Explicitly search locally imported DNASU bulk metadata; external inventory only, no lab-library fallback or network', 'external dnasu catalog search'),
        ('get_external_catalog_item', external.get_item, 'Read an explicitly chosen external catalog item ID and original bulk metadata', 'external dnasu catalog item'),
        ('get_external_catalog_sequence', external.get_sequence, 'Read an explicitly chosen external catalog item ID and its imported FASTA sequence and source hashes; annotations are not inferred', 'external dnasu catalog sequence'),
    ]
    from .molecular_library import MolecularLibrary
    molecular_library = MolecularLibrary(
        os.environ.get('LABOS_MOLECULAR_LIBRARY') or config.get('molecular_library'),
        config.get('plannotate_adapter'))
    definitions += [
        ('search_molecular_library', molecular_library.search_molecular_library, 'Search the local molecular corpus; compact metadata only; trusted plasmids deduplicated; select plasmid, part/insert or unvalidated explicitly', 'molecular library plasmid insert search'),
        ('get_molecular_record', molecular_library.get_molecular_record, 'Read exact molecular record metadata, provenance and existing/cached annotations; no full sequence', 'molecular library record annotation'),
        ('get_molecular_sequence', molecular_library.get_molecular_sequence, 'Explicitly retrieve exact deposited molecular sequence and checksum by stable record ID', 'molecular library sequence plasmid insert'),
        ('annotate_molecular_record', molecular_library.annotate_molecular_record, 'Reuse deposited annotations or run local pLannotate on an unannotated trusted plasmid and save/cache provisional results', 'molecular library annotate plannotate'),
    ]
    result = []
    enzyme_tags = tuple(str(e).casefold() for e in molecular.AllEnzymes)
    for rid, handler, description, tags in definitions:
        kind = "database" if getattr(handler, "__self__", None) is db or getattr(handler, "__self__", None) in (library, external, molecular_library) else "tool"
        tag_values = tuple(tags.split())
        if rid in ("restriction_map", "digest", "restriction_ligation"):
            tag_values += enzyme_tags
        result.append(Resource(rid, kind, description, tag_values, source=f"local:{handler.__module__}.{handler.__qualname__}",
            parameters=schema(handler), handler=handler, metadata={
                'pure': handler.__module__ in (sequence.__name__, molecular.__name__, crispr.__name__),
                'parallel_safe': rid not in {'workspace_read','workspace_write','write_fasta','write_csv','parse_sequence_file','workspace_list','run_code','annotate_molecular_record'},
                'parallel_group': 'ncbi' if rid in {'ncbi_fetch','ncbi_search','pubmed_search'} else ('molecular' if handler.__module__ == molecular.__name__ else None),
                'chain_safe': rid in {'map_crispr_pam','junction_window','analyze_sequence','extract_sequence','find_motif','translate','scan_orfs','align_sequences','compare_sequences','parse_sequence_document','annotate_features','export_sequence','restriction_map','digest','ligate','restriction_ligation','golden_gate','gateway','overlap_assembly','simulate_pcr','primer_thermodynamics','workspace_write','write_fasta','write_csv'}}))
    result.append(Resource("scientific_libraries", "software", "Installed Python scientific libraries and CLI tools", ("python", "software", "biopython", "pydna", "primer3", "mafft", "blast"),
        content=f"Biopython {version('biopython')}; pydna {version('pydna')}; primer3-py {version('primer3-py')}. Use run_code to import these libraries in Docker. MAFFT and BLAST CLI are available in the image. Network access is through explicit retrieval tools, not sandbox code.", source="local:requirements-science.txt"))
    return result
