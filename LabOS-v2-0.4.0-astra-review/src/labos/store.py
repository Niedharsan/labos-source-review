import json
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from contextlib import contextmanager
import fcntl
import hashlib


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


class Store:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.path)
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript('''
        CREATE TABLE IF NOT EXISTS sessions (
          id TEXT PRIMARY KEY, identity TEXT NOT NULL, created TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS events (
          seq INTEGER PRIMARY KEY AUTOINCREMENT,
          session TEXT NOT NULL REFERENCES sessions(id),
          kind TEXT NOT NULL, payload TEXT NOT NULL, created TEXT NOT NULL);
        ''')
        self.db.commit()

    def create(self, identity):
        sid = str(uuid.uuid4())
        with self.db:
            self.db.execute("INSERT INTO sessions VALUES (?, ?, ?)",
                            (sid, encode(identity), self.now()))
        return sid

    @staticmethod
    def now():
        return datetime.now(timezone.utc).isoformat()

    def identity(self, sid):
        row = self.db.execute("SELECT identity FROM sessions WHERE id=?", (sid,)).fetchone()
        if row is None:
            raise ValueError("Unknown scientist session")
        return json.loads(row[0])

    def append(self, sid, kind, payload):
        with self.db:
            self.db.execute("INSERT INTO events(session,kind,payload,created) VALUES (?,?,?,?)",
                            (sid, kind, encode(payload), self.now()))

    def append_many(self, sid, events):
        """Journal a complete execution round atomically before tool side effects."""
        rows=[(sid,kind,encode(payload),self.now()) for kind,payload in events]
        with self.db:
            self.db.executemany("INSERT INTO events(session,kind,payload,created) VALUES (?,?,?,?)",rows)

    def events(self, sid):
        self.identity(sid)
        return [{"kind": k, "payload": json.loads(p)} for k, p in self.db.execute(
            "SELECT kind,payload FROM events WHERE session=? ORDER BY seq", (sid,))]

    @contextmanager
    def lock(self, sid):
        """Prevent concurrent writes and duplicate tool execution in one session."""
        name = hashlib.sha256(sid.encode()).hexdigest()
        with self.path.with_name(f"{self.path.name}.{name}.lock").open("a") as handle:
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                raise RuntimeError("Scientist session is already running") from None
            try:
                yield
            finally:
                fcntl.flock(handle, fcntl.LOCK_UN)
