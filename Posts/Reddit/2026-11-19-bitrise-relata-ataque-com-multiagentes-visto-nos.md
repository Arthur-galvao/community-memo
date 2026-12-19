---
titulo: "Bitrise relata ataque com multiagentes visto nos logs da empresa"
autor: "u/ToddGergey"
rede: Reddit
data: 2026-11-19
area: seguranca-e-honestidade
url: https://www.reddit.com/r/AI_Agents/comments/1y0dxg9/what_an_attackers_multiagent_setup_looked_like_in/
tags: [post, rede/reddit, area/seguranca-e-honestidade, tema/multiagente, tema/seguranca, tema/agentes]
---
# Bitrise relata ataque com multiagentes visto nos logs da empresa

**u/ToddGergey** · Reddit r/AI_Agents · 2026-11-19 · [post original](https://www.reddit.com/r/AI_Agents/comments/1y0dxg9/what_an_attackers_multiagent_setup_looked_like_in/)

## Resumo
Um funcionário da Bitrise, plataforma de DevOps mobile, relata um incidente de segurança em 13 de novembro e aponta um relatório publicado pela empresa. Segundo ele, o atacante usou o ARTEX, ferramenta open source em que um agente planejador passa tarefas a agentes trabalhadores com ferramentas reais, e ao longo de 25 dias os agentes mapearam a superfície pública, entraram por uma conta de bot esquecida sem 2FA e usaram chaves de nuvem roubadas. Ele conta que o tráfego se dizia um pentest autorizado, o que coincide com o system prompt padrão do ARTEX, e que a empresa passou a rodar agentes próprios monitorando em tempo real.

## Trecho original
> What an attacker’s multi-agent setup looked like in our logs: our incident report (what ARTEX looks like in action)
>
> Hey all, I work at Bitrise, a mobile DevOps platform. We had a security incident on November 13, and today our VP of Engineering and our security engineers published the full report.
>
> The attacker used ARTEX, an open-source tool where a planner agent gives tasks to worker agents that run real tools. Over 25 days, its agents mapped our public surface, came back as a normal customer, got in through a forgotten bot […]

---
Mapa: [Segurança, alucinação e honestidade](../../Mapas/seguranca-e-honestidade.md) · [Início](../../README.md)
