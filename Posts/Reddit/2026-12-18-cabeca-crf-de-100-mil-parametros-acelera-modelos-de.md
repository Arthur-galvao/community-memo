---
titulo: "Cabeça CRF de 100 mil parâmetros acelera modelos de difusão congelados"
autor: "u/ndyyy"
rede: Reddit
data: 2026-12-18
area: inferencia
url: https://www.reddit.com/r/MachineLearning/comments/1ynxmf9/we_tried_adding_a_100kparameter_crf_head_to/
tags: [post, rede/reddit, area/inferencia, tema/difusao, tema/latencia, tema/benchmark]
---
# Cabeça CRF de 100 mil parâmetros acelera modelos de difusão congelados

**u/ndyyy** · Reddit r/r/MachineLearning · 2026-12-18 · [post original](https://www.reddit.com/r/MachineLearning/comments/1ynxmf9/we_tried_adding_a_100kparameter_crf_head_to/)

## Resumo
Pesquisadores relatam ter adicionado uma cabeça de campos aleatórios condicionais (CRF) com cerca de 100 mil parâmetros sobre modelos de difusão para linguagem congelados, como iLLaDA, Dream, MDLM e Duo. Segundo o post, a abordagem melhora a qualidade da geração com metade dos passos de remoção de ruído, o que corresponde a cerca de 1.9 vez mais vazão, e o artigo foi aceito no ICLR 2027.

## Trecho original
> We tried adding a 100k-parameter CRF head to frozen diffusion LLMs and got ~1.9× throughput [R]
>
> Hi everyone!!
>
> Just yesterday we had a paper accepted at ICLR 2027 on diffusion language models, which I thought might be interesting to some of you here!
>
> Something that bothered us about diffusion LLMs is that although they can generate multiple tokens in parallel, they typically sample them independently within each denoising step. If the cat meows and the dog barks are both possible completions, you might easily […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
