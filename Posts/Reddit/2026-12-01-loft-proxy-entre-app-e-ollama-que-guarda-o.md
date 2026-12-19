---
titulo: "LOFT: proxy entre app e Ollama que guarda o histórico em disco e reduz a RAM"
autor: "u/Prudent-Bison9161"
rede: Reddit
data: 2026-12-01
area: memoria-rag-contexto
url: https://www.reddit.com/r/ollama/comments/1yadptd/loft_completely_different_from_whats_out_there/
tags: [post, rede/reddit, area/memoria-rag-contexto, tema/contexto-longo, tema/kv-cache, tema/memoria, tema/on-device]
---
# LOFT: proxy entre app e Ollama que guarda o histórico em disco e reduz a RAM

**u/Prudent-Bison9161** · Reddit r/ollama · 2026-12-01 · [post original](https://www.reddit.com/r/ollama/comments/1yadptd/loft_completely_different_from_whats_out_there/)

## Resumo
O autor está desenvolvendo o Loft, uma arquitetura que fica entre o app e o Ollama na porta 11435, guarda a conversa em disco e envia ao modelo só as partes necessárias para cada pergunta. Em um MacBook Air M2 de 16 GB com Qwen3-1.7B e chat de 30k tokens, ele relata RAM de 6,5 GB para 4,6 GB, pico de 10 GB para 5,5 GB e tempo de resposta de 144 s para 1,8 s. Assim, o Ollama pode rodar com num_ctx pequeno mesmo em conversas longas.

## Trecho original
> LOFT Completely different from whats out there !!
>
> On my 16 GB MacBook Air M2 (Qwen3-1.7B, 30k-token chat): RAM usage went from 6.5GB → 4.6 GB, peak 10 → 5.5 GB, answer time 144s → 1.8 s,If you've watched Ollama's memory climb as a chat gets long, here's the fix I've been working on. My architecture for Loft sits between your app and Ollama on port 11435. It stores the conversation on disk and sends Ollama only the parts each question needs, so Ollama. can run with […]

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
