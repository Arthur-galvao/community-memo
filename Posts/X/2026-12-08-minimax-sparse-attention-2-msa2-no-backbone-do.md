---
titulo: "MiniMax: Sparse Attention 2 (MSA2) no backbone do principal LLM chinês"
autor: "@askalphaxiv"
rede: X
data: 2026-12-08
area: inferencia
url: https://x.com/askalphaxiv/status/2130195440972996697
veredito: credível com ressalvas
tags: [post, rede/x, area/inferencia, tema/latencia, veredito/credivel-com-ressalvas, relevancia/alta]
---
# MiniMax: Sparse Attention 2 (MSA2) no backbone do principal LLM chinês

**@askalphaxiv** · 2026-12-08 · [post original](https://x.com/askalphaxiv/status/2130195440972996697) · ❤ 300 · 🔖 161

## Resumo
Segundo o autor, um novo paper da MiniMax apresenta o Sparse Attention 2 (MSA2), backbone de atenção do novo principal LLM chinês. A técnica melhora a eficiência em GPU com representações KV compartilhadas, indexação de blocos mais barata e lookahead em duas camadas para sobrepor computação e acesso à memória. Implantado no MiniMax-M4, o MSA2 teria cache KV por token 4x menor que no MiniMax-M3 e throughput do kernel de atenção esparsa 4,48x maior no prefill FP8 e 8x maior no decoding FP8 em relação à implementação MSA original.

## Avaliação
- **Veredito:** credível com ressalvas — Fonte primária plausível (paper/lab/repo oficial); números ainda dependem da fonte.
- **Relevância:** alta

## Texto original
> This new paper from MiniMax introduces Sparse Attention 2 (MSA2), which is the attention backbone of the new #1 Chinese LLM.
>
> It improves GPU efficiency through shared KV representations, cheaper block indexing, and two-layer lookahead for overlapping computation with memory access.
>
> Deployed in MiniMax-M4, MSA2 achieves:
> - 4x smaller per-token KV cache compared to MiniMax-M3
> - 4.48x higher sparse-attention kernel throughput during FP8 prefill
> - 8x higher sparse-attention kernel throughput during FP8 decoding
>
> All compared against the original MSA implementation.
>
> https://alphaxiv.org/abs/2612.07395

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
