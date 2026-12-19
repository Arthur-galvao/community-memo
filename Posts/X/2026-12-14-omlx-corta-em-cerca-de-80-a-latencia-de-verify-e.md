---
titulo: "oMLX corta em cerca de 80% a latência de verify e chega a 426 tok/s em Mac"
autor: "@bebuu_ai"
rede: X
data: 2026-12-14
area: inferencia
url: https://x.com/bebuu_ai/status/2132377554426138797
tags: [post, rede/x, area/inferencia, tema/decodificacao-especulativa, tema/latencia, tema/on-device, tema/modelos-pequenos]
---
# oMLX corta em cerca de 80% a latência de verify e chega a 426 tok/s em Mac

**@bebuu_ai** · X · 2026-12-14 · [post original](https://x.com/bebuu_ai/status/2132377554426138797)

## Resumo
O post relata que o oMLX fundiu uma atualização pure-MLX no PR #6203 que reduz em cerca de 80% a latência de verificação da decodificação especulativa em Macs Apple Silicon, sem kernels Metal customizados. O autor cita 426 tok/s no Qwen4-35B-A3B rodando em um Mac.

## Trecho original
> 426 tok/s on Qwen4-35B-A3B on a Mac. 🤯 crazy!!
>
> oMLX just merged a pure-MLX update (PR #6203) that slashes speculative decoding verify latency by ~80% across every Apple Silicon Mac, with zero custom Metal kernels.
>
> They replaced a slow Python loop with one vectorized MLX pass:…

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
