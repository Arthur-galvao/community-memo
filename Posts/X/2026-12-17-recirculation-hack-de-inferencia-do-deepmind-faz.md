---
titulo: "Recirculation: hack de inferência do DeepMind faz modelo congelado \"pensar duas vezes\""
autor: "@CrazyShyyt"
rede: X
data: 2026-12-17
area: inferencia
url: https://x.com/CrazyShyyt/status/2133386027167535141
veredito: não verificado
tags: [post, rede/x, area/inferencia, veredito/nao-verificado, relevancia/alta]
---
# Recirculation: hack de inferência do DeepMind faz modelo congelado "pensar duas vezes"

**@CrazyShyyt** · 2026-12-17 · [post original](https://x.com/CrazyShyyt/status/2133386027167535141)

## Resumo
@CrazyShyyt afirma que pesquisadores do Google DeepMind provaram um hack de inferência de uma linha que permite a qualquer modelo congelado "pensar duas vezes", sem retreinar nenhum peso. O mecanismo descrito ("Recirculation"): após um forward pass normal, 15% do sinal de uma camada profunda vaza de volta para uma camada rasa e essas camadas rodam mais uma vez — sem retreino nem atualização de pesos. Resultados reportados no post: no Gemma 3, perplexidade caiu até 35,4%; erros de matemática no GSM8k caíram 20,9%; velocidade de geração inalterada; testado em Qwen, Ministral, Phi e Pythia com melhora em todos. O post usa o exemplo de "bank" (banco de rio vs. banco financeiro) para ilustrar o problema.

## Avaliação
- **Veredito:** não verificado — Números e atribuição ao DeepMind conforme o post, sem verificação independente nesta coleta.
- **Relevância:** alta

## Texto original
> Transformers are officially cooked
>
> Google DeepMind proved a one-line inference hack lets any frozen AI model "think twice", without retraining a single weight.
>
> [exemplo da palavra "bank" nas camadas 4 e 30]
>
> So they built something called Recirculation.
>
> After a normal forward pass, they take 15% of the signal from a deep layer, leak it backward into a shallow layer, and run those layers one more time.
>
> No retraining. No weight updates. The model stays completely frozen.
>
> The AI just gets to think twice.
>
> The results are wild. On Gemma 3, perplexity dropped by up to 35.4%. Math errors on GSM8k dropped by 20.9%. And generation speed did not slow down at all.
>
> They tested it on Qwen, Ministral, Phi, and Pythia. It worked on every single one.

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
