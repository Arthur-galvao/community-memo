---
titulo: "Polyphase Looped Language Models treina loops com mais estabilidade"
autor: "@zekunwang28"
rede: X
data: 2026-12-25
area: arquiteturas
url: https://x.com/zekunwang28/status/2136171282395799983
tags: [post, rede/x, area/arquiteturas, tema/recorrencia, tema/pretreino, tema/teoria, tema/treino-distribuido]
---
# Polyphase Looped Language Models treina loops com mais estabilidade

**@zekunwang28** · X · 2026-12-25 · [post original](https://x.com/zekunwang28/status/2136171282395799983)

## Resumo
O post apresenta os Polyphase Looped Language Models, que parametrizam uma vizinhança no espaço latente para estimar p(h|x) e decodificar o próximo token sem os truques habituais de treino de modelos looped. De 140M a 1,3B parâmetros, o autor afirma superar o Parcae em todos os tamanhos e atingir a loss final dele com 82% a 93% do treino.

## Trecho original
> You can now train your Looped Language Model stably and more efficiently, without all the tricks.
> We introduce Polyphase Looped Language Models.
> A language model infers a latent state from the context and decodes the next token from it. Looping adds an inductive bias that makes this state a better point estimate of p(h|x). We parameterize a neighborhood in the latent space to estimate p(h|x) and decode from it.
> From […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
