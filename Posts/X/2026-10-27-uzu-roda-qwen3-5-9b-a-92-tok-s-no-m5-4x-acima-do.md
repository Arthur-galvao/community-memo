---
titulo: "uzu roda Qwen3.5 9B a 92 tok/s no M5, 4x acima do llama.cpp"
autor: "@_avichawla"
rede: X
data: 2026-10-27
area: inferencia
url: https://x.com/_avichawla/status/2115010493899502058
tags: [post, rede/x, area/inferencia, tema/decodificacao-especulativa, tema/on-device, tema/gpu, tema/modelos-pequenos]
---
# uzu roda Qwen3.5 9B a 92 tok/s no M5, 4x acima do llama.cpp

**@_avichawla** · X · 2026-10-27 · [post original](https://x.com/_avichawla/status/2115010493899502058)

## Resumo
O autor mede o Qwen3.5 9B em um MacBook Pro M5 base com três engines: llama.cpp a 22 tokens/s, MLX a 25,1 e uzu a 92,1. Ele explica que o limite do decode local vem da banda de memória, cerca de 153 GB/s no M5 divididos por 5,2 GB de pesos em 4 bits, o que dá aproximadamente 29 tokens/s por passada. O uzu fura esse teto gerando vários tokens por passada: o drafter DFlash propõe candidatos para as próximas 16 posições e o adaptador Weaver, de 56,7M de parâmetros, escolhe entre eles da esquerda para a direita.

## Trecho original
> Big win for local LLM inference!
>
> This new inference engine runs LLMs 4x faster than llama.cpp:
>
> I ran Qwen3.5 9B on a base M5 MacBook Pro with three engines:
>
> - llama.cpp: 22.0 tokens/s
> - MLX: 25.1 tokens/s
> - uzu: 92.1 tokens/s
>
> The video below shows all three runs side by side.
>
> The first two numbers don't mean llama.cpp or MLX are badly built. But both are sitting right under a hard limit of local decoding.
>
> When […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
