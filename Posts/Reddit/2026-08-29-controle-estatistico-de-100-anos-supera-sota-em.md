---
titulo: "Controle estatístico de 100 anos supera SOTA em anomalias de séries temporais"
autor: "u/eamonnkeogh"
rede: Reddit
data: 2026-08-29
area: avaliacao
url: https://www.reddit.com/r/MachineLearning/comments/1w1wt1s/you_can_beat_sota_time_series_anomaly_detection/
tags: [post, rede/reddit, area/avaliacao, tema/benchmark, tema/estatistica, tema/avaliacao]
---
# Controle estatístico de 100 anos supera SOTA em anomalias de séries temporais

**u/eamonnkeogh** · Reddit r/MachineLearning · 2026-08-29 · [post original](https://www.reddit.com/r/MachineLearning/comments/1w1wt1s/you_can_beat_sota_time_series_anomaly_detection/)

## Resumo
O autor diz que testou o benchmark TSB-AD-M, usado por muitos artigos de detecção de anomalias em séries temporais, e que em grande parte dos casos conseguiu superar os métodos SOTA com Statistical Process Control (SPC), um algoritmo de 100 anos. Ele mostra um exemplo de traço de ECG em que o SPC tem resultado perfeito e cita dezenas de traços marcados como TAO ainda mais triviais. Não afirma que os algoritmos propostos nos artigos sejam ruins, mas que o benchmark é trivial demais para sustentar as alegações, e pede introspecção da comunidade.

## Trecho original
> You can beat SOTA Time Series Anomaly Detection methods with a 100 year old algorithm [R]
>
> Time Series Anomaly Detection (TSAD) seems to be one of the hottest topics in NeurIPS, SIGKDD, VLDB etc.
>
> Many (perhaps most) papers evaluate on Paparrizos’ TSB-AD-M benchmark…
>
> However, I tested these benchmark datasets and found that in most cases I could beat the SOTA TSAD methods with a 100-year-old algorithm, simple Statistical Process Control (SPC). In the attached example, SPC gets perfect results.
>
> If we can […]

---
Mapa: [Avaliação e benchmarks](../../Mapas/avaliacao.md) · [Início](../../README.md)
