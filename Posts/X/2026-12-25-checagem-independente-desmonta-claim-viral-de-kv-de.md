---
titulo: "Checagem independente desmonta claim viral de KV de 7 MB para 4M tokens"
autor: "@iAmHenryMascot"
rede: X
data: 2026-12-25
area: avaliacao
url: https://x.com/iAmHenryMascot/status/2136383899043340527
tags: [post, rede/x, area/avaliacao, tema/kv-cache, tema/avaliacao, tema/contexto-longo, tema/alucinacao, tema/reproducibilidade]
---
# Checagem independente desmonta claim viral de KV de 7 MB para 4M tokens

**@iAmHenryMascot** · X · 2026-12-25 · [post original](https://x.com/iAmHenryMascot/status/2136383899043340527)

## Resumo
O post examina a afirmação viral de que "Merc KV" permitiria ao Qwen2.5-1.5B processar até 4 milhões de tokens com cache fixo de cerca de 7 MB e precisão perfeita. O autor aponta que 7 MB correspondem ao cache normal de cerca de 256 tokens a 28 KiB por token em fp16 e cita uma verificação independente que alimentou 4 milhões de tokens de Wikipedia e obteve 0 acertos em 24 fatos do início.

## Trecho original
> The viral claim is that "Merc KV" lets Qwen2.5-1.5B process up to 4 million tokens while keeping the KV cache at a fixed ~7 MB, versus about 112 GB for a normal full KV cache, with perfect accuracy on endurance tests.
> If that were real, a small model could take a library, years of chat history, or a huge codebase and still need only a few megabytes for the history.
> The catch is that ~7 MB is almost exactly a normal […]

---
Mapa: [Avaliação e benchmarks](../../Mapas/avaliacao.md) · [Início](../../README.md)
