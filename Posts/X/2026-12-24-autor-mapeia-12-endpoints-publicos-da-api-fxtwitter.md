---
titulo: "Autor mapeia 12 endpoints públicos da API fxtwitter para agentes"
autor: "@voidJan"
rede: X
data: 2026-12-24
area: agentes
url: https://x.com/voidJan/status/2135702888450052593
tags: [post, rede/x, area/agentes, tema/ferramentas, tema/agentes, tema/web, tema/mcp, tema/dados]
---
# Autor mapeia 12 endpoints públicos da API fxtwitter para agentes

**@voidJan** · X · 2026-12-24 · [post original](https://x.com/voidJan/status/2135702888450052593)

## Resumo
O post relata testes práticos de 12 interfaces gratuitas da API fxtwitter, sem login nem chave, com limite de 1.000 requisições por IP por minuto e resposta JSON em cerca de 0,5 s. O autor descreve endpoints para posts, artigos longos, perfis, threads e tópicos, e nota que usar UA de navegador é bloqueado enquanto um UA customizado funciona; a busca estaria com erro 503.

## Trecho original
> 卧槽 ！终于可以实现X抓帖子自由了！！
> 刚把开源免费的 fxtwitter API 12 个接口全实测了一遍
> 免登录、免 Key、不开浏览器
> 每 IP 每分钟 1000 次额度，0.5 秒出全量 JSON
> 不少人还以为它只能看单条推文，拉主页会 404
> 其实 v2 接口早就全通了：
> 1. 抓单条和万字 X Article
> 实测拉 1.7 万字英文长文不到 1 秒
> 连引用里的外语长文都能一次吐干净，浏览数和收藏数全带
> 2. 扒博主主页和整条串文
> /2/profile/用户名/statuses 分页拉推文
> /2/profile/用户名/articles 拉全部长文
> /2/thread/帖子ID 展开整条串文，热搜也能拉
> 实测踩出的两个坑：
> 1、别用 Mozilla/5.0 这种浏览器 UA，直接被拦
> 随便改个自定义 UA 比如 MyBot/1.0 立刻 200 秒过
> 2、另外搜索接口目前 503 […]

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
