---
tags: [inicio]
---
# Cérebro de IA e LLM

**Base de estudo aberta em português sobre IA e LLMs**, feita para abrir no Obsidian ou navegar pelo GitHub: 2769 papers anotados, 861 posts, 534 repositórios, 216 datasets, 731 modelos e 241 recursos, ligados por área e por tema. Coleta de 26/12/2026.

![Conteúdo em PT-BR](https://img.shields.io/badge/conte%C3%BAdo-PT--BR-2ea44f) ![Obsidian](https://img.shields.io/badge/Obsidian-vault-7c3aed) ![Papers](https://img.shields.io/badge/papers-2769-0b7285) ![Posts](https://img.shields.io/badge/posts-861-e8590c) ![Recursos](https://img.shields.io/badge/recursos-241-5f3dc4) ![Atualizado](https://img.shields.io/badge/atualizado-26%2F12%2F2026-868e96)

## O que é
Um mapa de estudo e referência sobre IA e LLMs em português: papers do arXiv resumidos a partir do abstract, posts de X, Reddit, Instagram, Threads e Hacker News, repositórios, datasets, modelos abertos e recursos externos, todos ligados por área, tema e tags.

## Comece aqui
- **Ver o que é novo:** [Atualizações recentes](Atualizacoes-recentes.md) reúne os posts e recursos de 17 a 26/12/2026; o histórico de notícias está em [Linha do tempo do Hacker News](Linha-do-tempo-HN.md) e nos [Briefings](Briefings/).
- **Buscar na coleção (CLI e MCP, offline):** veja [search/README.md](search/README.md) — índice **BM25/FTS5** local sem precisar de chave de API (Python stdlib apenas), com filtros por `--source`, `--area`, `--tag`, `--rede`, `--nivel` e `--year-from`, mais suporte opcional a **busca híbrida (embeddings + BM25 via RRF)** e servidor MCP stdio (`memo_search`, `memo_similar`, `memo_status`).
- **Estudar um assunto:** abra um [mapa](#mapas). Cada um traz panorama, roteiro de leitura, debates, lacunas e as tabelas de papers, posts, repositórios e datasets.
- **Seguir uma ideia entre áreas:** abra um tema, como [raciocínio](Temas/raciocinio.md), [KV cache](Temas/kv-cache.md), [harness](Temas/harness.md) ou [agentes](Temas/agentes.md).
- **Filtrar e ordenar:** abra `Painel.base` no Obsidian (papers por citação, recentes, fundamentais; posts por data).
- **Perguntar a um agente:** aponte o Claude Code, Antigravity ou OpenCode para a pasta e pergunte, por exemplo, "quais papers daqui medem compressão de raciocínio em código?".

**Como abrir:** no GitHub, clique nos links relativos ou use **Code → Download ZIP**. No Obsidian, extraia o zip e escolha **Abrir pasta como cofre**; `Painel.base`, tags e links internos funcionam direto.

## Mapas
| Área | Papers | Posts | Repositórios | Catálogo |
|---|---|---|---|---|
| [Arquiteturas e atenção](Mapas/arquiteturas.md) | 162 | 52 | 31 | [+600](Catalogo/arquiteturas.md) |
| [Pré-treino, dados e escala](Mapas/pretreino-e-dados.md) | 153 | 16 | 25 | [+45](Catalogo/pretreino-e-dados.md) |
| [Pós-treino, RL e alinhamento](Mapas/pos-treino-e-rl.md) | 182 | 31 | 28 | [+600](Catalogo/pos-treino-e-rl.md) |
| [Raciocínio e computação em tempo de teste](Mapas/raciocinio.md) | 194 | 27 | 17 | [+283](Catalogo/raciocinio.md) |
| [Inferência e serving](Mapas/inferencia.md) | 158 | 78 | 43 | [+600](Catalogo/inferencia.md) |
| [Quantização, poda e destilação](Mapas/quantizacao-e-compressao.md) | 152 | 21 | 15 | [+248](Catalogo/quantizacao-e-compressao.md) |
| [Modelos pequenos e LLM local](Mapas/modelos-pequenos-e-local.md) | 158 | 62 | 28 | [+600](Catalogo/modelos-pequenos-e-local.md) |
| [Agentes, ferramentas e orquestração](Mapas/agentes.md) | 170 | 201 | 77 | [+600](Catalogo/agentes.md) |
| [Código e engenharia de software](Mapas/codigo.md) | 166 | 62 | 35 | [+600](Catalogo/codigo.md) |
| [Memória, RAG e contexto longo](Mapas/memoria-rag-contexto.md) | 160 | 61 | 46 | [+600](Catalogo/memoria-rag-contexto.md) |
| [Avaliação e benchmarks](Mapas/avaliacao.md) | 166 | 48 | 33 | [+600](Catalogo/avaliacao.md) |
| [Interpretabilidade](Mapas/interpretabilidade.md) | 156 | 27 | 15 | [+248](Catalogo/interpretabilidade.md) |
| [Segurança, alucinação e honestidade](Mapas/seguranca-e-honestidade.md) | 159 | 27 | 29 | [+522](Catalogo/seguranca-e-honestidade.md) |
| [Multimodal, voz, vídeo e modelos de mundo](Mapas/multimodal-e-mundo.md) | 161 | 53 | 53 | [+600](Catalogo/multimodal-e-mundo.md) |
| [Matemática, prova formal e ciência](Mapas/matematica-e-ciencia.md) | 160 | 24 | 22 | [+168](Catalogo/matematica-e-ciencia.md) |
| [Ajuste fino, fusão e aprendizado contínuo](Mapas/ajuste-fino-e-fusao.md) | 160 | 5 | 29 | [+512](Catalogo/ajuste-fino-e-fusao.md) |
| [Português e multilíngue](Mapas/portugues-e-multilingue.md) | 152 | 3 | 8 | [+600](Catalogo/portugues-e-multilingue.md) |
| [Design, ferramentas e produtividade](Mapas/design-e-produtividade.md) | 0 | 42 | 0 |  |
| [Notícias e mercado](Mapas/noticias.md) | 0 | 21 | 0 |  |

**Outras entradas:** [Atualizações recentes](Atualizacoes-recentes.md) · [Modelos abertos](Modelos.md) · [Repositórios e datasets](Repositorios-e-datasets.md) · [Comunidade](Comunidade.md) · [Matemática e física](Matematica-e-fisica.md) · [Linha do tempo do Hacker News](Linha-do-tempo-HN.md) · [Achados recentes do X](Posts/Achados-recentes-do-X.md)

## Papers fundamentais mais citados
- [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](Papers/raciocinio/2201.11903-chain-of-thought-prompting-elicits-reasoning-in-large.md) (2022, 25251 citações)
- [Efficient Memory Management for Large Language Model Serving with PagedAttention](Papers/inferencia/2309.06180-efficient-memory-management-for-large-language-model.md) (2023, 11447 citações)
- [DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter](Papers/modelos-pequenos-e-local/1910.01108-distilbert-a-distilled-version-of-bert-smaller-faster.md) (2019, 11385 citações)
- [Self-Consistency Improves Chain of Thought Reasoning in Language Models](Papers/raciocinio/2203.11171-self-consistency-improves-chain-of-thought-reasoning-in.md) (2022, 8698 citações)
- [Lost in the Middle: How Language Models Use Long Contexts](Papers/memoria-rag-contexto/2307.03172-lost-in-the-middle-how-language-models-use-long-contexts.md) (2023, 6641 citações)
- [Tree of Thoughts: Deliberate Problem Solving with Large Language Models](Papers/raciocinio/2305.10601-tree-of-thoughts-deliberate-problem-solving-with-large.md) (2023, 5658 citações)
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](Papers/codigo/2310.06770-swe-bench-can-language-models-resolve-real-world-github.md) (2023, 5617 citações)
- [Learning to Prompt for Vision-Language Models](Papers/multimodal-e-mundo/2109.01134-learning-to-prompt-for-vision-language-models.md) (2021, 4999 citações)
- [Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback](Papers/pos-treino-e-rl/2204.05862-training-a-helpful-and-harmless-assistant-with.md) (2022, 4586 citações)
- [Self-Instruct: Aligning Language Models with Self-Generated Instructions](Papers/pos-treino-e-rl/2212.10560-self-instruct-aligning-language-models-with-self-generated.md) (2022, 4045 citações)
- [Competition-Level Code Generation with AlphaCode](Papers/codigo/2203.07814-competition-level-code-generation-with-alphacode.md) (2022, 2824 citações)
- [Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](Papers/raciocinio/2408.03314-scaling-llm-test-time-compute-optimally-can-be-more.md) (2024, 2574 citações)
- [SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models](Papers/quantizacao-e-compressao/2211.10438-smoothquant-accurate-and-efficient-post-training.md) (2022, 2328 citações)
- [Sparse Autoencoders Find Highly Interpretable Features in Language Models](Papers/interpretabilidade/2309.08600-sparse-autoencoders-find-highly-interpretable-features-in.md) (2023, 1981 citações)
- [How multilingual is Multilingual BERT?](Papers/portugues-e-multilingue/1906.01502-how-multilingual-is-multilingual-bert.md) (2019, 1961 citações)
- [Mind2Web: Towards a Generalist Agent for the Web](Papers/modelos-pequenos-e-local/2306.06070-mind2web-towards-a-generalist-agent-for-the-web.md) (2023, 1799 citações)
- [LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale](Papers/inferencia/2208.07339-llm-int8-8-bit-matrix-multiplication-for-transformers-at.md) (2022, 1565 citações)
- [An Explanation of In-context Learning as Implicit Bayesian Inference](Papers/pretreino-e-dados/2111.02080-an-explanation-of-in-context-learning-as-implicit-bayesian.md) (2021, 1284 citações)
- [Steering Language Models With Activation Engineering](Papers/interpretabilidade/2308.10248-steering-language-models-with-activation-engineering.md) (2023, 1258 citações)
- [Toy Models of Superposition](Papers/interpretabilidade/2209.10652-toy-models-of-superposition.md) (2022, 1256 citações)

## Como está organizado
- `Papers/`: uma nota por paper, com resumo, por que importa, limite, abstract original e ligações. O limite foi deduzido só do resumo: o artigo completo pode responder àquele ponto.
- `Posts/`: 606 do X, 128 do Reddit, 76 do Instagram, 48 do Threads, 3 do Hacker News.
- `Mapas/`: uma página por área. `Temas/`: 125 temas que cruzam as áreas.
- `Catalogo/`: mais 8026 papers só com título e link, para busca.
- `Briefings/`: 25 resumos diários de notícias.
- `Atualizacoes-recentes.md`: posts e recursos de 17 a 26/12/2026.
- `search/`: mecanismo de busca local adaptado à coleção (BM25/FTS5 offline + embeddings opcionais RRF + MCP stdio).
- `skills/`: método público de pesquisa em funil (`arthur-research`).
- `papers.bib`: BibTeX de todos os papers. `referencias-lidas.bib`: as fontes da revisão de literatura, conferidas uma a uma.

**Tags:** `#area/...` (área), `#tema/...` (assunto), `#nivel/...` (fundamental, importante, recente, nicho), `#tipo/...` (metodo, benchmark, survey...), `#rede/...` e, nos posts do X, `#veredito/...`.

## Leia com cuidado
- **Os textos foram feitos com ajuda de IA.** Os resumos de paper saíram do abstract, não do texto completo. Confira o original antes de citar um número.
- **O nível** (fundamental, importante...) é uma triagem, não um consenso da área. **As citações** vêm do Semantic Scholar e do OpenAlex em 26/12/2026 e podem faltar em papers novos.
- **"Parecidos, por texto"** é calculado por palavras em comum; não quer dizer que um cita o outro.
- **Nos posts, nada foi testado,** salvo quando a nota diz. O resumo conta o que o autor afirma. Vídeos e imagens não foram transcritos.
- **Estrelas, likes e preços** são do dia da coleta.

## Créditos e remoção
Papers, posts, repositórios, datasets e modelos pertencem aos seus autores e trazem crédito e link para a fonte em cada nota. Se algo é seu e você quer corrigir ou remover, avise ou abra uma issue neste repositório.
