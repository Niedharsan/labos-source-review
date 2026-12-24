"""Runs the actual v2 Scientist; evaluation never feeds oracle answers back to it."""
from hashlib import sha256
import json
from pathlib import Path
import time
import uuid
from ..cli import load_catalog
from ..runtime import Scientist
from ..store import Store, encode
from .evaluate import artifacts, measure


class MeasuredProvider:
    def __init__(self,provider):
        self.provider=provider
        self.requests=[]

    @property
    def identity(self):
        return self.provider.identity

    def complete(self,messages,tools):
        row={'message_characters':len(encode(messages)),'tool_schema_characters':len(encode(tools)),
             'usage':None,'error':None}
        start=time.monotonic()
        try:
            result=self.provider.complete(messages,tools)
            row['usage']=getattr(self.provider,'last_usage',None)
            return result
        except Exception as exc:
            row['error']=f'{type(exc).__name__}: {exc}'
            raise
        finally:
            row['usage']=getattr(self.provider,'last_usage',None)
            row['response']=getattr(self.provider,'last_response',None)
            row['seconds']=time.monotonic()-start
            self.requests.append(row)


def run_case(case,output,provider,max_steps=12,image='labos-science:phase2',repeat=1,run_type='live'):
    if run_type not in ('live','scripted-fixture'):
        raise ValueError('Unknown benchmark run type')
    directory=Path(output)/f"{case['id']}-{repeat}-{uuid.uuid4().hex[:8]}"
    directory.mkdir(parents=True,exist_ok=False)
    store=Store(directory/'state.sqlite3')
    measured=MeasuredProvider(provider)
    sid=store.create(measured.identity)
    workspace=directory/'workspace'
    scientist=Scientist(store,load_catalog(toolbox=True,knowledge=True,workspace=workspace,image=image),measured)
    phases=[]
    interrupted=None
    started=time.monotonic()
    try:
        messages=[{'message':case['prompt'],'inputs':case['inputs']},*case['followups']]
        for message in messages:
            # No oracle, expected artifact, or human rubric enters scientist context.
            prompt=message['message']+'\n\nSupplied inputs:\n'+json.dumps(message['inputs'],ensure_ascii=False,indent=2)
            phases.append(scientist.run(sid,prompt,max_steps))
    except KeyboardInterrupt as exc:
        interrupted=exc
        phases.append({'status':'paused','reason':'Operator interrupted; in-flight inference outcome may be unknown. No automatic replay.'})
    except Exception as exc:
        phases.append({'status':'error','error':f'{type(exc).__name__}: {exc}'})
    finally:
        events=store.events(sid)
        store.db.close()
        close=getattr(provider,"close",None)
        if close:
            close()
    trace={'session':sid,'events':events,'requests':measured.requests,'phases':phases}
    trace_bytes=(json.dumps(trace,ensure_ascii=False,indent=2)+'\n').encode()
    (directory/'trace.json').write_bytes(trace_bytes)
    result={'run_id':directory.name,'system':'labos-v2','run_type':run_type,'case_id':case['id'],
            'case_sha256':case['case_sha256'],'identity':measured.identity,'repeat':repeat,
            'condition':{'max_steps_per_phase':max_steps,'sandbox_image':image,
                         'think':getattr(provider,'think',None),'max_output_tokens_requested':getattr(provider,'max_output_tokens',None),'max_tokens':getattr(provider,'max_tokens',None),'temperature':getattr(provider,'temperature',None)},
            'status':phases[-1]['status'],'phases':[p['status'] for p in phases],
            'trace_sha256':sha256(trace_bytes).hexdigest(),'elapsed_seconds':time.monotonic()-started,
            'metrics':measure(events,measured.requests),'artifact_checks':artifacts(case,workspace),
            'scientific_scores':None,'scientific_review_status':'requires expert review',
            'sequence_fixture_status':'synthetic' if case['category']=='hypothesis-recovery' else 'as declared by case'}
    (directory/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    if interrupted is not None:
        raise interrupted
    return result


def import_external(case,system,trace_path,result_path,identity,conditions,output):
    """Import genuine matching runs; the operator must identify origin and conditions."""
    if system not in ('old-labos','biomni'):
        raise ValueError('External system must be old-labos or biomni')
    trace_path=Path(trace_path)
    result=json.loads(Path(result_path).read_text())
    if result.get('case_sha256')!=case['case_sha256'] or result.get('case_id')!=case['id']:
        raise ValueError('External result must identify the exact benchmark case and hash')
    if result.get('run_type')!='live' or result.get('status') not in ('complete','paused','error'):
        raise ValueError('Only actual identified live runs can populate a comparison cell')
    if not identity or not conditions:
        raise ValueError('External model identity and execution conditions are required')
    data=trace_path.read_bytes()
    trace=json.loads(data)
    if not isinstance(trace,(dict,list)) or not trace:
        raise ValueError('External trace must be nonempty JSON')
    directory=Path(output)/f"{system}-{case['id']}-{uuid.uuid4().hex[:8]}"
    directory.mkdir(parents=True,exist_ok=False)
    (directory/'trace.json').write_bytes(data)
    row={**result,'system':system,'run_id':directory.name,'identity':identity,'condition':conditions,
         'trace_sha256':sha256(data).hexdigest(),'scientific_review_status':'requires expert review'}
    (directory/'result.json').write_text(json.dumps(row,indent=2)+'\n')
    return row
