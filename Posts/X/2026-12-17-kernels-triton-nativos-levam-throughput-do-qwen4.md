---
titulo: "Kernels Triton nativos levam throughput do Qwen4-35B-A3B a 1.553,5 tok/s no Ascend"
autor: "@superalesha"
rede: X
data: 2026-12-17
area: inferencia
url: https://x.com/superalesha/status/2133708220590100920
tags: [post, rede/x, area/inferencia, tema/kernel, tema/gpu, tema/serving, tema/latencia]
---
# Kernels Triton nativos levam throughput do Qwen4-35B-A3B a 1.553,5 tok/s no Ascend

**@superalesha** · X · 2026-12-17 · [post original](https://x.com/superalesha/status/2133708220590100920)

## Resumo
O autor relata que, em duas placas Huawei Ascend 910B4 de 32GB, o DeepSeek-V4.1-Flash-1214 identificou kernels Ascend bloqueados por uma lista CUDA e escreveu kernels Triton nativos. Segundo o post, isso teria elevado o throughput com 64 usuários de 482,5 para 1.553,5 tok/s no Qwen4-35B-A3B e reduzido o P99 de TTFT de 56,9s para 1,31s.

## Trecho original
> DeepSeek-V4.1-Flash-1214 was NEVER trained on Huawei Ascend 910B4, and it still crushed a top Western flagship on it!
>
> InfoQ China gave both models two 32GB 910B4 cards to optimize Qwen4-35B-A3B. On the first compile Qwen4 spammed endless "!!!!!!!!" with no errors. DeepSeek spotted a CUDA whitelist freezing 4 Ascend kernels, wrote native Triton kernels with unit tests, and pushed 64-user throughput from 482.5 to […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
