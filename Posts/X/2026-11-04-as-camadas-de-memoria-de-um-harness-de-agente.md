---
titulo: "As camadas de memória de um harness de agente"
autor: "@Saboo_Shubham_"
rede: X
data: 2026-11-04
area: memoria-rag-contexto
url: https://x.com/Saboo_Shubham_/status/2117874737795809621
tags: [post, rede/x, area/memoria-rag-contexto, tema/memoria, tema/harness, tema/agentes, tema/contexto-longo]
---
# As camadas de memória de um harness de agente

**@Saboo_Shubham_** · X · 2026-11-04 · [post original](https://x.com/Saboo_Shubham_/status/2117874737795809621)

## Resumo
O autor lembra que LLMs são stateless e que toda memória de um agente é o harness salvando em disco e recarregando. Ele divide isso em camadas: contexto da sessão, com sumarização quando enche; notas de progresso para continuar uma sessão interrompida; semântica, com fatos sobre o usuário e o projeto, guardados pelo Hermes em MEMORY.md e USER.md; procedimental, com skills escritas quando o agente resolve algo difícil; e episódica, um log pesquisável de sessões passadas.

## Trecho original
> Memory in AI Agent Harness.
>
> LLMs are stateless, so every bit of memory in an AI agent is something the harness saves to disk and loads back in when it needs it.
>
> most good agent harnesses split that memory into a few layers, let's look at each one of them:
>
> • context: what the model can see in the current session. when it gets close to full, the harness summarizes the older messages to make room.
>
> • notes: a […]

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
