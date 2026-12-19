---
titulo: "Anthropic: MCP em modo código (150k→2k)"
autor: "@0xwhrrari"
rede: X
data: 2026-11-21
area: agentes
url: https://x.com/0xwhrrari/status/2124138527189331995
veredito: credível com ressalvas
tags: [post, rede/x, area/agentes, tema/compressao-de-contexto, tema/harness, tema/mcp, veredito/credivel-com-ressalvas, relevancia/alta]
---
# Anthropic: MCP em modo código (150k→2k)

**@0xwhrrari** · 2026-11-21 · [post original](https://x.com/0xwhrrari/status/2124138527189331995) · ❤ 3509 · 🔖 7848

## Resumo
Post de 0xwhrrari resume o post da Anthropic sobre execução de código com MCP: as definições de ferramenta caem de 150 mil para 2 mil tokens (economia de 98,7%) ao transformar cada ferramenta em arquivo carregado sob demanda, filtrar dados no sandbox e salvar código reutilizável como skill. Um caso de exemplo, não uma média.

## Avaliação
- **Veredito:** credível com ressalvas — É a fonte da Anthropic, mas 98,7% vale para aquele caso; o ganho depende de quantas ferramentas o agente carrega.
- **Relevância:** alta
- **Próximo passo:** Aplicar o padrão de ferramentas como arquivos carregados sob demanda aos seus MCPs e medir os tokens das definições antes e depois.

## Verificação (2026-11-22)

- Fonte primária: https://www.anthropic.com/engineering/code-execution-with-mcp. É um post de engenharia da Anthropic de **nov/2025**, não um paper; o tweet recicla esse post.
- **150k→2k tokens (98,7%) é exemplo ilustrativo** (Drive→Salesforce): sem benchmark, accuracy nem config. O post avisa do custo de sandbox, limites e monitoramento.
- O tweet irmão "Opus 49%→74%, -85% tokens" é outro post de nov/2025, "Advanced tool use" (Tool Search Tool).

## Texto original
> This Anthropic MCP paper is f*cking gold
>
> Anthropic's engineers cut an agent's tool context from 150,000 tokens to 2,000. Same tools, same task. And the model wasn't the upgrade.
>
> The upgrade: the agent stops calling tools and starts writing code that calls them.
>
> tools → files → code → filter → answer
>
> The 6 parts of code mode:
>
> Part 1 → tools as files
>
> Every MCP tool becomes a .ts file in ./servers.
> The agent lists the folder and opens only what it needs.
>
> Part 2 → load on demand
>
> 150,000 tokens of tool definitions down to 2,000.
> A 98.7% saving in time and cost.
>
> Part 3 → filter in code
>
> A 10,000-row sheet gets filtered in the sandbox.
> The model sees 5 rows.
>
> Part 4 → loops in code
>
> Polling Slack for "deployment complete" runs as a while loop.
> No round trip through the model on every check.
>
> Part 5 → private by default
>
> Emails and phones turn into [EMAIL_1] and [PHONE_1] before the model sees them.
> The real data still lands in Salesforce.
>
> Part 6 → skills
>
> Working code gets saved to ./skills with a SKILL.md.
> The agent builds its own toolbox.
>
> An agent that loads every tool burns its context before you ask anything. An agent that writes code opens 2 files.
>
> I packed all 6 parts into one prompt. Drop it into Claude Code and it sets code mode up for you.
>
> 6 parts. 1 prompt. 98.7% fewer tokens.
>
> Then read the enhanced edition of agent engineering below ↓

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
