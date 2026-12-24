import json
from pathlib import Path
import test_hermes_provider as fixtures
DIRECT=fixtures.DIRECT
from labos.hermes_provider import HermesCliAgentProvider

class CacheRoutingTests(fixtures.HermesProviderTests):
    def test_scope_and_request_identity(self):
        p=self.provider()
        messages=[{'role':'system','content':'complete scientific instructions'},
                  {'role':'user','content':'complete biological evidence'}]
        p.complete(messages,[DIRECT])
        p.cache_routing=True
        with self.assertRaises(ValueError):p.cache_key()
        p.bind_cache_scope('session-a','policy-a')
        key=p.cache_key()
        p.complete(messages,[DIRECT])
        rows=[json.loads(x) for x in self.requests.read_text().splitlines()]
        a,b=rows[-2:];a.pop('_request_id');b.pop('_request_id')
        self.assertEqual(b.pop('prompt_cache_key'),key)
        self.assertTrue(b.pop('cache_observability'))
        self.assertEqual(a,b)
        p.bind_cache_scope('session-a','policy-a');self.assertEqual(p.cache_key(),key)
        p.bind_cache_scope('session-b','policy-a');self.assertNotEqual(p.cache_key(),key)
        p.bind_cache_scope('session-a','policy-b');self.assertNotEqual(p.cache_key(),key)
        p.cache_operator='other';self.assertNotEqual(p.cache_key(),key)
        self.assertNotIn('session-a',key)

    def test_bridge_pin_remains_strict(self):
        p=self.provider()
        self.worker.write_text(self.worker.read_text()+'\n# reviewed change\n')
        with self.assertRaises(ValueError):p._start()
