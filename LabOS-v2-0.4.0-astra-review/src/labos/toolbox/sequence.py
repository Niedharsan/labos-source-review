import io
from importlib.metadata import version
from Bio import SeqIO, Align
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
from Bio.SeqFeature import SeqFeature, FeatureLocation, CompoundLocation
from .validation import dna, integer, number, topology as check_topology, boolean
from .primitives import (circular_slice, motif_hits, uncertain_motif_hits, reverse_complement,
                         same_molecule, molecular_identity_sha256, sha256_text)


def receipt(sequence, topology="linear"):
    dna(sequence, ambiguous=True)
    check_topology(topology)
    return {"sequence": sequence, "length_bp": len(sequence), "topology": topology,
            "sequence_sha256": sha256_text(sequence),
            "molecular_identity_sha256": molecular_identity_sha256(sequence, circular=topology == "circular")}


def analyze_sequence(sequence, topology):
    dna(sequence, ambiguous=True)
    counts = {base: sequence.count(base) for base in sorted(set(sequence))}
    return {**receipt(sequence, topology), "base_counts": counts,
            "gc_percent_all_bases": 100 * (counts.get("G", 0) + counts.get("C", 0)) / len(sequence),
            "ambiguous_positions_0based": [i for i, b in enumerate(sequence) if b not in "ACGT"],
            "reverse_complement": reverse_complement(sequence)}


def extract_sequence(sequence, start, end, topology, strand):
    if strand not in ("+", "-"):
        raise ValueError("strand must be + or -")
    part = circular_slice(sequence, start, end, topology=topology)
    if strand == "-":
        part = reverse_complement(part)
    return {"sequence": part, "length_bp": len(part), "coordinates": "0-based half-open unwrapped",
            "source_start": start, "source_end": end, "strand": strand, "source_topology": topology}


def find_motif(sequence, motif, topology, both_strands):
    dna(sequence, ambiguous=True)
    dna(motif, ambiguous=True)
    check_topology(topology)
    boolean(both_strands, "both_strands")
    return {"definite_hits": motif_hits(sequence, motif, topology=topology, both_strands=both_strands),
            "potential_unresolved_hits": uncertain_motif_hits(sequence, motif, topology=topology, both_strands=both_strands),
            "motif": motif, "sequence_sha256": sha256_text(sequence)}


def translate(sequence, frame, strand, table):
    dna(sequence, ambiguous=True)
    integer(frame, "frame", 0, 2)
    integer(table, "genetic code table", 1, 33)
    if strand not in ("+", "-"):
        raise ValueError("strand must be + or -")
    oriented = sequence if strand == "+" else reverse_complement(sequence)
    coding = oriented[frame:]
    remainder = len(coding) % 3
    complete = coding[:len(coding) - remainder] if remainder else coding
    protein = str(Seq(complete).translate(table=table))
    return {"protein": protein, "frame": frame, "strand": strand, "table": table,
            "untranslated_terminal_bases": coding[-remainder:] if remainder else "",
            "stop_positions_0based_aa": [i for i, a in enumerate(protein) if a == "*"],
            "ambiguous_positions_0based_aa": [i for i, a in enumerate(protein) if a == "X"],
            "engine": f"Biopython {version('biopython')}"}


def scan_orfs(sequence, table, minimum_aa, start_codons, stop_codons, topology):
    dna(sequence)
    integer(minimum_aa, "minimum_aa", 1)
    integer(table, "table", 1, 33)
    check_topology(topology)
    for name, codons in (("start_codons", start_codons), ("stop_codons", stop_codons)):
        if not isinstance(codons, list) or not codons or any(len(dna(c, label=name)) != 3 for c in codons):
            raise ValueError(f"{name} must explicitly contain three-base codons")
    rows = []
    n = len(sequence)
    for strand, seq in (("+", sequence), ("-", reverse_complement(sequence))):
        search = seq + seq if topology == "circular" else seq
        next_stops = {}
        nearest = [None, None, None]
        for index in range(len(search) - 3, -1, -1):
            next_stops[index] = nearest[index % 3]
            if search[index:index + 3] in stop_codons:
                nearest[index % 3] = index
        for start in range(n):
            if search[start:start + 3] not in start_codons:
                continue
            stop = next_stops.get(start)
            upper = start + n if topology == "circular" else n
            if stop is None or stop + 3 > upper:
                continue
            coding = search[start:stop + 3]
            if (len(coding) - 3) // 3 >= minimum_aa:
                rows.append({"oriented_start_0based": start, "oriented_end_unwrapped": stop + 3,
                    "top_strand_start_0based": start if strand == "+" else (n - (stop + 3)) % n,
                    "top_strand_end_unwrapped": stop + 3 if strand == "+" else (n - (stop + 3)) % n + len(coding),
                    "strand": strand, "wraps_origin": stop + 3 > n,
                    "coding_sequence": coding, "protein": str(Seq(coding).translate(table=table))})
    return {"orfs": rows, "table": table, "start_codons": start_codons, "stop_codons": stop_codons,
            "minimum_aa": minimum_aa, "model": "exact start-to-first-in-frame-stop; complete ORFs only"}


def align_sequences(target, query, mode, match_score, mismatch_score, open_gap_score, extend_gap_score, max_alignments=5):
    dna(target, ambiguous=True); dna(query, ambiguous=True)
    if len(target) * len(query) > 25_000_000:
        raise ValueError("Alignment exceeds cell budget; use sandboxed CLI alignment for larger inputs")
    if mode not in ("global", "local"):
        raise ValueError("mode must be global or local")
    integer(max_alignments, "max_alignments", 1, 100)
    for name, value in (("match_score", match_score), ("mismatch_score", mismatch_score),
                        ("open_gap_score", open_gap_score), ("extend_gap_score", extend_gap_score)):
        number(value, name)
    aligner = Align.PairwiseAligner(mode=mode, match_score=match_score, mismatch_score=mismatch_score,
                                   open_gap_score=open_gap_score, extend_gap_score=extend_gap_score)
    alignments = aligner.align(target, query)
    rows = []
    import itertools
    for a in itertools.islice(alignments, max_alignments + 1):
        rows.append({"score": a.score, "coordinates": a.coordinates.tolist(),
                     "target_aligned": str(a[0]), "query_aligned": str(a[1])})
    return {"alignments": rows[:max_alignments], "truncated": len(rows) > max_alignments,
            "scoring": {"mode": mode, "match": match_score, "mismatch": mismatch_score,
                        "gap_open": open_gap_score, "gap_extend": extend_gap_score},
            "engine": f"Biopython {version('biopython')}"}


def compare_sequences(candidate, expected, topology, reverse_complement_equivalent):
    dna(candidate, ambiguous=True); dna(expected, ambiguous=True)
    check_topology(topology); boolean(reverse_complement_equivalent, "reverse_complement_equivalent")
    if topology == "circular" and not reverse_complement_equivalent:
        equivalent = len(candidate) == len(expected) and candidate in (expected + expected)
    else:
        equivalent = same_molecule(candidate, expected, circular=topology == "circular",
                                   linear_reverse_complement_equivalent=reverse_complement_equivalent)
    return {"same_molecule": equivalent, "exact_same_text": candidate == expected,
            "length_difference": len(candidate) - len(expected), "topology": topology,
            "reverse_complement_equivalent": reverse_complement_equivalent,
            "positional_substitutions": [{"position_0based": i, "expected": b, "candidate": a}
                for i, (a, b) in enumerate(zip(candidate, expected)) if a != b] if len(candidate) == len(expected) and topology == "linear" else None,
            "candidate_sha256": sha256_text(candidate), "expected_sha256": sha256_text(expected)}


def parse_document(content, format):
    if format not in ("fasta", "genbank"):
        raise ValueError("format must be fasta or genbank")
    if not isinstance(content, str) or len(content.encode()) > 20_000_000:
        raise ValueError("Document exceeds text size budget")
    records = list(SeqIO.parse(io.StringIO(content), format))
    if not records:
        raise ValueError("No sequence records were parsed")
    return serialize_records(records, sha256_text(content), format)


def serialize_records(records, document_hash, format):
    result = []
    for r in records:
        seq = str(r.seq)
        # Sequence documents are parsed, not cleaned. Case/masking stays visible.
        dna(seq.upper(), ambiguous=True)
        result.append({"id": r.id, "name": r.name, "description": r.description, "sequence": seq,
            "length_bp": len(seq), "topology": r.annotations.get("topology", "unknown"),
            "annotations": {k: v for k, v in r.annotations.items() if k != "references"},
            "features": [{"type": f.type, "location": str(f.location),
                "parts": [{"start": int(p.start), "end": int(p.end), "strand": p.strand,
                           "start_position_type": type(p.start).__name__, "end_position_type": type(p.end).__name__}
                          for p in f.location.parts] if f.location else [],
                "qualifiers": f.qualifiers} for f in r.features]})
    return {"records": result, "document_sha256": document_hash, "format": format}


def annotate_features(sequence, features, topology):
    dna(sequence, ambiguous=True); check_topology(topology)
    rows = []
    for f in features:
        if set(f) != {"label", "start", "end", "strand"}:
            raise ValueError("Feature requires label/start/end/strand; no annotation is inferred")
        rows.append({**f, **extract_sequence(sequence, f["start"], f["end"], topology, f["strand"])})
    return {"features": rows, "sequence_sha256": sha256_text(sequence),
            "coordinate_system": "0-based half-open unwrapped; coordinates preserved"}


def export_sequence(sequence, format, name, topology, features=None):
    dna(sequence, ambiguous=True); check_topology(topology)
    if format not in ("fasta", "genbank"):
        raise ValueError("format must be fasta or genbank")
    if not isinstance(name, str) or not name or any(c.isspace() for c in name) or len(name) > 16:
        raise ValueError("Use a 1-16 character identifier without whitespace; identifier was not shortened")
    record = SeqRecord(Seq(sequence), id=name, name=name, description=name)
    record.annotations = {"molecule_type": "DNA", "topology": topology}
    for feature in features or []:
        if set(feature) != {"label", "type", "start", "end", "strand"}:
            raise ValueError("Export features require label/type/start/end/strand")
        start, end, strand = feature["start"], feature["end"], feature["strand"]
        extract_sequence(sequence, start, end, topology, strand)
        integer(start, "feature start", 0, len(sequence) - 1)
        integer(end, "feature end", start + 1, start + len(sequence))
        strand_value = 1 if strand == "+" else -1
        if end <= len(sequence):
            location = FeatureLocation(start, end, strand=strand_value)
        else:
            parts = [FeatureLocation(start, len(sequence), strand=strand_value),
                     FeatureLocation(0, end - len(sequence), strand=strand_value)]
            location = CompoundLocation(parts if strand == "+" else list(reversed(parts)))
        record.features.append(SeqFeature(location, type=feature["type"], qualifiers={"label": [feature["label"]]}))
    if format == "fasta" and record.features:
        raise ValueError("FASTA cannot preserve features; explicitly select GenBank or remove features")
    out = io.StringIO()
    SeqIO.write(record, out, format)
    return {"content": out.getvalue(), "format": format, **receipt(sequence, topology)}


def junction_window(sequence, boundary, left_bases, right_bases, topology, strand):
    """Extract an explicitly chosen boundary's flanks, without inferring a junction."""
    dna(sequence,ambiguous=True);check_topology(topology)
    integer(boundary,'boundary',0,len(sequence))
    integer(left_bases,'left_bases',0,len(sequence))
    integer(right_bases,'right_bases',0,len(sequence))
    if not 0<left_bases+right_bases<=len(sequence):
        raise ValueError('Junction window must span 1..molecule length; no flank was resized')
    result=extract_sequence(sequence,boundary-left_bases,boundary+right_bases,topology,strand)
    # Split in the requested oriented representation, not the top-strand view.
    split=left_bases if strand=='+' else right_bases
    return {**result,'source_boundary_0based':boundary,
        'oriented_boundary_offset':split,'left_flank':result['sequence'][:split],
        'right_flank':result['sequence'][split:],'sequence_sha256':sha256_text(sequence),
        'interpretation':'Exact supplied boundary window only; no junction identity, frame or biological validity inferred'}
