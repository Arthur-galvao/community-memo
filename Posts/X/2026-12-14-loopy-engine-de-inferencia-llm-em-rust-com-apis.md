---
titulo: "loopy: engine de inferência LLM em Rust com APIs OpenAI e Anthropic"
autor: "@thecsguy"
rede: X
data: 2026-12-14
area: inferencia
url: https://x.com/thecsguy/status/2132537548153221353
tags: [post, rede/x, area/inferencia, tema/serving, tema/decodificacao-especulativa, tema/kernel, tema/gpu, tema/batching]
---
# loopy: engine de inferência LLM em Rust com APIs OpenAI e Anthropic

**@thecsguy** · X · 2026-12-14 · [post original](https://x.com/thecsguy/status/2132537548153221353)

## Resumo
O autor abre o código do loopy, um motor de inferência LLM self-hosted escrito do zero em Rust, sem runtime Python. O post destaca carregamento GGUF por mmap sem cópia, kernels quantizados GEMV/MMA e MoE fundidos, CUDA graphs, decodificação especulativa MTP/DSpark, batching contínuo e APIs OpenAI e Anthropic.

## Trecho original
> I'm open-sourcing loopy: a self-hosted LLM inference engine written from scratch in Rust
>
> Zero Python runtime. Zero-copy mmap GGUF loading, custom quantized GEMV/MMA and fused MoE kernels, CUDA graphs, MTP/DSpark speculative decoding, continuous batching, OpenAI + Anthropic APIs,…

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
