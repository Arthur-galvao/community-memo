---
titulo: "Regras de design em prompt para agentes de IA"
autor: "@charles.unemployed"
rede: Instagram
data: 2026-11-29
area: design-e-produtividade
url: https://www.instagram.com/reel/DgVSDHlSaX2/
tags: [post, rede/instagram, area/design-e-produtividade]
---
# Regras de design em prompt para agentes de IA

**@charles.unemployed** · Instagram · 2026-11-29 · [post original](https://www.instagram.com/reel/DgVSDHlSaX2/)

## Resumo
O post traz uma lista de regras de design para colar no prompt de um agente de IA que monta interfaces. Entre elas: o raio interno de um canto arredondado deve ser o externo menos o padding, bordas devem usar cor com alfa em vez de hex sólido, e paletas em OKLCH em vez de HSL fazem a mesma leveza parecer a mesma. Também recomenda gradientes escritos com "in oklch", ícones com espessura de traço casando com o peso do texto ao lado, 100dvh no lugar de 100vh e mix-blend-mode: multiply para fotos de produto em fundo branco.

## Texto original
> Copy this straight into your AI agent’s prompt:
>
> Use these design rules every time you build UI:
> - Rounded corners inside rounded corners: inner radius = outer radius minus the padding
> - Borders: swap solid hex for alpha colours ex: rgb(0 0 0 / 0.12) so they blend into whatever’s behind them
> - Colour palettes: use OKLCH, not HSL, so the same lightness value actually looks the same
> - Gradients: write “in oklch” ex: linear-gradient(90deg in oklch, blue, orange) so the middle doesn’t turn grey
> - Icons: their stroke width should match the weight of the label beside them
> - Carousels: fade both edges w/ mask: linear-gradient(90deg, transparent, black 15% 85%, transparent)
> - Swapping icons: blur the old one while it fades (filter: blur(4px))
> - Dark mode: lighter surfaces = more depth, since shadows are basically invisible
> - Full-screen sections: 100dvh instead of 100vh, which breaks on Safari
> - Product photos on white: mix-blend-mode: multiply and the white background disappears
>
> #csstips #oklch #interfacedesign #aiagents

---
Mapa: [Design, ferramentas e produtividade](../../Mapas/design-e-produtividade.md) · [Início](../../README.md)
