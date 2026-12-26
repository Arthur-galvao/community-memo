---
titulo: "Quantização com grade espiral girada supera NF4 e INT4"
autor: "@unifiedenergy11"
rede: X
data: 2026-12-25
area: quantizacao-e-compressao
url: https://x.com/unifiedenergy11/status/2136426964470612287
tags: [post, rede/x, area/quantizacao-e-compressao, tema/quantizacao, tema/baixa-precisao, tema/pesos, tema/kernel, tema/teoria]
---
# Quantização com grade espiral girada supera NF4 e INT4

**@unifiedenergy11** · X · 2026-12-25 · [post original](https://x.com/unifiedenergy11/status/2136426964470612287)

## Resumo
O autor propõe girar cada anel de uma grade polar de quantização em um ângulo fixo, meio passo em 4 bits e razão áurea em 3 bits, para evitar que erros de arredondamento se acumulem na mesma direção. Com o mesmo número de bits e a mesma tabela de 2 KB, afirma ter superado NF4, MXFP4, INT4 e NF3 em modelos de 1,5B, 7,6B e 35B, permitindo ainda atualizações ao vivo sem manter pesos FP16.

## Trecho original
> Saw an M.C. Escher spiral grid posted by @Ebayednoob and had a strange thought: what if 3-bit and 4-bit quantization breaks because the grid lines up too neatly?
> When quantized weights sit on the same radial spokes, rounding errors stack in the same direction. We twisted each ring by one fixed angle — half a step at 4-bit, the Golden Ratio at 3-bit.
> Same number of bits. Same 2 KB lookup table. No extra […]

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
