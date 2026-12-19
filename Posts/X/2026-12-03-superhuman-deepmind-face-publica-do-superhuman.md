---
titulo: "Superhuman (DeepMind): face pública do Superhuman Reasoning"
autor: "@IntuitMachine"
rede: X
data: 2026-12-03
area: agentes
url: https://x.com/IntuitMachine/status/2128458268561297433
veredito: não verificado
tags: [post, rede/x, area/agentes, veredito/nao-verificado, relevancia/media]
---
# Superhuman (DeepMind): face pública do Superhuman Reasoning

**@IntuitMachine** · 2026-12-03 · [post original](https://x.com/IntuitMachine/status/2128458268561297433) · ❤ 272 · 🔖 296

## Resumo
Segundo o autor, o repositório público superhuman do Google DeepMind reúne artefatos da equipe Superhuman Reasoning, liderada por Thang Luong. Ele inclui benchmarks usados no desempenho de medalha de ouro na IMO 2025 com o Gemini Deep Think: IMO-AnswerBench, com 400 problemas, IMO-ProofBench, com 60 provas, e IMO-GradingBench, com 1.000 avaliações humanas. O repo também traz o agente matemático Aletheia, formalizações em Lean 4 do framework LEAP (cerca de 750K linhas sobre o décimo problema de Hilbert sobre anéis de inteiros) e resultados recentes em teoria dos números, como Cohen–Lenstra.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** média

## Texto original
> Everyone’s sleeping on this.
>
> Google DeepMind quietly dropped a repo called superhuman and almost no one is talking about it.
>
> It’s the public face of their Superhuman Reasoning team (led by Thang Luong). Not a marketing landing page — actual artifacts from systems that are solving research-level math.
>
> What’s inside:
>
> 1. The IMO gold trail
> They hit gold-medal standard at the 2025 IMO with Gemini Deep Think. This repo releases the benchmarks that got them there:
> - IMO-AnswerBench (400 hard short-answer problems)
> - IMO-ProofBench (60 proof problems vetted by experts)
> - IMO-GradingBench (1,000 human gradings for auto-evaluation)
>
> 2. Aletheia
> A math research agent (Gemini Deep Think + iterative generate/verify/revise). They’re releasing prompts + outputs on actual research problems — Erdős problems, eigenweight computations, etc. Not “solve this contest problem.” Real open problems.
>
> 3. LEAP
> Agentic formal math framework (LLM-in-Lean). They’re dropping massive Lean 4 formalizations, including ~750K lines of code on Hilbert’s tenth problem over rings of integers, plus Putnam 2025 solutions and more.
>
> 4. FutureMath / Erdős-Hajnal
> They have AI-generated (Cogentic + Gemini 4) proofs of the Erdős–Hajnal conjecture for all finite paths and co-paths. Full manuscripts + Lean code. Human involvement was basically “here’s the prompt.”
>
> 5. Cohen–Lenstra (dropped hours ago)
> New results on average 5-torsion and second moment of 3-torsion in class groups of quadratic fields — again via Cogentic, with Lean formalizations coming. This is number theory, not contest math.
>
> Go look. Star it. Read the READMEs. The interesting stuff is in the subdirectories, not the root.

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
