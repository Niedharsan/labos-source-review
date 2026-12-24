from copy import deepcopy
import json
from pathlib import Path
import tempfile
import threading
import unittest
from jsonschema import Draft202012Validator,ValidationError
from labos.hermes_provider import action_schema
from labos.resources import Catalog,Resource
from labos.runtime import Scientist
from labos.store import Store
from labos.toolbox.workspace import Workspace


def contract(status='in_progress',pending=True,blockers=()):
    return {'task_type':'scientist-defined review','goal':'Report exact measured value',
        'required_deliverables':[{'description':'Evidence-backed report','status':'pending' if pending else 'complete'}],
        'done_when':['Evidence-backed report provided'],'unresolved_blockers':list(blockers),'status':status}


def tool(name,args,**state):return {'tool_calls':[{'tool':name,'arguments':args}],**state}


class Provider:
    identity={'model':'offline-scientist'}
    def __init__(self,responses):self.responses=iter(responses);self.calls=[]
    def complete(self,messages,tools):
        self.calls.append((messages,tools));response=next(self.responses)
        return response(messages) if callable(response) else deepcopy(response)


def answer(messages,state=None):
    ob=next(json.loads(m['content']) for m in messages if m['role']=='tool' and json.loads(m['content']).get('ok'))
    response={'answer':'Value is 27.','evidence_review':'The exact successful measurement supports this finding.',
        'evidence':[{'id':ob['id'],'extract':'"value": 27'}]}
    if state is not None:response['task_contract']=state
    return response


class CompactResponseTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);self.store=Store(self.root/'state.sqlite3');self.addCleanup(self.store.db.close)
        self.received=[]
        def measure(value):self.received.append(value);return {'value':value}
        self.resource=Resource('measure','tool','Measure exactly',source='fixture:measure',handler=measure,
            parameters={'type':'object','properties':{'value':{'type':'integer'}},'required':['value'],'additionalProperties':False})

    def setup_run(self,responses,resources=None):
        p=Provider(responses);s=Scientist(self.store,Catalog(resources or [self.resource]),p)
        return s,p,s.create()

    def test_minimal_schema_no_wrapper_ids_contract_or_review_required_each_turn(self):
        s,p,sid=self.setup_run([]);validator=Draft202012Validator(action_schema(s._tools()))
        validator.validate(tool('measure',{'value':27}));validator.validate({'answer':'Value is 27.'})
        for bad in [tool('unknown',{}),{'calls':[]},{'tool_calls':[]},{'answer':'x','tool_calls':[]},
                    {'tool_calls':[{'tool':'measure','arguments':{}}]*9}]:
            with self.assertRaises(ValidationError):validator.validate(bad)
        names=[t['function']['name'] for t in s._tools()]
        self.assertIn('measure',names);self.assertNotIn('execute_resource',names)
        self.assertNotIn('parallel_tool_batch',names)
        self.assertNotIn('task_contract',s._tools()[-1]['function']['parameters']['properties'])
        legacy={'calls':[{'id':'label','name':'execute_resource','arguments':{'resource_id':'measure','arguments':{'value':27}}}]}
        self.assertLess(len(json.dumps(tool('measure',{'value':27}))),len(json.dumps(legacy)))

    def test_single_scientist_compact_round_to_complete_with_original_evidence_validation(self):
        s,p,sid=self.setup_run([tool('measure',{'value':27}),lambda m:answer(m,contract('complete',False))])
        result=s.run(sid,'Report value')
        self.assertEqual(result['status'],'complete');self.assertEqual(result['answer']['text'],'Value is 27.')
        self.assertEqual(self.received,[27]);self.assertEqual(len(p.calls),2)
        ob=[e['payload'] for e in self.store.events(sid) if e['kind']=='observation'][0]
        self.assertEqual(ob['result']['source'],'fixture:measure')
        self.assertEqual(p.calls[1][0][2]['tool_calls'][0]['function']['name'],'measure')
        self.assertEqual(s.run(sid)['status'],'complete');self.assertEqual(len(p.calls),2)

    def test_parallel_calls_without_model_ids_preserve_separate_observations(self):
        barrier=threading.Barrier(2)
        def read(value):barrier.wait(timeout=2);return {'value':value}
        resource=Resource('measure','tool','Read',handler=read,metadata={'parallel_safe':True})
        response={'tool_calls':[{'tool':'measure','arguments':{'value':i}} for i in [27,28]]}
        s,p,sid=self.setup_run([response],[resource]);s.run(sid,'Read both',max_steps=1)
        obs=[e['payload'] for e in self.store.events(sid) if e['kind']=='observation']
        self.assertEqual([o['result']['output']['value'] for o in obs],[27,28])
        self.assertEqual(len({o['call_id'] for o in obs}),2);self.assertEqual(len(p.calls),1)

    def test_exact_chaining_with_optional_labels_or_generated_ordinal(self):
        workspace=Workspace(self.root/'workspace')
        resources=[Resource('export','tool','Exact',handler=lambda:{'content':'>exact\naTG\n'}),
            Resource('write_fasta','tool','Save',handler=workspace.write_fasta,metadata={'chain_safe':True})]
        response={'tool_calls':[{'tool':'export','arguments':{}},
            {'tool':'write_fasta','arguments':{'path':'test.fa','content':{'$result':{'call_id':'1','pointer':'/output/content'}}}}]}
        s,p,sid=self.setup_run([response],resources);s.run(sid,'Save',max_steps=1)
        self.assertEqual((workspace.root/'test.fa').read_bytes(),b'>exact\naTG\n')
        self.assertTrue(all(e['payload']['ok'] for e in self.store.events(sid) if e['kind']=='observation'))

    def test_contract_and_review_saved_across_restart_no_repeated_serialization(self):
        s,p,sid=self.setup_run([tool('measure',{'value':27},task_contract=contract()),lambda m:answer(m,contract('blocked',True,['Clarification']))])
        self.assertEqual(s.run(sid,'Report',max_steps=2)['status'],'blocked')
        # Fixture scientist explicitly resumes work; retain the same reviewed answer scope.
        self.store.append(sid,'task_contract',contract())
        p2=Provider([tool('measure',{'value':27},task_contract=contract('complete',False)),{'answer':'Value is 27.','task_contract':contract('complete',False)}])
        store=Store(self.root/'state.sqlite3');self.addCleanup(store.db.close)
        result=Scientist(store,s.catalog,p2).run(sid)
        self.assertEqual(result['status'],'complete');self.assertEqual(len(p2.calls),2)
        self.assertEqual(result['answer']['claims'][0]['text'],'Value is 27.')
        for messages,tools in p2.calls:
            for m in messages:
                if m['role']=='assistant':
                    for c in m['tool_calls']:self.assertNotIn('task_contract',json.loads(c['function']['arguments']))
        self.assertIn('Current scientist-authored task contract',p2.calls[0][0][0]['content'])
        for m in p2.calls[0][0]:
            if m['role']=='tool':
                ob=json.loads(m['content'])
                if ob.get('action')=='submit_answer':self.assertNotIn('task_contract',ob['result'])

    def test_bare_answer_cannot_invent_contract_evidence_or_bypass_pending_deliverable(self):
        cases=[([tool('measure',{'value':27}),{'answer':'Value is 27.'}], 'requires'),
            ([tool('measure',{'value':27},task_contract=contract('complete',True)),{'answer':'Value is 27.'}], 'requires'),
            ([tool('measure',{'value':27}),lambda m:answer(m,contract('complete',True))], 'conflicts')]
        for responses,error in cases:
            with self.subTest(error=error):
                s,p,sid=self.setup_run(responses);self.assertEqual(s.run(sid,'Report',max_steps=2)['status'],'paused')
                self.assertFalse(self.store.events(sid)[-1]['payload']['ok'])
                self.assertIn(error,self.store.events(sid)[-1]['payload']['error'])

    def test_new_user_message_or_changed_text_cannot_reuse_old_review(self):
        s,p,sid=self.setup_run([tool('measure',{'value':27}),lambda m:answer(m,contract('complete',False))])
        s.run(sid,'Report')
        p2=Provider([{'answer':'Value is 27.'}]);s2=Scientist(self.store,s.catalog,p2)
        self.assertEqual(s2.run(sid,'A new question',max_steps=1)['status'],'paused')
        self.assertFalse(self.store.events(sid)[-1]['payload']['ok'])
        events=self.store.events(sid)
        # Remove new-user events only from the read-only fixture input to check changed-text rejection.
        first=events[:next(i for i,e in enumerate(events) if e['kind']=='user' and e['payload']['text']=='A new question')]
        with self.assertRaisesRegex(ValueError,'Changed answer'):
            s._compact({'answer':'Unverified new fact'},first)

    def test_final_answer_requires_same_response_terminal_contract(self):
        for state in [None, contract()]:
            with self.subTest(state=state):
                s,p,sid=self.setup_run([tool('measure',{'value':27},task_contract=contract()),
                    lambda m:answer(m,state)])
                self.assertEqual(s.run(sid,'Report',max_steps=2)['status'],'paused')
                last=self.store.events(sid)[-1]['payload']
                self.assertFalse(last['ok'])
                self.assertIn('requires',last['error'])
                from labos.task_contract import latest
                self.assertEqual(latest(self.store.events(sid))['status'],'in_progress')
        for status in ['complete','blocked']:
            s,p,sid=self.setup_run([tool('measure',{'value':27}),
                lambda m:answer(m,contract(status,status=='blocked', ['Missing fact'] if status=='blocked' else []))])
            self.assertEqual(s.run(sid,'Report')['status'],status)
            self.assertEqual(len(p.calls),2)

    def test_native_direct_function_calls_use_same_executor(self):
        s,p,sid=self.setup_run([[{'id':'a','name':'measure','arguments':{'value':27}},
                                {'id':'b','name':'measure','arguments':{'value':28}}]])
        s.run(sid,'Read',max_steps=1);self.assertEqual(self.received,[27,28])
        self.assertTrue(all(e['payload']['ok'] for e in self.store.events(sid) if e['kind']=='observation'))
