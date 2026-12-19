---
titulo: "Reescrita do OpenCode Desktop usa Rune com renderização na GPU"
autor: "@yuhasbeentaken"
rede: X
data: 2026-12-17
area: agentes
url: https://x.com/yuhasbeentaken/status/2133551384918171839
tags: [post, rede/x, area/agentes, tema/agentes, tema/harness, tema/ferramentas, tema/codigo]
---
# Reescrita do OpenCode Desktop usa Rune com renderização na GPU

**@yuhasbeentaken** · X · 2026-12-17 · [post original](https://x.com/yuhasbeentaken/status/2133551384918171839)

## Resumo
O autor destaca que o novo cliente desktop do OpenCode não usa mais Electron, DOM nem Chromium na inicialização, e renderiza a própria interface na GPU com Rune. Ele relata que a mesma interface em Rust roda em macOS, Windows, Linux e no navegador, e que o repositório standalone do OpenCode Rune foi arquivado e integrado ao projeto principal.

## Trecho original
> OpenCode Desktop has been rewritten from scratch in Rust.
>
> now i just need my birth certificate rewritten in Rust too 😭
>
> a few things worth highlighting:
>
> 1. goodbye Electron, DOM and Chromium at startup.
>
> the new desktop client renders its own UI directly on the GPU using Rune.
>
> 2. the same Rust-based UI runs across macOS, Windows, Linux and the browser.
>
> 3. the standalone OpenCode Rune repository has already been […]

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
