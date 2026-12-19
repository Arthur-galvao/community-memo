---
titulo: "Ocak: motor em Rust com Vulkan roda Qwen4-35B 2x mais rápido que llama.cpp"
autor: "@crazyMLguy"
rede: X
data: 2026-12-18
area: inferencia
url: https://x.com/crazyMLguy/status/2133787084867748335
tags: [post, rede/x, area/inferencia, tema/gpu, tema/kernel, tema/on-device, tema/pesos-abertos]
---
# Ocak: motor em Rust com Vulkan roda Qwen4-35B 2x mais rápido que llama.cpp

**@crazyMLguy** · X · 2026-12-18 · [post original](https://x.com/crazyMLguy/status/2133787084867748335)

## Resumo
O autor afirma que o Ocak, motor de inferência escrito em Rust com shaders Vulkan próprios, roda o Qwen4-35B mais de 2x mais rápido que o llama.cpp Vulkan na mesma quantização. Em uma Radeon RX 6700 XT de 12GB, o Ocak atingiria 76 tok/s contra 36 tok/s, sem decodificação especulativa.

## Trecho original
> A Rust-based AI inference engine is running Qwen4-35B over 2x faster than llama.cpp Vulkan.
>
> Ocak uses custom Vulkan shaders to accelerate local LLM inference.
>
> AMD RX 6700 XT (12GB VRAM):
> - Ocak: 76 tokens/s
> - llama.cpp: 36 tokens/s
>
> Same model, same quantization, and no speculative decoding.
>
> https://t.co/ZiAhByH5T5

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
