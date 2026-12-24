"""Bounded execution of scientist-selected calls; no scientific selection or planning."""
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import threading

MAX_CALLS = 8
MAX_WORKERS = 4


def references(value):
    if isinstance(value, dict):
        if '$result' in value:
            if set(value) != {'$result'} or not isinstance(value['$result'], dict) or set(value['$result']) != {'call_id','pointer'}:
                raise ValueError('Reference must be exactly {$result: {call_id, pointer}}')
            ref=value['$result']
            if not isinstance(ref['call_id'],str) or not isinstance(ref['pointer'],str):
                raise ValueError('Reference IDs and JSON pointers must be strings')
            yield ref
        else:
            for v in value.values():yield from references(v)
    elif isinstance(value,list):
        for v in value:yield from references(v)


def resolve(value, observations):
    if isinstance(value,dict):
        if '$result' in value:
            ref=value['$result'];ob=observations[ref['call_id']]
            if not ob['ok']:raise ValueError('Dependency failed; dependent operation was not executed')
            data=ob['result'];pointer=ref['pointer']
            if pointer and not pointer.startswith('/'):raise ValueError('Use an RFC6901 JSON pointer')
            for token in pointer.split('/')[1:] if pointer else []:
                token=token.replace('~1','/').replace('~0','~')
                if isinstance(data,list):
                    if not token.isdigit() or (len(token)>1 and token.startswith('0')):raise ValueError('Invalid array pointer')
                    data=data[int(token)]
                elif isinstance(data,dict):data=data[token]
                else:raise ValueError('Pointer traverses a scalar')
            return deepcopy(data)
        return {k:resolve(v,observations) for k,v in value.items()}
    if isinstance(value,list):return [resolve(v,observations) for v in value]
    return deepcopy(value)


def needs_judgment(value):
    if isinstance(value,dict):
        if any(value.get(k) for k in ('warnings','warning','errors','error','termination','truncated','requires_judgment','requires_scientific_judgment','ambiguous','needs_decision')):
            return True
        if ('exit_code' in value and value['exit_code'] != 0) or any(
                isinstance(value.get(k),list) and len(value[k])!=1 for k in ('products','candidates','alternatives','records')):
            return True
        return any(needs_judgment(v) for v in value.values())
    return isinstance(value,list) and any(needs_judgment(v) for v in value)



def execution_failed(value):
    """Structural execution status only, never scientific suitability."""
    if isinstance(value,dict):
        if value.get('error') or value.get('errors') or value.get('termination') or value.get('exit_code',0)!=0:
            return True
        return any(execution_failed(v) for v in value.values())
    return isinstance(value,list) and any(execution_failed(v) for v in value)


def warning_provenance(value, pointer=''):
    """Retain exact warning/status fields without copying all molecular data."""
    rows=[]
    if isinstance(value,dict):
        for key,child in value.items():
            path=pointer+'/'+key.replace('~','~0').replace('/','~1')
            if key in ('warnings','warning','errors','error','termination','truncated',
                       'requires_judgment','requires_scientific_judgment','ambiguous','needs_decision','exit_code') and child:
                rows.append({'pointer':path,'value':deepcopy(child)})
            else:rows.extend(warning_provenance(child,path))
    elif isinstance(value,list):
        for i,child in enumerate(value):rows.extend(warning_provenance(child,pointer+'/'+str(i)))
    return rows


def reference_provenance(ref, observation):
    source=observation.get('source_observation',observation)
    result=source.get('result',{})
    return {'reference_id':ref['call_id'],'pointer':ref['pointer'],
        'evidence_id':source.get('id'),'call_id':source.get('call_id'),
        'action':source.get('action'),'ok':source.get('ok'),
        'citation_eligible':source.get('citation_eligible',False),
        'source_tool':result.get('resource_id'),'source':result.get('source'),
        'warnings':warning_provenance(result.get('output'))}

def execute(calls,catalog,invoke,prior_observations=None):
    """All storage stays on the main thread; results retain the input call order."""
    ids=[c['id'] for c in calls]
    if not 1<=len(calls)<=MAX_CALLS or len(set(ids))!=len(ids):raise ValueError('Round requires 1–8 unique call IDs')
    prior=dict(prior_observations or {})
    prior_ids=frozenset(prior)
    if set(ids)&prior.keys():raise ValueError('Current call IDs conflict with prior observations')
    deps={};invalid={}
    for c in calls:
        try:
            deps[c['id']]={r['call_id'] for r in references(c['arguments'].get('arguments',{}))}
            if not deps[c['id']].issubset(set(ids)|prior.keys()):
                raise ValueError('References must name calls in this round or recorded prior tool observations')
        except (ValueError,TypeError) as exc:
            deps[c['id']]=set();invalid[c['id']]=str(exc)
    # Reject the affected graph component while preserving independent valid calls.
    pending=set(ids);seen=set(prior)
    while pending:
        ready={i for i in pending if deps[i]<=seen}
        if not ready:
            for i in pending:invalid[i]='Cyclic tool-output dependencies'
            break
        pending-=ready;seen|=ready
    locks={};results=prior;pending=list(calls)
    def resource_for(c):
        rid=c['arguments'].get('resource_id')
        return catalog.resources.get(rid) if isinstance(rid,str) else None
    for c in calls:
        resource=resource_for(c)
        group=(resource.metadata.get('parallel_group') if resource else None) or 'exclusive'
        locks.setdefault(group,threading.Lock())
    def run(call):
        ob={'call_id':call['id'],'action':call['name']}
        try:
            if call['id'] in invalid:raise ValueError(invalid[call['id']])
            resource=resource_for(call)
            if deps[call['id']]:
                if not resource or not resource.metadata.get('chain_safe'):
                    raise ValueError('Dependent operation requires scientist control; automatic chaining is not enabled for this tool')
                if any(d not in prior_ids and results[d]['ok'] and needs_judgment(results[d]['result']) for d in deps[call['id']]):
                    raise ValueError('Intermediate warnings/ambiguity require scientist judgment; dependent operation was not executed')
            resolved={**call,'arguments':resolve(call['arguments'],results)}
            # Pure/read-only operators opt into parallelism. Shared clients and
            # workspace mutations use a lock; unknown handlers are conservative.
            if resource and resource.metadata.get('parallel_safe') and not resource.metadata.get('parallel_group'):
                output=invoke(resolved)
            else:
                group=(resource.metadata.get('parallel_group') if resource else None) or 'exclusive'
                with locks[group]:output=invoke(resolved)
            if deps[call['id']] and isinstance(output,dict):
                output={**output,'reference_provenance':[reference_provenance(r,results[r['call_id']])
                    for r in references(call['arguments'].get('arguments',{}))]}
            ob.update(ok=True,result=output)
        except Exception as exc:ob.update(ok=False,error=f'{type(exc).__name__}: {exc}')
        return ob
    with ThreadPoolExecutor(max_workers=MAX_WORKERS,thread_name_prefix='labos-tools') as pool:
        while pending:
            ready=[c for c in pending if c['id'] in invalid or deps[c['id']]<=results.keys()]
            parallel=[c for c in ready if resource_for(c) and resource_for(c).metadata.get('parallel_safe')]
            futures=[pool.submit(run,c) for c in parallel]
            for c,f in zip(parallel,futures):results[c['id']]=f.result()
            # Thread-affine/unknown handlers keep their original calling thread.
            for c in ready:
                if c not in parallel:results[c['id']]=run(c)
            pending=[c for c in pending if c not in ready]
    return [results[i] for i in ids]
