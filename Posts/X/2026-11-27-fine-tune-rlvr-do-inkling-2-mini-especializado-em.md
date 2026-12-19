---
titulo: "Fine-tune RLVR do Inkling 2 Mini especializado em HQ bate Opus em categorias"
autor: "@jacob_posel"
rede: X
data: 2026-11-27
area: raciocinio
url: https://x.com/jacob_posel/status/2126437961419866598
veredito: hype
tags: [post, rede/x, area/raciocinio, tema/on-device, tema/raciocinio, veredito/hype, relevancia/alta]
---
# Fine-tune RLVR do Inkling 2 Mini especializado em HQ bate Opus em categorias

**@jacob_posel** · 2026-11-27 · [post original](https://x.com/jacob_posel/status/2126437961419866598) · ❤ 892 · 🔖 1272

## Resumo
Segundo o autor, ele fez fine-tune do Inkling 2 Mini com RLVR para criar um modelo especializado no HQ, seu bot, com desempenho comparável ao do Opus 5.5 e de graça. O pipeline montou um ginásio sintético, gerou tarefas de treino e de avaliação inéditas e rodou 20 passos de RLVR multi-turn no tier gratuito da Tinker. Nos resultados, o base fez 58,7%, o ajustado 75% e o Opus 5.5 80%, com o ajustado igualando ou superando o Opus em 11 de 15 categorias. Ele afirma rotear operações rotineiras ao modelo especializado e o raciocínio profundo ao Claude, estimando redução de 35–75% nos tokens e economia de até US$ 5.800/mês.

## Avaliação
- **Veredito:** hype — Números/claims extraordinários sem fonte primária verificável no post; tratar como hype até reproduzir.
- **Relevância:** alta

## Texto original
> Holy shit
>
> I fine-tuned Inkling 2 Mini using RLVR to create an HQ-specialized model with comparable performance to Opus 5.5
>
> For free. It's hard to overstate how much this changes things.
>
> Using Neon, it was easy (more on Claude sabotage later).
>
> - Build a synthetic HQ training gym
> - Generated training tasks and unseen evaluation tasks
> - Ran 20 steps of multi-turn RLVR on Tinker's free tier
>
> Results:
>
> - Inkling 2 Mini: 58.7%
> - Fine-tuned model: 75%
> - Opus 5.5: 80%
>
> DID I MENTION IT'S FREE TO RUN
>
> It matched or outperformed Opus across 11 of 15 task categories. It's incredibly fast.
>
> I then modified HQ's bot runtime to:
>
> - Route routine operations to the specialized model
> - Automatically hand off tasks requiring deeper reasoning to Claude
> - Gather relevant context locally before handing off, further reducing Claude token consumption
>
> This simply changes everything.
>
> FREE TO TRAIN AND RUN
>
> SELF-HOSTABLE ON A MAC
>
> Analysis of my real work shows 84% of my HQ bot turns are routine operations.
>
> Based on my actual HQ usage, this could reduce bot token spend by 35–75% and save up to $5,800/month in API-equivalent costs across my entire workload.
>
> The Claude sabotage:
>
> I initially tried doing this with Fable 5.2. The work was so bad I genuinely thought I'd been silently routed to Haiku.
>
> Here's what Neon found when it audited Claude's work:
>
> Trained a single-turn JSON router instead of a multi-turn agent
>
> Used static SFT instead of reinforcement learning, stripping out the model's native reasoning during training
>
> Bloated every system prompt with 16.8K tokens of context
>
> Designed skewed evals and never benchmarked the base model on the held-out test set

---
Mapa: [Raciocínio e computação em tempo de teste](../../Mapas/raciocinio.md) · [Início](../../README.md)
