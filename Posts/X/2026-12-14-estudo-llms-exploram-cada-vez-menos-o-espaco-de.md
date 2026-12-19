---
titulo: "Estudo: LLMs exploram cada vez menos o espaço de soluções conforme o CoT cresce"
autor: "@aviral_kumar2"
rede: X
data: 2026-12-14
area: raciocinio
url: https://x.com/aviral_kumar2/status/2132526317824594400
tags: [post, rede/x, area/raciocinio, tema/raciocinio, tema/cot, tema/busca, tema/orcamento-de-raciocinio]
---
# Estudo: LLMs exploram cada vez menos o espaço de soluções conforme o CoT cresce

**@aviral_kumar2** · X · 2026-12-14 · [post original](https://x.com/aviral_kumar2/status/2132526317824594400)

## Resumo
O autor parte da ideia de que o CoT longo ajuda o LLM a buscar melhor no espaço de soluções e pergunta se isso implementa um bom procedimento de busca. Em um novo dataset de problemas de pesquisa criados a partir de papers de matemática e ciência da computação teórica, ele e o time observam que os modelos exploram progressivamente menos quanto mais fundo raciocinam. Depois de certo ponto eles praticamente param de propor direções novas, então escalar test-time compute só via CoT traz retornos decrescentes, algo parecido com as “idea basins” notadas em autoresearch com modelos de fronteira.

## Trecho original
> Exploration within a long CoT has been the main driver of LLM reasoning. The mental model we always had is that a long CoT helps you search the solution space well. But does it implement a good search procedure?
>
> On a new dataset of research problems we created from TCS/math papers (more on this at the end), we find that LLMs explore progressively less the deeper they reason. Beyond a certain point they essentially […]

---
Mapa: [Raciocínio e computação em tempo de teste](../../Mapas/raciocinio.md) · [Início](../../README.md)
