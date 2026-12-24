"""Offline discovery tests; no model/network or molecular engine changes."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from labos.resources import Catalog, Resource
from labos.runtime import Scientist
from labos.store import Store
from labos.knowledge import resources as knowledge_resources
from labos.session_state import snapshot


class Provider:
    identity={'provider':'offline-phase2','model':'fixture'}
    def __init__(self,steps):self.steps=iter(steps);self.calls=[]
    def complete(self,messages,tools):
        self.calls.append(deepcopy((messages,tools)))
        return next(self.steps)


def tool(name,args):return {'tool_calls':[{'tool':name,'arguments':args}]}


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.store=Store(Path(self.tmp.name)/'state.sqlite3');self.addCleanup(self.store.db.close)
        self.values=[]
        self.schema={'type':'object','properties':{'value':{'type':'integer'}},'required':['value'],'additionalProperties':False}
        self.catalog=Catalog([Resource('measure','tool','Measure exact values',parameters=self.schema,
            source='fixture:measure',handler=lambda value:self.values.append(value) or {'value':value}),
            Resource('unrelated','tool','Other biological route',parameters=self.schema,handler=lambda value:{'value':value})])

    def scientist(self,steps):
        p=Provider(steps);s=Scientist(self.store,self.catalog,p);return s,p,s.create()

    def test_universal_index_and_lazy_expansion_survive_resume(self):
        s,p,sid=self.scientist([tool('describe_tools',{'tool_ids':['measure']})])
        self.assertEqual(s.run(sid,'Inspect',1)['status'],'paused')
        by={t['function']['name']:t['function'] for t in p.calls[0][1]}
        for rid in ('measure','unrelated'):self.assertEqual(by[rid]['parameters'],{'type':'object'})
        self.assertEqual(s._tool_catalogue(),[{'id':'measure','description':'Measure exact values'},
                                            {'id':'unrelated','description':'Other biological route'}])
        p2=Provider([tool('unrelated',{'value':5}),tool('measure',{'value':7})])
        resumed=Scientist(self.store,self.catalog,p2)
        resumed.run(sid,max_steps=2)
        view={t['function']['name']:t['function'] for t in p2.calls[0][1]}
        self.assertEqual(view['measure']['parameters'],self.schema)
        self.assertEqual(view['unrelated']['parameters'],{'type':'object'})
        self.assertEqual(self.values,[7])
        self.assertIn('fixture:measure',json.dumps(p2.calls[0][0]))
        self.assertEqual([x['id'] for x in s._tool_catalogue()],['measure','unrelated'])

    def test_expansion_exact_atomic_and_no_execution(self):
        s,p,sid=self.scientist([])
        got=s._execute({'name':'describe_tools','arguments':{'tool_ids':['unrelated','measure']}},[])
        self.assertEqual([r['id'] for r in got['tools']],['unrelated','measure'])
        self.assertEqual(got['tools'][1]['parameters'],self.schema)
        got['tools'][1]['parameters']['properties'].clear()
        self.assertIn('value',self.catalog.resources['measure'].parameters['properties'])
        self.assertEqual(self.values,[])
        for ids in (['unknown'],['measure','unknown'],['measure','measure'],[]):
            with self.assertRaises(Exception):s._execute({'name':'describe_tools','arguments':{'tool_ids':ids}},[])

    def test_direct_unexpanded_calls_retain_original_validation(self):
        s,p,sid=self.scientist([tool('measure',{'value':'bad'}),tool('measure',{'value':9})])
        s.run(sid,'Inspect',2)
        self.assertEqual(self.values,[9])
        observations=[e['payload'] for e in self.store.events(sid) if e['kind']=='observation']
        self.assertFalse(observations[0]['ok']);self.assertTrue(observations[1]['ok'])
        self.assertIn('integer',json.dumps(p.calls[1][0]))
        self.assertTrue(all(t['function']['parameters']=={'type':'object'} for t in p.calls[1][1] if t['function']['name']=='measure'))

    def test_composable_skills_loaded_only_by_scientist_and_never_hide_tools(self):
        skills=knowledge_resources()
        composed=[r for r in skills if r.metadata.get('facet')=='composable']
        self.assertEqual(len(composed),12)
        self.assertEqual(len({r.id for r in skills}),len(skills))
        for r in composed:
            self.assertIsNone(r.handler);self.assertIn('Advisory',r.context()['content'])
        self.catalog=Catalog([*self.catalog.resources.values(),*skills])
        s,p,sid=self.scientist([tool('load_skill',{'skill_id':'skill.knockin'}),
            tool('load_skill',{'skill_id':'skill.gateway'}),tool('unrelated',{'value':4})])
        s.run(sid,'Composite experiment',3)
        self.assertEqual(snapshot(self.store.events(sid))['active_skills'],['skill.knockin','skill.gateway'])
        self.assertNotIn('Insertion architecture',json.dumps(p.calls[0][0]))
        for messages,definitions in p.calls:
            names={d['function']['name'] for d in definitions}
            self.assertTrue({'measure','unrelated'}<=names)
        context=json.dumps(p.calls[-1][0])
        self.assertIn('edited allele',context);self.assertIn('MultiSite',context)
        self.assertEqual([e['payload']['ok'] for e in self.store.events(sid) if e['kind']=='observation'],[True]*3)

    def test_every_registered_tool_is_in_tiny_index_and_schema_request_cannot_filter(self):
        from labos.toolbox.registry import resources
        catalog=Catalog(resources(Path(self.tmp.name)))
        s=Scientist(self.store,catalog,Provider([]))
        executable={r.id for r in catalog.resources.values() if r.handler is not None}
        self.assertTrue(executable)
        self.assertEqual({r['id'] for r in s._tool_catalogue()},executable)
        self.assertTrue(all(set(r)=={'id','description'} and len(r['description'])<=160 for r in s._tool_catalogue()))
        first=next(iter(executable))
        result=s._execute({'name':'describe_tools','arguments':{'tool_ids':[first]}},[])
        events=[{'kind':'observation','payload':{'ok':True,'action':'describe_tools','result':result}}]
        definitions={t['function']['name']:t['function'] for t in s._tools(events)}
        self.assertTrue(executable<=definitions.keys())
        for rid in executable-{first}:self.assertEqual(definitions[rid]['parameters'],{'type':'object'})
        self.assertEqual(definitions[first]['parameters'],catalog.resources[first].parameters or {'type':'object'})
        self.assertLess(len(json.dumps(s._tools([]))),len(json.dumps(s._tools())))
