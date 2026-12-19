---
titulo: "LoopMax: speculative decoding em looped transformer com 9.9× de speedup"
autor: "@LWihow"
rede: X
data: 2026-12-08
area: inferencia
url: https://x.com/LWihow/status/2130321386958925843
veredito: não verificado
tags: [post, rede/x, area/inferencia, tema/latencia, veredito/nao-verificado, relevancia/alta]
---
# LoopMax: speculative decoding em looped transformer com 9.9× de speedup

**@LWihow** · 2026-12-08 · [post original](https://x.com/LWihow/status/2130321386958925843) · ❤ 298 · 🔖 355

## Resumo
Segundo os autores, o LoopMax é um framework de speculative decoding para looped transformers que entrega 9.9× de speedup sobre a decodificação autorregressiva, sem perda. O target faz draft para si mesmo: um passe raso do próprio backbone propõe um bloco inteiro de tokens lendo o KV cache do loop final, o que eleva o acceptance length em 16–30% sobre usar a memória do primeiro loop. A verificação também é especulativa nos loops iniciais e adiciona 9–40% de speedup sobre verificar cada bloco em profundidade total. Segundo o post, paper, código e modelos já estão disponíveis.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** alta

## Texto original
> 🚀 Excited to introduce our latest work, LoopMax! LoopMax is a speculative decoding framework for looped transformers that unlocks aggressive yet lossless acceleration, delivering a 9.9× speedup over autoregressive decoding.
>
> At its core, the target drafts for itself. A shallow pass of its own backbone proposes an entire block of tokens while reading the final-loop KV cache, combining shallow parallel prediction with deeply processed prefix context. Final-loop memory alone lifts acceptance length by 16–30% over first-loop memory.
>
> Verification is speculative too. The target’s early loops check each block and extend the draft when enough of its leading tokens match, so a single full-depth pass verifies several blocks at once. This brings a further 9–40% speedup over verifying every block at full depth.
>
> Our paper, code, and models are all available now!
>
> Paper: https://huggingface.co/papers/2612.11533
> Code: https://github.com/haiquanlu/LoopMax
> Models: https://huggingface.co/collections/haiquanlu/loopmax
> Project page: https://haiquanlu.github.io/LoopMax/

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
