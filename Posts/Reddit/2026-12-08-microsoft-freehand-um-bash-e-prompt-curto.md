---
titulo: "Microsoft Freehand: um bash e prompt curto superariam Claude Code e Codex"
autor: "u/MusicAndWineZ"
rede: Reddit
data: 2026-12-08
area: agentes
url: https://www.reddit.com/r/LLMDevs/comments/1yfpltx/microsofts_freehand_paper_says_one_bash_tool_and/
tags: [post, rede/reddit, area/agentes, tema/agentes, tema/harness, tema/ferramentas, tema/custo]
---
# Microsoft Freehand: um bash e prompt curto superariam Claude Code e Codex

**u/MusicAndWineZ** · Reddit r/LLMDevs · 2026-12-08 · [post original](https://www.reddit.com/r/LLMDevs/comments/1yfpltx/microsofts_freehand_paper_says_one_bash_tool_and/)

## Resumo
O post resume o paper Freehand, da Microsoft, que segundo ele usa um system prompt de cerca de 200 palavras, uma única ferramenta bash e memória gerida pelo próprio modelo. Em 11 cenários de cinco benchmarks, os autores relatam cerca de 5 pontos a mais na média sobre os harnesses do Codex, Claude Code e Gemini CLI, com aproximadamente metade do custo. O próprio paper ressalvaria que isso vale para modelos de fronteira, e modelos mais fracos ainda se sairiam melhor com mais estrutura em volta.

## Trecho original
> Microsoft's "Freehand" paper says one bash tool and a 200-word prompt beat Claude Code and Codex. So is everyone overbuilding their agents?
>
> Source: https://agenticfeed.io/microsoft-freehand-agent-harness-beats-codex-claude-code (paper and code are linked from there, it's open source)
>
> the setup is almost nothing: a ~200 word system prompt, a single bash tool, and the model manages its own memory. across 11 scenarios on five benchmarks they report about +5 points on average over the Codex, Claude Code and Gemini CLI harnesses, at roughly half the […]

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
