---
titulo: "PR no llama.cpp melhora a qualidade de modelos GGUF de 3 bits"
autor: "@Oluwaphilemon1"
rede: X
data: 2026-12-19
area: quantizacao-e-compressao
url: https://x.com/Oluwaphilemon1/status/2134125348858040666
tags: [post, rede/x, area/quantizacao-e-compressao, tema/quantizacao, tema/pesos-abertos, tema/modelos-pequenos, tema/baixa-precisao]
---
# PR no llama.cpp melhora a qualidade de modelos GGUF de 3 bits

**@Oluwaphilemon1** · X · 2026-12-19 · [post original](https://x.com/Oluwaphilemon1/status/2134125348858040666)

## Resumo
Segundo o post, uma nova pull request do llama.cpp melhora a representação de pesos de 3 bits para reduzir a diferença em relação ao modelo original. Os primeiros resultados relatam queda de 14,94% no KLD do Qwen3.5-4B IQ3_M, 10,65% no IQ3_S e 8,79% no Qwen2.5-7B IQ3_S.

## Trecho original
> 3-bit GGUF models could soon get a quality upgrade without requiring additional storage or memory.
>
> A new pull request in llama.cpp introduces improvements to the quantisation process, specifically targeting how 3-bit weights are represented.
>
> The goal is straightforward: reduce the difference between the outputs of a quantised model and its original, higher-precision counterpart.
>
> And the early results are […]

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
