---
titulo: "JEPA anti-collapse: 100% no PushT com modelo de 474 mil parâmetros"
autor: "@MarcJSchmidt"
rede: X
data: 2026-12-09
area: multimodal-e-mundo
url: https://x.com/MarcJSchmidt/status/2130657644192899130
veredito: não verificado
tags: [post, rede/x, area/multimodal-e-mundo, veredito/nao-verificado, relevancia/media]
---
# JEPA anti-collapse: 100% no PushT com modelo de 474 mil parâmetros

**@MarcJSchmidt** · 2026-12-09 · [post original](https://x.com/MarcJSchmidt/status/2130657644192899130) · ❤ 231 · 🔖 240

## Resumo
Segundo o autor, a nova arquitetura anti-collapse para JEPA atinge 100% (50/50) no PushT em open-loop estrito com CEM L2 flat, em 15 mil steps (~18 min em 1 RTX 3080 Ti), com um modelo de 474 mil parâmetros, cerca de 30x menor que o LeWM. O post afirma que o modelo mantém R2 de 0,90 ou mais por 32 steps autoregressivos sem stop-gradient, e mostra uma comparação 3D em PCA entre 7 métodos anti-collapse na mesma arquitetura.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** média

## Texto original
> sneak peek of our new arch and anti-collapse. feels like a real turning point for JEPA
>
> 100% (50/50) on PushT under strict open-loop flat-L2 CEM in just 15k steps (~18 min on 1× RTX 3080 Ti) with a 474k-param model (~30× smaller than LeWM, 48×48 gray, fs=1).
>
> instead of drifting after a few steps, it holds 0.90+ R2 across 32 autoregressive rollout steps with zero stop-gradient (-SG).
>
> here is a 3D PCA manifold comparison across 7 anti-collapse methods on the exact same 474k arch & 15k budget (note how badly SIGReg & VICReg fracture):

---
Mapa: [Multimodal, voz, vídeo e modelos de mundo](../../Mapas/multimodal-e-mundo.md) · [Início](../../README.md)
