---
titulo: "NVIDIA usa TensorRT LLM como rollout no NeMo RL e lidera tempo de treino GRPO"
autor: "@NVIDIAAIInfra"
rede: X
data: 2026-12-14
area: pos-treino-e-rl
url: https://x.com/NVIDIAAIInfra/status/2132561732694393104
tags: [post, rede/x, area/pos-treino-e-rl, tema/rl, tema/grpo, tema/serving, tema/treino-distribuido, tema/gpu]
---
# NVIDIA usa TensorRT LLM como rollout no NeMo RL e lidera tempo de treino GRPO

**@NVIDIAAIInfra** · X · 2026-12-14 · [post original](https://x.com/NVIDIAAIInfra/status/2132561732694393104)

## Resumo
A NVIDIA AI Infra diz que o rollout costuma ser o gargalo no treino de RL em larga escala. Usando o TensorRT LLM como motor de rollout no NeMo RL, a plataforma Vera Rubin teria obtido o melhor tempo de treino GRPO para o Qwen3.5 397B no MLPerf Training v6.1, inclusive na escala de 1.024 GPUs. O post fala em equilibrar throughput por GPU e latência de rollout e aponta para os resultados completos.

## Trecho original
> In large-scale reinforcement learning (RL) training, rollout is often the bottleneck.
>
> With NVIDIA TensorRT LLM as the rollout engine in NeMo RL, NVIDIA Vera Rubin achieved the fastest Qwen3.5 397B GRPO time-to-train results in MLPerf Training v6.1, including at 1,024 GPUs scale.
>
> See the results and how we balanced per-GPU throughput against rollout latency. ➡️ https://t.co/CPXFPWclD6

---
Mapa: [Pós-treino, RL e alinhamento](../../Mapas/pos-treino-e-rl.md) · [Início](../../README.md)
