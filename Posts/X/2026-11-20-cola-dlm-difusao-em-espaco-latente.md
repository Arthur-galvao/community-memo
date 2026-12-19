---
titulo: "Cola DLM: difusão em espaço latente"
autor: "@CrazyShyyt"
rede: X
data: 2026-11-20
area: arquiteturas
url: https://x.com/CrazyShyyt/status/2123713889724510479
veredito: não verificado
tags: [post, rede/x, area/arquiteturas, veredito/nao-verificado, relevancia/baixa]
---
# Cola DLM: difusão em espaço latente

**@CrazyShyyt** · 2026-11-20 · [post original](https://x.com/CrazyShyyt/status/2123713889724510479) · ❤ 308 · 🔖 309

## Resumo
Post de CrazyShyyt resume o Cola DLM: um VAE de texto comprime o texto num espaço contínuo, uma difusão organiza o significado e só no fim decodifica para palavras. Diz que vence baselines AR e LLaDA de 2B em 8 benchmarks e escala até 2.000 EFLOPs. O paper não foi lido; o 'pode acabar com a era transformer' é hype.

## Avaliação
- **Veredito:** não verificado — Paper não lido; o framing de 'fim do transformer' é hype.
- **Relevância:** baixa

## Texto original
> Researchers published a paper that might end the transformer era.
>
> It’s called Cola DLM.
>
> Instead of guessing words, the model thinks in pure meaning first.
>
> First, it compresses text into a continuous latent space using a Text VAE.
>
> Next, a diffusion model organizes the global meaning of the entire response inside that continuous space.
>
> Only at the very end does it decode that completed thought back into actual words.
>
> It separates what the AI wants to say from how it says it.
>
> And this isn't just a small lab experiment.
>
> Researchers tested Cola DLM head-to-head against strictly matched 2-billion-parameter autoregressive and LLaDA baselines across 8 benchmarks.
>
> They pushed the scaling curves all the way up to 2,000 EFLOPs.
>
> The result? Continuous latent diffusion doesn't just work, it scales.
>
> Here is the real implication nobody is talking about.
>
> Text is discrete. Images, audio, and video are continuous. That divide is why truly unified multimodal AI has always been so hard to build.
>
> By pulling language into continuous space, this architecture erases the wall between text and every other modality.

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
