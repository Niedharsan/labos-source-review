"""Opt-in hash/size telemetry. Never changes requests or stores prompt text.

LABOS_DIAGNOSTICS_FILE selects an append-only JSONL diagnostic file. This is
observability, not an evidence store. Logging failures must not affect science.
"""
import hashlib
import json
import os
from pathlib import Path
import threading
import time


def serial(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


def measure(value):
    text = value if isinstance(value, str) else serial(value)
    data = text.encode('utf-8')
    return {'chars': len(text), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}


def usage_view(usage):
    usage = usage or {}
    raw = usage.get('raw') or {}
    details = usage.get('prompt_tokens_details') or usage.get('input_tokens_details') or {}
    cached = raw.get('cache_read_tokens', details.get('cached_tokens'))
    return {'input_tokens': usage.get('prompt_tokens', usage.get('input_tokens')),
            'output_tokens': usage.get('completion_tokens', usage.get('output_tokens')),
            'total_tokens': usage.get('total_tokens'), 'cached_input_tokens': cached,
            'cache_write_tokens': raw.get('cache_write_tokens'),
            'reasoning_tokens': raw.get('reasoning_tokens', (usage.get('completion_tokens_details') or usage.get('output_tokens_details') or {}).get('reasoning_tokens')),
            'cache_hit_observed': None if cached is None else cached > 0,
            'cache_counts_origin': 'provider/adapter reported; not independently verified'}


class Diagnostics:
    def __init__(self, path=None):
        self.path = Path(path).expanduser() if path else None
        self._lock = threading.RLock()
        self._seen = set()
        self._previous_wire = None
        self._previous_prompt = None
        self._previous_system = None
        self._submitted = {}
        self._previous_evidence = set()
        self.call = 0
        self.session = None

    @classmethod
    def from_env(cls):
        return cls(os.environ.get('LABOS_DIAGNOSTICS_FILE'))

    @property
    def enabled(self):
        return self.path is not None

    def emit(self, kind, **fields):
        if not self.enabled:
            return
        try:
            row = {'diagnostic_version': 1, 'kind': kind, 'session': self.session,
                   'model_call_index': self.call, 'time_ns': time.time_ns(), **fields}
            with self._lock:
                self.path.parent.mkdir(parents=True, exist_ok=True)
                fd = os.open(self.path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
                with os.fdopen(fd, 'a', encoding='utf-8') as stream:
                    stream.write(serial(row) + '\n')
        except Exception:
            pass  # Diagnostic I/O is never a scientific execution failure.

    def request(self, messages, tools, request, effective_instructions=None):
        if not self.enabled:
            return
        try:
            self.call += 1
            rows = []; atoms = {}; evidence = set()
            def walk(value, path):
                if isinstance(value, str) and len(value) >= 64:
                    m = measure(value); atoms.setdefault(m['sha256'], {'chars': m['chars'], 'paths': []})['paths'].append(path)
                    # Tool messages and arguments themselves contain serialized JSON.
                    if value[:1] in ('{', '['):
                        try: walk(json.loads(value), path + '/decoded')
                        except (ValueError, TypeError): pass
                elif isinstance(value, dict):
                    for key, child in value.items(): walk(child, path + '/' + str(key))
                elif isinstance(value, list):
                    for i, child in enumerate(value): walk(child, path + '/' + str(i))
            for i, message in enumerate(messages):
                row = {'index': i, 'role': message['role'], **measure(message)}
                if message['role'] == 'tool':
                    row['call_id'] = message.get('tool_call_id')
                    try:
                        ob = json.loads(message['content']); row['evidence_id'] = ob.get('id')
                        row['tool'] = ob.get('result', {}).get('resource_id', ob.get('action'))
                        row['output'] = measure(ob.get('result', {}).get('output'))
                        if row['evidence_id']: evidence.add(row['evidence_id'])
                    except (ValueError, TypeError, AttributeError): pass
                rows.append(row); walk(message, '/messages/' + str(i))
            walk(tools, '/available_actions')
            system = '\n\n'.join(m['content'] for m in messages if m['role'] == 'system')
            markers = ['\nUniversal tool index', '\nCurrent scientist-authored task contract',
                       '\nCurrent scientist-authored plan', '\nCurrent scientist-owned session notes']
            boundaries = sorted([(system.index(m), m.strip()) for m in markers if m in system])
            sections = []; start = 0; name = 'scientist_instructions'
            for end, next_name in boundaries + [(len(system), '')]:
                sections.append({'section': name, **measure(system[start:end])}); start = end; name = next_name
            # Exact LabOS->bridge wire is observable. Backend cache eligibility is
            # unknown: size thresholds, tokenization and downstream routing are opaque.
            wire = serial(request); prefix = 0
            if self._previous_wire is not None:
                for a, b in zip(wire, self._previous_wire):
                    if a != b: break
                    prefix += 1
            prompt = request.get('prompt', '')
            def common(a, b):
                if b is None: return 0
                n = 0
                for x, y in zip(a, b):
                    if x != y: break
                    n += 1
                return n
            duplicate = [{'sha256': h, **v} for h, v in atoms.items() if len(v['paths']) > 1]
            new = {h for h in atoms if h not in self._seen}
            self.emit('model_request', provider=request.get('provider'), model=request.get('model'),
                      system_sections=sections, messages=rows, available_actions=measure(tools),
                      response_schema=measure(request.get('schema', {})), prompt=measure(prompt),
                      wire=measure(wire), effective_instructions=measure(effective_instructions) if effective_instructions is not None else None,
                      duplicate_string_occurrences=duplicate, duplicate_measurement='decoded atoms >=64 chars; nested views overlap, not additive',
                      new_atom_hashes=sorted(new), carried_atom_hashes=sorted(set(atoms)-new),
                      new_unique_atom_chars=sum(atoms[h]['chars'] for h in new),
                      carried_unique_atom_chars=sum(atoms[h]['chars'] for h in set(atoms)-new),
                      newly_present_evidence_ids=sorted(evidence-self._previous_evidence),
                      carried_evidence_ids=sorted(evidence & self._previous_evidence),
                      cache={'eligibility': 'unknown_backend_policy', 'previous_wire_common_prefix_chars': prefix,
                             'previous_system_common_prefix_chars': common(system, self._previous_system),
                             'previous_prompt_common_prefix_chars': common(prompt, self._previous_prompt),
                             'system_sha256': measure(system)['sha256'],
                             'routing_key_observed': request.get('prompt_cache_key') is not None,
                             'downstream_cache_key': 'not observed at this boundary'})
            self._seen.update(atoms); self._previous_evidence = evidence; self._previous_wire = wire; self._previous_prompt = prompt; self._previous_system = system
        except Exception:
            pass

    def response(self, usage, elapsed_seconds, error_type=None, response=None):
        if not self.enabled: return
        try:
            self.emit('model_response', usage=usage_view(usage), elapsed_seconds=elapsed_seconds, error_type=error_type, response=measure(response) if response is not None else None)
        except Exception: pass

    def submitted(self, call):
        if not self.enabled: return
        try:
            self._submitted[call['id']] = time.monotonic()
            self.emit('tool_submitted', call_id=call['id'], action=call['name'], tool=call.get('arguments', {}).get('resource_id'))
        except Exception: pass

    def tool(self, call, elapsed_seconds, error_type=None):
        if not self.enabled: return
        try:
            self.emit('tool_timing', call_id=call['id'], action=call['name'],
                      tool=call.get('arguments', {}).get('resource_id'),
                      arguments=measure(call.get('arguments', {})), elapsed_seconds=elapsed_seconds, error_type=error_type)
        except Exception: pass

    def observation(self, ob):
        if not self.enabled: return
        try:
            r = ob.get('result', {})
            self.emit('tool_observation', evidence_id=ob['id'], call_id=ob['call_id'],
                      action=ob['action'], tool=r.get('resource_id'), ok=ob.get('ok'),
                      persisted_in='existing Store.events', observation=measure(ob),
                      submission_to_persistence_seconds=(time.monotonic()-self._submitted[ob['call_id']]) if ob['call_id'] in self._submitted else None,
                      arguments=measure(r.get('arguments')), output=measure(r.get('output')),
                      reference_provenance=[{k:v for k,v in p.items() if k in ('reference_id','pointer','evidence_id','call_id')} for p in r.get('reference_provenance', [])],
                      reused_from_call_id=r.get('execution_reused_from_call_id'))
        except Exception: pass
