"""Configuration loading and path/glob helpers for the community-memo search package."""
from __future__ import annotations

import copy
import fnmatch
import json
import os
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parent
DEFAULT_CONFIG_PATH = PACKAGE_ROOT / "config.json"
DEFAULT_API_BASE = "https://api.openai.com/v1"

DEFAULTS = {
    "model": "text-embedding-3-large",
    "api_base": DEFAULT_API_BASE,
    "db": "community-memo.sqlite",
    "embeddings": False,
    "dimensions": 1024,
    "batch_size": 32,
    "timeout_s": 60,
    "max_chunk_chars": 1400,
    "chunk_overlap_chars": 160,
    "max_file_bytes": 1_500_000,
    "sources": [],
}


def _merge(base: dict, override: dict) -> dict:
    out = copy.deepcopy(base)
    for key, value in (override or {}).items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = _merge(out[key], value)
        else:
            out[key] = value
    return out


def load_config(path=None) -> dict:
    """Load config.json; relative paths resolve against the config file's directory."""
    cfg_path = Path(path) if path else DEFAULT_CONFIG_PATH
    override = {}
    if cfg_path.exists():
        override = json.loads(cfg_path.read_text(encoding="utf-8-sig"))
    cfg = _merge(DEFAULTS, override)
    cfg["_config_path"] = str(cfg_path.resolve())
    cfg["_base_dir"] = str(cfg_path.resolve().parent)
    return cfg


def base_dir(cfg: dict) -> Path:
    return Path(cfg.get("_base_dir") or PACKAGE_ROOT)


def resolve_path(cfg: dict, value) -> Path:
    """Resolve a config path (absolute, ~, or relative to the config directory)."""
    p = Path(os.path.expandvars(str(value))).expanduser()
    if not p.is_absolute():
        p = base_dir(cfg) / p
    return p


def db_path(cfg: dict) -> Path:
    return resolve_path(cfg, cfg["db"])


def source_root(cfg: dict, source: dict) -> Path:
    return resolve_path(cfg, source.get("path", ".."))


def include_hit(rel_posix: str, name: str, patterns) -> bool:
    for pat in patterns or []:
        p = pat.replace("\\", "/").strip("/")
        candidates = [p]
        # In glob semantics `dir/**/*.md` also matches files directly in `dir/`.
        if "/**/" in p:
            candidates.append(p.replace("/**/", "/", 1))
        if p.startswith("**/"):
            candidates.append(p[3:])
        for c in candidates:
            if fnmatch.fnmatch(name, c) or fnmatch.fnmatch(rel_posix, c):
                return True
    return False


def exclude_hit(rel_posix: str, patterns, is_dir: bool = False) -> bool:
    rel = rel_posix.replace("\\", "/").strip("/")
    parts = [p for p in rel.split("/") if p]
    name = parts[-1] if parts else ""
    for pat in patterns or []:
        p = pat.replace("\\", "/").strip()
        if not p:
            continue
        if p.endswith("/**"):
            base = p[:-3].strip("/")
            dirs = parts if is_dir else parts[:-1]
            for seg in dirs:
                if fnmatch.fnmatch(seg, base):
                    return True
            continue
        if fnmatch.fnmatch(rel, p) or fnmatch.fnmatch(name, p):
            return True
    return False
