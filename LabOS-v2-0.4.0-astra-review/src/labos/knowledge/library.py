from hashlib import sha256
from importlib import resources as package_resources
import json
from pathlib import Path
import re
import tomllib
from ..resources import Resource


def hash_bytes(data):
    return sha256(data).hexdigest()


class KnowledgeBase:
    def __init__(self, root=None):
        self.root = Path(root) if root is not None else package_resources.files('labos.knowledge').joinpath('data')
        self.manifest = json.loads(self.root.joinpath('manifest.json').read_text(encoding='utf-8'))
        if self.manifest['schema_version'] != 1:
            raise ValueError('Unsupported knowledge bundle version')
        self.methods = {m['id']: m for m in self.manifest['methods']}
        if len(self.methods) != len(self.manifest['methods']):
            raise ValueError('Duplicate method IDs in knowledge bundle')

    def _file(self, relative):
        if not isinstance(relative, str) or relative.startswith('/') or '..' in Path(relative).parts:
            raise ValueError('Knowledge path must remain within its bundle')
        return self.root.joinpath(relative)

    def _read(self, relative, expected_hash):
        data = self._file(relative).read_bytes()
        if hash_bytes(data) != expected_hash:
            raise ValueError(f'Knowledge source changed without an updated manifest: {relative}')
        return data.decode('utf-8')

    def observation_content(self, row):
        text = self._read(row['report'], row['report_sha256'])
        lines = text.splitlines()
        start, end = row['start_line'], row['end_line']
        if type(start) is not int or type(end) is not int or not 1 <= start <= end <= len(lines):
            raise ValueError('Invalid observation source span')
        excerpt = '\n'.join(lines[start - 1:end]).rstrip() + '\n'
        if hash_bytes(excerpt.encode()) != row['excerpt_sha256']:
            raise ValueError('Observation source span/hash mismatch')
        return ("Scientific reference observation; contextual options, not a required workflow. "
                "The persistent scientist evaluates applicability and source uncertainty.\n\n" + excerpt)

    def validate(self):
        manifest = self.manifest
        counts = {key: len(manifest[key]) for key in ('methods','observations','capabilities','families')}
        if counts != manifest['counts'] or counts != {'methods':36,'observations':860,'capabilities':77,'families':8}:
            raise ValueError('The original 36/860/77/8 baseline is incomplete')
        if [c['id'] for c in manifest['capabilities']] != list(range(1,78)):
            raise ValueError('Original capability identifiers were not retained')
        if len({o['id'] for o in manifest['observations']}) != 860:
            raise ValueError('Duplicate observation IDs')
        for table in manifest['tables']:
            self._read(table['file'],table['sha256'])
        families = {f['id'] for f in manifest['families']}
        for capability in manifest['capabilities']:
            if not set(capability['family_ids']) <= families:
                raise ValueError('Unknown engineering family reference')
        for method in manifest['methods']:
            self._read(method['report'],method['report_sha256'])
            self._read(method['skill_file'],method['skill_sha256'])
            rows = [o for o in manifest['observations'] if o['method_id']==method['id']]
            if [r['number'] for r in rows] != list(range(1,method['observation_count']+1)):
                raise ValueError('Incomplete per-method observations')
        for row in manifest['observations']:
            if row['method_id'] not in self.methods:
                raise ValueError('Unknown observation method')
            self.observation_content(row)
        return counts

    def resources(self):
        result=[]
        corpus=self.manifest['corpus_id']
        source_status=self.manifest['source_status']
        for method in self.manifest['methods']:
            mid=method['id']
            metadata={"corpus_id":corpus,"facet":"overview","method_id":mid,"aliases":method['aliases'],
                "source_report":method['report'],"report_sha256":method['report_sha256'],
                "skill_sha256":method['skill_sha256'],"research_date":method['research_date'],
                "source_status":source_status,"observation_count":method['observation_count'],
                "source_spans":method['sections']}
            result.append(Resource(f'skill.{mid}','skill',f"{method['title']}: mechanism, chemistry, requirements, design constraints, failures, exceptions and evidence",
                tuple(method['aliases']),source=f"corpus:{corpus}/{method['skill_file']}",metadata=metadata,
                content_loader=lambda m=method:self._read(m['skill_file'],m['skill_sha256'])))
        for row in self.manifest['observations']:
            method=self.methods[row['method_id']]
            metadata={"corpus_id":corpus,"facet":"observation","method_id":row['method_id'],
                "number":row['number'],"source_report":row['report'],"report_sha256":row['report_sha256'],
                "start_line":row['start_line'],"end_line":row['end_line'],"excerpt_sha256":row['excerpt_sha256'],
                "source_status":source_status,"bibliography_resource_id":f"skill.{row['method_id']}",
                "reported_fields":list(row['fields']),
                "source_labels":{k:v for k,v in row['fields'].items() if 'source' in k.casefold()}}
            result.append(Resource(row['id'],'skill',f"{method['title']} practical observation {row['number']}: {row['title']}",
                tuple(method['aliases']),source=f"corpus:{corpus}/{row['report']}#L{row['start_line']}-L{row['end_line']}",
                metadata=metadata,search_text=row['search_text'],content_loader=lambda o=row:self.observation_content(o)))
        matrix=next(t for t in self.manifest['tables'] if 'capability_matrix' in t['file'])
        for row in self.manifest['capabilities']:
            content=(f"# Capability {row['id']}: {row['title']}\n\n"
                f"Original category: {row['category']}. Original method examples: {row['original_method_examples']}.\n\n"
                "This is a scientific consideration, not an executable route or an instruction to change a design. "
                "Scientific decisions and comparisons belong to the persistent AI scientist.\n\n"
                f"Engineering family cross-references: {', '.join(row['family_ids'])}.\n"
                f"Related neutral v2 resources: {', '.join(row['related_resource_ids']) or 'No dedicated Phase 2 operation; inspect evidence or use explicit sandbox analysis as appropriate'}.\n"
                f"Coverage: {row['execution_coverage']}. A listed resource is not a claim of wet-lab feasibility or full chemistry coverage.\n"
                "The original legacy implementation-status/planner recommendations are archived, not used for routing.\n")
            result.append(Resource(f"capability.{row['id']:02d}",'skill',row['title'],(row['category'],),
                content=content,source=f"corpus:{corpus}/{matrix['file']}#record-{row['id']}",
                metadata={"corpus_id":corpus,"facet":"capability","capability_id":str(row['id']),
                    "family_ids":row['family_ids'],"related_resource_ids":row['related_resource_ids'],
                    "source_sha256":matrix['sha256'],"decision_owner":row['decision_owner'],
                    "mapping_origin":"v2 engineering cross-reference, not a workflow or source-author completeness claim"}))
        summary=next(t for t in self.manifest['tables'] if 'publication_summary' in t['file'])
        for family in self.manifest['families']:
            ids=family['capability_ids']
            content=(f"# Shared implementation family: {family['title']}\n\n"
                "This groups reusable scientific representations/calculations for engineering. "
                "It does not choose a method, reaction order, or experimental route.\n\n"
                f"Original capability IDs referenced: {', '.join(str(i) for i in ids)}.\n"
                f"Membership origin: {family['membership_origin']}.\n"
                "Inspect individual capability records for related Phase 2 calculations and current gaps. "
                "Do not treat family membership as evidence that a complete simulator exists.\n")
            result.append(Resource(f"family.{family['id']}",'skill',family['title'],(family['id'],),
                content=content,source=f"corpus:{corpus}/{summary['file']}",metadata={"corpus_id":corpus,
                    "facet":"family","family_id":family['id'],"capability_ids":ids,"source_sha256":summary['sha256']}))
        return result


def supplemental_resources(directory):
    """Add scientific knowledge with one SKILL.md; no handlers or graphs allowed."""
    root=Path(directory).expanduser().resolve()
    if not root.is_dir():
        raise ValueError('Supplemental knowledge directory does not exist')
    result=[]
    files=sorted(root.rglob('SKILL.md'))
    if not files:
        raise ValueError('No supplemental SKILL.md files were found')
    for path in files:
        if not path.resolve().is_relative_to(root):
            raise ValueError('Supplemental skill path escapes directory')
        data=path.read_bytes()
        text=data.decode('utf-8')
        match=re.match(r'\A\+\+\+\r?\n(.*?)\r?\n\+\+\+\r?\n(.*)\Z',text,re.S)
        if not match:
            raise ValueError('Supplemental SKILL.md needs TOML frontmatter between +++ lines')
        spec=tomllib.loads(match.group(1))
        if set(spec)-{'id','title','tags','sources','method_id'} or not {'id','title','tags','sources'} <= set(spec):
            raise ValueError('Skill metadata permits only id/title/tags/sources/method_id; no planner or executable fields')
        if not isinstance(spec['id'],str) or not re.fullmatch(r'skill\.[a-z0-9][a-z0-9.-]*',spec['id']):
            raise ValueError('Use a stable skill.<slug> ID')
        if not isinstance(spec['title'],str) or not spec['title'].strip() or not match.group(2).strip():
            raise ValueError('Skill title and scientific content must be nonempty')
        for key in ('tags','sources'):
            if not isinstance(spec[key],list) or not spec[key] or any(not isinstance(x,str) or not x.strip() for x in spec[key]):
                raise ValueError(f'Skill {key} must be a nonempty list of text')
        expected=hash_bytes(data)
        def read(p=path,h=expected):
            current=p.read_bytes()
            if hash_bytes(current)!=h:
                raise ValueError('Supplemental skill changed; reload the catalog to record its new version')
            return current.decode('utf-8')
        metadata={"facet":"overview","source_sha256":expected,"sources":spec['sources'],
                  "source_status":"Operator-supplied scientific reference; external evidence not independently verified"}
        if 'method_id' in spec:
            if not isinstance(spec['method_id'],str) or not spec['method_id'].strip():
                raise ValueError('method_id must be nonempty text')
            metadata['method_id']=spec['method_id']
        result.append(Resource(spec['id'],'skill',spec['title'],tuple(spec['tags']),source=str(path),
                               metadata=metadata,search_text=match.group(2),content_loader=read))
    return result
