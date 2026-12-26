---
titulo: "Sequential separa estado e predição em Transformers"
autor: "@ryankim17920"
rede: X
data: 2026-12-20
area: arquiteturas
url: https://x.com/ryankim17920/status/2134810995721699579
tags: [post, rede/x, area/arquiteturas, tema/recorrencia, tema/atencao, tema/contexto-longo, tema/avaliacao]
---
# Sequential separa estado e predição em Transformers

**@ryankim17920** · X · 2026-12-20 · [post original](https://x.com/ryankim17920/status/2134810995721699579)

## Resumo
O autor apresenta seu paper aceito na ICLR 2027, que divide o SPS em duas pilhas, uma de estado e outra de predição, para isolar o papel de cada uma. Segundo o post, a arquitetura resultante, chamada Sequential, supera Transformers nos 4 tamanhos testados com o mesmo compute e os mesmos dados.

## Trecho original
> Can we separate state and prediction in Transformers without extra compute? In my #ICLR2027 paper, I split SPS (Monea et al. 2026) into two stacks to see what each role does. That led to Sequential, which beats Transformers at all 4 sizes at equal compute and data.
>
> Paper separa SPS (Monea et al. 2026) em duas stacks (estado vs predição) e propõe Sequential, que bate Transformers nos 4 tamanhos testados com mesmo […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
