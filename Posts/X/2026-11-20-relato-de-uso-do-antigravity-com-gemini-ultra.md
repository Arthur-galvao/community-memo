---
titulo: "Relato de uso do Antigravity com Gemini Ultra"
autor: "@SimonT242613"
rede: X
data: 2026-11-20
area: codigo
url: https://x.com/SimonT242613/status/2123753724367826978
veredito: não verificado
tags: [post, rede/x, area/codigo, tema/codigo, veredito/nao-verificado, relevancia/media]
---
# Relato de uso do Antigravity com Gemini Ultra

**@SimonT242613** · 2026-11-20 · [post original](https://x.com/SimonT242613/status/2123753724367826978) · ❤ 767 · 🔖 1250

## Resumo
Relato em chinês de SimonT242613: o Antigravity fica lento com o contexto longo e com proxy TUN (sugere HTTP_PROXY explícito), não reporta progresso enquanto trabalha (sugere regras no AGENTS.md), e o swarm e a cota do Ultra aparecem como vantagens. É experiência pessoal, sem medição.

## Avaliação
- **Veredito:** não verificado — Relato pessoal; útil como checklist, não como fato.
- **Relevância:** média
- **Próximo passo:** Testar HTTP_PROXY explícito em vez de proxy TUN e adicionar ao arquivo de instruções do agente uma regra para reportar progresso em tarefas longas.

## Texto original
> 昨晚刚开了 Gemini Ultra，从 Codex 和 Claude Code 切过来高强度用了一阵 Anti-gravity，分享几点热乎的真实体感。
>
> 看推上大家都在抱怨 Anti-gravity 不好用，缓存的事先不说，单看底子里这个 Gemini 4 Neon 模型，其实非常聪明。主要聊几个实际用下来的痛点和解决办法：
>
> 1. 越跑越慢，每次新指令都要干等 1 分钟？
> 头几轮执行命令明明挺快的，但多跑几轮之后就会发现，干活速度越来越慢。虽然不影响最终交付的质量，但每次下新指令，它都得先在那里 working 大概 1 分钟才吐出第一条回复，体感非常拖沓。
>
> 排查下来基本就两个原因：
> 一是代理模式没配对。Anti-gravity 底层进程对虚拟网卡（TUN 网关）和普通系统代理挺挑剔的，走虚拟网关很容易碰到流式响应缓冲卡顿或者反复切换重连；相比折腾网关，直接给它显式走 HTTP 代理（配置 HTTP_PROXY）会顺畅很多。
> 二是上下文太长了。排除了网络还是慢，大概率是剩余的上下文窗口已经很小了。每次执行新命令，它都得背着巨大的历史上下文先重读一遍，启动自然就慢了。
>
> 2. 只会闷头干活，全程“不会说话”
> 这点跟用 Claude Code 或 Codex 的感觉完全相反。你下完指令，它中间没有任何反馈，马上就开始吭哧吭哧闷头干，直到最后干完了才甩出一连串汇报。平时还好，一旦跑长程任务，它一条消息都不回，看着真的很心慌，完全不知道任务推进到哪一步了。
>
> 提一个治标不治本、但能改善 80% 体验的办法：直接用 /learn 命令给它立规矩，让它写进长期合作的 AGENTS.md 或者 harness 里：
> - 先用最简单的句子快速响应、承接需求，弄清楚我到底想要什么再动手；
> - 承接之后，用简单的语言快速讲清楚接下来准备怎么做，再开始施工；
> - 施工过程中如果有进展或下一步方向，及时总结汇报，别耽误手头继续干活就行；
> - 到最后收工时，再给一份完整的交付汇报。
>
> 把网络/上下文和这套沟通规矩调顺之后，基本就算比较可用了。
>
> 3. 多线程并发怎么配
> 如果想快速做多线程开发，很推荐用 Orchestrator (Neon) 当总调度，再配合 swarm 插件拉起一支队伍。它自带的 swarm board（记事板）可以统一分配和调度队列，用下来挺稳的。尤其开了 Ultra 会员之后，还能直接调 Claude 模型加进队列里一起干活，速度很快，还是比较靠谱的。
>
> 4. 省额度 + 提速技巧：Gemini 客户端挂自建 MCP（附避坑）
> 现在的 Gemini 客户端已经支持配置自己的 MCP 工具了。只要你的 MCP 足够完善，它完全可以直接操作你的本地软件——比如我自己让它做设计稿，实测响应速度其实比 Anti-gravity 还要快。
>
> 不过这里有个必踩的坑：Gemini 的 MCP 有单次工具调用的超时限制，一旦单步跑太久就会直接超时报错、抛异常。所以用之前一定要跟 Agent 交代好，不能长时间硬跑，必须把大任务拆碎，分步调用 MCP 去执行。
>
> 另外，Gemini 和 Anti-gravity 的额度是分开独立计算的（官方支持的玩法）。等 Anti-gravity 额度见底了，切去 Gemini 挂着 MCP 分步干活，还能接着帮你顶不少工作量。

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
