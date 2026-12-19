---
titulo: "Google e Anthropic tratam retrieval como serviço à parte, não pipeline no app"
autor: "@_avichawla"
rede: X
data: 2026-11-27
area: memoria-rag-contexto
url: https://x.com/_avichawla/status/2126230926518890644
tags: [post, rede/x, area/memoria-rag-contexto, tema/rag, tema/mcp, tema/embeddings, tema/agentes]
---
# Google e Anthropic tratam retrieval como serviço à parte, não pipeline no app

**@_avichawla** · X · 2026-11-27 · [post original](https://x.com/_avichawla/status/2126230926518890644)

## Resumo
O autor observa que Google e Anthropic concordam em transformar retrieval num serviço à parte invocado por agentes: o MCP da Anthropic expõe retrieval como ferramenta, e o Google coloca seu RAG Engine sob a plataforma de agentes Gemini, ao lado de servidores MCP. Ele atribui isso a dois problemas do RAG ingênuo dentro de um app: embeddings desatualizados, que ficam defasados em relação à fonte até o pipeline rodar de novo, e infraestrutura acoplada, que faz outro app duplicar conectores, chunking e embeddings. A solução seria separar ingestão de consulta e manter a ingestão rodando continuamente, com sincronização por hash de conteúdo.

## Trecho original
> Google and Anthropic agree on one thing about retrieval.
>
> They both moved it out of the app and turned it into a standalone service that agents invoke.
>
> - Anthropic's MCP exposes retrieval as a tool that an agent invokes.
> - Google ships it similarly, with its RAG Engine sitting under the Gemini agent platform next to MCP servers.
>
> They did this because the old naive RAG setup was built as a one-time pipeline inside […]

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
