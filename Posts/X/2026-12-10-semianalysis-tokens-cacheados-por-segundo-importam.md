---
titulo: "SemiAnalysis: tokens cacheados por segundo importam para inferência"
autor: "@SemiAnalysis_"
rede: X
data: 2026-12-10
area: inferencia
url: https://x.com/SemiAnalysis_/status/2131136901562376295
tags: [post, rede/x, area/inferencia, tema/kv-cache, tema/serving, tema/latencia]
---
# SemiAnalysis: tokens cacheados por segundo importam para inferência

**@SemiAnalysis_** · X · 2026-12-10 · [post original](https://x.com/SemiAnalysis_/status/2131136901562376295)

## Resumo
O autor discorda da ideia de que seja irrelevante quantos tokens cacheados por segundo se processa no desempenho de inferência ponta a ponta. Ele argumenta que as cargas atuais são 96% ou mais de entrada cacheada e que armazenar, agrupar e transferir KV cache entre meios é não trivial, citando milhares de contribuidores open source e a opinião de mantenedores do vLLM.

## Trecho original
> We disagree that “it is irrelevant how many cached tokens per second you can do.” in the context of end-to-end inference performance. Workloads today are 96%+ cached input and storing/pooling/transferring/etc. KV cache on/across different mediums is non-trivial. Thousands of OSS contributors are working on projects like https://t.co/apd2L4WtM4, https://t.co/UO0pJyQP2i and https://t.co/p6DWCLWtqj
>
> Here is what […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
