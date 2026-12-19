---
titulo: "SWE-PreTrain: modelo de 22,8M treinado só em traces de agentes"
autor: "@wenhaocha1"
rede: X
data: 2026-12-07
area: pretreino-e-dados
url: https://x.com/wenhaocha1/status/2129788689173577743
tags: [post, rede/x, area/pretreino-e-dados, tema/pretreino, tema/agentes, tema/codigo, tema/modelos-pequenos]
---
# SWE-PreTrain: modelo de 22,8M treinado só em traces de agentes

**@wenhaocha1** · X · 2026-12-07 · [post original](https://x.com/wenhaocha1/status/2129788689173577743)

## Resumo
O autor mostra que um modelo de 22,8M de parâmetros, treinado do zero apenas em traces de agentes de código com 32K de contexto, sem pré-treinamento geral, resolve 3 de 91 tarefas do SWE-bench Verified, enquanto a versão de 905M resolve 34. Ele propõe o pré-treinamento agêntico: treinar só em traces de agentes e escolher arquiteturas e algoritmos com a métrica AgenticPPL, em vez de dados e evals focados em conhecimento.

## Trecho original
> New Blog: 🛠️ SWE-PreTrain
>
> what's the smallest model that can solve SWE tasks? 35B-A3B? 4B? 0.5B? 🤔
>
> we show a 22.8M model can do it.
>
> no general pre-training. we just train it from scratch on coding agent traces at 32K context. it solves 3 of 91 SWE-bench Verified tasks, and 905M version solves 34.
>
> everyone cares about agentic ability now. but we still pick architectures and algorithms with knowledge-heavy […]

---
Mapa: [Pré-treino, dados e escala](../../Mapas/pretreino-e-dados.md) · [Início](../../README.md)
