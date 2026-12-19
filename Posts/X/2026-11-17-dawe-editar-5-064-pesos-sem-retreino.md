---
titulo: "DAWE: editar 5.064 pesos sem retreino"
autor: "@llmluthor"
rede: X
data: 2026-11-17
area: modelos-pequenos-e-local
url: https://x.com/llmluthor/status/2122736693401080040
veredito: credível com ressalvas
tags: [post, rede/x, area/modelos-pequenos-e-local, tema/on-device, veredito/credivel-com-ressalvas, relevancia/media]
---
# DAWE: editar 5.064 pesos sem retreino

**@llmluthor** · 2026-11-17 · [post original](https://x.com/llmluthor/status/2122736693401080040) · ❤ 346 · 🔖 401

## Resumo
llmluthor reporta que editar 5.064 pesos de um modelo de 4 bi levou a acurácia de 20,1% para 88,2% num harness novo, sem gradient descent e sem mexer no harness antigo. Os números batem com a tabela do repo bandr-ai/dawe, mas são de uma rodada em 204 itens; o retreino (88,7%) fica quase igual à edição (88,2%).

## Avaliação
- **Veredito:** credível com ressalvas — Números conferem com o repo; uma rodada só e a alegação de 'matou o retreino' exagera.
- **Relevância:** média
- **Próximo passo:** Ler o repositório bandr-ai/dawe e avaliar se a edição de pesos ajuda a adaptar um modelo a um harness novo sem retreino.

## Texto original
> We might’ve killed retraining for harness changes.
>
> Our model broke on a new harness.
>
> We didn’t retrain it. We edited 5,064 weights. Out of 4 billion.
>
> 20.1% -> 88.2%
>
> No gradient descent. Old-harness accuracy didn’t move.
>
> DAWE(Data-Attributed Weight-Editing) is fully open 🔥 https://twitter.com/llmluthor/status/2122736693401080040/video/1

---
Mapa: [Modelos pequenos e LLM local](../../Mapas/modelos-pequenos-e-local.md) · [Início](../../README.md)
