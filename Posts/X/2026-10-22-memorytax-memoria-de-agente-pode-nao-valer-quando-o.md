---
titulo: "MemoryTax: memória de agente pode não valer quando o modelo busca no histórico"
autor: "@omarsar0"
rede: X
data: 2026-10-22
area: memoria-rag-contexto
url: https://x.com/omarsar0/status/2113272925558305191
tags: [post, rede/x, area/memoria-rag-contexto, tema/memoria, tema/agentes, tema/contexto-longo, tema/custo]
---
# MemoryTax: memória de agente pode não valer quando o modelo busca no histórico

**@omarsar0** · X · 2026-10-22 · [post original](https://x.com/omarsar0/status/2113272925558305191)

## Resumo
O autor resume o MemoryTax, que mede se frameworks de memória para agentes ainda ajudam quando o modelo consegue buscar no histórico bruto. Segundo ele, numa conversa LoCoMo de 419 turnos, o Mem0 só superou contexto completo com o GPT-4o-mini, e montar a memória custou mais que um rollout inteiro de contexto completo. Com o Claude Opus 5.5, o agente de código Pi buscando o histórico bruto marcou 99% por menos da metade do custo, com o único erro vindo de um gabarito errado. A memória também tem um teto imposto pelo modelo que a escreveu: um leitor melhor não recupera o que um escritor pior deixou de fora.

## Trecho original
> // MemoryTax: The Bitter Lesson of Agent Memory //
>
> Great insights for agent builders; bookmark it.
>
> As models increase in capability, they also improve at things like memory generation.
>
> Agent memory frameworks are everywhere right now. This study measured whether they still help once the model can search raw history itself.
>
> The results suggest that a strong model needs less designed memory and
> better tools for […]

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
