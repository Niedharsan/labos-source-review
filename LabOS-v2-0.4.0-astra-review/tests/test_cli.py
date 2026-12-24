import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer


class CLIIntegrationTests(unittest.TestCase):
    def test_installed_cli_imports_executes_and_resumes_same_session(self):
        calls = []
        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                calls.append(payload)
                count = len(calls)
                if count == 1:
                    name,args = 'execute_resource', {'resource_id':'parse_sequence_file','arguments':{'path':'inputs/fixture.fa','format':'fasta'}}
                else:
                    observation = json.loads(payload['messages'][-1]['content'])
                    name,args = 'submit_answer', {'task_contract':{'task_type':'test observation','goal':'Report the requested supported observation','required_deliverables':[{'description':'Evidence-backed observation','status':'complete'}],'done_when':['The requested observation is reported with evidence'],'unresolved_blockers':[],'status':'complete'},'evidence_review':'The parsed input file reports four bases.',
                        'claims':[{'text':'The input sequence contains four bases.','evidence':[{'id':observation['id'],'extract':'"length_bp": 4'}]}]}
                result = {'choices':[{'message':{'tool_calls':[{'id':f'call-{count}','type':'function',
                    'function':{'name':name,'arguments':json.dumps(args)}}]}}]}
                self.send_response(200)
                self.send_header('Content-Type','application/json')
                self.end_headers()
                self.wfile.write(json.dumps(result).encode())
            def log_message(self,*args):
                pass
        server = HTTPServer(('127.0.0.1',0),Handler)
        worker = threading.Thread(target=server.serve_forever,daemon=True)
        worker.start()
        try:
            with tempfile.TemporaryDirectory() as root:
                root = Path(root)
                source = root/'fixture.fa'
                source.write_text('>fixture\nACGT\n')
                env = {**os.environ,'LABOS_BASE_URL':f'http://127.0.0.1:{server.server_port}/v1','LABOS_MODEL':'scripted-test'}
                command = [sys.executable,'-m','labos.cli','--db',str(root/'state.sqlite3'),
                           '--workspace-root',str(root/'workspace'),'--toolbox']
                run = subprocess.run(command+['--import-file',str(source),'--message','Inspect the uploaded sequence.'],
                                     capture_output=True,text=True,env=env,timeout=30)
                self.assertEqual(run.returncode,0,run.stderr)
                sid = re.search(r'Scientist session: (\S+)',run.stdout).group(1)
                result = json.loads(run.stdout.split('\n',1)[1])
                self.assertEqual(result['status'],'complete')
                self.assertEqual(source.read_text(),'>fixture\nACGT\n')
                self.assertEqual((root/'workspace'/sid/'inputs/fixture.fa').read_text(),source.read_text())
                self.assertIn('workspace_read',[t['function']['name'] for t in calls[0]['tools']])
                self.assertNotIn('execute_resource',[t['function']['name'] for t in calls[0]['tools']])
                self.assertIn('Operator imported',json.dumps(calls[0]['messages']))
                resumed = subprocess.run(command+['--session',sid],capture_output=True,text=True,env=env,timeout=30)
                self.assertEqual(resumed.returncode,0,resumed.stderr)
                self.assertEqual(json.loads(resumed.stdout.split('\n',1)[1])['session'],sid)
                self.assertEqual(len(calls),2)
        finally:
            server.shutdown()
            server.server_close()
            worker.join()
