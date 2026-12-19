---
titulo: "Animação 100% código com Fable 5.2 em Blender"
autor: "@DanielZambrini"
rede: X
data: 2026-11-22
area: codigo
url: https://x.com/DanielZambrini/status/2124583559256313944
veredito: não verificado
tags: [post, rede/x, area/codigo, tema/codigo, veredito/nao-verificado, relevancia/baixa]
---
# Animação 100% código com Fable 5.2 em Blender

**@DanielZambrini** · 2026-11-22 · [post original](https://x.com/DanielZambrini/status/2124583559256313944) · ❤ 1848 · 🔖 1657

## Resumo
Post de DanielZambrini mostra uma animação fotorrealista de 720 frames feita só por código (Python + Blender Cycles, NumPy, ffmpeg), sem assets baixados, com o modelo corrigindo bugs nos próprios frames. Diz ~2,5 horas de render em GPU Mac. A demo é o conteúdo; não há repo.

## Avaliação
- **Veredito:** não verificado — Demo em vídeo sem repo; o tempo e o método não foram reproduzidos.
- **Relevância:** baixa

## Texto original
> I believe I cracked something with Fable 5.2
>
> This is another 100% code, photorealistic animation, with 0 pre generated assets.
>
> "The world in the eyes of a hummingbird"
>
> How it achieved it:
>
> 100% code, no gen-video: Written in Python using headless Blender (Cycles path tracing), NumPy, and ffmpeg—no downloaded textures, models, or sound clips.
>
> Procedural world: One math heightmap builds the valley, lake, and mountains, filled with ~300k plants, 47k trees, a 9k-dewdrop spider web, and a bee with 24k fur strands.
>
> Bird-accurate POV & audio: NumPy computes the flight wobble, banking, and darting head turns—and synthesizes the sound from the exact same data (wing pitch follows effort, bee buzz tracks its 3D position).
>
> Self-debugged & local: The model rendered test frames to inspect and fix its own visual bugs, then path-traced all 720 frames (1080p, 24fps) on a Mac GPU in ~2.5 hours.

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
