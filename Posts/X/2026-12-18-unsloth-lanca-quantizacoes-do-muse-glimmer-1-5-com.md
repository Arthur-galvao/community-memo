---
titulo: "Unsloth lança quantizações do Muse Glimmer 1.5 com Q4_K_XL quase sem perdas"
autor: "@danielhanchen"
rede: X
data: 2026-12-18
area: quantizacao-e-compressao
url: https://x.com/danielhanchen/status/2134072111715229783
tags: [post, rede/x, area/quantizacao-e-compressao, tema/quantizacao, tema/baixa-precisao, tema/pesos-abertos]
---
# Unsloth lança quantizações do Muse Glimmer 1.5 com Q4_K_XL quase sem perdas

**@danielhanchen** · X · 2026-12-18 · [post original](https://x.com/danielhanchen/status/2134072111715229783)

## Resumo
O autor afirma que a Unsloth fez quantizações para o Muse Glimmer 1.5, com UD-Q4_K_XL sendo uma conversão 99,9% sem perdas do INT4 QAT. O post explica que o formato INT4 armazena (q + offset)*s com escalas e offsets em F16, enquanto o Q4_K do llama.cpp não é preciso, o que exigiu uma busca por argmin.

## Trecho original
> We made some Unsloth quants for Muse Glimmer 1.5 - UD-Q4_K_XL is a 99.9% lossless conversion of INT4 QAT &amp; NVFP4 is exact minus embds
>
> INT4 stores (q + offset)*s with F16 scales &amp; offsets. llama.cpp's Q4_K stores d*sc*q - (dmin*m) &amp; () isn't precise, so we had to argmin search it https://t.co/XM3QSq3e0x

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
