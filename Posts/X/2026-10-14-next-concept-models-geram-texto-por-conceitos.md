---
titulo: "Next-Concept Models geram texto por conceitos hierárquicos mais rápido que difusão"
autor: "@Azaliamirh"
rede: X
data: 2026-10-14
area: arquiteturas
url: https://x.com/Azaliamirh/status/2110461349818155247
tags: [post, rede/x, area/arquiteturas, tema/difusao, tema/tokenizacao, tema/latencia]
---
# Next-Concept Models geram texto por conceitos hierárquicos mais rápido que difusão

**@Azaliamirh** · X · 2026-10-14 · [post original](https://x.com/Azaliamirh/status/2110461349818155247)

## Resumo
O autor apresenta os Next-Concept Models (NCMs), um paradigma de geração de texto que aprende representações comprimidas do texto em conceitos do mais grosso ao mais fino, uma vez, como um tokenizer. Na inferência, um Transformer prevê cada nível da hierarquia em sequência, mas gera os códigos de cada nível em paralelo. Comparado a modelos de difusão fortes, ele relata geração até 31 vezes mais rápida em sumarização e tradução, 10 a 21 vezes mais rápida em TinyStories, LM1B e OpenWebText com 3 a 5 vezes menos dados de treino, e melhor desempenho em tarefas como Sudoku com menos passos de amostragem.

## Trecho original
> Introducing Next-Concept Models (NCMs), a new paradigm for language generation that is significantly faster and more data efficient than diffusion models.
>
> How it works:
> 1) First we learn a series of compressed representations of text from coarse to fine-grained, aka ‘concepts’. This step is done once, similar to training a tokenizer.
>
> 2) At inference, we generate text going from a coarse to fine hierarchy via these […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
