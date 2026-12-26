---
titulo: "H-Net lê bytes crus e aprende onde cortar sem tokenizer"
autor: "@GaoDalie_AI"
rede: X
data: 2026-12-25
area: pretreino-e-dados
url: https://x.com/GaoDalie_AI/status/2136277749832757493
tags: [post, rede/x, area/pretreino-e-dados, tema/tokenizacao, tema/pretreino, tema/dados, tema/atencao]
---
# H-Net lê bytes crus e aprende onde cortar sem tokenizer

**@GaoDalie_AI** · X · 2026-12-25 · [post original](https://x.com/GaoDalie_AI/status/2136277749832757493)

## Resumo
O post apresenta o H-Net, modelo que lê bytes crus e aprende limites de chunk dinamicamente, dispensando BPE, arquivo de vocabulário e o pipeline tokenize-modelo-detokenize. O módulo de chunking é treinado junto com o restante do modelo e, quando empilhado, constrói níveis hierárquicos de bytes, chunks e sequências maiores.

## Trecho original
> Tokenizers officially cooked.
> Researchers built H-Net, a model that reads raw bytes and learns where to cut them.
> Every LLM today starts with a tokenizer.
> A fixed rulebook chops text into pieces before the model ever sees it.
> The model never gets a say.
> - No BPE,
> - No vocab file,
> - No tokenize → model → detokenize pipeline.
> H-Net reads raw bytes and learns where to cut.
> A dynamic chunking module decides boundaries […]

---
Mapa: [Pré-treino, dados e escala](../../Mapas/pretreino-e-dados.md) · [Início](../../README.md)
