---
titulo: "SFT, DPO e RLVR explicados pelas formas de supervisão"
autor: "@_avichawla"
rede: X
data: 2026-10-14
area: pos-treino-e-rl
url: https://x.com/_avichawla/status/2110283567729352736
tags: [post, rede/x, area/pos-treino-e-rl, tema/instrucao, tema/dpo, tema/rl, tema/recompensa]
---
# SFT, DPO e RLVR explicados pelas formas de supervisão

**@_avichawla** · X · 2026-10-14 · [post original](https://x.com/_avichawla/status/2110283567729352736)

## Resumo
O autor compara três formas de customizar um LLM usando um problema de matemática com resposta conhecida. SFT precisa do prompt e de uma completion ideal, e funciona bem quando já existem boas respostas, com o custo de escrever e validar uma para cada prompt. DPO precisa de uma resposta preferida e uma rejeitada para o mesmo prompt, sem modelo de recompensa separado, útil quando comparar é mais fácil que escrever do zero. RLVR precisa do prompt, da resposta de referência e de um verificador programático: o modelo amostra soluções e o verifier dá a recompensa, com o GRPO comparando recompensas dentro do grupo.

## Trecho original
> SFT vs. DPO vs. RLVR, clearly explained:
>
> All three methods customize an LLM, but they learn from different forms of supervision.
>
> Consider a math problem with a known answer.
>
> 1) Supervised fine-tuning
>
> SFT needs the prompt and an ideal completion. The model learns to reproduce that response.
>
> It works well when high-quality responses already exist. The expensive part is writing and validating one for every […]

---
Mapa: [Pós-treino, RL e alinhamento](../../Mapas/pos-treino-e-rl.md) · [Início](../../README.md)
