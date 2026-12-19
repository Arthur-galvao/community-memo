---
titulo: "Estudo da Microsoft mede o quanto agentes de código editam além do necessário"
autor: "@dair_ai"
rede: X
data: 2026-11-26
area: codigo
url: https://x.com/dair_ai/status/2125964299227242769
tags: [post, rede/x, area/codigo, tema/codigo, tema/avaliacao, tema/swe]
---
# Estudo da Microsoft mede o quanto agentes de código editam além do necessário

**@dair_ai** · X · 2026-11-26 · [post original](https://x.com/dair_ai/status/2125964299227242769)

## Resumo
A DAIR.AI resume um estudo da Microsoft sobre o excesso de edições de agentes de código. O trabalho analisou 7.660 trajetórias resolvidas do GitHub Copilot CLI, de 18 modelos de fronteira, com o método Delta Residue Attribution, que reverte cada bloco do patch final e reroda os testes para ver se era necessário. No SWE-bench Verified, a maior parte das linhas extras era de testes (61%) e documentação (13%), e o código do agente foi em média tão necessário quanto o do desenvolvedor (0,887 contra 0,864). Cerca de 11% das unidades de código do agente ainda eram desnecessárias, e podar com os testes visíveis removeu a maior parte delas, com 89% dos patches podados ainda resolvendo a tarefa.

## Trecho original
> Great paper from Microsoft on how much coding agents over-edit.
>
> It is widely assumed that coding agents over-edit, because their patches are larger than developer patches.
>
> This study tested that claim on 7,660 resolved GitHub Copilot CLI trajectories from 18 frontier models. Their method, Delta Residue Attribution, reverts each block of the final patch, reruns the task tests, and records whether the block was […]

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
