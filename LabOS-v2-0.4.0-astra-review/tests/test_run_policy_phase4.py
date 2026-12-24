from pathlib import Path
import tempfile
import unittest
from labos.run_policy import Limits, accounting, trace
from labos.resources import Resource, Catalog
from labos.runtime import Scientist
from labos.store import Store
from test_core_loop_phase1 import Provider, tool


class Phase4Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.store=Store(Path(self.tmp.name)/'s.sqlite');self.addCleanup(self.store.db.close)
        self.runs=[]
        self.catalog=Catalog([Resource('read','tool','Exact',source='fixture',handler=lambda value:self.runs.append(value) or {'sequence':value},metadata={'pure':True})])

    def test_duplicate_same_round_and_resume_reuse_exact_evidence(self):
        p=Provider([{'tool_calls':[{'tool':'read','arguments':{'value':'ATG'}},{'tool':'read','arguments':{'value':'ATG'}}]}])
        s=Scientist(self.store,self.catalog,p);sid=s.create();s.run(sid,'Inspect',1)
        self.assertEqual(self.runs,['ATG'])
        self.assertEqual(accounting(self.store.events(sid))['reused_tool_calls'],1)
        p2=Provider([tool('read',{'value':'ATG'}),tool('read',{'value':'ATG'})])
        resumed=Scientist(self.store,self.catalog,p2);resumed.run(sid,max_steps=1)
        self.assertEqual(self.runs,['ATG'])
        resumed.run(sid,'Fresh measurement',1);self.assertEqual(self.runs,['ATG','ATG'])

    def test_session_model_limit_survives_restart(self):
        limits=Limits(max_model_calls=1)
        p=Provider([tool('read',{'value':'ATG'})]);s=Scientist(self.store,self.catalog,p,limits)
        sid=s.create();s.run(sid,'Inspect',1)
        p2=Provider([]);r=Scientist(self.store,self.catalog,p2,limits).run(sid)
        self.assertEqual(r['status'],'paused');self.assertEqual(p2.messages,[])
        self.assertIn('model_calls',r['reason'])

    def test_round_tool_budget_prevents_all_side_effects(self):
        p=Provider([{'tool_calls':[{'tool':'read','arguments':{'value':'ATG'}},{'tool':'read','arguments':{'value':'AAA'}}]}])
        s=Scientist(self.store,self.catalog,p,Limits(max_tool_calls=1));r=s.run(s.create(),'Inspect')
        self.assertEqual(r['status'],'paused');self.assertEqual(self.runs,[])

    def test_token_usage_and_model_failure_are_kept_in_trace(self):
        class Meter(Provider):
            def complete(self,m,t):
                result=super().complete(m,t);self.last_usage={'prompt_tokens':8,'completion_tokens':2,'total_tokens':10};return result
        s=Scientist(self.store,self.catalog,Meter([tool('read',{'value':'ATG'})]),Limits(max_total_tokens=10))
        sid=s.create();self.assertEqual(s.run(sid,'Inspect')['status'],'paused');self.assertEqual(self.runs,[])
        t=trace(self.store,sid);self.assertEqual(t['accounting']['total_tokens'],10)
        self.assertTrue(t['accounting']['usage_complete']);self.assertFalse(t['success'])
        self.assertTrue(any(e['kind']=='model_decision' for e in t['events']))
        failing=Scientist(self.store,self.catalog,Provider([]));other=failing.create()
        with self.assertRaises(StopIteration):failing.run(other,'Inspect')
        self.assertTrue(any(e['kind']=='model_failure' for e in trace(self.store,other)['events']))

    def test_optional_compaction_and_exact_rehydration(self):
        p=Provider([tool('read',{'value':'ATG'*1000})]);s=Scientist(self.store,self.catalog,p,compact_context=True)
        sid=s.create();s.run(sid,'Inspect',1);events=self.store.events(sid)
        ob=next(e['payload'] for e in events if e['kind']=='observation')
        compact=s._messages(events)[-1]['content'];self.assertNotIn('ATG'*1000,compact)
        got=s._execute({'name':'read_evidence','arguments':{'evidence_id':ob['id']}},events)
        self.assertEqual(got['original_observation'],ob)
        self.assertEqual(trace(self.store,sid)['state']['tool_results'][ob['id']],ob)
        self.assertIn('ATG'*1000,Scientist(self.store,self.catalog,p)._messages(events)[-1]['content'])

    def test_repair_budget_does_not_change_scientific_status(self):
        patch={'scientist_state':{'repairs':[{'description':'One','evidence_ids':[]},{'description':'Two','evidence_ids':[]}]}}
        s=Scientist(self.store,self.catalog,Provider([patch]),Limits(max_repairs=1))
        sid=s.create();r=s.run(sid,'Inspect');self.assertEqual(r['status'],'paused')
        self.assertEqual(accounting(self.store.events(sid))['repairs'],0)
        self.assertIsNone(r['task_contract'])

    def test_runtime_budget_is_charged_across_tools_and_resume(self):
        from unittest.mock import patch
        clock=[0.0]
        def slow(value):clock[0]=2.0;return {'sequence':value}
        catalog=Catalog([Resource('read','tool','Exact',handler=slow)])
        p=Provider([tool('read',{'value':'ATG'})]);s=Scientist(self.store,catalog,p,Limits(max_runtime_seconds=1))
        sid=s.create()
        with patch('labos.runtime.time.monotonic',side_effect=lambda:clock[0]):
            result=s.run(sid,'Inspect')
        self.assertEqual(result['status'],'paused');self.assertEqual(len(p.messages),1)
        self.assertGreaterEqual(accounting(self.store.events(sid))['runtime_seconds'],2)
        self.assertIn('runtime',result['reason'])

    def test_trace_cli_is_offline(self):
        from unittest.mock import patch
        import io,json
        from contextlib import redirect_stdout
        from labos.cli import main
        sid=self.store.create({'provider':'offline'})
        output=io.StringIO()
        with patch('sys.argv',['labos','--db',str(self.store.path),'--session',sid,'--trace']),patch('labos.cli.provider_from_env',side_effect=AssertionError('No inference')):
            with redirect_stdout(output):main()
        self.assertEqual(json.loads(output.getvalue())['session'],sid)
