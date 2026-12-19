---
titulo: "Pedir mudança mínima ao agente de código reduz o patch em 40%"
autor: "@rohanpaul_ai"
rede: X
data: 2026-12-14
area: codigo
url: https://x.com/rohanpaul_ai/status/2132530146477556102
tags: [post, rede/x, area/codigo, tema/codigo, tema/agentes, tema/swe, tema/testes, tema/avaliacao]
---
# Pedir mudança mínima ao agente de código reduz o patch em 40%

**@rohanpaul_ai** · X · 2026-12-14 · [post original](https://x.com/rohanpaul_ai/status/2132530146477556102)

## Resumo
O autor resume um paper da Amazon: agentes de código escrevem muito mais código do que a tarefa pede, e três frases no system prompt pedindo mudança mínima e sem testes ou docs não solicitados reduziram o patch médio em 40% em 14 modelos, sem mudança significativa na taxa de resolução no SWE-bench Verified. Ele também relata que patches de 1 a 1,5x o tamanho do fix humano foram resolvidos em 59,6% dos casos, contra 34,8% acima de 10x, e recomenda testar A/B por modelo.

## Trecho original
> New Amazon paper finds that AI coding agents write far more code than tasks need, and telling a coding agent to make the minimal change and skip unrequested tests shrinks its patch size by 40%.
>
> Agents often fix the bug, then add unrequested tests and documentation on top. Pass/fail benchmarks score that the same as a clean fix, yet every extra line must be reviewed and kept.
>
> They scored patch size against the […]

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
