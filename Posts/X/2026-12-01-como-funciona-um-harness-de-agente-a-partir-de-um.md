---
titulo: "Como funciona um harness de agente, a partir de um mini-harness open-source"
autor: "@PawelHuryn"
rede: X
data: 2026-12-01
area: agentes
url: https://x.com/PawelHuryn/status/2127728994149683710
tags: [post, rede/x, area/agentes, tema/harness, tema/agentes, tema/benchmark, tema/contexto-longo]
---
# Como funciona um harness de agente, a partir de um mini-harness open-source

**@PawelHuryn** · X · 2026-12-01 · [post original](https://x.com/PawelHuryn/status/2127728994149683710)

## Resumo
O autor explica o que um harness de agente faz usando o mini-harness open-source que construiu, de cerca de 1.400 linhas, que ficou em terceiro no Terminal-Bench 2.1 com o Claude Haiku 5.5, competindo com 8 harnesses populares. Ele descreve o loop, de cerca de 50 linhas, que manda a conversa ao modelo e executa as ações pedidas, e as ferramentas, um menu fixo de ler, escrever, editar, rodar comandos, buscar no projeto e na web, com mensagens de erro que orientam o modelo. Sobre contexto, lembra que o modelo nada lembra entre chamadas e que o harness reenvia tudo a cada vez.

## Trecho original
> What an AI agent harness does, from the open-source one I built (free on GitHub).
>
> On Terminal-Bench 2.1 and Claude Haiku 5.5, my mini-harness (~1,400 lines) is third despite competing with 8 popular harnesses.
>
> So how does the harness work?
>
> The model can only talk: it decides what to do next, and the harness, such as Claude Code and Codex, executes it.
>
> 1. The loop
> → Sends the conversation to the model and runs […]

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
