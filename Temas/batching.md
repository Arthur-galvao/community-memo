---
tags: [tema/batching]
---
# Batching

Batching é agrupar várias requisições no mesmo passo de computação para aproveitar melhor a GPU. A prática reduz a ociosidade quando uma única sequência não ocupa o hardware. Lotes maiores aumentam a vazão, mas também a latência individual e o espaço ocupado pelo KV cache, o que exige políticas de agendamento para equilibrar os dois lados.

**Temas vizinhos:** [Serving](serving.md), [Latência](latencia.md), [KV cache](kv-cache.md), [Decodificação especulativa (speculative decoding)](decodificacao-especulativa.md), [GPU (unidade de processamento gráfico)](gpu.md), [Custo](custo.md)

[Início](../README.md)

## Papers (27)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [Efficient Memory Management for Large Language Model Serving with PagedAttention](../Papers/inferencia/2309.06180-efficient-memory-management-for-large-language-model.md) | 2023 | sistema | 11447 | #tema/kv-cache #tema/serving #tema/batching #tema/memoria |
| [DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving](../Papers/inferencia/2401.09670-distserve-disaggregating-prefill-and-decoding-for-goodput.md) | 2024 | sistema | 1473 | #tema/serving #tema/batching #tema/latencia #tema/gpu |
| [Llumnix: Dynamic Scheduling for Large Language Model Serving](../Papers/inferencia/2406.03243-llumnix-dynamic-scheduling-for-large-language-model-serving.md) | 2024 | sistema | 435 | #tema/serving #tema/batching #tema/latencia #tema/custo |
| [LMCache: An Efficient KV Cache Layer for Enterprise-Scale LLM Inference](../Papers/inferencia/2510.09665-lmcache-an-efficient-kv-cache-layer-for-enterprise-scale.md) | 2025 | sistema | 276 | #tema/kv-cache #tema/serving #tema/batching #tema/compressao-de-contexto |
| [Preble: Efficient Distributed Prompt Scheduling for LLM Serving](../Papers/inferencia/2407.00023-preble-efficient-distributed-prompt-scheduling-for-llm.md) | 2024 | sistema | 175 | #tema/serving #tema/kv-cache #tema/batching #tema/roteamento #tema/latencia |
| [Punica: Multi-Tenant LoRA Serving](../Papers/inferencia/2310.18547-punica-multi-tenant-lora-serving.md) | 2023 | sistema | 175 | #tema/lora #tema/serving #tema/batching #tema/kernel #tema/gpu |
| [Efficient Interactive LLM Serving with Proxy Model-based Sequence Length Prediction](../Papers/inferencia/2404.08509-efficient-interactive-llm-serving-with-proxy-model-based.md) | 2024 | sistema | 120 | #tema/serving #tema/batching #tema/latencia |
| [Autellix: An Efficient Serving Engine for LLM Agents as General Programs](../Papers/inferencia/2502.13965-autellix-an-efficient-serving-engine-for-llm-agents-as.md) | 2025 | sistema | 113 | #tema/serving #tema/batching #tema/agentes |
| [EPIC: Efficient Position-Independent Caching for Serving Large Language Models](../Papers/memoria-rag-contexto/2410.15332-epic-efficient-position-independent-caching-for-serving.md) | 2024 | sistema | 95 | #tema/kv-cache #tema/serving #tema/rag #tema/latencia #tema/batching |
| [Duplex: A Device for Large Language Models with Mixture of Experts, Grouped Query Attention, and Continuous Batching](../Papers/arquiteturas/2409.01141-duplex-a-device-for-large-language-models-with-mixture-of.md) | 2024 | sistema | 93 | #tema/moe #tema/batching #tema/gpu #tema/atencao |
| [Strata: Hierarchical Context Caching for Long Context Language Model Serving](../Papers/memoria-rag-contexto/2508.18572-strata-hierarchical-context-caching-for-long-context.md) | 2025 | sistema | 68 | #tema/kv-cache #tema/serving #tema/contexto-longo #tema/latencia #tema/batching |
| [ScaleLLM: A Resource-Frugal LLM Serving Framework by Optimizing End-to-End Efficiency](../Papers/inferencia/2408.00008-scalellm-a-resource-frugal-llm-serving-framework-by.md) | 2024 | sistema | 17 | #tema/serving #tema/batching #tema/custo #tema/latencia |
| [TOPAS: Workflow-Aware Prefix-State Scheduling for Multi-Agent LLM Serving](../Papers/inferencia/2608.25523-topas-workflow-aware-prefix-state-scheduling-for-multi.md) | 2026 | sistema | 7 | #tema/serving #tema/batching #tema/kv-cache #tema/agentes |
| [AgentSpec: Speculative Decoding for Batch Inference of LLM Agents](../Papers/inferencia/2608.24004-agentspec-speculative-decoding-for-batch-inference-of-llm.md) | 2026 | metodo | 7 | #tema/decodificacao-especulativa #tema/agentes #tema/batching #tema/serving |
| [Scheduling Mixed RL Rollouts Beyond Prefix Locality](../Papers/pos-treino-e-rl/2608.11152-scheduling-mixed-rl-rollouts-beyond-prefix-locality.md) | 2026 | sistema | 5 | #tema/serving #tema/kv-cache #tema/batching #tema/rl |
| [MineDraft: A Framework for Batch Parallel Speculative Decoding](../Papers/inferencia/2603.18016-minedraft-a-framework-for-batch-parallel-speculative.md) | 2026 | sistema | 4 | #tema/decodificacao-especulativa #tema/batching #tema/serving #tema/latencia |
| [SparseEngine: Sparse-First Inference Engine](../Papers/inferencia/2609.39068-sparseengine-sparse-first-inference-engine.md) | 2026 | sistema | 4 | #tema/serving #tema/kv-cache #tema/esparsidade #tema/batching #tema/quantizacao |
| [PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency](../Papers/inferencia/2611.30205-packloop-row-packed-self-speculative-decoding-for-looped.md) | 2026 | sistema | 3 | #tema/decodificacao-especulativa #tema/serving #tema/batching #tema/latencia #tema/kv-cache |
| [SpecMemo: Speculative Decoding is in Your Pocket](../Papers/inferencia/2506.01986-specmemo-speculative-decoding-is-in-your-pocket.md) | 2025 | sistema | 2 | #tema/decodificacao-especulativa #tema/on-device #tema/gpu #tema/batching #tema/modelos-pequenos |
| [MixLoop: Mixed-Depth Serving of Looped Language Models via Model-System Co-Design](../Papers/arquiteturas/2612.15467-mixloop-mixed-depth-serving-of-looped-language-models-via.md) | 2026 | sistema | 1 | #tema/recorrencia #tema/serving #tema/lora #tema/batching #tema/custo #tema/latencia |
| [Scute: Exact Batched Serving for PEFT Adapters Beyond LoRA](../Papers/ajuste-fino-e-fusao/2611.01089-scute-exact-batched-serving-for-peft-adapters-beyond-lora.md) | 2026 | sistema | 1 | #tema/serving #tema/batching #tema/peft #tema/lora #tema/kernel |
| [KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache](../Papers/inferencia/2402.02750-kivi-a-tuning-free-asymmetric-2bit-quantization-for-kv-cache.md) | 2024 | metodo |  | #tema/kv-cache #tema/quantizacao #tema/batching #tema/baixa-precisao |
| [A Year in LLM Serving: Workload Evolution, Caching and Load-Balancing](../Papers/inferencia/2608.13573-a-year-in-llm-serving-workload-evolution-caching-and-load.md) | 2026 | dataset |  | #tema/serving #tema/dados #tema/avaliacao #tema/batching #tema/custo |
| [DSpark: Confidence-Scheduled Speculative Decoding with Semi-Autoregressive Generation](../Papers/inferencia/2607.05147-dspark-confidence-scheduled-speculative-decoding-with-semi.md) | 2026 | sistema |  | #tema/decodificacao-especulativa #tema/serving #tema/batching |
| [LoopServe: Efficient Serving of Looped Language Models at Loop-Step Granularity](../Papers/inferencia/2612.20507-loopserve-efficient-serving-of-looped-language-models-at.md) | 2026 | sistema | 0 | #tema/serving #tema/batching #tema/kv-cache #tema/latencia |
| [NestMSQ: Nested Multi-State Quantization for Fast and Accurate LLM Prefill and Decoding](../Papers/quantizacao-e-compressao/2611.39201-nestmsq-nested-multi-state-quantization-for-fast-and.md) | 2026 | metodo | 0 | #tema/quantizacao #tema/serving #tema/baixa-precisao #tema/batching |
| [TokenRouter: Efficient Serving System for Token-Level LLM Routing](../Papers/agentes/2610.12242-tokenrouter-efficient-serving-system-for-token-level-llm.md) | 2026 | sistema | 0 | #tema/roteamento #tema/serving #tema/batching #tema/latencia |

## Recursos, repositórios e datasets (6)

- [NVIDIA/TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM): Oferece uma API Python para definir LLMs e otimizações de inferência em GPUs NVIDIA, além de componentes para criar runtimes em Python e C++ que orquestram a execução. Os tópicos citam CUDA, MoE e serving de LLM.
- [vllm-project/vllm](https://github.com/vllm-project/vllm): Motor de inferência e serving para LLMs com foco em alta vazão e eficiência de memória, escrito em Python. Os tópicos mencionam suporte a CUDA, AMD e a modelos como Llama, DeepSeek e GPT-OSS.
- [dphnAI/sonar](https://github.com/dphnAI/sonar): Engine de inferência de LLM em larga escala, com tópicos como CUDA, ROCm, TPU, Inferentia, LoRA e decodificação especulativa. Em Python, licença AGPL-3.0.
- [jundot/omlx](https://github.com/jundot/omlx): Servidor de inferência de LLMs para Apple Silicon, com batching contínuo e cache em SSD, gerenciado pela barra de menu do macOS. Usa MLX e expõe API compatível com OpenAI.
- [bentoml/BentoML](https://github.com/bentoml/BentoML): Framework em Python para construir APIs de inferência, filas de jobs, apps de LLM e pipelines multimodelo. Segundo o autor, cobre serving, LLMOps e MLOps.
- [vLLM Documentation](https://docs.vllm.ai/en/latest/): Documentação do vLLM, motor de inferência e serving para LLMs. Traz guias de inferência offline e online, serving, treinamento e atualização de pesos.

## Posts (6)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [StrideKV busca o KV cache a cada dois passos e ganha 66% de vazão](../Posts/X/2026-12-25-stridekv-busca-o-kv-cache-a-cada-dois-passos-e.md) | @crazyMLguy | X | 2026-12-25 |
| [MFlashKV gera até 9,2× mais rápido com RTX 5090 e NVMe](../Posts/X/2026-12-25-mflashkv-gera-ate-9-2-mais-rapido-com-rtx-5090-e.md) | @saladday | X | 2026-12-25 |
| [NeuralSplice coordena engines de inferência sem forks](../Posts/X/2026-12-20-neuralsplice-coordena-engines-de-inferencia-sem.md) | @AgentSparko | X | 2026-12-20 |
| [loopy: engine de inferência LLM em Rust com APIs OpenAI e Anthropic](../Posts/X/2026-12-14-loopy-engine-de-inferencia-llm-em-rust-com-apis.md) | @thecsguy | X | 2026-12-14 |
| [Como o vLLM evita que um prompt longo trave os outros com chunked prefill](../Posts/X/2026-12-08-como-o-vllm-evita-que-um-prompt-longo-trave-os.md) | @_avichawla | X | 2026-12-08 |
| [Thread apresenta cinco inference engines usados para servir LLMs](../Posts/X/2026-11-02-thread-apresenta-cinco-inference-engines-usados.md) | @goyalshaliniuk | X | 2026-11-02 |
