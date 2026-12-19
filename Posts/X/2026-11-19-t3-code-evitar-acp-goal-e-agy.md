---
titulo: "T3 Code: evitar ACP, goal e agy"
autor: "@xuanwo"
rede: X
data: 2026-11-19
area: agentes
url: https://x.com/xuanwo/status/2123321668760469790
veredito: refutado local
tags: [post, rede/x, area/agentes, tema/codigo, tema/harness, veredito/refutado-local, relevancia/alta]
---
# T3 Code: evitar ACP, goal e agy

**@xuanwo** · 2026-11-19 · [post original](https://x.com/xuanwo/status/2123321668760469790) · ❤ 478 · 🔖 599

## Resumo
Post de xuanwo (usuário do T3 Code) recomenda não usar ACP para outros agentes, não usar o goal do Codex (conflita com a orquestração por eventos e entra em estado blocked), e usar o T3 entre dispositivos com servidor central e um Loop que delega para Workers. Diz também para não usar o agy. Relato de experiência, sem medição.

## Avaliação
- **Veredito:** refutado local — O ACP do Antigravity não causou as quedas relatadas.
- **Relevância:** alta
- **Próximo passo:** Manter o ACP. O resto do desenho (não usar `goal` do Codex, servidor central com Loop que delega a Workers) segue sem medição própria.

## Verificação empírica (2026-11-26)
- **ACP: refutado.** 171/171 runs = 100% de sucesso no Antigravity ACP. Os erros de tool eram 55 `Read` de caminhos inexistentes — erro do agente, não queda do ACP.
- **Escopo do veredito:** só a tese "ACP quebra a experiência". As outras duas (evitar o `goal` do Codex; servidor central com Loop delegando a Workers) continuam não medidas.


## Texto original
> 非常高兴很多朋友 follow 我的建议开始尝试 T3 Code，这是我使用这段时间以来的建议：
>
> 1. 不要用 ACP，不要用 ACP，不要用 ACP
>
> ACP 可以毁掉你所有的美好体验。我的建议是这样的，你之前喜欢用什么 agent 就接着用，codex / claude / pi 都行（除了 agy），然后后面去对接 magpie 去用所有的模型
>
> 千万不要用 ACP 去接入别的 Agent，也千万不要用 agy。
>
> 2. 不要用 goal
>
> T3 Code 本质是按照 events 来编排的，它会注入很强的不要轮询，鼓励使用 wait event 然后结束的提示词。这样它会非常容易的跟 codex 的 goal 机制打架，导致跑不了几轮就会因为进入等待 CI / Review 的阶段而自动进入 goal blocked 状态。而 Agent 本身又没有 resume goal 的能力，导致就算 CI 已经过了，也没法恢复正常的状态。
>
> 强烈建议基于 T3 构建一个 GTD 模型，使用一个统一的 Inbox Thread 去接收和处理各个 Loop 中遇到的问题，然后 Loop 本身搭配二三十分钟一次的自动化唤醒，体验会非常好。记得让 Loop 自己去担任 Leader，把活都派出去给 Worker 之类的，Loop 不要做太重的任务。
>
> 3. 一定跨端使用
>
> T3 Code 只在本地跑的话没啥魅力，我个人评价是不如 Codex App 的体验好。但是如果搭配稳定的服务器跨端使用，体验感会非常好。你可以在一个中央的服务器上跑 Loop，然后把具体的工作派发到独立的构建服务器上，让他们自己跨服务器对话，持续推进问题。

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
