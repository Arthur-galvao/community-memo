"""Command-line interface: python -m search <sync|query|similar|status>."""
from __future__ import annotations

import argparse
import json
import os
import sys

from .config import load_config
from .indexer import sync
from .service import MemoIndex


def _print_search(data: dict) -> None:
    print(f"mode: {data.get('mode')}  query: {data.get('query')}  results: {data.get('count')}")
    for r in data.get("results") or []:
        score = f"{r['score']:.4f}" if r.get("score") is not None else "bm25"
        meta = " ".join(
            str(v) for v in (r.get("area"), r.get("ano"), r.get("rede"), r.get("nivel")) if v
        )
        meta = f" ({meta})" if meta else ""
        print(f"{score}  [{r['source']}] {r['path']}{meta}")
        print(f"       {r.get('title', '')} — {r.get('snippet', '')[:220]}")
    if not data.get("results"):
        print(data.get("error") or "no results")


def _cmd_sync(args, cfg) -> int:
    summary = sync(
        cfg,
        embed=args.embed,
        rebuild=args.rebuild,
        dry_run=args.dry_run,
        verbose=args.verbose,
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


def _cmd_query(args, cfg) -> int:
    idx = MemoIndex(cfg=cfg)
    try:
        data = idx.search(
            args.query,
            k=args.k,
            source=args.source,
            area=args.area,
            tag=args.tag,
            rede=args.rede,
            nivel=args.nivel,
            year_from=args.year_from,
            lexical_only=args.lexical_only,
        )
    finally:
        idx.close()
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        _print_search(data)
    return 0


def _cmd_similar(args, cfg) -> int:
    idx = MemoIndex(cfg=cfg)
    try:
        data = idx.similar(path=args.path, k=args.k)
    finally:
        idx.close()
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        if data.get("error"):
            print(data["error"])
            for c in data.get("candidates") or []:
                print("  -", c)
        else:
            print(f"mode: {data.get('mode')}  path: {data.get('path')}")
            for r in data.get("results") or []:
                score = f"{r['score']:.4f}" if r.get("score") is not None else "bm25"
                print(f"{score}  [{r['source']}] {r['path']}  {r.get('title', '')}")
    return 0


def _cmd_status(args, cfg) -> int:
    idx = MemoIndex(cfg=cfg)
    try:
        print(json.dumps(idx.status(), ensure_ascii=False, indent=2))
    finally:
        idx.close()
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="search",
        description="Offline-first BM25/FTS5 search for the community-memo collection (optional hybrid embeddings).",
    )
    ap.add_argument("--config", default=None, help="path to config.json")
    ap.add_argument("--db", default=None, help="override sqlite database path")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("sync", help="incrementally index changed Markdown files")
    p.add_argument("--embed", action="store_true", help="generate optional vector embeddings (needs numpy + API key)")
    p.add_argument("--rebuild", action="store_true", help="rebuild the index from scratch")
    p.add_argument("--dry-run", action="store_true", help="show what would change without writing or calling any API")
    p.add_argument("--verbose", action="store_true")
    p.set_defaults(func=_cmd_sync)

    p = sub.add_parser("query", help="search the collection")
    p.add_argument("query")
    p.add_argument("--k", type=int, default=8)
    p.add_argument("--source", default=None)
    p.add_argument("--area", default=None)
    p.add_argument("--tag", default=None)
    p.add_argument("--rede", default=None)
    p.add_argument("--nivel", default=None)
    p.add_argument("--year-from", type=int, default=None)
    p.add_argument("--lexical-only", action="store_true")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=_cmd_query)

    p = sub.add_parser("similar", help="find files similar to an indexed file")
    p.add_argument("--path", required=True, help="repository-relative file path")
    p.add_argument("--k", type=int, default=5)
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=_cmd_similar)

    p = sub.add_parser("status", help="show index status")
    p.set_defaults(func=_cmd_status)
    return ap


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:  # noqa: BLE001, S110 - best-effort stream reconfigure
            pass
    args = build_parser().parse_args(argv)
    cfg = load_config(args.config)
    if args.db:
        cfg["db"] = args.db
    try:
        return int(args.func(args, cfg) or 0)
    except BrokenPipeError:
        try:
            devnull = os.open(os.devnull, os.O_WRONLY)
            os.dup2(devnull, sys.stdout.fileno())
        except Exception:  # noqa: BLE001, S110 - best-effort broken pipe cleanup
            pass
        return 0
