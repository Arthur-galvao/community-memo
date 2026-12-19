---
titulo: "Harness engineering: o que acontece fora do modelo em agentes"
autor: "@techNmak"
rede: X
data: 2026-11-26
area: agentes
url: https://x.com/techNmak/status/2126076845783453834
tags: [post, rede/x, area/agentes, tema/harness, tema/agentes, tema/contexto-longo, tema/ferramentas]
---
# Harness engineering: o que acontece fora do modelo em agentes

**@techNmak** · X · 2026-11-26 · [post original](https://x.com/techNmak/status/2126076845783453834)

## Resumo
O autor argumenta que, em agentes de IA, boa parte do trabalho acontece fora do modelo, no harness: o software que transforma decisões do modelo em operações reais, gerindo ferramentas disponíveis, permissões, formato dos resultados e o que o modelo vê no passo seguinte. Em tarefas longas, ele diz que guardar todo o histórico no contexto fica caro e dificulta achar informação relevante, então o sistema precisa selecionar contexto, resumir trabalho anterior e manter estado fora da janela. Um bom harness também preservaria checkpoints, recuperaria de interrupções, imporia limites de execução e registraria o que houve.

## Trecho original
> If you're building AI agents, one of the most important things to understand is what happens outside the model.
>
> This is where harness engineering comes in.
>
> Consider a coding agent working through a large repository. The model can decide which file to inspect, which function to modify or which test to run. The software surrounding it has to turn those decisions into actual operations.
>
> It manages which tools are […]

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
