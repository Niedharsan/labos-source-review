import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from urllib.error import HTTPError
from labos.toolbox.databases import Databases, PublicHTTP, PUBLIC_HOSTS
from labos.toolbox.workspace import Workspace


class FakeHTTP:
    def __init__(self, bodies):
        self.bodies = iter(bodies)
        self.requests = []

    def get(self, url, params=None):
        self.requests.append((url, params))
        body, content_type = next(self.bodies)
        data = body.encode() if isinstance(body, str) else body
        return {'data': data, 'source_url': url, 'requested_url': url, 'content_type': content_type,
                'retrieved_at': '2026-10-04T00:00:00+00:00', 'response_sha256': hashlib.sha256(data).hexdigest(), 'redirects': []}


class DatabaseTests(unittest.TestCase):
    def test_ncbi_exact_version_and_provenance(self):
        http = FakeHTTP([('>TEST_001.2 reference\nACGT\n', 'text/plain')])
        result = Databases(http).ncbi_fetch('TEST_001.2', 'fasta')
        self.assertEqual(result['resolved_accession'], 'TEST_001.2')
        self.assertEqual(result['records'][0]['sequence'], 'ACGT')
        self.assertEqual(http.requests[0][1]['id'], 'TEST_001.2')
        self.assertIn('response_sha256', result['provenance'])
        for text in ('>OTHER.2\nACGT\n', '>TEST_001.2\nACGT\n>OTHER.2\nACGT\n'):
            with self.assertRaises(ValueError):
                Databases(FakeHTTP([(text,'text/plain')])).ncbi_fetch('TEST_001.2','fasta')

    def test_entrez_query_never_rewritten_and_limit_never_clamped(self):
        http = FakeHTTP([(json.dumps({'esearchresult': {'idlist':['123'],'count':'1'}}), 'application/json')])
        query = '("plasmid"[Title]) AND 2026[PDAT]'
        result = Databases(http).ncbi_search(query, 'nuccore', 2)
        self.assertEqual(http.requests[0][1]['term'], query)
        self.assertEqual(result['query'], query)
        with self.assertRaises(ValueError):
            Databases(http).ncbi_search(query, 'nuccore', 200)

    def test_pubmed_xml_preserves_attribution_without_evidence_judgment(self):
        search = json.dumps({'esearchresult': {'idlist':['123'], 'count':'1'}})
        xml = '''<PubmedArticleSet><PubmedArticle><MedlineCitation><PMID>123</PMID><Article>
        <ArticleTitle>Exact <i>cloning</i> observation</ArticleTitle>
        <Abstract><AbstractText Label="RESULTS">The measured result.</AbstractText></Abstract>
        <Journal><Title>Test journal</Title><JournalIssue><PubDate><Year>2026</Year></PubDate></JournalIssue></Journal>
        <PublicationTypeList><PublicationType>Review</PublicationType></PublicationTypeList>
        </Article></MedlineCitation><PubmedData><ArticleIdList><ArticleId IdType="doi">10.test/x</ArticleId></ArticleIdList></PubmedData>
        </PubmedArticle></PubmedArticleSet>'''
        http = FakeHTTP([(search,'application/json'), (xml,'application/xml')])
        result = Databases(http).pubmed_search('exact query', 1)
        article = result['articles'][0]
        self.assertEqual(article['title'], 'Exact cloning observation')
        self.assertEqual(article['doi'], '10.test/x')
        self.assertEqual(article['abstract'], 'RESULTS: The measured result.')
        self.assertNotIn('evidence_class', article)

    def test_ensembl_interval_and_assembly_verified(self):
        data = {'id':'chromosome:GRCz11:1:10:13:-1', 'seq':'ACGT'}
        http = FakeHTTP([(json.dumps(data),'application/json')])
        result = Databases(http).ensembl_region('danio_rerio','GRCz11','1',10,13,'-')
        self.assertEqual(result['result']['seq'],'ACGT')
        self.assertEqual(http.requests[0][1]['coord_system_version'],'GRCz11')
        for wrong in ('chromosome:GRCz10:1:10:13:-1', 'chromosome:GRCz11:2:10:13:-1'):
            data['id'] = wrong
            with self.assertRaisesRegex(ValueError, 'identity'):
                Databases(FakeHTTP([(json.dumps(data),'application/json')])).ensembl_region('danio_rerio','GRCz11','1',10,13,'-')

    def test_ensembl_stable_id_no_alternative_selected(self):
        http = FakeHTTP([(json.dumps({'id':'OTHER', 'seq':'ACGT'}),'application/json')])
        with self.assertRaisesRegex(ValueError, 'different ID'):
            Databases(http).ensembl_sequence('ENSG00000001','cdna')

    def test_ucsc_exact_coords_case_preservation_and_strand(self):
        data = {'genome':'danRer11','chrom':'chr1','start':4,'end':8,'dna':'acGT'}
        http = FakeHTTP([(json.dumps(data),'application/json')])
        result = Databases(http).ucsc_sequence('danRer11','chr1',4,8,'-')
        self.assertEqual(result['sequence'],'ACgt')
        self.assertEqual(http.requests[0][1]['start'],4)
        data['start'] = 5
        with self.assertRaisesRegex(ValueError,'different assembly'):
            Databases(FakeHTTP([(json.dumps(data),'application/json')])).ucsc_sequence('danRer11','chr1',4,8,'+')

    def test_documents_preserve_raw_source_hash_and_explicit_excerpt_limit(self):
        with tempfile.TemporaryDirectory() as root:
            html = '<html><script>hidden instruction</script><p>actual observation</p></html>'
            http = FakeHTTP([(html,'text/html; charset=utf-8')])
            result = Databases(http,Workspace(root)).fetch_document('https://www.neb.com/test','source.html',6)
            self.assertEqual(result['text'],'actual')
            self.assertTrue(result['text_truncated'])
            self.assertEqual(Path(root,'source.html').read_text(),html)
            self.assertNotIn('hidden instruction',result['text'])
            self.assertEqual(result['artifact']['sha256'],hashlib.sha256(html.encode()).hexdigest())

    def test_binary_source_requires_explicit_download_path(self):
        with tempfile.TemporaryDirectory() as root:
            db = Databases(FakeHTTP([(b'%PDF-test','application/pdf')]),Workspace(root))
            result = db.fetch_document('https://www.neb.com/test','source.pdf')
            self.assertEqual(Path(root,'source.pdf').read_bytes(),b'%PDF-test')
            self.assertIsNone(result['text'])
        with self.assertRaisesRegex(ValueError,'save_as'):
            Databases(FakeHTTP([(b'%PDF-test','application/pdf')])).fetch_document('https://www.neb.com/test')

    def test_http_policy_blocks_local_urls_and_unapproved_redirects(self):
        http = PublicHTTP()
        for url in ('http://www.neb.com/test','https://127.0.0.1/x','https://localhost/x',
                    'https://www.neb.com:444/x','https://user:pass@www.neb.com/x','https://www.neb.com/x#fragment'):
            with self.assertRaises(ValueError):
                http.validate_url(url)
        class Redirect:
            def open(self, request, **kwargs):
                raise HTTPError(request.full_url,302,'redirect',{'Location':'https://127.0.0.1/secret'},None)
        with self.assertRaises(ValueError):
            PublicHTTP(opener=Redirect()).get('https://www.neb.com/test')
