---
titulo: "Cache de vault no Neon: US$0,60 → US$0,03 em 200K tokens de notas"
autor: "@shmidtqq"
rede: X
data: 2026-11-29
area: memoria-rag-contexto
url: https://x.com/shmidtqq/status/2127052992918532155
veredito: hype
tags: [post, rede/x, area/memoria-rag-contexto, tema/compressao-de-contexto, tema/harness, veredito/hype, relevancia/alta]
---
# Cache de vault no Neon: US$0,60 → US$0,03 em 200K tokens de notas

**@shmidtqq** · 2026-11-29 · [post original](https://x.com/shmidtqq/status/2127052992918532155) · ❤ 389 · 🔖 619

## Resumo
Segundo o autor, o mesmo modelo Gemini 4 Neon cai de US$0,60 para US$0,03 ao processar 200K tokens de notas quando o índice do vault é cacheado. Ele descreve manter o índice do vault como prefixo estável em cada prompt — com entrada cacheada a US$0,15 por 1M tokens, contra US$3 sem cache — e instalar ferramentas como cog e basic memory via configuração MCP. Cada sessão ainda começa vazia; a memória, segundo ele, passa a viver nos arquivos do vault.

## Avaliação
- **Veredito:** hype — Números/claims extraordinários sem fonte primária verificável no post; tratar como hype até reproduzir.
- **Relevância:** alta

## Texto original
> this f*cking gemini 4 neon second brain setup is actually insane
>
> the exact same neon model drops from $0.60 to $0.03 on 200K tokens of notes once you cache the vault index
>
> here is how to wire it in antigravity:
>
> 1/ pull one of these into your vault
> https://github.com/huytieu/COG-second-brain
> https://github.com/basicmachines-co/basic-memory
>
> 2/ drop it in ~/.gemini/config/mcp_config.json, then settings > customizations > installed mcp servers > refresh
>
> 3/ keep the vault index as a stable prefix on every prompt. cached input is $0.15 per 1M, not $3
>
> cog ships 33 skills and 10 agents. basic memory turns your [[wikilinks]] into a graph neon can walk. both open in obsidian
>
> every session still starts empty. your memory now lives in the files
>
> give this to your agent. no vault, no memory ↓

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
