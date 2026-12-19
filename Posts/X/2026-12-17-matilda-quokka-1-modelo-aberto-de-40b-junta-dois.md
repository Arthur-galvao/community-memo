---
titulo: "Matilda Quokka 1: modelo aberto de 40B junta dois Qwen 27B com camada ponte"
autor: "@vishalsingh2972"
rede: X
data: 2026-12-17
area: ajuste-fino-e-fusao
url: https://x.com/vishalsingh2972/status/2133534456770404503
tags: [post, rede/x, area/ajuste-fino-e-fusao, tema/fusao, tema/pesos-abertos, tema/modelos-pequenos]
---
# Matilda Quokka 1: modelo aberto de 40B junta dois Qwen 27B com camada ponte

**@vishalsingh2972** · X · 2026-12-17 · [post original](https://x.com/vishalsingh2972/status/2133534456770404503)

## Resumo
vishalsingh2972 descreve o Matilda Quokka 1, modelo aberto da australiana Maincode que combina as primeiras 44 camadas do Qwen3.8-27B com as últimas 52 camadas do Qwen3.6-27B, ligadas por uma nova camada Relay, e depois é treinado como um só modelo. Diz que a base custou cerca de 8,800 GPU-horas, que o resultado tem 96 camadas e supera os dois pais na média.

## Trecho original
> one of the coolest model architectures I've seen in a while 🦘
>
> Australia's Maincode took the front of one Qwen 27B model and the back of another, glued them together with a single new layer, and ended up with a 40B open-weights model that beats both parents on average.
>
> 📌 How Matilda Quokka 1 is put together:
> • First 44 layers from Qwen3.8-27B
> • Last 52 layers from Qwen3.6-27B
> • One new "Relay" layer in the middle […]

---
Mapa: [Ajuste fino, fusão e aprendizado contínuo](../../Mapas/ajuste-fino-e-fusao.md) · [Início](../../README.md)
