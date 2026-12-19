---
titulo: "Elie Bakouch disseca arquitetura do Mistral 5: atenção híbrida e MoE"
autor: "@eliebakouch"
rede: X
data: 2026-12-17
area: arquiteturas
url: https://x.com/eliebakouch/status/2133711562158317880
tags: [post, rede/x, area/arquiteturas, tema/atencao, tema/hibrido, tema/moe, tema/kv-cache, tema/pesos-abertos]
---
# Elie Bakouch disseca arquitetura do Mistral 5: atenção híbrida e MoE

**@eliebakouch** · X · 2026-12-17 · [post original](https://x.com/eliebakouch/status/2133711562158317880)

## Resumo
Elie Bakouch faz uma análise técnica da arquitetura do Mistral 5. Destaca atenção linear híbrida GDP com atenção esparsa completa e NoPE em todas as camadas, camadas globais com MQA esparsa de 1 cabeça KV e indexador FP8, além de três fluxos residuais paralelos em FP32 com pesos estáticos de leitura, escrita e esquecimento. Diz que a atenção linear usa gated deltaproduct com três atualizações sequenciais por token.

## Trecho original
> mistral 5 is very interesting and novel architecture wise, let's do a deep dive into the architecture and the weights 👁️
>
> big change from mistral large 4: hybrid linear attention (GDP) + sparse full attention, and NoPE everywhere. global layers are sparse MQA with 1 KV head and an FP8 DSA indexer, so the KV cache is much smaller than ML4
>
> they also make the residual bigger with 3 parallel streams (in fp32!) with […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
