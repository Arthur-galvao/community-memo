---
titulo: "Usando o próprio modelo como drafter com LoRA"
autor: "@PavloMolchanov"
rede: X
data: 2026-12-15
area: inferencia
url: https://x.com/PavloMolchanov/status/2132752845724320214
tags: [post, rede/x, area/inferencia, tema/decodificacao-especulativa, tema/kv-cache, tema/lora, tema/latencia]
---
# Usando o próprio modelo como drafter com LoRA

**@PavloMolchanov** · X · 2026-12-15 · [post original](https://x.com/PavloMolchanov/status/2132752845724320214)

## Resumo
O autor explica que, em batch pequeno, a decodificação está limitada pela memória, e uma passada por um bloco de tokens custa quase o mesmo que por um token. Ele diz que decodificação especulativa aproveita isso, mas precisa de um drafter como MTP, Eagle, DFlash ou DSpark, com pesos e KV cache extras e menor aceitação em prompts longos. Sua proposta é que o melhor drafter para um modelo é ele mesmo: em maio mostraram isso com o Nemotron-Labs-Diffusion, e agora basta um LoRA sobre um modelo congelado, o que ele considera fácil de escalar.

## Trecho original
> 1/ Why this matters ⁉️
>
> 💾 At small batch sizes decoding is memory-bound. A forward pass over a block of tokens costs about the same as over one token.
>
> ⚡ Speculative decoding uses this, but needs a drafter - MTP, Eagle, DFlash, DSpark. Extra weights, extra KV cache, lower acceptance on long prompts. Those are not free.
>
> 💡 The best drafter for a model is the model itself. In May we showed it with a model pretrained […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
