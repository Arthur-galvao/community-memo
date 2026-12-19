---
titulo: "EGGROLL: treino por evolução sem backprop"
autor: "@CrazyShyyt"
rede: X
data: 2026-11-23
area: raciocinio
url: https://x.com/CrazyShyyt/status/2124810427766870327
veredito: credível com ressalvas
tags: [post, rede/x, area/raciocinio, tema/raciocinio, veredito/credivel-com-ressalvas, relevancia/media]
---
# EGGROLL: treino por evolução sem backprop

**@CrazyShyyt** · 2026-11-23 · [post original](https://x.com/CrazyShyyt/status/2124810427766870327) · ❤ 833 · 🔖 837

## Resumo
CrazyShyyt apresenta o EGGROLL, que treina redes com estratégias evolutivas usando perturbações de baixo rank: 100x mais throughput de treino em modelos de bilhões de parâmetros com população grande, 91% da velocidade de inferência em lote e paridade com GRPO em raciocínio. Respostas no próprio thread dizem que o paper é liderado por Oxford com 1 de 20 autores da NVIDIA e que a população 2^20 custou cerca de 180x as GPU-horas do backprop.

## Avaliação
- **Veredito:** credível com ressalvas — O paper existe segundo as respostas, mas o post exagera ('backprop cooked') e omite o custo de GPU.
- **Relevância:** média
- **Próximo passo:** Buscar 'EGGROLL' no arXiv e checar o custo em GPU-hora frente ao backprop antes de tomar partido.

## Texto original
> Backpropagation is officially cooked 🤯
>
> Nvidia researchers proved that back-propagation isn't the only way to build an AI.
>
> They dropped EGGROLL, a way to train massive neural networks with zero backprop.
>
> Normally, evolution strategies (ES) die at scale because generating full-rank random weight perturbations for thousands of population members destroys your memory and compute.
>
> So, instead of full-rank noise, every worker gets a tiny low-rank perturbation (basically random, untrained LoRA adapters).
>
> Because you average across a massive population of workers, the final update is still high-rank..
>
> but training becomes as fast as batched LoRA inference.
>
> the numbers are actually insane:
>
> • 100x higher training throughput on billion-parameter models at large population sizes
>
> • hits 91% of pure batch-inference speed (for comparison: PPO hits 34%, standard OpenES hits 0.41%)
>
> • matches GRPO for improving LLM reasoning (tested on RWKV7 and transformers)
>
> • stably pre-trained a nonlinear RNN language model using pure integers, no floating-point gradients required
>
> no gradients. no differentiable objectives needed.
>
> just, massively parallel evolution running at inference speed.
>
> this unlocks completely new architectures (discrete, hybrid, integer-only) that backprop literally can't touch.

---
Mapa: [Raciocínio e computação em tempo de teste](../../Mapas/raciocinio.md) · [Início](../../README.md)
