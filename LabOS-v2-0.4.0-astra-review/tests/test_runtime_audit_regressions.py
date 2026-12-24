"""Regressions for the 2026-10-06 runtime audit; no live inference."""
import ast
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from jsonschema import Draft202012Validator
from labos.execution_round import execute
from labos.hermes_provider import action_schema
from labos.resources import Catalog, Resource
from labos.run_policy import Limits, accounting
from labos.runtime import Scientist, SYSTEM
from labos.store import Store, encode
from labos.toolbox.workspace import Workspace

class Provider:
    identity={'provider':'audit-offline'}
    def __init__(self,steps):self.steps=iter(steps);self.messages=[]
    def complete(self,m,t):
        self.messages.append(deepcopy(m));step=next(self.steps)
        return step(m) if callable(step) else deepcopy(step)
def tool(name,args):return {'tool_calls':[{'tool':name,'arguments':args}]}
def ref(call,pointer):return {'$result':{'call_id':call,'pointer':pointer}}
def obs(messages):return [json.loads(m['content']) for m in messages if m['role']=='tool']
def contract():return {'task_type':'audit','goal':'Report measured value','required_deliverables':[{'description':'Report','status':'complete'}],'done_when':['Report'],'unresolved_blockers':[],'status':'complete'}
def final(evidence_id,extract):return {'answer':'Measured value is 27.','evidence_review':'Exact fixture measurement supports the claim.','evidence':[{'id':evidence_id,'extract':extract}],'task_contract':contract()}

class RuntimeAuditRegressions(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name);self.store=Store(self.root/'state.sqlite');self.addCleanup(self.store.db.close)
    def setup(self,resources,steps,**kwargs):
        p=Provider(steps);s=Scientist(self.store,Catalog(resources),p,**kwargs);return s,p,s.create()
    def observations(self,sid):return [e['payload'] for e in self.store.events(sid) if e['kind']=='observation']
    def test_prior_scientific_prompt_preserved_except_authorized_working_state_guidance(self):
        start=SYSTEM.index('Optional scientist_state also accepts open_questions')
        end=SYSTEM.index('You may revise accepted decisions freely',start)
        baseline=SYSTEM[:start]+SYSTEM[end:]
        policy_start=baseline.index("Infer required deliverables narrowly")
        policy_end=baseline.index("LabOS stores your task contract.",policy_start)
        baseline=baseline[:policy_start]+baseline[policy_end:]
        evidence_start=baseline.index("Before answering, YOU review whether factual claims necessary")
        evidence_end=baseline.index('Return completion as',evidence_start)
        baseline=baseline[:evidence_start]+"Before answering, YOU review whether every factual claim is supported by evidence.\n"+baseline[evidence_end:]
        source_start=baseline.index("Prefer scientifically suitable plasmids")
        source_end=baseline.index("Return a tool turn as",source_start)
        baseline=baseline[:source_start]+'Prefer scientifically suitable plasmids, components, enzymes and other materials\nalready physically available in the LabOS library. Assess their availability and\ncompatibility from library evidence yourself; names alone do not establish suitability.\nUse external sources when existing materials are insufficient or need reference evidence.\nThis is a preference, not an automatic selection or mandatory sequence of tool calls.\n'+baseline[source_end:]
        self.assertEqual(hashlib.sha256(baseline.encode()).hexdigest(),'4b5c5f521b15a6bb0966726bc1a2e965e5b956fc58552f7c83bcf4077f7bbcc8')
    def test_mixed_metadata_execution_and_individual_failure(self):
        measured=[]
        resources=[Resource('measure','tool','Exact',handler=lambda value:measured.append(value) or {'value':value}),Resource('skill.fixture','skill','Advisory',content='fixture')]
        response={'tool_calls':[{'tool':'describe_tools','arguments':{'tool_ids':['measure']}},{'tool':'load_skill','arguments':{'skill_id':'skill.fixture'}},{'tool':'measure','arguments':{'value':27}},{'tool':'describe_tools','arguments':{'tool_ids':['missing']}}]}
        s,p,sid=self.setup(resources,[response]);Draft202012Validator(action_schema(s._tools([]))).validate(response)
        self.assertEqual(s.run(sid,'Audit',1)['status'],'paused')
        observations=self.observations(sid);self.assertEqual([o['ok'] for o in observations],[True,True,True,False]);self.assertEqual(measured,[27])
        self.assertEqual(s.state(sid)['active_skills'],['skill.fixture'])
        self.assertEqual([o['action'] for o in observations],['describe_tools','load_skill','execute_resource','describe_tools'])
        self.assertEqual(len([m for m in s._messages(self.store.events(sid)) if m['role']=='tool']),4)
    def test_multiple_metadata_requests_are_ordinary_rounds(self):
        rs=[Resource('a','skill','A',content='a'),Resource('b','skill','B',content='b')]
        response={'tool_calls':[{'tool':'list_skills','arguments':{}},{'tool':'load_skill','arguments':{'skill_id':'a'}},{'tool':'load_skill','arguments':{'skill_id':'b'}}]}
        s,p,sid=self.setup(rs,[response]);s.run(sid,'Audit',1)
        self.assertTrue(all(o['ok'] for o in self.observations(sid)));self.assertEqual(s.state(sid)['active_skills'],['a','b'])
    def test_invalid_dependency_does_not_discard_independent_valid_call(self):
        used=[];r=Resource('read','tool','Read',handler=lambda value:used.append(value) or {'value':value},metadata={'chain_safe':True})
        calls={'tool_calls':[{'tool':'read','arguments':{'value':ref('missing','/output/value')}},{'tool':'read','arguments':{'value':27}}]}
        s,p,sid=self.setup([r],[calls]);s.run(sid,'Audit',1)
        self.assertEqual(used,[27]);self.assertEqual([o['ok'] for o in self.observations(sid)],[False,True])
    def test_malformed_reference_does_not_discard_independent_valid_call(self):
        used=[];r=Resource('read','tool','Read',handler=lambda value:used.append(value) or {'value':value})
        response={'tool_calls':[{'tool':'read','arguments':{'value':{'$result':{'call_id':'x'}}}},{'tool':'read','arguments':{'value':27}}]}
        s,p,sid=self.setup([r],[response]);s.run(sid,'Audit',1);self.assertEqual(used,[27]);self.assertEqual([o['ok'] for o in self.observations(sid)],[False,True])
    def test_workspace_reads_and_writes_execute_again_after_mutation(self):
        w=Workspace(self.root/'workspace');resources=[Resource('workspace_write','tool','Write',handler=w.write),Resource('workspace_read','tool','Read',handler=w.read)]
        steps=[tool('workspace_write',{'path':'x.txt','content':'OLD','overwrite':True}),tool('workspace_read',{'path':'x.txt'}),tool('workspace_write',{'path':'x.txt','content':'NEW','overwrite':True}),tool('workspace_read',{'path':'x.txt'}),tool('workspace_write',{'path':'x.txt','content':'OLD','overwrite':True})]
        s,p,sid=self.setup(resources,steps);s.run(sid,'Edit and verify',5);o=self.observations(sid)
        self.assertEqual(o[3]['result']['output']['content'],'NEW');self.assertEqual((w.root/'x.txt').read_text(),'OLD');self.assertTrue(all('execution_reused_from_call_id' not in row['result'] for row in o))
    def test_mutable_reads_are_fresh_after_restart(self):
        value=[1];r=Resource('db_read','database','Read',handler=lambda:{'value':value[0]})
        s,p,sid=self.setup([r],[tool('db_read',{})]);s.run(sid,'Read',1);value[0]=2
        Scientist(self.store,s.catalog,Provider([tool('db_read',{})])).run(sid,max_steps=1)
        self.assertEqual(self.observations(sid)[-1]['result']['output']['value'],2)
    def test_unknown_and_sandbox_handlers_do_not_cache(self):
        counts=[];r=Resource('run_code','tool','Sandbox fixture',handler=lambda code:counts.append(code) or {'exit_code':0})
        s,p,sid=self.setup([r],[tool('run_code',{'code':'print(1)'}),tool('run_code',{'code':'print(1)'})]);s.run(sid,'Run',2);self.assertEqual(len(counts),2)
    def test_purity_is_explicit_and_only_pure_tools_reuse(self):
        from labos.toolbox.registry import resources
        catalog=Catalog(resources(self.root/'catalog'))
        for name in ['workspace_read','workspace_write','write_fasta','write_csv','workspace_list','parse_sequence_file','run_code','search_library','get_sequence','ncbi_fetch']:
            self.assertFalse(catalog.resources[name].metadata['pure'],name)
        for name in ['junction_window','map_crispr_pam','simulate_pcr','primer_thermodynamics','restriction_map']:
            self.assertTrue(catalog.resources[name].metadata['pure'],name)
        used=[];r=Resource('calc','tool','Pure',handler=lambda value:used.append(value) or {'value':value},metadata={'pure':True,'parallel_safe':True})
        response={'tool_calls':[{'tool':'calc','arguments':{'value':27}},{'tool':'calc','arguments':{'value':27}}]}
        s,p,sid=self.setup([r],[response]);s.run(sid,'Calc',1);self.assertEqual(used,[27]);self.assertEqual(accounting(self.store.events(sid))['reused_tool_calls'],1)
        Scientist(self.store,s.catalog,Provider([tool('calc',{'value':27})])).run(sid,max_steps=1);self.assertEqual(used,[27])
    def test_pure_failed_outputs_are_not_cached(self):
        runs=[];r=Resource('calc','tool','Fail',handler=lambda:runs.append(1) or {'nested':{'exit_code':1}},metadata={'pure':True})
        s,p,sid=self.setup([r],[tool('calc',{}),tool('calc',{})]);s.run(sid,'Calc',2);self.assertEqual(runs,[1,1])
    def test_interrupted_execution_is_not_replayed(self):
        runs=[];r=Resource('write','tool','Write',handler=lambda:runs.append(1) or {})
        s,p,sid=self.setup([r],[{'ask_user':'Inspect interrupted output?'}]);self.store.append(sid,'action',{'id':'old','name':'execute_resource','arguments':{'resource_id':'write','arguments':{}}})
        self.assertEqual(s.run(sid)['status'],'waiting_for_user');self.assertEqual(runs,[]);self.assertIn('outcome unknown',self.observations(sid)[0]['error'])
    def test_failed_evidence_cannot_be_laundered_by_rehydration(self):
        def fail():raise ValueError('No measured result. Attempted value 27 failed.')
        def read(m):return tool('read_evidence',{'evidence_id':obs(m)[0]['id']})
        def bad_final(m):return final(obs(m)[-1]['id'],'Attempted value 27 failed.')
        s,p,sid=self.setup([Resource('fail','tool','Fail',handler=fail)],[tool('fail',{}),read,bad_final]);self.assertEqual(s.run(sid,'Measure',3)['status'],'paused');o=self.observations(sid)
        self.assertFalse(o[0]['citation_eligible']);self.assertTrue(o[1]['ok']);self.assertFalse(o[1]['citation_eligible']);self.assertFalse(o[2]['ok'])
        restored=o[1]['result'];self.assertEqual(restored['original_observation'],o[0]);self.assertEqual(restored['evidence_id'],o[0]['id']);self.assertEqual(restored['action'],'execute_resource');self.assertFalse(restored['ok']);self.assertFalse(restored['citation_eligible'])
    def test_clarifications_and_answers_remain_ineligible_after_rehydration(self):
        s,p,sid=self.setup([],[])
        for action in ['ask_user','submit_answer','read_evidence']:
            original={'id':action,'call_id':'call_'+action,'action':action,'ok':True,'result':{'text':'27'}}
            self.store.append(sid,'observation',original)
            got=s._execute({'name':'read_evidence','arguments':{'evidence_id':action}},self.store.events(sid));self.assertFalse(got['citation_eligible']);self.assertEqual(got['original_observation']['action'],action)
    def test_successful_original_evidence_can_be_cited_after_rehydration(self):
        def read(m):return tool('read_evidence',{'evidence_id':obs(m)[0]['id']})
        def good_final(m):return final(obs(m)[-1]['result']['evidence_id'],'"value": 27')
        s,p,sid=self.setup([Resource('measure','tool','Measure',handler=lambda:{'value':27})],[tool('measure',{}),read,good_final],compact_context=True)
        self.assertEqual(s.run(sid,'Measure',3)['status'],'complete');o=self.observations(sid);self.assertTrue(o[1]['result']['citation_eligible']);self.assertFalse(o[1]['citation_eligible'])
    def test_nonzero_exit_output_is_not_citation_evidence(self):
        s,p,sid=self.setup([Resource('run','tool','Fail',handler=lambda:{'exit_code':1,'stdout':'27'})],[tool('run',{})]);s.run(sid,'Run',1);o=self.observations(sid)[0];self.assertFalse(o['citation_eligible'])
        with self.assertRaisesRegex(ValueError,'unsuccessful'):s._review({'evidence_review':'Bad','claims':[{'text':'27','evidence':[{'id':o['id'],'extract':'27'}]}]},self.store.events(sid))
    def test_same_round_warning_blocks_but_later_explicit_reference_succeeds(self):
        used=[];rs=[Resource('source','tool','Warn',handler=lambda:{'sequence':'ATG','warnings':['Review first']}),Resource('consume','tool','Consume',handler=lambda sequence:used.append(sequence) or {'sequence':sequence},metadata={'chain_safe':True})]
        response={'tool_calls':[{'tool':'source','arguments':{},'id':'src'},{'tool':'consume','arguments':{'sequence':ref('src','/output/sequence')}}]}
        def later(m):return tool('consume',{'sequence':ref(obs(m)[0]['call_id'],'/output/sequence')})
        s,p,sid=self.setup(rs,[response,later]);s.run(sid,'Inspect then decide',2);o=self.observations(sid)
        self.assertFalse(o[1]['ok']);self.assertTrue(o[2]['ok']);self.assertEqual(used,['ATG']);prov=o[2]['result']['reference_provenance'][0];self.assertEqual(prov['evidence_id'],o[0]['id']);self.assertEqual(prov['warnings'][0]['value'],['Review first'])
    def test_later_candidate_selection_is_scientist_authored(self):
        used=[];rs=[Resource('source','tool','Choices',handler=lambda:{'products':[{'sequence':'ATG'},{'sequence':'AAA'}]}),Resource('consume','tool','Use',handler=lambda sequence:used.append(sequence) or {},metadata={'chain_safe':True})]
        def select(m):return tool('consume',{'sequence':ref(obs(m)[0]['call_id'],'/output/products/1/sequence')})
        s,p,sid=self.setup(rs,[tool('source',{}),select]);s.run(sid,'Inspect choices',2);self.assertEqual(used,['AAA']);self.assertTrue(self.observations(sid)[1]['ok'])
    def test_product_reference_preserves_parent_warning_after_restart(self):
        rs=[Resource('source','tool','Warn',handler=lambda:{'warnings':['Parent warning'],'products':[{'sequence':'ATG'}]}),Resource('consume','tool','Use',handler=lambda sequence:{'sequence':sequence},metadata={'chain_safe':True})]
        s,p,sid=self.setup(rs,[tool('source',{})]);s.run(sid,'Inspect',1);o=self.observations(sid)[0];product=next(iter(s.state(sid)['exact_products'].values()))
        self.assertEqual(product['provenance']['warnings'][0]['value'],['Parent warning']);self.assertEqual(product['provenance']['evidence_id'],o['id'])
        restarted=Scientist(self.store,s.catalog,Provider([tool('consume',{'sequence':ref(product['id'],'/sequence')})]));restarted.run(sid,max_steps=1)
        got=self.observations(sid)[1];self.assertTrue(got['ok']);self.assertEqual(got['result']['reference_provenance'][0]['warnings'][0]['value'],['Parent warning'])
        self.assertEqual(self.observations(sid)[0],o)
    def test_unsafe_and_failed_prior_references_still_reject(self):
        used=[];rs=[Resource('source','tool','Source',handler=lambda:(_ for _ in ()).throw(ValueError('failed'))),Resource('use','tool','Use',handler=lambda sequence:used.append(sequence),metadata={'chain_safe':True})]
        def later(m):return tool('use',{'sequence':ref(obs(m)[0]['call_id'],'/output/sequence')})
        s,p,sid=self.setup(rs,[tool('source',{}),later]);s.run(sid,'Audit',2);self.assertEqual(used,[]);self.assertFalse(self.observations(sid)[1]['ok'])
    def test_repair_limit_for_compact_native_single_and_native_lists(self):
        patch={'repairs':[{'description':'one','evidence_ids':[]},{'description':'two','evidence_ids':[]}]}
        paths=[{'scientist_state':patch},{'id':'n','name':'submit_answer','arguments':{'answer':'Audit','scientist_state':patch}},[{'id':'n','name':'submit_answer','arguments':{'answer':'Audit','scientist_state':patch}}],[{'id':'n','name':'list_skills','arguments':{'scientist_state':{'repairs':[patch['repairs'][0]]}}},{'id':'m','name':'list_skills','arguments':{'scientist_state':{'repairs':[patch['repairs'][1]]}}}]]
        for path in paths:
            with self.subTest(path=path):
                s,p,sid=self.setup([], [path],limits=Limits(max_repairs=1));r=s.run(sid,'Audit',1);self.assertIn('repair limit',r['reason']);self.assertEqual(accounting(self.store.events(sid))['repairs'],0);self.assertEqual(self.observations(sid),[])
    def test_native_repair_at_limit_persists_and_restart_limit_applies(self):
        response={'id':'n','name':'list_skills','arguments':{'scientist_state':{'repairs':[{'description':'one','evidence_ids':[]}]}}}
        s,p,sid=self.setup([], [response],limits=Limits(max_repairs=1));s.run(sid,'Audit',1);self.assertEqual(accounting(self.store.events(sid))['repairs'],1);self.assertTrue(self.observations(sid)[0]['ok'])
        r=Scientist(self.store,s.catalog,Provider([response]),limits=Limits(max_repairs=1)).run(sid,max_steps=1);self.assertIn('repair limit',r['reason']);self.assertEqual(accounting(self.store.events(sid))['repairs'],1)
