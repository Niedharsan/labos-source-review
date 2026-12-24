"""Exact operations and product enumeration; no route choice or design repair."""
import itertools
from importlib.metadata import version
from Bio.Restriction import AllEnzymes
from .validation import dna, integer, number, topology as check_topology, boolean
from .primitives import restriction_hits, uncertain_motif_hits, reverse_complement, sha256_text, circular_slice
from .sequence import receipt


def resolve_enzymes(names):
    if not isinstance(names, list) or not names or any(not isinstance(x, str) for x in names):
        raise ValueError("Provide an explicit nonempty list of enzyme names")
    catalog = {str(e): e for e in AllEnzymes}
    missing = [n for n in names if n not in catalog]
    if missing:
        raise ValueError(f"Unknown exact enzyme names: {missing}; names were not substituted")
    return [catalog[n] for n in names]


def restriction_map(sequence, enzymes, topology):
    dna(sequence, ambiguous=True); check_topology(topology)
    rows = []
    for enzyme in resolve_enzymes(enzymes):
        if enzyme.scd5 is not None or enzyme.scd3 is not None:
            raise ValueError(f"{enzyme} has secondary cuts; this mapper does not model both cut pairs")
        top = enzyme.fst5
        bottom = None if enzyme.fst3 is None else len(enzyme.site) + enzyme.fst3
        info = {"requested_name": str(enzyme), "canonical_name": str(enzyme),
            "recognition_sequence": enzyme.site, "top_cut_offset_from_recognition_start": top,
            "bottom_cut_offset_from_recognition_start": bottom,
            "overhang_type": "unknown" if top is None or bottom is None else "blunt" if top == bottom else "5prime" if top < bottom else "3prime"}
        rows.append({**info, "sites": restriction_hits(sequence, info, topology=topology),
                     "potential_unresolved_sites": uncertain_motif_hits(sequence, enzyme.site, topology=topology)})
    return {"enzymes": rows, "sequence_sha256": sha256_text(sequence), "topology": topology,
            "coordinate_system": "0-based cut boundaries and 1-based inclusive recognition sites",
            "methylation_modeled": False, "engine": f"Biopython {version('biopython')}"}


def duplex_record(value):
    from pydna.dseq import Dseq
    from pydna.dseqrecord import Dseqrecord
    if not isinstance(value, dict):
        raise ValueError("A molecule must be an explicit object")
    if set(value) == {"sequence", "circular"}:
        dna(value["sequence"]); boolean(value["circular"], "circular")
        return Dseqrecord(value["sequence"], circular=value["circular"])
    if set(value) == {"watson", "crick", "ovhg"}:
        dna(value["watson"]); dna(value["crick"]); integer(value["ovhg"], "ovhg")
        wstart, cstart = max(value["ovhg"], 0), max(-value["ovhg"], 0)
        start, end = max(wstart, cstart), min(wstart + len(value["watson"]), cstart + len(value["crick"]))
        if end <= start or value["watson"][start - wstart:end - wstart] != reverse_complement(value["crick"])[start - cstart:end - cstart]:
            raise ValueError("Supplied duplex strands are not complementary over the specified offset; no strand was repaired")
        return Dseqrecord(Dseq(value["watson"], value["crick"], ovhg=value["ovhg"]))
    raise ValueError("Supply sequence/circular or explicit watson/crick/ovhg (both strands written 5′→3′)")


def duplex_payload(record):
    seq = record.seq
    return {"duplex_span_sequence": str(seq).upper(), "length_bp": len(record),
            "watson": seq.watson.upper(), "crick": seq.crick.upper(), "ovhg": seq.ovhg,
            "circular": bool(record.circular),
            "left_end": list(seq.five_prime_end()), "right_end": list(seq.three_prime_end())}


def digest(sequence, enzymes, topology):
    dna(sequence); check_topology(topology)
    from pydna.dseqrecord import Dseqrecord
    record = Dseqrecord(sequence, circular=topology == "circular")
    cuts = list(record.cut(*resolve_enzymes(enzymes)))
    # A native no-cut result is empty; represent the unchanged substrate explicitly.
    return {"fragments": [duplex_payload(r) for r in cuts] if cuts else [duplex_payload(record)],
            "cut_occurred": bool(cuts), "source": receipt(sequence, topology), "enzymes": enzymes,
            "fragment_order": "native pydna coordinate order; no fragment selected",
            "methylation_modeled": False, "engine": f"pydna {version('pydna')}"}


def products_payload(products, max_products):
    integer(max_products, "max_products", 1, 1000)
    rows = [duplex_payload(p) for p in itertools.islice(iter(products), max_products + 1)]
    return {"products": rows[:max_products], "truncated": len(rows) > max_products,
            "selected_product": None, "engine": f"pydna {version('pydna')}",
            "model_limitations": "Sequence-level native pydna enumeration using all supplied sources; subset-only self-ligation, unrestricted multimers, kinetics, methylation, host survival and yield are not predicted"}


def ligate(molecules, allow_blunt, allow_partial_overlap, circular_only, max_products):
    from pydna.assembly2 import ligation_assembly
    boolean(allow_blunt, "allow_blunt"); boolean(allow_partial_overlap, "allow_partial_overlap"); boolean(circular_only, "circular_only")
    records = molecule_list(molecules)
    return products_payload(ligation_assembly(records, allow_blunt=allow_blunt,
        allow_partial_overlap=allow_partial_overlap, circular_only=circular_only), max_products)


def molecule_list(molecules):
    if not isinstance(molecules, list) or not 1 <= len(molecules) <= 8:
        raise ValueError("Explicit molecules must contain 1-8 records; no fragments were dropped")
    records = [duplex_record(m) for m in molecules]
    if sum(len(r) for r in records) > 200_000:
        raise ValueError("Assembly exceeds 200,000 bp execution budget; no sequence was truncated")
    return records


def restriction_ligation(molecules, enzymes, allow_blunt, circular_only, max_products):
    from pydna.assembly2 import restriction_ligation_assembly
    boolean(allow_blunt, "allow_blunt"); boolean(circular_only, "circular_only")
    return products_payload(restriction_ligation_assembly(molecule_list(molecules), resolve_enzymes(enzymes),
        allow_blunt=allow_blunt, circular_only=circular_only), max_products)


def golden_gate(molecules, enzymes, circular_only, max_products):
    selected = resolve_enzymes(enzymes)
    for e in selected:
        if e.fst5 is None or e.fst3 is None or not (e.fst5 < 0 or e.fst5 > len(e.site) or len(e.site) + e.fst3 < 0 or len(e.site) + e.fst3 > len(e.site)):
            raise ValueError(f"{e} does not have a modeled outside-recognition cut pair")
    result = restriction_ligation(molecules, enzymes, False, circular_only, max_products)
    result["model"] = "Type IIS restriction-ligation enumeration, including byproducts; no desired construct selected"
    result["post_assembly_restriction_maps"] = [restriction_map(p["duplex_span_sequence"], enzymes,
        "circular" if p["circular"] else "linear") for p in result["products"]]
    return result


def gateway(molecules, reaction_type, greedy, multi_site_only, circular_only, max_products):
    from pydna.assembly2 import gateway_assembly
    if reaction_type not in ("BP", "LR"):
        raise ValueError("Explicit Gateway reaction_type must be BP or LR; no route selected")
    for name, value in (("greedy", greedy), ("multi_site_only", multi_site_only), ("circular_only", circular_only)):
        boolean(value, name)
    return products_payload(gateway_assembly(molecule_list(molecules), reaction_type,
        greedy=greedy, multi_site_only=multi_site_only, circular_only=circular_only), max_products)


def overlap_assembly(fragments, overlaps, circular):
    """Join an AI-specified ordered/oriented fragment list with exact overlaps."""
    boolean(circular, "circular")
    if not isinstance(fragments, list) or not fragments:
        raise ValueError("Explicit ordered fragments are required")
    for fragment in fragments:
        dna(fragment)
    if not isinstance(overlaps, list) or len(overlaps) != len(fragments) - (0 if circular else 1):
        raise ValueError("Supply one exact overlap per junction, including closing junction for circular products")
    for i, overlap in enumerate(overlaps):
        dna(overlap, label=f"overlap[{i}]")
        left, right = fragments[i], fragments[(i + 1) % len(fragments)]
        if not left.endswith(overlap) or not right.startswith(overlap):
            raise ValueError(f"Junction {i}: supplied overlap does not match both exact fragment termini; overlap was not resized")
    for i, fragment in enumerate(fragments):
        incoming = len(overlaps[i - 1]) if i > 0 or circular else 0
        outgoing = len(overlaps[i]) if i < len(fragments) - 1 or circular else 0
        if incoming + outgoing > len(fragment):
            raise ValueError(f"Fragment {i}: supplied junctions overlap inside the fragment; this ordered model cannot resolve them")
    product = fragments[0]
    junctions = []
    for i, fragment in enumerate(fragments[1:]):
        overlap = overlaps[i]
        junctions.append({"left_index": i, "right_index": i + 1, "overlap": overlap,
                          "overlap_length_bp": len(overlap), "product_overlap_start": len(product) - len(overlap)})
        product += fragment[len(overlap):]
    if circular:
        closing = overlaps[-1]
        if not product.endswith(closing) or not product.startswith(closing):
            raise ValueError("Closing overlap does not match assembled termini")
        product = product[:-len(closing)]
        junctions.append({"left_index": len(fragments) - 1, "right_index": 0,
                          "overlap": closing, "overlap_length_bp": len(closing), "wraps_origin": True})
    return {**receipt(product, "circular" if circular else "linear"), "junctions": junctions,
            "model": "Exact ordered overlap product (Gibson/In-Fusion/oligo homology); no alternative junctions or routes inferred",
            "limitations": "Sequence construction only; competing products and chemistry/yield are not enumerated"}


def simulate_pcr(template, forward_annealing, reverse_annealing, forward_tail, reverse_tail, topology, max_products):
    dna(template); dna(forward_annealing); dna(reverse_annealing)
    dna(forward_tail, allow_empty=True); dna(reverse_tail, allow_empty=True)
    check_topology(topology); integer(max_products, "max_products", 1, 1000)
    from .primitives import motif_hits
    forward = motif_hits(template, forward_annealing, topology=topology, both_strands=False)
    reverse_target = reverse_complement(reverse_annealing)
    reverse = motif_hits(template, reverse_target, topology=topology, both_strands=False)
    if len(forward) * len(reverse) > 100_000:
        raise ValueError("Primer pairing exceeds enumeration budget; no binding sites were dropped")
    products = []
    for f in forward:
        for r in reverse:
            start = f["recognition_start_0based"]
            end = r["recognition_start_0based"] + len(reverse_annealing)
            if topology == "circular":
                span = (end - start) % len(template) or len(template)
                end = start + span
            if end - start < max(len(forward_annealing), len(reverse_annealing)):
                continue
            segment = circular_slice(template, start, end, topology=topology)
            product = forward_tail + segment + reverse_complement(reverse_tail)
            products.append({**receipt(product), "template_start_0based": start, "template_end_unwrapped": end,
                "forward_binding_start_0based": f["recognition_start_0based"],
                "reverse_binding_start_0based": r["recognition_start_0based"]})
            if len(products) > max_products:
                break
        if len(products) > max_products:
            break
    return {"products": products[:max_products], "truncated": len(products) > max_products,
            "binding_site_counts": {"forward": len(forward), "reverse": len(reverse)},
            "forward_primer": forward_tail + forward_annealing, "reverse_primer": reverse_tail + reverse_annealing,
            "model": "Exact-match PCR with supplied annealing sequences and tails, both primers 5′→3′; no primer redesign",
            "limitations": "Mismatched annealing, temperature-dependent binding, efficiency and incomplete products are not modeled"}


def primer_thermodynamics(primer, partner, mv_conc, dv_conc, dntp_conc, dna_conc, temp_c):
    import primer3
    dna(primer); dna(partner)
    if len(primer) > 60 or len(partner) > 60:
        raise ValueError("Primer3 structure model supports at most 60 bp here; supplied primers were not shortened")
    for name, value in (("mv_conc", mv_conc), ("dv_conc", dv_conc), ("dntp_conc", dntp_conc), ("dna_conc", dna_conc)):
        number(value, name, 0)
    number(temp_c, "temp_c")
    conditions = {"mv_conc": mv_conc, "dv_conc": dv_conc, "dntp_conc": dntp_conc, "dna_conc": dna_conc}
    structures = {}
    for name, fn, args in (("hairpin", primer3.calc_hairpin, (primer,)),
                           ("homodimer", primer3.calc_homodimer, (primer,)),
                           ("heterodimer", primer3.calc_heterodimer, (primer, partner))):
        r = fn(*args, **conditions, temp_c=temp_c)
        structures[name] = {"structure_found": r.structure_found, "tm_celsius": r.tm,
                            "dg_cal_per_mol": r.dg, "dh_cal_per_mol": r.dh, "ds_cal_per_mol_kelvin": r.ds}
    return {"tm_celsius": primer3.calc_tm(primer, **conditions), "structures": structures,
            "conditions": {**conditions, "temp_c": temp_c},
            "concentration_units": "mv/dv/dNTP: mM; DNA: nM", "engine": f"primer3-py {version('primer3-py')}"}
