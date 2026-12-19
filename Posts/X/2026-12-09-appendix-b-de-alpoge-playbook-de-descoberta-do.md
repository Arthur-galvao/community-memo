---
titulo: "Appendix B de Alpöge: playbook de descoberta do Claude"
autor: "@IntuitMachine"
rede: X
data: 2026-12-09
area: codigo
url: https://x.com/IntuitMachine/status/2130627224336306457
veredito: não verificado
tags: [post, rede/x, area/codigo, tema/codigo, veredito/nao-verificado, relevancia/media]
---
# Appendix B de Alpöge: playbook de descoberta do Claude

**@IntuitMachine** · 2026-12-09 · [post original](https://x.com/IntuitMachine/status/2130627224336306457) · ❤ 578 · 🔖 911

## Resumo
Segundo o autor, o Appendix B do paper de Levent Alpöge (arXiv:2608.13637) descreve um harness multiagente com cerca de 60 subagentes simultâneos, 54 papers lidos e cerca de 31 milhões de tokens de saída, dos quais apenas 2 agentes encontraram o avanço. O autor aponta como ingredientes um contrato de anti-bajulação, controles de falsificação obrigatórios, revisores hostis e cegos por modo de falha, reprovações em sala limpa e parada por saturação do loop. Segundo ele, esse loop adversarial composto, e não um prompt único, explica os avanços de 1/2 para 2/3 e 5/6 relatados no texto.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** média

## Texto original
> Almost nobody has read Appendix B of Levent Alpöge's August 13 paper - where the actual secret sauce for Claude discovery is leaked.
>
> Here is the real playbook buried in arXiv:2608.13637 🧵👇
>
> First, kill the myth that this was a "genius prompt."
>
> The secret sauce is a brutal, high-burn multi-agent harness inside Claude Code:
>
> ~60 concurrent sub-agents dispatched
>
> 54 arXiv papers downloaded and read
>
> Thousands of shell commands and numerical checks
>
> ~31 million output tokens generated
>
> Only 2 of the 60 agents found the breakthrough. 30 hit dead ends. 13 existed purely to destroy the other agents' work.
>
> Secret Sauce #1:
>
> Weaponize anti-sycophancy.
>
> Jarred Sumner opened the second session by urging Claude to "take a big leap of faith" and "believe in yourself."
> Claude flatly refused: "Confidence is not an input to whether a proof survives refereeing."
>
> They locked in an epistemic contract: Sumner's push licensed broad, wild exploration, while Claude kept adversarial review permanently on and promised to report "nothing survived" if nothing did.
>
> If your AI agrees with your hype, your harness is broken.
>
> Secret Sauce #2:
>
> Plant landmines for your own AI.
>
> Most AI "breakthroughs" are hallucinations that secretly prove too much. So every single sub-agent was forced to obey three standing orders:
>
> Write an actual chain of reasoning, not a sketch
>
> Test every mechanism against control objects where the Riemann Hypothesis is known to be false (Davenport–Heilbronn, Epstein zeta functions, Beurling systems)
>
> Explicitly name the first step that isn't fully justified
>
> Most lines died fast against the controls. That was the entire point.
>
> Secret Sauce #3:
>
> Stop aiming at the headline.
>
> They didn't even try to prove 2/3.
>
> Agent "E2" spent 3.5 hours trying to upper-bound a negative subspace (the Pontryagin index) of Weil's Hermitian form. It realized the upper bound was completely vacuous.
>
> Instead of quitting, it flipped the bookkeeping to the dual count (positive eigenvalues via Sylvester's law of inertia) and accidentally unlocked 1/2 unconditionally.
>
> The secret sauce is letting dead ends invert.
>
> Secret Sauce #4:
>
> Never ask an AI "is this right?"
>
> When E2 claimed 1/2, the orchestrator didn't celebrate. Its immediate reaction: "My prior is that it's wrong."
>
> It routed around the claimant and dispatched 3 blind, hostile reviewers—each assigned ONE specific failure mode:
>
> (A) Localization and window leakage
> (B) Secretly importing RH or Hardy–Littlewood
> (C) Linear algebra + the Davenport–Heilbronn control test
>
> Generic review is theater. Targeted hostility is how you find truth.
>
> Secret Sauce #5:
>
> Erase the memory and make it prove it again.
>
> All three hostile reviewers failed to kill it (the control objects under-certified rather than over-certified).
> Then came the real flex: a clean-room agent—given only the theorem statement and zero prior files—reproved the prime-side asymptotic via two independent routes.
>
> Later, when another agent proved the core rank–trace lemma (Lemma 3.2), blind reviewers threw 100,000 random + gradient-optimized adversarial matrices at it trying to break it.
>
> That's how 1/2 compounded into 2/3—and then 5/6.
> A fresh agent built Lemma 3.2 on top of E2's verified output, jumping the bound to 2/3.
>
> Then, after the first draft circulated, referee instances spotted a regrouping inside the exact same lemma that upgraded 2/3 to simple zeros and pushed distinct zeros to 5/6. You don't one-shot a breakthrough; you compound verified joints.
>
> Secret Sauce #6:
>
> Hard-code loop saturation.
>
> After 10 independent passes, Claude pulled the plug: "Past the point where more of me looking at it adds information. It needs a human analytic number theorist."
>
> That's when Levent Alpöge, Ralph Furman, Brian Conrey, and Daniel Goldston stepped in to verify it, and Eric Easley orchestrated the Lean 4 formalization.
> 10/10
>
> The secret sauce of arXiv:2608.13637 isn't a magic model. It's an Adversarial Research Loop:
>
> Lock an anti-sycophancy contract
>
> Define brutal falsification controls
>
> Run parallel, distant lines of attack
>
> Dispatch blind, failure-mode-specific hostile reviewers
>
> Force clean-room reproofs + adversarial numerics
>
> Stop at loop saturation and hand off to formal/human verification
>
> Stop prompting like a tourist. Build a hostile harness.

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
