---
titulo: "Quantização agressiva aumenta tokens gerados por resposta em até 38%, diz avaliação"
autor: "@bnjmn_marie"
rede: X
data: 2026-12-12
area: quantizacao-e-compressao
url: https://x.com/bnjmn_marie/status/2131589660573069477
tags: [post, rede/x, area/quantizacao-e-compressao, tema/quantizacao, tema/avaliacao, tema/benchmark, tema/modelos-pequenos, tema/baixa-precisao]
---
# Quantização agressiva aumenta tokens gerados por resposta em até 38%, diz avaliação

**@bnjmn_marie** · X · 2026-12-12 · [post original](https://x.com/bnjmn_marie/status/2131589660573069477)

## Resumo
O autor diz ter avaliado 24 GGUFs do Inkling 2 Mini e defende que se meça eficiência de tokens ao avaliar modelos quantizados. Segundo ele, a quantização agressiva aumentou em até 38% em média o número de tokens por resposta em 11 benchmarks, chegando a 57% no LiveCodeBench e no GPQA Diamond, o que significa mais tempo de decodificação, possivelmente mais energia e um KV cache que enche mais rápido. Ele compara dois quants de exatamente 6,5 GB: um com tipos padrão de GGUF, que gera 38% mais tokens, e outro em um formato mais sofisticado, o kaiPTQ, que gera só 14% mais tokens e resolve 7 problemas a mais no LiveCodeBench.

## Trecho original
> I evaluated 24 GGUFs of Inkling 2 Mini. One thing I wish more people would measure when evaluating quantized models is token efficiency.
>
> In my evals, aggressive quantization increased the number of tokens generated per answer by up to 38% on average across 11 benchmarks.
>
> On LiveCodeBench and GPQA Diamond, the increase reached 57%!
>
> That's more time spent decoding, potentially higher electricity consumption, and a […]

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
