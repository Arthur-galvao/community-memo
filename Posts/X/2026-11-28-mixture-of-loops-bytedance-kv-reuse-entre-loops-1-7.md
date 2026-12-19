---
titulo: "Mixture-of-Loops (ByteDance): KV reuse entre loops, 1,7× eficiência"
autor: "@askalphaxiv"
rede: X
data: 2026-11-28
area: inferencia
url: https://x.com/askalphaxiv/status/2126540399175184872
veredito: credível com ressalvas
tags: [post, rede/x, area/inferencia, tema/latencia, veredito/credivel-com-ressalvas, relevancia/alta]
---
# Mixture-of-Loops (ByteDance): KV reuse entre loops, 1,7× eficiência

**@askalphaxiv** · 2026-11-28 · [post original](https://x.com/askalphaxiv/status/2126540399175184872) · ❤ 1450 · 🔖 1060

## Resumo
Segundo o post, a ByteDance adicionou Mixture-of-Loops Attention a Transformers com loops, substituindo o feedback baseado em resíduo por reuse de KV cache entre camadas. Isso permite recuperar informação de loops anteriores e viabiliza decodificação em uma única travessia, sem executar vários loops por token novo. Em modelos de 700M, o texto afirma 1.7x mais eficiência de tokens de treino que o OLMo3 e melhora média de 2.1% de acurácia em um MoE de 3B, com latência de decodificação comparável à de Transformer sem loops em experimentos pequenos.

## Avaliação
- **Veredito:** credível com ressalvas — Fonte primária plausível (paper/lab/repo oficial); números ainda dependem da fonte.
- **Relevância:** alta

## Texto original
> ByteDance just added Mixture-of-Loops Attention inside looped Transformers, replacing residual-based feedback with KV-cache reuse across layers.
>
> This Mixture-of-Loops Transformer lets layers to selectively retrieve information from previous loops, while its KV-based design removes the need to execute multiple loops for every new token, making single-traversal decoding possible.
>
> On 700M models, it achieves 1.7x better training-token efficiency than OLMo3, while improving avg accuracy by 2.1% on a 3B MoE model. Its optimized decoding also matches non-looped Transformer latency in small-scale experiments too.
>
> https://www.alphaxiv.org/abs/2611.34923

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
