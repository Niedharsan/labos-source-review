import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from jsonschema import ValidationError
from labos.hermes_provider import HermesCliAgentProvider,action_schema,hermes_python
from labos.provider import provider_from_env
from labos.runtime import ANSWER,Scientist
from labos.resources import Catalog,Resource
from labos.store import Store


from labos.runtime import function
DIRECT=function('execute_resource','Direct test tool',{'resource_id':{'type':'string','enum':['measure']},'arguments':{'type':'object'}},['resource_id','arguments'])

WORKER=r'''
import json,os,sys
print('fixture startup diagnostic',flush=True)
for line in sys.stdin:
 request=json.loads(line)
 with open(os.environ['FIXTURE_REQUESTS'],'a') as f:f.write(json.dumps(request)+'\n')
 conversation=json.loads(request['prompt'])['conversation']
 tools=json.loads(request['prompt'])['available_actions']
 if conversation[-1]['role']=='user':
  action={'name':'execute_resource','arguments':{'resource_id':'measure','arguments':{'value':27}}}
 else:
  evidence=json.loads(conversation[-1]['content'])
  action={'name':'submit_answer','arguments':{'task_contract':{'task_type':'test observation','goal':'Report the requested supported observation','required_deliverables':[{'description':'Evidence-backed observation','status':'complete'}],'done_when':['The requested observation is reported with evidence'],'unresolved_blockers':[],'status':'complete'},'evidence_review':'Recorded exact measurement.','claims':[{'text':'Measured value is 27.','evidence':[{'id':evidence['id'],'extract':'"value": 27'}]}]}}
 compact=any('answer' in t['function']['parameters'].get('properties',{}) for t in tools)
 if compact:
  if action['name']=='execute_resource':
   action={'tool_calls':[{'tool':action['arguments']['resource_id'],'arguments':action['arguments']['arguments']}]}
  else:
   a=action['arguments'];action={'answer':a['claims'][0]['text'],'evidence':a['claims'][0]['evidence'],'evidence_review':a['evidence_review'],'task_contract':a['task_contract']}
 mode=os.environ.get('FIXTURE_MODE','normal')
 if mode=='invalid':action={'name':'unavailable','arguments':{}}
 envelope={'_request_id':request['_request_id'],'response':json.dumps(action),'provider':'openai-codex','model':request['model'],'agent_loop_enabled':False,'tools_enabled':False,'logical_calls':1,'usage':{'input_tokens':10,'output_tokens':2,'total_tokens':12}}
 if mode=='different-model':envelope['model']='other-model'
 if mode=='different-provider':envelope['provider']='nous'
 if mode=='agent-loop':envelope['agent_loop_enabled']=True
 if mode=='exit':sys.exit(1)
 if mode=='malformed':envelope['response']='not json'
 print(json.dumps({'_request_id':-100}),flush=True)
 print(json.dumps(envelope),flush=True)
'''


class HermesProviderTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.worker=self.root/'hermes_single_call_bridge.py'
        self.worker.write_text(WORKER)
        self.cli=self.root/'hermes'
        self.script_python=str(Path(sys.executable).resolve())
        self.cli.write_text('#!'+self.script_python+'\n')
        self.cli.chmod(0o700)
        self.requests=self.root/'requests.jsonl'
        self.env=patch.dict(os.environ,{'FIXTURE_REQUESTS':str(self.requests)})
        self.env.start()
        self.addCleanup(self.env.stop)

    def provider(self):
        p=HermesCliAgentProvider(self.cli,self.worker,timeout=2)
        self.addCleanup(p.close)
        return p

    def recorded(self):
        return [json.loads(line) for line in self.requests.read_text().splitlines()]

    def test_original_json_lines_protocol_full_history_and_process_reuse(self):
        p=self.provider()
        messages=[{'role':'system','content':'Scientist owns decisions.'},{'role':'user','content':'Input objective.'}]
        original=json.loads(json.dumps(messages))
        self.assertEqual(p.complete(messages,[DIRECT,ANSWER])['name'],'execute_resource')
        pid=p._process.pid
        self.assertEqual(p.complete(messages,[DIRECT,ANSWER])['name'],'execute_resource')
        rows=self.recorded()
        self.assertEqual(len(rows),2)
        self.assertEqual(p._process.pid,pid)
        self.assertEqual(rows[0]['provider'],'openai-codex')
        self.assertEqual(rows[0]['model'],'gpt-6.3-astra')
        self.assertEqual(rows[0]['system'],messages[0]['content'])
        self.assertEqual(json.loads(rows[0]['prompt'])['conversation'],messages[1:])
        self.assertEqual(messages,original)
        self.assertEqual(p.last_usage['prompt_tokens'],10)
        process=p._process;p.close()
        self.assertIsNotNone(process.poll())

    def test_same_scientist_executes_directly_and_reviews_through_bridge(self):
        p=self.provider()
        store=Store(self.root/'state.sqlite3')
        self.addCleanup(store.db.close)
        received=[]
        def measure(value):
            received.append(value)
            return {'value':value}
        scientist=Scientist(store,Catalog([Resource('measure','tool','measure',handler=measure)]),p)
        sid=scientist.create()
        self.assertEqual(scientist.run(sid,'Measure exact value')['status'],'complete')
        self.assertEqual(received,[27])
        rows=self.recorded()
        self.assertEqual(len(rows),2)
        self.assertEqual(len(json.loads(rows[0]['prompt'])['available_actions']),7)
        self.assertEqual(len(json.loads(rows[1]['prompt'])['available_actions']),7)
        self.assertEqual(len(json.loads(rows[1]['prompt'])['conversation']),3)
        self.assertEqual(store.identity(sid)['model'],'gpt-6.3-astra')
        self.assertEqual(scientist.run(sid)['status'],'complete')
        self.assertEqual(len(self.recorded()),2)

    def test_bad_outputs_never_trigger_repair_fallback_or_replay(self):
        for mode in ('invalid','malformed','different-model','different-provider','agent-loop','exit'):
            with self.subTest(mode=mode),patch.dict(os.environ,{'FIXTURE_MODE':mode}):
                before=len(self.recorded()) if self.requests.exists() else 0
                p=self.provider()
                with self.assertRaises((ValueError,RuntimeError,ValidationError)):
                    p.complete([{'role':'user','content':'Objective'}],[DIRECT,ANSWER])
                self.assertEqual(len(self.recorded()),before+1)
                self.assertIsNone(p._process)

    def test_direct_action_schema_rejects_unknown_tool_and_preserves_values(self):
        schema=action_schema([DIRECT,ANSWER])
        from jsonschema import Draft202012Validator
        with self.assertRaises(ValidationError):
            Draft202012Validator(schema).validate({'name':'execute_resource','arguments':{'resource_id':'unknown','arguments':{'value':27}}})
        Draft202012Validator(schema).validate({'name':'execute_resource','arguments':{'resource_id':'measure','arguments':{'value':27}}})
        self.assertNotIn('retrieve_resources',json.dumps(schema))

    def test_pinned_bridge_content_and_model_are_checked_before_inference(self):
        p=self.provider()
        self.worker.write_text(WORKER+'\n# changed\n')
        with self.assertRaisesRegex(ValueError,'changed'):
            p.complete([{'role':'user','content':'Objective'}],[DIRECT,ANSWER])
        self.assertFalse(self.requests.exists())
        with self.assertRaisesRegex(ValueError,'pins'):
            HermesCliAgentProvider(self.cli,self.worker,model='other')

    def test_existing_cli_wrapper_interpreter_resolution(self):
        target=self.root/'real-hermes'
        target.write_text('#!'+self.script_python+'\n')
        target.chmod(0o700)
        self.cli.write_text('#!/bin/sh\nexec "'+str(target)+'" "$@"\n')
        self.assertEqual(hermes_python(self.cli),self.script_python)

    def test_config_selects_proven_bridge_without_starting_process(self):
        config=self.root/'labos.toml'
        config.write_text('[inference]\nprovider="hermes_cli"\nmodel="gpt-6.3-astra"\nhermes_cli_path='+json.dumps(str(self.cli))+'\nbridge_path='+json.dumps(str(self.worker))+'\n')
        with patch.dict(os.environ,{'LABOS_CONFIG':str(config)},clear=True):
            p=provider_from_env()
            self.addCleanup(p.close)
            self.assertIsInstance(p,HermesCliAgentProvider)
            self.assertIsNone(p._process)
            self.assertFalse(self.requests.exists())
