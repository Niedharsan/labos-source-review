"""Offline provider fixtures test the loop; they do not claim live scientific skill."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from Bio.Seq import Seq
from labos.resources import Catalog,Resource
from labos.runtime import Scientist
from labos.store import Store
from labos.session_state import snapshot,validate_patch
from labos.toolbox import molecular,sequence as sequence_ops


class Provider:
    identity={'provider':'offline-fixture','model':'same-scientist'}
    def __init__(self,steps):self.steps=iter(steps);self.messages=[]
    def complete(self,messages,tools):
        self.messages.append(deepcopy(messages));step=next(self.steps)
        return step(messages) if callable(step) else deepcopy(step)


def tool(name,arguments,**notes):
    return {'tool_calls':[{'tool':name,'arguments':arguments}],**notes}


def evidence(messages,resource=None):
    return [json.loads(m['content']) for m in messages if m['role']=='tool'
        and json.loads(m['content']).get('action')=='execute_resource'
        and (resource is None or json.loads(m['content']).get('result',{}).get('resource_id')==resource)]


def final(messages):
    o=[x for x in evidence(messages) if x['ok']][-1]
    return {'answer':'The requested exact result was inspected.',
        'evidence_review':'The successful observation supports the inspected result.',
        'evidence':[{'id':o['id'],'extract':'"source": "fixture"'}],
        'task_contract':{'task_type':'scientist-defined inspection','goal':'Inspect requested result',
            'required_deliverables':[{'description':'Evidence-backed inspection','status':'complete'}],
            'done_when':['Requested result inspected'],'unresolved_blockers':[],'status':'complete'}}


class CoreLoopPhase1Tests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.path=Path(self.temp.name)/'state.sqlite3';self.store=Store(self.path);self.addCleanup(self.store.db.close)

    def test_raw_request_first_simple_plasmid_inspection_no_plan_or_skill_gate(self):
        request='What is in plasmid 13? Please inspect only.'
        def first(messages):
            self.assertEqual([m['content'] for m in messages if m['role']=='user'],[request])
            self.assertEqual(evidence(messages),[])
            return tool('inspect',{'sequence':'ATGAAATAA'})
        resources=[Resource('inspect','tool','Exact inspection',handler=lambda sequence:{'source':'fixture',**sequence_ops.analyze_sequence(sequence,'circular')})]
        p=Provider([first,final]);s=Scientist(self.store,Catalog(resources),p);sid=s.create()
        self.assertEqual(s.run(sid,request)['status'],'complete')
        state=s.state(sid);self.assertEqual(state['objective'],request)
        self.assertIsNone(state['working_plan']);self.assertEqual(state['active_skills'],[])
        self.assertEqual(len(state['evidence_ids']),1);self.assertEqual(len(p.messages),2)

    def test_crispr_p3e_gateway_one_session_pause_resume_ai_owned_repair_and_products(self):
        # CRISPR and p3E handlers are exact transport fixtures, not new production tools.
        attL='CAAATAATGATTTTATTTTGACTGATAGTGACCTGTTCGTTGCAACAAATTGATAAGCAATGCTTTCTTATAATGCCAACTTTGTACAAAAAAGCAGGCT'
        attR='ACAACTTTGTACAAAAAAGCTGAACGAGAAACGTAAAATGATATAAATATCAATATATTAAATTAGATTTTGCATAAAAAACAGACTACATAATACTGTAAAACACAACATATGCAGTCACTATG'
        received=[]
        def make_entry(guide):
            received.append(guide)
            if guide!='guide_B':raise ValueError('Exact fixture input incompatible')
            return {'source':'fixture','products':[{'sequence':'AAA'+attL+'CCC','circular':False}]}
        def gateway(**args):return {'source':'fixture',**molecular.gateway(**args)}
        resources=[Resource('crispr-notes','skill','Advisory CRISPR',content='Interpret PAM evidence yourself.'),
            Resource('gateway-notes','skill','Advisory Gateway',content='Choose your entry architecture yourself.'),
            Resource('inspect_crispr','tool','Fixture candidate facts',handler=lambda:{'source':'fixture','candidates':[{'id':'guide_A'},{'id':'guide_B'}]}),
            Resource('make_p3E','tool','Fixture entry',handler=make_entry),
            Resource('gateway','tool','Native explicit LR',handler=gateway,metadata={'chain_safe':True})]
        plan=[{'id':'guide','description':'Choose a CRISPR guide'},
              {'id':'entry','description':'Choose p3E architecture'},
              {'id':'lr','description':'Choose Gateway reaction'}]
        first=Provider([tool('load_skill',{'skill_id':'crispr-notes'},working_plan=plan,
            scientist_state={'objective':'CRISPR then p3E then Gateway','accepted_decisions':{'initial_hypothesis':'guide_A'}}),
            tool('inspect_crispr',{})])
        scientist=Scientist(self.store,Catalog(resources),first);sid=scientist.create()
        self.assertEqual(scientist.run(sid,'CRISPR → p3E → Gateway',max_steps=2)['status'],'paused')
        def repair(messages):
            failed=[o for o in evidence(messages) if not o['ok']][-1]
            return tool('make_p3E',{'guide':'guide_B'},scientist_state={
                'accepted_decisions':{'selected_guide':'guide_B','entry_architecture':'scientist-chosen p3E'},
                'repairs':[{'description':'Revise incompatible guide choice','evidence_ids':[failed['id']]}]},
                plan_updates=[{'id':'guide','status':'completed'},{'id':'entry','status':'in_progress'}])
        def lr(messages):
            product=evidence(messages,'make_p3E')[-1]['exact_products'][0]['id']
            return tool('gateway',{'molecules':[{'$result':{'call_id':product,'pointer':'/molecule'}},
                {'sequence':'GGG'+attR+'TTT','circular':False}],
                'reaction_type':'LR','greedy':False,'multi_site_only':False,'circular_only':False,'max_products':20},
                plan_updates=[{'id':'entry','status':'completed'},{'id':'lr','status':'in_progress'}])
        resumed=Provider([tool('load_skill',{'skill_id':'gateway-notes'}),tool('make_p3E',{'guide':'guide_A'}),repair,lr,final])
        restarted=Store(self.path);self.addCleanup(restarted.db.close)
        s=Scientist(restarted,scientist.catalog,resumed)
        self.assertEqual(s.run(sid,max_steps=5)['status'],'complete')
        state=s.state(sid)
        self.assertEqual(received,['guide_A','guide_B'])
        self.assertEqual(state['active_skills'],['crispr-notes','gateway-notes'])
        self.assertEqual(state['accepted_decisions']['selected_guide'],'guide_B')
        self.assertNotIn('initial_hypothesis',state['accepted_decisions'])
        self.assertEqual(len(state['failed_attempts']),1);self.assertEqual(len(state['repairs']),1)
        self.assertEqual(state['objective'],'CRISPR then p3E then Gateway')
        self.assertEqual(len(state['working_plan']['steps']),3)
        self.assertTrue(state['exact_products'])
        self.assertIn('CRISPR → p3E → Gateway',json.dumps(resumed.messages[0],ensure_ascii=False))
        products=state['exact_products'];self.assertEqual(products,s.state(sid)['exact_products'])
        # All native Gateway candidates are retained; runtime selected none.
        lr_result=[o for o in state['tool_results'].values() if o.get('result',{}).get('resource_id')=='gateway'][0]
        self.assertEqual(len(lr_result['result']['output']['products']),2)
        self.assertIsNone(lr_result['result']['output']['selected_product'])

    def test_accepted_decisions_editable_skills_can_be_deactivated_without_hiding_tools(self):
        resources=[Resource('skill','skill','Notes',content='Notes'),Resource('inspect','tool','Any tool',handler=lambda:{'source':'fixture'})]
        p=Provider([tool('load_skill',{'skill_id':'skill'}),
            tool('inspect',{},scientist_state={'active_skills':[],'accepted_decisions':{'route':'alternative valid route'}}),final])
        s=Scientist(self.store,Catalog(resources),p);sid=s.create();s.run(sid,'Inspect')
        self.assertEqual(s.state(sid)['active_skills'],[])
        self.assertEqual(s.state(sid)['accepted_decisions']['route'],'alternative valid route')
        self.assertIn('inspect',json.dumps(s._tools()))
        self.assertIn('Notes',json.dumps(p.messages[-1]))

    def test_same_controller_allows_scientist_to_choose_different_inspection_routes(self):
        resources=[Resource('analyze','tool','Composition facts',handler=lambda:{'source':'fixture',**sequence_ops.analyze_sequence('ATGGAATTCTAA','circular')}),
            Resource('restriction_map','tool','Cut facts',handler=lambda:{'source':'fixture',**molecular.restriction_map('ATGGAATTCTAA',['EcoRI'],'circular')})]
        for route in ['analyze','restriction_map']:
            p=Provider([tool(route,{}),final]);s=Scientist(self.store,Catalog(resources),p);sid=s.create()
            self.assertEqual(s.run(sid,'Inspect this plasmid')['status'],'complete')
            result=next(iter(s.state(sid)['tool_results'].values()))
            self.assertEqual(result['result']['resource_id'],route)
            self.assertEqual(len(p.messages),2)

    def test_failed_sandbox_results_are_retained_but_not_promoted_to_products(self):
        p=Provider([tool('sandbox',{})]);resource=Resource('sandbox','tool','Failure',handler=lambda:{'exit_code':1,'sequence':'ATG','stderr':'assertion'})
        s=Scientist(self.store,Catalog([resource]),p);sid=s.create();s.run(sid,'Inspect',max_steps=1)
        state=s.state(sid);self.assertEqual(len(state['failed_attempts']),1)
        self.assertEqual(state['exact_products'],{})
        self.assertIn('assertion',json.dumps(state['tool_results']))

    def test_unloaded_skills_and_unknown_repair_evidence_rejected(self):
        for patch_value in [{'active_skills':['not_loaded']},{'repairs':[{'description':'Repair','evidence_ids':['unknown']}]}]:
            with self.assertRaises(ValueError):validate_patch(patch_value,[])

    def test_state_only_update_and_working_plan_alias_do_not_invoke_tools(self):
        p=Provider([{'working_plan':[{'id':'x','description':'Scientist may revise'}],
                     'scientist_state':{'accepted_decisions':{'question':'scientist-defined'}}}])
        s=Scientist(self.store,Catalog(),p);sid=s.create();s.run(sid,'Complex request',max_steps=1)
        state=s.state(sid);self.assertEqual(state['tool_results'],{})
        self.assertEqual(state['working_plan']['steps'][0]['id'],'x')

    def test_state_cli_reads_checkpoint_without_provider_or_inference(self):
        sid=self.store.create(Provider.identity);self.store.append(sid,'user',{'text':'Raw objective'})
        from labos.cli import main
        import io
        with patch('sys.argv',['labos','--db',str(self.path),'--session',sid,'--state']),patch('labos.cli.provider_from_env',side_effect=AssertionError('No inference')),patch('sys.stdout',new_callable=io.StringIO) as output:
            main()
        self.assertEqual(json.loads(output.getvalue())['objective'],'Raw objective')
