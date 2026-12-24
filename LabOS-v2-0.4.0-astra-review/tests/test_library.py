import hashlib
import json
import os
import subprocess
import sys
from urllib.error import HTTPError
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch, MagicMock

from labos.toolbox.library import LabLibrary, database_url
from labos.toolbox.external_catalog import ExternalPlasmidCatalog, ingest
from labos.toolbox.workspace import Workspace
from labos.toolbox.databases import PublicHTTP
from labos.toolbox.registry import resources, schema
from labos.resources import Catalog
from labos.runtime import Scientist
from labos.store import Store


class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.path = self.root/'library.sqlite3'
        conn = sqlite3.connect(self.path)
        conn.executescript('''
          CREATE TABLE sequence_records (id INTEGER PRIMARY KEY, name TEXT, aliases TEXT,
            tags TEXT, notes TEXT, organism TEXT, species TEXT, sequence TEXT, topology TEXT, checksum TEXT);
          CREATE TABLE sequence_features (id INTEGER PRIMARY KEY, sequence_id INTEGER, label TEXT,
            aliases TEXT, feature_type TEXT, notes TEXT, start INTEGER, end INTEGER, strand TEXT, qualifiers TEXT);
          CREATE TABLE plasmids (id INTEGER PRIMARY KEY, sequence_id INTEGER, name TEXT, notes TEXT,
            marker TEXT, origin TEXT, collection TEXT, physical_state TEXT, design_state TEXT);
          CREATE TABLE primers (id INTEGER PRIMARY KEY, name TEXT, sequence TEXT, target_name TEXT, purpose TEXT, tags TEXT, notes TEXT);
          CREATE TABLE plasmid_components (id INTEGER PRIMARY KEY, sequence_id INTEGER, plasmid_id INTEGER,
            name TEXT, display_name TEXT, category TEXT, function TEXT, tags TEXT, notes TEXT);
        ''')
        conn.execute('INSERT INTO sequence_records VALUES (?,?,?,?,?,?,?,?,?,?)',
            (7,'mTurq reference','["cyan"]','[]','provided','Danio rerio','Danio rerio','aTGNNNtaa','circular','stored-checksum'))
        conn.execute('INSERT INTO sequence_features VALUES (?,?,?,?,?,?,?,?,?,?)',
            (10,7,'origin-crossing feature','[]','CDS','unverified',8,3,'-',json.dumps({'location_parts': [{'start':7,'end':9},{'start':0,'end':3}]})))
        conn.execute('INSERT INTO plasmids VALUES (?,?,?,?,?,?,?,?,?)',
            (2,7,'mTurq donor','annotation only','Amp','pUC','lab_inventory','available','final'))
        conn.execute('INSERT INTO plasmids VALUES (?,?,?,?,?,?,?,?,?)',
            (3,7,'mTurq planned','not stocked','Amp','pUC','draft_design','planned','draft'))
        conn.execute('INSERT INTO plasmids VALUES (?,?,?,?,?,?,?,?,?)',
            (4,7,'100% literal','contains an underscore _','Amp','pUC','lab_inventory','available','final'))
        conn.execute('INSERT INTO plasmid_components VALUES (?,?,?,?,?,?,?,?,?)',
            (11,7,2,'P2A','P2A','linker','annotated peptide','[]','stored, not selected'))
        conn.execute('INSERT INTO primers VALUES (?,?,?,?,?,?,?)',(1,'exact primer','aTGCNN','IL6','supplied','[]',''))
        conn.commit();conn.close()
        self.library = LabLibrary('sqlite:///'+str(self.path))

    def test_existing_records_exact_ids_native_features_and_read_only(self):
        before = hashlib.sha256(self.path.read_bytes()).hexdigest()
        result = self.library.search_library('mTurq', limit=1)
        self.assertEqual([r['id'] for r in result['items']], [2])
        self.assertTrue(result['has_more'])
        # No hidden biological/availability filtering: drafts are clearly labelled.
        later = self.library.search_library('mTurq', offset=1)
        self.assertEqual(later['items'][0]['physical_state'], 'planned')
        self.assertEqual(self.library.get_library_item('plasmid',2)['item']['sequence_id'],7)
        self.assertEqual(self.library.get_library_item('primer',1)['item']['sequence'],'aTGCNN')
        self.assertEqual(self.library.search_library('P2A',item_type='component')['items'][0]['id'],11)
        seq = self.library.get_sequence(7)
        self.assertEqual(seq['record']['sequence'],'aTGNNNtaa')
        self.assertEqual(seq['record']['checksum'],'stored-checksum')
        self.assertEqual(seq['provenance']['sequence_sha256'],hashlib.sha256(b'aTGNNNtaa').hexdigest())
        feature = self.library.get_features(7)['features'][0]
        self.assertEqual((feature['start'],feature['end'],feature['strand']),(8,3,'-'))
        self.assertIn('location_parts',feature['qualifiers'])
        with self.library.connection() as conn:
            with self.assertRaises(sqlite3.OperationalError):
                conn.execute('UPDATE plasmids SET name="changed"')
        self.assertEqual(before,hashlib.sha256(self.path.read_bytes()).hexdigest())

    def test_literal_search_and_input_validation(self):
        self.assertEqual(len(self.library.search_library('%')['items']),1)
        self.assertEqual(len(self.library.search_library('_')['items']),1)
        self.assertEqual(self.library.search_library("'; DROP TABLE plasmids; --")['items'],[])
        for args in [('plasmids; DROP TABLE plasmids',2),('plasmid',True),('plasmid',999)]:
            with self.assertRaises(ValueError):self.library.get_library_item(*args)
        with self.assertRaises(ValueError):self.library.get_features(999)
        with self.assertRaises(ValueError):self.library.search_library('',limit=0)
        with self.assertRaises(ValueError):LabLibrary(None).search_library('mTurq')

    def test_postgres_read_only_before_first_query_and_credential_residency(self):
        conn = MagicMock()
        with patch('psycopg.connect', return_value=conn) as connect:
            with LabLibrary('postgresql://user:synthetic-secret@localhost/library').connection():pass
        options = connect.call_args.kwargs
        self.assertIn('default_transaction_read_only=on', options['options'])
        self.assertTrue(conn.read_only)
        conn.rollback.assert_called_once();conn.close.assert_called_once()
        path = self.root/'existing.env'
        path.write_text('UNRELATED=ignored\nDATABASE_URL="postgresql://user:synthetic-secret@localhost/library"\n')
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(database_url(path),'postgresql://user:synthetic-secret@localhost/library')
            with patch.dict(os.environ, {'LABOS_LIBRARY_DATABASE_URL':'sqlite:///'+str(self.path)}):
                self.assertEqual(database_url(path),'sqlite:///'+str(self.path))
        self.assertNotIn('synthetic-secret',json.dumps(self.library.search_library('mTurq')))

    def test_direct_runtime_search_read_sequence_and_save_without_retrieval(self):
        with patch.dict(os.environ, {'LABOS_LIBRARY_DATABASE_URL':'sqlite:///'+str(self.path),
                                      'LABOS_EXTERNAL_PLASMID_CATALOG':str(self.root/'missing.sqlite3')}):
            catalog = Catalog(resources(self.root/'workspace'))
        tool_ids=set(catalog.resources)
        self.assertTrue({'search_library','get_library_item','get_sequence','get_features',
            'external_plasmid_catalog','write_fasta','write_csv'}.issubset(tool_ids))
        self.assertNotIn('reference_inventory_search',tool_ids)
        self.assertNotIn('reference_sequence_fetch',tool_ids)
        self.assertEqual(schema(self.library.get_library_item)['properties']['item_id']['type'],'integer')
        self.assertEqual(schema(ExternalPlasmidCatalog(None).get_item)['properties']['item_id']['type'],'string')
        class FakeScientist:
            identity={'model':'offline-scripted'}
            def __init__(self):self.calls=0
            def complete(self,messages,tools):
                self.calls+=1
                if self.calls==1:
                    self.assert_catalogue='search_library' in messages[0]['content']
                    name,args='execute_resource',{'resource_id':'search_library','arguments':{'query':'mTurq'}}
                elif self.calls==2:
                    name,args='execute_resource',{'resource_id':'get_sequence','arguments':{'sequence_id':7}}
                elif self.calls==3:
                    name,args='execute_resource',{'resource_id':'write_fasta','arguments':{'path':'result.fasta','content':'>exact\naTGNNNtaa\n'}}
                else:
                    ob=json.loads(messages[-1]['content'])
                    name,args='submit_answer',{'task_contract':{'task_type':'test observation','goal':'Report the requested supported observation','required_deliverables':[{'description':'Evidence-backed observation','status':'complete'}],'done_when':['The requested observation is reported with evidence'],'unresolved_blockers':[],'status':'complete'},'evidence_review':'Exact supplied content was written.',
                        'claims':[{'text':'Saved FASTA.','evidence':[{'id':ob['id'],'extract':'"format": "fasta"'}]}]}
                return {'id':str(self.calls),'name':name,'arguments':args}
        store=Store(self.root/'state.sqlite3');self.addCleanup(store.db.close)
        provider=FakeScientist();scientist=Scientist(store,catalog,provider)
        with patch.object(catalog,'retrieve',side_effect=AssertionError('No retrieval')):
            result=scientist.run(scientist.create(),'Find an explicit stored sequence and save it')
        self.assertEqual(result['status'],'complete');self.assertEqual(provider.calls,4)
        self.assertTrue(provider.assert_catalogue)
        self.assertEqual((self.root/'workspace/result.fasta').read_bytes(),b'>exact\naTGNNNtaa\n')


class ExternalCatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);self.fasta=self.root/'bulk.fasta';self.meta=self.root/'catalog.csv';self.index=self.root/'index.sqlite3'
        self.fasta.write_text('>SEQ-A original bulk header\naTGCNN\n>SEQ-B\nTTTT\n')
        self.meta.write_text('clone,name,sequence_key,organism\nD1,mTurq donor,SEQ-A,Danio rerio\nD2,P2A donor,SEQ-B,synthetic\nD3,metadata only,SEQ-C,unknown\n')

    def test_bulk_join_provenance_missing_sequences_and_read_only(self):
        manifest=ingest(self.fasta,self.meta,self.index,'clone','name','sequence_key')
        self.assertEqual((manifest['items'],manifest['sequences'],manifest['items_without_sequence']),(3,2,1))
        catalog=ExternalPlasmidCatalog(self.index)
        self.assertEqual(catalog.search('mTurq')['items'][0]['id'],'D1')
        self.assertEqual(catalog.get_sequence('D1')['sequence'],'aTGCNN')
        self.assertEqual(catalog.get_item('D1')['item']['metadata']['organism'],'Danio rerio')
        self.assertEqual(catalog.get_item('D1')['provenance']['fasta_sha256'],hashlib.sha256(self.fasta.read_bytes()).hexdigest())
        self.assertNotIn('sequence',catalog.search('')['items'][0])
        with self.assertRaises(ValueError):catalog.get_sequence('D3')
        with self.assertRaises(ValueError):catalog.get_item('missing')
        with self.assertRaises(FileExistsError):ingest(self.fasta,self.meta,self.index,'clone','name','sequence_key')
        before=self.index.read_bytes()
        catalog.search("'; DROP TABLE plasmids; --")
        self.assertEqual(before,self.index.read_bytes())

    def test_invalid_bulk_is_not_published(self):
        cases=[('>UNKNOWN\nATGC\n',None),('>SEQ-A\nATGC\n>SEQ-A\nATGC\n',None),
               ('>SEQ-A\nAT!GC\n',None),('>SEQ-A\n',None),('',None),
               (None,'clone,name,sequence_key\nD1,one,SEQ-A\nD1,two,SEQ-B\n'),
               (None,'clone,name,sequence_key\nD1,one,SEQ-A,extra\n')]
        original_fasta=self.fasta.read_text();original_meta=self.meta.read_text()
        for fasta,meta in cases:
            with self.subTest(fasta=fasta,meta=meta):
                self.fasta.write_text(fasta if fasta is not None else original_fasta)
                self.meta.write_text(meta if meta is not None else original_meta)
                with self.assertRaises((ValueError,sqlite3.IntegrityError)):
                    ingest(self.fasta,self.meta,self.index,'clone','name','sequence_key')
                self.assertFalse(self.index.exists())
                self.assertFalse(list(self.root.glob('.dnasu-*')))

    def test_local_ingestion_cli_with_explicit_tsv_columns(self):
        self.meta.write_text('clone\tname\tsequence_key\nD1\tmTurq\tSEQ-A\nD2\tP2A\tSEQ-B\n')
        result = subprocess.run([sys.executable, '-m', 'labos.toolbox.external_catalog',
            '--fasta', str(self.fasta), '--metadata', str(self.meta), '--output', str(self.index),
            '--id-column', 'clone', '--name-column', 'name', '--sequence-id-column', 'sequence_key', '--tsv'],
            capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['sequences'], 2)
        self.assertEqual(ExternalPlasmidCatalog(self.index).get_sequence('D1')['sequence'], 'aTGCNN')

    def test_redirect_to_addgene_is_blocked_before_contact(self):
        calls=[]
        class Opener:
            def open(self,request,**kwargs):
                calls.append(request.full_url)
                raise HTTPError(request.full_url,302,'redirect',{'Location':'https://www.addgene.org/123/'},None)
        with self.assertRaisesRegex(ValueError,'Addgene'):
            PublicHTTP({'www.neb.com','www.addgene.org'},Opener()).get('https://www.neb.com/start')
        self.assertEqual(calls,['https://www.neb.com/start'])

    def test_missing_index_and_remote_addgene_never_fallback(self):
        with self.assertRaises(ValueError):ExternalPlasmidCatalog(None).search('mTurq')
        with self.assertRaises(ValueError):ExternalPlasmidCatalog(self.index).search('mTurq')
        for host in ['addgene.org','www.addgene.org','sub.addgene.org']:
            with self.assertRaises(ValueError):PublicHTTP({host}).validate_url('https://'+host+'/plasmid')


class ExactFileWriteTests(unittest.TestCase):
    def test_fasta_and_csv_preserve_bytes_and_do_not_invoke_a_provider(self):
        with tempfile.TemporaryDirectory() as root:
            workspace=Workspace(root)
            fasta='>record description\r\naTGCNN\r\n'
            csv='name,note\r\nmTurq,"a,b"\r\n'
            with patch('labos.provider.provider_from_env',side_effect=AssertionError('File saving has no inference')):
                for name,content,method in [('exact.fasta',fasta,workspace.write_fasta),('exact.csv',csv,workspace.write_csv)]:
                    result=method(name,content)
                    self.assertEqual((Path(root)/name).read_bytes(),content.encode())
                    self.assertEqual(result['sha256'],hashlib.sha256(content.encode()).hexdigest())
                    with self.assertRaises(FileExistsError):method(name,content)
            for content in ['no header','>empty\n','>bad\nAT!GC\n']:
                with self.assertRaises(ValueError):workspace.write_fasta('invalid.fasta',content)
            with self.assertRaises(ValueError):workspace.write_csv('invalid.csv','"unclosed')
            with self.assertRaises(ValueError):workspace.write_csv('../escape.csv','a,b\n')
            self.assertFalse((Path(root)/'invalid.fasta').exists())
