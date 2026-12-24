"""Exact offline evidence and scientist-owned repair; no live model calls."""
from pathlib import Path
import tempfile
import unittest
from labos.toolbox.crispr import map_crispr_pam
from labos.toolbox.sequence import junction_window, extract_sequence
from labos.toolbox import molecular
from labos.toolbox.primitives import reverse_complement as rc
from labos.toolbox.registry import resources
from labos.resources import Catalog, Resource
from labos.runtime import Scientist
from labos.store import Store
from test_core_loop_phase1 import Provider, tool, final, evidence


class Phase3EvidenceTests(unittest.TestCase):
    def test_explicit_pam_mapping_on_both_strands_preserves_coordinate_geometry(self):
        seq='TTTACGTAGGTTTCCATACGTTT'
        result=map_crispr_pam(seq,'NGG',4,'3prime',1,'linear')
        self.assertEqual(result['total_matches'],2)
        self.assertEqual([c['protospacer_interval']['strand'] for c in result['candidates']],['+','-'])
        for row in result['candidates']:
            for key,expected in (('protospacer_interval',row['protospacer']),('pam_interval',row['pam'])):
                i=row[key]
                self.assertEqual(extract_sequence(seq,i['start_0based'],i['end_unwrapped'],'linear',i['strand'])['sequence'],expected)
            i=row['protospacer_interval']
            expected=i['start_0based']+1 if i['strand']=='+' else i['end_unwrapped']-1
            self.assertEqual(row['supplied_cut_boundary_0based'],expected)
        self.assertIsNone(result['selected_candidate'])
        self.assertNotIn('score',result['candidates'][0])

    def test_five_prime_pam_and_circular_origin_are_explicit(self):
        result=map_crispr_pam('TTTAACGT','TTT',4,'5prime',2,'linear')
        plus=next(c for c in result['candidates'] if c['protospacer_interval']['strand']=='+')
        self.assertEqual(plus['protospacer'],'AACG');self.assertEqual(plus['supplied_cut_boundary_0based'],5)
        seq='GGAATTAC'
        rows=map_crispr_pam(seq,'NGG',4,'3prime',3,'circular')['candidates']
        row=next(c for c in rows if c['protospacer_interval']['strand']=='+')
        self.assertEqual(row['protospacer'],'ATTA');self.assertEqual(row['pam'],'CGG')
        self.assertTrue(row['pam_interval']['wraps_origin'])
        for r in rows:
            for field,value in (('protospacer_interval','protospacer'),('pam_interval','pam')):
                i=r[field]
                self.assertEqual(extract_sequence(seq,i['start_0based'],i['end_unwrapped'],'circular',i['strand'])['sequence'],r[value])

    def test_truncation_is_visible_and_invalid_inputs_never_repaired(self):
        out=map_crispr_pam('GGGGGGGG','NGG',2,'3prime',1,'linear',1)
        self.assertTrue(out['truncated']);self.assertEqual(out['total_matches'],4)
        self.assertEqual(len(out['candidates']),1);self.assertIsNone(out['selected_candidate'])
        for seq,pam,offset in [('acgt','NGG',1),('ACNT','NGG',1),('ACGT','ZZ',1),('ACGT','N',3)]:
            with self.assertRaises(ValueError):map_crispr_pam(seq,pam,2,'3prime',offset,'linear')
        self.assertEqual(map_crispr_pam('AC','NGG',20,'3prime',17,'circular')['candidates'],[])

    def test_junction_window_retains_exact_circular_reverse_facts_without_biology(self):
        plus=junction_window('AACCGG',0,2,3,'circular','+')
        minus=junction_window('AACCGG',0,2,3,'circular','-')
        self.assertEqual(plus['sequence'],'GGAAC');self.assertEqual(minus['sequence'],rc('GGAAC'))
        self.assertEqual(minus['oriented_boundary_offset'],3)
        self.assertEqual(minus['left_flank']+minus['right_flank'],minus['sequence'])
        self.assertNotIn('valid',minus);self.assertNotIn('repair',minus)
        with self.assertRaises(ValueError):junction_window('AACCGG',0,2,3,'linear','+')

    def test_extra_cuts_in_discarded_fragment_do_not_block_selected_ligation(self):
        source='CCCGAATTCAAAGAATTCCCCGAATTCGGG'
        cuts=molecular.digest(source,['EcoRI'],'linear')['fragments']
        self.assertEqual(len(cuts),4)
        # This explicit test scientist chooses one compatible internal fragment.
        chosen=cuts[1]
        molecule={k:chosen[k] for k in ('watson','crick','ovhg')}
        result=molecular.ligate([molecule],False,False,True,20)
        self.assertGreater(len(result['products']),0)
        self.assertIsNone(result['selected_product'])

    def test_same_scientist_decides_repair_and_no_automatic_method_switch(self):
        with tempfile.TemporaryDirectory() as d:
            store=Store(Path(d)/'state.sqlite3');self.addCleanup(store.db.close)
            catalog=Catalog([Resource('pam','tool','Exact PAM geometry',handler=map_crispr_pam,source='fixture')])
            args={'sequence':'TTTACGTAGG','pam':'NGG','guide_length':4,'pam_side':'invalid',
                'cut_offset':1,'topology':'linear'}
            def repair(messages):
                bad=evidence(messages)[-1];self.assertFalse(bad['ok'])
                return tool('pam',{**args,'pam_side':'3prime'},scientist_state={'repairs':[
                    {'description':'Correct my explicit PAM-side argument','evidence_ids':[bad['id']]}]})
            p=Provider([tool('pam',args),repair,final]);s=Scientist(store,catalog,p)
            result=s.run(s.create(),'Map exact local geometry')
            self.assertEqual(result['status'],'complete');self.assertEqual(len(p.messages),3)
            state=s.state(result['session'])
            self.assertEqual(len(state['failed_attempts']),1);self.assertEqual(len(state['repairs']),1)
            self.assertEqual(len(state['tool_results']),2)
            self.assertEqual([r['source_tool'] for r in state['exact_products'].values()],[])

    def test_new_facts_are_normal_discoverable_chain_safe_tools(self):
        with tempfile.TemporaryDirectory() as d:
            catalog=Catalog(resources(Path(d)))
            for rid in ('map_crispr_pam','junction_window'):
                self.assertTrue(catalog.resources[rid].metadata['parallel_safe'])
                self.assertTrue(catalog.resources[rid].metadata['chain_safe'])
            result=catalog.execute('map_crispr_pam',{'sequence':'TTTACGTAGG','pam':'NGG',
                'guide_length':4,'pam_side':'3prime','cut_offset':1,'topology':'linear'})
            self.assertEqual(result['total_matches'],1)

    def test_exact_prior_sequence_flows_to_junction_without_model_copying(self):
        with tempfile.TemporaryDirectory() as d:
            seq='AACCGG'*1000
            store=Store(Path(d)/'state.sqlite3');self.addCleanup(store.db.close)
            catalog=Catalog([*resources(Path(d)),Resource('stored','database','Read exact fixture sequence',
                handler=lambda:{'sequence':seq},source='fixture',metadata={'parallel_safe':True})])
            action={'tool_calls':[{'id':'source','tool':'stored','arguments':{}},
                {'tool':'junction_window','arguments':{'sequence':{'$result':{'call_id':'source','pointer':'/output/sequence'}},
                'boundary':0,'left_bases':2,'right_bases':3,'topology':'circular','strand':'-'}}]}
            p=Provider([action]);s=Scientist(store,catalog,p)
            result=s.run(s.create(),'Inspect my selected origin boundary',1)
            observations=evidence(s._messages(store.events(result['session'])))
            self.assertEqual(len(observations),2)
            self.assertTrue(all(o['ok'] for o in observations))
            self.assertEqual(observations[1]['result']['output']['sequence'],rc('GGAAC'))
            self.assertEqual(observations[0]['result']['output']['sequence'],seq)
            self.assertNotIn(seq,str(action))
            self.assertEqual(len(s.state(result['session'])['exact_products']),2)
