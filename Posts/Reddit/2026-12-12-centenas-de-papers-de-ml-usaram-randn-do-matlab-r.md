---
titulo: "Centenas de papers de ML usaram randn() do MATLAB, R ou Python para gerar dados"
autor: "u/Strong_Boy_757"
rede: Reddit
data: 2026-12-12
area: avaliacao
url: https://www.reddit.com/r/MachineLearning/comments/1yjh08x/hundreds_of_machine_learning_papers_caught_using/
tags: [post, rede/reddit, area/avaliacao, tema/avaliacao, tema/estatistica, tema/reproducibilidade, tema/ciencia]
---
# Centenas de papers de ML usaram randn() do MATLAB, R ou Python para gerar dados

**u/Strong_Boy_757** · Reddit r/MachineLearning · 2026-12-12 · [post original](https://www.reddit.com/r/MachineLearning/comments/1yjh08x/hundreds_of_machine_learning_papers_caught_using/)

## Resumo
O autor relata parte de uma auditoria da Blacklight que encontrou papers de periódicos da Nature usando funções de números pseudoaleatórios, como np.random.normal(), para gerar os dados experimentais. Ele dá exemplos: valores por execução de uma tabela de RMSE reproduzidos por ruído aleatório em torno do valor impresso, e figuras suplementares de um sensor óptico. Segundo o post, os papers citados foram citados de 50 a 300 vezes.

## Trecho original
> Hundreds of machine learning papers caught using MATLAB, R or Python's Randn() function to generate experimental data. "Training loss curve was a print out of pseudo-random values" "Entire 'industrial dataset' of randomly generated value" [D]
>
> Part of the larger research audit by Blacklight. All the papers are currently from top journals of Nature. The following papers are cited 50 - 300 times.
>
> Advanced hybrid LSTM-transformer architecture for real-time multi-task prediction in engineering system by Kangjie Cao, Ting Zhang, Jueqiao Huang (Tsinghua)
>
> Table 4 reports the prediction error (RMSE) of the proposed hybrid model and of comparison models. The […]

---
Mapa: [Avaliação e benchmarks](../../Mapas/avaliacao.md) · [Início](../../README.md)
