import json
import tempfile
import unittest
from pathlib import Path
from labos.resources import Catalog
from labos.runtime import Scientist
from labos.store import Store
from labos.toolbox.registry import resources


class ScientificRuntimeIntegrationTests(unittest.TestCase):
    def test_direct_tool_failure_and_explicit_replan_in_same_context(self):
        overlap = 'ACG' * 9
        class ScriptedProvider:
            identity = {'provider':'test-double','model':'one-scientist'}
            def __init__(self):
                self.calls = 0
                self.history = []
            def complete(self, messages, tools):
                self.history.append(messages)
                self.calls += 1
                if self.calls == 1:
                    self.assert_direct_tool_access = 'overlap_assembly' in {t['function']['name'] for t in tools} and 'execute_resource' not in {t['function']['name'] for t in tools}
                    name,args = 'execute_resource', {'resource_id':'overlap_assembly','arguments':{
                        'fragments':['TT'+overlap,overlap[:-1]+'TGG'],'overlaps':[overlap],'circular':False}}
                elif self.calls == 2:
                    observations = [json.loads(m['content']) for m in messages if m['role']=='tool']
                    if observations[-1]['ok'] or 'not resized' not in observations[-1]['error']:
                        raise AssertionError('Must observe actual failure before explicitly revising inputs')
                    name,args = 'execute_resource', {'resource_id':'overlap_assembly','arguments':{
                        'fragments':['TT'+overlap,overlap+'GG'],'overlaps':[overlap],'circular':False}}
                else:
                    observation = json.loads(messages[-1]['content'])
                    name,args = 'submit_answer', {'task_contract':{'task_type':'test observation','goal':'Report the requested supported observation','required_deliverables':[{'description':'Evidence-backed observation','status':'complete'}],'done_when':['The requested observation is reported with evidence'],'unresolved_blockers':[],'status':'complete'},'evidence_review':'The successful exact operation reports the supplied 27-bp junction and resulting 31-bp product.',
                        'claims':[{'text':'The specified fragments produce a 31-bp linear sequence.','evidence':[{'id':observation['id'],'extract':'"length_bp": 31'}]}]}
                return {'id':str(self.calls),'name':name,'arguments':args}
        with tempfile.TemporaryDirectory() as root:
            store = Store(Path(root)/'session.sqlite3')
            self.addCleanup(store.db.close)
            provider = ScriptedProvider()
            scientist = Scientist(store,Catalog(resources(Path(root)/'workspace')),provider)
            sid = scientist.create()
            result = scientist.run(sid,'Use the supplied 27-bp overlap')
            self.assertEqual(result['status'],'complete')
            self.assertTrue(provider.assert_direct_tool_access)
            events = store.events(sid)
            executed = [e['payload']['arguments']['arguments'] for e in events if e['kind']=='action' and e['payload']['name']=='execute_resource']
            self.assertEqual([a['overlaps'] for a in executed],[[overlap],[overlap]])
            self.assertIn('Use the supplied 27-bp overlap',json.dumps(provider.history[-1]))
