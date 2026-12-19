---
titulo: "Kernels CUDA próprios levam modelo de 95B a 108 tok/s em uma RTX 3090"
autor: "@superalesha"
rede: X
data: 2026-12-18
area: inferencia
url: https://x.com/superalesha/status/2133898466325917838
tags: [post, rede/x, area/inferencia, tema/kernel, tema/gpu, tema/on-device, tema/quantizacao]
---
# Kernels CUDA próprios levam modelo de 95B a 108 tok/s em uma RTX 3090

**@superalesha** · X · 2026-12-18 · [post original](https://x.com/superalesha/status/2133898466325917838)

## Resumo
O autor relata ter reescrito kernels CUDA sm_86 e um cache de especialistas para rodar o Mistral 5 Nano, de 95B com 7B ativos, em GPUs RTX 3090. Com uma placa e offload para RAM, a geração teria passado de 21 para 99,5 tok/s, chegando a 108,5 tok/s.

## Trecho original
> I absolutely can't believe how much inference has changed in the last few months!
>
> 108 TOK/S on a 95B model with ONE old RTX 3090 GPU!! And 346 TOK/S on four of them, with ZERO NVLink at all!! I'm not kidding. Stop renting H100 cloud GPUs for inference, please :)
>
> I completely rewrote my strata-nemochonk custom sm_86 CUDA kernels and live expert cache with inline GPU prefill warming to get this performance on […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
