---
titulo: "Inkling 2 Mini SQ10 em iGPU Intel Arc: 443 tok/s de prefill e 16,8 de decode"
autor: "@shikamirin"
rede: X
data: 2026-12-17
area: inferencia
url: https://x.com/shikamirin/status/2133359208259260683
tags: [post, rede/x, area/inferencia, tema/gpu, tema/on-device, tema/quantizacao, tema/modelos-pequenos]
---
# Inkling 2 Mini SQ10 em iGPU Intel Arc: 443 tok/s de prefill e 16,8 de decode

**@shikamirin** · X · 2026-12-17 · [post original](https://x.com/shikamirin/status/2133359208259260683)

## Resumo
O autor descreve a passagem de ajustes no llama.cpp para ler assembly de GPU com o Codex, rodando numa iGPU Intel Arc 140V com limite de 35 W. Com o Inkling 2 Mini SQ10 e um prompt de 9.206 tokens, ele relata 443,40 tok/s de prefill e 16,83 tok/s de decode, com KV em FP16 e sem speculative decoding.

## Trecho original
> From tweaking llama.cpp settings to reading GPU assembly with Codex.
>
> Intel Arc 140V iGPU · 35 W PL1
> Inkling 2 Mini SQ10 · 9,206-token prompt
> 443.40 tok/s prefill
> 16.83 tok/s decode
> FP16 KV · No speculation
>
> #IntelArc #SYCL #OpenAICodex #LocalLLM https://t.co/y9oa8z5z7c

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
