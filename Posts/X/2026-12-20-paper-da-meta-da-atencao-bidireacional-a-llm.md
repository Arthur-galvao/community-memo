---
titulo: "Paper da Meta dá atenção bidireacional a LLM preservando KV cache"
autor: "@TheAITimeline"
rede: X
data: 2026-12-20
area: arquiteturas
url: https://x.com/TheAITimeline/status/2134821939621556322
tags: [post, rede/x, area/arquiteturas, tema/atencao, tema/kv-cache, tema/contexto-longo, tema/pretreino]
---
# Paper da Meta dá atenção bidireacional a LLM preservando KV cache

**@TheAITimeline** · X · 2026-12-20 · [post original](https://x.com/TheAITimeline/status/2134821939621556322)

## Resumo
O post resume um paper da Meta que dá atenção bidirecional a LLMs autorregressivos sem perder o reuso do KV cache, permitindo que chaves anteriores incorporem contexto recém-gerado. Segundo a publicação, a atenção padrão exige 15–26% mais compute de treino para igualar a loss do BCA, que também melhora a recuperação em contexto longo até 128K tokens.

## Trecho original
> This Meta paper gave autoregressive LLMs bidirectional attention while preserving KV-cache reuse, letting earlier keys incorporate newly generated context.
> Standard attention requires 15-26% more training compute to match BCA’s loss, while BCA also improves long-context retrieval up to 128K tokens.
> https://www.alphaxiv.org/abs/2612.22625
>
> Paper da Meta dá atenção bidirecional a LLMs autorregressivos preservando […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
