---
titulo: "Freehand: prompt curto vence scaffolding pesado em modelos frontier"
autor: "@cyrusasg"
rede: X
data: 2026-12-08
area: agentes
url: https://x.com/cyrusasg/status/2130429874271895705
veredito: credível com ressalvas
tags: [post, rede/x, area/agentes, tema/harness, veredito/credivel-com-ressalvas, relevancia/alta]
---
# Freehand: prompt curto vence scaffolding pesado em modelos frontier

**@cyrusasg** · 2026-12-08 · [post original](https://x.com/cyrusasg/status/2130429874271895705) · ❤ 1674 · 🔖 2001

## Resumo
Segundo o autor, a engenharia de harness está convergindo para a "bitter lesson", com dois sinais recentes. O paper Microsoft Freehand usaria um prompt de cerca de 200 palavras, uma única ferramenta bash, contexto autogerido e nenhum fluxo prescrito, superando Codex, Claude Code e Gemini CLI a cerca de metade do custo em modelos frontier, enquanto scaffolding mais pesado só venceria em modelos mais fracos. Um post da Anthropic reforçaria que patches e controles criados para modelos antigos viram peso morto em modelos novos, e que a orquestração complexa atual é uma muleta temporária dos limites dos modelos.

## Avaliação
- **Veredito:** credível com ressalvas — Fonte primária plausível (paper/lab/repo oficial); números ainda dependem da fonte.
- **Relevância:** alta

## Texto original
> harness engineering is converging to the bitter lesson
>
> two great signals this week:
>
> 1) the microsoft freehand paper (https://arxiv.org/abs/2612.02442): ~a 200-word prompt, a single bash tool, self-managed context, and no prescribed workflows beats codex, claude code, and gemini cli at ~half the cost on frontier models. heavier scaffolding only wins on weaker models
>
> 2) anthropic’s "unhobbling agent harnesses" post (https://claude.dev/blog/unhobbling-agent-harnesses/): basically saying the patches and extra controls you built into harnesses for older models turn into dead weight and cost drag on newer ones
>
> most complex orchestration we build today is just a temporary crutch for current model limits. as models get stronger, the harness shrinks to clean primitives + observability, and control shifts back to the model

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
