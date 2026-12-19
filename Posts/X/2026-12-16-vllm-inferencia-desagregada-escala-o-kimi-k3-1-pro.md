---
titulo: "vLLM: inferência desagregada escala o Kimi K3.1 Pro em GPUs AMD MI355X"
autor: "@vllm_project"
rede: X
data: 2026-12-16
area: inferencia
url: https://x.com/vllm_project/status/2133278991218065489
tags: [post, rede/x, area/inferencia, tema/serving, tema/kv-cache, tema/kernel, tema/gpu]
---
# vLLM: inferência desagregada escala o Kimi K3.1 Pro em GPUs AMD MI355X

**@vllm_project** · X · 2026-12-16 · [post original](https://x.com/vllm_project/status/2133278991218065489)

## Resumo
O projeto vLLM publica otimizações de inferência para GPUs AMD, escalando o Kimi K3.1 Pro com inferência desagregada no MI355X. Segundo o post, no AgentX eles chegaram a 63,1M de tokens totais por dólar com 2P3D e a 335 tokens por segundo por usuário com 1P1D. O blog cobre detalhes práticos, do cache KV distribuído aos kernels de decode em FlyDSL.

## Trecho original
> New blog on inference optimizations for AMD GPUs: scaling Kimi K3.1 Pro with disaggregated inference on MI355X.
>
> On AgentX, we reached 63.1M total tokens/$ with 2P3D and 335 TPS/user with 1P1D.
>
> We cover practical details, from distributed KV caching to FlyDSL decode kernels 👇

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
