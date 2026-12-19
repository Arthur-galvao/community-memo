---
titulo: "Harness com memória de RSI (paper do Google)"
autor: "@omarsar0"
rede: X
data: 2026-11-17
area: agentes
url: https://x.com/omarsar0/status/2122701047118635485
veredito: credível
tags: [post, rede/x, area/agentes, tema/harness, tema/memoria, veredito/credivel, relevancia/alta]
---
# Harness com memória de RSI (paper do Google)

**@omarsar0** · 2026-11-17 · [post original](https://x.com/omarsar0/status/2122701047118635485) · ❤ 1351 · 🔖 1803

## Resumo
omarsar0 destaca paper do Google sobre RSI contínuo no nível do harness, com memória persistente que guarda o porquê de cada edição. Segundo o post, o otimizador melhora 9 de 10 rodadas quando lembra as edições passadas; um harness evoluído no Opus começa abaixo do inicial em outro modelo.

## Avaliação
- **Veredito:** credível — Números conferem com o paper (arXiv 2611.18856).
- **Relevância:** alta
- **Próximo passo:** Ler o paper no link e comparar o critério de manter ou reverter edições com o das suas próprias alterações de harness.

## Texto original
> Banger paper from Google on RSI.
>
> (bookmark it)
>
> They propose an approach for continual recursive self-improvement at the harness level. They also propose their own self-improving memory system for the harness optimizer.
>
> This clearly highlights the importance of traces and having a functional, adaptive, and structured persistent memory system in your harness.
>
> They show that a harness optimizer improves 9 of 10 continued runs when it remembers why it made each past edit.
>
> They discuss that a common problem shows up when you change the model or the benchmark. An Opus-evolved harness started at 68.41 on Gemini, below the 73.89 of the plain seed harness.
>
> Self-Improvement Memory groups past edits by the harness problem they addressed. For each edit, it stores the rationale, predicted outcome, observed outcome, and evaluation context. The proposer and the selector both read it before making new changes.
>
> Across four domains, including Terminal-Bench 2.1 to Terminal-Bench 4, SIM beats continuing from the harness alone in six cross-dataset and four Opus-to-Gemini settings. Across ten coding runs, it adds 2.36 points on average (p=0.003).
>
> If you evolve harnesses automatically, store the reasons and results of each edit next to the code.
>
> https://arxiv.org/abs/2611.18856
>
> Chat with Paper: https://academy.dair.ai/papers/self-improvement-memory-enables-continual-recursive-self-improvement-2611.18856

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
