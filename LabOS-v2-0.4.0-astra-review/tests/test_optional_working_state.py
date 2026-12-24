"""Scripted scientists prove optional state transport, never biological route selection."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from jsonschema import Draft202012Validator,ValidationError
from labos.hermes_provider import action_schema
from labos.resources import Resource,Catalog
from labos.runtime import Scientist,SYSTEM
from labos.session_state import SCHEMA,snapshot,context,validate_patch
from labos.store import Store,encode
from labos.run_policy import trace

class Provider:
    identity={'provider':'optional-state-offline'}
    def __init__(self,steps):self.steps=iter(steps);self.calls=[]
    def complete(self,messages,tools):
        self.calls.append(deepcopy((messages,tools)));step=next(self.steps)
        return step(messages) if callable(step) else deepcopy(step)
def tool(name,args=None,**state):return {'tool_calls':[{'tool':name,'arguments':args or {}}],**state}
def observations(messages):return [json.loads(m['content']) for m in messages if m['role']=='tool']
def final(messages,**state):
    ob=next(o for o in observations(messages) if o.get('ok') and o['action']=='execute_resource')
    return {'answer':'The source was inspected.','evidence_review':'The successful inspection is the evidence.',
        'evidence':[{'id':ob['id'],'extract':'"source": "fixture"'}],
        'task_contract':{'task_type':'scientist-owned task','goal':'Inspect source','required_deliverables':[{'description':'Supported report','status':'complete'}],'done_when':['Report evidence'],'unresolved_blockers':[],'status':'complete'},**state}

class OptionalWorkingStateTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
        self.store=Store(self.root/'state.sqlite');self.addCleanup(self.store.db.close);self.executed=[]
        self.resources=[Resource('inspect','tool','Inspect fixture',source='fixture',handler=lambda:{'source':'fixture','sequence':'ATG'}),Resource('implement','tool','Explicit scientist implementation',source='fixture',handler=lambda method:self.executed.append(method) or {'source':'fixture','method':method})]
    def run_fixture(self,request,steps,resources=None):
        p=Provider(steps);s=Scientist(self.store,Catalog(resources or self.resources),p);sid=s.create();r=s.run(sid,request,len(steps));return s,p,sid,r
    def test_default_generic_state_has_no_inferred_overlays(self):
        for request in ['Replace IRF8 with IL6','Rate this plasmid for zebrafish IVT','What is the length?']:
            sid=self.store.create(Provider.identity);self.store.append(sid,'user',{'text':request});state=snapshot(self.store.events(sid))
            for name in ['objective','working_plan','accepted_decisions','evidence_refs','product_refs','open_questions']:self.assertIn(name,state)
            self.assertIsNone(state['design_intent']);self.assertIsNone(state['evaluation_focus'])
            self.assertNotIn('design_intent',context(self.store.events(sid)));self.assertNotIn('evaluation_focus',context(self.store.events(sid)))
    def test_simple_task_completes_without_either_overlay(self):
        s,p,sid,r=self.run_fixture('What is in this plasmid?',[tool('inspect'),final]);self.assertEqual(r['status'],'complete');self.assertIsNone(s.state(sid)['design_intent']);self.assertIsNone(s.state(sid)['evaluation_focus']);self.assertEqual(len(p.calls),2)
    def test_rate_zebrafish_ivt_uses_only_optional_evaluation_focus(self):
        focus={'intended_use':'zebrafish IVT','questions':['Does the source support the intended IVT use?']}
        s,p,sid,r=self.run_fixture('Rate this plasmid for zebrafish IVT',[tool('inspect',scientist_state={'evaluation_focus':focus}),final])
        self.assertEqual(r['status'],'complete');self.assertIsNone(s.state(sid)['design_intent']);self.assertEqual(s.state(sid)['evaluation_focus'],focus);self.assertEqual(self.executed,[]);self.assertIn(encode(focus),p.calls[1][0][0]['content'])
    def test_functional_evaluation_never_requires_redesign(self):
        focus={'intended_use':'scientist-selected expression use','questions':['What function is supported?','What remains uncertain?']}
        s,p,sid,r=self.run_fixture('Is this plasmid functional?',[tool('inspect',scientist_state={'evaluation_focus':focus}),final]);self.assertEqual(r['status'],'complete');self.assertIsNone(s.state(sid)['design_intent']);self.assertEqual(self.executed,[])
    def test_evaluation_also_completes_without_focus(self):
        for request in ['Rate this plasmid for zebrafish IVT','Is this plasmid functional?']:
            s,p,sid,r=self.run_fixture(request,[tool('inspect'),final]);self.assertEqual(r['status'],'complete');self.assertIsNone(s.state(sid)['design_intent']);self.assertIsNone(s.state(sid)['evaluation_focus'])
    def test_replace_irf8_can_create_and_revise_intent_with_ordinary_calls(self):
        original={'required_functions':['IL6','P2A','reporter'],'preserve':['existing reporter'],'change':['IRF8 -> stopless IL6'],'intended_architecture':'scientist-selected'}
        revised={**original,'preserve':['existing reporter','existing P2A']}
        s,p,sid,r=self.run_fixture('Replace IRF8 with IL6',[tool('inspect',scientist_state={'design_intent':original}),tool('implement',{'method':'scientist-chosen'},scientist_state={'design_intent':revised}),final])
        self.assertEqual(r['status'],'complete');self.assertEqual(s.state(sid)['design_intent'],revised);self.assertEqual(self.executed,['scientist-chosen']);self.assertEqual(len(p.calls),3)
    def test_il6_clarification_retains_scientist_authored_intent(self):
        request='I want IL6 P2A mTurq for zebrafish overexpression. Use restriction cloning.'
        p=Provider([{'ask_user':'IVT or stable DNA?'}]);s=Scientist(self.store,Catalog(self.resources),p);sid=s.create();self.assertEqual(s.run(sid,request,1)['status'],'waiting_for_user');self.assertIsNone(s.state(sid)['design_intent'])
        intent={'required_functions':['IL6','P2A','mTurquoise2','IVT-compatible expression'],'preserve':['existing SP6/IVT architecture','existing P2A','existing mTurquoise2'],'change':['IRF8 -> stopless IL6'],'intended_architecture':'scientist-chosen source-derived architecture'}
        p2=Provider([tool('inspect',scientist_state={'design_intent':intent}),tool('implement',{'method':'scientist-chosen restriction strategy'}),final]);resumed=Scientist(self.store,s.catalog,p2);r=resumed.run(sid,'IVT',3)
        self.assertEqual(r['status'],'complete');self.assertEqual(resumed.state(sid)['design_intent'],intent);self.assertIn(encode(intent),p2.calls[1][0][0]['content']);self.assertEqual(self.executed,['scientist-chosen restriction strategy'])
    def test_restart_retains_both_overlays_without_replaying_source(self):
        long='ATG'*10000;resources=[Resource('inspect','tool','Inspect',source='fixture',handler=lambda:{'source':'fixture','sequence':long})]
        intent={'preserve':['scientist-selected cassette']};focus={'questions':['Scientist-selected question']}
        s,p,sid,r=self.run_fixture('Inspect',[tool('inspect',scientist_state={'design_intent':intent,'evaluation_focus':focus})],resources)
        restarted=Store(self.store.path);self.addCleanup(restarted.db.close);p2=Provider([final]);s2=Scientist(restarted,s.catalog,p2);self.assertEqual(s2.run(sid,max_steps=1)['status'],'complete')
        system=p2.calls[0][0][0]['content'];self.assertIn(encode(intent),system);self.assertIn(encode(focus),system);self.assertNotIn(long,system);self.assertLess(len(encode(context(restarted.events(sid)))),1500);self.assertEqual(trace(restarted,sid)['state']['design_intent'],intent)
    def test_clear_removes_active_context_and_history_keeps_original_patch(self):
        intent={'preserve':['old cassette']};focus={'questions':['old question']}
        steps=[tool('inspect',scientist_state={'design_intent':intent,'evaluation_focus':focus}),tool('inspect',scientist_state={'design_intent':None,'evaluation_focus':None}),final]
        s,p,sid,r=self.run_fixture('Inspect',steps);self.assertEqual(r['status'],'complete');state=s.state(sid);self.assertIsNone(state['design_intent']);self.assertIsNone(state['evaluation_focus']);self.assertNotIn(encode(intent),p.calls[2][0][0]['content']);self.assertNotIn('design_intent',context(self.store.events(sid)))
        patches=[e['payload'] for e in self.store.events(sid) if e['kind']=='scientist_state'];self.assertEqual(patches[0]['design_intent'],intent)
    def test_overlays_are_replaceable_notes_not_tool_or_completion_gates(self):
        intent={'required_functions':['Unresolved scientist goal'],'preserve':['old cassette'],'change':['later reconsidered'],'intended_architecture':'Method A'}
        steps=[tool('inspect',scientist_state={'design_intent':intent,'open_questions':['Still an open working question']}),tool('implement',{'method':'Method B'}),lambda m:final(m,scientist_state={'design_intent':{'change':['replace formerly preserved cassette']}})]
        s,p,sid,r=self.run_fixture('Modify construct',steps);self.assertEqual(r['status'],'complete');self.assertEqual(self.executed,['Method B']);self.assertEqual(s.state(sid)['design_intent'],{'change':['replace formerly preserved cassette']});self.assertEqual(s.state(sid)['open_questions'],['Still an open working question'])
    def test_state_only_turn_does_not_trigger_any_tools(self):
        s,p,sid,r=self.run_fixture('Modify',[{'scientist_state':{'design_intent':{'change':['scientist-authored change']},'evaluation_focus':{'questions':['optional']}}}]);self.assertEqual(r['status'],'paused');self.assertEqual(self.executed,[]);self.assertEqual(s.state(sid)['tool_results'],{})
    def test_schema_accepts_omitted_partial_clear_and_state_on_all_turn_types(self):
        s=Scientist(self.store,Catalog(self.resources),Provider([]));v=Draft202012Validator(action_schema(s._tools([])))
        for response in [tool('inspect'),{'ask_user':'Species?','scientist_state':{'design_intent':None}}, {'scientist_state':{'design_intent':{'preserve':[]}}},{'answer':'Report','scientist_state':{'evaluation_focus':{'intended_use':'analysis'}}}]:v.validate(response)
        for patch in [{'design_intent':{'preserve':'text'}},{'evaluation_focus':{'questions':[1]}},{'design_intent':{'enzyme':'chosen by controller'}}]:
            with self.assertRaises(ValidationError):Draft202012Validator(SCHEMA).validate(patch)
    def test_generic_refs_and_questions_are_editable_but_keep_recorded_identity(self):
        s,p,sid,r=self.run_fixture('Inspect',[tool('inspect')]);state=s.state(sid);ev=state['evidence_refs'][0];prod=state['product_refs'][0]
        validate_patch({'evidence_refs':[ev],'product_refs':[prod],'open_questions':['Any limitation?']},self.store.events(sid));self.store.append(sid,'scientist_state',{'evidence_refs':[],'product_refs':[],'open_questions':[]})
        state=s.state(sid);self.assertEqual(state['evidence_refs'],[]);self.assertEqual(state['product_refs'],[]);self.assertIn(prod,state['exact_products']);self.assertIn(ev,state['tool_results'])
        for patch in [{'evidence_refs':['invented']},{'product_refs':['invented']}]:
            with self.assertRaises(ValueError):validate_patch(patch,self.store.events(sid))
    def test_native_overlay_uses_same_state_transport(self):
        response={'id':'native','name':'inspect','arguments':{'scientist_state':{'design_intent':{'change':['explicit change']}}}}
        s,p,sid,r=self.run_fixture('Modify',[response,final]);self.assertEqual(r['status'],'complete');self.assertEqual(s.state(sid)['design_intent'],{'change':['explicit change']})
    def test_prompt_guidance_is_generic_and_optional(self):
        self.assertIn('Before choosing a physical build method for a molecular construction or modification task',SYSTEM)
        self.assertIn('Neither overlay is required',SYSTEM);self.assertIn('null clears it',SYSTEM)
        state_guidance=SYSTEM[SYSTEM.index('Optional scientist_state also'):SYSTEM.index('You may revise accepted decisions freely')]
        for marker in ['IRF8','IL6','AscI','EcoRI']:self.assertNotIn(marker,state_guidance)
