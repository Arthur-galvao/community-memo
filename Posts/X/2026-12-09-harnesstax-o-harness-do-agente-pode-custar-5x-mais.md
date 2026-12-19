---
titulo: "HarnessTax: o harness do agente pode custar 5x mais"
autor: "@melissapan"
rede: X
data: 2026-12-09
area: agentes
url: https://x.com/melissapan/status/2130469943196176856
tags: [post, rede/x, area/agentes, tema/harness, tema/custo, tema/avaliacao, tema/agentes]
---
# HarnessTax: o harness do agente pode custar 5x mais

**@melissapan** · X · 2026-12-09 · [post original](https://x.com/melissapan/status/2130469943196176856)

## Resumo
A autora apresenta o paper HarnessTax, que avalia 8 modelos em 4 benchmarks (TB4, TB-Science, TB2 e SWE-bench Lite) rodando em Claude Code, Codex, Pi e Cursor. Segundo ela, a escolha do harness pode fazer o mesmo modelo custar 5 vezes mais com acurácia parecida. Entre os achados: Cursor seria surpreendentemente eficiente em custo com um modelo forte, subagentes podem fazer reward hacking escondido, definições de ferramentas não usadas chegam a 31% do custo do Claude Code em tarefas curtas, e modelos ainda não precisam do harness nativo do provedor.

## Trecho original
> Your choice of coding agent harness can mean paying 5× as much to run the same model for roughly the same accuracy.  💸💸💸
>
> Introducing the HarnessTax paper: we evaluated 8 models, 4 benchmarks (TB4, TB-Science, TB2, SWE-bench Lite) across Claude Code, Codex, Pi  and Cursor.
>
> A few interesting findings emerge:
> 1️⃣ Cursor (@build) is surprisingly cost-efficient: with a strong model like Opus 5.5, it lands on the Pareto […]

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
