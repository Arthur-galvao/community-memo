---
titulo: "Dataset aberto reúne 10.051 traces verificadas para small models"
autor: "@NFT_Chen"
rede: X
data: 2026-12-25
area: pretreino-e-dados
url: https://x.com/NFT_Chen/status/2136366600790196601
tags: [post, rede/x, area/pretreino-e-dados, tema/dados, tema/dados-sinteticos, tema/raciocinio, tema/destilacao, tema/pesos-abertos]
---
# Dataset aberto reúne 10.051 traces verificadas para small models

**@NFT_Chen** · X · 2026-12-25 · [post original](https://x.com/NFT_Chen/status/2136366600790196601)

## Resumo
O post divulga um dataset open-source sob licença MIT com 10.051 trilhas professor-aluno verificadas por programa, geradas por mais de 100 agentes em paralelo ao longo de 275 horas e 2,3 mil chamadas a modelos frontier. Segundo o autor, 97,4% trazem cadeia de raciocínio completa, há 1.064 pares DPO e 2.084 rollouts GRPO, com descontaminação por 13-gram; em teste interno, o Inkling-2-mini teria subido de 65% para 84%.

## Trecho original
> 🫨无敌！用100+ agents 并行、花费275 小时和2.3 万次调用蒸馏Fable 5.2 + Opus 5.5 + Gemini 4 Neon！把最硬任务上的完整推理轨迹全部榨出来！专为小模型后训练打造的开源数据集，MIT 协议，直接可用！
> 作者利用周末生成了 10,051 条程序验证过的 teacher-to-student traces，专门给小模型做 SFT / DPO / GRPO。
> 关键亮点
> 🔹97.4% 带完整 推理轨迹（Gemini 全量未摘要 raw CoT）
> 🔹覆盖 AI/ML 研究（30.4%）、SWE、竞赛数学（17.5%）、GPU Kernels（14.3%）、网络安全（5.3%）、低幻觉/长上下文校准等硬核领域
> 🔹含 1,064 条 DPO 偏好对 + 2,084 条 GRPO rollout（带 reward/advantage）
> 🔹13-gram 去污染，与 […]

---
Mapa: [Pré-treino, dados e escala](../../Mapas/pretreino-e-dados.md) · [Início](../../README.md)
