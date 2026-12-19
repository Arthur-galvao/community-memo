---
titulo: "FFmpeg 9 testado: WebP animado, AV1 e whisper"
autor: "@pedrorick.ia"
rede: Instagram
data: 2026-11-11
area: multimodal-e-mundo
url: https://www.instagram.com/reel/DfnEz-yAuM-/
tags: [post, rede/instagram, area/multimodal-e-mundo, tema/video]
---
# FFmpeg 9 testado: WebP animado, AV1 e whisper

**@pedrorick.ia** · Instagram · 2026-11-11 · [post original](https://www.instagram.com/reel/DfnEz-yAuM-/)

## Resumo
O autor diz que testou o FFmpeg 9 na própria máquina e lista as mudanças que importam para quem edita vídeo com o Claude Code. Entre elas: entrada de WebP animado em vídeo, AV1 na NVIDIA com B-frames em hierarquia (no teste dele, metade do tempo, arquivo 39% menor e VMAF 95,9 contra 97,0), o drawvg para desenhar gráficos animados a partir de um arquivo de texto e o whisper para transcrever e gerar legendas dentro do FFmpeg. Ele alerta que -vsync e -filter_complex_script saíram, e que agora se usa -fps_mode e -/filter_complex. Segundo o post, o Remotion usa um FFmpeg próprio e o HyperFrames já está pronto para a versão 9.

## Texto original
> Saiu o FFmpeg 9 e eu testei tudo na minha máquina 🎬
>
> Se você edita vídeo com o Claude Code, o FFmpeg já trabalha para você por baixo de tudo. O que mudou:
>
> 1️⃣ WebP animado: figurinha, sticker e GIF de site agora entram direto no vídeo, com um comando só.
> 2️⃣ AV1 na placa NVIDIA: modo novo de B-frames em hierarquia. No meu teste: metade do tempo, arquivo 39% menor e qualidade praticamente igual (VMAF 95,9 × 97,0).
> 3️⃣ drawvg (desde a 8.1): gráficos animados desenhados direto no vídeo, a partir de um arquivo de texto.
> 4️⃣ whisper (desde a 8.0): transcreve o áudio e gera a legenda dentro do próprio FFmpeg.
>
> ⚠️ Cuidado: -vsync e -filter_complex_script saíram. Use -fps_mode e -/filter_complex. O Claude achou 6 scripts meus com isso e corrigiu todos.
>
> Remotion usa um FFmpeg próprio, então nada muda. HyperFrames já está pronto para a 9.
>
> Salva para não perder e segue para a próxima atualização 👇

---
Mapa: [Multimodal, voz, vídeo e modelos de mundo](../../Mapas/multimodal-e-mundo.md) · [Início](../../README.md)
