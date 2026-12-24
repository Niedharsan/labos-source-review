import json
from copy import deepcopy
from hashlib import sha256
import tempfile
from pathlib import Path
import unittest
from labos.runtime import Scientist
from labos.resources import Resource,Catalog
from labos.store import Store,encode


def expand(messages, tools):
    """Verify each exact alias and restore the original displayed information."""
    obs={json.loads(m['content'])['call_id']:json.loads(m['content']) for m in messages if m['role']=='tool'}
    actions={c['id']:json.loads(c['function']['arguments']) for m in messages for c in m.get('tool_calls',[])}
    definitions={t['function']['name']:t for t in tools}
    def resolve(v):
        if isinstance(v,dict) and set(v)=={'exact_duplicate'}:
            r=v['exact_duplicate'];source=r['source']
            data=obs[r['call_id']] if source=='tool_observation' else actions[r['call_id']] if source=='assistant_action_arguments' else definitions[r['tool']]
            for k in r['pointer'].split('/')[1:] if r['pointer'] else []:
                k=k.replace('~1','/').replace('~0','~');data=data[int(k)] if isinstance(data,list) else data[k]
            assert sha256(encode(data).encode()).hexdigest()==r['sha256']
            return deepcopy(data)
        if isinstance(v,dict):return {k:resolve(x) for k,x in v.items()}
        if isinstance(v,list):return [resolve(x) for x in v]
        return v
    result=deepcopy(messages)
    for m in result:
        if m['role']=='tool':m['content']=encode(resolve(json.loads(m['content'])))
    return result


class PromptDeduplicationTests(unittest.TestCase):
    def scientist(self,store=None):
        return Scientist(store,Catalog([Resource('run_code','tool','Execute scientific code',handler=lambda code: {'value':27}),
            Resource('measure','tool','Measurement',parameters={'type':'object','properties':{'sequence':{'type':'string','description':'Complete sequence '*30}},'additionalProperties':False},handler=lambda **a:a)]),object())

    def event(self,cid,rid,args,output):
        return [{'kind':'action','payload':{'id':cid,'name':'execute_resource','arguments':{'resource_id':rid,'arguments':args}}},
                {'kind':'observation','payload':{'id':'e-'+cid,'call_id':cid,'action':'execute_resource','ok':True,'result':{'resource_id':rid,'arguments':deepcopy(args),'output':output,'source':'fixture'}}}]

    def test_exact_dna_and_code_aliases_expand_losslessly(self):
        dna='ACGT'*3000;code='print("scientific calculation")\n'*100
        events=self.event('a','measure',{}, {'sequence':dna,'qualifier':'retain unique annotation'})
        written=self.event('b','measure',{'content':{'$result':{'call_id':'a','pointer':'/output/sequence'}}},{'written':True})
        written[1]['payload']['result']['arguments']={'content':dna,'distinct':'important'}
        events+=written+self.event('c','run_code',{'code':code},{'stdout':'27','warnings':['scientific caveat']})
        before=deepcopy(events);s=self.scientist();raw=s._raw_messages(events);optimized=s._messages(events)
        self.assertEqual(expand(optimized,s._tools(events)),raw);self.assertEqual(events,before)
        self.assertLess(len(encode(optimized)),len(encode(raw)))
        for a,b in zip(raw,optimized):
            if a['role']=='tool':self.assertEqual(json.loads(a['content'])['result']['output'],json.loads(b['content'])['result']['output'])

    def test_near_matches_errors_and_unavailable_targets_remain(self):
        dna='ACGT'*500;events=self.event('a','measure',{}, {'sequence':dna})
        events+=self.event('b','measure',{'content':'$result'}, {'note':'unique'})
        events[-1]['payload']['result']['arguments']={'content':dna+'A','number':True}
        events[-2]['payload']['arguments']['arguments']['number']=1
        events.append({'kind':'observation','payload':{'id':'err','call_id':'bad','action':'execute_resource','ok':False,'error':'preserve exact validation error'}})
        s=self.scientist();raw=s._raw_messages(events);opt=s._messages(events)
        self.assertEqual(expand(opt,s._tools(events)),raw)
        self.assertEqual(json.loads(opt[-1]['content'])['error'],'preserve exact validation error')
        view=json.loads(opt[-2]['content']);self.assertEqual(view['result']['arguments']['content'],dna+'A');self.assertIs(view['result']['arguments']['number'],True)
        s.compact_context=True;compact=s._messages(events);self.assertNotIn('tool_observation',encode(compact))

    def test_described_schema_equality_keeps_metadata_and_distinct_schema(self):
        s=self.scientist();r=s.catalog.resources['measure']
        row={'id':'measure','description':r.description,'parameters':deepcopy(r.parameters),'source':'source','metadata':{'scientific_qualifier':'preserve'}}
        events=[{'kind':'action','payload':{'id':'d','name':'describe_tools','arguments':{'tool_ids':['measure']}}},
          {'kind':'observation','payload':{'id':'ed','call_id':'d','action':'describe_tools','ok':True,'result':{'tools':[row]}}}]
        opt=s._messages(events);self.assertEqual(expand(opt,s._tools(events)),s._raw_messages(events))
        v=json.loads(opt[-1]['content'])['result']['tools'][0];self.assertIn('exact_duplicate',v['parameters']);self.assertEqual(v['metadata'],row['metadata'])
        row['parameters']['properties']['sequence']['description']+='distinct qualifier'
        self.assertEqual(json.loads(s._messages(events)[-1]['content'])['result']['tools'][0]['parameters'],row['parameters'])

    def test_original_evidence_recoverable_and_execution_identical(self):
        with tempfile.TemporaryDirectory() as tmp:
            store=Store(Path(tmp)/'state.sqlite3');s=self.scientist(store)
            try:
                sid=store.create({'model':'offline'});events=self.event('a','run_code',{'code':'x='+'1'*500},{'value':27})
                for e in events:store.append(sid,e['kind'],e['payload'])
                before=store.events(sid);s._messages(before);self.assertEqual(store.events(sid),before)
                recovered=s._execute({'id':'read','name':'read_evidence','arguments':{'evidence_id':'e-a'}},before)
                self.assertEqual(recovered['original_observation'],events[-1]['payload'])
                action=events[0]['payload'];self.assertEqual(s._execute(action,before)['output'],{'value':27})
            finally:store.db.close()
