---
titulo: "A Bitter Lesson da memória de agentes: buscar nos logs crus vence extração e vetores"
autor: "u/Mediocre-Cranberry98"
rede: Reddit
data: 2026-12-07
area: memoria-rag-contexto
url: https://www.reddit.com/r/AI_Agents/comments/1yf26tq/the_bitter_lesson_from_ai_memory/
tags: [post, rede/reddit, area/memoria-rag-contexto, tema/memoria, tema/rag, tema/agentes]
---
# A Bitter Lesson da memória de agentes: buscar nos logs crus vence extração e vetores

**u/Mediocre-Cranberry98** · Reddit r/AI_Agents · 2026-12-07 · [post original](https://www.reddit.com/r/AI_Agents/comments/1yf26tq/the_bitter_lesson_from_ai_memory/)

## Resumo
O autor, frustrado com a memória de agentes, resume um texto da Hatchery que aplica a Bitter Lesson de Sutton à memória: deixar o modelo buscar em logs crus e não editados superaria vector stores, grafos de conhecimento e pipelines de extração de fatos atômicos, e a diferença cresceria com modelos melhores. Ele diz que isso bate com sua experiência, porque sistemas como Mem0, resumos de compactação e memórias embutidas fazem compressão com perda no momento de salvar. Entre os achados, SQL mais busca textual sobre um log imutável venceu a extração no ingest em precisão e custo, e a consolidação offline em notas ou wikis ajudou modelos fracos mas não os de fronteira.

## Trecho original
> The Bitter Lesson from AI Memory
>
> I'm getting pretty frustrated with how agent memory works right now, and I just read something that put words to it.
>
> Hatchery published a deep dive applying Sutton's Bitter Lesson to agent memory.
>
> Their argument: letting the model search over raw, unedited logs beats all the fancy vector stores, knowledge graphs and "atomic fact" extraction pipelines. And that gap gets bigger as models get smarter.
>
> That matches […]

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
