---
titulo: "AMD: llama.cpp modificado acelera prefill 86% e decode 57% na R9700"
autor: "@swarogan"
rede: X
data: 2026-11-28
area: inferencia
url: https://x.com/swarogan/status/2126694778662215927
veredito: não verificado
tags: [post, rede/x, area/inferencia, tema/latencia, tema/on-device, veredito/nao-verificado, relevancia/alta]
---
# AMD: llama.cpp modificado acelera prefill 86% e decode 57% na R9700

**@swarogan** · 2026-11-28 · [post original](https://x.com/swarogan/status/2126694778662215927) · ❤ 508 · 🔖 341

## Resumo
Segundo o autor, uma versão modificada do llama.cpp acelera em até 86% o prefill e em 57% a geração de tokens sem trocar a placa de vídeo. Na Radeon AI PRO R9700, ele reporta prefill de 700 para 1300 tok/s e decode de 35 para 55 tok/s com o modelo Swift 1.5 Qwen3.8-27B, Q6_K_L + MTP. O projeto suporta RDNA 3, 3.5 e 4, e RDNA 2 de forma experimental, com link para o GitHub na primeira resposta.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** alta

## Texto original
> Wait, AMD GPUs were capable of this all along?
>
> Up to 86% faster prefill and 57% faster token generation. Without replacing the graphics card.
>
> A modified version of llama.cpp is sufficient.
>
> Results on Radeon AI PRO R9700:
> - Prefill: 700 -> 1300 tok/s
> - Decode: 35 -> 55 tok/s
>
> Model: Swift 1.5 Qwen3.8-27B, Q6_K_L + MTP.
>
> The project supports RDNA 3, 3.5, and 4, as well as RDNA 2 experimentally.
>
> Link to GitHub in the first reply.
>
> https://x.com/swarogan/status/2126228659560177910

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
