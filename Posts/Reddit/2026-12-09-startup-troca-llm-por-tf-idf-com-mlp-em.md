---
titulo: "Startup troca LLM por TF-IDF com MLP em classificação de dados de carros"
autor: "u/KMarcio"
rede: Reddit
data: 2026-12-09
area: modelos-pequenos-e-local
url: https://www.reddit.com/r/MachineLearning/comments/1ygulyh/ditched_llm_for_a_classification_model_p/
tags: [post, rede/reddit, area/modelos-pequenos-e-local, tema/modelos-pequenos, tema/avaliacao, tema/custo]
---
# Startup troca LLM por TF-IDF com MLP em classificação de dados de carros

**u/KMarcio** · Reddit r/MachineLearning · 2026-12-09 · [post original](https://www.reddit.com/r/MachineLearning/comments/1ygulyh/ditched_llm_for_a_classification_model_p/)

## Resumo
O autor relata que sua startup usava um LLM para extrair marca, modelo e versão de carros de JSONs irregulares e casá-los com um catálogo conhecido, sem passar de cerca de 82% de precisão. Depois de ajustar prompts por alguns dias, ele treinou um vetor TF-IDF com um perceptron multicamadas e chegou a cerca de 95%, com as vantagens de velocidade e custo de um modelo minúsculo. A conclusão dele é começar pela solução mais simples e aumentar a complexidade só quando necessário.

## Trecho original
> Ditched LLM for a classification model [P]
>
> This is a reminder that LLMs can be overkill for simple classification tasks.
>
> At my startup, we were using an LLM to extract car features like brand, model, and version from JSONs and match them to a known set of car versions. The JSONs lacked a standard and kept changing: for some vehicles, the version name was in one key, and for others in another. A deterministic parser needed constant maintenance and bloated […]

---
Mapa: [Modelos pequenos e LLM local](../../Mapas/modelos-pequenos-e-local.md) · [Início](../../README.md)
