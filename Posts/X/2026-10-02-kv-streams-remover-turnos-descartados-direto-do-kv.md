---
titulo: "KV-streams: remover turnos descartados direto do KV cache no agentic RL"
autor: "@_avichawla"
rede: X
data: 2026-10-02
area: pos-treino-e-rl
url: https://x.com/_avichawla/status/2105966570690461851
tags: [post, rede/x, area/pos-treino-e-rl, tema/rl, tema/kv-cache, tema/agentes, tema/compressao-de-contexto]
---
# KV-streams: remover turnos descartados direto do KV cache no agentic RL

**@_avichawla** · X · 2026-10-02 · [post original](https://x.com/_avichawla/status/2105966570690461851)

## Resumo
O autor diz que pesquisadores encontraram uma forma de treinar agentes quase 2x mais rápido em agentic RL. O problema: rollouts longos batem no limite de contexto e a compactação normalmente exige re-prefill, reprocessando todos os tokens mantidos e reconstruindo o KV cache. A ideia do KV-streams é apagar os turnos descartados direto no KV cache vivo e continuar a geração a partir do que sobrou. Segundo ele, isso exige dois ajustes, um deles relacionado ao RoPE, que já rotacionou cada Key pela posição original do token.

## Trecho original
> An interesting new approach to agentic RL:
>
> Researchers found a way to train AI agents nearly 2x faster.
>
> Agentic RL usually produces long rollouts, and when a rollout reaches its context budget, a compaction policy removes older turns and keeps the prompt, recent turns, or a summary.
>
> Most systems use re-prefill compaction.
>
> They create a shorter sequence and run every retained token through the model again. This […]

---
Mapa: [Pós-treino, RL e alinhamento](../../Mapas/pos-treino-e-rl.md) · [Início](../../README.md)
