---
titulo: "11 quantizações GGUF do Qwen3.8 Flash Next: acurácia perde pouco, tokens de saída crescem"
autor: "@bnjmn_marie"
rede: X
data: 2026-10-01
area: quantizacao-e-compressao
url: https://x.com/bnjmn_marie/status/2105481856812740726
tags: [post, rede/x, area/quantizacao-e-compressao, tema/quantizacao, tema/avaliacao, tema/benchmark]
---
# 11 quantizações GGUF do Qwen3.8 Flash Next: acurácia perde pouco, tokens de saída crescem

**@bnjmn_marie** · X · 2026-10-01 · [post original](https://x.com/bnjmn_marie/status/2105481856812740726)

## Resumo
O autor testou 11 quantizações GGUF padrão do Qwen3.8 Flash Next, de Q4 a Q1, em evals de turno único e não agênticas. Todas mantiveram mais de 95% da acurácia do BF16, inclusive os modelos IQ1, segundo ele. A eficiência de tokens piorou bem mais: os modelos quantizados geraram de 14% a 157% mais tokens de saída no mesmo trabalho. Ele conclui que a acurácia dá pouco sinal de degradação nesses evals, enquanto a eficiência de tokens mostra melhor o efeito da quantização, e diz que está rodando evals de trajetórias agênticas longas para publicar depois.

## Trecho original
> I tested 11 standard GGUF quantizations of Qwen3.8 Flash Next, from Q4 to Q1.
>
> On these single-turn, non-agentic evals, every standard GGUF I tested retained >95% of BF16 accuracy. Even the IQ1 models held up surprisingly well.
>
> Token efficiency degraded much more clearly. The quantized models generated 14% to 157% more output tokens than BF16 on the same workload.
>
> So for these non-agentic evals, accuracy alone […]

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
