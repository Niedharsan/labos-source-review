"""Lossless optional conversation encoding. No evidence selection or execution."""
from copy import deepcopy
import json


def compact(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',', ':'),allow_nan=False)


def original_json(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,allow_nan=False)


def pack(messages,tools):
    """Lift canonical JSON carrier strings into objects; retain every value.

    Only LabOS tool-content and assistant-argument carriers are candidates.
    Scientific strings inside their objects are never recursively interpreted.
    Noncanonical strings (including whitespace/order differences) remain exact.
    """
    data={'conversation':deepcopy([m for m in messages if m['role']!='system']),
          'available_actions':deepcopy(tools)}
    paths=[]
    def lift(parent,key,path):
        text=parent.get(key)
        if not isinstance(text,str):return
        try:
            value=json.loads(text,parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
            if not isinstance(value,(dict,list)) or original_json(value)!=text:return
        except (ValueError,TypeError,OverflowError):return
        parent[key]=value;paths.append(path)
    for i,message in enumerate(data['conversation']):
        if message['role']=='tool':lift(message,'content',f'/conversation/{i}/content')
        if message['role']=='assistant':
            for j,call in enumerate(message.get('tool_calls',[])):
                if isinstance(call.get('function'),dict):
                    lift(call['function'],'arguments',f'/conversation/{i}/tool_calls/{j}/function/arguments')
    if paths:data['encoding']={'format':'labos-json-strings-v1','json_strings':paths}
    return data


def unpack(data):
    result=deepcopy(data)
    metadata=result.pop('encoding',None)
    if metadata is not None:
        if set(metadata)!={'format','json_strings'} or metadata['format']!='labos-json-strings-v1':
            raise ValueError('Unsupported conversation encoding')
        paths=metadata['json_strings']
        if not isinstance(paths,list) or len(paths)!=len(set(paths)):
            raise ValueError('Invalid JSON string pointers')
        for path in paths:
            parts=path.split('/')[1:]
            target=result
            for part in parts[:-1]:target=target[int(part)] if isinstance(target,list) else target[part]
            key=int(parts[-1]) if isinstance(target,list) else parts[-1]
            target[key]=original_json(target[key])
    return result


def prompt(messages,tools,mode='legacy'):
    if mode=='legacy':
        return json.dumps({'conversation':[m for m in messages if m['role']!='system'],
            'available_actions':tools},ensure_ascii=False,sort_keys=True)
    if mode=='compact_json_v1':return compact(pack(messages,tools))
    raise ValueError('Unsupported model-request serialization')
