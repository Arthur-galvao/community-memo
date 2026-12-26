---
titulo: "Autor relata 4,2M de tokens em memória fixa abaixo de 12 MB"
autor: "@RealAntonShur"
rede: X
data: 2026-12-25
area: memoria-rag-contexto
url: https://x.com/RealAntonShur/status/2136500241696231426
tags: [post, rede/x, area/memoria-rag-contexto, tema/kv-cache, tema/contexto-longo, tema/compressao-de-contexto, tema/memoria]
---
# Autor relata 4,2M de tokens em memória fixa abaixo de 12 MB

**@RealAntonShur** · X · 2026-12-25 · [post original](https://x.com/RealAntonShur/status/2136500241696231426)

## Resumo
O autor afirma ter processado continuamente mais de 4,2 milhões de tokens com footprint fixo O(1) abaixo de 12 MB, cabendo inteiro na cache L3 de um laptop, sem crescimento do KV cache nem deriva da norma dos operadores. Segundo o post, o método escalaria para mais de 100 milhões de tokens sem acrescentar um byte de RAM.

## Trecho original
> Funny timing. Just ran 4.2M+ tokens continuously in a fixed O(1) footprint (\<12 MB, fits entirely inside laptop L3 cache).
> Zero KV-cache growth. Zero operator-norm drift. Scales to 100M+ without adding a single byte of RAM.
> Linear KV scaling was always a choice, not a law of physics KEK

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
