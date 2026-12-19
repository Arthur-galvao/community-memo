---
titulo: "LittleBit (Samsung): compressão abaixo de 1 bit"
autor: "@dr_cintas"
rede: X
data: 2026-11-15
area: quantizacao-e-compressao
url: https://x.com/dr_cintas/status/2122068412335608227
veredito: credível com ressalvas
tags: [post, rede/x, area/quantizacao-e-compressao, tema/on-device, tema/quantizacao, veredito/credivel-com-ressalvas, relevancia/alta]
---
# LittleBit (Samsung): compressão abaixo de 1 bit

**@dr_cintas** · 2026-11-15 · [post original](https://x.com/dr_cintas/status/2122068412335608227) · ❤ 437 · 🔖 321

## Resumo
dr_cintas resume o LittleBit da Samsung: fatoração latente comprime pesos para menos de 1 bit (13B em menos de 1 GB; alguns setups chegam a 0,1 bit/peso). Paper real (NeurIPS 2025, não é novidade), mas o 11,6x é 'potential' e a licença é CC BY-NC.

## Avaliação
- **Veredito:** credível com ressalvas — Paper real; 11,6x é potencial e a licença é CC BY-NC.
- **Relevância:** alta
- **Próximo passo:** Ler o paper do LittleBit e avaliar a fatoração latente num modelo menor; lembrar que a licença CC BY-NC impede uso comercial.

## Texto original
> Samsung open-sourced a method that shrinks 13B parameter LLM into less than 1 GB.
>
> The method is named "LittleBit"
>
> Normally, AI weights are stored as regular numbers. LittleBit instead uses latent factorization to compress them below 1 bit each.
>
> Some setups get all the way down to 0.1 bits per weight.
>
> The architecture is where it gets wild.
>
> Once a model is compressed this far, most of the math goes away.
>
> LittleBit doesn't make the hardware grind through expensive floating-point multiplications. It runs the core computation with a simple bitwise XOR.
> Heavy matrix math becomes simple sign flips.
>
> What this means for deploying models:
>
> • Up to 11.6x faster inference than standard FP16 models.
> • Much less memory needed, and much less bandwidth to load the model.
> • Holds up even below 0.5 bits, where older compression methods completely break down.
>
> This is more than a smart optimization.
>
> It's a roadmap for running huge, advanced AI locally on cheap, low-power hardware.

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
