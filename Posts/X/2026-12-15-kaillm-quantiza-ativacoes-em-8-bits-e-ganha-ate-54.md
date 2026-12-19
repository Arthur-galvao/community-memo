---
titulo: "kaiLLM quantiza ativações em 8 bits e ganha até +54% no decode com MTP"
autor: "@bnjmn_marie"
rede: X
data: 2026-12-15
area: quantizacao-e-compressao
url: https://x.com/bnjmn_marie/status/2132736735305936908
tags: [post, rede/x, area/quantizacao-e-compressao, tema/quantizacao, tema/baixa-precisao, tema/kv-cache, tema/serving]
---
# kaiLLM quantiza ativações em 8 bits e ganha até +54% no decode com MTP

**@bnjmn_marie** · X · 2026-12-15 · [post original](https://x.com/bnjmn_marie/status/2132736735305936908)

## Resumo
O autor mede quantização de ativações em 8 bits no kaiLLM, com Qwen4 35B A3B, KV cache exato em BF16 e uma RTX PRO 6000. Com --plan balanced, o prefill ganha 24% sem MTP e 32% com MTP, usando GGUF IQ2_XXS. No decode, o ganho é pequeno sem MTP, mas chega a +54% com batch 32 e MTP, com um modelo Q3_K_S. Ele diz que não viu impacto em KLD, EAR e acurácia, e que só testou na RTX PRO 6000 até agora, num engine ainda experimental.

## Trecho original
> Activation quantization in kaiLLM: up to +54% decode speed with MTP
>
> Qwen4 35B A3B, exact BF16 KV cache, 1 × RTX PRO 6000
>
> With --plan balanced, kaiLLM quantizes activations to 8-bit on the fly.
>
> Prefill: +24% without MTP and +32% with MTP (gguf IQ2_XXS).
>
> Decode: barely changes without MTP, but +54% at batch 32 with MTP (chimachima Q3_K_S).
>
> No visible impact on KLD, EAR, and accuracy.
>
> I only measured it on the […]

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
