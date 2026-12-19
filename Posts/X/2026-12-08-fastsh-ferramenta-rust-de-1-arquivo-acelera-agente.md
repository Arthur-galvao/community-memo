---
titulo: "fastsh: ferramenta Rust de 1 arquivo acelera agente no Windows (38×)"
autor: "@DLDX028"
rede: X
data: 2026-12-08
area: agentes
url: https://x.com/DLDX028/status/2130125167573758269
veredito: não verificado
tags: [post, rede/x, area/agentes, tema/latencia, tema/mcp, veredito/nao-verificado, relevancia/alta]
---
# fastsh: ferramenta Rust de 1 arquivo acelera agente no Windows (38×)

**@DLDX028** · 2026-12-08 · [post original](https://x.com/DLDX028/status/2130125167573758269) · ❤ 2864 · 🔖 5118

## Resumo
Segundo o post, o fastsh é uma ferramenta gratuita em Rust, de um único arquivo .exe e sob licença MIT, que substitui o PowerShell no Windows para agentes como Claude Code e Codex. O autor afirma até 38× mais velocidade de execução e 48% menos consumo de cota, com comandos residentes em memória e paralelismo de 10 a 15 comandos. São números do post e de testes citados nele, sem verificação independente no texto.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** alta

## Texto original
> 卧槽，一个单文件工具就能让 AI Agent 最高执行提速 38 倍、省下 48% 额度消耗 🤯
>
> 昨晚在日文圈一夜爆了 8.9 万浏览、2,300 书签的免费 Rust 神器「fastsh」，用单个 .exe 替掉 Windows 龟速 PowerShell，专治反重力、Claude Code、Codex 卡顿
>
> 连日本博主实测也跑出 34 倍提速，核心狠在这 3 点：
>
> • 告别反复启动和假死：内置 50+ 常用命令常驻内存，不再每次重开 PowerShell（150ms → 0.1ms）；后台子进程忘关管道 150ms 自动切断，彻底治好白等 25～60 秒卡死
> • 并行跑 + 压上下文省一半钱：一次并行跑 10～15 条命令，长网页和日志先压成 <8.8KB 目录图再喂给 AI；反重力总耗时 61.5 秒 → 20.9 秒，Claude Code 账单 $0.43 → $0.22
> • 5 秒一键装完还能秒卸：兼容 Antigravity / Claude Code / Codex / Cursor / Windsurf，自带纯本地面板实时看省了多少时间和 Token
>
> 免费 MIT 开源，Windows 10/11 直接下 Release 里的 exe 跑一行命令就接好了（原推 @qwinkletee / @studio_yebisu），开源地址：
>
> https://github.com/QwinkleTee/fastsh

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
