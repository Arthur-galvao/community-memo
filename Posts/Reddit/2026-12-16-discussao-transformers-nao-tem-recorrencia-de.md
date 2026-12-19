---
titulo: "Discussão: Transformers não têm recorrência de memória latente entre camadas"
autor: "u/Typical-Scene-5794"
rede: Reddit
data: 2026-12-16
area: arquiteturas
url: https://www.reddit.com/r/MachineLearning/comments/1yma826/a_fundamental_limitation_of_transformers_the_lack/
tags: [post, rede/reddit, area/arquiteturas, tema/recorrencia, tema/atencao, tema/cot, tema/raciocinio, tema/teoria]
---
# Discussão: Transformers não têm recorrência de memória latente entre camadas

**u/Typical-Scene-5794** · Reddit r/MachineLearning · 2026-12-16 · [post original](https://www.reddit.com/r/MachineLearning/comments/1yma826/a_fundamental_limitation_of_transformers_the_lack/)

## Resumo
O autor argumenta que Transformers padrão não têm recorrência de memória latente, ou seja, a informação flui de baixo para cima pelas camadas, mas não volta naturalmente. Para ele, sem chain of thought o Transformer não é Turing completo e fica uma arquitetura limitada, e o CoT seria um remendo que introduz recorrência via texto em vez de memória latente. O post é uma discussão teórica, sem experimentos.

## Trecho original
> A fundamental limitation of Transformers: the lack of latent memory recurrence [D]
>
> I’m not going to talk about the usual limitations of Transformers such as how more reasoning steps mean more latency, energy consumption and cost or how a longer context window isn’t equivalent to learning from experience.
>
> I want to talk about one of the geekier, more technical limitations, but perhaps also one of the most interesting & relevant ones.
>
> Standard Transformers lack latent memory recurrence, a form of […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
