"""Markdown frontmatter parsing and heading-aware chunking (stdlib only)."""
from __future__ import annotations

import re
from pathlib import Path

HEADING_RE = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t]*$")
CLOSING_HASHES_RE = re.compile(r"[ \t]+#+[ \t]*$")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
FIELD_RE = re.compile(r"^([A-Za-z0-9_\-]+):(.*)$")
CHUNKER_VERSION = "1"

TEXT_FIELDS = ("titulo", "area", "autor", "rede", "data", "tipo", "nivel", "veredito", "arxiv", "url")
INT_FIELDS = ("ano", "citacoes")


def _clean(value: str, limit: int = 160) -> str:
    return " ".join(str(value or "").replace("\ufeff", "").split())[:limit].strip()


def _parse_scalar(raw: str):
    """Parse a YAML-ish scalar: quoted string, inline list, int, or plain string."""
    val = str(raw or "").strip()
    if not val:
        return ""
    # Strip inline comment only when it follows whitespace and is outside quotes/brackets.
    if val[0] in "\"'" and len(val) >= 2:
        quote = val[0]
        end = val.find(quote, 1)
        if end > 0:
            inner = val[1:end].replace('\\"', '"').replace("\\'", "'")
            return inner.strip()
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        out = []
        for part in inner.split(","):
            item = part.strip().strip("\"'").strip()
            if item:
                out.append(item)
        return out
    return val.strip("\"'").strip()


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Parse a simple YAML frontmatter block without external dependencies."""
    text = text.lstrip("\ufeff")
    if not text.startswith("---"):
        return {}, text
    lines = text.splitlines(keepends=True)
    if lines[0].strip() != "---":
        return {}, text
    end = None
    for i in range(1, min(len(lines), 200)):
        if lines[i].strip() in ("---", "..."):
            end = i
            break
    if end is None:
        return {}, text

    meta: dict = {}
    nested_key: str | None = None
    for raw_line in lines[1:end]:
        line = raw_line.rstrip("\r\n")
        m = FIELD_RE.match(line)
        if m and not line.startswith((" ", "\t")):
            key = m.group(1).strip()
            val = _parse_scalar(m.group(2))
            meta[key] = val
            nested_key = key if val == "" else None
        elif nested_key and line.startswith((" ", "\t")) and line.strip() and not line.strip().startswith("#"):
            nm = FIELD_RE.match(line.strip())
            if nm:
                existing = meta.get(nested_key)
                if not isinstance(existing, dict):
                    existing = {}
                    meta[nested_key] = existing
                existing[nm.group(1).strip()] = _parse_scalar(nm.group(2))
        elif nested_key and not line.strip():
            nested_key = None
    return meta, "".join(lines[end + 1 :])


def _as_list(value) -> list[str]:
    if value is None or value == "":
        return []
    if isinstance(value, list):
        return [_clean(v, 120) for v in value if _clean(v, 120)]
    return [_clean(v, 120) for v in re.split(r"[,;]", str(value)) if _clean(v, 120)]


def _as_int(value):
    if value is None or value == "":
        return None
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return None


def normalize_metadata(meta: dict, *, filename: str = "", body: str = "") -> dict:
    """Map frontmatter fields to the columns stored on `files`."""
    h1 = first_h1(body)
    stem = Path(filename).stem if filename else ""
    fallback_title = h1 or stem.replace("-", " ").replace("_", " ")

    tags = _as_list(meta.get("tags"))
    author = _clean(meta.get("autor") or "")
    if not author and meta.get("autores"):
        author = ", ".join(_as_list(meta.get("autores")))[:1000]

    fields = {
        "titulo": _clean(meta.get("titulo") or meta.get("name") or fallback_title, 300) or "untitled",
        "area": _clean(meta.get("area"), 120),
        "autor": author,
        "rede": _clean(meta.get("rede"), 120),
        "data": _clean(meta.get("data"), 40),
        "ano": _as_int(meta.get("ano")),
        "tipo": _clean(meta.get("tipo"), 120),
        "nivel": _clean(meta.get("nivel"), 120),
        "citacoes": _as_int(meta.get("citacoes")),
        "veredito": _clean(meta.get("veredito"), 120),
        "tags": tags,
        "arxiv": _clean(meta.get("arxiv"), 60),
        "url": _clean(meta.get("url"), 500),
    }
    known = set(TEXT_FIELDS) | set(INT_FIELDS) | {"tags", "aliases", "autores", "name", "description", "metadata"}
    extra = {k: v for k, v in meta.items() if k not in known}
    nested = meta.get("metadata")
    if isinstance(nested, dict):
        extra.update({k: v for k, v in nested.items() if k not in known})
    return {**fields, "metadata": extra}


def _heading_text(line: str) -> tuple[int, str] | None:
    m = HEADING_RE.match(line)
    if not m:
        return None
    text = CLOSING_HASHES_RE.sub("", m.group(2)).strip()
    if not text:
        return None
    return len(m.group(1)), text


def first_h1(body: str) -> str | None:
    fence_char = ""
    fence_len = 0
    for line in body.splitlines():
        fm = FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)
            if not fence_char:
                fence_char, fence_len = marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                fence_char, fence_len = "", 0
            continue
        if fence_char:
            continue
        parsed = _heading_text(line)
        if parsed is not None and parsed[0] == 1:
            return _clean(parsed[1], 300)
    return None


def _split_sections(body: str):
    sections: list[tuple[str, str]] = []
    heading = ""
    buf: list[str] = []
    fence_char = ""
    fence_len = 0
    for line in body.splitlines():
        fm = FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)
            if not fence_char:
                fence_char, fence_len = marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                fence_char, fence_len = "", 0
            buf.append(line)
            continue
        if not fence_char:
            parsed = _heading_text(line)
            if parsed is not None:
                text = "\n".join(buf).strip()
                if text:
                    sections.append((heading, text))
                heading = _clean(parsed[1], 200)
                buf = []
                continue
        buf.append(line)
    text = "\n".join(buf).strip()
    if text:
        sections.append((heading, text))
    return sections


def hard_split(text: str, max_chars: int, overlap: int) -> list[str]:
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        end = min(n, i + max_chars)
        if end < n:
            window = text[i:end]
            cut = max(
                window.rfind("\n\n"),
                window.rfind("\n"),
                window.rfind(". "),
                window.rfind("? "),
                window.rfind("! "),
            )
            if cut > max_chars * 0.55:
                end = i + cut + (2 if window[cut : cut + 2] == "\n\n" else 1)
        piece = text[i:end].strip()
        if piece:
            out.append(piece)
        if end >= n:
            break
        i = max(i + 1, end - overlap)
    return out


def split_text(text: str, max_chars: int = 1400, overlap: int = 160) -> list[str]:
    text = text.strip()
    if not text:
        return []
    max_chars = max(50, int(max_chars))
    overlap = max(0, min(int(overlap), max_chars // 2))
    if len(text) <= max_chars:
        return [text]
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    chunks: list[str] = []
    cur = ""
    for para in paras:
        if len(para) > max_chars:
            if cur:
                chunks.append(cur)
                cur = ""
            chunks.extend(hard_split(para, max_chars, overlap))
            continue
        if not cur:
            cur = para
        elif len(cur) + 2 + len(para) <= max_chars:
            cur += "\n\n" + para
        else:
            chunks.append(cur)
            tail = cur[-overlap:].strip() if overlap else ""
            if tail and len(tail) + 2 + len(para) <= max_chars:
                cur = tail + "\n\n" + para
            else:
                cur = para
    if cur:
        chunks.append(cur)
    return chunks


def chunk_markdown(
    text: str,
    filename: str = "",
    max_chars: int = 1400,
    overlap: int = 160,
) -> tuple[dict, list[dict]]:
    """Return (normalized metadata, chunks); each chunk has idx, heading, text, embed_text, char_len."""
    meta, body = parse_frontmatter(text)
    fields = normalize_metadata(meta, filename=filename, body=body)

    context = "\n".join(
        str(v)
        for v in (
            fields["titulo"],
            fields["area"],
            ", ".join(fields["tags"]),
            fields["autor"],
            fields["arxiv"],
        )
        if v
    )

    chunks: list[dict] = []
    for heading, section in _split_sections(body):
        for piece in split_text(section, max_chars=max_chars, overlap=overlap):
            lines = [context] if context else []
            if heading:
                lines.append(heading)
            lines.append(piece)
            embed_text = "\n".join(line for line in lines if line)[:20000]
            chunks.append(
                {
                    "idx": len(chunks),
                    "heading": heading,
                    "text": piece,
                    "embed_text": embed_text,
                    "char_len": len(piece),
                }
            )

    if not chunks:
        base = context or fields["titulo"]
        chunks.append(
            {
                "idx": 0,
                "heading": "",
                "text": base,
                "embed_text": base,
                "char_len": len(base),
            }
        )
    return fields, chunks
