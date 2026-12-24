"""Selected deterministic primitives ported from LabOS. See docs/phase2-ports.json.
Strict validation replaces permissive cleaning, topology guessing and clipping.
No planner, router, selection gate or workflow was copied.
"""
from __future__ import annotations
import hashlib
import re
import xml.etree.ElementTree as ET
from typing import Any
from .validation import dna, topology, integer


def clean_dna(sequence):
    return dna(sequence, ambiguous=True, allow_empty=True)


def normalize_topology(value):
    return topology(value)


def circular_slice(sequence, start_0based, end_0based_exclusive, *, topology="linear"):
    seq = dna(sequence, ambiguous=True)
    normalize_topology(topology)
    start = integer(start_0based, "start")
    end = integer(end_0based_exclusive, "end")
    span = end - start
    if span < 0 or span > len(seq):
        raise ValueError("Use an unwrapped ascending interval spanning at most one molecule; no interval was changed")
    if topology == "linear":
        if start < 0 or end > len(seq):
            raise ValueError("Interval exceeds linear sequence; no boundaries were clipped")
        return seq[start:end]
    start %= len(seq)
    return (seq + seq)[start:start + span]

_IUPAC_REGEX = {"A":"A", "C":"C", "G":"G", "T":"T", "R":"[AG]", "Y":"[CT]", "S":"[GC]", "W":"[AT]", "K":"[GT]", "M":"[AC]", "B":"[CGT]", "D":"[AGT]", "H":"[ACT]", "V":"[ACG]", "N":"[ACGT]"}

def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def minimal_rotation(sequence: str) -> str:
    """Return the lexicographically minimal circular rotation using Booth's algorithm."""

    seq = clean_dna(sequence)
    if not seq:
        return ""
    doubled = seq + seq
    n = len(seq)
    i, j, k = 0, 1, 0
    while i < n and j < n and k < n:
        left, right = doubled[i + k], doubled[j + k]
        if left == right:
            k += 1
            continue
        if left > right:
            i = i + k + 1
            if i <= j:
                i = j + 1
        else:
            j = j + k + 1
            if j <= i:
                j = i + 1
        k = 0
    start = min(i, j)
    return doubled[start : start + n]


def canonical_circular_sequence(sequence: str) -> str:
    """Return one origin- and strand-independent representation of circular DNA."""

    seq = clean_dna(sequence)
    if not seq:
        return ""
    return min(minimal_rotation(seq), minimal_rotation(reverse_complement(seq)))


def molecular_identity_sha256(sequence: str, *, circular: bool) -> str:
    """Hash molecular identity; circular DNA is normalized across origin and strand."""

    seq = clean_dna(sequence)
    if not seq:
        return ""
    identity_sequence = canonical_circular_sequence(seq) if circular else seq
    return sha256_text(identity_sequence)


def same_molecule(
    candidate: str,
    expected: str,
    *,
    circular: bool,
    linear_reverse_complement_equivalent: bool = False,
) -> bool:
    """Compare exact molecular identity using the one canonical identity rule."""

    left = clean_dna(candidate)
    right = clean_dna(expected)
    if len(left) != len(right):
        return False
    if circular:
        return canonical_circular_sequence(left) == canonical_circular_sequence(right)
    if left == right:
        return True
    return bool(
        linear_reverse_complement_equivalent
        and left == reverse_complement(right)
    )


def reverse_complement(sequence: str) -> str:
    table = str.maketrans("ACGTRYSWKMBDHVNacgtryswkmbdhvn", "TGCAYRSWMKVHDBNtgcayrswmkvhdbn")
    return sequence.translate(table)[::-1].upper()


def motif_hits(
    sequence: str,
    motif: str,
    *,
    topology: str = "linear",
    both_strands: bool = True,
) -> list[dict]:
    """Find IUPAC motif occurrences with explicit strand/origin evidence."""
    seq = clean_dna(sequence)
    motif = clean_dna(motif)
    if not seq or not motif:
        return []
    topology = normalize_topology(topology)
    n = len(seq)
    if len(motif) > n and topology == "circular":
        raise ValueError("Motif exceeds circular molecule length")
    extension = len(motif) - 1 if topology == "circular" else 0
    searchable = seq + seq[:extension]
    queries = [("+", motif)]
    reverse = reverse_complement(motif)
    if both_strands and reverse != motif:
        queries.append(("-", reverse))

    rows: list[dict] = []
    seen: set[tuple[int, str]] = set()
    for strand, query in queries:
        pattern = "".join(_IUPAC_REGEX[base] for base in query)
        for match in re.finditer(f"(?=({pattern}))", searchable):
            start = match.start()
            if start >= n:
                continue
            end = start + len(motif)
            if topology == "linear" and end > n:
                continue
            key = (start, strand)
            if key in seen:
                continue
            seen.add(key)
            rows.append(
                {
                    "recognition_start_0based": start,
                    "recognition_end_0based_exclusive": end % n if topology == "circular" else end,
                    "recognition_start_1based": start + 1,
                    "recognition_end_1based_inclusive": ((end - 1) % n) + 1 if topology == "circular" else end,
                    "wraps_origin": topology == "circular" and end > n,
                    "orientation": strand,
                    "matched_sequence": circular_slice(seq, start, end, topology=topology),
                }
            )
    return sorted(rows, key=lambda row: (row["recognition_start_0based"], row["orientation"]))


def uncertain_motif_hits(
    sequence: str, motif: str, *, topology: str = "linear", both_strands: bool = True
) -> list[dict]:
    """Windows containing ambiguous substrate bases compatible with a motif.

    Intersect IUPAC possibilities without enumerating sequence resolutions. This
    includes ambiguous/resolved boundaries and circular-origin windows.
    """
    from Bio.Data.IUPACData import ambiguous_dna_values

    seq, motif = clean_dna(sequence), clean_dna(motif)
    n, width = len(seq), len(motif)
    if not n or not width or width > n:
        return []
    circular = normalize_topology(topology) == "circular"
    starts = set()
    for index, base in enumerate(seq):
        if base not in "ACGT":
            for offset in range(width):
                start = index - offset
                if circular:
                    starts.add(start % n)
                elif 0 <= start <= n - width:
                    starts.add(start)
    queries = [("+", motif)]
    rc = reverse_complement(motif)
    if both_strands and rc != motif:
        queries.append(("-", rc))
    values = {key: set(value) for key, value in ambiguous_dna_values.items()}
    rows = []
    for start in sorted(starts):
        window = circular_slice(seq, start, start + width, topology=topology)
        for strand, query in queries:
            if all(values[a] & values[b] for a, b in zip(window, query)):
                rows.append(
                    {
                        "start": start + 1,
                        "end": (start + width - 1) % n + 1,
                        "orientation": strand,
                        "wraps_origin": start + width > n,
                        "matched_sequence": window,
                        "state": "potential_unresolved_site",
                    }
                )
    return rows


def restriction_hits(sequence: str, enzyme_info: dict[str, Any], *, topology: str = "linear") -> list[dict[str, Any]]:
    seq = clean_dna(sequence)
    topology = normalize_topology(topology)
    motif = enzyme_info["recognition_sequence"]
    n = len(seq)
    rows = []
    for hit in motif_hits(seq, motif, topology=topology, both_strands=True):
        orientation = hit["orientation"]
        top_offset = enzyme_info.get("top_cut_offset_from_recognition_start")
        bottom_offset = enzyme_info.get("bottom_cut_offset_from_recognition_start")
        top_unwrapped = bottom_unwrapped = None
        overhang_sequence = None
        overhang_type = enzyme_info.get("overhang_type") or "unknown"
        if top_offset is not None and bottom_offset is not None:
            start = int(hit["recognition_start_0based"])
            length = len(motif)
            if orientation == "+":
                top_unwrapped = start + int(top_offset)
                bottom_unwrapped = start + int(bottom_offset)
            else:
                top_unwrapped = start + length - int(bottom_offset)
                bottom_unwrapped = start + length - int(top_offset)
            if top_unwrapped != bottom_unwrapped:
                lo, hi = sorted((top_unwrapped, bottom_unwrapped))
                if topology == "circular" or (0 <= lo <= hi <= n):
                    piece = circular_slice(seq, lo, hi, topology=topology)
                    overhang_sequence = piece if top_unwrapped < bottom_unwrapped else reverse_complement(piece)
            else:
                overhang_sequence = ""
        rows.append(
            {
                **hit,
                "cut_within_substrate": top_unwrapped is not None and bottom_unwrapped is not None and (topology == "circular" or (0 <= top_unwrapped <= n and 0 <= bottom_unwrapped <= n)),
                "enzyme": enzyme_info["canonical_name"],
                "requested_enzyme": enzyme_info["requested_name"],
                "top_cut_0based": (top_unwrapped % n if topology == "circular" and n and top_unwrapped is not None else top_unwrapped),
                "bottom_cut_0based": (bottom_unwrapped % n if topology == "circular" and n and bottom_unwrapped is not None else bottom_unwrapped),
                "top_cut_unwrapped_0based": top_unwrapped,
                "bottom_cut_unwrapped_0based": bottom_unwrapped,
                "overhang_type": overhang_type,
                "overhang_sequence": overhang_sequence,
                "compatible_group": enzyme_info.get("compatible_group"),
            }
        )
    return rows


def _parse_pubmed_xml(xml_text: str) -> list[dict[str, Any]]:
    root = ET.fromstring(xml_text)
    articles: list[dict[str, Any]] = []
    for citation in root.findall(".//PubmedArticle"):
        medline = citation.find("MedlineCitation")
        article = citation.find(".//Article")
        if medline is None or article is None:
            continue
        pmid = _node_text(medline.find("PMID"))
        title = _mixed_text(article.find("ArticleTitle"))
        abstract_parts = []
        for node in article.findall(".//Abstract/AbstractText"):
            text = _mixed_text(node)
            label = str(node.attrib.get("Label") or "").strip()
            if text:
                abstract_parts.append(f"{label}: {text}" if label else text)
        journal = _mixed_text(article.find("Journal/Title")) or _mixed_text(article.find("Journal/ISOAbbreviation"))
        year = _publication_year(article)
        authors = []
        for author in article.findall("AuthorList/Author"):
            collective = _node_text(author.find("CollectiveName"))
            if collective:
                authors.append(collective)
                continue
            last = _node_text(author.find("LastName"))
            initials = _node_text(author.find("Initials"))
            name = " ".join(part for part in (last, initials) if part)
            if name:
                authors.append(name)
        publication_types = [
            _mixed_text(node)
            for node in article.findall("PublicationTypeList/PublicationType")
            if _mixed_text(node)
        ]
        article_ids = {}
        for node in citation.findall(".//PubmedData/ArticleIdList/ArticleId"):
            id_type = str(node.attrib.get("IdType") or "").strip().lower()
            value = _node_text(node)
            if id_type and value:
                article_ids[id_type] = value
        articles.append({
            "pmid": pmid,
            "pmcid": article_ids.get("pmc"),
            "doi": article_ids.get("doi"),
            "title": title,
            "abstract": "\n".join(abstract_parts),
            "journal": journal,
            "publication_year": year,
            "authors": authors,
            "publication_types": publication_types,
            "source_url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else None,
        })
    return articles


def _mixed_text(node: ET.Element | None) -> str:
    if node is None:
        return ""
    return "".join(node.itertext()).strip()


def _node_text(node: ET.Element | None) -> str:
    return (node.text or "").strip() if node is not None else ""


def _publication_year(article: ET.Element) -> str | None:
    for path in ("Journal/JournalIssue/PubDate/Year", "ArticleDate/Year"):
        value = _node_text(article.find(path))
        if value:
            return value
    medline_date = _node_text(article.find("Journal/JournalIssue/PubDate/MedlineDate"))
    return medline_date[:4] if len(medline_date) >= 4 and medline_date[:4].isdigit() else None


