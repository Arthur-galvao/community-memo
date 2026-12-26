---
titulo: "Proteger a camada KV de maior erro não é a melhor escolha"
autor: "@i_mranjan"
rede: X
data: 2026-12-25
area: memoria-rag-contexto
url: https://x.com/i_mranjan/status/2136439343128670363
tags: [post, rede/x, area/memoria-rag-contexto, tema/kv-cache, tema/compressao-de-contexto, tema/baixa-precisao, tema/interpretabilidade]
---
# Proteger a camada KV de maior erro não é a melhor escolha

**@i_mranjan** · X · 2026-12-25 · [post original](https://x.com/i_mranjan/status/2136439343128670363)

## Resumo
O post cita um paper segundo o qual a camada do KV cache com maior erro não é necessariamente a que se deve proteger: restaurar as chaves da camada 0 deu 169 respostas corretas, contra apenas 8 da camada de pior erro. O autor menciona ainda que o método KeepL0 retém 98,25% da capacidade em FP8.

## Trecho original
> The KV Cache layer with the highest error might be the wrong one to protect. I came across a paper that proves why: restoring layer 0's keys gave 169 correct answers, while the worst-error layer gave just 8. And KeepL0 retains 98.25% of FP8 capacity.
> https://arxiv.org/abs/2612.38796v1

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
