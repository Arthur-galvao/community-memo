---
titulo: "MeMo: memória treinada no lugar do RAG"
autor: "@thesupermannx"
rede: X
data: 2026-11-23
area: memoria-rag-contexto
url: https://x.com/thesupermannx/status/2124755826967740620
veredito: credível com ressalvas
tags: [post, rede/x, area/memoria-rag-contexto, tema/memoria, veredito/credivel-com-ressalvas, relevancia/media]
---
# MeMo: memória treinada no lugar do RAG

**@thesupermannx** · 2026-11-23 · [post original](https://x.com/thesupermannx/status/2124755826967740620) · ❤ 1911 · 🔖 2458

## Resumo
Post de thesupermannx sobre o MeMo (MIT): um modelo de memória treinado para internalizar documentos, com o modelo principal congelado e um protocolo de 3 etapas para consulta. Diz que vence RAG e fine-tuning em BrowseComp-Plus, NarrativeQA e MuSiQue. Respostas trazem críticas: ~400 GPU-H200-horas para montar o corpus, perda de 11–19 pontos ao adicionar documentos sem retreino, e respostas não rastreáveis até a fonte.

## Avaliação
- **Veredito:** credível com ressalvas — Paper citado nas respostas; o post exagera ('mata RAG') e as críticas mostram custo e limites que o post omite.
- **Relevância:** média
- **Próximo passo:** Buscar o paper MeMo no arXiv e comparar custo de construção e atualização com RAG em um corpus próprio.

## Texto original
> MIT published a paper that might end the entire RAG industry.
>
> It’s called MeMo (Memory as a Model).
>
> Instead of storing your documents in a database, you train a separate, dedicated "Memory" model to internalize them.
>
> Your main LLM, the "Executive" model, stays completely frozen.
>
> Your new knowledge gets encoded into a separate, dedicated Memory Model.
>
> Here’s the clever part. They don't just dump raw text into it.
>
> A 5-step synthesis pipeline distills your documents into structured "reflections”, extracting facts, surfacing entities, and stitching together cross-document relationships before the Memory Model is trained.
>
> Then, at inference time, when you ask a complex question, the Executive Model doesn't search a clunky vector database.
>
> It interviews the Memory Model.
>
> Through a 3-stage multi-turn protocol, it breaks your question down into targeted sub-queries, pulls the exact synthesized knowledge it needs, and reasons over the final answer.
>
> Why this changes the game:
>
> • Zero catastrophic forgetting: Your main LLM’s weights are never modified.
>
> • True plug-and-play: It treats your main LLM as a black box, no weights or logits needed. It works with both open-source and proprietary closed-source models.
>
> • Flat retrieval cost: Inference cost stays independent of corpus size, because the memory lives inside a fixed-size model.
>
> • Built for complexity: Validated across BrowseComp-Plus, NarrativeQA, and MuSiQue, outperforming both RAG and fine-tuning baselines while resisting retrieval noise.
>
> We’ve spent years trying to build bigger context windows and smarter search bars to patch AI amnesia.
>
> The real fix wasn’t giving models a bigger notebook.
>
> It was giving them a second brain.

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
