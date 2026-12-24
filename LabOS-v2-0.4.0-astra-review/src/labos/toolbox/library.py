"""Neutral reads of existing LabOS tables; no ORM startup, migrations or selection."""
from contextlib import contextmanager
from datetime import date, datetime
import hashlib
import os
from pathlib import Path
import shlex
import sqlite3
from urllib.parse import urlparse
from .validation import integer

# These are the existing backend/app/models/__init__.py tables and fields.
TABLES = {
    'plasmid': ('plasmids', ('name', 'notes', 'marker', 'origin')),
    'sequence': ('sequence_records', ('name', 'aliases', 'tags', 'notes', 'organism', 'species')),
    'component': ('plasmid_components', ('name', 'display_name', 'category', 'function', 'tags', 'notes')),
    'feature': ('sequence_features', ('label', 'aliases', 'feature_type', 'notes')),
    'enzyme': ('enzymes', ('name', 'recognition_sequence', 'tags', 'notes')),
    'primer': ('primers', ('name', 'target_name', 'purpose', 'tags', 'notes')),
    'oligo': ('oligos', ('name', 'oligo_type', 'metadata_json')),
    'reagent': ('reagents', ('name', 'reagent_type', 'notes')),
}


def database_url(env_file=None):
    """Reuse an operator-named existing env file, without copying its credentials."""
    if os.environ.get('LABOS_LIBRARY_DATABASE_URL'):
        return os.environ['LABOS_LIBRARY_DATABASE_URL']
    if not env_file:
        return None
    # Only this one existing setting is read; no original app or settings startup.
    for line in Path(env_file).expanduser().read_text().splitlines():
        line = line.strip()
        if line.startswith('export '):
            line = line[7:]
        key, sep, value = line.partition('=')
        if sep and key.strip() == 'DATABASE_URL':
            values = shlex.split(value, comments=True)
            if len(values) != 1:
                raise ValueError('DATABASE_URL must be one literal value')
            return values[0]
    raise ValueError('Configured existing env file has no DATABASE_URL')


def serializable(row):
    result = dict(row)
    for key, value in result.items():
        if isinstance(value, (date, datetime)):
            result[key] = value.isoformat()
    return result


class LabLibrary:
    def __init__(self, url):
        self.url = url.replace('postgresql+psycopg://', 'postgresql://', 1) if url else None
        if self.url and urlparse(self.url).scheme not in ('postgresql', 'sqlite'):
            raise ValueError('Library requires an existing PostgreSQL database or read-only SQLite fixture')

    @contextmanager
    def connection(self):
        if not self.url:
            raise ValueError('Lab library is not configured; no external source was selected')
        if self.url.startswith('sqlite:///'):
            path = Path(self.url.removeprefix('sqlite:///')).resolve(strict=True)
            conn = sqlite3.connect(path.as_uri() + '?mode=ro', uri=True)
            conn.row_factory = sqlite3.Row
            conn.execute('PRAGMA query_only=ON')
        else:
            import psycopg
            from psycopg.rows import dict_row
            # Applied at connection startup, before any table query.
            conn = psycopg.connect(self.url, row_factory=dict_row, connect_timeout=5,
                options='-c default_transaction_read_only=on -c statement_timeout=10000')
            conn.read_only = True
        try:
            yield conn
        finally:
            conn.rollback()
            conn.close()

    def _rows(self, sql, params=()):
        with self.connection() as conn:
            if isinstance(conn, sqlite3.Connection):
                sql = sql.replace('%s', '?')
            return [serializable(r) for r in conn.execute(sql, params).fetchall()]

    @staticmethod
    def _type(item_type):
        if item_type not in TABLES:
            raise ValueError('Unknown library item_type; use ' + ', '.join(TABLES))
        return TABLES[item_type]

    @staticmethod
    def _metadata(row):
        return {k: v for k, v in row.items() if k not in ('sequence', 'extracted_sequence_cache')}

    def search_library(self, query, item_type='plasmid', limit=20, offset=0):
        if not isinstance(query, str):
            raise ValueError('query must be literal text; empty text lists the requested type')
        integer(limit, 'limit', 1, 100)
        integer(offset, 'offset', 0, 1_000_000)
        table, fields = self._type(item_type)
        # Literal substring search. No synonym expansion, ranking, filters or selection.
        pattern = '%' + query.lower().replace('\\', '\\\\').replace('%', '\\%').replace('_', '\\_') + '%'
        where = ' OR '.join(f"LOWER(CAST({f} AS TEXT)) LIKE %s ESCAPE '\\'" for f in fields)
        rows = self._rows(f'SELECT * FROM {table} WHERE ({where}) ORDER BY id LIMIT %s OFFSET %s',
                          (*([pattern] * len(fields)), limit + 1, offset))
        return {'source': 'lab_library', 'query': query, 'item_type': item_type,
                'items': [self._metadata(r) for r in rows[:limit]], 'has_more': len(rows) > limit,
                'offset': offset, 'ordering': 'stored id ascending; no suitability ranking',
                'provenance': {'table': table, 'read_only': True}}

    def get_library_item(self, item_type, item_id: int):
        integer(item_id, 'item_id', 1)
        table, _ = self._type(item_type)
        rows = self._rows(f'SELECT * FROM {table} WHERE id=%s', (item_id,))
        if not rows:
            raise ValueError('Library item not found')
        return {'source': 'lab_library', 'item_type': item_type, 'item': self._metadata(rows[0]) if item_type == 'sequence' else rows[0],
                'provenance': {'table': table, 'item_id': item_id, 'read_only': True}}

    def get_sequence(self, sequence_id):
        integer(sequence_id, 'sequence_id', 1)
        rows = self._rows('SELECT * FROM sequence_records WHERE id=%s', (sequence_id,))
        if not rows:
            raise ValueError('Stored sequence not found')
        row = rows[0]
        return {'source': 'lab_library', 'record': row,
                'provenance': {'table': 'sequence_records', 'sequence_id': sequence_id,
                    'sequence_sha256': hashlib.sha256(row['sequence'].encode()).hexdigest(), 'read_only': True}}

    def get_features(self, sequence_id):
        integer(sequence_id, 'sequence_id', 1)
        if not self._rows('SELECT id FROM sequence_records WHERE id=%s', (sequence_id,)):
            raise ValueError('Stored sequence not found')
        return {'source': 'lab_library', 'sequence_id': sequence_id,
                'coordinate_system': 'LabOS stored 1-based inclusive; coordinates and qualifiers are unchanged',
                'features': self._rows('SELECT * FROM sequence_features WHERE sequence_id=%s ORDER BY id', (sequence_id,)),
                'provenance': {'table': 'sequence_features', 'read_only': True}}
