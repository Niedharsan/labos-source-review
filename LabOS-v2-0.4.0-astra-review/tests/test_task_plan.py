from copy import deepcopy
import json
from pathlib import Path
import tempfile
import threading
import unittest
from labos.resources import Catalog,Resource
from labos.runtime import Scientist
from labos.store import Store
from labos.task_plan import latest,revise,unresolved
from labos.toolbox.workspace import Workspace


def step(id,description=None,status='pending',depends=()):
    return {'id':id,'description':description or id,'status':status,'depends_on':list(depends)}
def call(tool,args=None,plan_step=None,**extra):
    c={'tool':tool,'arguments':args or {},**extra}
    if plan_step is not None:c['plan_step']=plan_step
    return c

def contract(status='complete'):
    return {'task_type':'scientist-defined task','goal':'Provide supported report',
        'required_deliverables':[{'description':'Supported report','status':'complete' if status=='complete' else 'pending'}],
        'done_when':['Supported report provided'],'unresolved_blockers':[] if status=='complete' else ['User modality clarification'],
        'status':status}

def answer(messages,status='complete',text='Value is 27.'):
    o=next(json.loads(m['content']) for m in messages if m['role']=='tool' and json.loads(m['content']).get('ok') and json.loads(m['content']).get('action')=='execute_resource')
    return {'answer':text,'evidence_review':'The recorded exact value supports the report.',
        'evidence':[{'id':o['id'],'extract':'"value": 27'}],'task_contract':contract(status)}


class Provider:
    identity={'model':'offline-scientist'}
    def __init__(self,responses):self.responses=iter(responses);self.calls=[]
    def complete(self,messages,tools):
        self.calls.append((messages,tools));r=next(self.responses)
        return r(messages) if callable(r) else deepcopy(r)


class TaskPlanTests(unittest.TestCase):
    def test_ordered_plan_instruction_resolves_upstream_before_dependent_calls(self):
        from labos.runtime import SYSTEM
        self.assertIn('Put architecture-defining or otherwise upstream decisions before downstream\ndesign that depends on them, and resolve each such decision before executing dependent tool calls.', SYSTEM)
        self.assertIn('Independent safe calls run together',SYSTEM)
        self.assertIn('A design step is not complete, and dependent final artifacts should not be produced, until the checks needed to assess that design have been reviewed. Independent checks should be requested together where possible. If validation identifies a problem, revise the affected design and revalidate before proceeding.',SYSTEM)
        self.assertIn('You decide which checks are scientifically relevant.',SYSTEM)

    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name);self.store=Store(self.root/'state.sqlite3');self.addCleanup(self.store.db.close)
        self.executed=[]
        def measure(value=27):self.executed.append(value);return {'value':value}
        self.resource=Resource('measure','tool','Exact measurement',handler=measure)
    def setup_run(self,responses,resources=None):
        p=Provider(responses);s=Scientist(self.store,Catalog(resources or [self.resource]),p)
        return s,p,s.create()
    def observations(self,sid):return [e['payload'] for e in self.store.events(sid) if e['kind']=='observation']

    def test_plan_and_tools_same_model_turn_no_planner(self):
        s,p,sid=self.setup_run([{'plan':[{'id':'inspect','description':'Investigate evidence'}],
            'tool_calls':[call('measure',plan_step='inspect')]}])
        s.run(sid,'Investigate',max_steps=1)
        self.assertEqual(len(p.calls),1);self.assertEqual(self.executed,[27])
        self.assertEqual(latest(self.store.events(sid))['steps'][0]['status'],'pending')
        self.assertNotIn('planner',[t['function']['name'] for t in s._tools()])

    def test_incremental_status_persistence_across_restart(self):
        s,p,sid=self.setup_run([{'plan':[step('first'),step('second',depends=['first'])],'tool_calls':[call('measure')]}])
        s.run(sid,'Investigate',max_steps=1)
        other=Store(self.root/'state.sqlite3');self.addCleanup(other.db.close)
        p2=Provider([{'plan_updates':[{'id':'first','status':'completed'}],'tool_calls':[call('measure',plan_step='second')]}])
        Scientist(other,s.catalog,p2).run(sid,max_steps=1)
        plan=latest(other.events(sid));self.assertEqual(plan['steps'][0]['status'],'completed')
        self.assertEqual(plan['steps'][1]['description'],'second');self.assertEqual(self.executed,[27,27])
        self.assertIn('Current scientist-authored plan',p2.calls[0][0][0]['content'])

    def test_independent_steps_really_execute_in_parallel(self):
        barrier=threading.Barrier(2)
        def read(value):barrier.wait(timeout=2);return {'value':value}
        resource=Resource('measure','tool','Read',handler=read,metadata={'parallel_safe':True})
        s,p,sid=self.setup_run([{'plan':[step('a'),step('b')],
            'tool_calls':[call('measure',{'value':1},'a'),call('measure',{'value':2},'b')]}],[resource])
        s.run(sid,'Read',max_steps=1)
        self.assertTrue(all(o['ok'] for o in self.observations(sid)));self.assertEqual(len(p.calls),1)

    def test_unresolved_dependency_blocks_only_explicit_dependent_call(self):
        for status in ['pending','in_progress','blocked','failed']:
            with self.subTest(status=status):
                s,p,sid=self.setup_run([{'plan':[step('upstream',status=status),step('dependent',depends=['upstream']),step('unrelated')],
                    'tool_calls':[call('measure',{'value':1},'dependent'),call('measure',{'value':2},'unrelated'),call('measure',{'value':3})]}])
                before=len(self.executed);s.run(sid,'Read',max_steps=1)
                self.assertEqual(self.executed[before:],[2,3]);obs=self.observations(sid)
                self.assertEqual([o['ok'] for o in obs],[False,True,True]);self.assertEqual(obs[0]['plan_step'],'dependent')
                self.assertIn('upstream',obs[0]['error'])

    def test_runtime_never_invents_dependencies_or_classifies_tool(self):
        s,p,sid=self.setup_run([{'plan':[step('blocked',status='blocked'),step('free')],
            'tool_calls':[call('measure',{'value':1},'free'),call('measure',{'value':2},'unknown')]}])
        s.run(sid,'Read',max_steps=1);self.assertEqual(self.executed,[1,2])
        self.assertEqual(latest(self.store.events(sid))['steps'][1]['depends_on'],[])
        self.assertEqual(unresolved({'steps':[step('free',depends=['removed'])]},'free'),[])

    def test_completed_or_skipped_dependencies_allow_execution(self):
        for status in ['completed','skipped']:
            with self.subTest(status=status):
                s,p,sid=self.setup_run([{'plan':[step('up',status=status),step('down',depends=['up'])],
                    'tool_calls':[call('measure',plan_step='down')]}]);s.run(sid,'Read',max_steps=1)
                self.assertTrue(self.observations(sid)[0]['ok'])

    def test_reorder_remove_add_and_revise_dependencies_are_scientist_choices(self):
        original={'steps':[step('a'),step('b',depends=['a'])]};saved=deepcopy(original)
        revised=revise(original,updates=[{'id':'a','remove':True},{'id':'b','depends_on':[]},
            {'id':'new','description':'New evidence check','position':0},{'id':'b','status':'skipped'}])
        self.assertEqual(original,saved);self.assertEqual([s['id'] for s in revised['steps']],['new','b'])
        self.assertEqual(revised['steps'][1]['depends_on'],[])
        replacement=revise(revised,plan=[step('b'),step('new')]);self.assertEqual(replacement['steps'][0]['id'],'b')

    def test_contract_completion_independent_of_unfinished_plan(self):
        s,p,sid=self.setup_run([{'plan':[step('not_needed',status='failed'),step('unresolved')],
            'tool_calls':[call('measure')]},answer])
        result=s.run(sid,'Report');self.assertEqual(result['status'],'complete')
        self.assertEqual(latest(self.store.events(sid))['steps'][0]['status'],'failed')
        self.assertEqual(len(p.calls),2)

    def test_exact_output_chaining_still_runs_without_extra_inference(self):
        workspace=Workspace(self.root/'workspace')
        resources=[Resource('export','tool','Exact',handler=lambda:{'content':'>exact\naTG\n'}),
            Resource('save','tool','Save',handler=workspace.write_fasta,metadata={'chain_safe':True})]
        response={'plan':[step('serialize')],'tool_calls':[call('export',plan_step='serialize',id='x'),
            call('save',{'path':'a.fa','content':{'$result':{'call_id':'x','pointer':'/output/content'}}},'serialize')]}
        s,p,sid=self.setup_run([response],resources);s.run(sid,'Save',max_steps=1)
        self.assertEqual((workspace.root/'a.fa').read_bytes(),b'>exact\naTG\n');self.assertEqual(len(p.calls),1)

    def test_simple_tasks_have_no_plan_gate_or_extra_call(self):
        s,p,sid=self.setup_run([{'tool_calls':[call('measure')]},answer]);result=s.run(sid,'Report')
        self.assertEqual(result['status'],'complete');self.assertIsNone(latest(self.store.events(sid)))
        self.assertEqual(len(p.calls),2)

    def test_failed_tool_preserves_evidence_and_does_not_automatically_change_plan(self):
        def fail():raise ValueError('Fixture failure')
        resources=[self.resource,Resource('fail','tool','Fail',handler=fail)]
        s,p,sid=self.setup_run([{'plan':[step('work')],'tool_calls':[call('measure'),call('fail',plan_step='work')]},
            {'plan_updates':[{'id':'work','status':'failed'}],'tool_calls':[call('measure')]}],resources)
        s.run(sid,'Read',max_steps=1);self.assertEqual(latest(self.store.events(sid))['steps'][0]['status'],'pending')
        s.run(sid,max_steps=1);self.assertEqual(latest(self.store.events(sid))['steps'][0]['status'],'failed')
        self.assertEqual([o['ok'] for o in self.observations(sid)],[True,False,True])

    def test_only_latest_plan_shown_and_plan_records_not_scientific_evidence(self):
        s,p,sid=self.setup_run([{'plan':[step('x','Old description')],'tool_calls':[call('measure')]},
            {'plan_updates':[{'id':'x','description':'New description'}],'tool_calls':[call('measure')]}])
        s.run(sid,'Read',max_steps=2);messages=s._messages(self.store.events(sid));history=json.dumps(messages)
        self.assertNotIn('Old description',history);self.assertIn('New description',history)
        with self.assertRaisesRegex(ValueError,'Unknown or unsuccessful'):
            s._review({'evidence_review':'review','claims':[{'text':'fact','evidence':[{'id':'x','extract':'pending'}]}]},self.store.events(sid))

    def test_il6_modality_first_then_ivt_same_plan_same_persistent_scientist(self):
        question='I want IL6 P2A mTurq for zebrafish overexpression. Use restriction cloning.'
        plan=[step('modality','Resolve transient mRNA versus stable/transgenic DNA'),
            step('receiver','Select sources and receiver',depends=['modality']),step('primers','Design primers',depends=['receiver'])]
        def ask(messages):return answer(messages,'blocked','Do you want transient mRNA overexpression or stable/transgenic expression?')
        s,p,sid=self.setup_run([{'plan':plan,'tool_calls':[call('measure',plan_step='modality')]},ask,
            {'plan_updates':[{'id':'modality','status':'completed','description':'Expression modality resolved: IVT'}],
             'tool_calls':[call('measure',plan_step='receiver')]},answer])
        result=s.run(sid,question);self.assertEqual(result['status'],'blocked');self.assertEqual(self.executed,[27])
        plan_before=latest(self.store.events(sid));self.assertEqual(plan_before['steps'][0]['id'],'modality')
        result=s.run(sid,'IVT');self.assertEqual(result['status'],'complete');self.assertEqual(result['session'],sid)
        current=latest(self.store.events(sid));self.assertEqual(current['steps'][0]['status'],'completed')
        self.assertEqual([x['id'] for x in current['steps']],[x['id'] for x in plan])
        self.assertEqual(len(p.calls),4);self.assertIn(question,json.dumps(p.calls[-1][0]))
        self.assertIn('IVT',json.dumps(p.calls[-1][0]))
