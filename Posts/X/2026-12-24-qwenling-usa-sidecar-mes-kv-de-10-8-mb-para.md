---
titulo: "Qwenling usa sidecar MES-KV de 10,8 MB para contexto O(1)"
autor: "@mikan_919_main"
rede: X
data: 2026-12-24
area: memoria-rag-contexto
url: https://x.com/mikan_919_main/status/2135571094744560037
tags: [post, rede/x, area/memoria-rag-contexto, tema/kv-cache, tema/contexto-longo, tema/compressao-de-contexto, tema/serving]
---
# Qwenling usa sidecar MES-KV de 10,8 MB para contexto O(1)

**@mikan_919_main** · X · 2026-12-24 · [post original](https://x.com/mikan_919_main/status/2135571094744560037)

## Resumo
O post apresenta o Qwenling v0.4.0, que adiciona ao Qwen4-35B-A3B um sidecar MES-KV de 10,8 MB para tornar o cache de contexto O(1) em memória, permitindo 1M de contexto numa única GPU de 16 GB com 99,1% menos KV e 9% mais velocidade de geração. O autor ressalva nas respostas que não é estritamente sem perdas após encher o banco de slots.

## Trecho original
> Qwen4-35B-A3Bを10.8MBのMES-KVサイドカーで完全O(1)定数メモリ化する「Qwenling v0.4.0」を公開！
> ・16GB GPU単機で1M文脈 (KV 99.1%減)
> ・短文100%一致・長文PPL改善・生成+9%高速化
> 重みとコードはリプ欄↓
>
> O post apresenta o Qwenling v0.4.0, que adiciona ao Qwen4-35B-A3B um sidecar MES-KV de 10,8 MB para tornar o cache de contexto O(1) em memória, permitindo 1M de contexto numa única GPU de 16 GB com 99,1% menos KV e +9% de velocidade de geração. O autor liga o sidecar no Hugging […]

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
