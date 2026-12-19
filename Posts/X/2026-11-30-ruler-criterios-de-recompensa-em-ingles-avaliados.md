---
titulo: "RULER: critérios de recompensa em inglês avaliados por LLM no GRPO"
autor: "@akshay_pachaar"
rede: X
data: 2026-11-30
area: pos-treino-e-rl
url: https://x.com/akshay_pachaar/status/2127391137258426469
tags: [post, rede/x, area/pos-treino-e-rl, tema/rl, tema/grpo, tema/recompensa, tema/juiz-llm, tema/agentes]
---
# RULER: critérios de recompensa em inglês avaliados por LLM no GRPO

**@akshay_pachaar** · X · 2026-11-30 · [post original](https://x.com/akshay_pachaar/status/2127391137258426469)

## Resumo
O autor diz que a previsão de Karpathy sobre RL está se concretizando: ele chamou funções de recompensa de não confiáveis, argumentando que um único número é pouco dimensional para ensinar o que é bom em tarefas complexas, e defendeu revisão guiada por conhecimento como um canal de feedback mais rico. O post aponta o RULER, implementado no OpenPipe ART, como solução: os critérios são definidos em inglês simples e um LLM avalia cada trajetória contra essa descrição. Ele relata ter treinado um agente Qwen3 1.4B que joga 2048 com GRPO nesse esquema.

## Trecho original
> Karpathy's prediction about RL is coming true now!
>
> He called reward functions unreliable and argued that a single reward number is too low-dimensional to teach an agent what "good" means for complex tasks. To solve this, Agents need a knowledge-guided review as a higher-dimensional feedback channel.
>
> Every major AI lab trains models with RL today (OpenAI, Anthropic, DeepSeek).
>
> And their key bottleneck has always […]

---
Mapa: [Pós-treino, RL e alinhamento](../../Mapas/pos-treino-e-rl.md) · [Início](../../README.md)
