---
titulo: "Multi-Branch Transformer: ramos paralelos com KV compartilhado"
autor: "@askalphaxiv"
rede: X
data: 2026-11-22
area: inferencia
url: https://x.com/askalphaxiv/status/2124379348031426749
veredito: não verificado
tags: [post, rede/x, area/inferencia, tema/latencia, veredito/nao-verificado, relevancia/media]
---
# Multi-Branch Transformer: ramos paralelos com KV compartilhado

**@askalphaxiv** · 2026-11-22 · [post original](https://x.com/askalphaxiv/status/2124379348031426749) · ❤ 403 · 🔖 251

## Resumo
Post de alphaXiv resume o paper de Multi-Branch Transformers: blocos treinados em paralelo que compartilham o cache KV (Joint-KV). Diz que o modelo convencional precisa de até 1,26x mais compute, com 34% menos KV e +51,4% de throughput em H200, em modelos MoE de 0,8B a 2,1B. Números de paper, em setup específico.

## Avaliação
- **Veredito:** não verificado — Números de paper em setup de escala específico; o paper não foi lido.
- **Relevância:** média
- **Próximo passo:** Ler o paper e verificar se os ganhos de throughput e de KV se mantêm fora do setup descrito antes de citar os números.

## Texto original
> "Multi-Branch Transformer"
>
> A potential way to scale Transformers might not be making them deeper or wider, but splitting them into multiple parallel branches.
>
> This paper introduces Multi-Branch Transformers (MBTs), which let multiple independently trained Transformer blocks to process the same input in parallel before combining their outputs.
>
> And by using their proposed Joint-KV, this lets these branches to share a KV cache instead of storing separate copies, reducing memory needs.
>
> Across MoE models from 0.8B to 2.1B parameters, scaling estimates suggest conventional Transformers require up to 1.26x more training compute to achieve the same validation loss.
>
> The final architecture also reduces KV-cache storage by up to 34% and improves decoding throughput by up to 51.4% on a single H200 GPU.
>
> https://www.alphaxiv.org/abs/2611.19800

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
