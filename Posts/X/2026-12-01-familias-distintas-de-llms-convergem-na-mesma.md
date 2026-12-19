---
titulo: "Famílias distintas de LLMs convergem na mesma geometria interna"
autor: "@MichaelPoli6"
rede: X
data: 2026-12-01
area: interpretabilidade
url: https://x.com/MichaelPoli6/status/2127810114673598761
veredito: credível com ressalvas
tags: [post, rede/x, area/interpretabilidade, veredito/credivel-com-ressalvas, relevancia/alta]
---
# Famílias distintas de LLMs convergem na mesma geometria interna

**@MichaelPoli6** · 2026-12-01 · [post original](https://x.com/MichaelPoli6/status/2127810114673598761) · ❤ 775 · 🔖 761

## Resumo
Segundo os autores, famílias diferentes de LLMs (Inkling-2-Small, GLM-5.3-Flash, DeepSeek-V4-Flash, Qwen3.8-Flash, gpt-oss-120b) convergem em boa parte para a mesma geometria interna. Eles apresentam o geometric imprinting, que transfere essa estrutura de um modelo da geração anterior para um novo pré-treino, com ganhos de compute relatados de 1,5× no geral e até 2× em código.

## Avaliação
- **Veredito:** credível com ressalvas — Fonte primária plausível (paper/lab/repo oficial); números ainda dependem da fonte.
- **Relevância:** alta

## Texto original
> Completely different families of LLMs (Inkling-2-Small, GLM-5.3-Flash, DeepSeek-V4-Flash, Qwen3.8-Flash, gpt-oss-120b) converge to much of the same internal geometry, extending beyond token neighborhoods to how hidden states evolve across depth and along a sequence.
>
> Today we share one recipe in a family of pretraining techniques we call geometric imprinting. Geometric imprinting transfers this coordinate-invariant structure from a previous-generation model into new pretraining runs. It works across models of any size, without full-corpus distillation and with vanishingly small overhead. In a controlled fixed tokens-per-parameter scaling ladder, we see consistent compute multipliers from 1.5x overall up to 2x on code, with every domain improving and the multiplier growing with scale.
>
> We also observe a few interesting phenomena: imprinting appears to form certain attention circuits faster, driving much larger gains on in-context recall tokens (3x to 5.7x on associative-recall bigrams).
>
> More broadly, this opens another path for one generation of models to accelerate pretraining of the next, without re-learning shared structure from scratch.

---
Mapa: [Interpretabilidade](../../Mapas/interpretabilidade.md) · [Início](../../README.md)
