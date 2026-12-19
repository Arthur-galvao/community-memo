---
titulo: "App local de memória de longo prazo com Gemma 4 12B numa GPU de 16 GB"
autor: "u/MightyMouse420"
rede: Reddit
data: 2026-11-19
area: memoria-rag-contexto
url: https://www.reddit.com/r/ollama/comments/1y0anyg/got_gemma_4_12b_to_keep_reliable_longterm_memory/
tags: [post, rede/reddit, area/memoria-rag-contexto, tema/memoria, tema/modelos-pequenos, tema/on-device, tema/kv-cache]
---
# App local de memória de longo prazo com Gemma 4 12B numa GPU de 16 GB

**u/MightyMouse420** · Reddit r/ollama · 2026-11-19 · [post original](https://www.reddit.com/r/ollama/comments/1y0anyg/got_gemma_4_12b_to_keep_reliable_longterm_memory/)

## Resumo
O autor apresenta o PCS, app open-source (GPL-3.0) para Windows com memória de longo prazo, rodando tudo local numa GPU de 16 GB sem fallback para a nuvem. Segundo ele, o Gemma 4 12B QAT (Q4_0) via llama.cpp CUDA tem contexto de 128K (até 256K) e faz cerca de 78 tok/s de decode e 3.100 tok/s de prefill em prompts de 8K numa RTX 5080. As memórias ficam num cofre criptografado, ligadas aos trechos de origem, e o app compara o texto digitado com o cofre para trazer até três memórias relacionadas sem chamada extra ao modelo. Ele relata que sessões salvas passaram de 52 para 94 de 96 e que manteve mais fatos corretos que o Sonnet 5.5 no mesmo pipeline.

## Trecho original
> Got Gemma 4 12B to keep reliable long-term memory locally: saved sessions went from 52 to 94 of 96, and it kept more correct facts than Sonnet 5.5 on the same pipeline.
>
> I've been building PCS, a free, open-source (GPL-3.0) Windows app for long-running conversations with an AI that actually remembers. It runs fully local on my 16 GB card, and the local route has no cloud fallback. **What runs on your PC** - **Conversation and memory on Gemma 4 12B QAT (Q4_0)** through a pinned llama.cpp CUDA build. Context is 128K by default and goes up to 256K, with an FP16 or Q8_0 KV cache. On my […]

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
