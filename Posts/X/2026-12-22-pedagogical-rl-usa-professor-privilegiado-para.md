---
titulo: "Pedagogical RL usa professor privilegiado para ensinar o próprio LLM"
autor: "@souradipchakr18"
rede: X
data: 2026-12-22
area: pos-treino-e-rl
url: https://x.com/souradipchakr18/status/2135073982063808520
tags: [post, rede/x, area/pos-treino-e-rl, tema/rl, tema/raciocinio, tema/agentes, tema/recompensa, tema/relatorio-tecnico]
---
# Pedagogical RL usa professor privilegiado para ensinar o próprio LLM

**@souradipchakr18** · X · 2026-12-22 · [post original](https://x.com/souradipchakr18/status/2135073982063808520)

## Resumo
O post apresenta o Pedagogical RL, que usa o ambiente de RL como está para fazer um professor com informação privilegiada, como a resposta final, gerar rollouts que o aluno consegue imitar. O autor diz que o método supera GRPO, OPSD e outras linhas de base em tarefas de raciocínio e agênticas, chegando a triplicar a qualidade em alguns casos, e publica o paper completo.

## Trecho original
> Suppose you want to RL your LLM on a hard task. Because it's hard, your LLM fails almost every rollout! What can you do?
> Most labs would buy mid-training data, but can we use the available RL environment as-is to *actively sample* the rollouts that on-policy RL wants to stumble upon?
> We show how to use RL to train the same LLM to *teach itself* how to solve the task, given access to the privileged information (e.g., […]

---
Mapa: [Pós-treino, RL e alinhamento](../../Mapas/pos-treino-e-rl.md) · [Início](../../README.md)
