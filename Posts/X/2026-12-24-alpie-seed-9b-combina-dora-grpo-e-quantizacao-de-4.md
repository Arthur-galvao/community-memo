---
titulo: "Alpie Seed 9B combina DoRA, GRPO e quantização de 4 bits"
autor: "@169Pi_ai"
rede: X
data: 2026-12-24
area: quantizacao-e-compressao
url: https://x.com/169Pi_ai/status/2135664933966864563
tags: [post, rede/x, area/quantizacao-e-compressao, tema/quantizacao, tema/baixa-precisao, tema/lora, tema/grpo, tema/modelos-pequenos]
---
# Alpie Seed 9B combina DoRA, GRPO e quantização de 4 bits

**@169Pi_ai** · X · 2026-12-24 · [post original](https://x.com/169Pi_ai/status/2135664933966864563)

## Resumo
O post lança o Alpie Seed 9B, obtido do Qwen3.5-9B com DoRA e GRPO e depois quantizado: de 18,8 GB para 5,6 GB mantendo o mesmo próximo token em 94% das vezes, com build menor de 3 GB. O autor relata AIME 2026 de 69,4 para 83,3, HallusionBench de 69,3 para 79,9 e LiveCodeBench v6 de 65,6 para 73,0, alertando que os scores são do modelo 16-bit completo.

## Trecho original
> 18.8 GB down to 5.6 GB. It still picks the same next token 94% of the time.
> That's Alpie Seed 9B after 4-bit quantization. Our smallest build goes down to 3 GB.
> First we made it better. We started with Qwen3.5-9B, fine-tuned it with DoRA, then trained it further with GRPO. Same 9B size:
> - AIME 2026: 69.4 → 83.3
> - HallusionBench: 69.3 → 79.9
> - LiveCodeBench v6: 65.6 → 73.0
> Then we made it smaller. There are four […]

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
