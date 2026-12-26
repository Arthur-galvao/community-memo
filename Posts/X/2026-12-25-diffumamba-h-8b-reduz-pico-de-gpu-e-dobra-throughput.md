---
titulo: "DiffuMamba-H-8B reduz pico de GPU e dobra throughput"
autor: "@VaibhavS_16"
rede: X
data: 2026-12-25
area: arquiteturas
url: https://x.com/VaibhavS_16/status/2136132127674560547
tags: [post, rede/x, area/arquiteturas, tema/hibrido, tema/ssm, tema/difusao, tema/serving, tema/kv-cache]
---
# DiffuMamba-H-8B reduz pico de GPU e dobra throughput

**@VaibhavS_16** · X · 2026-12-25 · [post original](https://x.com/VaibhavS_16/status/2136132127674560547)

## Resumo
O post apresenta o DiffuMamba-H-8B, modelo de linguagem por difusão que, segundo o autor, reduz em 77% o pico de memória GPU em 16K tokens de saída e entrega 2,5× de throughput contra LLaDA-8B com Fast-dLLM v1. Das 32 camadas, apenas 6 de atenção mantêm cache crescente; as outras 26 usam Mamba-2 com estado de tamanho fixo. Em 12 benchmarks, teria equivalência com iLLaDA-8B treinado em 12T de tokens, usando pouco mais de 1T.

## Trecho original
> Introducing DiffuMamba-H-8B  just before Christmas 🎄🎉!
> Our new diffusion language model gives 77% less peak GPU memory at 16K output tokens and 2.5× throughput vs LLaDA-8B + Fast-dLLM v1.
> But why?
> Because out of 32 layers, it only has 6 attention layers that keep a growing cache. The other 26 use Mamba-2 to carry context forward in a fixed-size state.
> Across 12 benchmarks, we scored on par with iLLaDA-8B, that was […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
