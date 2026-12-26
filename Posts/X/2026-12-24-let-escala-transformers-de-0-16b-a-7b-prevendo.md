---
titulo: "LeT escala Transformers de 0,16B a 7B prevendo embeddings"
autor: "@SihanXuOfficial"
rede: X
data: 2026-12-24
area: arquiteturas
url: https://x.com/SihanXuOfficial/status/2135518377099547111
tags: [post, rede/x, area/arquiteturas, tema/embeddings, tema/multimodal, tema/pretreino, tema/escala, tema/pesos-abertos]
---
# LeT escala Transformers de 0,16B a 7B prevendo embeddings

**@SihanXuOfficial** · X · 2026-12-24 · [post original](https://x.com/SihanXuOfficial/status/2135518377099547111)

## Resumo
O post apresenta o Large Embedding Transformer (LeT), que escala Transformers de 0,16B a 7B prevendo embeddings em vez de tokens, com texto e imagens na mesma sequência, um único objetivo e sem heads separadas por modalidade. O autor diz que abrirá o código e os checkpoints das cinco versões treinadas.

## Trecho original
> We scaled Transformers from 0.16B to 7B by predicting embeddings instead of tokens.
> New blog: An Exploration of Large Embedding Transformers (LeT)
> We trained a single Transformer that reads and writes both text and images by predicting embeddings instead of tokens. No separate modality heads, and no second loss in the training. Text and image patches sit in one sequence and share one objective. We are open-sourcing […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
