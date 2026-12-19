---
titulo: "Como o vLLM evita que um prompt longo trave os outros com chunked prefill"
autor: "@_avichawla"
rede: X
data: 2026-12-08
area: inferencia
url: https://x.com/_avichawla/status/2130235927389954458
tags: [post, rede/x, area/inferencia, tema/serving, tema/batching, tema/kv-cache, tema/latencia]
---
# Como o vLLM evita que um prompt longo trave os outros com chunked prefill

**@_avichawla** · X · 2026-12-08 · [post original](https://x.com/_avichawla/status/2130235927389954458)

## Resumo
O autor explica as duas fases de uma requisição de LLM: o prefill, que processa o prompt em paralelo, é pesado em compute, monta o KV cache e gera o primeiro token, e o decode, que gera o resto token a token e é limitado por banda de memória. Ele mostra o problema quando uma requisição já decodificando recebe outra com prompt de 32 mil tokens: sem chunked prefill, o vLLM processa tudo de uma vez e a primeira congela. Com a técnica, o prompt é dividido em trechos, e o servidor alterna entre processar um trecho e dar chance de decode às requisições ativas.

## Trecho original
> How vLLM stops one long prompt from stalling others:
>
> (chunked prefill, clearly explained)
>
> Every LLM request has two phases.
>
> Prefill processes the complete input prompt in parallel. It is compute-heavy, builds the request’s KV cache, and produces the first output token.
>
> Decode generates the remaining response one token at a time. Each step repeatedly reads model weights and the KV cache, making it primarily […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
