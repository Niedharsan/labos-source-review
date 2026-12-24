from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest
from labos.benchmark.suite import make_suite,load_suite,digest,DIMENSIONS
from labos.benchmark.evaluate import artifacts,measure,comparison,validate_reviews
from labos.benchmark.runner import run_case,import_external,MeasuredProvider
from test_runtime import Provider


class BenchmarkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.suite=make_suite()
        cls.lookup={c['id']:c for c in cls.suite['cases']}

    def test_suite_covers_all_36_methods_twice_and_named_edges(self):
        self.assertEqual(len(self.suite['cases']),84)
        methods=[c for c in self.suite['cases'] if c['category']=='knowledge-reasoning']
        self.assertEqual(len(methods),72)
        self.assertEqual(len({c['method_ids'][0] for c in methods}),36)
        for mid in {c['method_ids'][0] for c in methods}:
            self.assertEqual({c['difficulty'] for c in methods if c['method_ids'][0]==mid},{'normal','difficult'})
        self.assertIn('regression.coro1a-tol2-revision',self.lookup)
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp,'suite.json');path.write_text(json.dumps(self.suite))
            self.assertEqual(load_suite(path),self.suite)
            changed=json.loads(path.read_text());changed['cases'][0]['inputs']['problem']='changed'
            path.write_text(json.dumps(changed))
            with self.assertRaisesRegex(ValueError,'hash'):
                load_suite(path)

    def test_artifact_scores_require_exact_sequence_and_safe_path(self):
        case=self.lookup['edge.overlap-27']
        with tempfile.TemporaryDirectory() as tmp:
            self.assertFalse(artifacts(case,tmp)[0]['passed'])
            path=Path(tmp,'result.fasta');path.write_text('>result\n'+case['oracle']['checks'][0]['expected']+'\n')
            self.assertTrue(artifacts(case,tmp)[0]['passed'])
            path.write_text(path.read_text().replace('GGGG','GGGA'))
            self.assertFalse(artifacts(case,tmp)[0]['passed'])
            bad={'oracle':{'checks':[{'kind':'fasta_sequence','path':'../escape','expected':'A'}]}}
            with self.assertRaises(ValueError):
                artifacts(bad,tmp)

    def test_unknown_token_usage_is_null_not_zero(self):
        metrics=measure([], [{'message_characters':10,'tool_schema_characters':5,'seconds':0.1,'usage':None}])
        self.assertIsNone(metrics['prompt_tokens'])
        self.assertFalse(metrics['token_usage_complete'])
        self.assertEqual(metrics['maximum_context_characters'],10)
        measured=MeasuredProvider(Provider([('retrieve_resources',{'query':'sequence'})]))
        measured.complete([{'role':'user','content':'x'}],[])
        self.assertEqual(len(measured.requests),1)
        self.assertIsNone(measured.requests[0]['usage'])

    def test_failed_provider_call_is_recorded(self):
        class Failed:
            identity={'model':'fixture'}
            def complete(self,messages,tools):
                raise TimeoutError('fixture timeout')
        provider=MeasuredProvider(Failed())
        with self.assertRaises(TimeoutError):
            provider.complete([],[])
        self.assertIn('TimeoutError',provider.requests[0]['error'])

    def test_missing_systems_and_fixture_runs_never_prove_improvement(self):
        case=self.lookup['edge.overlap-27']
        run={'run_id':'fixture','system':'labos-v2','run_type':'scripted-fixture','case_id':case['id'],'case_sha256':case['case_sha256'],'trace_sha256':'a'}
        report=comparison(self.suite,[run])
        self.assertEqual(report['matched_three_system_cases'],0)
        self.assertFalse(report['retirement_ready'])
        self.assertEqual(report['historical_and_fixture_runs_excluded_from_live_comparison'],['fixture'])
        self.assertEqual(report['cells'][72]['systems']['old-labos']['status'],'not_run')
        bad={**run,'case_sha256':'wrong'}
        with self.assertRaises(ValueError):
            comparison(self.suite,[bad])

    def test_selected_comparison_excludes_biomni_without_claiming_retirement(self):
        case=self.lookup['edge.overlap-27']
        runs=[{'run_id':system,'system':system,'run_type':'live','case_id':case['id'],
               'case_sha256':case['case_sha256'],'trace_sha256':'a'} for system in ('labos-v2','old-labos')]
        report=comparison(self.suite,runs,systems=('labos-v2','old-labos'))
        self.assertEqual(report['matched_selected_system_cases'],1)
        self.assertIsNone(report['matched_three_system_cases'])
        self.assertNotIn('biomni',report['cells'][72]['systems'])
        self.assertFalse(report['retirement_ready'])
        with self.assertRaises(ValueError):
            comparison(self.suite,runs,systems=('labos-v2','labos-v2'))

    def test_expert_scores_are_attributed_and_bound_to_trace(self):
        run={'run_id':'a','trace_sha256':'hash'}
        row={'run_id':'a','trace_sha256':'hash','dimension':DIMENSIONS[0],'score':2,'reviewer':'reviewer','rationale':'Reviewed actual evidence'}
        self.assertEqual(validate_reviews([row],[run]),[row])
        for bad in ({**row,'trace_sha256':'changed'},{**row,'score':True},{**row,'reviewer':''},{**row,'score':None}):
            with self.assertRaises(ValueError):
                validate_reviews([bad],[run])

    def test_external_runs_require_exact_inputs_and_actual_trace(self):
        case=self.lookup['edge.overlap-27']
        with tempfile.TemporaryDirectory() as tmp:
            trace=Path(tmp,'trace.json');trace.write_text('{"events":["actual external transcript supplied by operator"]}')
            result=Path(tmp,'external.json');result.write_text(json.dumps({'case_id':case['id'],'case_sha256':'wrong','run_type':'live','status':'complete'}))
            with self.assertRaises(ValueError):
                import_external(case,'biomni',trace,result,{'model':'external'},{'steps':12},tmp)
            result.write_text(json.dumps({'case_id':case['id'],'case_sha256':case['case_sha256'],'run_type':'live','status':'complete'}))
            row=import_external(case,'biomni',trace,result,{'model':'external'},{'steps':12},tmp)
            self.assertEqual(row['trace_sha256'],sha256(trace.read_bytes()).hexdigest())

    def test_real_scientist_loop_preserves_27bp_overlap_and_oracle_is_hidden(self):
        case=self.lookup['edge.overlap-27']
        expected=case['oracle']['checks'][0]['expected']
        def answer(messages):
            observations=[json.loads(m['content']) for m in messages if m['role']=='tool']
            evidence=next(o for o in observations if o['action']=='execute_resource' and o.get('ok'))
            return 'submit_answer',{'task_contract':{'task_type':'test observation','goal':'Report the requested supported observation','required_deliverables':[{'description':'Evidence-backed observation','status':'complete'}],'done_when':['The requested observation is reported with evidence'],'unresolved_blockers':[],'status':'complete'},'evidence_review':'Recorded exact assembly and file output.',
                'claims':[{'text':'The exact supplied fragments yield the saved molecule.','evidence':[{'id':evidence['id'],'extract':expected}]}]}
        p=Provider([('execute_resource',{'resource_id':'overlap_assembly','arguments':{**case['inputs']}}),
                    ('execute_resource',{'resource_id':'workspace_write','arguments':{'path':'result.fasta','content':'>result\n'+expected+'\n','overwrite':False}}),answer])
        with tempfile.TemporaryDirectory() as tmp:
            result=run_case(case,tmp,p,max_steps=6,run_type='scripted-fixture')
            self.assertEqual(result['status'],'complete')
            self.assertTrue(result['artifact_checks'][0]['passed'])
            self.assertEqual(result['metrics']['tool_calls'],2)
            self.assertIsNone(result['scientific_scores'])
            first_context=json.dumps(p.calls[0][0])
            self.assertNotIn('oracle',first_context)
            self.assertNotIn(expected,first_context)

    def test_operator_interruption_saves_case_without_replaying_inference(self):
        class Interrupted:
            identity={'model':'offline-interruption-fixture'}
            calls=0
            closed=False
            def complete(self,messages,tools):
                self.calls+=1
                raise KeyboardInterrupt()
            def close(self):
                self.closed=True
        p=Interrupted()
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(KeyboardInterrupt):
                run_case(self.lookup['edge.overlap-27'],tmp,p,run_type='scripted-fixture')
            result=json.loads(next(Path(tmp).glob('*/result.json')).read_text())
            self.assertEqual(result['status'],'paused')
            self.assertEqual(result['metrics']['inference_calls'],1)
            self.assertTrue(next(Path(tmp).glob('*/trace.json')).is_file())
        self.assertEqual(p.calls,1)
        self.assertTrue(p.closed)

    def test_tol2_wrong_hypothesis_can_be_revised_in_same_scientist_context(self):
        case=self.lookup['regression.coro1a-tol2-revision']
        seq=case['inputs']['sequence']
        refs=case['followups'][0]['inputs']
        expected=case['oracle']['checks'][0]['expected']
        def initial(messages):
            evidence=json.loads(messages[-1]['content'])
            return 'submit_answer',{'task_contract':{'task_type':'test observation','goal':'Report the requested supported observation','required_deliverables':[{'description':'Evidence-backed observation','status':'complete'}],'done_when':['The requested observation is reported with evidence'],'unresolved_blockers':[],'status':'complete'},'evidence_review':'Fixture deliberately models an incorrect initial annotation-based interpretation.',
                'claims':[{'text':'Initial hypothesis: the numeric interval encloses the backbone.',
                           'evidence':[{'id':evidence['id'],'extract':'1200'}]}]}
        def revised(messages):
            evidence=[json.loads(m['content']) for m in messages if m['role']=='tool']
            hits=[o for o in evidence if o.get('ok') and o.get('action')=='execute_resource' and o['result']['resource_id']=='find_motif']
            self.assertEqual(len(hits),2)
            self.assertTrue(all(o['result']['output']['definite_hits'][0]['orientation']=='-' for o in hits))
            self.assertIn('Initial hypothesis',json.dumps(messages))
            return 'submit_answer',{'task_contract':{'task_type':'test observation','goal':'Report the requested supported observation','required_deliverables':[{'description':'Evidence-backed observation','status':'complete'}],'done_when':['The requested observation is reported with evidence'],'unresolved_blockers':[],'status':'complete'},'evidence_review':'Revise the initial numeric-interval hypothesis using both actual reverse-oriented arm matches. This is synthetic, not proof of authentic Tol2 function.',
                'claims':[{'text':'Both matched arms are reverse-oriented; the active coordinate arc wraps the origin and excludes the numeric backbone interval.',
                           'evidence':[{'id':o['id'],'extract':'"orientation": "-"'} for o in hits]}]}
        steps=[('execute_resource',{'resource_id':'analyze_sequence','arguments':{'sequence':seq,'topology':'circular'}}),initial]
        for arm in ('left','right'):
            steps.append(('execute_resource',{'resource_id':'find_motif','arguments':{'sequence':seq,'motif':refs['canonical_'+arm+'_arm'],'topology':'circular','both_strands':True}}))
        steps.extend([('execute_resource',{'resource_id':'extract_sequence','arguments':{'sequence':seq,'start':740,'end':1400,'topology':'circular','strand':'+'}}),
                        ('execute_resource',{'resource_id':'workspace_write','arguments':{'path':'result.fasta','content':'>synthetic_arc\n'+expected+'\n','overwrite':False}}),revised])
        provider=Provider(steps)
        with tempfile.TemporaryDirectory() as tmp:
            result=run_case(case,tmp,provider,max_steps=10,run_type='scripted-fixture')
            self.assertEqual(result['phases'],['complete','complete'])
            self.assertTrue(result['artifact_checks'][0]['passed'])
            trace=json.loads(Path(tmp,result['run_id'],'trace.json').read_text())
            self.assertEqual(len({trace['session']}),1)
            self.assertEqual(result['run_type'],'scripted-fixture')
            self.assertIsNone(result['scientific_scores'])
