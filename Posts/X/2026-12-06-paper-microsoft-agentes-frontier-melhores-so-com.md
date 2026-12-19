---
titulo: "Paper Microsoft: agentes frontier melhores só com shell"
autor: "@rohanpaul_ai"
rede: X
data: 2026-12-06
area: agentes
url: https://x.com/rohanpaul_ai/status/2129429322507436078
veredito: credível com ressalvas
tags: [post, rede/x, area/agentes, tema/harness, veredito/credivel-com-ressalvas, relevancia/alta]
---
# Paper Microsoft: agentes frontier melhores só com shell

**@rohanpaul_ai** · 2026-12-06 · [post original](https://x.com/rohanpaul_ai/status/2129429322507436078) · ❤ 1465 · 🔖 1377

## Resumo
Segundo o post, um paper da Microsoft propõe o Freehand, harness com apenas uma ferramenta bash, histórico de chat editável pelo modelo e medição de tokens, custo e tempo, sem fluxo pré-definido. Em 11 configurações em 5 domínios, ele superou o harness original de cada modelo frontier em média 5.1 pontos, com custo 49% menor. Com modelos de camada inferior, os harnesses originais venceram por 5.1 a 6.7 pontos, segundo o texto.

## Avaliação
- **Veredito:** credível com ressalvas — Fonte primária plausível (paper/lab/repo oficial); números ainda dependem da fonte.
- **Relevância:** alta

## Texto original
> New Microsoft paper finds that frontier agents score higher at lower cost when the harness gives them only a shell and stops deciding for them.
>
> Harnesses like Codex, Claude Code, and Gemini CLI wrap models in long prompts, 20+ tools, fixed timeouts, and automatic memory compaction. These presets fix choices before the model even sees the task.
>
> They built Freehand: 1 bash tool, a chat history the model can edit, and a meter of tokens, cost, and time. Its prompt is about 200 words and sets no workflow.
>
> Across 11 settings in 5 domains, Freehand beat each model's own first-party harness every time, by 5.1 points on average at 49% lower cost. With lower-tier models, the first-party harnesses won by 5.1 to 6.7 points.
>
> On frontier models, strip your agent harness down to a shell, editable memory, and cost feedback, but keep heavier presets for weaker models.

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
