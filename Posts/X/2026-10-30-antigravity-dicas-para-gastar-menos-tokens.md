---
titulo: "Antigravity: dicas para gastar menos tokens"
autor: "@EdwinCh43136084"
rede: X
data: 2026-10-30
area: codigo
url: https://x.com/EdwinCh43136084/status/2116024780566454458
veredito: credível com ressalvas
tags: [post, rede/x, area/codigo, tema/codigo, veredito/credivel-com-ressalvas, relevancia/media]
---
# Antigravity: dicas para gastar menos tokens

**@EdwinCh43136084** · 2026-10-30 · [post original](https://x.com/EdwinCh43136084/status/2116024780566454458) · ❤ 224 · 🔖 266

## Resumo
EdwinCh43136084 (post em chinês) recomenda desligar Chrome DevTools e a orientação de web moderna no Gemini.md, e pedir que o agente não rode verificações no browser nem refaça cálculos de pixel no Thinking. Segundo o autor, isso reduz desperdício de tokens.

## Avaliação
- **Veredito:** credível com ressalvas — Dica operacional prática; o trade-off é perder a verificação automática no browser.
- **Relevância:** média
- **Próximo passo:** Testar no Antigravity medindo tokens antes e depois; manter a verificação de UI quando ela for necessária.

## Texto original
> 🚨antigravity使用技巧分享：
>
> 设置后你的antigravity效率会得到巨大提升
> token效率会提高（减少了token浪费）
> 多轮雷霆大思考的触发概率会大幅降低。
>
> 关掉Chrome DevTools和modern Web guidance，然后在Gemini.md全局规则增加这句话：
> 1. 修改代码后直接交还控制权，不要自动运行验证脚本或浏览器检查；
> 2. 处理 UI 像素、窗口坐标（如带小数点的缩放值）时直接取整输出，严禁在 Thinking 阶段反复多轮验算。
>
> 原因就是，Chrome devtools会在后台自动多轮验证，绝大多数都是因为 Agent 试图连接 Chrome 调试端口（CDP）超时或等不到页面渲染回调，然后导WebSocket 挂死，然后整个对话就挂掉或不断思考。

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
