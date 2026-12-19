---
titulo: "LeCun/Balestriero: LLMs raciocinam sobre dados não familiares sem treino"
autor: "@askalphaxiv"
rede: X
data: 2026-12-03
area: raciocinio
url: https://x.com/askalphaxiv/status/2128363658900353306
veredito: credível com ressalvas
tags: [post, rede/x, area/raciocinio, veredito/credivel-com-ressalvas, relevancia/media]
---
# LeCun/Balestriero: LLMs raciocinam sobre dados não familiares sem treino

**@askalphaxiv** · 2026-12-03 · [post original](https://x.com/askalphaxiv/status/2128363658900353306) · ❤ 590 · 🔖 525

## Resumo
Segundo o post, um paper de Randall Balestriero e Yann LeCun mostra como LLMs podem raciocinar sobre dados não familiares, como atividade cerebral e simulações físicas, sem treino em datasets multimodais pareados. O método Platonic Reasoning treina um JEPA só em texto e o alinha a um encoder de outra modalidade com uma transformação linear simples. Com 10 exemplos pareados, o post reporta 66,2% contra 51,3% de VLMs ajustados em simulações físicas.

## Avaliação
- **Veredito:** credível com ressalvas — Fonte primária plausível (paper/lab/repo oficial); números ainda dependem da fonte.
- **Relevância:** média

## Texto original
> A new paper from Randall Balestriero and Yann LeCun shows how LLMs can reason about unfamiliar types of data, including brain activity and physical simulations, without being trained on paired multimodal datasets.
>
> Their Platonic Reasoning method trains a JEPA entirely on text, then aligns its representations with an independently trained encoder for another modality using a simple linear transformation fitted from just a few paired examples. This enables an LLM to interpret unfamiliar data through text.
>
> A 109M JEPA achieves better alignment with DINOv2 than LLMs up to 284B, while just 10 paired examples gave 66.2% vs 51.3% for fine-tuned VLMs on physical simulations reasoning.
>
> https://www.alphaxiv.org/abs/2611.41696

---
Mapa: [Raciocínio e computação em tempo de teste](../../Mapas/raciocinio.md) · [Início](../../README.md)
