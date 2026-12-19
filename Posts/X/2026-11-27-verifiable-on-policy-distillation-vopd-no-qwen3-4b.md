---
titulo: "Verifiable On-Policy Distillation (VOPD) no Qwen3-4B/1,7B"
autor: "@askalphaxiv"
rede: X
data: 2026-11-27
area: raciocinio
url: https://x.com/askalphaxiv/status/2126149012806132182
veredito: credível com ressalvas
tags: [post, rede/x, area/raciocinio, tema/raciocinio, veredito/credivel-com-ressalvas, relevancia/alta]
---
# Verifiable On-Policy Distillation (VOPD) no Qwen3-4B/1,7B

**@askalphaxiv** · 2026-11-27 · [post original](https://x.com/askalphaxiv/status/2126149012806132182) · ❤ 210 · 🔖 179

## Resumo
Segundo o paper, o VOPD usa resultados verificados para ajustar quanto o aluno segue o professor, transformando recompensas esparsas do RL em sinais densos de treino. Em oito benchmarks de matemática, ele melhora a acurácia média de 64.71% para 66.38% sobre a destilação convencional no Qwen3-4B, e de 50.88% para 53.32% ao destilar para o modelo menor de 1.7B.

## Avaliação
- **Veredito:** credível com ressalvas — Fonte primária plausível (paper/lab/repo oficial); números ainda dependem da fonte.
- **Relevância:** alta

## Texto original
> "Verifiable On-Policy Distillation"
>
> RL provides reliable rewards but only for sampled responses, while on-policy distillation provides feedback across all possible next tokens without knowing whether the teacher's preferences actually lead to correct answers.
>
> So this paper proposes Verifiable On-Policy Distillation (VOPD), which uses verified outcomes to adjust how strongly the student follows its teacher, making sparse rewards into dense training signals.
>
> Across eight math benchmarks, VOPD improves average accuracy from 64.71% to 66.38% over conventional distillation on Qwen3-4B, and from 50.88% to 53.32% when distilling into a smaller 1.7B model.
>
> https://www.alphaxiv.org/abs/2611.30325

---
Mapa: [Raciocínio e computação em tempo de teste](../../Mapas/raciocinio.md) · [Início](../../README.md)
