---
titulo: "FloMoT usa difusão contínua sem verificação autorregressiva"
autor: "@xxxdemo9"
rede: X
data: 2026-12-25
area: arquiteturas
url: https://x.com/xxxdemo9/status/2136421828696342885
tags: [post, rede/x, area/arquiteturas, tema/difusao, tema/codigo, tema/matematica, tema/raciocinio, tema/decodificacao-especulativa]
---
# FloMoT usa difusão contínua sem verificação autorregressiva

**@xxxdemo9** · X · 2026-12-25 · [post original](https://x.com/xxxdemo9/status/2136421828696342885)

## Resumo
O post apresenta o FloMoT, modelo de linguagem por difusão contínua desenvolvido por instituições chinesas, com arquitetura de dois fluxos que transforma o Qwen3-0.6B num codificador de prefixo causal mais um Transformer de denoising independente, em blocos de tamanho 64. Sem verificação autorregressiva, o autor relata 52,44% pass@1 no HumanEval e 78,85% no GSM8K, contra 50,61% e 78,01% do Qwen-SFT.

## Trecho original
> FloMoT（arXiv:2612.40371）：北大、港中深、小红书 Dots Studio 等联手提出连续扩散语言模型，证明不用自回归（AR）验证，也能在代码和数学推理上打赢同规模 GPT 基线：
> 1. 双流架构：把 Qwen3-0.6B 改造成因果前缀编码器 + 独立去噪 Transformer，按块（B=64）联合去噪多个连续 token 表示，让前后词在落盘前互相修正；
> 2. 推理策略 IAC：不靠 NTP 头校验，只看去噪轨迹置信度决定先提交多少 token，其余重生成；
> 3. 硬核成绩：纯无验证条件下，FloMoT + IAC 在 HumanEval 拿到 52.44% pass@1、GSM8K 拿到 78.85%，双双超过用同样数据微调的 Qwen-SFT（50.61% / 78.01%）；
> 4. 兼职投机解码草稿器：块大小 64、10 步去噪下，严格贪婪验证平均每轮接受 15.97/13.98 个 […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
