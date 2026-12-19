---
titulo: "JEPA scaling law pode diferir da de LLMs (alphaXiv)"
autor: "@askalphaxiv"
rede: X
data: 2026-12-06
area: arquiteturas
url: https://x.com/askalphaxiv/status/2129425067302178844
veredito: credível com ressalvas
tags: [post, rede/x, area/arquiteturas, veredito/credivel-com-ressalvas, relevancia/media]
---
# JEPA scaling law pode diferir da de LLMs (alphaXiv)

**@askalphaxiv** · 2026-12-06 · [post original](https://x.com/askalphaxiv/status/2129425067302178844) · ❤ 487 · 🔖 309

## Resumo
Segundo o post, uma nova pesquisa sugere que modelos JEPA podem seguir uma lei de escala muito diferente da dos LLMs, na qual aumentar o tamanho do modelo pode importar mais do que aumentar os dados de treino. O estudo com o LeVJEPA, um JEPA baseado em vídeo que aprende combinando representações de diferentes visões do mesmo vídeo, testou modelos de 5.5M a 1B de parâmetros treinados com cerca de 170.000 horas de vídeo. Os autores afirmam que a quantidade ótima de dados novos cresce aproximadamente com a raiz quadrada do tamanho do modelo, com erro médio de 1.3% na previsão de perdas fora da amostra.

## Avaliação
- **Veredito:** credível com ressalvas — Fonte primária plausível (paper/lab/repo oficial); números ainda dependem da fonte.
- **Relevância:** média

## Texto original
> This new research suggests that JEPA models might follow a very different scaling law from LLMs, where increasing model size could be much more important than increasing training data.
>
> This paper study LeVJEPA, which a video-based JEPA that learns by matching representations of different views of the same video, testing models from 5.5M to 1B parameters trained on roughly 170,000 hours of video.
>
> Surprisingly, they find that the compute-optimal amount of fresh training data grows roughly with the square root of model size, much slower than conventional LLM scaling laws.
>
> Their scaling laws predict held-out training losses with just 1.3% average error, while lower loss strongly correlates with better image recognition, video understanding, and robotic manipulation performance.
>
> https://www.alphaxiv.org/abs/2612.06223

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
