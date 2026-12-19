---
titulo: "NVIDIA: contexto longo custa caro; compactação resolve"
autor: "@Sumanth_077"
rede: X
data: 2026-11-21
area: memoria-rag-contexto
url: https://x.com/Sumanth_077/status/2124128730218176985
veredito: não verificado
tags: [post, rede/x, area/memoria-rag-contexto, tema/compressao-de-contexto, tema/harness, veredito/nao-verificado, relevancia/alta]
---
# NVIDIA: contexto longo custa caro; compactação resolve

**@Sumanth_077** · 2026-11-21 · [post original](https://x.com/Sumanth_077/status/2124128730218176985) · ❤ 536 · 🔖 623

## Resumo
Post de Sumanth_077 resume um paper da NVIDIA: de 16K para 256K de contexto, o custo por token gerado sobe 3,6x (GLM 5.2), 5,6x (Kimi K2.6) e 7x (Qwen 3 Coder Next). A alternativa é compactação frequente do estado da tarefa; o paper também propõe Single-Action Compaction, que preservou SWE-bench Verified no Opus 4.5 e melhorou o Terminal-Bench.

## Avaliação
- **Veredito:** não verificado — Números de paper sem verificação, mas a tese é plausível.
- **Relevância:** alta
- **Próximo passo:** Ler o paper e comparar a compactação de contexto com o Single-Action Compaction (custo por token e acurácia).

## Texto original
> You don't need long context!
>
> NVIDIA researchers just published a paper questioning whether LLMs actually need huge context windows for long-running tasks.
>
> The problem is that longer context is expensive.
>
> As the context grows, every new token gets slower to generate, uses more memory, and costs more to serve.
>
> In their measurements, going from a 16K to 256K context increased the cost per generated token by 3.6× for GLM 5.2, 5.6× for Kimi K2.6, and 7× for Qwen 3 Coder Next.
>
> Their alternative is frequent context compaction.
>
> Instead of carrying the entire conversation history through a long agent run, you keep a compact representation of the current task state and start a new context when needed.
>
> For long documents, they use a similar idea: keep the documents outside the context and let the agent selectively read the parts it needs rather than loading everything at once.
>
> They test this across software engineering, terminal tasks, tool use, retrieval, and long-document reasoning.
>
> And the results are pretty interesting.
>
> On long-horizon tasks, frequent compaction generally maintained or even improved task accuracy compared with keeping the full history.
>
> They pushed this even further with Single-Action Compaction.
>
> The model takes one action, observes the result, updates a compact semantic state, and then the entire conversation is discarded before the next action.
>
> On Claude Opus 4.5, this preserved SWE-bench Verified performance and improved Terminal-Bench.
>
> On GPT 5.6 Sol, the accuracy drop was only a few percentage points, while the median peak live context stayed around 7–9K tokens.
>
> The paper takes this idea further and proposes Semantic State Space Models.
>
> Instead of maintaining an ever-growing conversation history, the model carries a compact natural-language state between turns containing the information needed to continue the task.
>
> This feels especially relevant for long-running agents.
>
> You may not need to keep hundreds of thousands of tokens alive throughout the entire run. Keep the current state, retrieve what you need, compact aggressively, and continue.
>
> I've shared the paper below!

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
