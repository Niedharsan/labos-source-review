"""Durable scientist notes and exact-output identities, never scientific routing."""
from copy import deepcopy
import hashlib
from jsonschema import Draft202012Validator
from .store import encode
from .execution_round import warning_provenance
from .task_plan import latest as latest_plan

TEXT={'type':'string','minLength':1}
TEXT_LIST={'type':'array','items':{'type':'string'}}
REF_LIST={'type':'array','items':TEXT,'uniqueItems':True}
DESIGN_INTENT={'type':['object','null'],'additionalProperties':False,
    'description':'Optional scientist-authored design notes; supplying an object replaces the overlay, null clears it. Never a tool/completion constraint.',
    'properties':{'required_functions':TEXT_LIST,'preserve':TEXT_LIST,'change':TEXT_LIST,
                  'intended_architecture':{'type':'string'}}}
EVALUATION_FOCUS={'type':['object','null'],'additionalProperties':False,
    'description':'Optional scientist-authored evaluation questions; supplying an object replaces the overlay, null clears it. Does not require redesign.',
    'properties':{'intended_use':{'type':'string'},'questions':TEXT_LIST}}
SCHEMA={'type':'object','additionalProperties':False,'minProperties':1,'properties':{
    'objective':TEXT,
    'accepted_decisions':{'type':'object'},
    'evidence_refs':REF_LIST,
    'product_refs':REF_LIST,
    'open_questions':TEXT_LIST,
    'design_intent':DESIGN_INTENT,
    'evaluation_focus':EVALUATION_FOCUS,
    'active_skills':{'type':'array','items':TEXT,'uniqueItems':True},
    'repairs':{'type':'array','items':{'type':'object','additionalProperties':False,
        'properties':{'description':TEXT,'evidence_ids':{'type':'array','items':TEXT}},
        'required':['description','evidence_ids']}}}}


def exact_products(observation):
    """Index exact sequence-bearing output objects without selecting a candidate.

    IDs mean stored computational molecular data, never physical availability.
    All original representations and provenance stay in the source observation.
    """
    if not observation.get('ok') or observation.get('action')!='execute_resource':return {}
    products={}
    def walk(value,pointer):
        if isinstance(value,dict):
            # Do not promote a failed calculation's partial output.
            if value.get('exit_code',0)!=0 or value.get('error') or value.get('errors'):return
            key=next((k for k in ('sequence','duplex_span_sequence','assembled_sequence','product_sequence')
                if isinstance(value.get(k),str) and value[k] and set(value[k].upper())<=set('ACGTRYSWKMBDHVN')),None)
            if key:
                sequence=value[key]
                product_id='product_'+hashlib.sha256((observation['id']+pointer).encode()).hexdigest()[:24]
                products[product_id]={'id':product_id,'evidence_id':observation['id'],
                    'call_id':observation['call_id'],'source_tool':observation['result']['resource_id'],
                    'pointer':pointer,'sequence_pointer':pointer+'/'+key,
                    'sequence':sequence,'sequence_sha256':hashlib.sha256(sequence.encode()).hexdigest(),
                    'molecule':deepcopy(value),
                    'provenance':{'evidence_id':observation['id'],'action':observation['action'],
                        'ok':observation['ok'],'citation_eligible':observation.get('citation_eligible',True),
                        'warnings':warning_provenance(observation['result'].get('output'))}}
            for k,v in value.items():walk(v,pointer+'/'+k.replace('~','~0').replace('/','~1'))
        elif isinstance(value,list):
            for i,v in enumerate(value):walk(v,pointer+'/'+str(i))
    walk(observation['result'].get('output'),'/output')
    return products


def snapshot(events):
    state={'objective':next((e['payload']['text'] for e in events if e['kind']=='user'),None),
        'working_plan':latest_plan(events),'active_skills':[],'accepted_decisions':{},
        'tool_results':{},'exact_products':{},'failed_attempts':[],'repairs':[],
        'open_questions':[],'design_intent':None,'evaluation_focus':None}
    def failed(value):
        if isinstance(value,dict):
            return ('exit_code' in value and value['exit_code']!=0) or any(failed(v) for v in value.values())
        return isinstance(value,list) and any(failed(v) for v in value)
    for event in events:
        p=event['payload']
        if event['kind']=='scientist_state':
            for key,value in p.items():
                if key=='repairs':state[key].extend(deepcopy(value))
                else:state[key]=deepcopy(value)
        elif event['kind']=='observation':
            if p.get('action')=='load_skill' and p.get('ok'):
                for skill in p['result']['resources']:
                    if skill['id'] not in state['active_skills']:state['active_skills'].append(skill['id'])
            if p.get('action')=='execute_resource':
                state['tool_results'][p['id']]=deepcopy(p)
                state['exact_products'].update(exact_products(p))
                if not p.get('ok') or failed(p.get('result')):
                    state['failed_attempts'].append({'evidence_id':p['id'],'call_id':p['call_id'],
                        'error':p.get('error'),'result':deepcopy(p.get('result'))})
    state['evidence_ids']=list(state['tool_results'])
    # Generic identity directories only; optional selections belong to the scientist.
    state.setdefault('evidence_refs',list(state['evidence_ids']))
    state.setdefault('product_refs',list(state['exact_products']))
    return state


def validate_patch(patch,events):
    Draft202012Validator(SCHEMA).validate(patch)
    loaded={s['id'] for e in events if e['kind']=='observation' and e['payload'].get('ok')
            and e['payload'].get('action')=='load_skill' for s in e['payload']['result']['resources']}
    if any(s not in loaded for s in patch.get('active_skills',[])):
        raise ValueError('Active skills must have been explicitly loaded by this scientist')
    state=snapshot(events)
    recorded={e['payload']['id'] for e in events if e['kind']=='observation'}
    if any(ref not in recorded for ref in patch.get('evidence_refs',[])):
        raise ValueError('Evidence refs must name recorded observations')
    if any(ref not in state['exact_products'] for ref in patch.get('product_refs',[])):
        raise ValueError('Product refs must name recorded exact products')
    evidence=set(state['evidence_ids'])
    if any(ref not in evidence for repair in patch.get('repairs',[]) for ref in repair['evidence_ids']):
        raise ValueError('Repair references must name recorded tool evidence')
    encode(patch)


def context(events):
    """Current notes/index only; the existing full observation history is unchanged."""
    state=snapshot(events)
    result={'objective':state['objective'],'active_skills':state['active_skills'],
        'accepted_decisions':state['accepted_decisions'],'evidence_ids':state['evidence_ids'],
        'exact_product_ids':list(state['exact_products']),
        'failed_attempt_ids':[f['evidence_id'] for f in state['failed_attempts']],
        'repairs':state['repairs'],'evidence_refs':state['evidence_refs'],
        'product_refs':state['product_refs'],'open_questions':state['open_questions']}
    for key in ('design_intent','evaluation_focus'):
        if state[key] is not None and state[key] != {}:
            result[key]=deepcopy(state[key])
    return result
