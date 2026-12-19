---
titulo: "Motor Zig + CUDA: 370 tok/s na 5090"
autor: "@tensorfish"
rede: X
data: 2026-11-23
area: inferencia
url: https://x.com/tensorfish/status/2124975715141689818
veredito: não verificado
tags: [post, rede/x, area/inferencia, tema/codigo, tema/latencia, tema/on-device, veredito/nao-verificado, relevancia/media]
---
# Motor Zig + CUDA: 370 tok/s na 5090

**@tensorfish** · 2026-11-23 · [post original](https://x.com/tensorfish/status/2124975715141689818) · ❤ 2834 · 🔖 2624

## Resumo
Post de tensorfish afirma que o Gemini 4 Neon, guiado pela skill de otimização do 0xSero, gerou um motor de inferência em Zig + CUDA sm_120a: 370–440 tok/s em uso single-user (4x llama.cpp) e contexto de 1M em 22,7 GB de VRAM. Não há repositório nem config de benchmark no texto.

## Avaliação
- **Veredito:** não verificado — Números de hardware de 5090 sem repo, config de sampling ou benchmark público.
- **Relevância:** média
- **Próximo passo:** Procurar o repositório do motor e, se existir, reproduzir o benchmark com a mesma config antes de citar os números.

## Texto original
> > point Gemini 4 Neon at @0xSero's inference optimization skill
> > point it at my RTX 5090
> > leave it alone
> > come back to a zero-dependency Zig + sm_120a CUDA inference engine
> > 370–440 tok/s single-user (4× llama.cpp)
> > 1M context in 22.7 GB VRAM, zero spill
>
> we are past the era of generic inference engines. hardware-specific silicon-maxxing is free now

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
