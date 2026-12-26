---
titulo: "Nested-MoE evita checkpoints comprimidos por faixa de memória"
autor: "@ethantsliu"
rede: X
data: 2026-12-24
area: quantizacao-e-compressao
url: https://x.com/ethantsliu/status/2135841257327132949
tags: [post, rede/x, area/quantizacao-e-compressao, tema/moe, tema/quantizacao, tema/compressao-de-contexto, tema/raciocinio, tema/modelos-pequenos]
---
# Nested-MoE evita checkpoints comprimidos por faixa de memória

**@ethantsliu** · X · 2026-12-24 · [post original](https://x.com/ethantsliu/status/2135841257327132949)

## Resumo
O post apresenta o Nested-MoE, que evita pagar por checkpoints comprimidos separados para cada faixa de memória ao ordenar experts intactos com consciência de fronteira, preservando o fechamento do raciocínio. O paper citado usa o Qwen3.5-35B-A3B e relata um checkpoint de 65,4 GiB recuperado contra 238 GiB totais de oito checkpoints.

## Trecho original
> Nested-MoE
> clever way to avoid paying for separate compressed checkpoints per tier of how much memory you have. Ordering intact experts with boundary awareness actually keeps reasoning closure intact.
>
> O post apresenta o Nested-MoE, que evita pagar por checkpoints comprimidos separados para cada faixa de memória: ordena experts intactos com consciência de fronteira para preservar o fechamento do raciocínio. O paper […]

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
