import json
import os
import tempfile
import unittest
from pathlib import Path
from labos.toolbox.workspace import Workspace, DockerRunner


class WorkspaceTests(unittest.TestCase):
    def test_paths_cannot_escape_and_writes_do_not_silently_overwrite(self):
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as outside:
            w = Workspace(root)
            for path in ('../outside', '/etc/passwd', 'x/../../outside'):
                with self.assertRaises(ValueError):
                    w.path(path)
            Path(root,'link').symlink_to(outside,target_is_directory=True)
            with self.assertRaises(ValueError):
                w.write('link/file','text')
            w.write('inputs/test.txt','exact text')
            with self.assertRaises(FileExistsError):
                w.write('inputs/test.txt','changed')
            self.assertEqual(w.read('inputs/test.txt')['content'],'exact text')
            with self.assertRaises(ValueError):
                w.read('inputs/test.txt',2)
            self.assertEqual(w.list_files()['files'][0]['path'],'inputs/test.txt')

    def test_docker_command_has_fixed_isolation_flags_and_no_secret_env(self):
        with tempfile.TemporaryDirectory() as root:
            command = DockerRunner(Workspace(root)).command('test','python','print(1)')
            for flag in ('--network=none','--read-only','--cap-drop=ALL','--security-opt=no-new-privileges','--pids-limit=64'):
                self.assertIn(flag,command)
            self.assertNotIn('/var/run/docker.sock',' '.join(command))
            self.assertEqual(command[-2:],['-c','print(1)'])
            self.assertNotIn('LABOS_API_KEY',' '.join(command))


@unittest.skipUnless(os.environ.get('LABOS_TEST_DOCKER')=='1','Set LABOS_TEST_DOCKER=1 for real isolation tests')
class DockerIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.workspace = Workspace(self.tmp.name)
        self.runner = DockerRunner(self.workspace)

    def test_python_library_file_artifact_and_isolation(self):
        code = '''import json,os,socket
from Bio.Seq import Seq
import primer3,pydna
from pathlib import Path
Path("analysis.txt").write_text(str(Seq("ATGAAATAA").translate()))
try:
 socket.create_connection(("1.1.1.1",443),timeout=1)
 network=True
except OSError:
 network=False
try:
 Path("/etc/forbidden-write").write_text("x")
 root_writable=True
except OSError:
 root_writable=False
print(json.dumps({"network":network,"root_writable":root_writable,"uid":os.getuid(),"secret":os.getenv("LABOS_SECRET_FOR_TEST")}))
'''
        os.environ['LABOS_SECRET_FOR_TEST'] = 'synthetic-test-value'
        self.addCleanup(os.environ.pop,'LABOS_SECRET_FOR_TEST',None)
        result = self.runner.run('python',code,30,10000)
        self.assertEqual(result['exit_code'],0,result)
        data = json.loads(result['stdout'])
        self.assertFalse(data['network'])
        self.assertFalse(data['root_writable'])
        self.assertNotEqual(data['uid'],0)
        self.assertIsNone(data['secret'])
        self.assertEqual(self.workspace.read('analysis.txt')['content'],'MK*')

    def test_bash_cli_tools_and_persistent_artifacts(self):
        self.workspace.write('input.fa','>s\nACGTACGT\n')
        result = self.runner.run('bash','cat input.fa > copied.fa; command -v mafft; command -v blastn',30,10000)
        self.assertEqual(result['exit_code'],0,result)
        self.assertEqual(self.workspace.read('copied.fa')['content'],'>s\nACGTACGT\n')
        self.assertIn('mafft',result['stdout'])
        self.assertIn('blastn',result['stdout'])

    def test_timeout_and_output_budget_return_factual_failures(self):
        result = self.runner.run('python','import time; time.sleep(20)',2,10000)
        self.assertEqual(result['termination'],'timeout')
        result = self.runner.run('python','print("x"*50000)',30,1000)
        self.assertEqual(result['termination'],'output_budget')
        self.assertTrue(result['output_truncated'])
        self.assertLessEqual(len(result['stdout'].encode())+len(result['stderr'].encode()),1000)
