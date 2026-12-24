import json
import test_hermes_provider as fixtures
from labos.hermes_provider import HermesCliAgentProvider
from labos.serialization import unpack
from labos.runtime import Scientist,ANSWER
from labos.resources import Catalog,Resource
from labos.store import Store

class OptionalSerializationProviderTests(fixtures.HermesProviderTests):
    def setUp(self):
        super().setUp()
        worker=fixtures.WORKER.replace("conversation=json.loads(request['prompt'])['conversation']", "from labos.serialization import unpack\n conversation=unpack(json.loads(request['prompt']))['conversation']")
        from pathlib import Path
        worker=worker.replace('import json,os,sys', 'import json,os,sys\nsys.path.insert(0,'+repr(str(Path(__file__).resolve().parents[1]/'src'))+')')
        self.worker.write_text(worker)

    def provider(self):
        p=HermesCliAgentProvider(self.cli,self.worker,timeout=2,serialization_mode='compact_json_v1')
        self.addCleanup(p.close)
        return p

    def test_packed_observation_reaches_model_and_execution_is_unchanged(self):
        p=self.provider();seen=[]
        store=Store(self.root/'state.sqlite3');self.addCleanup(store.db.close)
        scientist=Scientist(store,Catalog([Resource('measure','tool','Measure',parameters={'type':'object','properties':{'value':{'type':'integer'}},'required':['value']},handler=lambda value:seen.append(value) or {'value':value})]),p)
        sid=scientist.create();result=scientist.run(sid,'Measure 27.',5)
        self.assertEqual(seen,[27]);self.assertEqual(result['status'],'complete')
        rows=[json.loads(x) for x in self.requests.read_text().splitlines()]
        payload=json.loads(rows[-1]['prompt'])
        self.assertEqual(payload['encoding']['format'],'labos-json-strings-v1')
        self.assertIsInstance(payload['conversation'][-1]['content'],dict)
        restored=unpack(payload)
        self.assertIsInstance(restored['conversation'][-1]['content'],str)
        self.assertEqual(json.loads(restored['conversation'][-1]['content'])['result']['output'],{'value':27})

    def test_opt_in_config_and_provider_identity(self):
        from pathlib import Path
        import os
        from unittest.mock import patch
        from labos.provider import provider_from_env
        config=self.root/'mode.toml'
        config.write_text('[inference]\nprovider = "hermes_cli"\nmodel = "gpt-6.3-astra"\nhermes_cli_path = '+json.dumps(str(self.cli))+'\nbridge_path = '+json.dumps(str(self.worker))+'\nserialization_mode = "compact_json_v1"\n')
        with patch.dict(os.environ,{'LABOS_CONFIG':str(config)}):p=provider_from_env()
        self.addCleanup(p.close)
        self.assertEqual(p.serialization_mode,'compact_json_v1')
        self.assertEqual(p.identity['serialization_mode'],'compact_json_v1')
        original=HermesCliAgentProvider(self.cli,self.worker);self.addCleanup(original.close)
        self.assertNotIn('serialization_mode',original.identity)
        with self.assertRaises(ValueError):HermesCliAgentProvider(self.cli,self.worker,serialization_mode='unknown')
