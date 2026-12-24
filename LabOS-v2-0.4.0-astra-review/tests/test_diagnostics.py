import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import uuid

from labos.diagnostics import Diagnostics, usage_view
from labos.hermes_provider import HermesCliAgentProvider
from labos.resources import Catalog, Resource
from labos.runtime import Scientist
from labos.store import Store
from test_hermes_provider import WORKER


class DiagnosticsTests(unittest.TestCase):
    def test_privacy_duplicates_reuse_and_unknown_usage(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'telemetry.jsonl';d=Diagnostics(path)
            secret='ACGT'*2000
            ob={'id':'evidence-test','result':{'output':{'sequence':secret},'arguments':{'sequence':secret},'resource_id':'sequence_test'}}
            messages=[{'role':'system','content':'instructions'}, {'role':'tool','content':json.dumps(ob),'tool_call_id':'call-test'}]
            req={'model':'fixture','system':'instructions','prompt':json.dumps(messages),'schema':{}}
            original=json.loads(json.dumps(messages))
            d.request(messages,[],req);d.request(messages,[],req);d.response({'prompt_tokens':100,'completion_tokens':5},0.1)
            rows=[json.loads(x) for x in path.read_text().splitlines()]
            self.assertEqual(messages,original)
            self.assertNotIn(secret,path.read_text())
            self.assertTrue(rows[0]['duplicate_string_occurrences'])
            self.assertEqual(rows[1]['carried_evidence_ids'],['evidence-test'])
            self.assertEqual(rows[1]['new_atom_hashes'],[])
            self.assertIsNone(rows[2]['usage']['cached_input_tokens'])
            self.assertEqual(path.stat().st_mode & 0o777,0o600)

    def test_missing_cache_is_not_zero(self):
        self.assertIsNone(usage_view(None)['cache_hit_observed'])
        self.assertFalse(usage_view({'raw':{'cache_read_tokens':0}})['cache_hit_observed'])
        self.assertTrue(usage_view({'input_tokens_details':{'cached_tokens':12}})['cache_hit_observed'])

    def test_disabled_and_io_failure_are_nonfatal(self):
        d=Diagnostics();d.request([],[],{});d.response(None,0);d.tool({},0);d.observation({})
        with tempfile.TemporaryDirectory() as tmp:
            bad=Diagnostics(Path(tmp))  # directory is not a writable JSONL file
            bad.request([],[],{});bad.response(None,0);bad.tool({'id':'c','name':'t'},0)

    def test_actual_hermes_wire_tools_and_outputs_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);worker=root/'worker.py';worker.write_text(WORKER)
            cli=root/'hermes';cli.write_text('#!'+str(Path(sys.executable).resolve())+'\n');cli.chmod(0o700)
            def run(enabled):
                folder=root/str(enabled);folder.mkdir();request_file=folder/'requests.jsonl';log=folder/'diag.jsonl';seen=[]
                with patch.dict(os.environ,{'FIXTURE_REQUESTS':str(request_file),'LABOS_DIAGNOSTICS_FILE':str(log) if enabled else ''}):
                    provider=HermesCliAgentProvider(cli,worker,timeout=2);store=Store(folder/'state.sqlite3')
                    counter=iter(range(1,100))
                    try:
                        with patch('uuid.uuid4',side_effect=lambda:uuid.UUID(int=next(counter))):
                            scientist=Scientist(store,Catalog([Resource('measure','tool','Measure',parameters={'type':'object','properties':{'value':{'type':'integer'}},'required':['value']},handler=lambda value:seen.append(value) or {'value':value})]),provider)
                            sid=scientist.create();answer=scientist.run(sid,'Measure 27.',5);events=store.events(sid)
                        requests=[json.loads(x) for x in request_file.read_text().splitlines()]
                    finally:provider.close();store.db.close()
                return requests,answer,seen,events,log
            off=run(False);on=run(True)
            # Phase 3 opt-in telemetry metadata is intentionally forwarded; science is identical.
            for request in on[0]:
                self.assertTrue(request.pop('cache_observability'))
            self.assertEqual(off[0],on[0])  # complete scientific bridge wire, including schema/history
            self.assertEqual(off[1],on[1]);self.assertEqual(off[2],on[2]);self.assertEqual(on[2],[27])
            scientific=lambda events:[e for e in events if e['kind'] not in ('runtime_charge','model_result')]
            self.assertEqual(scientific(off[3]),scientific(on[3]))
            self.assertFalse(off[4].exists())
            kinds=[json.loads(x)['kind'] for x in on[4].read_text().splitlines()]
            self.assertEqual(kinds.count('model_request'),2);self.assertEqual(kinds.count('model_response'),2)
            self.assertEqual(kinds.count('tool_timing'),2);self.assertEqual(kinds.count('tool_observation'),2)

    def test_parallel_chaining_and_failure_do_not_change(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            def run(enabled):
                store=Store(root/(str(enabled)+'.sqlite3'));received=[]
                class Provider:
                    identity={'provider':'scripted','model':'offline'}
                provider=Provider();provider.diagnostics=Diagnostics(root/'parallel.jsonl' if enabled else None)
                cat=Catalog([
                    Resource('source','tool','Exact sequence',handler=lambda:{'sequence':'ACGT'*1000},metadata={'parallel_safe':True}),
                    Resource('sink','tool','Use exact sequence',handler=lambda sequence:received.append(sequence) or {'length':len(sequence)},metadata={'chain_safe':True,'parallel_safe':True}),
                ])
                scientist=Scientist(store,cat,provider)
                counter=iter(range(1,50))
                try:
                    with patch('uuid.uuid4',side_effect=lambda:uuid.UUID(int=next(counter))):
                        sid=scientist.create();calls=[{'id':'a','name':'execute_resource','arguments':{'resource_id':'source','arguments':{}}},
                          {'id':'b','name':'execute_resource','arguments':{'resource_id':'sink','arguments':{'sequence':{'$result':{'call_id':'a','pointer':'/output/sequence'}}}}},
                          {'id':'c','name':'execute_resource','arguments':{'resource_id':'sink','arguments':{'sequence':{'$result':{'call_id':'missing','pointer':'/output/sequence'}}}}}]
                        scientist._round(sid,calls,[]);events=store.events(sid)
                    return [e for e in events if e['kind']!='runtime_charge'],received
                finally:store.db.close()
            self.assertEqual(run(False),run(True))
            log=[json.loads(x) for x in (root/'parallel.jsonl').read_text().splitlines()]
            self.assertEqual(sum(e['kind']=='tool_observation' for e in log),3)
            self.assertTrue(all(e['submission_to_persistence_seconds'] is not None for e in log if e['kind']=='tool_observation'))

    def test_chat_transport_request_is_unchanged(self):
        from labos.provider import ChatProvider
        import io
        result={'usage':{'prompt_tokens':10,'completion_tokens':2,'total_tokens':12},'choices':[{'message':{'tool_calls':[{'id':'c','function':{'name':'measure','arguments':'{"value":27}'}}]}}]}
        with tempfile.TemporaryDirectory() as tmp:
            observed=[]
            def response(request,**kwargs):observed.append(request.data);return io.StringIO(json.dumps(result))
            def run(enabled):
                with patch.dict(os.environ,{'LABOS_DIAGNOSTICS_FILE':str(Path(tmp)/'chat.jsonl') if enabled else ''}),patch('labos.provider.urlopen',side_effect=response):
                    p=ChatProvider('https://offline.invalid','fixture',api_key='private-key');return p.complete([{'role':'user','content':'private prompt'}],[])
            self.assertEqual(run(False),run(True));self.assertEqual(observed[0],observed[1])
            text=(Path(tmp)/'chat.jsonl').read_text();self.assertNotIn('private prompt',text);self.assertNotIn('private-key',text)
