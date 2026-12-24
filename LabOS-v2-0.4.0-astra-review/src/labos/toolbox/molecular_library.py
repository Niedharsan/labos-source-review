"""Read-only corpus retrieval, with a separate cache for requested local annotations."""
import hashlib
import json
import sqlite3
import os
import subprocess
import sys
import zlib
from pathlib import Path
from urllib.parse import quote


def unpack(value):
    return json.loads(zlib.decompress(value)) if value else []


class MolecularLibrary:
    def __init__(self, path, plannotate_adapter=None):
        self.path = Path(path).expanduser().resolve() if path else None
        self.adapter_path = Path(plannotate_adapter) if plannotate_adapter else None

    def _connect(self):
        if not self.path or not self.path.is_file():
            raise ValueError('Molecular library index is not configured or has not been built')
        connection = sqlite3.connect('file:' + quote(str(self.path)) + '?mode=ro', uri=True, timeout=300)
        connection.row_factory = sqlite3.Row
        try:
            ready = connection.execute("SELECT value FROM info WHERE key='build_report'").fetchone()
        except sqlite3.OperationalError:
            ready = None
        if ready is None:
            connection.close()
            raise ValueError('Molecular library index build is not complete')
        return connection

    @staticmethod
    def _metadata(row):
        return {key: row[key] for key in ('id', 'name', 'source', 'organism', 'type', 'length', 'topology', 'canonical_id')} | {'sequence_available': bool(row['available'])}

    def _record(self, connection, record_id):
        row = connection.execute('SELECT r.*,s.sequence IS NOT NULL AS available,s.annotations FROM records r LEFT JOIN sequences s ON s.hash=r.seqhash WHERE r.id=?', (record_id,)).fetchone()
        if row is None:
            raise ValueError('Unknown molecular record ID')
        return row

    def search_molecular_library(self, query, record_type=None, source=None, limit: int = 20, offset: int = 0):
        """Literal token search; returns metadata only and collapses trusted plasmid aliases."""
        if not 1 <= limit <= 100 or offset < 0:
            raise ValueError('limit must be 1..100 and offset nonnegative')
        if record_type not in (None, 'plasmid', 'part/insert', 'unvalidated'):
            raise ValueError('record_type must be plasmid, part/insert or unvalidated')
        tokens = query.split()
        if not tokens:
            raise ValueError('Provide a name, ID, organism or source search term')
        expression = ' AND '.join('"' + token.replace('"', '""') + '"' for token in tokens)
        conditions = ['r.id IN (SELECT id FROM search WHERE search MATCH ? UNION SELECT id FROM records WHERE id=?)'];args = [expression, query]
        if record_type:
            conditions.append('r.type=?');args.append(record_type)
        if source:
            conditions.append('r.source=?');args.append(source)
        sql = '''SELECT r.*,s.sequence IS NOT NULL AS available FROM records r LEFT JOIN sequences s ON s.hash=r.seqhash WHERE ''' + ' AND '.join(conditions) + ''' GROUP BY coalesce(r.canonical_id,r.id) ORDER BY r.name,r.id LIMIT ? OFFSET ?'''
        with self._connect() as connection:
            results = [self._metadata(row) for row in connection.execute(sql,args+[limit,offset])]
        return {'results': results, 'limit': limit, 'offset': offset, 'sequence_included': False}

    def get_molecular_record(self, record_id):
        """Metadata, provenance and existing annotations; never includes the full sequence."""
        with self._connect() as connection:
            row = self._record(connection,record_id)
            cache = connection.execute('SELECT result FROM annotation_cache WHERE seqhash=? AND topology=?',(row['seqhash'],row['topology'])).fetchone()
            metadata = unpack(row['metadata'])
            return self._metadata(row) | {'sequence_sha256':row['seqhash'],'existing_annotations':unpack(row['annotations']), 'source_metadata':metadata, 'cached_annotation':unpack(cache[0]) if cache else None}

    def get_molecular_sequence(self, record_id):
        """Retrieve the exact uppercase source bases; no circular rotation or strand change."""
        with self._connect() as connection:
            row=self._record(connection,record_id)
            raw=connection.execute('SELECT sequence FROM sequences WHERE hash=?',(row['seqhash'],)).fetchone()
            if not raw or not raw[0]:
                raise ValueError('No validated exact sequence available for this record')
            sequence=zlib.decompress(raw[0]).decode()
            if hashlib.sha256(sequence.encode()).hexdigest()!=row['seqhash']:
                raise ValueError('Stored sequence checksum mismatch')
            return self._metadata(row) | {'sequence':sequence,'sequence_sha256':row['seqhash']}

    def _annotate(self, sequence, topology):
        # Isolate adapter limits/environment from the running LabOS process.
        program = """import importlib.util,json,sys
spec=importlib.util.spec_from_file_location('adapter',sys.argv[1])
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
payload=json.load(sys.stdin)
print(json.dumps(module.annotate_raw_pasted_sequence(payload['sequence'],topology=payload['topology'])))
"""
        environment = dict(os.environ)
        environment.setdefault('PLANNOTATE_MAX_SEQUENCE_BP','200000')
        environment.setdefault('PLANNOTATE_TIMEOUT_SECONDS','600')
        result = subprocess.run([sys.executable,'-c',program,str(self.adapter_path)],
            input=json.dumps({'sequence':sequence,'topology':topology}),text=True,
            capture_output=True,env=environment,timeout=660,check=True)
        return json.loads(result.stdout)

    def annotate_molecular_record(self, record_id):
        """Reuse existing annotations, otherwise run local pLannotate once and cache success."""
        with self._connect() as connection:
            row=self._record(connection,record_id)
            if row['type']!='plasmid':
                raise ValueError('On-demand annotation requires a trusted complete plasmid')
            existing=unpack(row['annotations'])
            if any(f.get('type')!='source' for f in existing):
                return {'record_id':record_id,'status':'existing_annotations','cached':False,'features':existing,'engine':'source','provisional':False}
        # Serialize only annotation cache writes. The underlying corpus is never changed.
        connection=sqlite3.connect(self.path,timeout=300)
        try:
            connection.execute('BEGIN IMMEDIATE')
            hit=connection.execute('SELECT result FROM annotation_cache WHERE seqhash=? AND topology=?',(row['seqhash'],row['topology'])).fetchone()
            if hit:
                return unpack(hit[0]) | {'record_id':record_id,'cached':True}
            if not self.adapter_path or not self.adapter_path.is_file():
                raise ValueError('Local pLannotate adapter is not configured')
            exact=self.get_molecular_sequence(record_id)
            result=self._annotate(exact['sequence'],row['topology'])
            if result.get('status')!='plannotate_completed':
                raise RuntimeError('Local pLannotate did not complete: '+str(result.get('message') or result.get('status')))
            result.update(sequence_sha256=row['seqhash'],topology=row['topology'],coordinates='pLannotate adapter: 1-based inclusive; see feature records',cached=False)
            connection.execute('INSERT INTO annotation_cache VALUES(?,?,?)',(row['seqhash'],row['topology'],zlib.compress(json.dumps(result).encode())))
            connection.commit()
            return result | {'record_id':record_id}
        finally:
            connection.close()
