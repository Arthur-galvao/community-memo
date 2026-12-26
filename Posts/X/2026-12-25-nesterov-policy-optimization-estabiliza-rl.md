---
titulo: "Nesterov Policy Optimization estabiliza RL assíncrono sem esquecimento"
autor: "@paperswithcodee"
rede: X
data: 2026-12-25
area: pos-treino-e-rl
url: https://x.com/paperswithcodee/status/2136530209629159788
tags: [post, rede/x, area/pos-treino-e-rl, tema/rl, tema/grpo, tema/otimizador, tema/treino-distribuido, tema/baixa-precisao]
---
# Nesterov Policy Optimization estabiliza RL assíncrono sem esquecimento

**@paperswithcodee** · X · 2026-12-25 · [post original](https://x.com/paperswithcodee/status/2136530209629159788)

## Resumo
O post divulga o paper Nesterov Policy Optimization, de pesquisadores ligados à Microsoft e Furu Wei, voltado a RL com rollouts assíncronos e políticas obsoletas, cenário em que GRPO e variantes de Score Centering ficariam instáveis. A publicação descreve um algoritmo off-policy derivado de Policy Mirror Descent, com política âncora móvel, objetivo sem razão e treino assíncrono em FP4.

## Trecho original
> Furu Wei, Li Dong and colleagues at @MSFTResearch just released Nesterov Policy Optimization, an RL algorithm that makes LLMs better at reasoning without making them forget what they knew! 🧭
> "Nesterov Policy Optimization"
> This paper tackles a problem with realistic RL training: with asynchronous rollouts and stale policies, GRPO and Score Centering variants become unstable, task accuracy collapses and perplexity on […]

---
Mapa: [Pós-treino, RL e alinhamento](../../Mapas/pos-treino-e-rl.md) · [Início](../../README.md)
