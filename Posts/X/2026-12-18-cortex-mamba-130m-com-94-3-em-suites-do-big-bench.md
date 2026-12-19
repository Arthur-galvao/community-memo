---
titulo: "CORTEX: Mamba 130M com 94,3% em suites do BIG-Bench Hard sem thinking tokens"
autor: "@unifiedenergy11"
rede: X
data: 2026-12-18
area: arquiteturas
url: https://x.com/unifiedenergy11/status/2133747601996464614
veredito: não verificado
tags: [post, rede/x, area/arquiteturas, veredito/nao-verificado, relevancia/alta]
---
# CORTEX: Mamba 130M com 94,3% em suites do BIG-Bench Hard sem thinking tokens

**@unifiedenergy11** · 2026-12-18 · [post original](https://x.com/unifiedenergy11/status/2133747601996464614)

## Resumo
@unifiedenergy11 (James Jackson) afirma que um modelo Mamba attention-free de 130M (427x menor que o Qwen4-55.5B) atingiu 94,3% em 4 suites estruturadas de state-tracking do Google BIG-Bench Hard (1.000 perguntas), com zero thinking tokens e zero mudanças nos pesos base. O próprio post delimita: não é inteligência geral de fronteira nas 23 tarefas do BBH; testa se "órgãos" geométricos congelados e host-agnostic com sockets diretos de hidden states superam escala de parâmetros e CoT curto. Resultados reportados (0-shot): Qwen4 55.5B direto 35,3%; Think-256 60,6%; Qwen4 + CORTEX 86,4%; Mamba 130M + CORTEX 94,3%; Qwen2.5-1.5B + CORTEX 97,0%. Limites honestos citados: SmolLM2-1.7B caiu para 3,2% em tracking de 7 objetos após 100% nas 3 primeiras suites; extração GGUF via HTTP pooled ainda fica atrás de taps nativos. Links no post: paper (jacksonjp0311-gif.github.io/cortex-artificial-cognition), Hugging Face unifiedenergy11/CORTEX e GitHub jacksonjp0311-gif/cortex-artificial-cognition com verificador de 98 checagens.

## Avaliação
- **Veredito:** não verificado — Números do próprio autor, sem verificação independente nesta coleta.
- **Relevância:** alta

## Texto original
> A 130M attention-free Mamba model (427x smaller than Qwen4-55.5B) just hit 94.3% across 4 structured state-tracking suites of Google BIG-Bench Hard (1,000 questions), with zero thinking tokens and zero base weight changes.
>
> To be precise about what this is and is not: this is NOT claiming a 130M model now has general frontier intelligence across all 23 BBH tasks. It IS testing whether frozen, host-agnostic geometric organs plus direct hidden-state sockets can beat parameter scale and short Chain-of-Thought on external algorithmic benchmarks (dyck_languages, navigate, web_of_lies, tracking_shuffled_objects_seven_objects).
>
> [protocolo, tabela de resultados, limites e links conforme o Resumo]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
