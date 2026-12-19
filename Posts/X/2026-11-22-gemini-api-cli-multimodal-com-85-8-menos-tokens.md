---
titulo: "gemini-api-cli: multimodal com 85,8% menos tokens"
autor: "@don_tech1"
rede: X
data: 2026-11-22
area: codigo
url: https://x.com/don_tech1/status/2124630542738202805
veredito: não verificado
tags: [post, rede/x, area/codigo, tema/codigo, veredito/nao-verificado, relevancia/media]
---
# gemini-api-cli: multimodal com 85,8% menos tokens

**@don_tech1** · 2026-11-22 · [post original](https://x.com/don_tech1/status/2124630542738202805) · ❤ 2983 · 🔖 5010

## Resumo
Post em chinês apresenta o gemini-api-cli (Go, sem dependências) e uma skill oficial para agentes gerarem imagens, vídeos, TTS e transcrições via terminal, em vez de MCP. Afirma 85,8% menos tokens e quase 2x de velocidade em teste de engenheiros do DeepMind; a fonte do teste não é linkada e as respostas mostram confusão entre gemini-cli e gemini-api-cli.

## Avaliação
- **Veredito:** não verificado — Número de economia de tokens sem fonte; respostas questionam qual ferramenta é qual.
- **Relevância:** média
- **Próximo passo:** Reproduzir a mesma tarefa multimodal no terminal, com e sem o CLI, e medir tokens e tempo antes de adotar.

## Texto original
> 如果你正用 Gemini 4 Neon，强烈建议给你的 Agent 装一个 Google 官方刚开源的小工具：gemini-api-cli。
>
> 这个新出的 google-gemini/gemini-api-cli（命令叫 gemini-api）是一个零依赖的 Go 单文件，专门给你的 AI Agent 当“多模态外挂”用的。
>
> 装上它、配个 API Key、再装上官方的 gemini-api-cli Skill，你的编程 Agent 直接就能在终端里干这些活：
>
> - 一句话生图、改图（Nano Banana）、生视频（Veo）
> - 合成多角色语音（TTS）、生成纯音乐配乐（Lyria）
> - 分析本地 PDF、图片 OCR、甚至直接丢个 YouTube 链接让它看
> - 音视频直接转带时间戳的 SRT 字幕，还能拉起后台 Deep Research
>
> 最有意思的是 Google DeepMind 工程师自己跑的实测数据：
>
> 以前让 Agent 调多模态能力，它得自己猜模型名、写临时 Python 脚本或拼 curl，动不动还把一堆 Base64 塞进上下文撑爆窗口。
>
> 换成这个 CLI + Skill 后，文件直接写进硬盘，终端只吐一个文件路径：
>
> 实测平均省了 85.8% 的 Token，跑完快了接近 2 倍。
>
> 也不用折腾常驻后台的 MCP 服务，不用配运行环境，原生自带 --help、--schema 和 --dry-run，Agent 拿起来就会用。
>
> 做全栈或者独立开发，一边写代码一边顺手让 Agent 把页面配图、音效、演示视频全部完成。
>
> 项目地址：https://github.com/google-gemini/gemini-api-cli
> 官方 Skill：https://github.com/google-gemini/gemini-skills

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
