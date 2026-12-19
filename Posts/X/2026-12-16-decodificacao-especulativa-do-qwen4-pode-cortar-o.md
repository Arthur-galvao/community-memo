---
titulo: "Decodificação especulativa do Qwen4 pode cortar o desempenho em duas RTX 3060"
autor: "@Oluwaphilemon1"
rede: X
data: 2026-12-16
area: inferencia
url: https://x.com/Oluwaphilemon1/status/2133022019209879720
tags: [post, rede/x, area/inferencia, tema/decodificacao-especulativa, tema/gpu, tema/latencia]
---
# Decodificação especulativa do Qwen4 pode cortar o desempenho em duas RTX 3060

**@Oluwaphilemon1** · X · 2026-12-16 · [post original](https://x.com/Oluwaphilemon1/status/2133022019209879720)

## Resumo
O autor relata que um teste com o Qwen4-35B-A3B em duas RTX 3060 mostrou que ligar decodificação especulativa pode deixar a inferência bem mais lenta. Segundo um desenvolvedor do llama.cpp, foram 9,90 tokens/s sem MTP, 4,98 com MTP rodando na CPU, uma queda de cerca de 50%, e 14,06 após otimizar a alocação na GPU. Ele explica que o problema não é necessariamente a decodificação especulativa, mas onde a computação extra acontece e como ela compete com o resto do modelo.

## Trecho original
> Qwen4 Speculative Decoding Can Cut Performance in Half on Dual RTX 3060s
>
> Speculative decoding is designed to make LLM inference faster by allowing a smaller draft model to predict upcoming tokens before the main model verifies them.
>
> But a recent test involving Qwen4-35B-A3B on two RTX 3060 GPUs shows how enabling an acceleration feature can actually make inference significantly slower.
>
> A llama.cpp developer […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
