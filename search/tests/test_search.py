"""Unit tests for the community-memo search package (stdlib unittest, temp dirs)."""
from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

PACKAGE_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = PACKAGE_ROOT.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
if str(PACKAGE_ROOT) not in sys.path:
    sys.path.insert(0, str(PACKAGE_ROOT))

from search import chunking, config, indexer, mcp_server, searcher, service, store

PAPER = """---
titulo: "WebGPT: navegação e feedback"
arxiv: "2112.09332"
autores: ["Ana Silva", "Bruno Costa"]
data: 2021-12-17
ano: 2021
area: agentes
tipo: metodo
nivel: fundamental
citacoes: 2044
url: https://arxiv.org/abs/2112.09332
tags: [paper, area/agentes, tema/rlhf, nivel/fundamental]
metadata:
  origem: arxiv
---
# WebGPT

## Resumo
A preguiça de calibrar recompensas é comum em agentes.
"""

POST = """---
titulo: "Post sobre preguiça e calibração"
autor: "@conta"
rede: "Hacker News"
data: 2026-01-10
ano: 2026
tipo: discussao
nivel: intermediario
veredito: util
tags: [post, rede/hacker-news]
url: https://example.org/post
---
# Post

Discussão sobre preguiça e calibração de modelos.
"""


class FakeEmbedder:
    """Deterministic unit-vector embedder for offline hybrid tests."""

    TERMS = ("zeloquencia", "marafona", "nebulosa", "calibracao", "agente", "inutil", "extra", "fim")

    def __init__(self):
        self.usage = {"prompt_tokens": 0, "total_tokens": 0}

    def embed(self, texts):
        import numpy as np

        out = []
        for text in texts:
            low = str(text).lower()
            vec = np.array([1.0 if term in low else 0.0 for term in self.TERMS], dtype=np.float32)
            norm = float(np.linalg.norm(vec)) or 1.0
            out.append(vec / norm)
        return np.vstack(out)


class SearchTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.cfg_path = self.root / "search" / "config.json"
        self.cfg_path.parent.mkdir(parents=True)
        self.db_path = self.cfg_path.parent / "test.sqlite"
        cfg = config.load_config(config.PACKAGE_ROOT / "config.json")
        cfg["db"] = "test.sqlite"
        cfg["sources"] = [
            {"name": "papers", "path": "..", "include": ["Papers/**/*.md"]},
            {"name": "posts", "path": "..", "include": ["Posts/**/*.md"]},
            {"name": "catalogo", "path": "..", "include": ["Catalogo/**/*.md"]},
        ]
        self.cfg_path.write_text(json.dumps(cfg, ensure_ascii=False), encoding="utf-8")
        self.cfg = config.load_config(self.cfg_path)
        self.write("Papers/agentes/webgpt.md", PAPER)
        self.write("Posts/hn/post.md", POST)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel: str, text: str) -> Path:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p

    def sync(self, **kwargs):
        return indexer.sync(self.cfg, log=lambda *_: None, **kwargs)


class TestFrontmatter(SearchTestCase):
    def test_parse_and_normalize(self):
        meta, body = chunking.parse_frontmatter(PAPER)
        self.assertEqual(meta["titulo"], "WebGPT: navegação e feedback")
        self.assertEqual(meta["tags"], ["paper", "area/agentes", "tema/rlhf", "nivel/fundamental"])
        self.assertEqual(meta["metadata"], {"origem": "arxiv"})
        self.assertTrue(body.startswith("# WebGPT"))

        fields, chunks = chunking.chunk_markdown(PAPER, filename="webgpt.md")
        self.assertEqual(fields["titulo"], "WebGPT: navegação e feedback")
        self.assertEqual(fields["area"], "agentes")
        self.assertEqual(fields["autor"], "Ana Silva, Bruno Costa")
        self.assertEqual(fields["ano"], 2021)
        self.assertEqual(fields["citacoes"], 2044)
        self.assertEqual(fields["arxiv"], "2112.09332")
        self.assertEqual(fields["nivel"], "fundamental")
        self.assertIn("tema/rlhf", fields["tags"])
        self.assertEqual(fields["metadata"], {"origem": "arxiv"})
        self.assertEqual(len(chunks), 1)
        self.assertEqual(chunks[0]["heading"], "Resumo")

    def test_no_frontmatter_uses_h1(self):
        fields, chunks = chunking.chunk_markdown("# Título sem frontmatter\nCorpo.", filename="nota.md")
        self.assertEqual(fields["titulo"], "Título sem frontmatter")
        self.assertEqual(len(chunks), 1)


class TestIncrementalSync(SearchTestCase):
    def test_dry_run_and_incremental_updates(self):
        dry = self.sync(dry_run=True)
        self.assertEqual(dry["updated"], 2)
        self.assertFalse(self.db_path.exists())

        first = self.sync()
        self.assertEqual(first["updated"], 2)
        self.assertEqual(first["files_total"], 2)
        self.assertTrue(self.db_path.exists())

        second = self.sync()
        self.assertEqual(second["updated"], 0)
        self.assertEqual(second["unchanged"], 2)
        self.assertFalse(second["wrote_changes"])

        # Same content, different mtime: sha256 check avoids re-parsing.
        p = self.root / "Papers/agentes/webgpt.md"
        os.utime(p, (p.stat().st_atime + 10, p.stat().st_mtime + 10))
        touched = self.sync()
        self.assertEqual(touched["updated"], 0)
        self.assertEqual(touched["unchanged"], 2)

        p.write_text(PAPER.replace("preguiça", "dedicação"), encoding="utf-8")
        changed = self.sync()
        self.assertEqual(changed["updated"], 1)
        self.assertEqual(changed["unchanged"], 1)

        (self.root / "Posts/hn/post.md").unlink()
        removed = self.sync()
        self.assertEqual(removed["removed"], 1)
        self.assertEqual(removed["files_total"], 1)

        rebuilt = self.sync(rebuild=True)
        self.assertEqual(rebuilt["updated"], 1)
        self.assertEqual(rebuilt["would_rebuild"], False)


class TestSearch(SearchTestCase):
    def setUp(self):
        super().setUp()
        self.sync()

    def test_accent_insensitive_bm25_and_weights(self):
        s = searcher.Searcher(self.db_path)
        try:
            hits = s.search_hybrid("preguica")
            self.assertGreaterEqual(len(hits), 2)
            self.assertTrue(any(h["source"] == "posts" for h in hits))
            # Title hit ("Post sobre preguiça...") outranks body-only paper hit.
            self.assertEqual(hits[0]["path"], "Posts/hn/post.md")
            self.assertIsNone(hits[0]["score"])
        finally:
            s.close()

    def test_metadata_filters(self):
        s = searcher.Searcher(self.db_path)
        try:
            self.assertEqual([h["source"] for h in s.search_hybrid("preguica", area="agentes")], ["papers"])
            self.assertEqual([h["source"] for h in s.search_hybrid("preguica", nivel="fundamental")], ["papers"])
            self.assertEqual([h["source"] for h in s.search_hybrid("preguica", tag="tema/rlhf")], ["papers"])
            self.assertEqual([h["source"] for h in s.search_hybrid("preguica", rede="Hacker News")], ["posts"])
            self.assertEqual([h["source"] for h in s.search_hybrid("preguica", year_from=2024)], ["posts"])
            self.assertEqual([h["source"] for h in s.search_hybrid("preguica", source="papers")], ["papers"])
            self.assertEqual(s.search_hybrid("preguica", year_from=2030), [])
        finally:
            s.close()

    def test_catalogo_demotion(self):
        body = "# Experimento singular\n\nZeloquencia inexplicavel em sistema isolado.\n"
        header = '---\ntitulo: "Experimento singular"\narea: agentes\ntags: [experimento]\n---\n'
        self.write("Catalogo/testes/lista.md", header + body)
        self.write("Papers/testes/estudo.md", header + body)
        self.sync()

        s = searcher.Searcher(self.db_path)
        try:
            hits = s.search_hybrid("zeloquencia", k=10)
            self.assertEqual(len(hits), 2)
            self.assertEqual(hits[0]["source"], "papers")
            self.assertEqual(hits[1]["source"], "catalogo")
            cat_only = s.search_hybrid("zeloquencia", source="catalogo")
            self.assertEqual(cat_only[0]["source"], "catalogo")
        finally:
            s.close()

    def test_lexical_fallback_without_key_or_vectors(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            idx = service.MemoIndex(cfg=self.cfg)
            try:
                data = idx.search("preguica")
                self.assertEqual(data["mode"], "lexical")
                self.assertEqual(data["count"], 2)
                self.assertTrue(all(r["score"] is None for r in data["results"]))
                status = idx.status()
                self.assertEqual(status["mode"], "lexical")
                self.assertEqual(status["vectors"], 0)
            finally:
                idx.close()

        # Vectors exist, but no API key -> clean lexical fallback, no error.
        self.sync(embed=True, embedder=FakeEmbedder())
        with mock.patch.dict(os.environ, {}, clear=True):
            idx = service.MemoIndex(cfg=self.cfg)
            try:
                data = idx.search("preguica")
                self.assertEqual(data["mode"], "lexical")
                self.assertIsNone(data["results"][0]["score"])
            finally:
                idx.close()

        # Key present but API fails -> still lexical, zero errors.
        with mock.patch.dict(os.environ, {"EMBEDDING_API_KEY": "fake-key"}):
            idx = service.MemoIndex(cfg=self.cfg, embedder=mock.Mock(side_effect=RuntimeError("offline")))
            try:
                data = idx.search("preguica")
                self.assertEqual(data["mode"], "lexical")
                self.assertGreater(data["count"], 0)
            finally:
                idx.close()

    def test_mock_rrf_hybrid_fusion(self):
        # Store two chunks with controlled vectors: B wins vector rank, A wins lexical rank.
        st = store.Store(self.db_path)
        try:
            st.reset()
            a_fields = {"titulo": "Doc A", "tags": [], "metadata": {}}
            b_fields = {"titulo": "Doc B", "tags": [], "metadata": {}}
            import numpy as np
            st.replace_file(
                source="papers", rel_path="Papers/a.md", abs_path="Papers/a.md", fields=a_fields,
                mtime=1.0, size=10, sha256="a", chunks=[{"idx": 0, "heading": "", "text": "zeloquencia zeloquencia", "embed_text": "zeloquencia"}],
                vectors=np.array([[0.0, 1.0]], dtype=np.float32),
            )
            st.replace_file(
                source="papers", rel_path="Papers/b.md", abs_path="Papers/b.md", fields=b_fields,
                mtime=1.0, size=10, sha256="b", chunks=[{"idx": 0, "heading": "", "text": "texto neutro qualquer", "embed_text": "texto neutro"}],
                vectors=np.array([[1.0, 0.0]], dtype=np.float32),
            )
            st.set_meta("dim", "2")
        finally:
            st.close()

        s = searcher.Searcher(self.db_path)
        try:
            import numpy as np
            hits = s.search_hybrid("zeloquencia", np.array([1.0, 0.0], dtype=np.float32), k=5)
            self.assertEqual([h["path"] for h in hits], ["Papers/a.md", "Papers/b.md"])
            self.assertEqual(hits[0]["score"], 0.0)
            self.assertEqual(hits[1]["score"], 1.0)
            # Fused score A = 1/(K+2) + 0.3/(K+1) > fused score B = 1/(K+1)
            self.assertGreater(
                1 / (searcher.RRF_K + 2) + searcher.LEXICAL_WEIGHT / (searcher.RRF_K + 1),
                1 / (searcher.RRF_K + 1),
            )
        finally:
            s.close()

    def test_hybrid_service_with_fake_embedder(self):
        self.sync(embed=True, embedder=FakeEmbedder())
        with mock.patch.dict(os.environ, {"EMBEDDING_API_KEY": "test-key"}):
            idx = service.MemoIndex(cfg=self.cfg, embedder=FakeEmbedder())
            try:
                data = idx.search("preguica")
                self.assertEqual(data["mode"], "hybrid")
                self.assertTrue(all(r["score"] is not None for r in data["results"]))
                self.assertEqual(idx.status()["mode"], "hybrid")
            finally:
                idx.close()

    def test_similar_offline(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            idx = service.MemoIndex(cfg=self.cfg)
            try:
                data = idx.similar(path="Papers/agentes/webgpt.md", k=5)
                self.assertEqual(data["mode"], "lexical")
                self.assertEqual(data["path"], "Papers/agentes/webgpt.md")
                self.assertTrue(all(r["score"] is None for r in data["results"]))
                self.assertTrue(all(r["path"] != "Papers/agentes/webgpt.md" for r in data["results"]))
            finally:
                idx.close()


class TestMcpProtocol(SearchTestCase):
    def setUp(self):
        super().setUp()
        self.sync()
        self.server = mcp_server.McpServer(config_path=str(self.cfg_path))

    def tearDown(self):
        self.server.close()
        super().tearDown()

    def test_initialize_and_tools_list(self):
        init = self.server.handle_message({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
        self.assertEqual(init["result"]["serverInfo"]["name"], "community-memo-search")
        self.assertIn("tools", init["result"]["capabilities"])

        tools = self.server.handle_message({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        names = [t["name"] for t in tools["result"]["tools"]]
        self.assertEqual(names, ["memo_search", "memo_similar", "memo_status"])
        self.assertIn("papers", tools["result"]["tools"][0]["inputSchema"]["properties"]["source"]["enum"])

    def test_tools_call_and_stdio_serve(self):
        lines = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "memo_search", "arguments": {"query": "preguica", "area": "agentes"}}},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "memo_similar", "arguments": {"path": "Papers/agentes/webgpt.md", "k": 3}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "memo_status", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 5, "method": "unknown/method"},
        ]
        stdin = io.StringIO("\n".join(json.dumps(m) for m in lines) + "\n")
        stdout = io.StringIO()
        mcp_server.serve(self.server, stdin=stdin, stdout=stdout)
        responses = [json.loads(line) for line in stdout.getvalue().strip().splitlines()]
        self.assertEqual(len(responses), 5)  # notification produces no response
        self.assertEqual(responses[0]["id"], 1)
        search_payload = json.loads(responses[1]["result"]["content"][0]["text"])
        self.assertEqual(search_payload["mode"], "lexical")
        self.assertEqual(search_payload["count"], 1)
        self.assertEqual(search_payload["results"][0]["source"], "papers")
        similar_payload = json.loads(responses[2]["result"]["content"][0]["text"])
        self.assertEqual(similar_payload["mode"], "lexical")
        status_payload = json.loads(responses[3]["result"]["content"][0]["text"])
        self.assertEqual(status_payload["files"], 2)
        self.assertEqual(responses[4]["error"]["code"], -32601)


if __name__ == "__main__":
    unittest.main()
