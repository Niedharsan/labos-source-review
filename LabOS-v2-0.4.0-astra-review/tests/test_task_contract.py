from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from labos.resources import Catalog, Resource
from labos.runtime import Scientist
from labos.store import Store
from labos.task_contract import latest


class Provider:
    identity={'model':'offline-scientist'}
    def __init__(self,steps):self.steps=iter(steps);self.calls=[]
    def complete(self,messages,tools):
        self.calls.append((messages,tools))
        step=next(self.steps)
        name,args=step(messages) if callable(step) else step
        return {'id':str(len(self.calls)),'name':name,'arguments':args}


def contract(status='in_progress',pending=True,blockers=(),task_type='scientist-defined diagnosis'):
    return {'task_type':task_type,'goal':'Investigate the supplied observation',
        'required_deliverables':[{'description':'Report supported findings and uncertainty',
                                  'status':'pending' if pending else 'complete'}],
        'done_when':['The requested report is supported by evidence'],
        'unresolved_blockers':list(blockers),'status':status}


def answer(state):
    def step(messages):
        observations=[json.loads(m['content']) for m in messages if m['role']=='tool']
        evidence=next(o for o in observations if o['action']=='execute_resource' and o['ok'])
        return 'submit_answer',{'task_contract':deepcopy(state),'evidence_review':'Recorded measurement supports the finding.',
            'claims':[{'text':'Value is 27.','evidence':[{'id':evidence['id'],'extract':'"value": 27'}]}]}
    return step


class TaskContractTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.path=Path(self.temp.name)/'state.sqlite3';self.store=Store(self.path);self.addCleanup(self.store.db.close)
        self.executions=[]
        def measure(value):self.executions.append(value);return {'value':value}
        self.catalog=Catalog([Resource('measure','tool','Measure exact value',handler=measure)])

    def setup_run(self,steps):
        provider=Provider(steps);scientist=Scientist(self.store,self.catalog,provider)
        return scientist,provider,scientist.create()

    def tool(self,state=None):
        args={'resource_id':'measure','arguments':{'value':27}}
        if state is not None:args['task_contract']=state
        return 'execute_resource',args

    def test_inline_persistence_restart_blocked_cache_and_revision(self):
        s,p,sid=self.setup_run([self.tool(contract())])
        paused=s.run(sid,'Investigate',max_steps=1)
        self.assertEqual(paused['status'],'paused');self.assertEqual(paused['task_contract'],contract())
        self.assertEqual(len(p.calls),1)  # no separate planning call
        store=Store(self.path);self.addCleanup(store.db.close)
        blocked=contract('blocked',blockers=['A measurement unavailable to available tools is required'])
        p2=Provider([answer(blocked),answer(contract('complete',pending=False))]);s2=Scientist(store,self.catalog,p2)
        result=s2.run(sid)
        self.assertEqual(result['status'],'blocked')
        self.assertEqual(s2.run(sid)['status'],'blocked');self.assertEqual(len(p2.calls),1)
        self.assertEqual(s2.run(sid,'The missing measurement is now supplied')['status'],'complete')
        self.assertEqual(latest(store.events(sid))['status'],'complete')
        history=json.dumps(p2.calls[-1][0]);self.assertIn('Investigate',history);self.assertIn('missing measurement',history)
        self.assertIn('Current scientist-authored task contract',p2.calls[0][0][0]['content'])
        self.assertEqual(len([e for e in store.events(sid) if e['kind']=='task_contract']),3)

    def test_inconsistent_completion_returns_to_same_scientist(self):
        s,p,sid=self.setup_run([self.tool(),answer(contract('complete')),
            answer(contract('complete',pending=False,blockers=['Unresolved'])),answer(contract('complete',pending=False))])
        self.assertEqual(s.run(sid,'Review')['status'],'complete')
        self.assertEqual(len(p.calls),4);self.assertEqual(self.executions,[27])
        failures=[e for e in self.store.events(sid) if e['kind']=='observation' and not e['payload']['ok']]
        self.assertEqual(len(failures),2)
        self.assertTrue(all('conflicts' in e['payload']['error'] for e in failures))
        self.assertEqual(len([e for e in self.store.events(sid) if e['kind']=='task_contract']),1)

    def test_in_progress_answer_rejected_and_diagnosis_needs_no_build_checklist(self):
        s,p,sid=self.setup_run([self.tool(),answer(contract()),answer(contract('complete',pending=False))])
        result=s.run(sid,'Diagnose only; no construct design')
        self.assertEqual(result['status'],'complete');self.assertEqual(len(p.calls),3)
        self.assertEqual(result['task_contract']['task_type'],'scientist-defined diagnosis')
        self.assertNotIn('primers',json.dumps(result['task_contract']))
        observations=[e['payload'] for e in self.store.events(sid) if e['kind']=='observation']
        self.assertFalse(observations[1]['ok'])
        self.assertIn('in_progress is rejected',observations[1]['error'])

    def test_missing_final_contract_rejected_and_legacy_answer_not_auto_complete(self):
        def old_answer(messages):
            name,args=answer(contract('complete',pending=False))(messages);args.pop('task_contract');return name,args
        s,p,sid=self.setup_run([self.tool(),old_answer])
        self.assertEqual(s.run(sid,'Review',max_steps=2)['status'],'paused')
        self.assertIn('requires',self.store.events(sid)[-1]['payload']['error'])
        # An old evidence-accepted answer does not establish the new task status.
        self.store.append(sid,'observation',{'id':'old','call_id':'old','action':'submit_answer','ok':True,
            'result':{'evidence_review':'old','claims':[]}})
        p2=Provider([answer(contract('complete',pending=False))])
        self.assertEqual(Scientist(self.store,self.catalog,p2).run(sid)['status'],'complete')
        self.assertEqual(len(p2.calls),1)

    def test_invalid_contract_prevents_execution_without_changing_tool_arguments(self):
        bad=contract();bad['unexpected']='not permitted'
        s,p,sid=self.setup_run([self.tool(bad),self.tool(contract())])
        self.assertEqual(s.run(sid,'Inspect',max_steps=2)['status'],'paused')
        self.assertEqual(self.executions,[27])
        observations=[e['payload'] for e in self.store.events(sid) if e['kind']=='observation']
        self.assertFalse(observations[0]['ok']);self.assertTrue(observations[1]['ok'])
        self.assertEqual(observations[1]['result']['arguments'],{'value':27})

    def test_contract_snapshot_not_treated_as_observation_evidence(self):
        s,p,sid=self.setup_run([])
        with self.assertRaisesRegex(ValueError,'Unknown or unsuccessful'):
            s._review({'evidence_review':'review','claims':[{'text':'Claim','evidence':[{'id':'contract','extract':'complete'}]}]},
                [{'kind':'task_contract','payload':contract('complete',pending=False)}])
        for _ in range(2):
            tools=s._tools();params=tools[0]['function']['parameters']
            self.assertEqual(params['required'],['answer'])
            self.assertIn('task_contract',params['properties'])
            self.assertTrue(all('task_contract' not in t['function']['parameters'].get('properties',{}) for t in tools[1:]))
            self.assertNotIn('task_contract',tools[-1]['function']['parameters'].get('required',[]))

    def test_interruption_after_inline_contract_never_replays_tool(self):
        s,p,sid=self.setup_run([self.tool()])
        self.store.append(sid,'action',{'id':'interrupted','name':'execute_resource','arguments':self.tool(contract())[1]})
        self.store.append(sid,'task_contract',contract())
        s.run(sid,max_steps=1)
        self.assertEqual(self.executions,[27])
        self.assertIn('outcome unknown',json.dumps(p.calls[0][0]))
