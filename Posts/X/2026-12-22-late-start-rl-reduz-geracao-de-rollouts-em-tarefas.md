---
titulo: "Late-start RL reduz geração de rollouts em tarefas agênticas longas"
autor: "@ShubhamPat1556"
rede: X
data: 2026-12-22
area: pos-treino-e-rl
url: https://x.com/ShubhamPat1556/status/2135194242838368544
tags: [post, rede/x, area/pos-treino-e-rl, tema/rl, tema/agentes, tema/custo, tema/latencia, tema/escala]
---
# Late-start RL reduz geração de rollouts em tarefas agênticas longas

**@ShubhamPat1556** · X · 2026-12-22 · [post original](https://x.com/ShubhamPat1556/status/2135194242838368544)

## Resumo
O autor, que diz estar pós-treinando um modelo de 2,8T, propõe o late-start RL: alimentar os primeiros 20 passos de uma tarefa de 30 passos como contexto fixo, restaurar o estado do ambiente e amostrar 8 continuações independentes. Segundo o post, são 80 passos gerados em vez de 240, cerca de 67% menos geração de rollout, liberando compute para as partes difíceis.

## Trecho original
> RL is mostly an infra problem now.
> we are post-training a 2.8T model. every hour of training costs hundreds of dollars. u feel every wasted token.
> say an agentic task takes 30 steps, but the model already gets the first 20 right almost every time.
> why regenerate those 20 steps across all 8 rollouts in GRPO?
> instead, we do late-start RL:
> feed the first 20 steps as fixed context, restore the environment state, and […]

---
Mapa: [Pós-treino, RL e alinhamento](../../Mapas/pos-treino-e-rl.md) · [Início](../../README.md)
