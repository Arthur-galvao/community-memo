---
titulo: "Quantizações GGUF do DeepSeek V4.1 Flash exigem cerca de 200 GB"
autor: "@bnjmn_marie"
rede: X
data: 2026-12-18
area: quantizacao-e-compressao
url: https://x.com/bnjmn_marie/status/2133907610327736394
tags: [post, rede/x, area/quantizacao-e-compressao, tema/quantizacao, tema/pesos-abertos, tema/avaliacao]
---
# Quantizações GGUF do DeepSeek V4.1 Flash exigem cerca de 200 GB

**@bnjmn_marie** · X · 2026-12-18 · [post original](https://x.com/bnjmn_marie/status/2133907610327736394)

## Resumo
bnjmn_marie relata que os GGUF do DeepSeek-V4.1-Flash-1214 precisam de 200 GB para preservar o comportamento do original: acima disso, as avaliações ficam parecidas com o modelo cheio, e abaixo há degradação severa, forte sob 150 GB. Diz ter feito checkpoints de 120 GB e 90 GB ainda não publicados; o de 120 GB seria o melhor nesse tamanho, mas longe do original.

## Trecho original
> DeepSeek-V4.1-Flash-1214 GGUFs: you need 200 GB
>
> My GGUF evals say that it still looks like the original model at 200 GB or above (text weights only).
>
> For my 120 GB and 90 GB checkpoints (not released yet), they work, but they are far from the original
>
> Below 200 GB, you will see degradation. It's severe below 150 GB.
>
> I managed to make a 120 GB checkpoint (dondon) that is OK, and it looks like the best at this […]

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
