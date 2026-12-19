---
titulo: "PhiloLM: modelo de 112M treinado do zero só com textos de filosofia"
autor: "u/antcroca159"
rede: Reddit
data: 2026-11-21
area: modelos-pequenos-e-local
url: https://www.reddit.com/r/MachineLearning/comments/1y29vhb/philolm_a_112m_language_model_trained_from/
tags: [post, rede/reddit, area/modelos-pequenos-e-local, tema/modelos-pequenos, tema/dados, tema/otimizador, tema/gpu]
---
# PhiloLM: modelo de 112M treinado do zero só com textos de filosofia

**u/antcroca159** · Reddit r/MachineLearning · 2026-11-21 · [post original](https://www.reddit.com/r/MachineLearning/comments/1y29vhb/philolm_a_112m_language_model_trained_from/)

## Resumo
O autor treinou do zero o PhiloLM, um modelo de 112M de parâmetros, usando o corpus PhiloText, com 0,5 bilhão de tokens de enciclopédias de filosofia, livros em domínio público, resenhas e materiais educativos. Segundo ele, o modelo viu 1,5 bilhão de tokens em 15 horas em uma única Intel Arc A770 de 16 GB. A arquitetura usa grouped-query attention, atenção de janela deslizante, embeddings de bigramas e o otimizador Muon. Modelo, dataset e demo interativa foram publicados.

## Trecho original
> PhiloLM: a 112M language model trained from scratch on philosophy texts [P]
>
> I trained PhiloLM, a 112M-parameter language model from scratch using only openly available philosophy texts. The training corpus, PhiloText, contains 0.5B tokens from philosophy encyclopedias (SEP, IEP), public-domain books, reviews, textbooks, and educational resources. The model was trained on 1.5B tokens in 15 hours on a single Intel Arc A770 (16 GB). The architecture uses grouped-query attention, sliding-window […]

---
Mapa: [Modelos pequenos e LLM local](../../Mapas/modelos-pequenos-e-local.md) · [Início](../../README.md)
