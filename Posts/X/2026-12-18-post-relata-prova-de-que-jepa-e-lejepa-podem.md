---
titulo: "Post relata prova de que JEPA e LeJEPA podem descartar informação"
autor: "@NFT_Chen"
rede: X
data: 2026-12-18
area: multimodal-e-mundo
url: https://x.com/NFT_Chen/status/2133879739123478706
tags: [post, rede/x, area/multimodal-e-mundo, tema/modelo-de-mundo, tema/teoria, tema/prova-formal, tema/lean]
---
# Post relata prova de que JEPA e LeJEPA podem descartar informação

**@NFT_Chen** · X · 2026-12-18 · [post original](https://x.com/NFT_Chen/status/2133879739123478706)

## Resumo
Um post em chinês relata um artigo da ECNU e da PearsEVO, com oito teoremas e dois contraexemplos, segundo o qual JEPA e LeJEPA podem descartar informação crítica em todo ótimo global. O post diz que, num cenário com fundo previsível e rótulo da tarefa, a entrada bruta tem 99% de acurácia, mas o código ótimo do JEPA cai para 1%, como um chute. Também afirma que as provas em Lean 4 e os links do arXiv e do GitHub foram liberados.

## Trecho original
> 💥好家伙！抢跑表征王孙俊涵，居然用数学找出了JEPA的根本性缺陷！并且把数学证明Lean 4直接开源了！
>
> 就在孙俊涵12月13日高调宣称“I’ve completely solved JEPA” 的几天后。
>
> 华东师大和PearsEVO最新甩出一篇硬核论文，用八个定理+两个反例，其中就包括孙俊涵自己的SADL，从数学上证明：JEPA和LeJEPA在每一个全局最优上都可能彻底丢弃关键信息，方向完全相反，而且证明已经开源。
>
> 论文核心发现：
> 作者构造了一个简单但致命的场景：画面有两个独立变化的因素“背景”，变化慢、更容易预测和真正要预测的“任务标签”。
>
> 原始输入能做到99%准确率，但JEPA/LeJEPA的每一个全局最优表示，准确率却只剩1%，等于是瞎猜。
>
> 具体成果：
> 1️⃣所有全局最优都只留背景、扔掉任务：无论是白化标量自预测JEPA，还是带SIGReg的LeJEPA，最优编码器都与任务变量完全独立。输入99% → […]

---
Mapa: [Multimodal, voz, vídeo e modelos de mundo](../../Mapas/multimodal-e-mundo.md) · [Início](../../README.md)
