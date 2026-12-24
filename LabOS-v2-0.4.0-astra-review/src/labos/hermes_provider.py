"""V2 client for the original LabOS Hermes JSON-lines inference bridge.
The existing worker and its authentication/Responses path are reused unchanged.
"""
from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path
import queue
import shlex
import subprocess
import threading
import time
import uuid
from jsonschema import Draft202012Validator


def hermes_python(cli_path, seen=()):
    """Resolve the interpreter using the original HermesCliAgentProvider rules."""
    executable=Path(cli_path).expanduser().resolve(strict=True)
    for candidate in (executable.with_name('python'),executable.with_name('python3'),executable.with_name('python.exe')):
        if candidate.is_file() and os.access(candidate,os.X_OK):
            return str(candidate)
    lines=executable.read_text(encoding='utf-8',errors='ignore').splitlines()
    if executable not in seen:
        for line in lines[1:]:
            try:
                command=shlex.split(line,comments=True)
            except ValueError:
                continue
            if len(command)>=2 and command[0]=='exec':
                target=Path(command[1]).expanduser()
                if target.is_absolute() and target.is_file():
                    try:
                        return hermes_python(target,(*seen,executable))
                    except (OSError,ValueError):
                        pass
    if lines and lines[0].startswith('#!'):
        command=shlex.split(lines[0][2:].strip())
        if command and Path(command[0]).is_file() and os.access(command[0],os.X_OK):
            return command[0]
    raise ValueError('Cannot resolve Hermes Python from its CLI wrapper')


def action_schema(tools):
    """Serialize only currently available v2 actions; no biology routing."""
    by_name={t['function']['name']:t['function'] for t in tools}
    if 'answer' in by_name.get('submit_answer',{}).get('parameters',{}).get('properties',{}):
        answer_params=by_name['submit_answer']['parameters']['properties']
        state={k:deepcopy(answer_params[k]) for k in ('task_contract','plan','plan_updates','working_plan','scientist_state') if k in answer_params}
        call={'type':'object','additionalProperties':False,
              'properties':{'tool':{'type':'string','enum':[n for n in by_name if n not in ('submit_answer','ask_user')]},
                            'arguments':{'type':'object'},'id':{'type':'string','minLength':1},'plan_step':{'type':'string','minLength':1}},
              'required':['tool','arguments']}
        tool_turn={'type':'object','additionalProperties':False,
                   'properties':{'tool_calls':{'type':'array','minItems':1,'maxItems':8,'items':call},**state},
                   'required':['tool_calls']}
        answer_turn={'type':'object','additionalProperties':False,
                     'properties':deepcopy(answer_params),'required':['answer']}
        choices=[tool_turn,answer_turn]
        if 'ask_user' in by_name:
            choices.append({'type':'object','additionalProperties':False,
                'properties':{'ask_user':{'type':'string','minLength':1},**state},'required':['ask_user']})
        if 'plan' in state:
            choices.append({'type':'object','additionalProperties':False,'properties':state,
                'anyOf':[{'required':[k]} for k in ('plan','plan_updates','working_plan','scientist_state') if k in state]})
        schema={'oneOf':choices}
        Draft202012Validator.check_schema(schema)
        return schema
    choices=[]
    names=set()
    for tool in tools:
        if tool.get('type')!='function':
            raise ValueError('Scientist actions must be function schemas')
        function=tool['function']
        name=function['name']
        if name in names:
            raise ValueError('Duplicate scientist action name')
        names.add(name)
        choices.append({'type':'object','additionalProperties':False,
                        'properties':{'name':{'const':name},'arguments':deepcopy(function['parameters'])},
                        'required':['name','arguments']})
    if not choices:
        raise ValueError('At least one scientist action is required')
    single={'oneOf':choices}
    children=deepcopy([c for c in choices if c['properties']['name']['const']=='execute_resource'])
    for child in children:
        child['properties']['id']={'type':'string','minLength':1}
        child['required'].append('id')
    schema={'oneOf':[single,{'type':'object','additionalProperties':False,
        'properties':{'calls':{'type':'array','minItems':1,'maxItems':8,'items':{'oneOf':children}}},
        'required':['calls']}]} if children else single
    Draft202012Validator.check_schema(schema)
    return schema


class HermesCliAgentProvider:
    def __init__(self,cli_path,bridge_path,model='gpt-6.3-astra',timeout=180,max_output_tokens=8192,
                 egress_allowed_classes='external_action',egress_allowed_hosts='',
                 cache_routing=False,cache_operator='local',serialization_mode='legacy'):
        if model!='gpt-6.3-astra':
            raise ValueError('This project pins the user-selected Codex model gpt-6.3-astra')
        if isinstance(timeout,bool) or not isinstance(timeout,(int,float)) or timeout<=0:
            raise ValueError('Hermes timeout must be positive')
        if type(max_output_tokens) is not int or max_output_tokens<=0:
            raise ValueError('Hermes output budget must be a positive integer')
        self.cli_path=str(Path(cli_path).expanduser().resolve(strict=True))
        self.python=hermes_python(self.cli_path)
        self.bridge_path=Path(bridge_path).expanduser().resolve(strict=True)
        if not self.bridge_path.is_file():
            raise ValueError('Original Hermes bridge must be an existing file')
        self.bridge_hash=sha256(self.bridge_path.read_bytes()).hexdigest()
        self.model,self.timeout,self.max_output_tokens=model,timeout,max_output_tokens
        self.egress_allowed_classes,self.egress_allowed_hosts=egress_allowed_classes,egress_allowed_hosts
        from .diagnostics import Diagnostics
        self.diagnostics = Diagnostics.from_env()
        self.last_usage,self.last_response=None,None
        self._process=None
        self._reader=None
        self._lines=None
        self._lock=threading.Lock()
        self._counter=0
        if type(cache_routing) is not bool:
            raise ValueError('cache_routing must be a boolean')
        if serialization_mode not in ('legacy','compact_json_v1'):
            raise ValueError('Unsupported model-request serialization')
        self.serialization_mode=serialization_mode
        self.cache_routing=cache_routing
        self.cache_operator=cache_operator
        self.cache_session=None
        self.cache_policy=None

    def bind_cache_scope(self, session, policy):
        self.cache_session=session
        self.cache_policy=sha256(policy.encode()).hexdigest()

    def cache_key(self):
        if not self.cache_routing:
            return None
        if not self.cache_session or not self.cache_policy:
            raise ValueError('Cache routing requires an explicitly bound scientist session')
        scope=json.dumps([self.model,self.cache_policy,self.cache_operator,self.cache_session],separators=(',', ':'))
        return 'labos-v1-'+sha256(scope.encode()).hexdigest()

    @property
    def identity(self):
        return {'provider':'hermes_cli','cli_provider':'openai-codex','model':self.model,
                'bridge_path':str(self.bridge_path),'bridge_sha256':self.bridge_hash,
                **({'serialization_mode':self.serialization_mode} if self.serialization_mode!='legacy' else {})}

    def _stop(self):
        process,self._process=self._process,None
        if process is not None:
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=1)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=1)
            for stream in (process.stdin,process.stdout):
                if stream is not None:
                    stream.close()
        if self._reader is not None:
            self._reader.join(timeout=1)
            self._reader=None

    def close(self):
        with self._lock:
            self._stop()

    def _start(self):
        if sha256(self.bridge_path.read_bytes()).hexdigest()!=self.bridge_hash:
            raise ValueError('Hermes bridge changed; create/review a new provider configuration')
        if self._process is not None and self._process.poll() is None:
            return
        self._stop()
        env={**os.environ,'LABOS_RESOLVED_EGRESS_CLASSES':self.egress_allowed_classes,
             'LABOS_RESOLVED_EGRESS_HOSTS':self.egress_allowed_hosts}
        self._process=subprocess.Popen([self.python,str(self.bridge_path),'--serve'],stdin=subprocess.PIPE,
                                       stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1,env=env)
        self._lines=queue.Queue()
        output=self._process.stdout
        lines=self._lines
        def read():
            try:
                while True:
                    line=output.readline(10_000_001)
                    if not line:
                        lines.put(None)
                        return
                    if len(line)>10_000_000:
                        lines.put(ValueError('Hermes response line exceeds the size limit'))
                        return
                    lines.put(line)
            except Exception as exc:
                lines.put(exc)
        self._reader=threading.Thread(target=read,daemon=True)
        self._reader.start()

    def complete(self,messages,tools):
        schema=action_schema(tools)
        system='\n\n'.join(m['content'] for m in messages if m['role']=='system')
        # Retain exact history, roles, call IDs and tool observations as JSON data.
        # The original bridge uses a system/prompt/schema interface with tools=None.
        from .serialization import prompt as serialize_prompt
        prompt=serialize_prompt(messages,tools,self.serialization_mode)
        with self._lock:
            self.last_usage,self.last_response=None,None
            self._start()
            self._counter+=1
            request={'_request_id':self._counter,'provider':'openai-codex','model':self.model,
                     'system':system,'prompt':prompt,'schema':schema,'timeout_seconds':self.timeout,
                     'max_output_tokens':self.max_output_tokens}
            key=self.cache_key()
            if key is not None:
                request['prompt_cache_key']=key
            if key is not None or self.diagnostics.path:
                request['cache_observability']=True
            self.diagnostics.request(messages, tools, request)
            diagnostic_started = time.monotonic()
            diagnostic_error = None
            try:
                self._process.stdin.write(json.dumps(request,ensure_ascii=False)+'\n')
                self._process.stdin.flush()
                deadline=time.monotonic()+self.timeout+10
                while True:
                    remaining=deadline-time.monotonic()
                    if remaining<=0:
                        raise TimeoutError('Original Hermes bridge timed out; request is not replayed')
                    try:
                        line=self._lines.get(timeout=remaining)
                    except queue.Empty:
                        raise TimeoutError('Original Hermes bridge timed out; request is not replayed') from None
                    if line is None:
                        raise RuntimeError('Original Hermes bridge exited before a response; request is not replayed')
                    if isinstance(line,Exception):
                        raise line
                    try:
                        envelope=json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    if not isinstance(envelope,dict) or envelope.get('_request_id')!=self._counter:
                        continue
                    self.last_response=envelope
                    if envelope.get("cache_observation") is not None:
                        self.diagnostics.emit("codex_responses_cache", observation=envelope["cache_observation"])
                    usage=envelope.get('usage') or {}
                    self.last_usage={'prompt_tokens':usage.get('input_tokens'),'completion_tokens':usage.get('output_tokens'),
                                     'total_tokens':usage.get('total_tokens'),'raw':usage}
                    if envelope.get('bridge_error'):
                        raise RuntimeError('Original Hermes bridge failed ('+str(envelope.get('error_type','unknown'))+')')
                    if envelope.get('provider')!='openai-codex' or envelope.get('model')!=self.model:
                        raise ValueError('Hermes returned a different provider/model; output rejected')
                    if envelope.get('agent_loop_enabled') is not False or envelope.get('tools_enabled') is not False:
                        raise ValueError('Hermes envelope must report no agent loop and no Hermes tools')
                    if envelope.get('logical_calls')!=1:
                        raise ValueError('Hermes bridge must report exactly one logical request')
                    action=json.loads(envelope['response'])
                    Draft202012Validator(schema).validate(action)
                    if any(k in action for k in ('tool_calls','answer','plan','plan_updates','working_plan','scientist_state','ask_user')):
                        return action
                    if 'calls' in action:
                        return action['calls']
                    return {'id':str(uuid.uuid4()),'name':action['name'],'arguments':action['arguments']}
            except Exception as exc:
                diagnostic_error = type(exc).__name__
                # Fail closed. No JSON-repair call, fallback request or write replay.
                self._stop()
                raise
            finally:
                self.diagnostics.response(self.last_usage, time.monotonic()-diagnostic_started, diagnostic_error, response=(self.last_response or {}).get("response"))
