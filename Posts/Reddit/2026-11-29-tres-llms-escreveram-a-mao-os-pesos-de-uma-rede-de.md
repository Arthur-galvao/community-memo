---
titulo: "Três LLMs escreveram à mão os pesos de uma rede de xadrez sem treino"
autor: "u/jackyuanybt"
rede: Reddit
data: 2026-11-29
area: codigo
url: https://www.reddit.com/r/MachineLearning/comments/1y8ks0w/three_llms_handwrote_every_weight_of_a_chess/
tags: [post, rede/reddit, area/codigo, tema/codigo, tema/avaliacao, tema/benchmark, tema/raciocinio]
---
# Três LLMs escreveram à mão os pesos de uma rede de xadrez sem treino

**u/jackyuanybt** · Reddit r/MachineLearning · 2026-11-29 · [post original](https://www.reddit.com/r/MachineLearning/comments/1y8ks0w/three_llms_handwrote_every_weight_of_a_chess/)

## Resumo
O autor diz que pediu a Claude, GPT e Gemini um motor de xadrez cuja avaliação de posição é uma rede neural, com a regra de não usar treino, ajuste ou tuning automático: cada peso tinha que ser escrito como código, com testes e iteração. O código de busca era livre, e um auditor zerava ou perturbava os tensores para checar se a rede realmente avaliava. Em 400 partidas contra uma escada do Stockfish, ele relata cerca de 2.962 de Elo para o Gemini, 2.882 para o Claude e 2.608 para o GPT.

## Trecho original
> Three LLMs hand-wrote every weight of a chess neural net with zero training. Best reached ~3,000 Elo [P]
>
> https://x.com/JackYuan35/status/2127094713996247069?s=20
>
> I gave Claude, GPT and Gemini one rule: build a chess engine whose position evaluation is a neural network, but no training, no fitting, no auto-tuning. They had to write every weight themselves, as code, then play test games and iterate. Search code was unrestricted; an auditor zeroes/perturbs the weight tensors to make sure the net actually does the […]

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
