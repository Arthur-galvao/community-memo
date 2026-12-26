---
titulo: "Chip Elberta projeta 1.408 tok/s a 25W para 32 agentes"
autor: "@crazyMLguy"
rede: X
data: 2026-12-25
area: inferencia
url: https://x.com/crazyMLguy/status/2136271999685267935
tags: [post, rede/x, area/inferencia, tema/cpu, tema/gpu, tema/on-device, tema/decodificacao-especulativa, tema/energia]
---
# Chip Elberta projeta 1.408 tok/s a 25W para 32 agentes

**@crazyMLguy** · X · 2026-12-25 · [post original](https://x.com/crazyMLguy/status/2136271999685267935)

## Resumo
O post divulga o Elberta, processador RISC-V com NPU customizada projetado por pesquisadores do Georgia Tech para inferência local de LLM, com projeções calibradas em FPGA para 4 nm no Qwen3.5-9B. Segundo a publicação, um agente atinge 139 tok/s, 32 agentes alcançam 44 tok/s cada e o total chega a 1.408 tok/s a 25W, reutilizando pesos com decodificação especulativa.

## Trecho original
> 1,408 tokens/sec at just 25W and Researchers designed an open-source AI chip to run 32 agents simultaneously.
> Georgia Tech researchers designed Elberta, a RISC-V processor with a custom NPU for local LLM inference.
> Projected 4nm performance on Qwen3.5-9B:
> • Single agent: 139 tok/s
> • 32 agents: 44 tok/s each
> • Combined: 1,408 tok/s
> The trick? Reuse model weights across 32 agents with speculative decoding.
> The FPGA […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
