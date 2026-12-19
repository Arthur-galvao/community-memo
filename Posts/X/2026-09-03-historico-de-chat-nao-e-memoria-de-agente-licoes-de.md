---
titulo: "Histórico de chat não é memória de agente: lições de produção"
autor: "@RaulJuncoV"
rede: X
data: 2026-09-03
area: memoria-rag-contexto
url: https://x.com/RaulJuncoV/status/2095494698257301548
tags: [post, rede/x, area/memoria-rag-contexto, tema/memoria, tema/agentes, tema/rag, tema/contexto-longo]
---
# Histórico de chat não é memória de agente: lições de produção

**@RaulJuncoV** · X · 2026-09-03 · [post original](https://x.com/RaulJuncoV/status/2095494698257301548)

## Resumo
O autor diz que a maioria das implementações de agente guarda todas as mensagens e inclui a conversa inteira no próximo prompt, o que cresce demais, aumenta a latência e estoura a janela de contexto. Além do tamanho, ele lista problemas: contexto ruidoso com resultados antigos e fatos desatualizados competindo com o útil, perda de continuidade entre sessões, recuperação incorreta por similaridade que pode trazer dado de outro usuário, thread ou fluxo, e memórias conflitantes, já que um histórico só de acréscimo mantém o fato velho e a correção.

## Trecho original
> One painful lesson from putting AI Agents into production.
>
> Chat history != Agent memory. Let me explain.
>
> Most of the agent implementations I have seen so far store every message and include the entire conversation in the next prompt.
>
> The first problem is probably obvious; the conversation will become too large. And as token usage grows, of course, latency increases. Eventually you will need to use gymnastics to […]

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
