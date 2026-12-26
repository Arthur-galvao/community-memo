---
titulo: "Zero Entropy Speculative Decoding acelera decode sem mudar distribuição"
autor: "@TheAITimeline"
rede: X
data: 2026-12-22
area: inferencia
url: https://x.com/TheAITimeline/status/2135218434158010782
tags: [post, rede/x, area/inferencia, tema/decodificacao-especulativa, tema/latencia, tema/serving, tema/custo]
---
# Zero Entropy Speculative Decoding acelera decode sem mudar distribuição

**@TheAITimeline** · X · 2026-12-22 · [post original](https://x.com/TheAITimeline/status/2135218434158010782)

## Resumo
O post apresenta o Zero Entropy Speculative Decoding, que torna as saídas do modelo mais previsíveis para o modelo draft ao compartilhar a aleatoriedade usada na amostragem de tokens. Segundo a publicação, sem treino extra nem mudança de arquitetura, o método dá 15% de aceleração sobre DFlash-2 preservando a distribuição exata, ou 32% com menos de 1% de diferença em precisão.

## Trecho original
> Zero Entropy Speculative Decoding makes LLM outputs more predictable to draft models by simply sharing the randomness used for token sampling.
> Without additional training or architectural changes, this achieves 15% faster decoding than DFlash-2 while preserving the exact output distribution, or 32% faster with less than a 1% difference in benchmark accuracy.
> https://arxiv.org/abs/2612.25280
>
> O post apresenta o Zero […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
