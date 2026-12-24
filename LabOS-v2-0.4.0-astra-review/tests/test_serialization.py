from copy import deepcopy
import json
import unittest
from labos.serialization import pack,unpack,prompt,compact,original_json
from labos.store import encode

class SerializationTests(unittest.TestCase):
    def test_full_scientific_data_and_order_roundtrip(self):
        sequence='ACGT'*25000
        observation={'id':'evidence-1','call_id':'call-a','ok':False,'error':'Exact error: "bad"\nnext',
          'result':{'output':{'sequence':sequence,'features':[{'start':0,'end':len(sequence),'qualifiers':{'note':['μ-tag','two  spaces','{"literal":1}']}}],
             'calculations':{'negative_zero':-0.0,'score':1.25},'code':'print("x")\n'},'source':'original'}}
        messages=[{'role':'system','content':'unchanged instructions'},
          {'role':'user','content':'  exact request\n'},
          {'role':'assistant','content':None,'tool_calls':[{'id':'call-a','type':'function','function':{'name':'analyze','arguments':encode({'sequence':sequence,'script':'line\nquote"'})}}]},
          {'role':'tool','tool_call_id':'call-a','content':encode(observation)},
          {'role':'assistant','content':'Exact decision with qualifiers.'}]
        tools=[{'type':'function','function':{'name':'analyze','description':'exact','parameters':{'type':'object'}}}]
        originals=deepcopy((messages,tools))
        encoded=pack(messages,tools);decoded=unpack(json.loads(prompt(messages,tools,'compact_json_v1')))
        self.assertEqual(decoded,{'conversation':messages[1:],'available_actions':tools})
        self.assertEqual((messages,tools),originals)
        self.assertEqual(decoded['conversation'][2]['content'],encode(observation))
        self.assertEqual(json.loads(decoded['conversation'][2]['content'])['result']['output']['sequence'],sequence)
        self.assertIsInstance(encoded['conversation'][2]['content'],dict)
        self.assertEqual(encoded['conversation'][2]['content']['result']['output']['features'][0]['qualifiers']['note'][2],'{"literal":1}')

    def test_noncanonical_plain_strings_scalars_and_duplicate_keys_remain_exact(self):
        for text in ['  {"a":1}\n','{"a":1,"a":2}','not json','123','null','[NaN]','{"b": 1, "a": 2}']:
            messages=[{'role':'tool','tool_call_id':'x','content':text}]
            data=pack(messages,[])
            self.assertEqual(data['conversation'][0]['content'],text)
            self.assertEqual(unpack(data)['conversation'],messages)

    def test_legacy_exact_default_and_invalid_encoding_fail_closed(self):
        messages=[{'role':'system','content':'system'},{'role':'user','content':'request'}]
        expected=json.dumps({'conversation':messages[1:],'available_actions':[]},ensure_ascii=False,sort_keys=True)
        self.assertEqual(prompt(messages,[]),expected)
        self.assertEqual(unpack(json.loads(prompt(messages,[],'compact_json_v1'))),json.loads(expected))
        with self.assertRaises(ValueError):prompt(messages,[],'unknown')
        with self.assertRaises(ValueError):unpack({'encoding':{'format':'unknown','json_strings':[]}})
        with self.assertRaises(ValueError):unpack({'encoding':{'format':'labos-json-strings-v1','json_strings':['/x','/x']}})
