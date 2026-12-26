---
tags: [tema/ssm]
---
# Modelos de espaço de estados (SSM)

Modelos de espaço de estados representam a sequência por um estado interno atualizado a cada passo, em vez de comparar pares de tokens. Isso dá processamento linear e memória constante durante a geração. A limitação aparece na recuperação exata de detalhes distantes, que um estado comprimido tende a perder.

**Temas vizinhos:** [Atenção (attention)](atencao.md), [Arquitetura híbrida](hibrido.md), [Contexto longo (long context)](contexto-longo.md), [Recorrência (recurrent layers)](recorrencia.md), [Kernels de GPU](kernel.md), [Escala (scaling)](escala.md)

[Início](../README.md)

## Papers (27)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [Hungry Hungry Hippos: Towards Language Modeling with State Space Models](../Papers/arquiteturas/2212.14052-hungry-hungry-hippos-towards-language-modeling-with-state.md) | 2022 | metodo | 761 | #tema/ssm #tema/hibrido #tema/atencao #tema/kernel #tema/escala |
| [Demystify Mamba in Vision: A Linear Attention Perspective](../Papers/arquiteturas/2405.16605-demystify-mamba-in-vision-a-linear-attention-perspective.md) | 2024 | analise | 326 | #tema/ssm #tema/atencao #tema/visao |
| [MambaAD: Exploring State Space Models for Multi-class Unsupervised Anomaly Detection](../Papers/arquiteturas/2404.06564-mambaad-exploring-state-space-models-for-multi-class.md) | 2024 | modelo | 298 | #tema/ssm #tema/visao #tema/hibrido |
| [Samba: Simple Hybrid State Space Models for Efficient Unlimited Context Language Modeling](../Papers/arquiteturas/2406.07522-samba-simple-hybrid-state-space-models-for-efficient.md) | 2024 | modelo | 237 | #tema/ssm #tema/hibrido #tema/atencao #tema/contexto-longo #tema/escala |
| [The Mamba in the Llama: Distilling and Accelerating Hybrid Models](../Papers/inferencia/2408.15237-the-mamba-in-the-llama-distilling-and-accelerating-hybrid.md) | 2024 | metodo | 169 | #tema/ssm #tema/hibrido #tema/destilacao #tema/decodificacao-especulativa |
| [Hymba: A Hybrid-head Architecture for Small Language Models](../Papers/modelos-pequenos-e-local/2411.13676-hymba-a-hybrid-head-architecture-for-small-language-models.md) | 2024 | modelo | 136 | #tema/hibrido #tema/ssm #tema/atencao #tema/kv-cache #tema/modelos-pequenos #tema/pesos-abertos |
| [Nemotron 3 Ultra: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning](../Papers/raciocinio/2606.15007-nemotron-3-ultra-open-efficient-mixture-of-experts-hybrid.md) | 2026 | modelo | 91 | #tema/hibrido #tema/moe #tema/ssm #tema/atencao #tema/contexto-longo #tema/pesos-abertos |
| [MesaNet: Sequence Modeling by Locally Optimal Test-Time Training](../Papers/memoria-rag-contexto/2506.05233-mesanet-sequence-modeling-by-locally-optimal-test-time.md) | 2025 | metodo | 76 | #tema/recorrencia #tema/ssm #tema/contexto-longo #tema/escala |
| [Nemotron 3 Super: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning](../Papers/inferencia/2604.12374-nemotron-3-super-open-efficient-mixture-of-experts-hybrid.md) | 2026 | modelo | 75 | #tema/moe #tema/hibrido #tema/ssm #tema/baixa-precisao #tema/decodificacao-especulativa #tema/relatorio-tecnico |
| [Physics of Language Models: Part 4.1, Architecture Design and the Magic of Canon Layers](../Papers/pretreino-e-dados/2512.17351-physics-of-language-models-part-4-1-architecture-design-and.md) | 2025 | metodo | 57 | #tema/atencao #tema/pretreino #tema/ssm #tema/posicional #tema/dados-sinteticos |
| [M1: Towards Scalable Test-Time Compute with Mamba Reasoning Models](../Papers/raciocinio/2504.10449-m1-towards-scalable-test-time-compute-with-mamba-reasoning.md) | 2025 | modelo | 22 | #tema/ssm #tema/recorrencia #tema/raciocinio #tema/latencia #tema/custo |
| [Gated KalmaNet: A Fading Memory Layer Through Test-Time Ridge Regression](../Papers/arquiteturas/2511.21016-gated-kalmanet-a-fading-memory-layer-through-test-time.md) | 2025 | metodo | 19 | #tema/ssm #tema/recorrencia #tema/atencao #tema/kernel #tema/contexto-longo |
| [MambaPEFT: Exploring Parameter-Efficient Fine-Tuning for Mamba](../Papers/ajuste-fino-e-fusao/2411.03855-mambapeft-exploring-parameter-efficient-fine-tuning-for.md) | 2024 | metodo | 18 | #tema/peft #tema/ssm #tema/lora |
| [L$^2$M: Mutual Information Scaling Law for Long-Context Language Modeling](../Papers/memoria-rag-contexto/2503.04725-l-2-m-mutual-information-scaling-law-for-long-context.md) | 2025 | teoria | 16 | #tema/contexto-longo #tema/teoria #tema/escala #tema/ssm #tema/atencao |
| [Parameter-Efficient Fine-Tuning of State Space Models](../Papers/ajuste-fino-e-fusao/2410.09016-parameter-efficient-fine-tuning-of-state-space-models.md) | 2024 | metodo | 15 | #tema/peft #tema/ssm #tema/lora #tema/esparsidade |
| [Sparse Delta Memory: Scaling the State of Linear RNNs through Sparsity](../Papers/arquiteturas/2607.07386-sparse-delta-memory-scaling-the-state-of-linear-rnns.md) | 2026 | metodo | 13 | #tema/atencao #tema/ssm #tema/esparsidade #tema/memoria #tema/contexto-longo #tema/recorrencia |
| [SpecLA: Efficient Speculative Decoding for Linear-Attention Models](../Papers/inferencia/2607.16673-specla-efficient-speculative-decoding-for-linear-attention.md) | 2026 | sistema | 9 | #tema/decodificacao-especulativa #tema/ssm #tema/recorrencia #tema/kernel |
| [H-Spec: Parallel Speculative Decoding Without a Drafter-Side KV Cache](../Papers/inferencia/2609.24197-h-spec-parallel-speculative-decoding-without-a-drafter-side.md) | 2026 | metodo | 9 | #tema/decodificacao-especulativa #tema/kv-cache #tema/ssm #tema/hibrido |
| [UniQL: Unified Quantization and Low-rank Compression for Adaptive Edge LLMs](../Papers/modelos-pequenos-e-local/2512.03383-uniql-unified-quantization-and-low-rank-compression-for.md) | 2025 | metodo | 7 | #tema/quantizacao #tema/poda #tema/on-device #tema/ssm #tema/hibrido #tema/baixa-precisao |
| [Just Let Linear States Forget the Distant Past: Prefix Caching via Suffix Replay for Hybrid LLMs](../Papers/inferencia/2609.33477-just-let-linear-states-forget-the-distant-past-prefix.md) | 2026 | sistema | 6 | #tema/kv-cache #tema/hibrido #tema/serving #tema/contexto-longo #tema/ssm |
| [Investigating the Indirect Object Identification circuit in Mamba](../Papers/interpretabilidade/2407.14008-investigating-the-indirect-object-identification-circuit-in.md) | 2024 | analise | 5 | #tema/interpretabilidade #tema/circuitos #tema/ssm #tema/atencao |
| [Memba: Membrane-driven Parameter-Efficient Fine-Tuning for Mamba](../Papers/ajuste-fino-e-fusao/2506.18184-memba-membrane-driven-parameter-efficient-fine-tuning-for.md) | 2025 | metodo | 2 | #tema/peft #tema/ssm #tema/lora #tema/multimodal |
| [History Replays Itself: Unleashing Long-Context Capability in Linear Attention](../Papers/arquiteturas/2610.15715-history-replays-itself-unleashing-long-context-capability.md) | 2026 | metodo | 1 | #tema/atencao #tema/memoria #tema/contexto-longo #tema/rag #tema/ssm |
| [Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality](../Papers/arquiteturas/2405.21060-transformers-are-ssms-generalized-models-and-efficient.md) | 2024 | teoria |  | #tema/ssm #tema/atencao #tema/teoria #tema/kernel |
| [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](../Papers/arquiteturas/2312.00752-mamba-linear-time-sequence-modeling-with-selective-state.md) | 2023 | metodo |  | #tema/ssm #tema/recorrencia #tema/contexto-longo #tema/kernel #tema/gpu |
| [Mamba-3: Improved Sequence Modeling using State Space Principles](../Papers/arquiteturas/2603.15569-mamba-3-improved-sequence-modeling-using-state-space.md) | 2026 | metodo |  | #tema/ssm #tema/recorrencia #tema/contexto-longo #tema/kernel |
| [Darwin Family: MRI-Trust-Weighted Evolutionary Merging for Training-Free Scaling of Language-Model Reasoning](../Papers/ajuste-fino-e-fusao/2605.14386-darwin-family-mri-trust-weighted-evolutionary-merging-for.md) | 2026 | metodo |  | #tema/fusao #tema/evolutivo #tema/hibrido #tema/ssm #tema/raciocinio #tema/avaliacao |

## Recursos, repositórios e datasets (7)

- [kyegomez/VisionMamba](https://github.com/kyegomez/VisionMamba): Implementação em PyTorch do Vision Mamba, artigo que propõe aprendizado eficiente de representação visual com state space models bidirecionais. Segundo o autor, é 2,8x mais rápido que o DeiT e economiza 86,8% de memória de GPU na inferência em lote em imagens de alta resolução.
- [xmindflow/Awesome_Mamba](https://github.com/xmindflow/Awesome_Mamba): Levantamento (survey) sobre modelos de espaço de estado (SSMs), em especial Mamba, aplicados à análise de imagens médicas, com tópicos de segmentação, processamento de imagem, GNN e LLMs. Licença MIT.
- [Event-AHU/Mamba_State_Space_Model_Paper_List](https://github.com/Event-AHU/Mamba_State_Space_Model_Paper_List): Lista de papers sobre State Space Models/Mamba e suas aplicações, ligada ao survey de 2024 sobre o tema. Cobre também modelos lineares de atenção e Mamba para visão e vídeo.
- [midrender/mamba-chat](https://github.com/midrender/mamba-chat): LLM de chat em Python construído sobre a arquitetura de state-space model Mamba, com licença Apache-2.0.
- [Mamba](https://github.com/state-spaces/mamba): Repositório oficial dos modelos Mamba e Mamba-2, com código de treino, inferência e kernels. Também referencia o artigo Mamba-3 (2603.15569).
- [ParaTTT: Parallelizing Test-Time Training Layers with Deep Memories (blog da Liquid AI)](https://www.liquid.ai/blog/parattt): Post da Liquid AI sobre o ParaTTT, método que estima em paralelo as atualizações de memória de camadas de test-time training e refina as estimativas em rodadas. A empresa relata que um modelo de 340 milhões de parâmetros treina 7.3× mais rápido que o TTT-MLP em oito GPUs AMD MI325X e que o método supera Gated DeltaNet e Mamba-2 na extração de informações de documentos, em modelos de 340M e 1.3B parâmetros.
- [FutureMLS-Lab/FlashStates (repositório)](https://github.com/FutureMLS-Lab/FlashStates): Repositório do FlashStates, projeto para desbloquear gestão flexível de estados híbridos em inferência de LLMs para agentes, sob licença Apache 2.0. A descrição e o README associam o código a atenção linear, Mamba, CUDA e modelos como GLM, Kimi e Qwen, e apontam para o site flashstates.ai e para o paper na alphaXiv.

## Posts (2)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [DiffuMamba-H-8B reduz pico de GPU e dobra throughput](../Posts/X/2026-12-25-diffumamba-h-8b-reduz-pico-de-gpu-e-dobra-throughput.md) | @VaibhavS_16 | X | 2026-12-25 |
| [Liquid AI apresenta ParaTTT para acelerar modelos recorrentes](../Posts/X/2026-12-18-liquid-ai-apresenta-parattt-para-acelerar-modelos.md) | @liquidai | X | 2026-12-18 |
