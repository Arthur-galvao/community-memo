---
titulo: "Manter últimos 128 tokens em BF16 reduz perda do KV em 2 bits"
autor: "@KurodaTech"
rede: X
data: 2026-12-20
area: inferencia
url: https://x.com/KurodaTech/status/2134842542604632548
tags: [post, rede/x, area/inferencia, tema/kv-cache, tema/quantizacao, tema/baixa-precisao, tema/avaliacao, tema/matematica]
---
# Manter últimos 128 tokens em BF16 reduz perda do KV em 2 bits

**@KurodaTech** · X · 2026-12-20 · [post original](https://x.com/KurodaTech/status/2134842542604632548)

## Resumo
O post relata um experimento com VecInfer em 250 problemas do GSM8K: comprimir o KV cache antigo para 2 bits mantendo os últimos 128 tokens em precisão cheia teria dado 90% de acerto, contra 92,4% com cache BF16 sem compressão e 78,8% com tudo em 2 bits. Segundo o autor, isso equivale a 225 acertos contra 197, apenas 6 a menos que o modelo original.

## Trecho original
> Qwen3-8B got 28 more math problems Right just by keeping its last 128 tokens at Higher precision 👀
> A developer experimenting with VecInfer found an interesting way to reduce the memory requirements of AI models while preserving most of their accuracy.
> The idea was to compress older information in the KV cache to just 2 bits while keeping the most recent 128 tokens at full precision.
> Results from a simulation on 250 […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
