"""Scientist-authored ordered notes; no tool selection or biological dependencies."""
from copy import deepcopy
from jsonschema import Draft202012Validator

STATUSES=['pending','in_progress','completed','blocked','failed','skipped']
TEXT={'type':'string','minLength':1}
FIELDS={'id':TEXT,'description':TEXT,'status':{'type':'string','enum':STATUSES},
        'depends_on':{'type':'array','items':TEXT,'uniqueItems':True}}
PLAN_SCHEMA={'type':'array','items':{'type':'object','additionalProperties':False,
    'properties':FIELDS,'required':['id','description']}}
UPDATES_SCHEMA={'type':'array','items':{'type':'object','additionalProperties':False,
    'properties':{**FIELDS,'remove':{'type':'boolean'},'position':{'type':'integer','minimum':0}},'required':['id']}}


def latest(events):
    return next((deepcopy(e['payload']) for e in reversed(events) if e['kind']=='task_plan'),None)


def revise(current,plan=None,updates=None):
    steps=deepcopy(current['steps']) if current else []
    if plan is not None:
        Draft202012Validator(PLAN_SCHEMA).validate(plan);steps=deepcopy(plan)
    if updates is not None:
        Draft202012Validator(UPDATES_SCHEMA).validate(updates)
        for patch in updates:
            step=next((s for s in steps if s['id']==patch['id']),None)
            if patch.get('remove'):
                if step is not None:steps.remove(step)
                continue
            if step is None:
                if 'description' not in patch:raise ValueError('A new plan step needs its scientist-authored description')
                step={'id':patch['id']};steps.append(step)
            step.update({k:deepcopy(v) for k,v in patch.items() if k in FIELDS})
            if 'position' in patch:
                steps.remove(step);steps.insert(patch['position'],step)
    Draft202012Validator(PLAN_SCHEMA).validate(steps)
    if len({s['id'] for s in steps})!=len(steps):raise ValueError('Plan step IDs must be unique')
    for step in steps:
        step.setdefault('status','pending');step.setdefault('depends_on',[])
    return {'steps':steps}


def unresolved(plan,step_id):
    """Block only explicitly named dependencies with explicitly unresolved status."""
    steps={s['id']:s for s in (plan or {}).get('steps',[])}
    step=steps.get(step_id)
    if step is None:return []
    return [d for d in step['depends_on'] if d in steps and steps[d]['status'] in
            ('pending','in_progress','blocked','failed')]


def render(plan):
    return '\n'.join(f"{i}. {s['id']} — {s['status']} — {s['description']}"+
        (' [depends on '+','.join(s['depends_on'])+']' if s['depends_on'] else '')
        for i,s in enumerate(plan['steps'],1)) or '(no current steps)'
