"""Session accounting and lossless journal export; no scientific acceptance rules."""
from dataclasses import dataclass, asdict
from .session_state import snapshot


@dataclass(frozen=True)
class Limits:
    max_model_calls:int=100
    max_tool_calls:int=300
    max_repairs:int=20
    max_total_tokens:int=2000000
    max_runtime_seconds:int=3600

    def __post_init__(self):
        if any(type(v) is not int or v<1 for v in asdict(self).values()):
            raise ValueError('Execution limits must be positive integers')


def accounting(events):
    calls=[e['payload'] for e in events if e['kind']=='model_result']
    attempts=sum(e['kind']=='model_call' for e in events)
    return {'model_calls':attempts,'tool_calls':sum(e['kind']=='action' and e['payload']['name']=='execute_resource' for e in events),
        'reused_tool_calls':sum(e['kind']=='observation' and bool(e['payload'].get('result',{}).get('execution_reused_from_call_id')) for e in events),
        'repairs':sum(len(e['payload'].get('repairs',[])) for e in events if e['kind']=='scientist_state'),
        'input_tokens':sum((c.get('usage') or {}).get('prompt_tokens') or 0 for c in calls),
        'output_tokens':sum((c.get('usage') or {}).get('completion_tokens') or 0 for c in calls),
        'total_tokens':sum((c.get('usage') or {}).get('total_tokens') or 0 for c in calls),
        'usage_complete':len(calls)==attempts and all((c.get('usage') or {}).get('total_tokens') is not None for c in calls),
        'runtime_seconds':sum(e['payload'].get('elapsed_seconds',0) for e in events if e['kind']=='runtime_charge')}


def trace(store,sid):
    events=store.events(sid)
    latest_user=max((i for i,e in enumerate(events) if e['kind']=='user'),default=-1)
    finals=[e['payload'] for e in events[latest_user+1:] if e['kind']=='observation' and e['payload'].get('action')=='submit_answer' and e['payload'].get('ok')]
    last=finals[-1]['result'] if finals else None
    return {'schema_version':'labos-scientist-trace-v1','session':sid,'identity':store.identity(sid),
        'state':snapshot(events),'accounting':accounting(events),'events':events,'final_result':last,
        'status':last.get('task_contract',{}).get('status') if last else 'unfinished',
        'success':bool(last and last.get('task_contract',{}).get('status')=='complete'),
        'success_basis':'Scientist-authored completion; no independent biological performance grade'}
