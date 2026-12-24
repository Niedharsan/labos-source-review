"""Scientist-authored task state; structural checks only, no biology or workflow."""
from jsonschema import Draft202012Validator

SCHEMA = {'type': 'object', 'additionalProperties': False, 'properties': {
    'task_type': {'type': 'string', 'minLength': 1},
    'goal': {'type': 'string', 'minLength': 1},
    'required_deliverables': {'type': 'array', 'items': {
        'type': 'object', 'additionalProperties': False,
        'properties': {'description': {'type': 'string', 'minLength': 1},
                       'status': {'type': 'string', 'enum': ['pending', 'complete']}},
        'required': ['description', 'status']}},
    'done_when': {'type': 'array', 'items': {'type': 'string', 'minLength': 1}},
    'unresolved_blockers': {'type': 'array', 'items': {'type': 'string', 'minLength': 1}},
    'status': {'type': 'string', 'enum': ['in_progress', 'blocked', 'complete']}},
    'required': ['task_type', 'goal', 'required_deliverables', 'done_when', 'unresolved_blockers', 'status']}


def validate(contract):
    errors = list(Draft202012Validator(SCHEMA).iter_errors(contract))
    if errors:
        raise ValueError('Invalid scientist task contract: ' + errors[0].message)
    if contract['status'] == 'complete' and (contract['unresolved_blockers'] or
            any(d['status'] != 'complete' for d in contract['required_deliverables'])):
        raise ValueError('status=complete conflicts with unfinished required deliverables or unresolved blockers')
    return contract


def latest(events):
    return next((e['payload'] for e in reversed(events) if e['kind'] == 'task_contract'), None)
