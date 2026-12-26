---
titulo: "Sondas causais revelam dois mecanismos por trás do mesmo ganho"
autor: "@gurtej__gill_"
rede: X
data: 2026-12-20
area: interpretabilidade
url: https://x.com/gurtej__gill_/status/2134542954932969657
tags: [post, rede/x, area/interpretabilidade, tema/edicao-de-conhecimento, tema/interpretabilidade, tema/probing, tema/pesos, tema/raciocinio]
---
# Sondas causais revelam dois mecanismos por trás do mesmo ganho

**@gurtej__gill_** · X · 2026-12-20 · [post original](https://x.com/gurtej__gill_/status/2134542954932969657)

## Resumo
O post comenta paper de edição de pesos e interpretabilidade no Qwen3.5-0.8B: ao corrigir loops, o MATH-500 sobe de 8,6% para 49,6%, mas apenas forçar o modelo base a parar e responder chega a 55,4%. Sondas causais dos autores teriam mostrado dois mecanismos distintos sob o mesmo salto, com edições de escape sequestrando um neurônio de repetição na camada 19 e reduzindo pela metade a cópia literal de 95%.

## Trecho original
> This is a must-read paper for everyone working in LLM weight editing and interpretability.
> When an agent edits Qwen3.5-0.8B to fix loops, MATH-500 jumps from 8.6% up to 49.6%.
> The wild part is that just forcing the base model to stop and answer hits 55.4% instead.
> So Hong and Jang stopped trusting raw scores and ran real causal probes on the edits.
> They found two totally different fixes hiding behind that exact same […]

---
Mapa: [Interpretabilidade](../../Mapas/interpretabilidade.md) · [Início](../../README.md)
