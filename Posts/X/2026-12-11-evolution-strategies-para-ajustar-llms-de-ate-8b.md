---
titulo: "Evolution Strategies para ajustar LLMs de até 8B sem backprop"
autor: "@HowToPrompt__"
rede: X
data: 2026-12-11
area: pos-treino-e-rl
url: https://x.com/HowToPrompt__/status/2131288777243165014
tags: [post, rede/x, area/pos-treino-e-rl, tema/rl, tema/evolutivo, tema/escala]
---
# Evolution Strategies para ajustar LLMs de até 8B sem backprop

**@HowToPrompt__** · X · 2026-12-11 · [post original](https://x.com/HowToPrompt__/status/2131288777243165014)

## Resumo
O autor afirma que pesquisadores do MIT conseguiram ajustar LLMs de bilhões de parâmetros usando apenas Evolution Strategies, sem backpropagation. Segundo ele, o método escalou para todos os parâmetros de modelos Qwen e LLaMA de até 8B, sem redução de dimensionalidade, e com população de apenas 30 modelos. O post descreve o processo como adicionar ruído aleatório aos pesos, rodar inferência e pontuar a resposta final.

## Trecho original
> Reinforcement Learning is officially cooked 🤯
>
> Researchers from MIT proved you can fine-tune billion-parameter LLMs using pure evolution.
>
> Zero backpropagation.
>
> For years, every frontier AI lab ran the exact same playbook: pre-train a model, then spend a fortune on RL algorithms like PPO and GRPO to teach it how to reason.
>
> Everyone assumed Evolution Strategies (ES) were dead on arrival for modern AI.
>
> Previous […]

---
Mapa: [Pós-treino, RL e alinhamento](../../Mapas/pos-treino-e-rl.md) · [Início](../../README.md)
