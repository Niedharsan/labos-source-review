"""Neutral adapters derived from the reference LabOS clients, without resolvers.
The scientist explicitly chooses the provider, accession, interval and query.
"""
from datetime import datetime, timezone
import hashlib
import json
import re
import time
from urllib.parse import urlencode, quote, urlparse, urljoin
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError
from bs4 import BeautifulSoup
from .sequence import parse_document
from .validation import integer, dna
from .primitives import _parse_pubmed_xml

PUBLIC_HOSTS = frozenset({"eutils.ncbi.nlm.nih.gov", "rest.ensembl.org", "api.genome.ucsc.edu",
    "www.ncbi.nlm.nih.gov", "pmc.ncbi.nlm.nih.gov", "pubmed.ncbi.nlm.nih.gov",
    "www.neb.com", "neb.com", "www.snapgene.com", "snapgene.com",
    "www.thermofisher.com", "thermofisher.com", "www.takarabio.com", "takarabio.com",
    "www.protocols.io", "protocols.io", "doi.org", "www.nature.com", "nature.com", "academic.oup.com"})


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class PublicHTTP:
    def __init__(self, hosts=PUBLIC_HOSTS, opener=None):
        self.hosts = frozenset(hosts)
        self.opener = opener or build_opener(NoRedirect())
        self.last_ncbi = 0

    def validate_url(self, url):
        parsed = urlparse(url)
        if parsed.hostname and (parsed.hostname == 'addgene.org' or parsed.hostname.endswith('.addgene.org')):
            raise ValueError('Addgene access is disabled; use the lab library or imported external catalog')
        if (parsed.scheme != "https" or parsed.hostname not in self.hosts or parsed.username or parsed.password
                or parsed.port not in (None, 443) or parsed.fragment):
            raise ValueError("Only HTTPS URLs on operator-configured public hosts are permitted; credentials and fragments are not accepted")
        return url

    def get(self, url, params=None, max_bytes=20_000_000):
        integer(max_bytes, "max_bytes", 1, 20_000_000)
        if params:
            url += ("&" if "?" in url else "?") + urlencode(params)
        requested = self.validate_url(url)
        redirects = []
        for _ in range(6):
            self.validate_url(url)
            if urlparse(url).hostname == "eutils.ncbi.nlm.nih.gov":
                # Conservative rate limit for one client; no credential copied from old LabOS.
                delay = max(0, 0.35 - (time.monotonic() - self.last_ncbi))
                time.sleep(delay)
                self.last_ncbi = time.monotonic()
            try:
                request = Request(url, headers={"User-Agent": "LabOS-ai-first/0.2", "Accept": "*/*"})
                with self.opener.open(request, timeout=20) as response:
                    data = response.read(max_bytes + 1)
                    if len(data) > max_bytes:
                        raise ValueError("HTTP response exceeds byte budget; response was not truncated")
                    return {"data": data, "content_type": response.headers.get("Content-Type", ""),
                            "requested_url": requested, "source_url": url, "redirects": redirects,
                            "retrieved_at": datetime.now(timezone.utc).isoformat(),
                            "response_sha256": hashlib.sha256(data).hexdigest()}
            except HTTPError as error:
                if error.code in (301, 302, 303, 307, 308) and error.headers.get("Location"):
                    url = self.validate_url(urljoin(url, error.headers["Location"]))
                    redirects.append(url)
                else:
                    raise ConnectionError(f"Public source returned HTTP {error.code}: {url}; no alternate provider was chosen") from error
        raise ConnectionError("Too many redirects; no alternate source selected")


def provenance(response):
    return {k: v for k, v in response.items() if k != "data"}


def token(value, label):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+", value):
        raise ValueError(f"Invalid exact {label}; identifier was not normalized")
    return value


class Databases:
    def __init__(self, http=None, workspace=None):
        self.http = http or PublicHTTP()
        self.workspace = workspace
        self.ncbi = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

    def ncbi_fetch(self, accession, format="genbank"):
        token(accession, "NCBI accession")
        if format not in ("fasta", "genbank"):
            raise ValueError("format must be fasta or genbank")
        response = self.http.get(self.ncbi + "/efetch.fcgi", {"db": "nuccore", "id": accession,
            "rettype": "gbwithparts" if format == "genbank" else "fasta", "retmode": "text", "tool": "LabOS-ai-first"})
        result = parse_document(response["data"].decode("utf-8"), format)
        if len(result["records"]) != 1:
            raise ValueError("NCBI returned multiple records; no record was selected")
        actual = result["records"][0]["id"]
        if not accession.isdigit() and actual != accession and not ("." not in accession and actual.split(".")[0] == accession):
            raise ValueError(f"NCBI identity mismatch: requested {accession}, returned {actual}")
        return {**result, "requested_accession": accession, "resolved_accession": actual, "provenance": provenance(response)}

    def ncbi_search(self, query, database, max_results=10):
        if database not in ("nuccore", "pubmed", "protein", "gene", "assembly", "sra"):
            raise ValueError("Unsupported explicit Entrez database")
        if not isinstance(query, str) or not query.strip():
            raise ValueError("Exact nonempty query is required")
        integer(max_results, "max_results", 1, 100)
        response = self.http.get(self.ncbi + "/esearch.fcgi", {"db": database, "term": query,
            "retmode": "json", "retmax": max_results, "tool": "LabOS-ai-first"})
        data = json.loads(response["data"])
        if "esearchresult" not in data or data["esearchresult"].get("errorlist"):
            raise ValueError(f"Entrez did not execute the exact query: {data}")
        return {"query": query, "database": database, "result": data["esearchresult"], "provenance": provenance(response)}

    def pubmed_search(self, query, max_results=8):
        search = self.ncbi_search(query, "pubmed", max_results)
        ids = search["result"]["idlist"]
        if not ids:
            return {"articles": [], "search": search}
        response = self.http.get(self.ncbi + "/efetch.fcgi", {"db": "pubmed", "id": ",".join(ids), "retmode": "xml", "tool": "LabOS-ai-first"})
        articles = _parse_pubmed_xml(response["data"].decode("utf-8"))
        if set(a["pmid"] for a in articles) != set(ids):
            raise ValueError("PubMed fetch did not return all and only the searched IDs")
        return {"articles": articles, "search": search, "provenance": provenance(response)}

    def ensembl_lookup(self, species, symbol):
        token(species, "Ensembl species"); token(symbol, "gene symbol")
        response = self.http.get(f"https://rest.ensembl.org/lookup/symbol/{quote(species, safe='')}/{quote(symbol, safe='')}",
            {"expand": 1, "content-type": "application/json"})
        return {"result": json.loads(response["data"]), "provenance": provenance(response)}

    def ensembl_sequence(self, stable_id, sequence_type):
        token(stable_id, "Ensembl ID")
        if sequence_type not in ("genomic", "cdna", "cds", "protein"):
            raise ValueError("sequence_type must explicitly be genomic, cdna, cds or protein")
        response = self.http.get(f"https://rest.ensembl.org/sequence/id/{quote(stable_id, safe='')}",
            {"type": sequence_type, "content-type": "application/json"})
        data = json.loads(response["data"])
        if data.get("id") != stable_id:
            raise ValueError(f"Ensembl returned a different ID: {data.get('id')}")
        if not data.get("seq"):
            raise ValueError("Ensembl returned no sequence")
        return {"result": data, "requested_type": sequence_type, "provenance": provenance(response)}

    def ensembl_region(self, species, assembly, chromosome, start, end, strand):
        token(species, "species"); token(assembly, "assembly"); token(chromosome, "chromosome")
        integer(start, "start", 1); integer(end, "end", start, start + 1_999_999)
        if strand not in ("+", "-"):
            raise ValueError("strand must be + or -")
        orientation = "1" if strand == "+" else "-1"
        region = f"{chromosome}:{start}..{end}:{orientation}"
        response = self.http.get(f"https://rest.ensembl.org/sequence/region/{quote(species, safe='')}/{quote(region, safe='')}",
            {"coord_system_version": assembly, "content-type": "application/json"})
        data = json.loads(response["data"])
        identity = str(data.get("id", "")).split(":")[-5:]
        if identity != [assembly, chromosome, str(start), str(end), orientation]:
            raise ValueError(f"Ensembl assembly/interval identity differs or is not verifiable: {data.get('id')}")
        if len(data.get("seq", "")) != end - start + 1:
            raise ValueError("Ensembl sequence length differs from exact requested interval")
        return {"result": data, "coordinate_system": "1-based inclusive", "provenance": provenance(response)}

    def ucsc_sequence(self, genome, chromosome, start, end, strand):
        token(genome, "UCSC genome"); token(chromosome, "UCSC chromosome")
        integer(start, "start", 0); integer(end, "end", start + 1, start + 2_000_000)
        if strand not in ("+", "-"):
            raise ValueError("strand must be + or -")
        response = self.http.get("https://api.genome.ucsc.edu/getData/sequence",
            {"genome": genome, "chrom": chromosome, "start": start, "end": end})
        data = json.loads(response["data"])
        if (data.get("genome"), data.get("chrom"), data.get("start"), data.get("end")) != (genome, chromosome, start, end):
            raise ValueError("UCSC returned a different assembly, chromosome or interval; no aliases were guessed")
        seq = data.get("dna", "")
        dna(seq.upper(), ambiguous=True)
        if len(seq) != end - start:
            raise ValueError("UCSC sequence length differs from requested interval")
        if strand == "-":
            from Bio.Seq import Seq
            seq = str(Seq(seq).reverse_complement())  # retains lowercase masking
        return {"sequence": seq, "genome": genome, "chromosome": chromosome, "start": start, "end": end,
            "strand": strand, "coordinate_system": "0-based half-open", "provenance": provenance(response)}

    def fetch_document(self, url, save_as=None, max_characters=50_000):
        integer(max_characters, "max_characters", 1, 1_000_000)
        response = self.http.get(url)
        body = response["data"]
        artifact = None
        if save_as is not None:
            if self.workspace is None:
                raise ValueError("A workspace is required to save source documents")
            path = self.workspace.path(save_as)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as handle:
                handle.write(body)
            artifact = {"path": save_as, "bytes": len(body), "sha256": response["response_sha256"]}
        content_type = response["content_type"].split(";")[0]
        if content_type.startswith("text/") or content_type in ("application/json", "application/xml"):
            match = re.search(r"charset=([\w-]+)", response["content_type"])
            text = body.decode(match.group(1) if match else "utf-8")
            if "html" in content_type:
                soup = BeautifulSoup(text, "html.parser")
                for node in soup(["script", "style"]):
                    node.decompose()
                text = soup.get_text("\n", strip=True)
            return {"text": text[:max_characters], "text_truncated": len(text) > max_characters,
                    "total_text_characters": len(text), "artifact": artifact, "provenance": provenance(response)}
        if artifact is None:
            raise ValueError("Binary source requires explicit save_as; use the workspace to inspect the downloaded document")
        return {"artifact": artifact, "provenance": provenance(response), "text": None}
