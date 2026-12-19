---
titulo: "Ark: atenção única que é Transformer e SSM ao mesmo tempo"
autor: "@avivbick"
rede: X
data: 2026-12-07
area: raciocinio
url: https://x.com/avivbick/status/2129985602535686415
veredito: não verificado
tags: [post, rede/x, area/raciocinio, tema/raciocinio, veredito/nao-verificado, relevancia/alta]
---
# Ark: atenção única que é Transformer e SSM ao mesmo tempo

**@avivbick** · 2026-12-07 · [post original](https://x.com/avivbick/status/2129985602535686415) · ❤ 1795 · 🔖 1589

## Resumo
Segundo o autor, o Ark é uma camada de atenção única que combina Transformer e SSM, aprendendo quais tokens exigem recordação exata para cachear só esses e enviando o restante para um estado recorrente. Ele afirma cerca de 90% menos memória que um Transformer e qualidade competitiva ou melhor entre 400M–2B. Na decodificação a 64K, os ganhos citados são de 3.8× frente ao FlashAttention e 1.8× frente a um híbrido GLA.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** alta

## Texto original
> Introducing Ark: one attention layer that is both a Transformer and an SSM.
>
> Instead of interleaving softmax and linear-attention layers, Ark learns which tokens need exact recall and caches only those. The rest go into a recurrent state.
>
> The result: ~90% less memory than a Transformer, competitive or better quality at 400M–2B, and faster decoding (at 64K: 3.8× vs. FlashAttention, 1.8× vs. a GLA hybrid).  🧵 1/7

---
Mapa: [Raciocínio e computação em tempo de teste](../../Mapas/raciocinio.md) · [Início](../../README.md)
