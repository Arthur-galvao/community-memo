---
titulo: "LoopMax acelera Looped Transformers em média 9,9×"
autor: "@TheAITimeline"
rede: X
data: 2026-12-15
area: inferencia
url: https://x.com/TheAITimeline/status/2132797064560136298
tags: [post, rede/x, area/inferencia, tema/decodificacao-especulativa, tema/recorrencia, tema/latencia, tema/serving]
---
# LoopMax acelera Looped Transformers em média 9,9×

**@TheAITimeline** · X · 2026-12-15 · [post original](https://x.com/TheAITimeline/status/2132797064560136298)

## Resumo
O post apresenta o LoopMax, que acelera Looped Transformers prevendo vários tokens em paralelo com loops rasos e verificando blocos draft em conjunto com o modelo completo. Em três modelos looped, o autor relata aceleração média de 9,9× no decoding, quase 2× mais rápido que o DFlash, aceitando mais de 16 tokens por verificação.

## Trecho original
> This paper's LoopMax speeds up Looped Transformers by predicting multiple tokens in parallel using shallow loops, then verifying multiple draft blocks together using the full model.
> Across 3 Looped Transformers, it achieves an average 9.9x decoding speedup, nearly 2x faster than DFlash, while accepting over 16 tokens per verification pass.
> https://www.alphaxiv.org/abs/2612.11533
>
> LoopMax acelera Looped Transformers […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
