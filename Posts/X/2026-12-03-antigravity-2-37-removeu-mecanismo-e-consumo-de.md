---
titulo: "Antigravity 2.37 removeu mecanismo e consumo de tokens subiu"
autor: "@FatFishAIWorld"
rede: X
data: 2026-12-03
area: agentes
url: https://x.com/FatFishAIWorld/status/2128319812741091575
veredito: não verificado
tags: [post, rede/x, area/agentes, tema/harness, veredito/nao-verificado, relevancia/media]
---
# Antigravity 2.37 removeu mecanismo e consumo de tokens subiu

**@FatFishAIWorld** · 2026-12-03 · [post original](https://x.com/FatFishAIWorld/status/2128319812741091575) · ❤ 239 · 🔖 90

## Resumo
Segundo o post, o consumo de tokens da versão mais recente do Antigravity parece visivelmente maior porque a 2.37.0 removeu o mecanismo introduzido na 2.35.0 chamado base.enable-work-efficiently-reminder = true. Esse mecanismo incentivava agrupar chamadas repetidas em uma só, reduzindo reprocessamento de contexto e raciocínio. O texto diz que a otimização também tinha sido destacada no changelog do CLI 1.5.13.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** média

## Texto original
> Token consumption in the latest version of Antigravity feels noticeably higher. Here’s what someone found:
>
> Antigravity 2.37.0 removed a mechanism introduced in 2.35.0:
>
> base.enable-work-efficiently-reminder = true
>
> This mechanism encouraged batching repeated calls into a single call, reducing repeated context processing and reasoning, thereby significantly cutting token consumption.
>
> It was even highlighted as a key optimization in the CLI 1.5.13 changelog. Now it’s been quietly removed too.
>
> Why are we seeing changes that make users burn through their tokens faster?
>
> Isn’t compute supposed to be scarce? Why remove optimizations that save compute and users’ quotas at the same time? 🤔

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
