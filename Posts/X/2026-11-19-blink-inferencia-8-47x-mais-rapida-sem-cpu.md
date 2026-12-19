---
titulo: "Blink: inferência 8,47x mais rápida sem CPU"
autor: "@thesupermannx"
rede: X
data: 2026-11-19
area: inferencia
url: https://x.com/thesupermannx/status/2123339605311111649
veredito: não verificado
tags: [post, rede/x, area/inferencia, tema/latencia, veredito/nao-verificado, relevancia/baixa]
---
# Blink: inferência 8,47x mais rápida sem CPU

**@thesupermannx** · 2026-11-19 · [post original](https://x.com/thesupermannx/status/2123339605311111649) · ❤ 1811 · 🔖 1739

## Resumo
Post de thesupermannx sobre o Blink: uma SmartNIC recebe as requisições e as envia à memória da GPU por RDMA, com um kernel persistente cuidando de batching e agendamento, sem CPU no caminho. Diz 8,47x de ganho. Respostas questionam o custo da SmartNIC e a utilidade fora de datacenter.

## Avaliação
- **Veredito:** não verificado — Ganho de 8,47x sem paper linkado; respostas questionam custo e alcance.
- **Relevância:** baixa

## Texto original
> Nvidia has now a big problem
>
> Researchers made LLM inference 8.47x faster by removing the CPU entirely.
>
> Right now, every major AI serving stack, vLLM, TensorRT-LLM, SGLang, has a massive hidden bottleneck.
>
> Your $40,000 GPU is constantly waiting on a CPU to tell it what to do.
>
> Every incoming request, every batch, every token-level decision has to pass through the host CPU first.
>
> If that CPU gets busy with literally anything else, your AI performance collapses. Datacenters are forced to leave massive amounts of compute sitting idle just to keep the CPU from choking.
>
> So researchers built Blink.
>
> An architecture that completely removes the host CPU from the inference path.
>
> Instead of routing through the CPU, a SmartNIC catches incoming requests and beams them straight into GPU memory via RDMA.
>
> Then, a persistent kernel running inside the GPU takes over. It handles all the batching, scheduling, and KV-cache management itself.
>
> Zero CPU involvement.
>
> They tested Blink head-to-head against TensorRT-LLM, vLLM, and SGLang.
>
> And the results are wild:
>
> • Up to 8.47× faster Time to First Token (P99 TTFT)
> • Up to 3.40× faster token generation (P99 TPOT)
> • Up to 2.1× higher decode throughput
> • Up to 48.6% less energy used per token
>
> And here is the craziest part.
>
> When they introduced heavy CPU interference, existing systems degraded by up to two orders of magnitude.
>
> Blink didn't even flinch.

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
