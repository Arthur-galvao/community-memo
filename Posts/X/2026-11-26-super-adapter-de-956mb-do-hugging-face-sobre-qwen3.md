---
titulo: "Super-adapter de 956MB do Hugging Face sobre Qwen3.8-27B no OpenCode"
autor: "@TeksEdge"
rede: X
data: 2026-11-26
area: modelos-pequenos-e-local
url: https://x.com/TeksEdge/status/2125831919267172794
veredito: não verificado
tags: [post, rede/x, area/modelos-pequenos-e-local, tema/on-device, tema/raciocinio, veredito/nao-verificado, relevancia/alta]
---
# Super-adapter de 956MB do Hugging Face sobre Qwen3.8-27B no OpenCode

**@TeksEdge** · 2026-11-26 · [post original](https://x.com/TeksEdge/status/2125831919267172794) · ❤ 1148 · 🔖 1598

## Resumo
Segundo o autor, o Hugging Face foi além de um adapter LoRA de 300MB e combinou 3 adapters de agentes de código em um super-adapter único de 956MB sobre o Qwen3.8-27B, funcionando no OpenCode, Pi e Hermes Agent. No SWE-bench Pro com thinking ligado, o modelo original fez 47,1% e com o super-adapter 66,7%, com 31% menos tool calls nas tarefas que ambos resolveram. O merge combinou três LoRAs treinados com RL num único adapter de rank 96, sem treino adicional, sob licença Apache 2.0, com GGUF disponível para llama.cpp. O autor ressalva que os benchmarks são avaliações BF16 do próprio Hugging Face, não desempenho verificado em llama.cpp.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** alta

## Texto original
> So, recall that 300MB LoRA adapter that made Qwen3.8-27B dramatically better at coding?
>
> Hugging Face went even further.
>
> They combined 3x coding-agent adapters into one 956MB super adapter.
>
> The adapter works across these agent harnesses ...
> 🟢 OpenCode
> 🟢 Pi
> 🟢 Hermes Agent
>
> Look at OpenCode on SWE-bench Pro (hardest 51 tasks), with thinking ENABLED:
> 🧠 Original Qwen3.8-27B → 47.1%
> 🔥 With super-adapter → 66.7% 👈
>
> And 31% fewer tool calls on tasks both versions solved.
>
> Across all six harness/benchmark combinations, Hugging Face reports:
>
> 🔥 Average pass@1 → 55.5% to 63.5%
> 🔥 19–48% fewer tool calls with thinking enabled
>
> How? They took three separately RL-trained LoRAs and combined their weight updates into one rank-96 adapter.
>
> No additional training required for the merge.
> 💾 Adapter → ~956MB
> 🧠 Base model → Qwen3.8-27B
> 🔓 Apache 2.0
> 💻 GGUF available for llama.cpp
>
> One important distinction. In my original OpenCode post measured the specialist adapter with thinking OFF. These new super-adapter results use thinking ON.
>
> The benchmarks are Hugging Face's own BF16 evaluations, not verified llama.cpp performance.
>
> And the team has now released a separate thinking-optimized Pi adapter that reports roughly 35–42% fewer generated tokens on shared solved tasks.
>
> Links in reply

---
Mapa: [Modelos pequenos e LLM local](../../Mapas/modelos-pequenos-e-local.md) · [Início](../../README.md)
