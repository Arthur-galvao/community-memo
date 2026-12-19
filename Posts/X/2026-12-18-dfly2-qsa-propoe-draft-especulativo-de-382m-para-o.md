---
titulo: "DFly2-QSA propõe draft especulativo de 382M para o Qwen4-35B-A3B"
autor: "@Oluwaphilemon1"
rede: X
data: 2026-12-18
area: inferencia
url: https://x.com/Oluwaphilemon1/status/2133756102202347933
tags: [post, rede/x, area/inferencia, tema/decodificacao-especulativa, tema/atencao, tema/kv-cache, tema/modelos-pequenos]
---
# DFly2-QSA propõe draft especulativo de 382M para o Qwen4-35B-A3B

**@Oluwaphilemon1** · X · 2026-12-18 · [post original](https://x.com/Oluwaphilemon1/status/2133756102202347933)

## Resumo
Segundo o post, o DFly2-QSA é um modelo rascunho de 382M de parâmetros para decodificação especulativa no Qwen4-35B-A3B, com atenção esparsa QSA. O desenvolvedor relata média de 3,62 tokens por bloco em contexto de 128K, contra 2,56 do DFlash2, cerca de 70,7% mais tokens por bloco.

## Trecho original
> A new speculative decoding approach is targeting one of the biggest challenges in accelerating Qwen4-35B-A3B inference: working efficiently with its sparse-attention architecture.
>
> DFly2 has introduced DFly2-QSA, a 382M-parameter speculative drafter designed specifically for Qwen4’s QSA-based sparse-attention MoE architecture.
>
> The developer reports that it generates an average of 3.62 tokens per block at a 128K […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
