---
titulo: "AirLLM: 70B em GPU de 4 GB"
autor: "@byteonai"
rede: X
data: 2026-11-22
area: inferencia
url: https://x.com/byteonai/status/2124594005161943437
veredito: credível com ressalvas
tags: [post, rede/x, area/inferencia, tema/latencia, tema/on-device, veredito/credivel-com-ressalvas, relevancia/media]
---
# AirLLM: 70B em GPU de 4 GB

**@byteonai** · 2026-11-22 · [post original](https://x.com/byteonai/status/2124594005161943437) · ❤ 3170 · 🔖 4250

## Resumo
Post de byteonai diz que o AirLLM roda um 70B em GPU de 4 GB e o Llama 3.1 405B em ~8 GB, carregando e liberando uma camada por vez, sem quantização por padrão. A técnica de offload por camada é conhecida, mas o post não diz a latência, que costuma ser alta.

## Avaliação
- **Veredito:** credível com ressalvas — A técnica é real, mas o post omite a velocidade, que é o ponto mais difícil.
- **Relevância:** média
- **Próximo passo:** Medir tokens por segundo do offload por camada na sua GPU contra quantização antes de citar os números de memória.

## Texto original
> "I don't have a GPU" is officially dead 🤯
>
> You can now run a 70B model on a single 4GB GPU, and it even scales up to the colossal Llama 3.1 405B on just ~8GB of VRAM.
>
> AirLLM uses "layer-wise inference." Instead of loading the whole model, it loads, computes, and flushes one layer at a time
>
> → No quantization needed by default
> → Supports Llama, Qwen, Mistral and DeepSeek
> → Works on Linux and macOS
>
> 100% Open Source.

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
