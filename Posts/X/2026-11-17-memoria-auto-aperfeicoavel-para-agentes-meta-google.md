---
titulo: "Memória auto-aperfeiçoável para agentes (Meta/Google)"
autor: "@omarsar0"
rede: X
data: 2026-11-17
area: memoria-rag-contexto
url: https://x.com/omarsar0/status/2122817030277509231
veredito: credível
tags: [post, rede/x, area/memoria-rag-contexto, tema/memoria, veredito/credivel, relevancia/alta]
---
# Memória auto-aperfeiçoável para agentes (Meta/Google)

**@omarsar0** · 2026-11-17 · [post original](https://x.com/omarsar0/status/2122817030277509231) · ❤ 847 · 🔖 1359

## Resumo
Thread do omarsar0 sobre memória que se auto-aperfeiçoa em agentes de aprendizado contínuo, citando dois papers da semana (Meta e Google). Segundo o post, o Meta deixa o modelo projetar seus próprios hábitos de memória e os treina nos pesos. SoMem e MemCredit batem com os abstracts; RIME e a parte Google não foram encontrados.

## Avaliação
- **Veredito:** credível — Veredito atualizado: origem Meta confirmada; RIME não achado.
- **Relevância:** alta
- **Próximo passo:** Comparar SoMem e MemCredit com um sistema de memória já existente antes de adotar a ideia de treinar hábitos de memória nos pesos.

## Texto original
> Highly recommended read.
>
> Self-improving memory is starting to look like an important component for continual-learning agents.
>
> So pay close attention to this research direction if you are studying recursive self-improvement.
>
> Just last week, I featured a few papers on the topic, and this week both Meta and Google published on it.
>
> (find more references towards the end)
>
> Meta lets a model design its own memory habits.
>
> Then they train those habits into the model weights.
>
> The goal is to allow the system to learn the memory design (what to memorize, how to memorize, and what to recall).
>
> This work is actually in the same vein as RIME, which I wrote some notes on last week: https://x.com/omarsar0/status/2121335666457944226
>
> Meta first searches for better memory instructions (prompts the model to rewrite itself), then fine-tunes the model (SFT with LoRA) on runs that used the best ones.
>
> RIME, on the other hand, skips the search and uses RL to train one model to solve tasks and write memories, rewarding notes that help on later tasks. It also trains the model to explore so it collects useful information.
>
> Different ways to address the problem.
>
> More useful links below:
>
> Google Self-Improving Memory for Continual Learning - https://x.com/omarsar0/status/2122701047118635485
>
> How to Train Memory Writing for Continual Learning - https://x.com/omarsar0/status/2121335666457944226
>
> Can LLM Agents Organize Their Own Memory - https://x.com/omarsar0/status/2120888604402815485
>
> Continual-ARC - https://x.com/omarsar0/status/2120638750740844672
>
> Adaptive Memory Selection for LLM Agents - https://x.com/omarsar0/status/2118715786152001580
>
> MemCredit - https://x.com/omarsar0/status/2121610612040220832

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
