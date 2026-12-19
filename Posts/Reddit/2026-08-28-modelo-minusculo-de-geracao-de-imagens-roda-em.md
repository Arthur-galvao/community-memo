---
titulo: "Modelo minúsculo de geração de imagens roda em microcontrolador RP2350"
autor: "u/cpldcpu"
rede: Reddit
data: 2026-08-28
area: modelos-pequenos-e-local
url: https://www.reddit.com/r/MachineLearning/comments/1w10tax/i_implemented_a_very_tiny_image_generation_model/
tags: [post, rede/reddit, area/modelos-pequenos-e-local, tema/modelos-pequenos, tema/quantizacao, tema/on-device, tema/esparsidade]
---
# Modelo minúsculo de geração de imagens roda em microcontrolador RP2350

**u/cpldcpu** · Reddit r/MachineLearning · 2026-08-28 · [post original](https://www.reddit.com/r/MachineLearning/comments/1w10tax/i_implemented_a_very_tiny_image_generation_model/)

## Resumo
O autor implementou um latent flow transformer de 2,4 a 4 milhões de parâmetros, quantizado em int8, que roda inteiro num microcontrolador RP2350 e gera imagens de rostos 128x128 em cerca de 20 s no caso mais longo. A rede tem 12 camadas com AdaLN-Zero para condicionamento, suporta CFG e usa ativação ReLU² para aumentar a esparsidade. O motor de inferência transmite os pesos da flash via DMA enquanto calcula a camada anterior, pulando cálculos onde a ativação é esparsa. Ele diz que fez muitas ablations para acertar e se surpreendeu com o resultado com tão poucos parâmetros.

## Trecho original
> I implemented a very tiny image generation model (latent flow transformer) on a RP2350 microcontroller - it can generate 128x128 images of faces [P]
>
> Its a 2.4-4 million parameter model, quantized to int8, that can be fully executed on the microcontroller in ~20s with the longest generation. The generated image will then be displayed on a monitor or transferred via usb. Its a latent flow transformer with 12 layers using AdaLN-Zero for conditioning. CFG is also supported and boosted the image quality a lot. The inference engine streams the weight via DMA from the […]

---
Mapa: [Modelos pequenos e LLM local](../../Mapas/modelos-pequenos-e-local.md) · [Início](../../README.md)
