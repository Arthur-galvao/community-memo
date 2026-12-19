---
titulo: "GGUFs do Qwen3.8 27B: quants Q4 e IQ3 mantêm 95% de recuperação entre 11 e 14 GB"
autor: "@bnjmn_marie"
rede: X
data: 2026-09-02
area: quantizacao-e-compressao
url: https://x.com/bnjmn_marie/status/2094981497430413606
tags: [post, rede/x, area/quantizacao-e-compressao, tema/quantizacao, tema/avaliacao, tema/modelos-pequenos, tema/baixa-precisao]
---
# GGUFs do Qwen3.8 27B: quants Q4 e IQ3 mantêm 95% de recuperação entre 11 e 14 GB

**@bnjmn_marie** · X · 2026-09-02 · [post original](https://x.com/bnjmn_marie/status/2094981497430413606)

## Resumo
O autor diz ter avaliado 15 GGUFs do Qwen3.8 27B, de Q4 a Q1, com mais de 150 milhões de tokens gerados. Segundo ele, vários quants Q4 e IQ3 ficaram acima de 95% de recuperação reduzindo o modelo para cerca de 11 a 14 GB, e abaixo de 11 GB os trade-offs ficaram bem menos claros, com o Q1 degradando a ponto de um modelo menor com quantização mais saudável ser melhor escolha.

## Trecho original
> I benchmarked 15 Qwen3.8 27B GGUFs from Q4 to Q1 using more than 150M generated tokens.
>
> Several Q4 and IQ3 quants stayed above the 95% recovery threshold while reducing the model to roughly 11–14 GB.
>
> Below 11 GB, the trade-offs became much less straightforward, and Q1 degraded enough that a smaller model at a healthier quantization would be a better choice.
>
> Analysis here:
> https://t.co/b9DuFbk0Ac

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
