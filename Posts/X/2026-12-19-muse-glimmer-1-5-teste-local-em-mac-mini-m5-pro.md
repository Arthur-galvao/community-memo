---
titulo: "Muse Glimmer 1.5: teste local em Mac mini M5 Pro mostra contexto de 1M"
autor: "@pratikg"
rede: X
data: 2026-12-19
area: inferencia
url: https://x.com/pratikg/status/2134153094640611779
tags: [post, rede/x, area/inferencia, tema/quantizacao, tema/on-device, tema/decodificacao-especulativa, tema/gpu]
---
# Muse Glimmer 1.5: teste local em Mac mini M5 Pro mostra contexto de 1M

**@pratikg** · X · 2026-12-19 · [post original](https://x.com/pratikg/status/2134153094640611779)

## Resumo
O autor relata ter testado o Muse Glimmer 1.5, modelo denso de 30B, em um Mac mini com M5 Pro de 64GB. Segundo o post, três formatos de quantização sustentaram contexto de 1M com o mesmo escore 50/50, e o llama.cpp em 4 bits atingiu 18,23 tok/s em contexto de 512, chegando a 71,85 tok/s com decodificação especulativa DFlash-2.

## Trecho original
> 🔥 Day 1 Benchmark: Meta Superintelligence Labs just dropped Muse Glimmer 1.5 Open-weights
>
> I just tested it on my 64GB M5 Pro Mac mini.
>
> Here's what stood out to me:
> > 30B dense model
> > It supports 1M context
> > It achieves 1M context with only 13 layers attending over all tokens (instead of all 52 layers) with a much shorter sliding window attention for the remaining 39 layers. This is why you see the KV-cache for […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
