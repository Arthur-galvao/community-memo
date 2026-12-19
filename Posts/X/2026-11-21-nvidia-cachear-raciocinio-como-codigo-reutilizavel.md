---
titulo: "NVIDIA: cachear raciocínio como código reutilizável"
autor: "@rohanpaul_ai"
rede: X
data: 2026-11-21
area: memoria-rag-contexto
url: https://x.com/rohanpaul_ai/status/2124177125247013266
veredito: não verificado
tags: [post, rede/x, area/memoria-rag-contexto, tema/compressao-de-contexto, tema/raciocinio, veredito/nao-verificado, relevancia/alta]
---
# NVIDIA: cachear raciocínio como código reutilizável

**@rohanpaul_ai** · 2026-11-21 · [post original](https://x.com/rohanpaul_ai/status/2124177125247013266) · ❤ 2363 · 🔖 2028

## Resumo
Post de rohanpaul_ai resume um paper da NVIDIA: um modelo converte o raciocínio em funções Python parametrizadas e um CPU as executa para variantes do mesmo problema, usando um 1B só para tarefas pequenas. Diz 16x a 291x mais barato, 93,3% contra 83,3% no AIME'25 e ≥90% das variantes atendidas. Respostas dizem que a ideia de cache e chamada de função não é nova e que o ganho em AIME pode vir do modelo pequeno.

## Avaliação
- **Veredito:** não verificado — Números de paper sem verificação; respostas questionam a novidade e o ganho em AIME.
- **Relevância:** alta
- **Próximo passo:** Buscar o paper da NVIDIA e conferir se o AIME usou sampling oficial antes de citar os números.

## Texto original
> New NVIDIA paper finds that once an LLM has reasoned through a problem, the solution can run as CPU code for rephrased and re-numbered versions of it.
>
> that answers similar questions 16x to 291x cheaper.
>
> LLMs re-solve every problem from scratch, even when only wording or numbers change. Agents sending the same instructions with new data pay for that repeated reasoning each time.
>
> Their method has Claude Opus 4.5 turn a reasoning trace into small Python functions, with changeable inputs as parameters. At run time they execute on a CPU, calling a fine-tuned 1B model only for small text jobs like extracting values.
>
> The cache matched or beat the source model's accuracy on 7 of 8 math and science benchmarks, scoring 93.3% versus 83.3% on AIME '25. It handled at least 90% of rephrased or re-numbered variants.
>
> If your agent runs the same prompt on new inputs all day, cache the reasoning as code and use the LLM only on misses.

---
Mapa: [Memória, RAG e contexto longo](../../Mapas/memoria-rag-contexto.md) · [Início](../../README.md)
