import json
from pathlib import Path
import shutil
import tempfile
import unittest
from labos.knowledge import KnowledgeBase, supplemental_resources
from labos.knowledge.build import compile_corpus
from labos.resources import Catalog, Resource
from labos.runtime import Scientist
from labos.store import Store
from test_runtime import Provider


class KnowledgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = KnowledgeBase()
        cls.catalog = Catalog(cls.base.resources())

    def test_complete_source_baseline_and_provenance(self):
        self.assertEqual(self.base.validate(), {'methods':36,'observations':860,'capabilities':77,'families':8})
        self.assertEqual(len(self.catalog.resources), 981)
        for row in self.base.manifest['observations']:
            resource = self.catalog.resources[row['id']]
            self.assertTrue(resource.metadata['source_labels'])
            self.assertIn(row['title'], resource.context()['content'])
            self.assertIsNone(resource.handler)
            self.assertIn('not independently verified', resource.metadata['source_status'])
        self.assertEqual({c for f in self.base.manifest['families'] for c in f['capability_ids']}, set(range(1,78)))

    def test_every_method_retrievable_by_its_name_and_alias(self):
        for method in self.base.manifest['methods']:
            for name in [method['id'], *method['aliases']]:
                results = self.catalog.retrieve(name, filters={'facet':'overview','method_id':method['id']})
                self.assertEqual(results[0].id, 'skill.' + method['id'])
            content = self.catalog.resources['skill.' + method['id']].context()['content']
            self.assertIn('Canonical mechanism', content)
            self.assertIn('Full sources', content)
            self.assertNotIn('Potential deterministic capabilities/software', content)

    def test_observation_specific_search_and_filters(self):
        results = self.catalog.retrieve('Gibson hairpin boundary', filters={'method_id':'gibson-assembly','facet':'observation'})
        self.assertEqual(results[0].id, 'observation.gibson-assembly.05')
        self.assertTrue(all(r.metadata['method_id']=='gibson-assembly' for r in results))
        self.assertEqual(self.catalog.retrieve('TOPO phosphate',filters={'method_id':'topo-cloning','facet':'observation'})[0].id,
                         'observation.topo-cloning.06')
        self.assertEqual(self.catalog.retrieve('Gibson')[0].id, 'skill.gibson-assembly')
        self.assertEqual(self.catalog.retrieve('Gibson',kind='tool'), [])
        self.assertEqual(self.catalog.retrieve('Gibson',filters={'method_id':'absent'}), [])
        with self.assertRaises(ValueError):
            self.catalog.retrieve('Gibson',filters={'method_id':1})
        with self.assertRaises(ValueError):
            self.catalog.retrieve('Gibson',kind='planner')

    def test_content_is_loaded_only_for_selected_results(self):
        loaded = []
        def load():
            loaded.append('selected')
            return 'Original exact reference.'
        catalog = Catalog([Resource('skill.selected','skill','selected reference',content_loader=load),
                           Resource('skill.other','skill','unrelated reference',content_loader=lambda: self.fail('Unselected read'))])
        selected = catalog.retrieve('selected')
        self.assertEqual(loaded, [])
        self.assertEqual(selected[0].context()['content'],'Original exact reference.')
        self.assertEqual(loaded, ['selected'])

    def test_changed_source_is_rejected_before_it_becomes_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copytree(self.base.root, tmp, dirs_exist_ok=True)
            base = KnowledgeBase(tmp)
            method = base.methods['gibson-assembly']
            Path(tmp,method['report']).write_text('Changed report')
            with self.assertRaisesRegex(ValueError,'changed without'):
                base.observation_content(next(o for o in base.manifest['observations'] if o['method_id']==method['id']))
            with self.assertRaises(ValueError):
                base.validate()

    def test_one_file_adds_method_and_updates_require_reload(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp,'SKILL.md')
            path.write_text(
                '+++\n'
                'id = "skill.custom-assembly-reference"\n'
                'title = "Custom assembly"\n'
                'tags = ["assembly"]\n'
                'sources = ["local:test"]\n'
                'method_id = "custom-assembly-reference"\n'
                '+++\nInitial evidence.\n'
            )
            resource = supplemental_resources(tmp)[0]
            catalog = Catalog([*self.base.resources(),resource])
            self.assertEqual(len(catalog.resources),982)
            self.assertIsNone(resource.handler)
            self.assertEqual(catalog.retrieve('custom assembly',filters={'method_id':'custom-assembly-reference'})[0].id,resource.id)
            path.write_text(path.read_text()+'\nAdditional evidence.\n')
            with self.assertRaisesRegex(ValueError,'reload'):
                resource.context()
            self.assertIn('Additional evidence',supplemental_resources(tmp)[0].context()['content'])
            path.write_text(path.read_text().replace('+++\n','+++\nplanner = "route"\n',1))
            with self.assertRaisesRegex(ValueError,'no planner'):
                supplemental_resources(tmp)

    def test_duplicate_skill_ids_rejected(self):
        with self.assertRaisesRegex(ValueError,'Duplicate resource'):
            Catalog([self.catalog.resources['skill.gibson-assembly']]*2)

    def test_family_crossrefs_are_partial_calculations_not_routes(self):
        for resource in self.catalog.resources.values():
            if resource.metadata['facet']=='capability':
                content=resource.context()['content']
                self.assertIn('not a complete implementation',content)
                self.assertEqual(resource.metadata['decision_owner'],'persistent AI scientist')
                self.assertIsNone(resource.handler)
            if resource.metadata['facet']=='family':
                self.assertIn('editorial',resource.context()['content'])
                self.assertIsNone(resource.handler)

    def test_incomplete_import_is_rejected_without_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            output=Path(tmp,'out')
            with self.assertRaisesRegex(ValueError,'36-method'):
                compile_corpus(tmp,'missing.zip','missing.md',output)
            self.assertFalse(output.exists())

    def test_same_scientist_can_retrieve_observation_then_answer_with_evidence(self):
        def answer(messages):
            evidence=json.loads(messages[-1]['content'])
            content=evidence['result']['resources'][0]['content']
            self.assertIn('hairpin',content.lower())
            return 'submit_answer',{'task_contract':{'task_type':'test observation','goal':'Report the requested supported observation','required_deliverables':[{'description':'Evidence-backed observation','status':'complete'}],'done_when':['The requested observation is reported with evidence'],'unresolved_blockers':[],'status':'complete'},'evidence_review':'This source is a provided synthesis with inherited confidence; applicability still needs evaluation.',
                'claims':[{'text':'The retrieved Gibson reference discusses boundary placement.',
                           'evidence':[{'id':evidence['id'],'extract':'Scientific reference observation'}]}]}
        skill=self.catalog.retrieve('Gibson hairpin boundary',limit=1,kind='skill',filters={'method_id':'gibson-assembly','facet':'observation'})[0]
        provider=Provider([('load_skill',{'skill_id':skill.id}),answer])
        with tempfile.TemporaryDirectory() as tmp:
            store=Store(Path(tmp,'state.sqlite3'))
            try:
                scientist=Scientist(store,self.catalog,provider)
                self.assertEqual(scientist.run(scientist.create(),'Inspect boundary placement')['status'],'complete')
                self.assertEqual(len(provider.calls),2)
                for _,tools in provider.calls:
                    self.assertEqual([t['function']['name'] for t in tools],['submit_answer','list_skills','load_skill','describe_tools','read_evidence','ask_user'])
                context=json.dumps(provider.calls[-1][0])
                self.assertNotIn('skill.topo-cloning',context)
                self.assertIn('excerpt_sha256',context)
            finally:
                store.db.close()

    def test_cli_opt_in_and_related_resource_ids_exist(self):
        from labos.cli import load_catalog
        from labos.toolbox.registry import resources
        self.assertEqual(len(load_catalog().resources),0)
        self.assertEqual(len(load_catalog(knowledge=True).resources),993)
        with tempfile.TemporaryDirectory() as tmp:
            ids={r.id for r in resources(Path(tmp))}
            # The optional reference bridge is registered only with endpoint configuration.
            ids.update({'reference_inventory_search','reference_sequence_fetch'})
            for capability in self.base.manifest['capabilities']:
                self.assertLessEqual(set(capability['related_resource_ids']),ids)
