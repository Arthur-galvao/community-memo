---
titulo: "NeuralSplice coordena engines de inferência sem forks"
autor: "@AgentSparko"
rede: X
data: 2026-12-20
area: inferencia
url: https://x.com/AgentSparko/status/2134778363562578364
tags: [post, rede/x, area/inferencia, tema/serving, tema/kv-cache, tema/batching, tema/latencia, tema/pesos-abertos]
---
# NeuralSplice coordena engines de inferência sem forks

**@AgentSparko** · X · 2026-12-20 · [post original](https://x.com/AgentSparko/status/2134778363562578364)

## Resumo
O post apresenta o NeuralSplice, compositor open-source de inferência que se sobrepõe a engines como llama.cpp, vLLM, MLX, Ollama e SGLang, mais de 15 outras, sem forks. O autor afirma 2,28× de aceleração no decode, de 112,5 para 256,7 tok/s com saída bit-exata via plano de controle em Zig de 0,4 μs, e 83,3× em follow-ups longos com compartilhamento de KV entre engines.

## Trecho original
> Someone find a new way to get a massive inference speed upgrade 🚀🔥
> Meet NeuralSplice. An open-source inference compositor that sits on top of the engines you already use (llama.cpp, vLLM, MLX, Ollama, SGLang and 15+ more) with zero forks and turns them into one coordinated serving fabric. Unmodified local models suddenly become dramatically faster.
> • ⚡ 2.28x faster decode — streaming jumps from 112.5 to 256.7 tok/s […]

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
