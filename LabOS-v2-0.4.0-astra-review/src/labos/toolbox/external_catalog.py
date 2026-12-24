"""Local bulk-file index, never a remote DNASU API or scraper."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import tempfile
from datetime import datetime, timezone
from .validation import integer


def file_sha256(path):
    with Path(path).open('rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest()


def fasta_records(path):
    header, parts = None, []
    with Path(path).open(encoding='utf-8-sig') as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            if line.startswith('>'):
                if header is not None:
                    yield header, ''.join(parts)
                header, parts = line[1:], []
                if not header.strip():
                    raise ValueError('Empty FASTA header')
            else:
                if header is None or not re.fullmatch('[ACGTRYSWKMBDHVNacgtryswkmbdhvn]+', line):
                    raise ValueError('Bulk FASTA requires explicit nucleotide sequences; no bases were repaired')
                parts.append(line)
        if header is not None:
            yield header, ''.join(parts)


def ingest(fasta_path, metadata_path, output_path, id_column, name_column, sequence_id_column=None, delimiter=','):
    """Operator chooses exact columns and FASTA ID join; all metadata is retained."""
    fasta_path, metadata_path = Path(fasta_path).resolve(strict=True), Path(metadata_path).resolve(strict=True)
    output_path = Path(output_path).expanduser().resolve()
    if output_path.exists():
        raise FileExistsError('External index already exists; use a new output path')
    if delimiter not in (',', '\t'):
        raise ValueError('Choose CSV comma or TSV tab delimiter')
    hashes = {'fasta_sha256': file_sha256(fasta_path), 'metadata_sha256': file_sha256(metadata_path)}
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix='.dnasu-', suffix='.sqlite3', dir=output_path.parent)
    os.close(fd)
    conn = sqlite3.connect(temp_name)
    try:
        conn.executescript('''CREATE TABLE plasmids (id TEXT PRIMARY KEY, name TEXT NOT NULL,
          fasta_id TEXT NOT NULL UNIQUE, metadata_json TEXT NOT NULL, fasta_header TEXT,
          sequence TEXT, sequence_sha256 TEXT, length_bp INTEGER);
          CREATE INDEX catalog_name ON plasmids(name);
          CREATE TABLE manifest (json TEXT NOT NULL);''')
        join_column = sequence_id_column or id_column
        count = 0
        with metadata_path.open(encoding='utf-8-sig', newline='') as handle:
            reader = csv.DictReader(handle, delimiter=delimiter, strict=True)
            if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
                raise ValueError('Metadata needs unique column names')
            if not {id_column, name_column, join_column}.issubset(reader.fieldnames):
                raise ValueError('Configured ID/name/sequence-ID column is missing')
            for row in reader:
                if None in row or any(v is None for v in row.values()):
                    raise ValueError('Metadata row does not match its header')
                if not row[id_column] or not row[join_column] or not row[name_column]:
                    raise ValueError('Metadata ID, FASTA join ID and name must be explicit and nonempty')
                conn.execute('INSERT INTO plasmids(id,name,fasta_id,metadata_json) VALUES (?,?,?,?)',
                    (row[id_column], row[name_column], row[join_column], json.dumps(row, sort_keys=True)))
                count += 1
        if not count:
            raise ValueError('Metadata is empty')
        sequence_count = 0
        for header, sequence in fasta_records(fasta_path):
            if not sequence:
                raise ValueError('Empty FASTA sequence')
            fid = header.split()[0]
            row = conn.execute('SELECT sequence FROM plasmids WHERE fasta_id=?', (fid,)).fetchone()
            if row is None:
                raise ValueError(f'FASTA ID {fid!r} has no metadata match; specify the correct join column')
            if row[0] is not None:
                raise ValueError('Duplicate FASTA ID')
            conn.execute('UPDATE plasmids SET fasta_header=?,sequence=?,sequence_sha256=?,length_bp=? WHERE fasta_id=?',
                (header, sequence, hashlib.sha256(sequence.encode()).hexdigest(), len(sequence), fid))
            sequence_count += 1
        if not sequence_count:
            raise ValueError('FASTA is empty')
        if hashes != {'fasta_sha256': file_sha256(fasta_path), 'metadata_sha256': file_sha256(metadata_path)}:
            raise ValueError('Input changed during ingestion')
        manifest = {'source': 'external_plasmid_catalog', 'provider': 'DNASU',
            'provenance_type': 'operator-supplied local bulk files; not independently authenticated',
            'fasta_path': str(fasta_path), 'metadata_path': str(metadata_path), **hashes,
            'id_column': id_column, 'name_column': name_column, 'sequence_id_column': join_column,
            'fasta_id_rule': 'first whitespace-delimited FASTA header token; exact equality',
            'items': count, 'sequences': sequence_count, 'items_without_sequence': count - sequence_count,
            'imported_at': datetime.now(timezone.utc).isoformat()}
        conn.execute('INSERT INTO manifest VALUES (?)', (json.dumps(manifest, sort_keys=True),))
        conn.commit()
        conn.close()
        os.link(temp_name, output_path)  # atomically publish; never replace an existing index
        return manifest
    finally:
        conn.close()
        Path(temp_name).unlink(missing_ok=True)


class ExternalPlasmidCatalog:
    def __init__(self, path):
        self.path = Path(path).expanduser().resolve() if path else None

    def _query(self, sql, args=()):
        if not self.path or not self.path.is_file():
            raise ValueError('external_plasmid_catalog has no imported bulk index; no remote provider was contacted')
        conn = sqlite3.connect(self.path.as_uri() + '?mode=ro', uri=True)
        conn.row_factory = sqlite3.Row
        try:
            conn.execute('PRAGMA query_only=ON')
            return [dict(row) for row in conn.execute(sql, args)]
        finally:
            conn.close()

    def _manifest(self):
        rows = self._query('SELECT json FROM manifest')
        if len(rows) != 1:
            raise ValueError('Invalid external catalog manifest')
        return json.loads(rows[0]['json'])

    @staticmethod
    def _item(row):
        return {**{k: v for k, v in row.items() if k not in ('sequence', 'metadata_json')},
                'metadata': json.loads(row['metadata_json']), 'physical_availability': 'external; not lab inventory',
                'sequence_available': row['sequence'] is not None,
                'sequence_scope': 'as supplied; insert versus full plasmid is not inferred'}

    def search(self, query, limit=20, offset=0):
        if not isinstance(query, str):
            raise ValueError('query must be literal text')
        integer(limit, 'limit', 1, 100)
        integer(offset, 'offset', 0, 1_000_000)
        pattern = '%' + query.lower().replace('\\', '\\\\').replace('%', '\\%').replace('_', '\\_') + '%'
        rows = self._query("SELECT * FROM plasmids WHERE LOWER(name) LIKE ? ESCAPE '\\' OR LOWER(metadata_json) LIKE ? ESCAPE '\\' ORDER BY id LIMIT ? OFFSET ?", (pattern, pattern, limit + 1, offset))
        return {'source': 'external_plasmid_catalog', 'query': query,
                'items': [self._item(r) for r in rows[:limit]], 'has_more': len(rows) > limit,
                'offset': offset, 'ordering': 'stored id ascending; no suitability ranking', 'provenance': self._manifest()}

    def get_item(self, item_id):
        if not isinstance(item_id, str) or not item_id:
            raise ValueError('Supply an exact catalog item ID')
        rows = self._query('SELECT * FROM plasmids WHERE id=?', (item_id,))
        if not rows:
            raise ValueError('External catalog item not found')
        return {'source': 'external_plasmid_catalog', 'item': self._item(rows[0]), 'provenance': self._manifest()}

    def get_sequence(self, item_id):
        item = self.get_item(item_id)
        row = self._query('SELECT sequence FROM plasmids WHERE id=?', (item_id,))[0]
        if row['sequence'] is None:
            raise ValueError('This metadata item has no imported sequence')
        return {**item, 'sequence': row['sequence'], 'annotation_status': 'FASTA has no feature annotations'}


def main():
    parser = argparse.ArgumentParser(description='Index operator-supplied DNASU bulk FASTA and CSV/TSV locally; no network')
    parser.add_argument('--fasta', required=True)
    parser.add_argument('--metadata', required=True)
    parser.add_argument('--output', required=True)
    parser.add_argument('--id-column', required=True)
    parser.add_argument('--name-column', required=True)
    parser.add_argument('--sequence-id-column')
    parser.add_argument('--tsv', action='store_true')
    args = parser.parse_args()
    print(json.dumps(ingest(args.fasta, args.metadata, args.output, args.id_column, args.name_column,
        args.sequence_id_column, '\t' if args.tsv else ','), indent=2))


if __name__ == '__main__':
    main()
