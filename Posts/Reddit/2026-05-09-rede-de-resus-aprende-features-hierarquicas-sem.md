---
titulo: "Rede de ReSUs aprende features hierárquicas sem backpropagation"
autor: "u/44th--Hokage"
rede: Reddit
data: 2026-05-09
area: arquiteturas
url: https://www.reddit.com/r/mlscaling/comments/1t86v6u/a_network_of_biologically_inspired_rectified/
tags: [post, rede/reddit, area/arquiteturas, tema/teoria, tema/recorrencia]
---
# Rede de ReSUs aprende features hierárquicas sem backpropagation

**u/44th--Hokage** · Reddit r/mlscaling · 2026-05-09 · [post original](https://www.reddit.com/r/mlscaling/comments/1t86v6u/a_network_of_biologically_inspired_rectified/)

## Resumo
O resumo descreve uma arquitetura neural multicamada inspirada em biologia, feita de Rectified Spectral Units (ReSUs). Cada unidade projeta uma janela recente do histórico de entrada numa direção canônica obtida por CCA de pares passado-futuro e retifica a componente positiva ou negativa, formando um algoritmo local e autossupervisionado. Numa rede de duas camadas treinada em cenas naturais de tradução, as unidades da primeira camada, cada uma ligada a um pixel, desenvolveram filtros temporais parecidos com os de neurônios pós-fotorreceptores de Drosophila, incluindo adaptação à relação sinal-ruído.

## Trecho original
> A Network of Biologically Inspired Rectified Spectral Units (ReSUs) Learns Hierarchical Features Without Error Backpropagation | "Brain-like artificial neurons that teach themselves to recognize increasingly complex patterns by predicting the future from the past, without needing training data."
>
> Abstract: We introduce a biologically inspired, multilayer neural architecture composed of Rectified Spectral Units (ReSUs). Each ReSU projects a recent window of its input history onto a canonical direction obtained via canonical correlation analysis (CCA) of previously observed past-future input pairs, and then rectifies either its positive or negative component. By encoding canonical directions in synaptic […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
