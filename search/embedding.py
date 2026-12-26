"""Optional OpenAI-compatible embeddings client (stdlib HTTP; numpy required only when used)."""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request

from .config import DEFAULT_API_BASE

KEY_ENV_VARS = ("EMBEDDING_API_KEY", "OPENAI_API_KEY", "OPENCODE_API_KEY")
BASE_ENV_VARS = ("EMBEDDING_API_BASE", "OPENAI_BASE_URL")


class EmbeddingError(RuntimeError):
    pass


def resolve_api_key() -> str | None:
    """Standard env-var auth only: EMBEDDING_API_KEY -> OPENAI_API_KEY -> OPENCODE_API_KEY."""
    for name in KEY_ENV_VARS:
        value = os.environ.get(name, "").strip()
        if value:
            return value
    return None


def resolve_api_base(cfg: dict | None = None) -> str:
    """Base URL: EMBEDDING_API_BASE -> OPENAI_BASE_URL -> config.json api_base (default)."""
    for name in BASE_ENV_VARS:
        value = os.environ.get(name, "").strip()
        if value:
            return value.rstrip("/")
    configured = ((cfg or {}).get("api_base") or "").strip()
    return (configured or DEFAULT_API_BASE).rstrip("/")


def require_api_key() -> str:
    token = resolve_api_key()
    if token:
        return token
    raise EmbeddingError(
        "No embedding API key found. Set EMBEDDING_API_KEY, OPENAI_API_KEY or OPENCODE_API_KEY "
        "for hybrid mode, or run offline with BM25/FTS5 (no key needed)."
    )


def _redact(text: str, token: str | None = None) -> str:
    value = str(text or "")
    if token:
        value = value.replace(token, "[redacted]")
    value = re.sub(r"(?i)(bearer\s+)[A-Za-z0-9._~+/=-]+", r"\1[redacted]", value)
    value = re.sub(r"\b(?:oc_sk_|sk-|st_|rt_)[A-Za-z0-9._-]{8,}", "[redacted]", value)
    return value


class Embedder:
    def __init__(
        self,
        api_base: str = DEFAULT_API_BASE,
        model: str = "text-embedding-3-large",
        batch_size: int = 32,
        timeout_s: float = 60.0,
        dimensions: int | None = None,
        token: str | None = None,
        max_retries: int = 3,
    ) -> None:
        self.api_base = api_base.rstrip("/")
        self.model = model
        self.batch_size = max(1, int(batch_size))
        self.timeout_s = float(timeout_s)
        self.dimensions = int(dimensions) if dimensions else None
        self.token = token or require_api_key()
        self.max_retries = max_retries
        self.calls = 0
        self.usage = {"prompt_tokens": 0, "total_tokens": 0}

    def _post(self, inputs: list[str]):
        import numpy as np

        body: dict = {"model": self.model, "input": inputs, "encoding_format": "float"}
        if self.dimensions:
            body["dimensions"] = self.dimensions
        req = urllib.request.Request(
            f"{self.api_base}/embeddings",
            data=json.dumps(body).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.token}",
                "Content-Type": "application/json",
                "User-Agent": "community-memo-search/1.0",
            },
            method="POST",
        )
        last_error: Exception | None = None
        for attempt in range(self.max_retries + 1):
            try:
                with urllib.request.urlopen(req, timeout=self.timeout_s) as resp:
                    payload = json.loads(resp.read())
                data = sorted(payload.get("data") or [], key=lambda d: int(d.get("index", 0)))
                if len(data) != len(inputs):
                    raise EmbeddingError(f"expected {len(inputs)} embeddings, got {len(data)}")
                arr = np.asarray([d["embedding"] for d in data], dtype=np.float32)
                if arr.ndim != 2 or arr.shape[0] != len(inputs):
                    raise EmbeddingError("unexpected embedding response shape")
                usage = payload.get("usage") or {}
                self.usage["prompt_tokens"] += int(usage.get("prompt_tokens") or 0)
                self.usage["total_tokens"] += int(usage.get("total_tokens") or 0)
                self.calls += 1
                return arr
            except urllib.error.HTTPError as exc:
                raw = _redact(exc.read().decode("utf-8", "replace")[:400], self.token)
                last_error = EmbeddingError(f"embedding API HTTP {exc.code}: {raw}")
                if exc.code in (408, 409, 425, 429, 500, 502, 503, 504) and attempt < self.max_retries:
                    time.sleep(min(15.0, 1.5 ** attempt))
                    continue
                raise last_error from exc
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                last_error = EmbeddingError(f"embedding API network error: {_redact(str(exc), self.token)}")
                if attempt < self.max_retries:
                    time.sleep(min(15.0, 1.5 ** attempt))
                    continue
                raise last_error from exc
        raise last_error or EmbeddingError("embedding request failed")

    def embed(self, texts: list[str]):
        import numpy as np

        if not texts:
            return np.zeros((0, 0), dtype=np.float32)
        parts = [self._post(texts[start : start + self.batch_size]) for start in range(0, len(texts), self.batch_size)]
        out = np.vstack(parts).astype(np.float32)
        norms = np.linalg.norm(out, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        return out / norms
