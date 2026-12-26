---
titulo: "Gated and Higher-Rank Delta Learning generaliza atualizações residuais"
autor: "@yifanzhang_"
rede: X
data: 2026-12-25
area: arquiteturas
url: https://x.com/yifanzhang_/status/2136169974603690202
tags: [post, rede/x, area/arquiteturas, tema/atencao, tema/otimizador, tema/teoria, tema/pretreino]
---
# Gated and Higher-Rank Delta Learning generaliza atualizações residuais

**@yifanzhang_** · X · 2026-12-25 · [post original](https://x.com/yifanzhang_/status/2136169974603690202)

## Resumo
O post apresenta o Gated and Higher-Rank Delta Learning, extensão do Deep Delta Learning que transforma a escrita de cada camada em correção de erro chave-valor pela regra Delta. Segundo o autor, o novo método adiciona um gate e uma atualização de posto r derivados do mesmo objetivo de regressão ridge, generalizando HC/mHC e Attention Residuals.

## Trecho original
> A recent line of work, like HC/mHC and Attention Residuals, generalizes the standard residual stream.
> Deep Delta Learning (DDL) (https://arxiv.org/abs/2601.00417) turns each layer's write into a key–value error correction using the Delta Rule.
> Our new paper, Gated and Higher-Rank Delta Learning (https://arxiv.org/abs/2612.38228), adds a gate and a rank-r update to that rule, both derived from the same ridge […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
