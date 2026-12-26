#!/usr/bin/env python3
"""Zero-dependency MCP server over stdio for community-memo (JSON-RPC 2.0 line-based).

stdout carries ONLY JSON-RPC messages; all diagnostics go to stderr.
Tools: memo_search, memo_similar, memo_status.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parent
REPO_ROOT = PACKAGE_ROOT.parent
for path in (str(REPO_ROOT), str(PACKAGE_ROOT)):
    if path not in sys.path:
        sys.path.insert(0, path)

try:
    from search.service import MemoIndex
except ImportError:  # running standalone from the search/ directory
    from service import MemoIndex

SERVER_NAME = "community-memo-search"
SERVER_VERSION = "1.0.0"
DEFAULT_PROTOCOL_VERSION = "2024-11-05"
SUPPORTED_PROTOCOL_VERSIONS = ("2024-11-05", "2025-03-26", "2025-06-18")

MAX_K = 25
MAX_SNIPPET_CHARS = 2000
MAX_ERROR_CHARS = 400
MAX_TEXT_CHARS = 4000
MAX_PATH_CHARS = 512


def _redact(text: str) -> str:
    out = str(text or "")
    out = re.sub(r"(?i)(bearer\s+)[A-Za-z0-9._~+/=-]+", r"\1[redacted]", out)
    out = re.sub(r"\b(?:sk-|oc_sk_|st_|rt_)[A-Za-z0-9._-]{8,}", "[redacted]", out)
    return out


def _safe_exception_message(exc: BaseException, context: str = "") -> str:
    name = type(exc).__name__
    detail = _redact(str(exc)).strip()
    message = f"{context}: {name}: {detail}" if context else f"{name}: {detail}"
    if len(message) > MAX_ERROR_CHARS:
        message = message[: MAX_ERROR_CHARS - 3] + "..."
    return message


def _log(message: str) -> None:
    try:
        print(f"[{SERVER_NAME}] {_redact(message)}", file=sys.stderr, flush=True)
    except Exception:  # noqa: BLE001, S110 - stderr logging is best-effort
        pass


def _clip(text, limit: int) -> str:
    value = str(text or "")
    return value if len(value) <= limit else value[: limit - 3] + "..."


def _clamp_k(value, default: int) -> int:
    if value is None or value == "" or isinstance(value, bool):
        return default
    try:
        return max(1, min(int(value), MAX_K))
    except (TypeError, ValueError):
        return default


def _tool_ok(payload) -> dict:
    return {"content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False, separators=(",", ":"))}], "isError": False}


def _tool_error(message: str) -> dict:
    return {"content": [{"type": "text", "text": str(message)}], "isError": True}


def _truncate_results(payload: dict, k: int) -> dict:
    if not isinstance(payload, dict):
        return payload
    results = payload.get("results")
    if isinstance(results, list):
        trimmed = []
        for item in results[:k]:
            if isinstance(item, dict):
                item = dict(item)
                snippet = item.get("snippet")
                if isinstance(snippet, str) and len(snippet) > MAX_SNIPPET_CHARS:
                    item["snippet"] = _clip(snippet, MAX_SNIPPET_CHARS)
            trimmed.append(item)
        payload["results"] = trimmed
        if "count" in payload:
            payload["count"] = len(trimmed)
    return payload


def _error_response(msg_id, code: int, message: str) -> dict:
    return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": int(code), "message": str(message)}}


class McpServer:
    def __init__(self, config_path: str | None = None, db: str | None = None, index=None) -> None:
        self.config_path = config_path
        self.db = db
        self._index = index

    def _get_index(self) -> MemoIndex:
        if self._index is None:
            self._index = MemoIndex(self.config_path, db=self.db)
        return self._index

    def close(self) -> None:
        if self._index is not None:
            self._index.close()
            self._index = None

    def _source_names(self) -> list[str]:
        try:
            sources = self._get_index().cfg.get("sources") or []
        except Exception as exc:  # noqa: BLE001 - keep the server alive on tool errors
            _log(f"could not read configured sources: {_safe_exception_message(exc)}")
            return []
        return [s["name"] for s in sources if isinstance(s, dict) and isinstance(s.get("name"), str)]

    def list_tools(self) -> list[dict]:
        source_prop: dict = {"type": "string", "description": "Optional source filter."}
        names = self._source_names()
        if names:
            source_prop["enum"] = names
        return [
            {
                "name": "memo_search",
                "description": (
                    "Search the community-memo collection by BM25/FTS5 (offline) and optionally "
                    "hybrid vector cosine + BM25 when embeddings and an API key are available. "
                    "Returns ranked chunks with metadata filters."
                ),
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "string", "description": "Natural-language query (PT-BR)."},
                        "k": {"type": "integer", "description": f"Max results (1-{MAX_K}).", "default": 8, "minimum": 1, "maximum": MAX_K},
                        "source": source_prop,
                        "area": {"type": "string"},
                        "tag": {"type": "string"},
                        "rede": {"type": "string"},
                        "nivel": {"type": "string"},
                        "year_from": {"type": "integer"},
                        "lexical_only": {"type": "boolean", "default": False},
                    },
                    "required": ["query"],
                    "additionalProperties": False,
                },
            },
            {
                "name": "memo_similar",
                "description": "Find files similar to an indexed file (pass 'path').",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "path": {"type": "string", "description": "Repository-relative file path."},
                        "k": {"type": "integer", "description": f"Max results (1-{MAX_K}).", "default": 5, "minimum": 1, "maximum": MAX_K},
                    },
                    "required": ["path"],
                    "additionalProperties": False,
                },
            },
            {
                "name": "memo_status",
                "description": "Show index status: file/chunk/vector counts, per-source stats, mode and database path.",
                "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
            },
        ]

    def call_tool(self, name, arguments) -> dict:
        if not isinstance(name, str) or not name.strip():
            return _tool_error("Tool call is missing a tool name.")
        if arguments is None:
            arguments = {}
        if not isinstance(arguments, dict):
            return _tool_error("Tool arguments must be a JSON object.")
        name = name.strip()
        if name == "memo_search":
            return self._tool_search(arguments)
        if name == "memo_similar":
            return self._tool_similar(arguments)
        if name == "memo_status":
            return self._tool_status()
        return _tool_error(f"Unknown tool: {_clip(name, 80)}")

    def _payload_result(self, payload, k: int) -> dict:
        if isinstance(payload, dict) and payload.get("error"):
            return _tool_error(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
        if not isinstance(payload, dict):
            payload = {"results": payload}
        return _tool_ok(_truncate_results(payload, k))

    def _tool_search(self, arguments: dict) -> dict:
        query = arguments.get("query")
        if not isinstance(query, str) or not query.strip():
            return _tool_error("memo_search requires a non-empty string 'query'.")
        query = query.strip()
        if len(query) > MAX_TEXT_CHARS:
            return _tool_error(f"memo_search 'query' is too long (max {MAX_TEXT_CHARS} characters).")
        k = _clamp_k(arguments.get("k"), 8)
        year_from = arguments.get("year_from")
        if year_from in ("", None):
            year_from = None
        else:
            try:
                year_from = int(year_from)
            except (TypeError, ValueError):
                return _tool_error("memo_search 'year_from' must be an integer.")
        try:
            payload = self._get_index().search(
                query,
                k=k,
                source=arguments.get("source"),
                area=arguments.get("area"),
                tag=arguments.get("tag"),
                rede=arguments.get("rede"),
                nivel=arguments.get("nivel"),
                year_from=year_from,
                lexical_only=bool(arguments.get("lexical_only", False)),
            )
        except Exception as exc:  # noqa: BLE001 - keep the server alive on tool errors
            message = _safe_exception_message(exc, "memo_search failed")
            _log(message)
            return _tool_error(message)
        return self._payload_result(payload, k)

    def _tool_similar(self, arguments: dict) -> dict:
        path = arguments.get("path")
        if not isinstance(path, str) or not path.strip():
            return _tool_error("memo_similar requires a string 'path'.")
        path = path.strip()
        if len(path) > MAX_PATH_CHARS:
            return _tool_error(f"memo_similar 'path' is too long (max {MAX_PATH_CHARS} characters).")
        k = _clamp_k(arguments.get("k"), 5)
        try:
            payload = self._get_index().similar(path=path, k=k)
        except Exception as exc:  # noqa: BLE001 - keep the server alive on tool errors
            message = _safe_exception_message(exc, "memo_similar failed")
            _log(message)
            return _tool_error(message)
        return self._payload_result(payload, k)

    def _tool_status(self) -> dict:
        try:
            payload = self._get_index().status()
        except Exception as exc:  # noqa: BLE001 - keep the server alive on tool errors
            message = _safe_exception_message(exc, "memo_status failed")
            _log(message)
            return _tool_error(message)
        return _tool_ok(payload if isinstance(payload, dict) else {"status": payload})

    def _initialize(self, params: dict) -> dict:
        requested = params.get("protocolVersion")
        version = requested if isinstance(requested, str) and requested in SUPPORTED_PROTOCOL_VERSIONS else DEFAULT_PROTOCOL_VERSION
        return {
            "protocolVersion": version,
            "capabilities": {"tools": {}},
            "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
        }

    def handle_message(self, message) -> dict | None:
        if isinstance(message, list):
            return _error_response(None, -32600, "Invalid Request: batches are not supported")
        if not isinstance(message, dict):
            return _error_response(None, -32600, "Invalid Request")
        has_id = "id" in message
        msg_id = message.get("id")
        if message.get("jsonrpc") != "2.0":
            return _error_response(msg_id if has_id else None, -32600, "Invalid Request: jsonrpc must be '2.0'") if has_id else None
        method = message.get("method")
        if not isinstance(method, str) or not method:
            if has_id and ("result" in message or "error" in message):
                return None
            return _error_response(msg_id, -32600, "Invalid Request: missing method") if has_id else None
        if not has_id:  # notification
            return None
        params = message.get("params")
        if params is None:
            params = {}
        if not isinstance(params, dict):
            return _error_response(msg_id, -32602, "Invalid params: expected an object")
        try:
            if method == "initialize":
                result = self._initialize(params)
            elif method in ("notifications/initialized", "ping"):
                result = {}
            elif method == "tools/list":
                result = {"tools": self.list_tools()}
            elif method == "tools/call":
                result = self.call_tool(params.get("name"), params.get("arguments"))
            else:
                return _error_response(msg_id, -32601, f"Method not found: {_clip(method, 80)}")
        except Exception as exc:  # noqa: BLE001 - keep the server alive on tool errors
            message_text = _safe_exception_message(exc, "Internal error")
            _log(f"error handling {method}: {message_text}")
            return _error_response(msg_id, -32603, message_text)
        return {"jsonrpc": "2.0", "id": msg_id, "result": result}


def _configure_stdio() -> None:
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is None:
            continue
        try:
            reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (TypeError, ValueError, OSError):
            pass


def _write_message(stream, message: dict) -> None:
    stream.write(json.dumps(message, ensure_ascii=False, separators=(",", ":")) + "\n")
    stream.flush()


def serve(server: McpServer, stdin=None, stdout=None) -> None:
    stdin = stdin if stdin is not None else sys.stdin
    stdout = stdout if stdout is not None else sys.stdout
    for raw_line in stdin:
        line = raw_line.strip().lstrip("\ufeff").strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except (json.JSONDecodeError, ValueError):
            _write_message(stdout, _error_response(None, -32700, "Parse error: invalid JSON"))
            continue
        try:
            response = server.handle_message(message)
        except Exception as exc:  # noqa: BLE001 - keep the server alive on tool errors
            _log(f"unhandled error: {_safe_exception_message(exc)}")
            response = _error_response(None, -32603, "Internal error")
        if response is not None:
            _write_message(stdout, response)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="mcp_server.py", description="MCP stdio server for community-memo search.")
    parser.add_argument("--config", default=None, help="path to config.json")
    parser.add_argument("--db", default=None, help="override sqlite database path")
    return parser


def main(argv=None) -> int:
    _configure_stdio()
    args = build_parser().parse_args(argv)
    server = McpServer(config_path=args.config, db=args.db)
    try:
        serve(server)
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        server.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
