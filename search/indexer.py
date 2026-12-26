"""Incremental SQLite + FTS5 sync with optional vector embeddings."""
from __future__ import annotations

import hashlib
import os
import time
from datetime import datetime, timezone
from pathlib import Path

from .chunking import CHUNKER_VERSION, chunk_markdown
from .config import db_path, exclude_hit, include_hit, source_root
from .embedding import Embedder, require_api_key, resolve_api_base
from .lock import sync_lock
from .store import Store


def _walk_plan(cfg: dict, source: dict) -> tuple[Path, bool]:
    """Narrow os.walk to the literal directory prefix of includes, keeping sync fast."""
    base = source_root(cfg, source)
    includes = [p.replace("\\", "/").strip("/") for p in (source.get("include") or ["**/*.md"])]
    prefixes: list[list[str]] = []
    for pat in includes:
        segs = []
        for seg in pat.split("/"):
            if any(c in seg for c in "*?["):
                break
            segs.append(seg)
        prefixes.append(segs)
    common: list[str] = []
    if prefixes:
        common = prefixes[0]
        for other in prefixes[1:]:
            n = 0
            for a, b in zip(common, other):
                if a != b:
                    break
                n += 1
            common = common[:n]
    walk_root = base.joinpath(*common) if common else base
    if not walk_root.exists():
        walk_root = base
    recursive = bool(source.get("recursive", any("/" in p for p in includes)))
    if not recursive:
        walk_root = base
    return walk_root, recursive


def iter_source_files(cfg: dict, source: dict):
    """Yield (rel_posix_from_source_root, path, stat) for files under one source."""
    base = source_root(cfg, source)
    if not base.exists():
        return
    walk_root, recursive = _walk_plan(cfg, source)
    if not walk_root.exists():
        return
    include = source.get("include") or ["**/*.md"]
    exclude = source.get("exclude") or []
    for dirpath, dirnames, filenames in os.walk(walk_root):
        dir_rel = Path(dirpath).relative_to(base).as_posix() if Path(dirpath).is_relative_to(base) else ""
        if dir_rel == ".":
            dir_rel = ""
        if not recursive:
            dirnames[:] = []
        else:
            kept = []
            for d in sorted(dirnames):
                rel = f"{dir_rel}/{d}" if dir_rel else d
                if not exclude_hit(rel, exclude, is_dir=True):
                    kept.append(d)
            dirnames[:] = kept
        for name in sorted(filenames):
            full = Path(dirpath) / name
            rel = full.relative_to(base).as_posix() if full.is_relative_to(base) else name
            if exclude_hit(rel, exclude, is_dir=False):
                continue
            if not include_hit(rel, name, include):
                continue
            try:
                st = full.stat()
            except OSError:
                continue
            yield rel, full, st


def _pending_for_source(store: Store, cfg: dict, source: dict, *, rebuild: bool, dry_run: bool, log):
    name = str(source.get("name") or source["path"])
    existing = store.files_for_source(name)
    seen: set[str] = set()
    pending: list[dict] = []
    summary = {"scanned": 0, "unchanged": 0, "updated": 0, "removed": 0, "skipped": 0, "chunks_written": 0}
    max_bytes = int(cfg.get("max_file_bytes") or 0)
    max_chars = int(cfg["max_chunk_chars"])
    overlap = int(cfg["chunk_overlap_chars"])

    for rel, path, st in iter_source_files(cfg, source):
        summary["scanned"] += 1
        seen.add(rel)
        if max_bytes and st.st_size > max_bytes:
            summary["skipped"] += 1
            log(f"[sync] skip large file ({st.st_size} B): {name}/{rel}")
            continue
        row = existing.get(rel)
        if row and row["mtime"] == st.st_mtime and row["size"] == st.st_size and not rebuild:
            summary["unchanged"] += 1
            continue
        try:
            raw = path.read_bytes()
        except OSError as exc:
            summary["skipped"] += 1
            log(f"[sync] cannot read {name}/{rel}: {exc}")
            continue
        sha = hashlib.sha256(raw).hexdigest()
        if row and row["sha256"] == sha and not rebuild:
            summary["unchanged"] += 1
            if not dry_run and (row["mtime"] != st.st_mtime or row["size"] != st.st_size):
                store.touch_file(int(row["id"]), st.st_mtime, st.st_size)
            continue
        text = raw.decode("utf-8-sig", errors="replace")
        fields, chunks = chunk_markdown(text, filename=path.name, max_chars=max_chars, overlap=overlap)
        if not chunks:
            summary["skipped"] += 1
            continue
        pending.append(
            {
                "source": name,
                "rel": rel,
                "abspath": str(path.resolve()),
                "st": st,
                "sha": sha,
                "fields": fields,
                "chunks": chunks,
            }
        )
        summary["updated"] += 1
        summary["chunks_written"] += len(chunks)
    return name, existing, seen, pending, summary


def _needs_reset(store: Store, cfg: dict, want_embed: bool) -> bool:
    prev_model = store.get_meta("model") or ""
    prev_dims = store.get_meta("dimensions", "") or ""
    prev_chunker = store.get_meta("chunker_version") or ""
    want_dims = "" if cfg.get("dimensions") in (None, "", 0) else str(cfg["dimensions"])
    prev_embeddings = store.get_meta("embeddings") or "0"
    return bool(
        (prev_model and (prev_model != cfg["model"] or prev_dims != want_dims))
        or (prev_chunker and prev_chunker != CHUNKER_VERSION)
        or (want_embed and prev_embeddings != "1")
    )


def sync(
    cfg: dict,
    *,
    embed: bool = False,
    rebuild: bool = False,
    dry_run: bool = False,
    verbose: bool = False,
    log=print,
    embedder=None,
    lock_wait_s: float = 60.0,
) -> dict:
    """Incremental sync. dry_run takes no lock, creates no DB and calls no API."""
    if dry_run:
        return _run_sync(
            cfg, embed=embed, rebuild=rebuild, dry_run=True, verbose=verbose, log=log, embedder=embedder
        )
    db = db_path(cfg)
    with sync_lock(db, wait_s=lock_wait_s) as locked:
        if not locked:
            raise RuntimeError("another sync is running; try again later")
        return _run_sync(
            cfg, embed=embed, rebuild=rebuild, dry_run=False, verbose=verbose, log=log, embedder=embedder
        )


def _run_sync(
    cfg: dict, *, embed: bool, rebuild: bool, dry_run: bool, verbose: bool, log, embedder
) -> dict:
    started = time.monotonic()
    want_embed = bool(embed or cfg.get("embeddings"))
    db = db_path(cfg)
    store = Store(db, readonly=dry_run)
    try:
        would_reset = bool(rebuild) or _needs_reset(store, cfg, want_embed)
        if would_reset and dry_run:
            log("[sync] dry-run: would rebuild index")
        elif would_reset and not dry_run:
            store.reset()

        summary = {
            "scanned": 0,
            "unchanged": 0,
            "updated": 0,
            "removed": 0,
            "skipped": 0,
            "chunks_written": 0,
            "dry_run": dry_run,
            "would_rebuild": bool(would_reset and dry_run),
            "embed": want_embed,
            "model": cfg["model"],
            "tokens": 0,
        }
        configured_sources: set[str] = set()
        source_state: list[tuple[str, dict, set[str]]] = []
        pending: list[dict] = []

        for source in cfg.get("sources") or []:
            name = str(source.get("name") or source["path"])
            configured_sources.add(name)
            s_name, existing, seen, items, sub = _pending_for_source(
                store, cfg, source, rebuild=rebuild, dry_run=dry_run, log=log
            )
            for key in ("scanned", "unchanged", "updated", "removed", "skipped", "chunks_written"):
                summary[key] += sub[key]
            source_state.append((s_name, existing, seen))
            pending.extend(items)
            if verbose or dry_run or sub["updated"]:
                log(
                    f"[sync] {s_name}: {sub['scanned']} files, {sub['updated']} changed, "
                    f"{sub['unchanged']} unchanged"
                )

        # Deletions: files that disappeared from their source.
        for name, existing, seen in source_state:
            for rel, row in existing.items():
                if rel in seen:
                    continue
                summary["removed"] += 1
                if not dry_run:
                    with store.transaction():
                        store.delete_file(int(row["id"]))

        # Purge sources no longer present in config.
        for name in list(store.per_source()):
            if name in configured_sources:
                continue
            for row in store.files_for_source(name).values():
                summary["removed"] += 1
                if not dry_run:
                    with store.transaction():
                        store.delete_file(int(row["id"]))

        vectors_all = None
        if not dry_run and pending and want_embed:
            import numpy as np

            if embedder is None:
                require_api_key()
                embedder = Embedder(
                    api_base=resolve_api_base(cfg),
                    model=cfg["model"],
                    batch_size=int(cfg["batch_size"]),
                    timeout_s=float(cfg["timeout_s"]),
                    dimensions=cfg.get("dimensions"),
                )
            texts = [c["embed_text"] for item in pending for c in item["chunks"]]
            parts = []
            for start in range(0, len(texts), int(cfg["batch_size"])):
                batch = texts[start : start + int(cfg["batch_size"])]
                try:
                    parts.append(embedder.embed(batch))
                except Exception as exc:
                    raise RuntimeError(f"embedding failed at chunk {start}/{len(texts)}: {exc}") from exc
            vectors_all = np.vstack(parts).astype(np.float32) if parts else np.zeros((0, 0), dtype=np.float32)
            summary["tokens"] = int((embedder.usage or {}).get("prompt_tokens") or 0)

        if not dry_run and (pending or summary["removed"] or would_reset):
            with store.transaction():
                offset = 0
                for item in pending:
                    n = len(item["chunks"])
                    vecs = vectors_all[offset : offset + n] if vectors_all is not None else None
                    offset += n
                    store.replace_file(
                        source=item["source"],
                        rel_path=item["rel"],
                        abs_path=item["abspath"],
                        fields=item["fields"],
                        mtime=item["st"].st_mtime,
                        size=item["st"].st_size,
                        sha256=item["sha"],
                        chunks=item["chunks"],
                        vectors=vecs,
                    )
                store.set_meta("model", cfg["model"])
                store.set_meta("dimensions", "" if cfg.get("dimensions") in (None, "", 0) else str(cfg["dimensions"]))
                store.set_meta("chunker_version", CHUNKER_VERSION)
                store.set_meta("embeddings", "1" if want_embed else "0")
                if vectors_all is not None and vectors_all.shape[1]:
                    store.set_meta("dim", str(int(vectors_all.shape[1])))
                elif store.get_meta("dim") is None:
                    store.set_meta("dim", "0")
                store.set_meta("last_sync", datetime.now(timezone.utc).isoformat(timespec="seconds"))  # noqa: UP017
                store.bump_version()

        summary["files_total"] = store.file_count()
        summary["chunks_total"] = store.chunk_count()
        summary["vectors_total"] = store.vector_count()
        summary["wrote_changes"] = bool((pending or summary["removed"] or would_reset) and not dry_run)
        summary["elapsed_s"] = round(time.monotonic() - started, 3)
        return summary
    finally:
        store.close()
