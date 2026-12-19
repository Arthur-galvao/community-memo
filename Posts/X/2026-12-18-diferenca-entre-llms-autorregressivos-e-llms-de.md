---
titulo: "Diferença entre LLMs autorregressivos e LLMs de difusão"
autor: "@akshay_pachaar"
rede: X
data: 2026-12-18
area: arquiteturas
url: https://x.com/akshay_pachaar/status/2133983318853210167
tags: [post, rede/x, area/arquiteturas, tema/difusao, tema/atencao, tema/kv-cache]
---
# Diferença entre LLMs autorregressivos e LLMs de difusão

**@akshay_pachaar** · X · 2026-12-18 · [post original](https://x.com/akshay_pachaar/status/2133983318853210167)

## Resumo
O autor explica que gerar 500 tokens não exige necessariamente 500 passagens sequenciais pelo modelo: modelos autorregressivos estendem a resposta um token por vez, enquanto modelos de difusão com máscara preveem várias posições juntas e repetem até completar a resposta. Ele lembra que ambos podem usar os mesmos componentes de transformer, como embeddings, atenção e feed-forward, mas são treinados de forma diferente, um para prever o próximo token e o outro para preencher tokens mascarados aleatoriamente. Ele também destaca que a atenção causal permite cachear chaves e valores no modo autorregressivo.

## Trecho original
> Autoregressive LLMs vs. diffusion LLMs, clearly explained:
>
> (a popular LLM interview question)
>
> Generating 500 tokens doesn't always require 500 sequential passes through the model.
>
> Autoregressive models extend a response one token at a time. Masked diffusion models predict several positions together, then repeat until the response is complete.
>
> Both can use the same transformer pieces (embeddings, attention, […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
