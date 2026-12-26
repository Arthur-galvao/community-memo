---
titulo: "Memor usa Scene Memory compacta (1/16 do KV cache) e decoders flexíveis"
autor: "@YuchenZhan54250"
rede: X
data: 2026-12-22
area: arquiteturas
url: https://x.com/YuchenZhan54250/status/2135487897398841809
tags: [post, rede/x, area/arquiteturas, tema/kv-cache, tema/memoria, tema/3d, tema/visao, tema/pesos-abertos]
---
# Memor usa Scene Memory compacta (1/16 do KV cache) e decoders flexíveis

**@YuchenZhan54250** · X · 2026-12-22 · [post original](https://x.com/YuchenZhan54250/status/2135487897398841809)

## Resumo
Thread de 13 posts de @YuchenZhan54250 (Meta e CMU) apresenta o Memor, modelo de inteligência espacial que separa codificação em Scene Memory tokens de decoders cross-attention leves (4 camadas) para múltiplas tarefas 3D/4D, linguagem 3D, navegação e NVS. Segundo os autores, no modo streaming armazena apenas tokens de memória (1/16 de um KV cache de 8 camadas) com cada camada recuperando KVs passados a partir deles, além de revisão online das previsões. Pesos alpha e código publicados; alegações não verificadas independentemente.

## Trecho original
> Memor: Scaling Flexible Memory Decoding for Spatial Intelligence (Meta & CMU). Separates memory encoding from flexible decoding: Images -> Encoder -> Scene Memory tokens -> lightweight cross-attention decoders (poses, pointmaps, 4D tracks, 3D language queries, navigation, NVS). Rolling causal streaming stores only Scene Memory tokens (1/16 of an 8-layer KV cache); each layer recovers past KVs from them. Online […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
