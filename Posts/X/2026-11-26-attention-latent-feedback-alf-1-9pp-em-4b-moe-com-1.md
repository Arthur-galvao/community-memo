---
titulo: "Attention Latent Feedback (ALF): +1,9pp em 4B MoE com +1,1% FLOPs"
autor: "@askalphaxiv"
rede: X
data: 2026-11-26
area: raciocinio
url: https://x.com/askalphaxiv/status/2125847647072518581
veredito: credível com ressalvas
tags: [post, rede/x, area/raciocinio, tema/raciocinio, veredito/credivel-com-ressalvas, relevancia/alta]
---
# Attention Latent Feedback (ALF): +1,9pp em 4B MoE com +1,1% FLOPs

**@askalphaxiv** · 2026-11-26 · [post original](https://x.com/askalphaxiv/status/2125847647072518581) · ❤ 324 · 🔖 226

## Resumo
Segundo o paper resumido no post, o ALF permite que cada camada recupere seletivamente representações mais profundas do token anterior usando attention, em vez de depender só do estado oculto final. Em um modelo MoE de 4B, o método melhora a accuracy de 45.1% para 47.0% em 17 benchmarks com apenas 1.1% de FLOPs extras de decoding, e na escala de 1.6B empata com uma baseline treinada com 1.38x mais tokens.

## Avaliação
- **Veredito:** credível com ressalvas — Fonte primária plausível (paper/lab/repo oficial); números ainda dependem da fonte.
- **Relevância:** alta

## Texto original
> "Attention Latent Feedback"
>
> Transformers could be wasting useful information as their earlier layers cannot directly access the deeper representations already computed for the previous token.
>
> So this paper introduce Attention Latent Feedback (ALF), where it lets each layer to selectively retrieve deeper representations from the previous token using attention, rather than relying on just its final hidden state.
>
> On a 4B MoE model, ALF improves accuracy across 17 benchmarks from 45.1% to 47.0%, outperforming previous latent feedback methods with only 1.1% additional decoding FLOPs. At 1.6B, it matches a baseline trained on 1.38x more tokens.
>
> https://www.alphaxiv.org/abs/2611.31154

---
Mapa: [Raciocínio e computação em tempo de teste](../../Mapas/raciocinio.md) · [Início](../../README.md)
