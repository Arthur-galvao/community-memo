---
titulo: "Pré-treino com brackets economiza 21B de tokens em modelo de 3B"
autor: "@joelniklaus"
rede: X
data: 2026-12-20
area: pretreino-e-dados
url: https://x.com/joelniklaus/status/2134673127364022776
tags: [post, rede/x, area/pretreino-e-dados, tema/pretreino, tema/dados-sinteticos, tema/contexto-longo, tema/escala]
---
# Pré-treino com brackets economiza 21B de tokens em modelo de 3B

**@joelniklaus** · X · 2026-12-20 · [post original](https://x.com/joelniklaus/status/2134673127364022776)

## Resumo
O post, aceito na ICLR 2027, relata que um warm-up de 500 steps, cerca de 1,05B tokens, em sequências sintéticas de brackets antes do pré-treino regular economizou pelo menos 21B tokens num modelo de 3B. Com a mistura Marin, o modelo alcançou 62,3 de média em dez benchmarks após 63B tokens, contra 62,0 após 84B sem o warm-up.

## Trecho original
> Accepted at ICLR 2027: Brackets saved us at least 21B pretraining tokens at 3B parameters.
> Pre-pretraining is a short warm-up before regular pretraining. We trained on synthetic bracket sequences for 500 steps, about 1.05B tokens.
> We used Marin, a training mix of mostly web text. Across ten benchmarks grouped into four categories, our model averaged 62.3 after 63B pretraining tokens. Without the warm-up, it scored […]

---
Mapa: [Pré-treino, dados e escala](../../Mapas/pretreino-e-dados.md) · [Início](../../README.md)
