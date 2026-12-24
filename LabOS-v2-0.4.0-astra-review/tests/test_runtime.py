import json
from pathlib import Path
import tempfile
import unittest
from labos.resources import Catalog, Resource
from labos.runtime import Scientist
from labos.store import Store


class Provider:
    identity = {"provider": "test", "model": "one-scientist"}

    def __init__(self, steps):
        self.steps = iter(steps)
        self.calls = []

    def complete(self, messages, tools):
        self.calls.append((messages, tools))
        step = next(self.steps)
        name, arguments = step(messages) if callable(step) else step
        return {"id": str(len(self.calls)), "name": name, "arguments": arguments}


def answer(messages):
    observations = [json.loads(m["content"]) for m in messages if m["role"] == "tool"]
    evidence = [o for o in observations if o["ok"] and o["action"] == "execute_resource"][-1]
    return "submit_answer", {'task_contract':{'task_type':'test observation','goal':'Report the requested supported observation','required_deliverables':[{'description':'Evidence-backed observation','status':'complete'}],'done_when':['The requested observation is reported with evidence'],'unresolved_blockers':[],'status':'complete'},"evidence_review": "I revised the assumption using the actual measured output.",
        "claims": [{"text": "The measured value is 27.", "evidence": [
            {"id": evidence["id"], "extract": '"value": 27'}]}]}


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = Path(self.tmp.name) / "state.sqlite3"
        self.store = Store(self.db)
        self.addCleanup(self.store.db.close)
        self.received = []

        def measure(value):
            self.received.append(value)
            if value < 0:
                raise ValueError("Cannot measure negative input")
            return {"value": value}

        self.catalog = Catalog([
            Resource("measure", "tool", "Measure supplied value", ("measurement",),
                     source="test:measurement", handler=measure),
            Resource("reference", "skill", "Reference notes", ("notes",), content="Some reference.", source="test:notes"),
            Resource("unused", "tool", "Unrelated operation", handler=lambda: None)])

    def scientist(self, steps):
        p = Provider(steps)
        s = Scientist(self.store, self.catalog, p)
        return s, p, s.create()

    def test_direct_execution_with_compact_catalogue_and_no_skill_load(self):
        s, p, sid = self.scientist([
            ("execute_resource", {"resource_id": "measure", "arguments": {"value": 27}}), answer])
        result = s.run(sid, "Analyze")
        self.assertEqual(result["status"], "complete")
        self.assertEqual(self.received, [27])
        self.assertEqual(len(p.calls[0][1]), 8)
        self.assertEqual([t["function"]["name"] for t in p.calls[0][1][-2:]], ["measure", "unused"])
        self.assertIn("Unrelated operation", json.dumps(p.calls[0][0]))
        self.assertNotIn("Some reference.", json.dumps(p.calls))
        self.assertNotIn("retrieve_resources", json.dumps(p.calls[0][1]))
        obs = [e["payload"] for e in self.store.events(sid) if e["kind"] == "observation"]
        self.assertEqual(obs[0]["result"]["source"], "test:measurement")
        self.assertEqual(obs[0]["result"]["arguments"], {"value": 27})

    def test_failures_and_invalid_evidence_return_to_same_scientist(self):
        bad = ("submit_answer", {'task_contract':{'task_type':'test observation','goal':'Report the requested supported observation','required_deliverables':[{'description':'Evidence-backed observation','status':'complete'}],'done_when':['The requested observation is reported with evidence'],'unresolved_blockers':[],'status':'complete'},"evidence_review": "review", "claims": [{"text": "Unsupported", "evidence": [{"id": "invented", "extract": "x"}]}]})
        s, p, sid = self.scientist([
            ("execute_resource", {"resource_id": "measure", "arguments": {"value": -1}}),
            ("execute_resource", {"resource_id": "measure", "arguments": {"value": 27}}), bad, answer])
        self.assertEqual(s.run(sid, "Analyze")["status"], "complete")
        self.assertEqual(self.received, [-1, 27])
        context = json.dumps(p.calls[-1][0])
        self.assertIn("Cannot measure negative input", context)
        self.assertIn("Unknown or unsuccessful evidence", context)
        self.assertEqual(len(p.calls), 4)

    def test_resume_after_restart_retains_context_and_identity(self):
        s, p, sid = self.scientist([("execute_resource", {"resource_id": "measure", "arguments": {"value": 27}})])
        self.assertEqual(s.run(sid, "My objective", 1)["status"], "paused")
        other_store = Store(self.db)
        self.addCleanup(other_store.db.close)
        p2 = Provider([answer])
        s2 = Scientist(other_store, self.catalog, p2)
        self.assertEqual(s2.run(sid)["status"], "complete")
        self.assertIn("My objective", json.dumps(p2.calls[0][0]))
        self.assertEqual(len(p2.calls[0][1]), 8)
        self.assertEqual(s2.run(sid)["status"], "complete")
        self.assertEqual(len(p2.calls), 1)
        p2.identity = {"model": "different"}
        with self.assertRaisesRegex(ValueError, "identity changed"):
            s2.run(sid, "Continue")

    def test_optional_skill_load_never_restricts_tools_or_prior_evidence(self):
        s, p, sid = self.scientist([
            ("execute_resource", {"resource_id": "measure", "arguments": {"value": 27}}),
            ("load_skill", {"skill_id": "reference"}), answer])
        self.assertEqual(s.run(sid, "Analyze")["status"], "complete")
        self.assertEqual(len(p.calls[-1][1]), 8)
        self.assertIn('value', json.dumps(p.calls[-1][0]))

    def test_unknown_tool_is_blocked(self):
        s, p, sid = self.scientist([("execute_resource", {"resource_id": "not_registered", "arguments": {}})])
        self.assertEqual(s.run(sid, "Analyze", 1)["status"], "paused")
        self.assertFalse(self.store.events(sid)[-1]["payload"]["ok"])

    def test_no_required_workflow_prior_evidence_can_answer_directly(self):
        s, p, sid = self.scientist([answer])
        self.store.append(sid, "observation", {"id": "prior", "call_id": "prior", "action": "execute_resource", "ok": True, "result": {"value": 27}})
        self.assertEqual(s.run(sid, "Interpret existing evidence")["status"], "complete")
        self.assertEqual(len(p.calls), 1)

    def test_bad_extract_and_empty_claim_evidence_rejected(self):
        s, p, sid = self.scientist([])
        events = [{"kind": "observation", "payload": {"id": "e1", "ok": True, "result": {"value": 27}}}]
        for refs in ([], [{"id": "e1", "extract": "fabricated"}], [{"id": "e1", "extract": ""}]):
            with self.assertRaises(ValueError):
                s._review({"evidence_review": "review", "claims": [{"text": "Claim", "evidence": refs}]}, events)

    def test_prior_answer_is_not_independent_evidence(self):
        s, p, sid = self.scientist([])
        events = [{"kind": "observation", "payload": {"id": "answer", "action": "submit_answer", "ok": True, "result": {"text": "unsupported"}}}]
        with self.assertRaisesRegex(ValueError, "Unknown or unsuccessful"):
            s._review({"evidence_review": "review", "claims": [{"text": "unsupported", "evidence": [{"id": "answer", "extract": "unsupported"}]}]}, events)

    def test_interrupted_execution_is_not_replayed(self):
        s, p, sid = self.scientist([("load_skill", {"skill_id": "reference"})])
        self.store.append(sid, "action", {"id": "interrupted", "name": "execute_resource", "arguments": {"resource_id": "measure", "arguments": {"value": 27}}})
        s.run(sid, max_steps=1)
        self.assertEqual(self.received, [])
        self.assertIn("outcome unknown", json.dumps(p.calls[0][0]))

    def test_session_lock_prevents_duplicate_execution(self):
        s, p, sid = self.scientist([])
        with self.store.lock(sid):
            with self.assertRaisesRegex(RuntimeError, "already running"):
                s.run(sid, "Analyze")

    def test_new_user_message_keeps_previous_conversation(self):
        s, p, sid = self.scientist([
            ("execute_resource", {"resource_id": "measure", "arguments": {"value": 27}}), answer, answer])
        s.run(sid, "First objective")
        self.assertEqual(s.run(sid, "Follow up")["status"], "complete")
        self.assertIn("First objective", json.dumps(p.calls[-1][0]))
        self.assertIn("Follow up", json.dumps(p.calls[-1][0]))

    def test_skills_are_lazy_and_inventory_does_not_select_or_load_them(self):
        loaded=[]
        def content():
            loaded.append('reference')
            return 'Optional domain knowledge.'
        catalog=Catalog([self.catalog.resources['measure'],Resource('reference','skill','Reference notes',content_loader=content)])
        provider=Provider([('execute_resource',{'resource_id':'measure','arguments':{'value':27}}),answer])
        scientist=Scientist(self.store,catalog,provider)
        catalog.retrieve=lambda **args: self.fail('Scientist must not use a retriever')
        self.assertEqual(scientist.run(scientist.create(),'Measure')['status'],'complete')
        self.assertEqual(loaded,[])
        listed=scientist._execute({'name':'list_skills','arguments':{}},[])
        self.assertEqual([r['id'] for r in listed['skills']],['reference'])
        self.assertEqual(loaded,[])
        result=scientist._execute({'name':'load_skill','arguments':{'skill_id':'reference'}},[])
        self.assertEqual(loaded,['reference'])
        self.assertEqual(result['resources'][0]['content'],'Optional domain knowledge.')
        self.assertNotIn('Optional domain knowledge.',json.dumps(provider.calls))

    def test_metadata_retrieval_no_match_and_bounds(self):
        self.assertEqual(self.catalog.retrieve("gibson"), [])
        self.assertEqual(self.catalog.retrieve("measurement")[0].id, "measure")
        for limit in (0, 11, True):
            with self.assertRaises(ValueError):
                self.catalog.retrieve("measurement", limit)


if __name__ == "__main__":
    unittest.main()
