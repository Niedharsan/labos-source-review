"""Optional read-only scientific references, with no task-to-skill mapping."""
from importlib import resources as package_resources
from hashlib import sha256
import json
from ..resources import Resource


def resources():
    root=package_resources.files('labos.knowledge').joinpath('data/composable')
    rows=json.loads(root.joinpath('index.json').read_text())
    result=[]
    for row in rows:
        def read(r=row):
            data=root.joinpath(r['file']).read_bytes()
            if sha256(data).hexdigest()!=r['sha256']:
                raise ValueError('Composable skill source/hash mismatch')
            return data.decode('utf-8')
        result.append(Resource(row['id'],'skill',row['description'],source='labos:composable/'+row['file'],
            metadata={'facet':'composable','source_sha256':row['sha256'],
                      'reference_audit':'docs/core-loop-phase2-reference.json',
                      'source_status':'Advisory synthesis of pinned v1 and existing v2 guidance; not independent scientific verification'},
            content_loader=read))
    return result
