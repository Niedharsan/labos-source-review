import unittest
import json
from jsonschema import Draft202012Validator, ValidationError
import test_compact_response as fixtures
from test_compact_response import Provider, contract, tool, answer
from labos.runtime import Scientist
from labos.hermes_provider import action_schema


class AskUserTests(unittest.TestCase):
    setUp=fixtures.CompactResponseTests.setUp
    setup_run=fixtures.CompactResponseTests.setup_run
    def test_question_pauses_without_evidence_or_completion_and_reply_resumes(self):
        s,p,sid=self.setup_run([{'ask_user':'IVT or stable DNA?','task_contract':contract()}])
        result=s.run(sid,'Design construct')
        self.assertEqual(result['status'],'waiting_for_user')
        self.assertEqual(result['question'],'IVT or stable DNA?')
        self.assertEqual(result['task_contract']['status'],'in_progress')
        self.assertEqual(s.run(sid)['status'],'waiting_for_user');self.assertEqual(len(p.calls),1)
        p2=Provider([tool('measure',{'value':27}),lambda m:answer([x for x in m if x.get('role')!='tool' or json.loads(x['content']).get('action')=='execute_resource'],contract('complete',False))])
        resumed=Scientist(self.store,s.catalog,p2);done=resumed.run(sid,'IVT')
        self.assertEqual(done['status'],'complete');self.assertEqual(self.received,[27])
        self.assertTrue(any(m.get('content')=='IVT' for m in p2.calls[0][0]))

    def test_question_without_contract_and_native_action(self):
        for response in ({'ask_user':'Species?'},{'id':'q','name':'ask_user','arguments':{'question':'Species?'}}):
            s,p,sid=self.setup_run([response]);r=s.run(sid,'Design')
            self.assertEqual(r['status'],'waiting_for_user');self.assertIsNone(r['task_contract'])

    def test_ask_schema_excludes_answers_tools_and_evidence(self):
        s,p,sid=self.setup_run([]);v=Draft202012Validator(action_schema(s._tools()))
        v.validate({'ask_user':'Species?'})
        for bad in ({'ask_user':'Species?','answer':'Done'}, {'ask_user':'Species?','tool_calls':[]},
                    {'ask_user':'Species?','evidence':[]},{'ask_user':''}):
            with self.assertRaises(ValidationError):v.validate(bad)

    def test_final_without_evidence_does_not_become_question(self):
        s,p,sid=self.setup_run([{'answer':'Question?','task_contract':contract('blocked',True,['User reply'])}])
        self.assertEqual(s.run(sid,'Design',1)['status'],'paused')
        ob=[e['payload'] for e in self.store.events(sid) if e['kind']=='observation'][-1]
        self.assertFalse(ob['ok']);self.assertIn('use ask_user',ob['error'])
