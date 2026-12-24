"""Held-out mechanical checks and comparison reports, not a semantic gate."""
import json
from pathlib import Path
from .suite import DIMENSIONS


def safe_file(workspace,relative):
    root=Path(workspace).resolve()
    path=(root/relative).resolve()
    if not path.is_relative_to(root):
        raise ValueError('Artifact escapes benchmark workspace')
    return path


def artifacts(case,workspace):
    result=[]
    for check in case['oracle'].get('checks',[]):
        path=safe_file(workspace,check['path'])
        passed=False
        error=None
        try:
            if check['kind']=='fasta_sequence':
                # Independent simple parser; require exactly one named FASTA record.
                text=path.read_text()
                lines=text.splitlines()
                if not lines or not lines[0].startswith('>') or sum(l.startswith('>') for l in lines)!=1:
                    raise ValueError('Expected one FASTA record')
                actual=''.join(lines[1:])
                passed=actual==check['expected']
            else:
                raise ValueError('Unknown oracle check')
        except (OSError,ValueError) as exc:
            error=str(exc)
        result.append({'kind':check['kind'],'path':check['path'],'passed':passed,'error':error})
    return result


def measure(events,requests):
    actions=[e['payload'] for e in events if e['kind']=='action']
    observations=[e['payload'] for e in events if e['kind']=='observation']
    failed=[o for o in observations if not o.get('ok')]
    usage=[r.get('usage') for r in requests]
    def summed(key):
        values=[u.get(key) if isinstance(u,dict) else None for u in usage]
        return sum(values) if values and all(type(v) is int and v>=0 for v in values) else None
    return {'inference_calls':len(requests),'tool_calls':sum(a['name']=='execute_resource' for a in actions),
            'retrieval_calls':sum(a['name']=='retrieve_resources' for a in actions),
            'skill_loads':sum(a['name']=='load_skill' for a in actions),
            'skill_list_calls':sum(a['name']=='list_skills' for a in actions),
            'answer_attempts':sum(a['name']=='submit_answer' for a in actions),
            'failed_observations':len(failed),'schema_or_routing_failures':sum(
                any(term in o.get('error','') for term in ('ValidationError','not in current retrieved','Unknown action','Unknown retrieval','requires','Expected')) for o in failed),
            'transport_or_serialization_failures':sum(bool(r.get('error')) for r in requests),
            'request_message_characters':sum(r['message_characters'] for r in requests),
            'request_tool_schema_characters':sum(r['tool_schema_characters'] for r in requests),
            'maximum_context_characters':max((r['message_characters'] for r in requests),default=0),
            'prompt_tokens':summed('prompt_tokens'),'completion_tokens':summed('completion_tokens'),
            'token_usage_complete':bool(usage) and all(isinstance(u,dict) and type(u.get('prompt_tokens')) is int and type(u.get('completion_tokens')) is int for u in usage),
            'provider_seconds':sum(r['seconds'] for r in requests)}


def validate_reviews(rows,runs):
    """Expert scores need a named reviewer and a matched trace hash; no invented scores."""
    lookup={r['run_id']:r for r in runs}
    seen=set()
    for row in rows:
        key=(row['run_id'],row['dimension'])
        if key in seen or row['dimension'] not in DIMENSIONS:
            raise ValueError('Duplicate/unknown review dimension')
        seen.add(key)
        run=lookup.get(row['run_id'])
        if run is None or row['trace_sha256']!=run['trace_sha256']:
            raise ValueError('Review must match an actual run trace')
        if not isinstance(row.get('reviewer'),str) or not row['reviewer'].strip() or not isinstance(row.get('rationale'),str) or not row['rationale'].strip():
            raise ValueError('Review needs reviewer attribution and rationale')
        if row['score'] is not None and (type(row['score']) is not int or row['score'] not in (0,1,2)):
            raise ValueError('Expert scores are 0 (fail), 1 (partial), 2 (pass), or null (not applicable)')
        if row['score'] is None and not row.get('not_applicable_reason'):
            raise ValueError('Not applicable dimensions need a reason')
    return rows


def comparison(suite,runs,reviews=(),systems=('labos-v2','old-labos','biomni')):
    validate_reviews(reviews,runs)
    supported=('labos-v2','old-labos','biomni')
    if not systems or len(set(systems))!=len(systems) or any(s not in supported for s in systems):
        raise ValueError('Select unique supported comparison systems')
    lookup={c['id']:c for c in suite['cases']}
    if len({r['run_id'] for r in runs})!=len(runs):
        raise ValueError('Duplicate benchmark run IDs')
    for run in runs:
        if run['system'] not in supported or run['case_id'] not in lookup or run['case_sha256']!=lookup[run['case_id']]['case_sha256']:
            raise ValueError('Run must match a supported system and suite case/hash')
    cells=[]
    for case in suite['cases']:
        cell={'case_id':case['id'],'case_sha256':case['case_sha256'],'systems':{}}
        for system in systems:
            found=[r for r in runs if r['system']==system and r['case_id']==case['id'] and r['case_sha256']==case['case_sha256'] and r.get('run_type')=='live']
            cell['systems'][system]={'status':'available' if found else 'not_run','runs':found}
        cells.append(cell)
    matched=sum(all(c['systems'][s]['status']=='available' for s in systems) for c in cells)
    # Scores require all three complete matched live runs under comparable conditions.
    # Even a complete table is not sufficient automatic authority to retire old code.
    return {'suite_id':suite['suite_id'],'case_count':len(cells),'selected_systems':list(systems),'matched_selected_system_cases':matched,
            'matched_three_system_cases':matched if set(systems)==set(supported) else None,
            'cells':cells,'expert_reviews':list(reviews),
            'comparability_status':'Matched case IDs alone do not establish comparable model identities, resources, budgets or human intervention; review conditions before comparing scores','retirement_ready':False,
            'retirement_reason':'No automatic retirement: require matched live conditions, expert scientific review and demonstrated improvement before retiring legacy orchestration.',
            'historical_and_fixture_runs_excluded_from_live_comparison':[r['run_id'] for r in runs if r.get('run_type')!='live']}
