---
titulo: "DFlash com Weaver corta a geração do Qwen3.5 9B de 42s para 11s no M5"
autor: "@_avichawla"
rede: X
data: 2026-12-02
area: inferencia
url: https://x.com/_avichawla/status/2128041351455670658
tags: [post, rede/x, area/inferencia, tema/decodificacao-especulativa, tema/on-device, tema/modelos-pequenos]
---
# DFlash com Weaver corta a geração do Qwen3.5 9B de 42s para 11s no M5

**@_avichawla** · X · 2026-12-02 · [post original](https://x.com/_avichawla/status/2128041351455670658)

## Resumo
O autor repete a medição no MacBook Pro M5 com Qwen3.5 9B e o mesmo prompt: 42 s sem decodificação especulativa, 30 s com a especulação comum e 11 s com DFlash mais Weaver. Ele explica que drafters atuais ainda adivinham um token por vez e por isso ficam em cerca de 1,5 a 2x de ganho real, enquanto o DFlash adivinha todas as posições em paralelo. O problema é que cada palpite ignora o anterior e um erro cedo descarta tudo o que vem depois; o Weaver, um adaptador de uma camada Transformer implementado no uzu, escolhe os candidatos da esquerda para a direita.

## Trecho original
> Massive breakthrough for local LLM inference!
>
> A new inference engine runs LLMs 4x faster than llama.cpp:
>
> I ran Qwen3.5 9B on my M5 MacBook Pro with the same prompt, three ways:
>
> - No speculative decoding: done in 42s
> - Regular speculative decoding: done in 30s
> - DFlash + Weaver: done in 11s
>
> The video below shows the live comparison side by side.
>
> Here's why it works:
>
> Standard speculative decoding lets a cheap […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
