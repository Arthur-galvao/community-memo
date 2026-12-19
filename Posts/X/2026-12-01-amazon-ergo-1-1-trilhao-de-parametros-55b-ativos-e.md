---
titulo: "Amazon Ergo: 1,1 trilhão de parâmetros, 55B ativos e contexto de 1M"
autor: "@BoWang87"
rede: X
data: 2026-12-01
area: arquiteturas
url: https://x.com/BoWang87/status/2127837713722380605
tags: [post, rede/x, area/arquiteturas, tema/moe, tema/escala, tema/serving, tema/pesos-abertos]
---
# Amazon Ergo: 1,1 trilhão de parâmetros, 55B ativos e contexto de 1M

**@BoWang87** · X · 2026-12-01 · [post original](https://x.com/BoWang87/status/2127837713722380605)

## Resumo
O post descreve o Ergo, modelo da Amazon com pesos abertos, 1,1 trilhão de parâmetros e 55 bilhões ativados por token em MoE, com contexto de 1M tokens e até 128 mil tokens por resposta. A Amazon relata mais de 400 tokens de saída por segundo no Trainium3, com modo Turbo chegando a 2.200 tok/s em preview limitado e sem preço anunciado. No Bedrock, ele custaria US$ 1 por milhão de tokens de entrada e US$ 3 por milhão de saída; há self-hosting em SGLang e vLLM, com pesos de 626 GB em MXFP4 a 2,22 TB em BF16, sob a licença própria Ergo Open-Weights.

## Trecho original
> Amazon just released Ergo, a 1.1-trillion-parameter open-weights model that activates only 55 billion parameters per token. Its mixture-of-experts architecture supports a 1-million-token context window and can generate up to 128,000 tokens in a single response.
>
> The number that caught my eye was throughput. Amazon reports over 400 output tokens per second on Trainium3. It says Turbo mode can reach 2,200 tokens per […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
