---
titulo: "20 regras de animação de UI para agentes"
autor: "@charles.unemployed"
rede: Instagram
data: 2026-11-30
area: design-e-produtividade
url: https://www.instagram.com/reel/DgQVS1SR235/
tags: [post, rede/instagram, area/design-e-produtividade]
---
# 20 regras de animação de UI para agentes

**@charles.unemployed** · Instagram · 2026-11-30 · [post original](https://www.instagram.com/reel/DgQVS1SR235/)

## Resumo
O post lista 20 boas práticas de animação de interface escritas para um agente de IA aplicar. Entre elas: botões em escala 0,97 no :active, entradas começando em escala 0,95 com opacidade 0, animações abaixo de 300 ms, ease-out para entradas e ease-in-out para movimento, hover só dentro de @media (hover: hover) e (pointer: fine), alvos de toque de pelo menos 44 px e will-change: transform em animações trêmulas. Também recomenda curvas customizadas, stagger de 0,07 s entre grupos, AnimatePresence com mode popLayout na troca de elementos e dígitos rolando como odômetro.

> **Atenção:** o post pede um comentário ou follow para liberar o material; aqui está só o que a legenda mostra.

## Texto original
> Which of these does your app still miss?
>
> Comment “animations” for my animation skill 🎞️
>
> All 20, written for your AI agent:
> - Buttons: scale to 0.97 on :active
> - Entrances: start at scale 0.95 with opacity 0, never at scale 0
> - Tooltips: once one is open, show the next with no delay and no animation
> - Popovers: set transform-origin to the button that opens them (Radix and Base UI give you a CSS variable for it)
> - Speed: keep UI animations under 300ms, a 180ms select feels faster than a 400ms one
> - Keyboard: no animation on anything the arrow keys move
> - Things people use all day: skip the hover animation
> - Hover flicker: move a child on hover, not the hovered element itself
> - Tap targets: at least 44px, with a ::before hit area round a smaller icon
> - Things entering or leaving: ease-out, never ease-in
> - Things moving on screen: ease-in-out
> - Touch screens: put hover effects inside @media (hover: hover) and (pointer: fine)
> - Easing: custom curves like cubic-bezier(0.645, 0.045, 0.355, 1) over CSS’s built-in ones
> - Crossfades that still feel off: add 2px of filter: blur()
> - Groups: stagger them (Motion’s stagger(0.07)) instead of animating them as one
> - Swapping one element for another: AnimatePresence mode=“popLayout”, so the new one takes its place right away
> - Things that travel: move them on an arc, not a straight line
> - And at the arc’s peak: scale up to 1.3 and grow the shadow
> - Numbers: roll the digits like an odometer instead of swapping them
> - Shaky animations: will-change: transform, so the element stays on the GPU
>
> #uianimation #motiondesign #microinteractions #frontenddev #claudecode

---
Mapa: [Design, ferramentas e produtividade](../../Mapas/design-e-produtividade.md) · [Início](../../README.md)
