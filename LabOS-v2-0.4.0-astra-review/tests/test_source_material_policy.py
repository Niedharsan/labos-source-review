"""Reference-only molecular calculations and scripted scientist-owned source choices."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from Bio.Seq import Seq
from labos.resources import Catalog,Resource
from labos.runtime import Scientist,SYSTEM
from labos.store import Store
from labos.toolbox.molecular import simulate_pcr,primer_thermodynamics
from labos.toolbox.registry import schema
from test_scoped_completion import Provider,contract

REFERENCE='ATGACGTCAGTGCATGACCTGACGGTACCGTACAGGCTACGATCGTACCTGAGCTAGGCTAACGTAGCATGA'
FORWARD=REFERENCE[:22]
REVERSE=str(Seq(REFERENCE[-22:]).reverse_complement())
OLD='''Prefer scientifically suitable plasmids, components, enzymes and other materials
already physically available in the LabOS library. Assess their availability and
compatibility from library evidence yourself; names alone do not establish suitability.
Use external sources when existing materials are insufficient or need reference evidence.
This is a preference, not an automatic selection or mandatory sequence of tool calls.
'''

def call(tool,args=None,**notes):return {'tool_calls':[{'tool':tool,'arguments':args or {}}],**notes}
def final(strategy):
    def step(messages):
        observations=[json.loads(m['content']) for m in messages if m['role']=='tool']
        reference=next(o for o in observations if o['ok'] and o['result'].get('resource_id')=='public_reference')
        return {'answer':strategy,'evidence_review':'The recorded reference grounds sequence design; it does not establish physical availability. Source choice is a qualified execution strategy.',
            'evidence':[{'id':reference['id'],'extract':REFERENCE}],
            'task_contract':contract(['Exact sequence design and qualified physical source strategy'])}
    return step

class SourceMaterialPolicyTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.store=Store(Path(self.tmp.name)/'state.sqlite');self.addCleanup(self.store.db.close)
        self.catalog=Catalog([
            Resource('inventory','database','Inventory fixture',handler=lambda:{'items':[]}),
            Resource('public_reference','database','Public transcript fixture',handler=lambda:{'accession':'fixture_transcript','sequence':REFERENCE,'sequence_type':'transcript/CDS'}),
            Resource('simulate_pcr','tool','Exact PCR',handler=simulate_pcr,parameters=schema(simulate_pcr),metadata={"chain_safe":True}),
            Resource('primer_thermodynamics','tool','Thermodynamics',handler=primer_thermodynamics,parameters=schema(primer_thermodynamics)),
            Resource('available_receiver','database','Recorded suitable material',handler=lambda:{'id':'receiver_fixture','physical_state':'available','sequence':'ATGAAATAA'})])
    def run_fixture(self,request,steps):
        p=Provider(steps);s=Scientist(self.store,self.catalog,p);sid=s.create();r=s.run(sid,request,len(steps));return s,p,sid,r
    def choice(self,strategy,biology='Design an intron-free coding insert',extra=()):
        steps=[call('inventory'),call('public_reference'),*extra,call('inventory',scientist_state={'accepted_decisions':{'physical_source_strategy':strategy,'availability':'unknown'}}),final(strategy)]
        return self.run_fixture(biology,steps)
    def test_reference_only_supports_exact_pcr_and_primer_calculations(self):
        def pcr(messages):
            obs=[json.loads(m['content']) for m in messages if m['role']=='tool'];ref=obs[-1]
            return call('simulate_pcr',{'template':{'$result':{'call_id':ref['call_id'],'pointer':'/output/sequence'}},'forward_annealing':FORWARD,'reverse_annealing':REVERSE,'forward_tail':'GGTACC','reverse_tail':'CTCGAG','topology':'linear','max_products':10})
        thermo=call('primer_thermodynamics',{'primer':FORWARD,'partner':REVERSE,'mv_conc':50,'dv_conc':1.5,'dntp_conc':0.2,'dna_conc':250,'temp_c':37})
        s,p,sid,r=self.run_fixture('Design exact primers from this transcript; template availability is unconfirmed',[call('inventory'),call('public_reference'),pcr,thermo,final('Use a matching verified template conditionally; availability unknown.')])
        self.assertEqual(r['status'],'complete')
        observations=[e['payload'] for e in self.store.events(sid) if e['kind']=='observation']
        self.assertTrue(all(o['ok'] for o in observations));self.assertEqual(observations[0]['result']['output']['items'],[])
        output=observations[2]['result']['output'];self.assertEqual(len(output['products']),1)
        self.assertEqual(output['products'][0]['sequence'],'GGTACC'+REFERENCE+'CTCGAG')
        self.assertGreater(observations[3]['result']['output']['tm_celsius'],0)
        self.assertNotIn('physical_state',observations[1]['result']['output'])
    def test_missing_inventory_does_not_infer_synthesis(self):
        s,p,sid,r=self.choice('Use matching template after verification; physical availability unknown.')
        self.assertEqual(r['status'],'complete');self.assertEqual(s.state(sid)['accepted_decisions']['availability'],'unknown')
        actions=[e['payload']['arguments'].get('resource_id') for e in self.store.events(sid) if e['kind']=='action']
        self.assertNotIn('synthesis',actions);self.assertIsNone(s.state(sid)['design_intent'])
    def test_scientist_can_choose_synthesis_with_a_practical_reason(self):
        strategy='Choose synthetic DNA because a required sequence change must be incorporated and synthesis is practical; physical template availability remains unknown.'
        s,p,sid,r=self.choice(strategy);self.assertEqual(r['status'],'complete');self.assertEqual(s.state(sid)['accepted_decisions']['physical_source_strategy'],strategy)
    def test_conditional_matching_cdna_does_not_require_inventory_confirmation(self):
        strategy='Use matching cDNA conditionally after identity verification; availability unknown, with synthetic DNA as an alternative.'
        s,p,sid,r=self.choice(strategy);self.assertEqual(r['status'],'complete');self.assertEqual(s.state(sid)['accepted_decisions']['physical_source_strategy'],strategy)
    def test_suitable_recorded_material_remains_a_scientist_preference(self):
        strategy='Reuse the suitable available receiver; define the insert from the public reference.'
        s,p,sid,r=self.choice(strategy,extra=[call('available_receiver')]);self.assertEqual(r['status'],'complete')
        self.assertEqual(s.state(sid)['accepted_decisions']['physical_source_strategy'],strategy)
        self.assertIn('Prefer scientifically suitable plasmids, components, enzymes and other materials already physically available in the LabOS library.',SYSTEM)
    def test_genomic_or_transcript_choice_remains_scientist_owned(self):
        choices=[('Preserve native introns and regulatory sequence','Use verified genomic template to retain requested introns.'),('Express an intron-free coding insert','Use matching transcript-derived cDNA to exclude introns.')]
        for request,strategy in choices:
            with self.subTest(request=request):
                s,p,sid,r=self.choice(strategy,biology=request);self.assertEqual(r['status'],'complete')
                self.assertEqual(s.state(sid)['accepted_decisions']['physical_source_strategy'],strategy)
    def test_only_source_material_paragraph_changed(self):
        start=SYSTEM.index('Prefer scientifically suitable plasmids');end=SYSTEM.index('Return a tool turn as',start)
        paragraph=SYSTEM[start:end]
        for text in ['Distinguish the sequence reference','public transcript/CDS','exact design, primer and simulation work','availability is unknown, not that it is unavailable or must be synthesized','Choose the practical physical source independently']:
            self.assertIn(text,paragraph)
        for marker in ['IL6','zebrafish','AscI','EcoRI','restriction cloning','PCR over synthesis','plasmid >']:self.assertNotIn(marker,paragraph)
        # All pre-existing completion, molecular, skills, state and evidence guidance is byte-preserved.
        original=SYSTEM[:start]+OLD+SYSTEM[end:]
        self.assertEqual(hashlib.sha256(original.encode()).hexdigest(),'4cc39f7fade5558066b57c1d9a35d74766734de5a5db4c4d1f0bdb9f0fd6dc59')
