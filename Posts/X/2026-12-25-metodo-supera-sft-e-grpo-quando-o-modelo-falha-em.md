---
titulo: "Método supera SFT e GRPO quando o modelo falha em todos os rollouts"
autor: "@ShubhamPat1556"
rede: X
data: 2026-12-25
area: pos-treino-e-rl
url: https://x.com/ShubhamPat1556/status/2136223034348634558
tags: [post, rede/x, area/pos-treino-e-rl, tema/grpo, tema/rl, tema/destilacao, tema/dados-sinteticos]
---
# Método supera SFT e GRPO quando o modelo falha em todos os rollouts

**@ShubhamPat1556** · X · 2026-12-25 · [post original](https://x.com/ShubhamPat1556/status/2136223034348634558)

## Resumo
O autor propõe dar mais tentativas ao modelo, por exemplo 64, quando ele falha 8 de 8 vezes, recorrendo a uma trilha do professor só se ainda não houver sucesso. Em seguida, roda GRPO off-policy com replay, fixando essa trilha como 1 dos 8 rollouts a cada passo; segundo o post, evita a memorização típica do SFT direto e preserva a generalização.

## Trecho original
> we found a better way than SFT/vanilla RL to teach models new skills.
> say model fails a task 8/8 times. vanilla GRPO has nothing to learn from, since every rollout gets the same reward.
> the usual move is to SFT on a teachers trace. but that often causes memorization and hurts the base models generalization.
> instead, we give the model more attempts (e.g. 64). it usually succeeds at least once. if it does not, we fall […]

---
Mapa: [Pós-treino, RL e alinhamento](../../Mapas/pos-treino-e-rl.md) · [Início](../../README.md)
