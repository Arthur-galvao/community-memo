---
titulo: "GraphRAG que lê documentos como páginas renderizadas, open source"
autor: "u/Similar-Can5214"
rede: Reddit
data: 2026-12-02
area: memoria-rag-contexto
url: https://www.reddit.com/r/Rag/comments/1yaz5pk/what_i_learned_building_a_graphrag_that_reads/
tags: [post, rede/reddit, area/memoria-rag-contexto, tema/rag, tema/grafo, tema/multimodal]
---
# GraphRAG que lê documentos como páginas renderizadas, open source

**u/Similar-Can5214** · Reddit r/Rag · 2026-12-02 · [post original](https://www.reddit.com/r/Rag/comments/1yaz5pk/what_i_learned_building_a_graphrag_that_reads/)

## Resumo
O autor apresenta um GraphRAG open source, sob Apache-2.0, que lê documentos como páginas renderizadas em vez de texto achatado, para preservar tabelas, imagens e gráficos. Cada formato vira imagem de página e um VLM extrai a estrutura, como qual título contém qual parágrafo ou quais linhas uma tabela tem, sem confiar em estilos e tamanhos de fonte. Ele diz que o projeto inclui uma demo de 30 segundos e benchmarks contra RAG-Anything, LightRAG e GraphRAG.

## Trecho original
> What I learned building a GraphRAG that reads documents as rendered pages (open source, benchmarks vs RAG-Anything, LightRAG, GraphRAG)
>
> Disclosure: I built this, and it's open source (Apache-2.0).
>
> At work, documents pile up from every department, each in its own formats and its own way of laying things out: specs in Word, test records in Excel, review decks in PowerPoint, scanned PDFs, and the mail that carries them. Most RAG pipelines flatten these into text, so the tables, pictures and charts are gone before retrieval starts. If you work with a […]

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
