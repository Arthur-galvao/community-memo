---
titulo: "Ramo paralelo no último loop supera loop sequencial extra"
autor: "@VincentLi748309"
rede: X
data: 2026-12-20
area: raciocinio
url: https://x.com/VincentLi748309/status/2134661330254577811
tags: [post, rede/x, area/raciocinio, tema/raciocinio, tema/recorrencia, tema/escala, tema/avaliacao]
---
# Ramo paralelo no último loop supera loop sequencial extra

**@VincentLi748309** · X · 2026-12-20 · [post original](https://x.com/VincentLi748309/status/2134661330254577811)

## Resumo
O post resume um paper de Princeton que questiona se LLMs se beneficiam mais de pensar em paralelo do que por mais tempo: em modelos looped, a proposta bifurca o último loop em duas passagens paralelas, perturba o estado oculto de uma com um offset aprendido e combina as distribuições por um gate. Segundo o autor, a abordagem dá menor perplexidade em 11 de 12 cenários com compute equivalente.

## Trecho original
> What if LLMs benefited more from thinking in parallel than thinking for longer?
> Looped language models reuse the same transformer block multiple times per token. But adding more sequential passes yields diminishing returns.
> A new paper from Princeton proposes an alternative: branch the final loop into two parallel passes, perturb one branch’s hidden state with a learned offset, and combine their output distributions […]

---
Mapa: [Raciocínio e computação em tempo de teste](../../Mapas/raciocinio.md) · [Início](../../README.md)
