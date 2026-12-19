---
titulo: "A evolução dos algoritmos de RL usados no treino de LLMs"
autor: "@cwolferesearch"
rede: X
data: 2026-09-24
area: pos-treino-e-rl
url: https://x.com/cwolferesearch/status/2103195163740832169
tags: [post, rede/x, area/pos-treino-e-rl, tema/rl, tema/grpo]
---
# A evolução dos algoritmos de RL usados no treino de LLMs

**@cwolferesearch** · X · 2026-09-24 · [post original](https://x.com/cwolferesearch/status/2103195163740832169)

## Resumo
O autor traça a evolução dos algoritmos de RL usados em LLMs: VPG, REINFORCE, PPO com actor-critic, GRPO e variantes do GRPO. Ele explica que o policy gradient aumenta a probabilidade de ações com bons resultados e reduz a das ruins, e que REINFORCE resolve a impossibilidade de calcular a expectativa sobre trajetórias amostrando rollouts.

## Trecho original
> Many RL algorithms are used to train LLMs, but if we trace their evolution there is a clean progression...
>
> VPG → REINFORCE → PPO (Actor-Critic) → GRPO → GRPO variants.
>
> VPG. We can begin with the vanilla policy gradient (VPG), which provides the foundation for nearly all policy gradient algorithms. Intuitively, VPG—and policy gradient algorithms in general—aims to increase the probability of actions that lead to […]

---
Mapa: [Pós-treino, RL e alinhamento](../../Mapas/pos-treino-e-rl.md) · [Início](../../README.md)
