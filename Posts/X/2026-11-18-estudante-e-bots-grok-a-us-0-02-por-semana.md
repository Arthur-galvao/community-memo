---
titulo: "Estudante e bots Grok a US$0,02 por semana"
autor: "@simplifyinAI"
rede: X
data: 2026-11-18
area: memoria-rag-contexto
url: https://x.com/simplifyinAI/status/2122869119586607258
veredito: não verificado
tags: [post, rede/x, area/memoria-rag-contexto, tema/compressao-de-contexto, tema/harness, veredito/nao-verificado, relevancia/media]
---
# Estudante e bots Grok a US$0,02 por semana

**@simplifyinAI** · 2026-11-18 · [post original](https://x.com/simplifyinAI/status/2122869119586607258) · ❤ 140 · 🔖 287

## Resumo
Post de simplifyinAI relata um estudante de 16 anos que roda 300 bots Grok a US$0,02 por bot por semana, com 20 repositórios no GitHub (reais). O custo não tem fonte e o post é funil para assinatura de newsletter. LLMLingua e RTK são úteis para contexto curto.

## Avaliação
- **Veredito:** não verificado — Custo sem fonte; os repositórios existem, mas o caso é relato sem dados.
- **Relevância:** média
- **Próximo passo:** Testar LLMLingua ou RTK num prompt longo e medir tokens antes e depois, sem assumir o custo citado no post.

## Texto original
> damn, this is smart.
>
> a 16-year-old CS student in China reportedly got 300 Grok bots running for under $0.02 per bot per week.
>
> his estimate for running the same swarm without those changes? $4,500 a week.
>
> he cut status checks that rarely found anything, stopped loading full chat histories and capped retries. most bots now sit idle until there’s work to do.
>
> here are the 20 GitHub repos behind the setup:
>
> 1. MarkItDown
> turn PDFs, Office files and HTML into Markdown before the model reads them.
> https://github.com/microsoft/markitdown
>
> 2. LLMLingua
> shrink long prompts while keeping the facts and constraints the task needs.
> https://github.com/microsoft/llmlingua
>
> 3. Firecrawl
> pull web pages as Markdown or structured data, then keep the fields you need.
> https://github.com/firecrawl/firecrawl
>
> 4. RTK
> trim repetitive terminal output before it fills the model’s context.
> https://github.com/rtk-ai/rtk
>
> 5. Chonkie
> split long docs so the bot can fetch the relevant passage and skip the rest.
> https://github.com/feyninc/chonkie
>
> 6. FlagEmbedding
> rerank retrieved passages so the strongest evidence goes into the prompt.
> https://github.com/flagopen/flagembedding
>
> 7. Mem0
> save useful facts across runs and pull them back when a task needs them.
> https://github.com/mem0ai/mem0
>
> 8. Prefect
> reuse finished task results when the configured inputs match.
> https://github.com/prefecthq/prefect
>
> 9. GPTCache
> reuse answers to similar requests, with rules for matching and freshness.
> https://github.com/zilliztech/gptcache
>
> 10. Graphiti
> store changing facts in a searchable graph and fetch what matters for the task.
> https://github.com/getzep/graphiti
>
> 11. Portkey Gateway
> share cached API responses across workflows that make the same request.
> https://github.com/portkey-ai/gateway
>
> 12. Hishel
> cache HTTP responses and check whether they’ve changed before fetching again.
> https://github.com/karpetrosyan/hishel
>
> 13. Celery
> queue background jobs and call the model only from tasks that need it.
> https://github.com/celery/celery
>
> 14. Requests-Cache
> set an expiry for fetched data and reuse it while it’s still valid.
> https://github.com/requests-cache/requests-cache
>
> 15. APScheduler
> schedule cheap Python checks and batch updates that can wait.
> https://github.com/agronholm/apscheduler
>
> 16. RouteLLM
> send simple requests to a cheaper model and save the stronger one for harder jobs.
> https://github.com/lm-sys/routellm
>
> 17. Phoenix
> trace repeated calls and check whether cutting them hurts output quality.
> https://github.com/arize-ai/phoenix
>
> 18. PyBreaker
> pause calls to a failing service once it hits a set threshold.
> https://github.com/danielfm/pybreaker
>
> 19. Semantic Router
> use local embeddings to match requests to workflows you’ve already defined.
> https://github.com/aurelio-labs/semantic-router
>
> 20. LiteLLM
> track API spend and set budgets for workflows that might run up the bill.
> https://github.com/berriai/litellm
>
> connect what your workflow needs through the terminal, MCP or your own code. send API calls through your chosen gateway so its controls apply.
>
> start with the biggest leak. that could be oversized prompts, research the bot already did, checks that find nothing or jobs that keep failing and restarting.
>
> then measure cost per finished task, including the tools running around the bot.

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
