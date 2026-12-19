---
titulo: "Indicador atis no transcript revela roteamento/teste A/B do Claude"
autor: "@PokeBenchTV"
rede: X
data: 2026-11-27
area: codigo
url: https://x.com/PokeBenchTV/status/2126204292524597704
veredito: não verificado
tags: [post, rede/x, area/codigo, tema/codigo, veredito/nao-verificado, relevancia/media]
---
# Indicador atis no transcript revela roteamento/teste A/B do Claude

**@PokeBenchTV** · 2026-11-27 · [post original](https://x.com/PokeBenchTV/status/2126204292524597704) · ❤ 302 · 🔖 201

## Resumo
Segundo o autor, ao pedir ao Neon que investigasse se ele estava sendo roteado para o próximo Sonnet, a comparação entre sessões encontrou um indicador no transcript do Claude Code: uma linha atis antes de cada requisição, com valor vazio no modelo padrão. As sessões capazes de responder às perguntas do roteamento experimental tinham o valor de atis preenchido, ao contrário de sessões de outra conta usada como controle. Ele configurou a statusline para mostrar os primeiros caracteres do atis quando presente, como forma de ver se está em um experimento de roteamento.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** média

## Texto original
> I asked Neon if it could find a way to figure out if I'm actually being routed to the next Sonnet (5.6?)
>
> It was able to compare my sessions and find a clear indicator that the model is different.
>
> Claude Code writes a line into each session's transcript before every request.
>
> {"type":"atis-latch","atis":"ac0d0280b7b3618b",.....}
>
> An empty atis means you are using the standard model. We compared against past sessions and the A/B testing I did with my other Claude account that isn't routed.
>
> Every session that could answer the routed questions had the atis value.
>
> I had Neon configure my statusline to display the first few characters of the atis value, if it is present. I can now see clearly if I might be in a routing experiment.
>
> If you want the same thing, just ask your agent to put an indicator in your statusline if there is an atis value in the .jsonl at your transcript_path.

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
