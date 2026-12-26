# Busca local do community-memo

Índice local da coleção (`Papers`, `Posts`, `Mapas`, `Temas`, `Briefings`, `skills`, `root` e `Catalogo`), com **SQLite + FTS5 (BM25)** funcionando 100% offline, sem `pip install` e sem credencial. Opcionalmente, vetores de embedding fundem cosseno + BM25 por RRF.

Requisitos: **Python 3.10+** (stdlib). Modo híbrido: `numpy` + chave de API.

## Início rápido (offline, 2 comandos)

Na raiz do repositório:

```powershell
python -m search sync
python -m search query "como funcionam agentes com ferramentas"
```

O primeiro comando cria `search/community-memo.sqlite` (ignorado pelo Git) e indexa os `.md` da coleção; os seguintes reindexam só o que mudou (mtime + tamanho + sha256). Consultas levam milissegundos.

## Configuração (`search/config.json`)

- `sources`: cada entrada tem `name`, `path: ".."` (raiz do repositório) e `include` (globs). `catalogo` usa `source="catalogo"` com fator de despromoção `CATALOGO_FACTOR = 0.70`, para papers/posts anotados ganharem empates sem esconder títulos do catálogo.
- `db`: `community-memo.sqlite` (relativo a `search/`).
- `dimensions`: **1024** por padrão — ~80 MB de vetores float32 neste acervo contra ~320 MB em 4096, sem perda prática no ranking híbrido RRF.
- `embeddings`: `false` por padrão (offline).

## Embeddings opcionais (modo híbrido)

```powershell
pip install numpy
$env:EMBEDDING_API_KEY = "sua-chave"
# opcional: $env:EMBEDDING_API_BASE = "https://api.openai.com/v1"
python -m search sync --embed
python -m search query "RLHF para alinhamento"
```

Autenticação por variáveis de ambiente, nesta ordem: `EMBEDDING_API_KEY` → `OPENAI_API_KEY` → `OPENCODE_API_KEY`. Base URL: `EMBEDDING_API_BASE` → `OPENAI_BASE_URL` → `api_base` em `config.json` (padrão `https://api.openai.com/v1`). Nenhuma chave é gravada no projeto.

Exemplo opcional com o endpoint OpenCode Go (defina `model` e `dimensions` compatíveis no `config.json`):

```powershell
$env:OPENCODE_API_KEY = "sua-chave-go"
$env:EMBEDDING_API_BASE = "https://opencode.ai/inference/go/openai/v1"
python -m search sync --embed --rebuild
```

Sem vetores ou sem chave, as consultas caem automaticamente para BM25 (`mode: "lexical"`, `score: null`), sem erro. Fusão híbrida: `RRF_K=20`, `LEXICAL_WEIGHT=0.3`, `CANDIDATES=200` (cosseno + BM25 por posição).

## CLI

```powershell
python -m search sync --dry-run          # mostra o que mudaria, sem gravar
python -m search sync                    # incremental (offline)
python -m search sync --rebuild          # reconstrói o índice
python -m search sync --embed            # gera vetores dos chunks alterados

python -m search query "preguiça e calibração" --k 5
python -m search query "agentes" --area agentes --nivel fundamental --year-from 2023
python -m search query "RLHF" --source papers --tag "tema/rlhf" --rede "Hacker News"
python -m search query "WebGPT" --json --lexical-only

python -m search similar --path "Papers/agentes/2112.09332-webgpt-browser-assisted-question-answering-with-human.md" --k 5
python -m search status
```

Filtros disponíveis em `query`: `--source`, `--area`, `--tag`, `--rede`, `--nivel`, `--year-from`, `--lexical-only`, `--json`, `--k`. A busca FTS5 usa `unicode61 remove_diacritics 2` (insensível a acentos em PT-BR) e pesos `slug 3, titulo 3, heading 1.5, tags/area/autor/arxiv 2, body 1`.

## MCP (stdio, stdlib apenas)

`search/mcp_server.py` fala JSON-RPC 2.0 por linha e expõe `memo_search`, `memo_similar`, `memo_status`. Substitua `<REPO>` pelo caminho absoluto deste repositório.

**Claude Code / Antigravity** (`mcpServers`):

```json
{
  "mcpServers": {
    "community-memo": {
      "command": "python",
      "args": ["<REPO>/search/mcp_server.py"]
    }
  }
}
```

**OpenCode** (`mcp.servers`):

```json
{
  "mcp": {
    "servers": {
      "community-memo": {
        "type": "local",
        "command": ["python", "<REPO>/search/mcp_server.py"]
      }
    }
  }
}
```

## Estrutura

```
search/
  config.json      fontes, banco, chunking, dimensão de embedding
  config.py        carga de config e resolução de caminhos/globs
  chunking.py      frontmatter YAML-ish + chunks por headings
  store.py         SQLite: files (metadados), chunks (vetores float32), chunks_fts
  indexer.py       sync incremental (mtime+size+sha256), --embed/--rebuild/--dry-run
  embedding.py     cliente OpenAI-compatible opcional (env vars)
  searcher.py      BM25 + cosseno + RRF + filtros
  service.py       fachada MemoIndex (CLI e MCP)
  cli.py           python -m search ...
  mcp_server.py    servidor MCP stdio
  lock.py          trava de um sync por processo
  tests/           unittest (stdlib)
```

Testes: `python -X utf8 -m unittest discover -s search/tests -v` (na raiz do repositório).
