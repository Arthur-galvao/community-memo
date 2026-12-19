---
titulo: "TiDAR: rascunho por difusão e saída autorregressiva da Nvidia"
autor: "u/44th--Hokage"
rede: Reddit
data: 2026-01-08
area: arquiteturas
url: https://www.reddit.com/r/mlscaling/comments/1q7en44/nvidia_research_presents_tidar_think_in_diffusion/
tags: [post, rede/reddit, area/arquiteturas, tema/difusao, tema/atencao, tema/decodificacao-especulativa]
---
# TiDAR: rascunho por difusão e saída autorregressiva da Nvidia

**u/44th--Hokage** · Reddit r/mlscaling · 2026-01-08 · [post original](https://www.reddit.com/r/mlscaling/comments/1q7en44/nvidia_research_presents_tidar_think_in_diffusion/)

## Resumo
O post apresenta o TiDAR, arquitetura híbrida em nível de sequência da Nvidia Research que rascunha tokens por difusão e amostra a saída final de forma autorregressiva, tudo em uma única passada com máscaras de atenção estruturadas. O resumo citado defende que o método equilibra geração paralela rápida com a qualidade da geração autorregressiva, usando melhor a densidade de compute da GPU.

## Trecho original
> Nvidia Research Presents TiDAR: Think in Diffusion, Talk in Autoregression | "Closing the Generative Quality Gap between Diffusion and Autoregressive Models"
>
> Abstract: Diffusion language models hold the promise of fast parallel generation, while autoregressive (AR) models typically excel in quality due to their causal structure aligning naturally with language modeling. This raises a fundamental question: can we achieve a synergy with high throughput, higher GPU utilization, and AR level quality? Existing methods fail to effectively balance these two aspects, either […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
