---
titulo: "Swarm de LLMs locais para defesa cibernética com Qwen4-35B-A3B"
autor: "u/dinnerforbreakfast1"
rede: Reddit
data: 2026-12-15
area: seguranca-e-honestidade
url: https://www.reddit.com/r/ollama/comments/1yl2x7f/the_world_gets_hacked_by_ai_local_llms_can_defend/
tags: [post, rede/reddit, area/seguranca-e-honestidade, tema/agentes, tema/seguranca, tema/prompt-injection, tema/on-device, tema/modelos-pequenos]
---
# Swarm de LLMs locais para defesa cibernética com Qwen4-35B-A3B

**u/dinnerforbreakfast1** · Reddit r/ollama · 2026-12-15 · [post original](https://www.reddit.com/r/ollama/comments/1yl2x7f/the_world_gets_hacked_by_ai_local_llms_can_defend/)

## Resumo
O autor diz ter montado um swarm de agentes LLM locais com Qwen4-35B-A3B para analisar logs de sistema, telemetria de hardware e tráfego de rede. Ele afirma que, rodando no dataset histórico IoT-23, o sistema cortou mais de 99% do volume de alertas em capturas reais de malware e bloqueou 21 de 21 tentativas de prompt injection contra seus investigadores, em uma única máquina com Apple M5 Max e 128 GB. Ele cita fontes como MITRE ATT&CK, CISA KEV, CVEs e runbooks, e diz ter aberto o código no GitHub.

## Trecho original
> the world gets hacked by ai, local LLM's can defend
>
> Kind of wild how orgs all over the world are getting hacked by ai right now (looking at you Australia). I set up a swarm of local LLM agents (using Qwen4-35B-A3B) and stream system logs, hardware level telemetry and network activity directly into the LLM for analysis. I ran the system against the IoT-23 historical attack dataset. It cuts alert volume by over 99% on real malware captures, and blocked 21 of 21 […]

---
Mapa: [Segurança, alucinação e honestidade](../../Mapas/seguranca-e-honestidade.md) · [Início](../../README.md)
