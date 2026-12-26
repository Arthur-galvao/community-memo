---
titulo: "MFlashKV gera até 9,2× mais rápido com RTX 5090 e NVMe"
autor: "@saladday"
rede: X
data: 2026-12-25
area: inferencia
url: https://x.com/saladday/status/2136400575201702388
tags: [post, rede/x, area/inferencia, tema/kv-cache, tema/batching, tema/gpu, tema/serving, tema/latencia]
---
# MFlashKV gera até 9,2× mais rápido com RTX 5090 e NVMe

**@saladday** · X · 2026-12-25 · [post original](https://x.com/saladday/status/2136400575201702388)

## Resumo
O post relata um teste do MFlashKV com o Qwen4-35B-A3B numa única RTX 5090 mais SSD NVMe, obtendo até 9,2× a vazão de decodificação do SGLang apenas em GPU, na mesma precisão. O autor linka o blog técnico e o modelo no Hugging Face e diz que novos modelos e hardwares estão em preparação.

## Trecho original
> Turns out MFlashKV scales down pretty well 👀
> We ran Qwen4-35B-A3B on a single RTX 5090 + NVMe SSD and got up to 9.2× the decode throughput of GPU-only SGLang at the same precision.
> More models and hardware in the works.⚡️
> 📝 Blog: https://saladday1-qwen4-mflashkv.static.hf.space/
> 🤗 Hugging Face: https://huggingface.co/saladday1/Qwen4-35B-A3B-MFlashKV

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
