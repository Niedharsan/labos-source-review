import json,time,traceback,subprocess
from pathlib import Path
from labos.provider import provider_from_env
from labos.cli import load_catalog
from labos.store import Store
from labos.runtime import Scientist
from labos.run_policy import Limits,trace
implementation_commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
out=Path('benchmarks/results/il6-runtime-correctness-fixed-2026-10-06')
out.mkdir(exist_ok=False);requests=[]
p=provider_from_env();store=Store(out/'state.sqlite3');sid=store.create(p.identity);started=time.monotonic()
def save(name,value):(out/name).write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n')
class Recording:
 identity=p.identity
 @property
 def last_usage(self):return p.last_usage
 @last_usage.setter
 def last_usage(self,v):p.last_usage=v
 def complete(self,messages,tools):
  row={'call':len(requests)+1,'messages':messages,'tools':tools};requests.append(row);save('requests.json',requests)
  t=time.monotonic();print('Starting model call',row['call'],flush=True)
  try:
   result=p.complete(messages,tools);row['action']=result;return result
  except Exception as e:row['error']=str(e);raise
  finally:
   row['usage']=p.last_usage;row['response']=p.last_response;row['elapsed_seconds']=time.monotonic()-t;save('requests.json',requests)
   print('Finished model call',row['call'],'usage',row['usage'],flush=True)
save('request.json',{'question':'I want IL6 P2A mTurq for zebrafish overexpression. Use restriction cloning','session':sid,'identity':p.identity,'max_model_calls':20,'implementation_commit':implementation_commit,'context':'full','clarifications':'1-2 words, IVT route'})
result=None;turns=[]
try:
 s=Scientist(store,load_catalog(toolbox=True,knowledge=True,workspace=out/'workspace'),Recording(),limits=Limits(max_model_calls=20,max_tool_calls=100,max_total_tokens=1500000))
 message='I want IL6 P2A mTurq for zebrafish overexpression. Use restriction cloning'
 while len(requests)<20:
  result=s.run(sid,message,20-len(requests));turns.append({'user_message':message,'result':result,'calls_so_far':len(requests)})
  save('turns-resumed.json',turns);save('trace.json',store.events(sid));print('TURN RESULT:',json.dumps(result,ensure_ascii=False),flush=True)
  if result['status'] not in ('blocked','waiting_for_user') or len(requests)>=20:break
  message=input('CLARIFICATION REPLY: ').strip()
  if not message or len(message.split())>2:raise ValueError('Clarifications must be 1–2 words')
except BaseException as e:
 result={'status':'error','session':sid,'error':str(e)};traceback.print_exc()
finally:
 p.close();events=store.events(sid);save('trace.json',events);save('training-trace.json',trace(store,sid))
 usage={k:sum((r.get('usage') or {}).get(k) or 0 for r in requests) for k in ('prompt_tokens','completion_tokens','total_tokens')}
 actions=[e['payload'] for e in events if e['kind']=='action'];obs=[e['payload'] for e in events if e['kind']=='observation']
 report={'implementation_commit':implementation_commit,'result':result,'model_calls':len(requests),'usage':usage,'usage_missing_calls':sum(not r.get('usage') for r in requests),'tool_requests':sum(a['name']=='execute_resource' for a in actions),'tool_executions':sum(o.get('ok') and o.get('action')=='execute_resource' and not o.get('result',{}).get('execution_reused_from_call_id') for o in obs),'metadata_requests':sum(a['name'] in ('describe_tools','list_skills','load_skill','read_evidence') for a in actions),'skill_loads':sum(a['name']=='load_skill' for a in actions),'failed_observations':sum(not o.get('ok') for o in obs),'resumed_elapsed_seconds':time.monotonic()-started}
 save('result.json',report);store.db.close();print(json.dumps({k:v for k,v in report.items() if k!='result'}),flush=True)
