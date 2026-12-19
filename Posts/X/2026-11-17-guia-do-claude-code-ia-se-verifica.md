---
titulo: "Guia do Claude Code: IA se verifica"
autor: "@namcios"
rede: X
data: 2026-11-17
area: codigo
url: https://x.com/namcios/status/2122491476693459295
veredito: credível
tags: [post, rede/x, area/codigo, tema/codigo, tema/harness, veredito/credivel, relevancia/baixa]
---
# Guia do Claude Code: IA se verifica

**@namcios** · 2026-11-17 · [post original](https://x.com/namcios/status/2122491476693459295) · ❤ 645 · 🔖 1008

## Resumo
namcios divulga um guia do time do Claude Code para dar ferramentas à IA verificar o próprio trabalho, e afirma que a IA escreve 90% do código do time. O artigo confere, mas não tem relação com inferência local.

## Avaliação
- **Veredito:** credível — Artigo confirmado; a cifra de 90% não foi checada.
- **Relevância:** baixa

## Texto original
> o time por trás do claude code explicou como eles conseguem fazer com que a IA crie e revise sozinha 90% do código do time inteiro
>
> o guia explica como dar as ferramentas pra IA verificar o próprio trabalho e escrever código melhor e confiável
>
> só colar isso aqui no claude code 👇
>
> ```
> read this article thoroughly - https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/
>
> then set up this repo to verify its own work the way the article describes: create a verify skill in .claude/skills/ that boots and smoke-tests the app end to end, run tests, build and lint before opening any PR, stop and ask me after 3 failed fix rounds, keep review rules on the default branch so a change can never edit its own checks, and never skip, retry or add sleeps to a flaky test. show me the plan before changing anything
> ```

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
