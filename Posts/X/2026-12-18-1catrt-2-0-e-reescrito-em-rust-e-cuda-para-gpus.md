---
titulo: "1CatRT 2.0 é reescrito em Rust e CUDA para GPUs NVIDIA V100"
autor: "@barryxv6"
rede: X
data: 2026-12-18
area: inferencia
url: https://x.com/barryxv6/status/2133905533338067421
tags: [post, rede/x, area/inferencia, tema/kernel, tema/gpu, tema/serving, tema/latencia]
---
# 1CatRT 2.0 é reescrito em Rust e CUDA para GPUs NVIDIA V100

**@barryxv6** · X · 2026-12-18 · [post original](https://x.com/barryxv6/status/2133905533338067421)

## Resumo
O autor anuncia o 1CatRT 2.0, antes 1Cat-vLLM, reconstruído do zero para a NVIDIA V100, com 406 mil linhas de Rust e CUDA, 2.127 kernels AOT sem spill, contexto de 512K e início a frio em 9 segundos, sem Python, PyTorch ou Triton.

## Trecho original
> 1CatRT 2.0 is here.
>
> Formerly 1Cat-vLLM, now rebuilt from scratch for NVIDIA V100.
>
> • 406K lines of Rust + CUDA
> • 2,127 spill-free AOT kernels
> • No Python, PyTorch or Triton
> • 512K context
> • 9s cold start
>
> Make Volta Fast Again.
>
> https://t.co/5lIK2MDeCi

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
