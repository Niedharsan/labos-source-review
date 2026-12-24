import hashlib
import json
import sqlite3
import tempfile
import unittest
import zlib
from pathlib import Path
from unittest.mock import patch
from labos.toolbox.molecular_library import MolecularLibrary

class MolecularLibraryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=Path(self.tmp.name)/'library.sqlite3'
        c=sqlite3.connect(self.path)
        c.executescript("CREATE TABLE info(key TEXT PRIMARY KEY,value); INSERT INTO info VALUES('build_report','{}'); CREATE TABLE records(id TEXT PRIMARY KEY,name,source,organism,type,seqhash,length,topology,canonical_id,metadata); CREATE TABLE sequences(hash TEXT PRIMARY KEY,sequence,annotations); CREATE TABLE annotation_cache(seqhash,topology,result,PRIMARY KEY(seqhash,topology)); CREATE VIRTUAL TABLE search USING fts5(id UNINDEXED,name,source,organism);")
        self.seq='AACCGT'*100;h=hashlib.sha256(self.seq.encode()).hexdigest()
        c.execute('INSERT INTO sequences VALUES(?,?,?)',(h,zlib.compress(self.seq.encode()),zlib.compress(b'[]')))
        for rid,name,typ,ch in [('test:vector','Vector','plasmid','test:vector'),('test:alias','Vector alias','plasmid','test:vector'),('test:insert','Insert','part/insert',None),('jbei_ice:1','JBEI Vector','unvalidated',None)]:
            c.execute('INSERT INTO records VALUES(?,?,?,?,?,?,?,?,?,?)',(rid,name,'test',None,typ,None if rid.startswith('jbei') else h,len(self.seq),'circular',ch,zlib.compress(b'{}')))
            c.execute('INSERT INTO search VALUES(?,?,?,?)',(rid,name,'test',None))
        c.commit();c.close();self.lib=MolecularLibrary(self.path,__file__)
    def tearDown(self):self.tmp.cleanup()
    def test_compact_search_and_alias_dedup(self):
        r=self.lib.search_molecular_library('Vector','plasmid')['results'];self.assertEqual(len(r),1);self.assertNotIn('sequence',r[0])
        self.assertEqual(len(self.lib.search_molecular_library('Insert','part/insert')['results']),1)
    def test_search_stable_id(self):
        self.assertEqual(self.lib.search_molecular_library('test:vector')['results'][0]['id'],'test:vector')
    def test_exact_retrieval_and_no_sequence_in_metadata(self):
        self.assertEqual(self.lib.get_molecular_sequence('test:vector')['sequence'],self.seq)
        self.assertNotIn('sequence',self.lib.get_molecular_record('test:vector'))
    def test_unvalidated_is_not_trusted(self):
        with self.assertRaises(ValueError):self.lib.get_molecular_sequence('jbei_ice:1')
        with self.assertRaises(ValueError):self.lib.annotate_molecular_record('jbei_ice:1')
    def test_annotation_cache_runs_once(self):
        class Adapter:
            calls=0
            @classmethod
            def annotate_raw_pasted_sequence(cls,sequence,topology):
                cls.calls+=1;return {'status':'plannotate_completed','features':[],'provisional':True}
        with patch.object(self.lib,'_annotate',side_effect=Adapter.annotate_raw_pasted_sequence):
            self.assertFalse(self.lib.annotate_molecular_record('test:vector')['cached'])
            self.assertTrue(self.lib.annotate_molecular_record('test:vector')['cached'])
            self.assertEqual(Adapter.calls,1)
    def test_existing_annotations_do_not_run_plannotate(self):
        c=sqlite3.connect(self.path);c.execute('UPDATE sequences SET annotations=?',(zlib.compress(json.dumps([{'type':'CDS'}]).encode()),));c.commit();c.close()
        self.assertEqual(self.lib.annotate_molecular_record('test:vector')['status'],'existing_annotations')
