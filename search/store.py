"""SQLite persistence for files, metadata, chunks, FTS5 index and optional float32 vectors."""
from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS meta (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS files (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  source TEXT NOT NULL,
  rel_path TEXT NOT NULL,
  abs_path TEXT NOT NULL,
  title TEXT NOT NULL,
  area TEXT NOT NULL DEFAULT '',
  autor TEXT NOT NULL DEFAULT '',
  rede TEXT NOT NULL DEFAULT '',
  data TEXT NOT NULL DEFAULT '',
  ano INTEGER,
  tipo TEXT NOT NULL DEFAULT '',
  nivel TEXT NOT NULL DEFAULT '',
  citacoes INTEGER,
  veredito TEXT NOT NULL DEFAULT '',
  tags TEXT NOT NULL DEFAULT '[]',
  arxiv TEXT NOT NULL DEFAULT '',
  url TEXT NOT NULL DEFAULT '',
  metadata_json TEXT NOT NULL DEFAULT '{}',
  mtime REAL NOT NULL,
  size INTEGER NOT NULL,
  sha256 TEXT NOT NULL,
  updated_at TEXT NOT NULL,
  UNIQUE(source, rel_path)
);
CREATE TABLE IF NOT EXISTS chunks (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  file_id INTEGER NOT NULL REFERENCES files(id) ON DELETE CASCADE,
  idx INTEGER NOT NULL,
  heading TEXT NOT NULL DEFAULT '',
  text TEXT NOT NULL,
  embed_text TEXT NOT NULL DEFAULT '',
  embed BLOB,
  dim INTEGER,
  char_len INTEGER NOT NULL,
  UNIQUE(file_id, idx)
);
CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
  slug, titulo, heading, tags, area, autor, arxiv, body,
  tokenize='unicode61 remove_diacritics 2'
);
CREATE INDEX IF NOT EXISTS idx_chunks_file ON chunks(file_id);
CREATE INDEX IF NOT EXISTS idx_files_source ON files(source);
CREATE INDEX IF NOT EXISTS idx_files_area ON files(area);
CREATE INDEX IF NOT EXISTS idx_files_ano ON files(ano);
"""


def _slug(rel_path: str) -> str:
    return rel_path.replace("\\", "/").replace("_", " ").replace("-", " ").replace("/", " ").replace(".", " ")


class Store:
    def __init__(self, path, *, readonly: bool = False) -> None:
        self.path = Path(path)
        self.readonly = bool(readonly)
        self._in_tx = False
        if self.readonly:
            if self.path.exists():
                try:
                    uri = self.path.resolve().as_uri() + "?mode=ro"
                    self.con = sqlite3.connect(uri, uri=True)
                    self.con.row_factory = sqlite3.Row
                    self.con.execute("PRAGMA busy_timeout=5000")
                    self.con.execute("SELECT 1 FROM files LIMIT 1")
                except sqlite3.Error:
                    try:
                        self.con.close()
                    except Exception:  # noqa: BLE001, S110 - best-effort close
                        pass
                    self.con = sqlite3.connect(":memory:")
                    self.con.row_factory = sqlite3.Row
                    self._init_schema()
            else:
                self.con = sqlite3.connect(":memory:")
                self.con.row_factory = sqlite3.Row
                self._init_schema()
            return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.con = sqlite3.connect(str(self.path))
        self.con.row_factory = sqlite3.Row
        self.con.execute("PRAGMA busy_timeout=5000")
        self.con.execute("PRAGMA foreign_keys=ON")
        self.con.execute("PRAGMA journal_mode=WAL")
        self._init_schema()

    def _init_schema(self) -> None:
        self.con.executescript(SCHEMA)
        self.con.commit()

    def _require_writable(self) -> None:
        if self.readonly:
            raise RuntimeError("store is read-only")

    def _commit(self) -> None:
        if not self._in_tx:
            self.con.commit()

    @contextmanager
    def transaction(self):
        self._require_writable()
        if self._in_tx:
            yield self
            return
        self.con.execute("BEGIN IMMEDIATE")
        self._in_tx = True
        try:
            yield self
            self.con.commit()
        except Exception:
            self.con.rollback()
            raise
        finally:
            self._in_tx = False

    def close(self) -> None:
        self.con.close()

    def get_meta(self, key: str, default: str | None = None) -> str | None:
        row = self.con.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
        return str(row["value"]) if row else default

    def set_meta(self, key: str, value) -> None:
        self._require_writable()
        self.con.execute(
            "INSERT INTO meta(key, value) VALUES(?, ?) "
            "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
            (key, str(value)),
        )
        self._commit()

    def bump_version(self) -> int:
        self._require_writable()
        row = self.con.execute("SELECT value FROM meta WHERE key='version'").fetchone()
        version = int(row["value"]) + 1 if row is not None else 1
        self.con.execute(
            "INSERT INTO meta(key, value) VALUES('version', ?) "
            "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
            (str(version),),
        )
        self._commit()
        return version

    def reset(self) -> None:
        self._require_writable()
        row = self.con.execute("SELECT value FROM meta WHERE key='version'").fetchone()
        version = (int(row["value"]) + 1) if row is not None else 1
        self.con.executescript("DELETE FROM chunks_fts; DELETE FROM chunks; DELETE FROM files; DELETE FROM meta;")
        self.con.execute("INSERT INTO meta(key, value) VALUES('version', ?)", (str(version),))
        self.con.commit()

    def files_for_source(self, source: str) -> dict[str, dict]:
        rows = self.con.execute("SELECT * FROM files WHERE source=?", (source,)).fetchall()
        return {r["rel_path"]: dict(r) for r in rows}

    def file_count(self) -> int:
        return int(self.con.execute("SELECT COUNT(*) FROM files").fetchone()[0])

    def chunk_count(self) -> int:
        return int(self.con.execute("SELECT COUNT(*) FROM chunks").fetchone()[0])

    def vector_count(self) -> int:
        return int(self.con.execute("SELECT COUNT(*) FROM chunks WHERE embed IS NOT NULL").fetchone()[0])

    def replace_file(
        self,
        *,
        source: str,
        rel_path: str,
        abs_path: str,
        fields: dict,
        mtime: float,
        size: int,
        sha256: str,
        chunks: list[dict],
        vectors=None,
    ) -> int:
        """Insert or replace a file, its chunks and FTS rows in one transaction."""
        self._require_writable()
        if vectors is not None and len(chunks) != len(vectors):
            raise ValueError("chunks and vectors length mismatch")
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")  # noqa: UP017
        tags_json = json.dumps(fields.get("tags") or [], ensure_ascii=False)
        metadata_json = json.dumps(fields.get("metadata") or {}, ensure_ascii=False)
        params = (
            abs_path,
            str(fields.get("titulo") or ""),
            str(fields.get("area") or ""),
            str(fields.get("autor") or ""),
            str(fields.get("rede") or ""),
            str(fields.get("data") or ""),
            fields.get("ano"),
            str(fields.get("tipo") or ""),
            str(fields.get("nivel") or ""),
            fields.get("citacoes"),
            str(fields.get("veredito") or ""),
            tags_json,
            str(fields.get("arxiv") or ""),
            str(fields.get("url") or ""),
            metadata_json,
            mtime,
            size,
            sha256,
            now,
        )
        row = self.con.execute(
            "SELECT id FROM files WHERE source=? AND rel_path=?", (source, rel_path)
        ).fetchone()
        if row:
            file_id = int(row["id"])
            self.con.execute(
                "UPDATE files SET abs_path=?, title=?, area=?, autor=?, rede=?, data=?, ano=?, tipo=?, "
                "nivel=?, citacoes=?, veredito=?, tags=?, arxiv=?, url=?, metadata_json=?, "
                "mtime=?, size=?, sha256=?, updated_at=? WHERE id=?",
                params + (file_id,),
            )
            self.con.execute(
                "DELETE FROM chunks_fts WHERE rowid IN (SELECT id FROM chunks WHERE file_id=?)",
                (file_id,),
            )
            self.con.execute("DELETE FROM chunks WHERE file_id=?", (file_id,))
        else:
            cur = self.con.execute(
                "INSERT INTO files(source, rel_path, abs_path, title, area, autor, rede, data, ano, "
                "tipo, nivel, citacoes, veredito, tags, arxiv, url, metadata_json, "
                "mtime, size, sha256, updated_at) "
                "VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (source, rel_path) + params,
            )
            file_id = int(cur.lastrowid)

        slug = _slug(rel_path)
        titulo = str(fields.get("titulo") or "")
        tags_text = " ".join(fields.get("tags") or [])
        area = str(fields.get("area") or "")
        autor = str(fields.get("autor") or "")
        arxiv = str(fields.get("arxiv") or "")
        for idx, chunk in enumerate(chunks):
            if vectors is not None:
                vec = vectors[idx]
                blob = vec.astype("float32").tobytes() if hasattr(vec, "astype") else bytes(vec)
                dim = int(len(vec) // 4)
            else:
                blob, dim = None, None
            cur = self.con.execute(
                "INSERT INTO chunks(file_id, idx, heading, text, embed_text, embed, dim, char_len) "
                "VALUES(?,?,?,?,?,?,?,?)",
                (
                    file_id,
                    int(chunk["idx"]),
                    chunk.get("heading", ""),
                    chunk["text"],
                    "",  # embedding input is transient; not persisted
                    blob,
                    dim,
                    int(chunk.get("char_len") or len(chunk["text"])),
                ),
            )
            self.con.execute(
                "INSERT INTO chunks_fts(rowid, slug, titulo, heading, tags, area, autor, arxiv, body) "
                "VALUES(?,?,?,?,?,?,?,?,?)",
                (
                    int(cur.lastrowid),
                    slug,
                    titulo,
                    chunk.get("heading", ""),
                    tags_text,
                    area,
                    autor,
                    arxiv,
                    chunk["text"],
                ),
            )
        self._commit()
        return file_id

    def touch_file(self, file_id: int, mtime: float, size: int) -> None:
        """Same content, new timestamp: remember it so quick syncs skip the file."""
        self._require_writable()
        self.con.execute("UPDATE files SET mtime=?, size=? WHERE id=?", (mtime, size, file_id))
        self._commit()

    def delete_file(self, file_id: int) -> None:
        self._require_writable()
        self.con.execute(
            "DELETE FROM chunks_fts WHERE rowid IN (SELECT id FROM chunks WHERE file_id=?)",
            (file_id,),
        )
        self.con.execute("DELETE FROM files WHERE id=?", (file_id,))
        self._commit()

    def load_chunks(self, source: str | None = None) -> list[dict]:
        query = (
            "SELECT c.id AS chunk_id, c.file_id, c.idx, c.heading, c.text, c.char_len, c.embed, c.dim, "
            "f.source, f.rel_path, f.abs_path, f.title, f.area, f.autor, f.rede, f.data, f.ano, "
            "f.tipo, f.nivel, f.citacoes, f.veredito, f.tags, f.arxiv, f.url, f.mtime "
            "FROM chunks c JOIN files f ON f.id = c.file_id"
        )
        params: tuple = ()
        if source:
            query += " WHERE f.source=?"
            params = (source,)
        query += " ORDER BY f.source, f.rel_path, c.idx"
        return [dict(r) for r in self.con.execute(query, params).fetchall()]

    def file_list(self) -> list[dict]:
        rows = self.con.execute("SELECT * FROM files ORDER BY source, rel_path").fetchall()
        return [dict(r) for r in rows]

    def per_source(self) -> dict[str, dict]:
        out: dict[str, dict] = {}
        for row in self.con.execute(
            "SELECT source, COUNT(*) AS files, COALESCE(SUM(size), 0) AS bytes FROM files GROUP BY source"
        ):
            out[row["source"]] = {"files": int(row["files"]), "bytes": int(row["bytes"])}
        for row in self.con.execute(
            "SELECT f.source AS source, COUNT(*) AS chunks, "
            "SUM(CASE WHEN c.embed IS NOT NULL THEN 1 ELSE 0 END) AS vectors "
            "FROM chunks c JOIN files f ON f.id = c.file_id GROUP BY f.source"
        ):
            info = out.setdefault(row["source"], {"files": 0, "bytes": 0})
            info["chunks"] = int(row["chunks"])
            info["vectors"] = int(row["vectors"] or 0)
        return out

    def stats(self) -> dict:
        db_bytes = self.path.stat().st_size if self.path.exists() else 0
        return {
            "db": str(self.path),
            "db_bytes": db_bytes,
            "db_mb": round(db_bytes / (1024 * 1024), 2),
            "files": self.file_count(),
            "chunks": self.chunk_count(),
            "vectors": self.vector_count(),
            "sources": self.per_source(),
            "model": self.get_meta("model"),
            "dim": self.get_meta("dim"),
            "dimensions": self.get_meta("dimensions", ""),
            "last_sync": self.get_meta("last_sync"),
            "version": self.get_meta("ve