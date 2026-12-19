---
titulo: "Teste compara fidelidade do BF16 com NVFP4 nativo no GB10"
autor: "@0xBakeer"
rede: X
data: 2026-12-17
area: quantizacao-e-compressao
url: https://x.com/0xBakeer/status/2133578214568017972
tags: [post, rede/x, area/quantizacao-e-compressao, tema/quantizacao, tema/baixa-precisao, tema/gpu, tema/avaliacao]
---
# Teste compara fidelidade do BF16 com NVFP4 nativo no GB10

**@0xBakeer** · X · 2026-12-17 · [post original](https://x.com/0xBakeer/status/2133578214568017972)

## Resumo
O autor relata um teste de fidelidade entre BF16, com 15,94 GiB, e NVFP4 nativo no GB10, com 6,71 GiB, usando vLLM. Segundo o post, o NVFP4 manteve 99,2% de acerto na escolha de ferramenta em 120 casos congelados e 98,3% em 120 casos desafiadores, com velocidade 2,34x maior, mas a taxa de inversão em margens próximas subiu de 5,0% para 10,0%.

## Trecho original
> 3/5 BF16 (15.94 GiB) vs Native Blackwell NVFP4 (6.71 GiB) quantization fidelity:
>
> vLLM loaded 84 native FlashInferCutlassNvFp4LinearKernel layers and 52 FlashInferFp8LinearKernel layers on GB10. Comparing aligned per-case probability distributions across 240 prompts showed three things:
>
> ✴️ Aggregate fidelity stays tight: BF16 Packed to NVFP4 Packed matched top-1 tool choice on 119 of 120 frozen cases (99.2%, mean […]

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
