---
titulo: "LoopCD no Inkling-2-Mini: contraste Pass3×Pass1, AA-Omniscience -9→-3,4"
autor: "@onloglogn"
rede: X
data: 2026-11-24
area: raciocinio
url: https://x.com/onloglogn/status/2125295749613363374
veredito: não verificado
tags: [post, rede/x, area/raciocinio, tema/raciocinio, veredito/nao-verificado, relevancia/alta]
---
# LoopCD no Inkling-2-Mini: contraste Pass3×Pass1, AA-Omniscience -9→-3,4

**@onloglogn** · 2026-11-24 · [post original](https://x.com/onloglogn/status/2125295749613363374) · ❤ 1516 · 🔖 1356

## Resumo
Segundo o autor, o LoopCD é um método de decodificação nativo para transformers com loops que melhora o Inkling-2-Mini em raciocínio, conhecimento e código agêntico sem treinamento extra. Em vez de descartar a predição fraca do Pass 1, ele contrasta o Pass 3 (forte) contra o Pass 1 (fraco) na decodificação, amplificando o que os 3 loops por token já melhoraram. Ele destaca o AA-Omniscience saltando de -9.0 para -3.4, com não-alucinação de 66.5% para 71.8%, mesmo com loops extras deixando a factualidade de livro fechado estável no post de lançamento.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** alta

## Texto original
> Turns out @thinkymachines's impressive Inkling-2-Mini has even stronger potential hiding right inside its loops. With LoopCD, we boost it across reasoning, knowledge, and agentic coding, with zero extra training.
>
> LoopCD https://arxiv.org/abs/2610.02185 is a decoding method built natively for looped transformers. Here's how it works:
>
> Inkling 2 Mini loops 3x per token, refining a weaker Pass 1 prediction into a stronger Pass 3 and discarding the rest. Instead of throwing Pass 1 away, LoopCD contrasts Pass 3 (the strong prediction) against Pass 1 (the weak prediction) at decoding time, naturally amplifying what looping just improved.
>
> Most interesting result: TML's launch post noted that extra loops leave closed-book factuality (AA-Omniscience) flat. LoopCD still jumps it from -9.0 → -3.4 (non-hallucination: 66.5% → 71.8%).

---
Mapa: [Raciocínio e computação em tempo de teste](../../Mapas/raciocinio.md) · [Início](../../README.md)
