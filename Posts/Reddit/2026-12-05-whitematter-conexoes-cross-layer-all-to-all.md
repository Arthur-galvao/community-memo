---
titulo: "WhiteMatter: conexões cross-layer all-to-all misturando a fonte do KV"
autor: "u/Cy74"
rede: Reddit
data: 2026-12-05
area: arquiteturas
url: https://www.reddit.com/r/LanguageTechnology/comments/1ydhgid/let_every_transformer_layer_reach_states_at_all/
tags: [post, rede/reddit, area/arquiteturas, tema/atencao, tema/kv-cache, tema/contexto-longo]
---
# WhiteMatter: conexões cross-layer all-to-all misturando a fonte do KV

**u/Cy74** · Reddit r/LanguageTechnology · 2026-12-05 · [post original](https://www.reddit.com/r/LanguageTechnology/comments/1ydhgid/let_every_transformer_layer_reach_states_at_all/)

## Resumo
O autor descreve o WhiteMatter, que permite que cada camada do Transformer leia estados de todas as profundidades, em vez de só do próprio KV cache. Cada camada aprende chaves e valores como mistura dos estados de todas as camadas, e o KV pode ser compartilhado entre camadas leitoras para reduzir o cache. Ele relata que o modelo iguala um Transformer padrão com 50% mais camadas e ainda supera os equivalentes com metade ou menos do KV cache. Como as camadas rasas passam a depender das profundas de tokens anteriores, a solução é uma iteração cíclica em quatro passes paralelos.

## Trecho original
> Let every Transformer layer reach states at all depths (Paper + Video explainer)
>
> In a standard Transformer, each layer only reads the KV cache from its own depth. A shallow layer cannot use what deeper layers already computed for earlier tokens. When deep layers need to reach shallow ones, that information also has to pass through the residual stream, which has limited bandwidth. Our recent work, WhiteMatter: All-to-All Cross-Layer Connections via KV Source Mixing, lets every layer read from […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
