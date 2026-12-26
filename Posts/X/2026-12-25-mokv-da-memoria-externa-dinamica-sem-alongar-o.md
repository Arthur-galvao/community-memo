---
titulo: "MoKV dá memória externa dinâmica sem alongar o prompt"
autor: "@yorori_yoroxi"
rede: X
data: 2026-12-25
area: memoria-rag-contexto
url: https://x.com/yorori_yoroxi/status/2136257687201734911
tags: [post, rede/x, area/memoria-rag-contexto, tema/memoria, tema/kv-cache, tema/rag, tema/quantizacao, tema/privacidade]
---
# MoKV dá memória externa dinâmica sem alongar o prompt

**@yorori_yoroxi** · X · 2026-12-25 · [post original](https://x.com/yorori_yoroxi/status/2136257687201734911)

## Resumo
O post apresenta o MoKV, que fornece memória externa a LLMs roteando KV caches quantizados em formato .mokv durante a decodificação, em vez de inserir texto no prefill como no RAG. O autor relata redução de cerca de 89% no prompt, de 1.261 para 133–138 tokens, preservação de 100% do Prefix Cache, 0% de vazamento entre turnos e apagamento imediato por remoção de arquivo.

## Trecho original
> プロンプトを長くせず、Prefix Cache も壊さず、LoRA 学習も不要で LLM に動的外部記憶を持たせる「MoKV（Mixture of KV）」の論文（Zenodo DOI）とリファレンス実装を公開しました！
> RAG のように Prefill へテキストを差し込むのではなく、量子化した KV キャッシュ（.mokv）を Decode 時に MoE のように動的ルーティングします：
> ・プロンプト約 89% 削減（1,261 → 133–138 tok）
> ・Prefix Cache 100% 維持
> ・無関係ターンへの漏洩 0% / マルチターン記憶想起 100%
> ・ファイル削除だけで即時忘却（Exact Unlearning）
> ・モデル非依存・量子化汎用（int4/int8/fp16）
> GitHub（スタンドアロン OpenAI 互換サーバ・REPL・CLI 付き / […]

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
