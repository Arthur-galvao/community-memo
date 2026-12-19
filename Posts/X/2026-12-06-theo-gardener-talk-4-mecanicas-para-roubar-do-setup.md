---
titulo: "Theo gardener talk: 4 mecânicas para roubar do setup dele"
autor: "@dreamyskyline"
rede: X
data: 2026-12-06
area: agentes
url: https://x.com/dreamyskyline/status/2129630887629463793
veredito: não verificado
tags: [post, rede/x, area/agentes, tema/harness, veredito/nao-verificado, relevancia/media]
---
# Theo gardener talk: 4 mecânicas para roubar do setup dele

**@dreamyskyline** · 2026-12-06 · [post original](https://x.com/dreamyskyline/status/2129630887629463793) · ❤ 355 · 🔖 721

## Resumo
Segundo o autor, que assistiu aos 45 minutos da talk do Theo, a parte mais útil de engenharia está entre os minutos 30 e 42. Ele destaca código antigo como template que puxa modelos melhores para baixo, o custo do TTL de cache de prompt em ciclos de validação, a remoção de testes ruins de agente e um check de CI rápido que reproduz eventos reais. O autor questiona checks mutáveis em sistemas difíceis e propõe contrapartes mais duras, como limite de bytes, sandbox sem rede com holdouts cegos e métricas de qualidade em vez de contagem de PRs.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** média

## Texto original
> watched all 45 minutes of Theo's gardener talk so you don't have to. Most of the real engineering sits between minutes 30 and 42, and four specific mechanics are worth stealing before you hit the two walls where the gardener metaphor breaks.
>
> Around 30:00 Theo drops the sharpest line in the video: "Sonnet 4.5 slop was blocking Opus 5.5." Old code from humans or earlier models sits in the repo as in-context templates that drag down stronger models. Then at 36:57 he hits the real economics flip. A 5-minute dev server barely slows a human filing 10 PRs a week, but it blows Anthropic's 5-minute prompt-cache TTL so every validation turn misses cache reads and caps how many lanes you can run in parallel.
>
> At 38:20 he deleted roughly half the unit tests in T3 Code in a single 250,000-LOC PR (~11,000 tests) because bad agent tests act as templates that spawn even more pointless tests, and only 4 ever came back. When a bad test still slips in, they reopen that exact thread, ask the agent why it thought the test made sense, and delete the misleading doc or helper at the root. At 40:04 he added a 30 to 45 second CI check that replays real agent thread events through a simulated pipe to catch wire-protocol regressions past 5 KB, giving babysitting agents a fast wooden stake to optimize against.
>
> That whole loop works well for cooperative agents shipping web features. Where I hit a wall is hard systems and optimization work. A mutable CI script in the same repo gets Goodharted the moment an agent optimizes hard enough, and 400+ merged PRs a day mixes real shipped work with micro-PR churn and rework loops. Relying on human eyeballs to spot lint suppressions creeping like ivy also breaks down fast at that volume.
> In my own harness I had to swap wooden stakes for harder mechanical walls.
>
> Always-loaded rule files sit behind a pre-edit byte ceiling instead of growing forever as prose, cutting my Opus call-1 load from 83.8k down to 23.1k tokens on lean runs. For optimization runs, I hash-pin the goal inside a network-free Linux sandbox with blind holdouts and use hardware retired-instruction counters (678x lower bursty noise than wall time). Instead of counting merged PRs, I track first-pass defect rate, rework token share, and whether a kept edit replicates on fresh unseen cases and seeds.
>
> I am still stealing the ask-the-agent-why stem audit straight into my own maintenance loop - tracing which stale file misled a model beats adding another prose rule to AGENTS.md every time. Once agents get good enough to game mutable checks, though, you need a sealed eval bench on top of the garden

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
