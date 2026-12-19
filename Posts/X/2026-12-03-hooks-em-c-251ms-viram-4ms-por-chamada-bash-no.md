---
titulo: "Hooks em C: 251ms viram 4ms por chamada bash no Claude Code"
autor: "@dreamyskyline"
rede: X
data: 2026-12-03
area: agentes
url: https://x.com/dreamyskyline/status/2128539761963098374
veredito: não verificado
tags: [post, rede/x, area/agentes, tema/harness, veredito/nao-verificado, relevancia/alta]
---
# Hooks em C: 251ms viram 4ms por chamada bash no Claude Code

**@dreamyskyline** · 2026-12-03 · [post original](https://x.com/dreamyskyline/status/2128539761963098374) · ❤ 1685 · 🔖 2696

## Resumo
Segundo o autor, substituir hooks Python de PreToolUse/PostToolUse por um único binário C compilado reduz cada chamada bash do Claude Code de 251ms para 4ms no Linux (2.3ms no Mac), mantendo as mesmas verificações de segurança. O post cita ainda cache pequeno para as checagens de início de sessão (5.3s para 220ms), backup SQLite via VACUUM INTO com zstd sob limite de memória e gates de build paralelo por PSI de CPU, além de enxugar os CLAUDE.md de worktrees de subagentes de 15.7 KB para 195 B.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** alta

## Texto original
> You can save ~250ms on every Claude Code bash call just by putting your Python hooks in one C binary. 251ms -> 4ms (Linux), 2ms (Mac), same safety checks.
>
> four fixes did almost all the work, zero safety cut:
>
> replace Python PreToolUse/PostToolUse hooks with one compiled C binary (251ms -> 4ms on Linux, 2.3ms on Mac). docs:
> https://code.claude.com/docs/en/hooks
>
> split session-start checks onto a tiny cache and skip vault hints in worker lanes (5.3s -> 220ms).
>
> swap full SQLite backups for VACUUM INTO + zstd under a memory cap, and gate parallel builds on /proc/pressure/cpu (PSI > 40%). https://www.sqlite.org/lang_vacuum.html https://docs.kernel.org/accounting/psi.html
>
> strip boilerplate from subagent worktree CLAUDE.md files (15.7 KB -> 195 B).

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
