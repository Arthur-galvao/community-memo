---
titulo: "Razão áurea reduz erro de KV cache em 1.073× em 7B"
autor: "@unifiedenergy11"
rede: X
data: 2026-12-25
area: quantizacao-e-compressao
url: https://x.com/unifiedenergy11/status/2136473221385924748
tags: [post, rede/x, area/quantizacao-e-compressao, tema/kv-cache, tema/quantizacao, tema/baixa-precisao, tema/gpu, tema/kernel]
---
# Razão áurea reduz erro de KV cache em 1.073× em 7B

**@unifiedenergy11** · X · 2026-12-25 · [post original](https://x.com/unifiedenergy11/status/2136473221385924748)

## Resumo
O autor aplica a mesma grade polar com razão áurea usada na compressão de pesos ao KV cache em hardware AMD ROCm, relatando três achados. Segundo o post, um viés estático oculto de 316-sigma nas chaves do Qwen2.5 inflava caches 4-bit ingênuos, e subtrair a média da sequência reduziu o erro de KV em modelos de 7B em 1.073×, fazendo caches 2-bit, 8× menores que BF16, funcionarem.

## Trecho original
> Yesterday we twisted 2D polar quantization grids with the Golden Ratio to compress LLM weights.
> Today we pointed the same math at KV caches, real AMD ROCm GPU hardware, and portable 4-bit "git diffs for brains."
> Three surprises fell straight out of the data:
> A hidden 316-sigma static bias inside Qwen2.5 keys was quietly blowing up naive 4-bit KV caches (PPL 1449). Subtracting a single sequence mean (which cancels […]

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
