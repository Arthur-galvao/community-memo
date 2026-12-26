---
titulo: "StrideKV busca o KV cache a cada dois passos e ganha 66% de vazão"
autor: "@crazyMLguy"
rede: X
data: 2026-12-25
area: inferencia
url: https://x.com/crazyMLguy/status/2136263158927147054
tags: [post, rede/x, area/inferencia, tema/kv-cache, tema/serving, tema/batching, tema/latencia, tema/pesos-abertos]
---
# StrideKV busca o KV cache a cada dois passos e ganha 66% de vazão

**@crazyMLguy** · X · 2026-12-25 · [post original](https://x.com/crazyMLguy/status/2136263158927147054)

## Resumo
O post apresenta o StrideKV, que busca entradas do KV cache a cada outro passo de decodificação e reusa o que já está na GPU no passo intermediário, sincronizando a recuperação entre o batch e reduzindo transferências CPU-GPU. Com batch de 48, o autor relata 627,9 tok/s contra 378,3 tok/s do ShadowKV, e libera a implementação open-source.

## Trecho original
> 66% higher LLM throughput by simply fetching the KV cache less often
> StrideKV fetches KV cache entries every other decoding step, reusing what's already on the GPU in between.
> At a batch size of 48:
> • ShadowKV: 378.3 tok/s
> • StrideKV: 627.9 tok/s
> The trick? Synchronize KV cache retrieval across the batch and reduce CPU-to-GPU data transfers.
> Open-source implementation:
> https://github.com/iPPLab/StrideKV

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
