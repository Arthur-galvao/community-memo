---
titulo: "Por que agentes não deveriam saber que têm memória"
autor: "u/uriwa"
rede: Reddit
data: 2026-11-22
area: memoria-rag-contexto
url: https://www.reddit.com/r/AI_Agents/comments/1y2nppd/why_agents_should_not_know_they_have_a_memory/
tags: [post, rede/reddit, area/memoria-rag-contexto, tema/memoria, tema/agentes, tema/contexto-longo]
---
# Por que agentes não deveriam saber que têm memória

**u/uriwa** · Reddit r/AI_Agents · 2026-11-22 · [post original](https://www.reddit.com/r/AI_Agents/comments/1y2nppd/why_agents_should_not_know_they_have_a_memory/)

## Resumo
O autor argumenta que dar ao agente uma ferramenta save_memory ou deixá-lo reescrever o próprio prompt se degrada rápido: o modelo esquece de chamar a ferramenta ou salva coisas efêmeras e começa a narrar a própria memória no chat. Ele defende separar instruções estáticas dos arquivos de memória geridos em segundo plano, com um processo de 'sonho' em background em vez de ferramentas explícitas de salvar. O texto começa pelo problema comum: após uma semana de uso, correções dadas pelo usuário somem quando o chat compacta e o agente repete o mesmo erro.

## Trecho original
> Why agents should not know they have a memory system (background dreaming instead of save_memory tools)
>
> Every personal assistant agent hits the same wall after a week of real use. You correct it once: never book meetings before 11am, always reply to finance threads in English, use this specific repo for staging deploys. It gets it right for the afternoon, then a few days later the chat compacts and it makes the exact same mistake again.
>
> There is a temptation to fix this by handing the model a save_memory tool or […]

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
