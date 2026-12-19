---
titulo: "Narmer: plugin de KV cache compacta contexto de 4M tokens sem retreinar"
autor: "@timgilmour"
rede: X
data: 2026-12-18
area: inferencia
url: https://x.com/timgilmour/status/2133928724147872013
tags: [post, rede/x, area/inferencia, tema/kv-cache, tema/compressao-de-contexto, tema/kernel, tema/gpu]
---
# Narmer: plugin de KV cache compacta contexto de 4M tokens sem retreinar

**@timgilmour** · X · 2026-12-18 · [post original](https://x.com/timgilmour/status/2133928724147872013)

## Resumo
O autor apresenta o Narmer, plugin de KV cache para LLMs que, segundo ele, mantém a memória do cache global fixa mesmo com mais de 4M de tokens, sem retreinar ou ajustar o modelo. O projeto usa núcleo em Rust sem dependências, ABI C99 e kernels nativos para ROCm e CUDA, com foco inicial em Qwen4 35B A3B e Gemma 4.

## Trecho original
> Well, almost time for the holiday season, so i've whipped up a little gift for you all.  Narmer is a kvcache plugin for LLMs, which can pack 4M+ context, with minimal accuracy loss (and usually speedups), into very low filesizes (megabytes to hundreds of megabytes).  Zero-dependency Rust core, C99 ABI, and native ROCm + CUDA kernels.
>
> Standard LLM KV caches grow until your GPU runs out of memory. I built Narmer to […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
