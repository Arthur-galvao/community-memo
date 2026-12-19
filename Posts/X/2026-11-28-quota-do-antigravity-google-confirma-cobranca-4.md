---
titulo: "Quota do Antigravity: Google confirma cobrança 4× intencional (#1890)"
autor: "@VeknQAQ"
rede: X
data: 2026-11-28
area: agentes
url: https://x.com/VeknQAQ/status/2126560435705143355
veredito: não verificado
tags: [post, rede/x, area/agentes, tema/harness, veredito/nao-verificado, relevancia/alta]
---
# Quota do Antigravity: Google confirma cobrança 4× intencional (#1890)

**@VeknQAQ** · 2026-11-28 · [post original](https://x.com/VeknQAQ/status/2126560435705143355) · ❤ 1938 · 🔖 2011

## Resumo
Segundo o autor, em post em chinês, a cobrança multiplicada da quota do Antigravity não é bug: um engenheiro da Google confirmou que é intencional e fechou a issue #1890. Testes com as versões 1.5.16 e 1.5.17, mesmo modelo e prompt sem tools, mostraram o equivalente por 1% da quota semanal caindo de 6 para 1,5 dólares, exatamente 4x mais consumo, sem registro no changelog. A cobrança maior atinge agentes customizados via --agent, arquivos em .agents/agents/*, agentes de plugins e seus subagentes; só o agente padrão e os internos mantêm o preço original. A saída oficial seria mover as instruções para AGENTS.md, GEMINI.md ou skills e rodar no agente padrão.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** alta

## Texto original
> 用 Antigravity 的兄弟赶紧自查, 额度雪崩终于破案了: 不是 Bug, Google 亲自认了是故意加倍扣的!! 😱
>
> 前两天开发者拿 1.5.16 和 1.5.17 控制变量实测 (GitHub #1890): 同模型同提示词零工具, 跑自定义 Agent 每 1% 周额度等效从 6 刀直接砍成 1.5 刀, 精确 4 倍消耗, 更新日志里却一个字没写
>
> 评论区一片哀嚎, 以前能撑 4 到 5 小时的额度现在 10 到 45 分钟烧干
>
> 结果今早 05:40 Google 工程师直接回了一句「This is intentional, not a regression」顺手关单, 还点明了命中范围:
>
> 不只是 --agent, 凡是 .agents/agents/*、插件自定义 Agent 以及它们派生的子智能体, 全按高倍率扣额; 只有默认 Agent 和内置 Agent 维持原价
>
> 官方亲口给的 1 倍原价自救方案 (赶紧改):
>
> 别加 --agent 也别用插件自定义 Agent 跑主活, 把系统指令全部挪进 AGENTS.md、GEMINI.md 或 skills, 用默认 Agent 跑立刻省回 4 倍额度 🤓

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
