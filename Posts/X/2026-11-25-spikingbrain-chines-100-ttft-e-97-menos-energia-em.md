---
titulo: "SpikingBrain chinês: 100× TTFT e 97% menos energia em contexto 4M"
autor: "@thesupermannx"
rede: X
data: 2026-11-25
area: inferencia
url: https://x.com/thesupermannx/status/2125572461706235935
veredito: hype
tags: [post, rede/x, area/inferencia, tema/latencia, veredito/hype, relevancia/alta]
---
# SpikingBrain chinês: 100× TTFT e 97% menos energia em contexto 4M

**@thesupermannx** · 2026-11-25 · [post original](https://x.com/thesupermannx/status/2125572461706235935) · ❤ 2558 · 🔖 2050

## Resumo
Segundo o autor, o SpikingBrain combina atenção linear com neurônios de spiking adaptativos em um modelo orientado a eventos, no qual os neurônios ficam quietos até precisarem disparar. Ele afirma mais de 100x de aceleração no Time to First Token em sequências de 4 milhões de tokens, 69.15% de esparsidade e correspondência com baselines Transformer de código aberto usando apenas cerca de 150B tokens de pré-treinamento contínuo. O post diz ainda que o modelo foi treinado por semanas em centenas de GPUs MetaX, sem GPUs NVIDIA, com memória constante na inferência de contexto longo.

## Avaliação
- **Veredito:** hype — Números/claims extraordinários sem fonte primária verificável no post; tratar como hype até reproduzir.
- **Relevância:** alta

## Texto original
> China built an AI that runs 100x faster than current LLMs while using 97% less energy.
>
> It’s called “SpikingBrain”
>
> Instead of forcing the entire network to do heavy math for every single word, it mimics how a biological brain actually works.
>
> It combines linear attention with "adaptive spiking neurons."
>
> It is event-driven. The neurons stay quiet until they actually need to fire.
>
> The results shatter the current rules of LLM efficiency:
>
> - Over 100x speedup in Time to First Token on massive 4-million-token sequences.
>
> - 69.15% sparsity, meaning nearly 70% of the network stays dormant, enabling drastically lower power consumption.
>
> - Matched mainstream open-source Transformer baselines using a tiny fraction of the data (just ~150B tokens of continual pre-training).
>
> - Delivers long-context inference with constant memory instead of blowing up your RAM.
>
> And the wildest part?
>
> They didn't train this on any Nvidia GPU.
>
> They ran weeks of stable, large-scale training across hundreds of non-NVIDIA MetaX GPUs, proving you don't need NVIDIA's ecosystem to build frontier-class architectures.
>
> We spent the last five years trying to brute-force intelligence with bigger GPU clusters and quadratic math.
>
> It turns out, the blueprint for scaling AI was already running on 20 watts inside our skulls.

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
