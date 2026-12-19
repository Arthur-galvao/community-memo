---
titulo: "Floodgates: até 7,5× mais rápido com speculative decoding em looped LMs"
autor: "@crazyMLguy"
rede: X
data: 2026-11-28
area: inferencia
url: https://x.com/crazyMLguy/status/2126828107344863566
veredito: credível com ressalvas
tags: [post, rede/x, area/inferencia, tema/latencia, veredito/credivel-com-ressalvas, relevancia/alta]
---
# Floodgates: até 7,5× mais rápido com speculative decoding em looped LMs

**@crazyMLguy** · 2026-11-28 · [post original](https://x.com/crazyMLguy/status/2126828107344863566) · ❤ 302 · 🔖 288

## Resumo
Segundo o post, o Floodgates é um método de speculative decoding para modelos de linguagem com loops que gera vários tokens em paralelo usando um loop raso como rascunho, enquanto o modelo completo verifica os tokens mantendo a geração sem perdas. Os resultados relatados incluem decodificação até 7.5× mais rápida que a geração autorregressiva padrão, throughput até 1.9× maior que a baseline mais forte em batches grandes, avaliação em 7 modelos com loops e 5 benchmarks de matemática, código e raciocínio. O método reutiliza os parâmetros do próprio modelo e a KV cache profunda, com adaptadores LoRA leves para rascunho de múltiplos tokens.

## Avaliação
- **Veredito:** credível com ressalvas — Fonte primária plausível (paper/lab/repo oficial); números ainda dependem da fonte.
- **Relevância:** alta

## Texto original
> 𝗙𝗹𝗼𝗼𝗱𝗴𝗮𝘁𝗲𝘀: 𝗨𝗽 𝘁𝗼 𝟳.𝟱× 𝗙𝗮𝘀𝘁𝗲𝗿 𝗟𝗟𝗠 𝗜𝗻𝗳𝗲𝗿𝗲𝗻𝗰𝗲
>
> What if an LLM could predict multiple future tokens using just one of its recurrent loops?
>
> That’s the idea behind Floodgates, a new speculative decoding method for looped language models.
>
> Instead of generating tokens one by one, Floodgates uses a shallow loop to draft multiple tokens in parallel. The full model then verifies them, keeping generation lossless.
>
> Key results:
>
> Up to 7.5× faster decoding than standard autoregressive generation.
>
> Faster than prior lossless methods in most evaluated settings.
>
> Up to 1.9× higher throughput than the strongest baseline at large batch sizes.
>
> Evaluated across 7 looped models and 5 math, coding, and reasoning benchmarks.
>
> The clever part: it reuses the model’s own parameters and deep KV cache, with lightweight LoRA adapters for multi-token drafting.
>
> A promising direction for making recurrent LLMs significantly faster at inference.
>
> Paper: https://arxiv.org/abs/2611.33896
>
> Code: https://github.com/MisakiTaro0414/floodgates

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
