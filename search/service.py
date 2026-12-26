"""Facade shared by the CLI and MCP server."""
from __future__ import annotations

from .config import load_config
from .embedding import (
    Embedder,
    resolve_api_base,
    resolve_api_key,
)
from .searcher import Searcher


class MemoIndex:
    def __init__(self, config_path=None, *, cfg: dict | None = None, db=None, embedder=None) -> None:
        self.cfg = cfg if cfg is not None else load_config(config_path)
        if db:
            self.cfg["db"] = db
        from .config import db_path
        self.db = db_path(self.cfg)
        self._searcher: Searcher | None = None
        self._embedder = embedder

    @property
    def searcher(self) -> Searcher:
        if self._searcher is None:
            self._searcher = Searcher(self.db)
        return self._searcher

    @property
    def embedder(self) -> Embedder:
        if self._embedder is None:
            c = self.cfg
            self._embedder = Embedder(
                api_base=resolve_api_base(c),
                model=c["model"],
                batch_size=int(c["batch_size"]),
                timeout_s=min(15.0, float(c["timeout_s"])),
                dimensions=c.get("dimensions"),
                max_retries=1,
            )
        return self._embedder

    def _hybrid_available(self, *, lexical_only: bool = False) -> bool:
        if lexical_only or not self.searcher.has_vectors():
            return False
        return resolve_api_key() is not None

    def search(
        self,
        query: str,
        *,
        k: int = 8,
        source: str | None = None,
        area: str | None = None,
        tag: str | None = None,
        rede: str | None = None,
        nivel: str | None = None,
        year_from: int | None = None,
        lexical_only: bool = False,
    ) -> dict:
        query = str(query or "").strip()
        if not query:
            return {"query": query, "mode": "lexical", "count": 0, "results": []}
        k = max(1, min(int(k or 8), 50))
        mode = "lexical"
        vector = None
        if self._hybrid_available(lexical_only=lexical_only):
            try:
                instruction = str(self.cfg.get("query_instruction") or "").strip()
                vector = self.embedder.embed([f"{instruction} {query}".strip()])[0]
                mode = "hybrid"
            except Exception:  # noqa: BLE001 - offline fallback must never fail the query
                # Missing numpy, offline API or expired key: BM25 still answers cleanly.
                mode, vector = "lexical", None
        results = self.searcher.search_hybrid(
            query,
            vector,
            k=k,
            source=source,
            area=area,
            tag=tag,
            rede=rede,
            nivel=nivel,
            year_from=year_from,
        )
        return {"query": query, "mode": mode, "count": len(results), "results": results}

    def similar(self, *, path: str | None = None, k: int = 5) -> dict:
        k = max(1, min(int(k or 5), 50))
        mode = "hybrid" if self._hybrid_available() else "lexical"
        if not path:
            return {"mode": mode, "error": "pass a file path", "results": []}
        matches = self.searcher.find_files(path)
        if not matches:
            return {"mode": mode, "error": f"file not found: {path}", "results": []}
        if len(matches) > 1:
            exact = [m for m in matches if m["rel_path"].replace("\\", "/").lower() == str(path).replace("\\", "/").strip().lower()]
            if len(exact) == 1:
                matches = exact
            else:
                return {
                    "mode": mode,
                    "error": "ambiguous path; pass a more specific path",
                    "candidates": [m["rel_path"] for m in matches[:10]],
                    "results": [],
                }
        target = matches[0]
        results = []
        if mode == "hybrid":
            try:
                results = self.searcher.nearest_files(file_id=int(target["id"]), k=k)
            except Exception:  # noqa: BLE001 - fall back to lexical similarity
                mode, results = "lexical", []
        if mode == "lexical" or not results:
            mode = "lexical"
            results = self.searcher.similar_lexical(target, k=k)
        return {
            "mode": mode,
            "path": target["rel_path"],
            "source": target["source"],
            "title": target["title"],
            "count": len(results),
            "results": results,
        }

    def status(self) -> dict:
        stats = self.searcher.store.stats()
        stats["mode"] = "hybrid" if self._hybrid_available() else "lexical"
        stats["api_base"] = resolve_api_base(self.cfg)
        stats["sources_configured"] = [s.get("name") for s in self.cfg.get("sources") or []]
        return stats

    def close(self) -> None:
        if self._searcher is not None:
            self._searcher.close()
            self._searcher = None
