from copy import deepcopy
import io
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch
from jsonschema import Draft202012Validator, ValidationError
from labos.resources import Catalog, Resource
from labos.runtime import Scientist, ANSWER, function
from labos.store import Store
from labos.execution_round import execute
from labos.provider import ChatProvider
from labos.hermes_provider import action_schema, HermesCliAgentProvider
from labos.toolbox.workspace import Workspace


def call(label,resource,args):
    return {'id':label,'name':'execute_resource','arguments':{'resource_id':resource,'arguments':args}}


def ref(label,pointer):return {'$result':{'call_id':label,'pointer':pointer}}


class Provider:
    identity={'model':'offline-one-scientist'}
    def __init__(self,rounds):self.rounds=iter(rounds);self.messages=[]
    def complete(self,messages,tools):self.messages.append(messages);step=next(self.rounds);return step(messages) if callable(step) else step


class ExecutionRoundTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);self.store=Store(self.root/'state.sqlite3');self.addCleanup(self.store.db.close)

    def scientist(self,resources,rounds):
        provider=Provider(rounds);scientist=Scientist(self.store,Catalog(resources),provider)
        return scientist,provider,scientist.create()

    def test_independent_calls_really_overlap_separate_failure_and_one_return(self):
        barrier=threading.Barrier(3)
        def read(value):
            barrier.wait(timeout=2)
            if value==2:raise ValueError('individual failure')
            return {'value':value}
        resource=Resource('read','tool','Independent read',handler=read,source='fixture:read',metadata={'parallel_safe':True})
        calls=[call(str(i),'read',{'value':i}) for i in [1,2,3]]
        s,p,sid=self.scientist([resource],[calls])
        result=s.run(sid,'Read independent values',max_steps=1)
        self.assertEqual(result['status'],'paused');self.assertEqual(len(p.messages),1)
        obs=[e['payload'] for e in self.store.events(sid) if e['kind']=='observation']
        self.assertEqual([o['ok'] for o in obs],[True,False,True]);self.assertIn('individual failure',obs[1]['error'])
        self.assertEqual(obs[0]['result']['source'],'fixture:read')
        history=s._messages(self.store.events(sid))
        assistants=[m for m in history if m['role']=='assistant'];self.assertEqual(len(assistants),1)
        self.assertEqual(len(assistants[0]['tool_calls']),3)
        self.assertEqual(len([m for m in history if m['role']=='tool']),3)

    def test_exact_output_chaining_saves_file_in_same_round(self):
        workspace=Workspace(self.root/'workspace')
        resources=[Resource('export','tool','Exact serialization',handler=lambda sequence:{'content':'>exact\n'+sequence+'\n'},metadata={'parallel_safe':True}),
            Resource('save','tool','Exact saving',handler=workspace.write_fasta,metadata={'chain_safe':True})]
        calls=[call('exported','export',{'sequence':'aTGNNN'}),call('saved','save',{'path':'result.fasta','content':ref('exported','/output/content')})]
        original=deepcopy(calls)
        s,p,sid=self.scientist(resources,[calls]);s.run(sid,'Save exact content',max_steps=1)
        self.assertEqual(calls,original);self.assertEqual(len(p.messages),1)
        self.assertEqual((workspace.root/'result.fasta').read_bytes(),b'>exact\naTGNNN\n')
        obs=[e['payload'] for e in self.store.events(sid) if e['kind']=='observation']
        self.assertTrue(all(o['ok'] for o in obs));self.assertEqual(obs[1]['result']['arguments']['content'],'>exact\naTGNNN\n')

    def test_large_prior_sequence_flows_to_write_analysis_and_pcr_without_model_copy(self):
        import random
        from Bio.Seq import Seq
        from labos.toolbox import molecular,sequence as sequence_tools
        rng=random.Random(73)
        sequence=''.join(rng.choice('ACGT') for _ in range(20000))
        workspace=Workspace(self.root/'workspace');generated=[]
        resources=[Resource('get_sequence','tool','Retrieve exact',handler=lambda sequence_id:{'record':{'sequence':sequence,'id':sequence_id}},source='fixture:library'),
            Resource('workspace_write','tool','Save exact',handler=workspace.write,metadata={'chain_safe':True}),
            Resource('analyze_sequence','tool','Analyze exact',handler=sequence_tools.analyze_sequence,metadata={'chain_safe':True,'parallel_safe':True}),
            Resource('simulate_pcr','tool','Exact PCR',handler=molecular.simulate_pcr,metadata={'chain_safe':True,'parallel_safe':True})]
        def downstream(messages):
            ob=json.loads(next(m['content'] for m in messages if m['role']=='tool'))
            generated.extend([call('save','workspace_write',{'path':'large.txt','content':ref(ob['call_id'],'/output/record/sequence')}),
                call('analyze','analyze_sequence',{'sequence':ref(ob['call_id'],'/output/record/sequence'),'topology':'linear'}),
                call('pcr','simulate_pcr',{'template':ref(ob['call_id'],'/output/record/sequence'),
                    'forward_annealing':sequence[:24],'reverse_annealing':str(Seq(sequence[-24:]).reverse_complement()),
                    'forward_tail':'','reverse_tail':'','topology':'linear','max_products':20})])
            return generated
        s,p,sid=self.scientist(resources,[[call('source','get_sequence',{'sequence_id':20})],downstream])
        s.run(sid,'Reuse exact sequence',max_steps=2)
        self.assertEqual((workspace.root/'large.txt').read_text(),sequence)
        self.assertNotIn(sequence,json.dumps(generated))
        observations=[e['payload'] for e in self.store.events(sid) if e['kind']=='observation']
        self.assertTrue(all(o['ok'] for o in observations))
        self.assertEqual(observations[-1]['result']['output']['products'][0]['sequence'],sequence)
        self.assertEqual(observations[0]['result']['output']['record']['sequence'],sequence)
        self.assertIn(sequence,json.dumps(p.messages[1]))
        self.assertEqual(len(p.messages),2)

    def test_prior_resolved_ncbi_output_reused_by_single_native_call_after_restart(self):
        workspace=Workspace(self.root/'workspace');sequence='ATGC'*5000
        resources=[Resource('ncbi_fetch','tool','Resolved reference',handler=lambda accession:{'resolved_accession':accession,'records':[{'id':accession,'sequence':sequence}]},source='fixture:ncbi'),
            Resource('workspace_write','tool','Save',handler=workspace.write,metadata={'chain_safe':True})]
        s,p,sid=self.scientist(resources,[[call('fetch','ncbi_fetch',{'accession':'fixture.1'})]])
        s.run(sid,'Fetch',max_steps=1)
        original=self.store.events(sid)[-1]['payload']
        action=call('save','workspace_write',{'path':'reference.txt','content':ref(original['call_id'],'/output/records/0/sequence')})
        p2=Provider([action]);Scientist(self.store,s.catalog,p2).run(sid,max_steps=1)
        self.assertNotIn(sequence,json.dumps(action))
        self.assertEqual((workspace.root/'reference.txt').read_text(),sequence)
        self.assertEqual(original['result']['output']['records'][0]['sequence'],sequence)
        self.assertTrue(self.store.events(sid)[-1]['payload']['ok'])

    def test_prior_failed_missing_and_unsafe_references_do_not_execute(self):
        for output,safe in [({'records':[]},True),
                            ({'records':[{'sequence':'ATG'}]},False),(None,True)]:
            with self.subTest(output=output,safe=safe):
                used=[]
                def fetch():
                    if output is None:raise ValueError('Source unavailable')
                    return output
                resources=[Resource('ncbi_fetch','tool','Source',handler=fetch),
                    Resource('save','tool','Save',handler=lambda content:used.append(content),metadata={'chain_safe':safe})]
                def later(messages):
                    ob=json.loads(next(m['content'] for m in messages if m['role']=='tool'))
                    return [call('save','save',{'content':ref(ob['call_id'],'/output/records/0/sequence')})]
                s,p,sid=self.scientist(resources,[[call('fetch','ncbi_fetch',{})],later])
                s.run(sid,'Inspect',max_steps=2)
                self.assertEqual(used,[])
                self.assertFalse(self.store.events(sid)[-1]['payload']['ok'])

    def test_dependency_failure_warning_and_non_deterministic_target_stop(self):
        for source,chain_safe in [(lambda:(_ for _ in ()).throw(ValueError('source failed')),True),
            (lambda:{'content':'ATG','warnings':['Requires interpretation']},True),
            (lambda:{'content':'ATG'},False)]:
            with self.subTest(chain_safe=chain_safe):
                invoked=[]
                resources=[Resource('source','tool','Source',handler=source,metadata={'parallel_safe':True}),
                    Resource('later','tool','Later',handler=lambda content:invoked.append(content),metadata={'chain_safe':chain_safe})]
                s,p,sid=self.scientist(resources,[[call('a','source',{}),call('b','later',{'content':ref('a','/output/content')})]])
                s.run(sid,'Inspect',max_steps=1);self.assertEqual(invoked,[])
                self.assertFalse(self.store.events(sid)[-1]['payload']['ok'])

    def test_cycles_unknown_references_and_limits_have_no_side_effects(self):
        invoked=[];catalog=Catalog([Resource('x','tool','Exact',handler=lambda value:invoked.append(value),metadata={'chain_safe':True})])
        for calls in [[call('a','x',{'value':ref('b','/output/value')}),call('b','x',{'value':ref('a','/output/value')})],
                      [call('a','x',{'value':ref('missing','/output/value')})],
                      [call(str(i),'x',{'value':i}) for i in range(9)]]:
            if len(calls)>8:
                with self.assertRaises(ValueError):execute(calls,catalog,lambda c:catalog.execute(c['arguments']['resource_id'],c['arguments']['arguments']))
            else:
                obs=execute(calls,catalog,lambda c:catalog.execute(c['arguments']['resource_id'],c['arguments']['arguments']))
                self.assertTrue(all(not o['ok'] for o in obs))
        self.assertEqual(invoked,[])

    def test_child_schema_validation_and_missing_pointer_are_isolated(self):
        resources=[Resource('one','tool','Value',handler=lambda:{'value':27},metadata={'parallel_safe':True}),
            Resource('typed','tool','Exact integer',handler=lambda value:{'value':value},
                parameters={'type':'object','properties':{'value':{'type':'integer'}},'required':['value'],'additionalProperties':False},metadata={'parallel_safe':True,'chain_safe':True})]
        calls=[call('a','one',{}),call('b','typed',{'value':'not integer'}),call('c','typed',{'value':ref('a','/output/absent')})]
        s,p,sid=self.scientist(resources,[calls]);s.run(sid,'Read',max_steps=1)
        obs=[e['payload'] for e in self.store.events(sid) if e['kind']=='observation']
        self.assertEqual([o['ok'] for o in obs],[True,False,False])
        self.assertIn('ValidationError',obs[1]['error']);self.assertIn('KeyError',obs[2]['error'])

    def test_restart_records_all_unknown_calls_without_replay(self):
        invoked=[];s,p,sid=self.scientist([Resource('x','tool','Exact',handler=lambda:invoked.append(1))],[[call('new','x',{})]])
        a,b=call('old-a','x',{}),call('old-b','x',{})
        self.store.append_many(sid,[('execution_round',{'id':'old','call_ids':[a['id'],b['id']]}),
            ('action',{**a,'round_id':'old'}),('action',{**b,'round_id':'old'})])
        s.run(sid,max_steps=1);self.assertEqual(invoked,[1])
        self.assertEqual(json.dumps(p.messages[0]).count('outcome unknown'),2)

    def test_no_special_batch_tool_or_mixed_answer_and_contract_conflicts(self):
        s,p,sid=self.scientist([],[])
        self.assertNotIn('parallel_tool_batch',json.dumps(s._tools()))
        s._round(sid,[{'id':'a','name':'submit_answer','arguments':{}}],[])
        self.assertFalse(self.store.events(sid)[-1]['payload']['ok'])
        first=call('a','x',{});second=call('b','x',{})
        first['arguments']['task_contract']={'goal':'one'};second['arguments']['task_contract']={'goal':'two'}
        with self.assertRaises(ValueError):s._round(sid,[first,second],[])

    def test_grouped_evidence_then_same_scientist_final_contract(self):
        state={'task_type':'review','goal':'Report both values',
            'required_deliverables':[{'description':'Supported report','status':'complete'}],
            'done_when':['Report both values'],'unresolved_blockers':[],'status':'complete'}
        def answer(messages):
            obs=[json.loads(m['content']) for m in messages if m['role']=='tool']
            self.assertEqual(len(obs),2)
            return {'id':'final','name':'submit_answer','arguments':{'task_contract':state,
                'evidence_review':'Both independent results are recorded.',
                'claims':[{'text':'Both values are available.','evidence':[
                    {'id':o['id'],'extract':'"value": '+str(i+1)} for i,o in enumerate(obs)]}]}}
        resources=[Resource('read','tool','Independent',handler=lambda value:{'value':value},metadata={'parallel_safe':True})]
        s,p,sid=self.scientist(resources,[[call('a','read',{'value':1}),call('b','read',{'value':2})],answer])
        self.assertEqual(s.run(sid,'Review')['status'],'complete')
        self.assertEqual(len(p.messages),2)
        self.assertEqual(s.run(sid)['status'],'complete');self.assertEqual(len(p.messages),2)

    def test_multi_product_intermediate_returns_for_scientist_choice(self):
        used=[]
        resources=[Resource('enumerate','tool','Return choices',handler=lambda:{'products':[{'sequence':'ATG'},{'sequence':'AAA'}]},metadata={'parallel_safe':True}),
            Resource('save','tool','Exact saving',handler=lambda sequence:used.append(sequence),metadata={'chain_safe':True})]
        s,p,sid=self.scientist(resources,[[call('a','enumerate',{}),call('b','save',{'sequence':ref('a','/output/products/0/sequence')})]])
        s.run(sid,'Inspect choices',max_steps=1)
        self.assertEqual(used,[]);self.assertIn('judgment',self.store.events(sid)[-1]['payload']['error'])

    def test_unknown_handlers_keep_main_thread_and_atomic_journal(self):
        owner=threading.get_ident();threads=[]
        def thread_affine():threads.append(threading.get_ident());return {'owner':owner}
        s,p,sid=self.scientist([Resource('affine','tool','Thread-affine',handler=thread_affine)],
            [[call('a','affine',{}),call('b','affine',{})]])
        s.run(sid,max_steps=1);self.assertEqual(threads,[owner,owner])
        prior=len(self.store.events(sid))
        with self.assertRaises(ValueError):self.store.append_many(sid,[('round',{}),('action',{'bad':float('nan')})])
        self.assertEqual(len(self.store.events(sid)),prior)

    def test_chat_transport_returns_multiple_normal_calls(self):
        result={'choices':[{'message':{'tool_calls':[{'id':c['id'],'type':'function','function':{'name':c['name'],'arguments':json.dumps(c['arguments'])}}
            for c in [call('a','one',{}),call('b','two',{})]]}}]}
        with patch('labos.provider.urlopen',return_value=io.BytesIO(json.dumps(result).encode())) as request:
            actions=ChatProvider('http://localhost','offline').complete([],[])
        self.assertEqual([a['id'] for a in actions],['a','b'])
        self.assertTrue(json.loads(request.call_args.args[0].data)['parallel_tool_calls'])

    def test_hermes_schema_and_fake_worker_multi_call_response(self):
        tool=function('execute_resource','Direct tools',{'resource_id':{'type':'string','enum':['one','two']},'arguments':{'type':'object'}},['resource_id','arguments'])
        schema=action_schema([tool,ANSWER]);response={'calls':[call('a','one',{}),call('b','two',{})]}
        Draft202012Validator(schema).validate(response)
        with self.assertRaises(ValidationError):Draft202012Validator(schema).validate({'calls':[call(str(i),'one',{}) for i in range(9)]})
        worker=self.root/'worker.py'
        worker.write_text('import sys,json\nfor line in sys.stdin:\n r=json.loads(line)\n print(json.dumps({"_request_id":r["_request_id"],"response":'+repr(json.dumps(response))+',"provider":"openai-codex","model":r["model"],"agent_loop_enabled":False,"tools_enabled":False,"logical_calls":1}),flush=True)\n')
        import sys
        cli=self.root/'hermes';cli.write_text('#!'+str(Path(sys.executable).resolve())+'\n');cli.chmod(0o700)
        provider=HermesCliAgentProvider(cli,worker,timeout=2);self.addCleanup(provider.close)
        actual=provider.complete([{'role':'user','content':'Offline fixture'}],[tool])
        self.assertEqual(actual,response['calls'])
