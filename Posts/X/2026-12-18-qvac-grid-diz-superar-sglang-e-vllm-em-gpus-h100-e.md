---
titulo: "QVAC Grid diz superar SGLang e vLLM em GPUs H100 e B300"
autor: "@qvac"
rede: X
data: 2026-12-18
area: inferencia
url: https://x.com/qvac/status/2133925533658513765
tags: [post, rede/x, area/inferencia, tema/serving, tema/gpu, tema/kv-cache, tema/latencia]
---
# QVAC Grid diz superar SGLang e vLLM em GPUs H100 e B300

**@qvac** · X · 2026-12-18 · [post original](https://x.com/qvac/status/2133925533658513765)

## Resumo
A QVAC informa que testou o Grid contra vLLM e SGLang em GPUs NVIDIA H100 e B300, com prompts de 16K tokens e respostas de 1.024 tokens. Em 8xB300, o Grid teria alcançado 509 tok/s em fluxo único e 14.672 tok/s de geração agregada com 64 usuários simultâneos.

## Trecho original
> We tested Grid, vLLM and SGLang on NVIDIA H100 and B300 GPUs. Our benchmarks cover DeepSeek V4.1 Flash (1214), GLM-5.3, GLM-5.3-Flash and Qwen3.8-Flash-Next.
>
> Each user sends a 16K-token prompt and receives a 1,024-token response.
>
> On 8xB300s, Grid generates 509 tok/s on a single stream. That's 2.6× the decode speed of SGLang and 1.9× that of vLLM.
>
> With 64 concurrent users, Grid's aggregate throughput reaches […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
