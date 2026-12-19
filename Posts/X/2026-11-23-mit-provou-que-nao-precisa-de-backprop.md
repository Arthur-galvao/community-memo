---
titulo: "'MIT provou' que não precisa de backprop"
autor: "@HowToPrompt__"
rede: X
data: 2026-11-23
area: raciocinio
url: https://x.com/HowToPrompt__/status/2124789766533345598
veredito: hype
tags: [post, rede/x, area/raciocinio, tema/raciocinio, veredito/hype, relevancia/baixa]
---
# 'MIT provou' que não precisa de backprop

**@HowToPrompt__** · 2026-11-23 · [post original](https://x.com/HowToPrompt__/status/2124789766533345598) · ❤ 739 · 🔖 888

## Resumo
Post de HowToPrompt diz que o MIT provou que não é preciso RL, PPO, GRPO nem backprop para ajustar LLMs, usando estratégias evolutivas. Respostas dizem que o paper tem mais de um ano, que a abordagem troca memória por passes diretos e que 'provou' é exagero.

## Avaliação
- **Veredito:** hype — 'Provou' e 'nunca mais backprop' são exagero; a memória cai, mas o custo sobe em passes.
- **Relevância:** baixa

## Texto original
> this might be the next big paradigm shift in AI.
>
> MIT proved that:
>
> - you don't need RL to fine-tune LLMs.
> - you don't need PPO.
> - you don't need GRPO.
> - you don't even need backprop.
>
> They used Evolution Strategies to fine-tune LLMs with zero gradients, zero backprop, zero Adam.
>
> Instead of calculating complex mathematical gradients backward through billions of parameters, they just let the model evolve.
>
> You slightly mutate the weights. You test the output. You keep what works and discard the rest.
>
> Here is why this changes everything.
>
> Backpropagation is the ultimate memory bottleneck in modern AI. It is the main reason fine-tuning massive models requires giant, million-dollar server clusters.
>
> By stripping out gradients, optimizers, and complex RL pipelines entirely, MIT just opened the door to a training paradigm that is radically simpler and completely bypasses the old hardware walls.
>
> We spent the last decade treating backpropagation like an unbreakable law of physics.
>
> Turns out, nature figured out a better algorithm millions of years ago.
>
> The next generation of AI might not be engineered.
>
> It might be evolved.

---
Mapa: [Raciocínio e computação em tempo de teste](../../Mapas/raciocinio.md) · [Início](../../README.md)
