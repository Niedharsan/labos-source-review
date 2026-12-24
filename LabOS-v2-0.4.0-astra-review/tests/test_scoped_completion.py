"""Prompt policy plus scripted transport regressions; live inference is tested separately."""
from copy import deepcopy
import json
import tempfile
from pathlib import Path
import unittest
from labos.resources import Catalog,Resource
from labos.runtime import Scientist,SYSTEM
from labos.store import Store

class Provider:
    identity={'model':'scope-policy-fixture'}
    def __init__(self,steps):self.steps=iter(steps);self.calls=[]
    def complete(self,messages,tools):
        self.calls.append(deepcopy(messages));step=next(self.steps)
        return step(messages) if callable(step) else deepcopy(step)

def contract(descriptions,status='complete'):
    return {'task_type':'scientist-selected design','goal':'Requested molecular result',
        'required_deliverables':[{'description':d,'status':'complete'} for d in descriptions],
        'done_when':['Requested outcome is grounded'],'unresolved_blockers':[],'status':status}
def call(tool):return {'tool_calls':[{'tool':tool,'arguments':{}}]}
def answer(descriptions,invalid=None):
    def step(messages):
        observations=[json.loads(m['content']) for m in messages if m['role']=='tool']
        evidence=[{'id':o['id'],'extract':'"source": "'+o['result']['output']['source']+'"'} for o in observations if o['ok'] and o['action']=='execute_resource']
        if invalid is not None:evidence=[invalid]
        return {'answer':'Requested design and relevant checks are resolved. Optional procedures can be considered later.',
            'evidence_review':'Exact design output and relevant validation support the core result; optional advice is qualified.',
            'evidence':evidence,'task_contract':contract(descriptions)}
    return step

class ScopedCompletionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.store=Store(Path(self.tmp.name)/'state.sqlite');self.addCleanup(self.store.db.close);self.executed=[]
        def handler(name):
            def run():
                self.executed.append(name)
                return {'source':name,**({'architecture':'scientist-selected','sequence':'ATGAAATAA','validation':{'junctions':'resolved','internal_stops':0}} if name=='design' else {})}
            return run
        self.catalog=Catalog([Resource(n,'tool',n,handler=handler(n)) for n in ['design','pubmed_search','vendor_document']])
    def run_fixture(self,request,steps):
        p=Provider(steps);s=Scientist(self.store,self.catalog,p);sid=s.create();result=s.run(sid,request,len(steps));return s,p,sid,result
    def test_construct_completes_with_exact_design_and_relevant_validation(self):
        requirements=['Architecture','Exact molecular outputs','Relevant molecular validation']
        s,p,sid,r=self.run_fixture('Design this construct',[call('design'),answer(requirements)])
        self.assertEqual(r['status'],'complete');self.assertEqual(self.executed,['design']);self.assertEqual(len(p.calls),2)
        self.assertEqual(r['task_contract'],contract(requirements))
        self.assertEqual(s.run(sid)['status'],'complete');self.assertEqual(len(p.calls),2)
    def test_optional_downstream_questions_do_not_block_completion(self):
        first=call('design');first['scientist_state']={'open_questions':['Optional vendor choice','Optional protocol details','Optional literature review']}
        s,p,sid,r=self.run_fixture('Design a construct',[first,answer(['Molecular design'])])
        self.assertEqual(r['status'],'complete');self.assertEqual(self.executed,['design']);self.assertEqual(len(s.state(sid)['open_questions']),3)
        self.assertEqual([d['description'] for d in r['task_contract']['required_deliverables']],['Molecular design'])
    def test_downstream_terms_do_not_trigger_external_tools(self):
        for term in ['IVT','transfection','sequencing']:
            with self.subTest(term=term):
                before=len(self.executed)
                s,p,sid,r=self.run_fixture('Design a construct for '+term,[call('design'),answer(['Molecular design'])])
                self.assertEqual(r['status'],'complete');self.assertEqual(self.executed[before:],['design'])
    def test_explicit_protocol_and_literature_request_keeps_research_available(self):
        req=['Molecular design','Full protocol','Literature-supported procedure','Vendor conditions']
        s,p,sid,r=self.run_fixture('Design the construct and provide a full literature-supported protocol with vendor conditions',
            [call('design'),call('pubmed_search'),call('vendor_document'),answer(req)])
        self.assertEqual(r['status'],'complete');self.assertEqual(self.executed,['design','pubmed_search','vendor_document']);self.assertEqual(r['task_contract'],contract(req))
    def test_core_evidence_unknown_id_still_rejected(self):
        s,p,sid,r=self.run_fixture('Design',[call('design'),answer(['Design'],{'id':'invented','extract':'ATG'}),answer(['Design'])])
        self.assertEqual(r['status'],'complete');self.assertEqual(len(p.calls),3)
        failures=[e['payload'] for e in self.store.events(sid) if e['kind']=='observation' and not e['payload']['ok']]
        self.assertIn('Unknown or unsuccessful',failures[0]['error'])
    def test_core_evidence_inexact_extract_still_rejected(self):
        def bad(messages):
            result=answer(['Design'])(messages);result['evidence'][0]['extract']='nonexistent molecular claim';return result
        s,p,sid,r=self.run_fixture('Design',[call('design'),bad,answer(['Design'])]);self.assertEqual(r['status'],'complete')
        failures=[e['payload'] for e in self.store.events(sid) if e['kind']=='observation' and not e['payload']['ok']]
        self.assertEqual(len(failures),1);self.assertIn('extract',failures[0]['error'])
    def test_prompt_narrows_contract_and_optional_evidence_research_generically(self):
        for text in ["Infer required deliverables narrowly from the user's requested outcome",'unless they are explicitly requested or necessary to establish the requested molecular result','must not delay, reopen or block completion','Return a candidate as soon as every requirement','not on exhausting available tools','factual claims necessary to the requested result','Do not seek new external evidence merely','qualified recommendation or omit it']:
            self.assertIn(text,SYSTEM)
        scope=SYSTEM[SYSTEM.index('Infer required deliverables narrowly'):SYSTEM.index('LabOS stores your task contract')]
        for name in ['IL6','P2A','IVT','cloning','AscI','EcoRI']:self.assertNotIn(name,scope)
        self.assertIn('Only you assess scientific sufficiency',SYSTEM);self.assertIn('Every executable tool remains callable',SYSTEM)
