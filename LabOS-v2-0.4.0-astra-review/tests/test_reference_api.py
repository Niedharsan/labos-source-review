import io
import json
import unittest
from labos.toolbox.reference_api import ReferenceAPI


class ReferenceTests(unittest.TestCase):
    def test_read_only_get_and_exact_id(self):
        requests=[]
        class Opener:
            def open(self,request,**kwargs):
                requests.append(request)
                return io.BytesIO(json.dumps({'id':7,'sequence':'ACGT'}).encode())
        api = ReferenceAPI('http://127.0.0.1:8001','synthetic-key',Opener())
        result=api.sequence_fetch(7)
        self.assertEqual(result['result']['sequence'],'ACGT')
        self.assertEqual(requests[0].get_method(),'GET')
        self.assertEqual(requests[0].full_url,'http://127.0.0.1:8001/sequences/7')
        self.assertEqual(requests[0].get_header('Authorization'),'Bearer synthetic-key')
        self.assertNotIn('synthetic-key',json.dumps(result))
        api.inventory_search('pUC19')
        self.assertEqual(requests[1].get_method(),'GET')
        with self.assertRaises(ValueError):
            api.sequence_fetch(8)

    def test_reference_host_policy(self):
        for url in ('http://remote.example/api','https://user:secret@example.org','https://example.org?token=x'):
            with self.assertRaises(ValueError):
                ReferenceAPI(url)
