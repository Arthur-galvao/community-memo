---
titulo: "Sleep em contexto: mesma loss com 2,39× menos tokens (1,2B, 128K)"
autor: "@askalphaxiv"
rede: X
data: 2026-11-28
area: memoria-rag-contexto
url: https://x.com/askalphaxiv/status/2126601997445173303
veredito: credível com ressalvas
tags: [post, rede/x, area/memoria-rag-contexto, tema/compressao-de-contexto, veredito/credivel-com-ressalvas, relevancia/alta]
---
# Sleep em contexto: mesma loss com 2,39× menos tokens (1,2B, 128K)

**@askalphaxiv** · 2026-11-28 · [post original](https://x.com/askalphaxiv/status/2126601997445173303) · ❤ 238 · 🔖 178

## Resumo
Segundo o paper resumido no post, a adaptação eficiente em contexto via sono (sleep) faz o modelo rodar passagens adicionais periódicas sobre o contexto recente para refinar a KV cache antes de retomar a geração normal. Essa abordagem alcançou a mesma loss de predição em código não visto usando 2.39x menos tokens de contexto, com apenas 3% a 8% de latência adicional de decodificação nos experimentos de contexto de 128K em modelos de 1.2B.

## Avaliação
- **Veredito:** credível com ressalvas — Fonte primária plausível (paper/lab/repo oficial); números ainda dependem da fonte.
- **Relevância:** alta

## Texto original
> "Sample-Efficient In-Context Adaptation via Sleep"
>
> LLMs can learn from fewer examples by periodically going to sleep and reprocessing what they've already seen?
>
> This paper explores a sleep mechanism where the model periodically runs additional passes over recent context to refine its KV cache, before resuming normal token generation.
>
> This approach achieves the same prediction loss on unseen code using 2.39x fewer context tokens, with only 3-8% additional end-to-end decoding latency in their 128K context experiments on a on 1.2B models.
>
> https://www.alphaxiv.org/abs/2611.sample-efficient-in-context-adaptation-sleep

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
