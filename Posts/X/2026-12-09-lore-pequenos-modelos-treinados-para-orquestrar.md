---
titulo: "LOrE: pequenos modelos treinados para orquestrar agentes paralelos"
autor: "@omarsar0"
rede: X
data: 2026-12-09
area: agentes
url: https://x.com/omarsar0/status/2130669300935790985
tags: [post, rede/x, area/agentes, tema/multiagente, tema/roteamento, tema/rl, tema/modelos-pequenos]
---
# LOrE: pequenos modelos treinados para orquestrar agentes paralelos

**@omarsar0** · X · 2026-12-09 · [post original](https://x.com/omarsar0/status/2130669300935790985)

## Resumo
O autor comenta um paper da CMU que treina modelos pequenos para orquestrar a própria exploração entre agentes paralelos. Ele explica o problema de exploração contraída: à medida que a cadeia de pensamento cresce, mais compute vai para refinar caminhos já tentados, e LLMs atuais são maus orquestradores, resolvem sozinhos, propõem direções redundantes e param cedo, mesmo com mais escala. Segundo ele, o LOrE faz midtraining em rollouts sintéticos e depois RL multi-turno com bônus de exploração; os workers devolvem resumos curtos, então o contexto do orquestrador cresce devagar. Os orquestradores de 9B e 27B continuam melhorando com mais test-time compute.

## Trecho original
> Great paper from CMU.
>
> This is a great application for small language models.
>
> They train small models to orchestrate their own exploration across parallel agents.
>
> As a chain of thought gets longer, more of its compute goes to refining approaches it already tried. The authors call this exploration contraction.
>
> Multi-agent orchestration should help, since an orchestrator can pick distinct directions and send them […]

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
