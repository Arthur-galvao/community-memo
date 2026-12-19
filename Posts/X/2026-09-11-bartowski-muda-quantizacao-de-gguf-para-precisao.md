---
titulo: "Bartowski muda quantização de GGUF para precisão por tensor medida"
autor: "@TeksEdge"
rede: X
data: 2026-09-11
area: quantizacao-e-compressao
url: https://x.com/TeksEdge/status/2098448116198633642
tags: [post, rede/x, area/quantizacao-e-compressao, tema/quantizacao, tema/baixa-precisao, tema/pesos]
---
# Bartowski muda quantização de GGUF para precisão por tensor medida

**@TeksEdge** · X · 2026-09-11 · [post original](https://x.com/TeksEdge/status/2098448116198633642)

## Resumo
O post diz que Bartowski está mudando a quantização dos seus GGUFs para escolher a precisão tensor por tensor, medindo qual parte do modelo quebra primeiro quando os bits diminuem, em vez de usar heurísticas genéricas. Ele teria gasto cerca de 96 horas gerando e avaliando mais de 1.000 quantizações. No Qwen3.5, token_embd seria cerca de 8 vezes mais sensível que o pior tensor individual no 0.8B e 16 vezes no 4B; attn_v, attn_output, ffn_up e ssm_out também pediriam mais precisão, enquanto ffn_gate não compensaria bits extras. A ideia é manter o tamanho geral parecido gastando bits onde o erro dói.

## Trecho original
> 📰 Bartowski is changing how his GGUFs are quantized, tensor by tensor.
>
> 💡 Is this a new challenger to Unsloth’s Dynamic quants?
>
> His idea is simple ... not every part of an LLM deserves the same number of bits.
>
> 🎯He spent ~96 hours generating and evaluating 1,000+ quantizations to measure which individual tensors actually break first as precision is reduced.
>
> And the differences are HUGE.
>
> For Qwen3.5 ...
> 🧠 […]

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
