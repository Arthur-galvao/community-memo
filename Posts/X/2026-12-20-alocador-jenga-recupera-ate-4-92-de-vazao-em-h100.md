---
titulo: "Alocador Jenga recupera até 4,92× de vazão em H100"
autor: "@heman10x"
rede: X
data: 2026-12-20
area: inferencia
url: https://x.com/heman10x/status/2134738045593387503
tags: [post, rede/x, area/inferencia, tema/kv-cache, tema/serving, tema/gpu, tema/compressao-de-contexto, tema/latencia]
---
# Alocador Jenga recupera até 4,92× de vazão em H100

**@heman10x** · X · 2026-12-20 · [post original](https://x.com/heman10x/status/2134738045593387503)

## Resumo
O post afirma que GPUs podem desperdiçar até 56,25% da VRAM do KV cache em modelos de janela deslizante como o Ministral 8B, e 79,6% no Llama 3.2 11B Vision, mesmo com PagedAttention ativado, porque o paginamento uniforme de 16 tokens reserva memória como se todas as camadas crescessem indefinidamente. O alocador Jenga, de dois níveis com LCM, agrupa camadas em páginas grandes e elevaria a vazão no H100 em até 4,92×.

## Trecho original
> -> Your GPU can waste up to 56.25% of its KV cache VRAM on sliding-window models like Mistral's Ministral 8B (and 79.6% on Llama 3.2 11B Vision) even with PagedAttention turned on.
> -> Uniform 16-token paging reserves memory as if every layer grows forever, even when most layers stop at a fixed window. A two-level LCM allocator (Jenga) pools both layer types into shared large pages so expired window blocks turn […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
