"""FTS5 BM25 search, optional vector cosine, RRF fusion and metadata filters."""
from __future__ import annotations

import re
import sqlite3
from pathlib import Path

from .store import Store

RRF_K = 20
LEXICAL_WEIGHT = 0.3
CANDIDATES = 200
CATALOGO_FACTOR = 0.70  # annotated papers/posts win ties over catalog title listings
FTS_WEIGHTS = (3.0, 3.0, 1.5, 2.0, 2.0, 2.0, 2.0, 1.0)  # slug, titulo, heading, tags, area, autor, arxiv, body

STOPWORDS = frozenset(
    ["a", "o", "as", "os", "um", "uma", "uns", "umas", "de", "do", "da", "dos", "das", "em", "no", "na", "nos", "nas", "por", "para", "pra", "pro", "com", "sem", "que", "qual", "quais", "quem", "como", "onde", "quando", "pq", "porque", "e", "ou", "se", "eu", "ele", "ela", "me", "meu", "minha", "seu", "sua", "ao", "aos", "foi", "ser", "é", "era", "tá", "ta", "está", "tem", "ter", "the", "of", "to", "in", "is", "and", "for", "on", "with", "how", "what", "i", "my", "não", "nao", "mais", "usar", "uso", "dá", "ja", "já", "isso", "esse", "essa", "este", "sobre", "entre", "após", "antes", "sob", "sem", "pela", "pelo", "pelas", "pelos", "não", "são", "são", "foi", "foram", "para", "qual"]
)


def _snippet(text: str, limit: int = 420) -> str:
    flat = " ".join(str(text or "").split())
    if len(flat) <= limit:
        return flat
    return flat[: limit - 1].rstrip() + "…"


def fts_query(text: str) -> str:
    """Free text -> safe FTS5 OR query; longer words match by prefix (PT-BR inflection)."""
    words = re.findall(r"\w+", str(text or "").lower())
    useful = [w for w in words if len(w) > 1 and w not in STOPWORDS] or words
    return " OR ".join(f'"{w}"' + ("*" if len(w) >= 5 else "") for w in dict.fromkeys(useful))


class Searcher:
    """Read-only search over the community-memo SQLite index."""

    def __init__(self, db_path) -> None:
        self.store = Store(db_path, readonly=True)
        self._version = None
        self._chunk_info: dict[int, dict] = {}
        self._vector_data: list[tuple[int, int, bytes]] | None = None
        self._load_meta()

    def _load_meta(self) -> None:
        version = self.store.get_meta("version", "0")
        if self._version == version:
            return
        self._chunk_info = {
            int(r["chunk_id"]): dict(r) for r in self.store.con.execute(
                "SELECT c.id AS chunk_id, c.file_id, c.idx, c.heading, c.text, c.char_len, "
                "f.source, f.rel_path, f.abs_path, f.title, f.area, f.autor, f.rede, f.data, "
                "f.ano, f.tipo, f.nivel, f.citacoes, f.veredito, f.tags, f.arxiv, f.url, f.mtime "
                "FROM chunks c JOIN files f ON f.id = c.file_id"
            ).fetchall()
        }
        self._vector_data = None
        self._version = version

    def reload(self) -> None:
        self._version = None
        self._load_meta()

    def close(self) -> None:
        self.store.close()

    def has_vectors(self) -> bool:
        return self.store.vector_count() > 0

    def _allowed_file_ids(self, *, source=None, area=None, tag=None, rede=None, nivel=None, year_from=None):
        clauses: list[str] = []
        params: list = []
        if area:
            clauses.append("lower(f.area)=lower(?)")
            params.append(str(area))
        if rede:
            clauses.append("lower(f.rede)=lower(?)")
            params.append(str(rede))
        if nivel:
            clauses.append("lower(f.nivel)=lower(?)")
            params.append(str(nivel))
        if year_from is not None:
            clauses.append("f.ano >= ?")
            params.append(int(year_from))
        if tag:
            clauses.append(
                "EXISTS (SELECT 1 FROM json_each(f.tags) WHERE lower(value)=lower(?))"
            )
            params.append(str(tag))
        if not clauses:
            return None
        query = "SELECT f.id FROM files f WHERE " + " AND ".join(clauses)
        try:
            rows = self.store.con.execute(query, params).fetchall()
        except sqlite3.OperationalError:  # SQLite built without JSON1
            if tag:
                clauses[-1] = "f.tags LIKE ?"
                params[-1] = f'%"{tag}"%'
                rows = self.store.con.execute(
                    "SELECT f.id FROM files f WHERE " + " AND ".join(clauses), params
                ).fetchall()
            else:
                raise
        return {int(r[0]) for r in rows}

    def _lexical_order(self, text: str, *, source=None, allowed=None) -> list[int]:
        query = fts_query(text)
        if not query:
            return []
        try:
            cur = self.store.con.execute(
                "SELECT rowid FROM chunks_fts WHERE chunks_fts MATCH ? "
                "ORDER BY bm25(chunks_fts, ?, ?, ?, ?, ?, ?, ?, ?)",
                (query,) + FTS_WEIGHTS,
            )
        except sqlite3.OperationalError:
            return []
        out: list[int] = []
        for (rowid,) in cur:
            info = self._chunk_info.get(int(rowid))
            if info is None:
                continue
            if source and info["source"] != source:
                continue
            if allowed is not None and int(info["file_id"]) not in allowed:
                continue
            out.append(int(rowid))
            if len(out) >= CANDIDATES:
                break
        return out

    def _vector_order(self, query_vec, *, source=None, allowed=None):
        import numpy as np

        if self._vector_data is None:
            self._vector_data = [
                (int(r["chunk_id"]), int(r["file_id"]), bytes(r["embed"]))
                for r in self.store.con.execute(
                    "SELECT id AS chunk_id, file_id, embed FROM chunks WHERE embed IS NOT NULL"
                ).fetchall()
            ]
        if not self._vector_data:
            return [], {}
        q = np.asarray(query_vec, dtype=np.float32)
        if q.ndim != 1 or q.size == 0:
            return [], {}
        q = q / (float(np.linalg.norm(q)) or 1.0)
        dim = q.shape[0]
        ids, fids, blobs = zip(*self._vector_data)
        matrix = np.frombuffer(b"".join(blobs), dtype=np.float32).reshape(len(blobs), -1)
        if matrix.shape[1] != dim:
            raise ValueError(f"query dim {dim} != index dim {matrix.shape[1]}")
        norms = np.linalg.norm(matrix, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        sims = (matrix / norms) @ q
        sims_by_id = {int(ids[i]): float(sims[i]) for i in range(len(ids))}
        out: list[int] = []
        for i in np.argsort(-sims):
            chunk_id = int(ids[int(i)])
            info = self._chunk_info.get(chunk_id)
            if info is None:
                continue
            if source and info["source"] != source:
                continue
            if allowed is not None and int(fids[int(i)]) not in allowed:
                continue
            out.append(chunk_id)
            if len(out) >= CANDIDATES:
                break
        return out, sims_by_id

    def _format(self, chunk_id: int, sims_by_id: dict | None) -> dict:
        info = self._chunk_info[chunk_id]
        score = None
        if sims_by_id is not None and chunk_id in sims_by_id:
            score = round(sims_by_id[chunk_id], 4)
        tags = info.get("tags") or "[]"
        try:
            import json
            tags = json.loads(tags)
        except (TypeError, ValueError):
            tags = []
        return {
            "score": score,
            "source": info["source"],
            "path": info["rel_path"],
            "title": info["title"],
            "area": info["area"] or None,
            "tags": tags,
            "ano": info["ano"],
            "data": info["data"] or None,
            "rede": info["rede"] or None,
            "nivel": info["nivel"] or None,
            "arxiv": info["arxiv"] or None,
            "heading": info["heading"],
            "chunk_idx": int(info["idx"]),
            "snippet": _snippet(info["text"]),
        }

    def search_hybrid(
        self,
        text: str,
        query_vec=None,
        *,
        k: int = 8,
        source: str | None = None,
        area: str | None = None,
        tag: str | None = None,
        rede: str | None = None,
        nivel: str | None = None,
        year_from: int | None = None,
        per_file_limit: int = 2,
    ) -> list[dict]:
        """Fuse vector cosine and BM25 by reciprocal rank. Without query_vec: BM25 only (score=None)."""
        self._load_meta()
        if not self._chunk_info:
            return []
        allowed = self._allowed_file_ids(
            source=source, area=area, tag=tag, rede=rede, nivel=nivel, year_from=year_from
        )
        fused: dict[int, float] = {}
        sims_by_id: dict[int, float] | None = None
        if query_vec is not None:
            vector_order, sims_by_id = self._vector_order(query_vec, source=source, allowed=allowed)
            for rank, chunk_id in enumerate(vector_order, 1):
                fused[chunk_id] = 1.0 / (RRF_K + rank)
        for rank, chunk_id in enumerate(self._lexical_order(text, source=source, allowed=allowed), 1):
            fused[chunk_id] = fused.get(chunk_id, 0.0) + LEXICAL_WEIGHT / (RRF_K + rank)
        for chunk_id in fused:
            if self._chunk_info[chunk_id]["source"] == "catalogo":
                fused[chunk_id] *= CATALOGO_FACTOR

        out: list[dict] = []
        per_file: dict[int, int] = {}
        for chunk_id in sorted(fused, key=lambda x: -fused[x]):
            file_id = int(self._chunk_info[chunk_id]["file_id"])
            if per_file.get(file_id, 0) >= per_file_limit:
                continue
            per_file[file_id] = per_file.get(file_id, 0) + 1
            out.append(self._format(chunk_id, sims_by_id))
            if len(out) >= max(1, int(k)):
                break
        return out

    def find_files(self, probe: str) -> list[dict]:
        files = self.store.file_list()
        if not files:
            return []
        raw = str(probe or "").strip().strip('"').strip("'")
        norm = raw.replace("\\", "/").strip("/").lower()
        if not norm:
            return []
        exact = [f for f in files if f["rel_path"].replace("\\", "/").lower() == norm]
        if exact:
            return exact
        suffix = [f for f in files if f["rel_path"].replace("\\", "/").lower().endswith("/" + norm)]
        if suffix:
            return suffix
        names = [f for f in files if Path(f["rel_path"]).name.lower() == norm or Path(f["rel_path"]).stem.lower() == norm]
        if names:
            return names
        return [
            f
            for f in files
            if norm in f["rel_path"].replace("\\", "/").lower() or norm in str(f["title"]).lower()
        ]

    def nearest_files(self, *, file_id: int | None = None, k: int = 5):
        """Cosine between file centroids; returns [] when no vectors exist."""
        import numpy as np

        self._load_meta()
        if self._vector_data is None:
            self._vector_data = [
                (int(r["chunk_id"]), int(r["file_id"]), bytes(r["embed"]))
                for r in self.store.con.execute(
                    "SELECT id AS chunk_id, file_id, embed FROM chunks WHERE embed IS NOT NULL"
                ).fetchall()
            ]
        if not self._vector_data or file_id is None:
            return []
        by_file: dict[int, list[bytes]] = {}
        for _, fid, blob in self._vector_data:
            by_file.setdefault(fid, []).append(blob)
        if file_id not in by_file:
            return []
        dim = len(by_file[file_id][0]) // 4
        files = [fid for fid in by_file if fid != file_id]
        if not files:
            return []
        def centroid(blobs):
            mat = np.frombuffer(b"".join(blobs), dtype=np.float32).reshape(len(blobs), dim)
            mean = np.mean(mat, axis=0)
            return mean / (float(np.linalg.norm(mean)) or 1.0)
        target = centroid(by_file[file_id])
        others = np.stack([centroid(by_file[fid]) for fid in files])
        sims = others @ target
        out = []
        for i in np.argsort(-sims)[: max(1, int(k))]:
            fid = files[int(i)]
            row = self.store.con.execute("SELECT * FROM files WHERE id=?", (fid,)).fetchone()
            if row is None:
                continue
            out.append(
                {
                    "score": round(float(sims[int(i)]), 4),
                    "source": row["source"],
                    "path": row["rel_path"],
                    "title": row["title"],
                }
            )
        return out

    def similar_lexical(self, target: dict, k: int = 5) -> list[dict]:
        """Offline similar: BM25 over the target's title/tags/area/lead text."""
        row = self.store.con.execute("SELECT * FROM files WHERE id=?", (int(target["id"]),)).fetchone()
        if row is None:
            return []
        import json

        try:
            tags = " ".join(json.loads(row["tags"] or "[]"))
        except (TypeError, ValueError):
            tags = ""
        probe = " ".join(str(v) for v in (row["title"], row["area"], tags, row["arxiv"]) if v)
        path = Path(row["abs_path"])
        if path.exists():
            probe += " " + path.read_text(encoding="utf-8-sig", errors="replace")[:1000]
        hits = self.search_hybrid(probe, k=max(1, int(k)) + 5)
        out = [h for h in hits if h["path"] != row["rel_path"]]
        for h in out:
            h["score"] = None
        return out[: max(1, int(k))]
