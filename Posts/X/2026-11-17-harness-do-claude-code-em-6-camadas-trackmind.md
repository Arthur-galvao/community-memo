---
titulo: "Harness do Claude Code em 6 camadas (Trackmind)"
autor: "@0xTrackmind"
rede: X
data: 2026-11-17
area: agentes
url: https://x.com/0xTrackmind/status/2122767213417619691
veredito: credível com ressalvas
tags: [post, rede/x, area/agentes, tema/codigo, tema/harness, veredito/credivel-com-ressalvas, relevancia/media]
---
# Harness do Claude Code em 6 camadas (Trackmind)

**@0xTrackmind** · 2026-11-17 · [post original](https://x.com/0xTrackmind/status/2122767213417619691) · ❤ 914 · 🔖 1466

## Resumo
Post de 0xTrackmind lista seis camadas do harness (tools, contexto, permissões, hooks, etc.) e atribui a visão à Anthropic. O artigo não traz as '6 camadas' nem a atribuição; as práticas (CLAUDE.md curto, hooks, sandbox) são plausíveis.

## Avaliação
- **Veredito:** credível com ressalvas — Práticas plausíveis; o enquadramento 'Anthropic revelou' é síntese do autor.
- **Relevância:** média
- **Próximo passo:** Usar as seis camadas como checklist do seu harness, sem citar o post como fonte oficial da Anthropic.

## Texto original
> this harness paper is f*cking gold
>
> Anthropic engineers revealed what actually makes Claude Code work so well. spoiler: it's not the model.
>
> the secret: the harness. that's the whole gap.
>
> prompt engineering → context engineering → harness engineering.
>
> the 6 layers of the harness:
>
> layer 1 → tools
>
> fewer tools, one job each.
> every error tells the agent what to try next.
>
> layer 2 → context
>
> short CLAUDE.md → files on demand → compaction when it fills up.
>
> layer 3 → permissions
>
> reads + tests → auto.
> deploys + deletes → ask a human.
> everything → sandbox.
>
> layer 4 → hooks
>
> before a tool runs → block secrets and protected files.
> after every edit → format, lint, typecheck. no exceptions.
>
> layer 5 → verification
>
> fresh reviewer reads the diff, not the summary → runs the tests → fail? fix → rerun.
>
> layer 6 → evals
>
> every harness change scored → success, tokens, turns → keep what wins.
>
> the model is the engine. the harness is the whole car.
>
> they even packed all 6 layers into one prompt. paste it into Claude Code and it engineers the harness for you.
>
> 6 layers. 1 prompt. 0 infinite loops.
>
> full breakdown in the Harness Engineering guide below ↓

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
