---
titulo: "'Recirculation': 21% mais inteligente sem retreino"
autor: "@HowToPrompt__"
rede: X
data: 2026-11-18
area: raciocinio
url: https://x.com/HowToPrompt__/status/2123076653689766052
veredito: credível com ressalvas
tags: [post, rede/x, area/raciocinio, tema/raciocinio, veredito/credivel-com-ressalvas, relevancia/media]
---
# 'Recirculation': 21% mais inteligente sem retreino

**@HowToPrompt__** · 2026-11-18 · [post original](https://x.com/HowToPrompt__/status/2123076653689766052) · ❤ 256 · 🔖 257

## Resumo
Post de HowToPrompt sobre o paper 'Recirculation' (arXiv 2608.17981): realimenta representações das camadas de cima nas de baixo para o modelo 'pensar' duas vezes. O +21% é acurácia relativa no GSM8K com Gemma3, e há custo serial no prefill que o post omite. Uma crítica no thread diz que é larp.

## Avaliação
- **Veredito:** credível com ressalvas — O paper existe e o ganho é real no setup dado, mas é relativo, em um modelo, e com custo de prefill omitido.
- **Relevância:** média
- **Próximo passo:** Ler o arXiv 2608.17981 e medir o custo de prefill antes de considerar a recirculação.

## Texto original
> Researchers made LLMs 21% smarter without retraining a single weight.
>
> And it feels like cheating.
>
> Right now, every time you prompt a large language model, it operates on a strict, one-way assembly line.
>
> Information goes in at the bottom. It passes through layer 1, layer 2, all the way to the top. And then it spits out a token.
>
> It gets one single shot to figure out the answer. No second looks. No double-checking.
>
> If a problem is hard, the model has to brute-force its way through using massive, expensive parameter counts.
>
> A new paper called Recirculation completely breaks this straight-line architecture.
>
> Instead of pushing data through the network once, researchers figured out how to loop the representations from the top layers right back into the bottom layers.
>
> The model literally recirculates its own thoughts.
>
> It takes its rough first draft, feeds it back through its own brain, and refines the logic before ever outputting a single word.
>
> Here is why this changes the math on AI efficiency:
>
> • Tiny models can punch way above their weight class by "thinking" deeper instead of growing wider.
>
> • You get dynamic compute—simple questions exit early, while complex logic loops back until it's solved.
>
> • Zero extra parameters required. You are unlocking hidden intelligence already trapped inside the weights.
>
> For the last few years, the entire AI industry has been obsessed with scaling up. Bigger models. More GPUs. Trillions of parameters.
>
> Recirculation proves that raw size was never the real answer.
>
> True intelligence isn't about having a bigger brain.
>
> It's about taking a second look at your own work.

---
Mapa: [Raciocínio e computação em tempo de teste](../../Mapas/raciocinio.md) · [Início](../../README.md)
