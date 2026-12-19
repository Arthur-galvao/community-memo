---
titulo: "Setup Claude Code: Opus planeja, Haiku busca, Sonnet edita/revisa"
autor: "@Grirku"
rede: X
data: 2026-11-21
area: agentes
url: https://x.com/Grirku/status/2124217584069538007
veredito: não verificado
tags: [post, rede/x, area/agentes, tema/codigo, tema/harness, veredito/nao-verificado, relevancia/alta]
---
# Setup Claude Code: Opus planeja, Haiku busca, Sonnet edita/revisa

**@Grirku** · 2026-11-21 · [post original](https://x.com/Grirku/status/2124217584069538007) · ❤ 195 · 🔖 434

## Resumo
Segundo o autor, o setup dele reserva o Opus 5.5 em esforço xhigh para planejar, orquestrar e aprovar, enquanto o Haiku 5.5 em low faz as buscas, o Sonnet 5.5 em medium edita e o Sonnet 5.5 em high revisa cada diff. Hooks rodam os testes após cada edição e o Opus só lê resumos, não a saída crua dos agentes, mantendo o contexto pequeno mesmo com 1.3M tokens lidos pelos agentes.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** alta

## Texto original
> YOU'RE PAYING OPUS 5.5 PRICES FOR F*CKING GREP. HERE'S MY ENTIRE CLAUDE CODE SETUP.
>
> I spent weeks testing every Claude Code feature so you don't have to.
>
> This is the whole thing. One tree. Copy it.
>
> The rule: Opus 5.5 thinks. Everything else is done by cheaper models.
>
> Opus 5.5 on xhigh plans, orchestrates and signs off. It never touches a file.
> Haiku 5.5 on low does every search. Your built-in Explore secretly runs on Opus. Mine doesn't.
> Sonnet 5.5 on medium makes the edits.
> Sonnet 5.5 on high reviews every diff and catches what the others missed.
> Hooks run the tests after every edit. Claude can't skip them.
>
> Opus never reads raw agent output. Only summaries come back.
> 1.3M tokens read by agents. Opus context stays tiny.
>
> You launch it like this:
>
> claude --model opus --effort xhigh
>
> The full tree
> > main session: Opus 5.5 · effort xhigh · plans + signs off
> > .claude/agents/Explore.md → model: haiku · effort: low (overrides the built-in, which inherits Opus)
> > .claude/agents/fixer.md → model: sonnet · effort: medium
> > .claude/agents/reviewer.md → model: sonnet · effort: high
> > settings.json → PostToolUse hook runs tests after every edit
> > settings.json → CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL=sonnet so workflow agents don't inherit Opus
> > /tasks and /workflows → check the real model of every agent
>
> Paste the tree + this prompt into Claude Code ↓
>
> Rebuild my Claude Code setup around this tree:
>
> Create .claude/agents/Explore.md (haiku, effort low, Read/Grep/Glob, summary under 200 words), fixer.md (sonnet, effort medium, smallest patch, tests after each edit) and reviewer.md (sonnet, effort high, real bugs only).
>
> In .claude/settings.json add a PostToolUse hook on Edit|Write that runs my tests, and set CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL to sonnet.
>
> Main session stays on Opus at xhigh: plan, delegate, read summaries only, sign off.
>
> Show me every file as a diff first.
>
> bookmark this. you'll want it the next time you open Claude Code.

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
