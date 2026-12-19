---
titulo: "Cache de prefixo: como acertos de cache cortam custo de inferência"
autor: "@_avichawla"
rede: X
data: 2026-11-29
area: inferencia
url: https://x.com/_avichawla/status/2126972446658163129
tags: [post, rede/x, area/inferencia, tema/kv-cache, tema/serving, tema/custo]
---
# Cache de prefixo: como acertos de cache cortam custo de inferência

**@_avichawla** · X · 2026-11-29 · [post original](https://x.com/_avichawla/status/2126972446658163129)

## Resumo
O post afirma que pesquisadores deixaram a inferência de LLMs 14x mais rápida e 90% mais barata, e explica que provedores dão desconto em tokens de entrada cacheados porque um acerto de cache pula o prefill. Ele lembra que o cache só funciona quando o texto cacheado é um prefixo exato, byte a byte, e lista três padrões que causam cache miss total: precisar de documentos A e B juntos, a mesma ordem de documentos trocada e novas rodadas de conversa que invalidam o cache.

## Trecho original
> Researchers made LLM inference 14x faster and 90% cheaper.
>
> The video below depicts the speedup in action.
>
> Providers discount cached input tokens by as much as 90% because a cache hit skips prefill compute entirely.
>
> For stable system prompts and tool definitions, hit rates of 60 to 85% are achievable, which makes it the highest-leverage inference optimization.
>
> But the cost saving only works when the cached text […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
