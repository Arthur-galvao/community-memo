---
titulo: "PageIndex: RAG sem vetor nem chunking"
autor: "@byteonai"
rede: X
data: 2026-11-20
area: memoria-rag-contexto
url: https://x.com/byteonai/status/2123815246464790863
veredito: credível com ressalvas
tags: [post, rede/x, area/memoria-rag-contexto, tema/memoria, veredito/credivel-com-ressalvas, relevancia/media]
---
# PageIndex: RAG sem vetor nem chunking

**@byteonai** · 2026-11-20 · [post original](https://x.com/byteonai/status/2123815246464790863) · ❤ 1455 · 🔖 2139

## Resumo
Post de byteonai apresenta o PageIndex, RAG que monta um índice em árvore do documento e deixa o LLM navegar, sem embeddings, sem chunking e sem banco vetorial. Diz 98,7% no FinanceBench, todos dados do fornecedor. Respostas dizem que funciona bem em documentos longos e estruturados, mas o vetor ainda ganha em consultas entre documentos.

## Avaliação
- **Veredito:** credível com ressalvas — O 98,7% é do fornecedor e a própria comunidade aponta que o método serve a documentos estruturados.
- **Relevância:** média
- **Próximo passo:** Testar o PageIndex contra um RAG vetorial no mesmo conjunto de documentos e comparar acurácia, custo e consultas entre documentos.

## Texto original
> The entire RAG industry is about to get cooked.
>
> Researchers built a new RAG approach that:
>
> - needs no vector DB.
> - doesn't embed your data.
> - does zero chunking.
> - runs no similarity search.
>
> It's called PageIndex. Instead of chopping your docs into chunks and dumping them into Pinecone, it builds a tree index and lets the LLM reason through it like a human reading a book.
>
> hit 98.7% on FinanceBench. beat every vector RAG on the leaderboard.
>
> no embeddings. no chunking. no vector DB.
>
> 100% open source.

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
