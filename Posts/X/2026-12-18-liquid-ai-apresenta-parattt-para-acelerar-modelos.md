---
titulo: "Liquid AI apresenta ParaTTT para acelerar modelos recorrentes"
autor: "@liquidai"
rede: X
data: 2026-12-18
area: arquiteturas
url: https://x.com/liquidai/status/2133985667793539355
tags: [post, rede/x, area/arquiteturas, tema/ssm, tema/hibrido, tema/recorrencia, tema/gpu]
---
# Liquid AI apresenta ParaTTT para acelerar modelos recorrentes

**@liquidai** · X · 2026-12-18 · [post original](https://x.com/liquidai/status/2133985667793539355)

## Resumo
A Liquid AI apresenta o ParaTTT, método que aproxima em paralelo as atualizações de memória de camadas de test-time training (TTT) em modelos recorrentes. Segundo o post, com duas rodadas de refinamento o método atinge 7.3× a vazão de treino do TTT-MLP com 340M parâmetros e sequências de 4,096 tokens em oito GPUs AMD MI325X. A empresa afirma que a extração de informações de páginas web e de documentos da FDA supera as baselines Gated DeltaNet e Mamba-2 em 340M e 1.3B parâmetros.

## Trecho original
> Introducing 𝙿𝚊𝚛𝚊𝚃𝚃𝚃: faster training and stronger recall for recurrent language models.
>
> Recurrent models need to retain useful details in a fixed amount of memory. Test-time training (TTT) layers store information in the weights of a small neural network and update those weights through gradient descent as tokens arrive. These updates happen during inference too.
>
> 𝙿𝚊𝚛𝚊𝚃𝚃𝚃 approximates the memory updates in […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
