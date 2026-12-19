---
titulo: "WhiteMatter: conexões KV entre todas as camadas do Transformer"
autor: "u/Cy74"
rede: Reddit
data: 2026-12-05
area: arquiteturas
url: https://www.reddit.com/r/MachineLearning/comments/1ydvs8k/let_every_transformer_layer_reach_states_at_all/
tags: [post, rede/reddit, area/arquiteturas, tema/atencao, tema/kv-cache]
---
# WhiteMatter: conexões KV entre todas as camadas do Transformer

**u/Cy74** · Reddit r/MachineLearning · 2026-12-05 · [post original](https://www.reddit.com/r/MachineLearning/comments/1ydvs8k/let_every_transformer_layer_reach_states_at_all/)

## Resumo
O trabalho WhiteMatter propõe conexões cruzadas entre todas as camadas do Transformer, com keys e values de cada camada sendo uma mistura aprendida de estados ocultos de todas as camadas. Segundo os autores, isso permite compartilhar KV entre camadas leitoras para reduzir o KV cache. Eles relatam desempenho equivalente a um Transformer padrão com 50% mais camadas e vantagem mesmo com metade do KV cache. A ressalva é que camadas rasas de um token passam a depender de camadas profundas de tokens anteriores, o que impede processar todos os tokens de uma vez no treino e no prefill; eles propõem iteração cíclica para isso.

## Trecho original
> Let every Transformer layer reach states at all depths (WhiteMatter) [R]
>
> In a standard Transformer, each layer only reads the KV cache from its own depth. A shallow layer cannot use what deeper layers already computed for earlier tokens. When deep layers need to reach shallow ones, that information also has to pass through the residual stream, which has limited bandwidth. Our recent work, WhiteMatter: All-to-All Cross-Layer Connections via KV Source Mixing, lets every layer read from […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
