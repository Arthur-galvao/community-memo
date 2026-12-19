---
titulo: "Explicação: por que LLMs alucinam, com um caso do Claude atribuindo paper errado"
autor: "@bamitav"
rede: X
data: 2026-12-12
area: seguranca-e-honestidade
url: https://x.com/bamitav/status/2131764597132779528
tags: [post, rede/x, area/seguranca-e-honestidade, tema/alucinacao, tema/interpretabilidade, tema/seguranca]
---
# Explicação: por que LLMs alucinam, com um caso do Claude atribuindo paper errado

**@bamitav** · X · 2026-12-12 · [post original](https://x.com/bamitav/status/2131764597132779528)

## Resumo
O autor pergunta por que modelos dão respostas erradas com confiança e cita um experimento da Anthropic em que Claude, pedido a nomear um paper de Andrej Karpathy, achou um paper real de ImageNet e o atribuiu a ele. Ele descreve o fluxo de geração: tokenizar, converter em representações numéricas, processar pelas camadas Transformer, calcular probabilidades e escolher o próximo token, repetindo. O problema, segundo ele, é que essas previsões dependem de padrões aprendidos e não de fatos verificados, e a geração padrão não inclui uma checagem independente.

## Trecho original
> Why do AI models confidently give wrong answers or hallucinate?
>
> In an Anthropic experiment, Claude was asked to name a research paper written by Andrej Karpathy. It identified a real ImageNet paper but incorrectly attributed it to him.
>
> Here's how LLMs generate responses:
>
> - Break the input into tokens.
> - Convert tokens into numerical representations.
> - Process context through transformer layers.
> - Calculate […]

---
Mapa: [Segurança, alucinação e honestidade](../../Mapas/seguranca-e-honestidade.md) · [Início](../../README.md)
