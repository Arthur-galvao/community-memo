---
titulo: "RAG sobre 13 mil páginas de filings de empresas indianas: hit rate@10 de 41% para 93%"
autor: "u/Ok_Map_2690"
rede: Reddit
data: 2026-11-28
area: memoria-rag-contexto
url: https://www.reddit.com/r/Rag/comments/1y7jd7p/what_we_learned_building_rag_over_13000_pages_of/
tags: [post, rede/reddit, area/memoria-rag-contexto, tema/rag, tema/avaliacao, tema/embeddings]
---
# RAG sobre 13 mil páginas de filings de empresas indianas: hit rate@10 de 41% para 93%

**u/Ok_Map_2690** · Reddit r/Rag · 2026-11-28 · [post original](https://www.reddit.com/r/Rag/comments/1y7jd7p/what_we_learned_building_rag_over_13000_pages_of/)

## Resumo
O autor descreve um piloto de RAG com cinco empresas e 13 mil páginas de relatórios anuais, resultados, transcrições de calls e decks de investidores, com cada escolha testada em um conjunto congelado de 250 perguntas, uma variável por vez. A busca que encontra a página certa subiu de 41% para 93% em hit rate@10. Ele argumenta que a busca de um agente só é tão boa quanto o retriever abaixo dela e que o parsing foi a base de tudo, com escolha do parser por fidelidade dos números, e que metadados como empresa, ano e tipo de documento, usados como filtro suave, ajudaram bastante.

## Trecho original
> What we learned building RAG over 13,000 pages of Indian company filings (41% → 93% hit rate@10)
>
> We want to answer questions about Indian listed companies from their own filings, eventually for thousands of companies. Before building at that scale, we ran a five-company pilot: 13K pages of annual reports, results, concall transcripts and investor decks. Every choice was tested on a frozen question set, one variable at a time.
>
> Search that finds the right page went from 41% to 93% (hit rate@10, 250 […]

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
