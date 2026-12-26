---
tags: [tema/reranking]
---
# Reranking

Reranking é a reordenação de um conjunto de candidatos recuperados por um modelo mais caro e preciso, que avalia cada par de consulta e documento. A etapa combina a velocidade da busca inicial com uma seleção final melhor. O custo por par limita quantos candidatos podem ser reavaliados, e o ganho depende de o reordenador estar bem treinado para o domínio.

**Temas vizinhos:** [RAG (geração aumentada por recuperação)](rag.md), [Embeddings](embeddings.md), [Avaliação (evaluation)](avaliacao.md), [Benchmark](benchmark.md), [Agentes (agents)](agentes.md), [Raciocínio (reasoning)](raciocinio.md)

[Início](../README.md)

## Papers (19)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models](../Papers/portugues-e-multilingue/2506.05176-qwen3-embedding-advancing-text-embedding-and-reranking.md) | 2025 | modelo | 2251 | #tema/embeddings #tema/reranking #tema/multilingue #tema/rag #tema/benchmark |
| [LEVER: Learning to Verify Language-to-Code Generation with Execution](../Papers/codigo/2302.08468-lever-learning-to-verify-language-to-code-generation-with.md) | 2023 | metodo | 442 | #tema/codigo #tema/verificacao #tema/reranking #tema/testes |
| [Corrective Retrieval Augmented Generation](../Papers/memoria-rag-contexto/2401.15884-corrective-retrieval-augmented-generation.md) | 2024 | metodo | 430 | #tema/rag #tema/agentes #tema/reranking #tema/robustez |
| [Coder Reviewer Reranking for Code Generation](../Papers/codigo/2211.16490-coder-reviewer-reranking-for-code-generation.md) | 2022 | metodo | 147 | #tema/codigo #tema/reranking #tema/verificacao #tema/testes |
| [MAIN-RAG: Multi-Agent Filtering Retrieval-Augmented Generation](../Papers/memoria-rag-contexto/2501.00332-main-rag-multi-agent-filtering-retrieval-augmented.md) | 2024 | metodo | 117 | #tema/rag #tema/multiagente #tema/agentes #tema/reranking |
| [Rank1: Test-Time Compute for Reranking in Information Retrieval](../Papers/modelos-pequenos-e-local/2502.18418-rank1-test-time-compute-for-reranking-in-information.md) | 2025 | modelo | 98 | #tema/reranking #tema/raciocinio #tema/cot #tema/destilacao #tema/rag #tema/avaliacao |
| [Magneto: Combining Small and Large Language Models for Schema Matching](../Papers/modelos-pequenos-e-local/2412.08194-magneto-combining-small-and-large-language-models-for.md) | 2024 | metodo | 76 | #tema/modelos-pequenos #tema/reranking #tema/dados-sinteticos #tema/custo |
| [Rank-K: Test-Time Reasoning for Listwise Reranking](../Papers/portugues-e-multilingue/2505.14432-rank-k-test-time-reasoning-for-listwise-reranking.md) | 2025 | metodo | 46 | #tema/reranking #tema/raciocinio #tema/multilingue #tema/busca #tema/orcamento-de-raciocinio |
| [Enhancing Financial Report Question-Answering: A Retrieval-Augmented Generation System with Reranking Analysis](../Papers/memoria-rag-contexto/2603.16877-enhancing-financial-report-question-answering-a-retrieval.md) | 2026 | sistema | 40 | #tema/rag #tema/reranking #tema/embeddings #tema/avaliacao |
| [DynamicRAG: Leveraging Outputs of Large Language Model as Feedback for Dynamic Reranking in Retrieval-Augmented Generation](../Papers/memoria-rag-contexto/2505.07233-dynamicrag-leveraging-outputs-of-large-language-model-as.md) | 2025 | metodo | 32 | #tema/rag #tema/reranking #tema/agentes #tema/rl |
| [LeanExplore: A search engine for Lean 4 declarations](../Papers/matematica-e-ciencia/2506.11085-leanexplore-a-search-engine-for-lean-4-declarations.md) | 2025 | sistema | 27 | #tema/rag #tema/embeddings #tema/reranking #tema/ferramentas #tema/lean |
| [Distillation and Refinement of Reasoning in Small Language Models for Document Re-ranking](../Papers/modelos-pequenos-e-local/2504.03947-distillation-and-refinement-of-reasoning-in-small-language.md) | 2025 | metodo | 13 | #tema/destilacao #tema/rl #tema/reranking #tema/raciocinio #tema/modelos-pequenos #tema/rag |
| [SAG: SQL-Retrieval Augmented Generation with Query-Time Dynamic Hyperedges](../Papers/memoria-rag-contexto/2608.12129-sag-sql-retrieval-augmented-generation-with-query-time.md) | 2026 | metodo | 6 | #tema/rag #tema/grafo #tema/embeddings #tema/reranking |
| [GR2 Technical Report](../Papers/pretreino-e-dados/2606.31984-gr2-technical-report.md) | 2026 | sistema | 3 | #tema/reranking #tema/rl #tema/recompensa #tema/destilacao #tema/dados-sinteticos |
| [Jev-as-a-Judge for Brazilian Portuguese Information Retrieval: Relevance Assessment and Reranking](../Papers/portugues-e-multilingue/2610.23346-jev-as-a-judge-for-brazilian-portuguese-information.md) | 2026 | analise | 3 | #tema/portugues #tema/rag #tema/reranking #tema/juiz-llm #tema/avaliacao |
| [Beyond Multilingual Averages: MTEB-PT, a Benchmark for Portuguese Sentence Encoders](../Papers/portugues-e-multilingue/2607.04071-beyond-multilingual-averages-mteb-pt-a-benchmark-for.md) | 2026 | benchmark | 2 | #tema/benchmark #tema/embeddings #tema/portugues #tema/avaliacao #tema/reranking |
| [SpectRAG: Weighted Chunk Graphs for Token-Budgeted Context Selection in Multi-Hop Retrieval-Augmented Generation](../Papers/memoria-rag-contexto/2610.36991-spectrag-weighted-chunk-graphs-for-token-budgeted-context.md) | 2026 | metodo | 1 | #tema/rag #tema/grafo #tema/reranking #tema/embeddings #tema/contexto-longo |
| [QMMR: Quantum-Inspired Redundancy Control for Retrieval-Augmented Generation](../Papers/memoria-rag-contexto/2612.28510-qmmr-quantum-inspired-redundancy-control-for-retrieval.md) | 2026 | metodo | 0 | #tema/rag #tema/reranking #tema/compressao-de-contexto #tema/avaliacao |
| [Retrieval Augmented Generation Compositionality](../Papers/memoria-rag-contexto/2610.29722-retrieval-augmented-generation-compositionality.md) | 2026 | analise | 0 | #tema/rag #tema/avaliacao #tema/benchmark #tema/reranking #tema/compressao-de-contexto #tema/embeddings |

## Recursos, repositórios e datasets (1)

- [Sentence Transformers Documentation](https://sbert.net/): Documentação do Sentence Transformers (SBERT), módulo Python para usar e treinar modelos de embedding e reranking. O quickstart cobre Sentence Transformer, Cross Encoder, Sparse Encoder e Multi-Vector Encoder.

## Posts (4)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [RACINE lança encoders abertos de 17M e 150M para retrieval](../Posts/X/2026-12-21-racine-lanca-encoders-abertos-de-17m-e-150m-para.md) | @paulomouraj | X | 2026-12-21 |
| [Dúvida: como aprender RAG de forma sistemática em vez de emendar técnicas soltas](../Posts/Reddit/2026-12-09-duvida-como-aprender-rag-de-forma-sistematica-em.md) | u/No-Salamander8376 | Reddit | 2026-12-09 |
| [Pergunta por recursos de RAG avançado: busca híbrida, reranking e avaliação](../Posts/Reddit/2026-12-08-pergunta-por-recursos-de-rag-avancado-busca-hibrida.md) | u/Fluffy-Frosting8439 | Reddit | 2026-12-08 |
| [Trilha gratuita e interativa para aprender RAG, de chunking a avaliações](../Posts/Reddit/2026-11-26-trilha-gratuita-e-interativa-para-aprender-rag-de.md) | u/FullStackFrenzy | Reddit | 2026-11-26 |
