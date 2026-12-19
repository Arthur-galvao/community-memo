---
titulo: "Magnitude: NVMe como VRAM, 180B em MacBook 64G a 56 tok/s"
autor: "@mingzi206"
rede: X
data: 2026-12-06
area: modelos-pequenos-e-local
url: https://x.com/mingzi206/status/2129494164484288538
veredito: hype
tags: [post, rede/x, area/modelos-pequenos-e-local, tema/on-device, tema/quantizacao, veredito/hype, relevancia/media]
---
# Magnitude: NVMe como VRAM, 180B em MacBook 64G a 56 tok/s

**@mingzi206** · 2026-12-06 · [post original](https://x.com/mingzi206/status/2129494164484288538) · ❤ 4606 · 🔖 6559

## Resumo
Segundo o autor, o motor de código aberto Magnitude, escrito em Rust e licenciado sob Apache 2.0, usa o NVMe como extensão da VRAM: mantém os parâmetros mais usados na GPU e busca os demais no SSD, com leitura apenas, sem gravações. O texto afirma que um MacBook de 64G roda um modelo de 180B a 56 tok/s, pois só cerca de 3% dos parâmetros são usados por token gerado. Ele diz ainda que o Magnitude funciona em Mac, GPUs NVIDIA e AMD e até só com CPU, com app desktop, CLI e Docker, e se conecta a ferramentas de código como Claude Code, Codex, OpenCode e Cline.

## Avaliação
- **Veredito:** hype — Números/claims extraordinários sem fonte primária verificável no post; tratar como hype até reproduzir.
- **Relevância:** média

## Texto original
> GitHub 老哥这下直接把 NVMe 固态硬盘干成显存使了！
>
> 不用堆显存、不用买十几万工作站，一台 64G MacBook 硬吞 180B 大模型，没卡死不说，还直接飙到 56 tok/s。这个用 Rust 写的开源引擎叫 Magnitude，直接把“显存塞不下就跑不动”的老规矩给砸了。
>
> 现在的 180B 大模型每次吐字只有 3% 的参数在干活，剩下 97% 纯属占着显存吃白饭。以前的引擎非要整个硬往显存里塞，活活把机器憋爆，Magnitude 直接一刀切开，把最常用的热参数锁进显存，其余全甩给 NVMe 固态。GPU 算这一步的时候，它提前偷看下一步要用的参数，绕过系统底层直接从固态拉数据，全程只读零写入，既不掉速也不伤硬盘寿命。
>
> 它也不挑硬件，Mac、N 卡、A 卡甚至纯 CPU 都通吃，桌面端、CLI 和 Docker 全给齐了。装完自动测一遍机器，下几十 G 模型前就能先算出你这台电脑能跑多快，不用敲一堆命令，点一下直接接上 Claude Code、Codex、OpenCode 和 Cline。
>
> 以前本地跑大模型拼的是十几万的顶配显卡，现在谁的 NVMe 固态快谁就是大爷。Apache 2.0 全免费开源，手里有快盘的兄弟直接冲。

---
Mapa: [Modelos pequenos e LLM local](../../Mapas/modelos-pequenos-e-local.md) · [Início](../../README.md)
