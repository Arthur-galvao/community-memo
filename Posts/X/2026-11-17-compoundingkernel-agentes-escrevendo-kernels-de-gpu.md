---
titulo: "CompoundingKernel: agentes escrevendo kernels de GPU"
autor: "@dair_ai"
rede: X
data: 2026-11-17
area: codigo
url: https://x.com/dair_ai/status/2122806742048448924
veredito: credível
tags: [post, rede/x, area/codigo, tema/codigo, veredito/credivel, relevancia/baixa]
---
# CompoundingKernel: agentes escrevendo kernels de GPU

**@dair_ai** · 2026-11-17 · [post original](https://x.com/dair_ai/status/2122806742048448924) · ❤ 145 · 🔖 160

## Resumo
Post da dair_ai sobre o CompoundingKernel (arXiv 2611.19230): mais de mil agentes escrevem kernels de GPU do zero, com 235 problemas, todos com kernel verificado. Os números batem com o abstract; os kernels são para B200.

## Avaliação
- **Veredito:** credível — Paper verificado e números batem com o abstract.
- **Relevância:** baixa

## Texto original
> Banger paper from Amazon on self-improving agents.
>
> (bookmark it)
>
> CompoundingKernel writes GPU kernels from scratch with over a thousand agents:
>
> - 235 problems, every one with a verified correct kernel
> - First place on the public L1, L2 and Quantization boards of SOL-ExecBench on NVIDIA B200
> - 4.40x faster than the reference baseline on the 209 public problems
>
> The agents start from each problem's PyTorch definition, with no reference kernels and no official scores. An archive outside the model keeps every correct kernel and its lineage. An LLM controller reads the archive, picks a parent, and gives each child agent one direction. Checks outside the model decide correctness.
>
> The controller beat a UCB-style tree search on 35 of 38 problems at equal wall time. It chose parents about as well, but made 2.4x as many correct attempts. One restart fix raised the fleet's evaluation rate 3.6x.
>
> If you scale an agent search, measure how many reliable evaluations per hour it runs before adding agents.
>
> https://arxiv.org/abs/2611.19230
>
> Chat with Paper: https://academy.dair.ai/papers/compoundingkernel-self-improving-from-zero-to-first-2611.19230

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
