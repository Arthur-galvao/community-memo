---
titulo: "KV cache em dois níveis: 500K–1M de contexto em 16–24 GB"
autor: "@Vvsotnikov"
rede: X
data: 2026-12-03
area: memoria-rag-contexto
url: https://x.com/Vvsotnikov/status/2128559524474650700
veredito: não verificado
tags: [post, rede/x, area/memoria-rag-contexto, tema/compressao-de-contexto, tema/latencia, tema/on-device, veredito/nao-verificado, relevancia/alta]
---
# KV cache em dois níveis: 500K–1M de contexto em 16–24 GB

**@Vvsotnikov** · 2026-12-03 · [post original](https://x.com/Vvsotnikov/status/2128559524474650700) · ❤ 586 · 🔖 490

## Resumo
Segundo o autor, um KV cache em dois níveis dá 500K de contexto para o Inkling 2 Mini em placas de 16 GB e 1M de contexto em 24 GB. A técnica quantiza o KV na VRAM a 1,5 bits mantendo uma cópia Q8 na RAM, e prevê e busca blocos de bits mais altos da RAM para a VRAM. O autor afirma que isso é mais rápido e preciso que um KV Q4 ingênuo, com prefill e decode mais rápidos sem perda de desempenho.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** alta

## Texto original
> Our two-tier KV cache gives you 500K context for Inkling 2 Mini on 16 GB cards and 1M context on 24 GB!
>
> We quantize KV in VRAM to 1.5 bits while keeping a Q8 copy in RAM, and predict+prefetch higher-bit blocks of it from RAM to VRAM. It is faster and more accurate than the naive Q4 KV
>
> You get faster prefill and decode at zero performance loss
>
> This thing is so crazy, I originally didn’t believe it worked

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
