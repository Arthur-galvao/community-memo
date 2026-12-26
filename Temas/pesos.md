---
tags: [tema/pesos]
---
# Pesos (weights)

Pesos são os parâmetros numéricos que definem a função aprendida por uma rede neural. Eles armazenam o conhecimento e as transformações que a computação aplica às entradas. Mais pesos ampliam a capacidade, mas também a memória e o custo de inferência, e a compressão agressiva pode perder detalhes difíceis de recuperar depois.

**Temas vizinhos:** [Quantização](quantizacao.md), [Baixa precisão (low precision)](baixa-precisao.md), [Interpretabilidade](interpretabilidade.md), [Teoria](teoria.md), [Fusão de modelos (model merging)](fusao.md), [LoRA (Low-Rank Adaptation)](lora.md)

[Início](../README.md)

## Papers (47)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [A Simple and Effective Pruning Approach for Large Language Models](../Papers/quantizacao-e-compressao/2306.11695-a-simple-and-effective-pruning-approach-for-large-language.md) | 2023 | metodo | 1158 | #tema/poda #tema/esparsidade #tema/pesos |
| [OmniQuant: Omnidirectionally Calibrated Quantization for Large Language Models](../Papers/quantizacao-e-compressao/2308.13137-omniquant-omnidirectionally-calibrated-quantization-for.md) | 2023 | metodo | 639 | #tema/quantizacao #tema/baixa-precisao #tema/pesos #tema/calibracao |
| [AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models](../Papers/memoria-rag-contexto/2410.02355-alphaedit-null-space-constrained-knowledge-editing-for.md) | 2024 | metodo | 391 | #tema/edicao-de-conhecimento #tema/teoria #tema/interpretabilidade #tema/pesos |
| [BiLLM: Pushing the Limit of Post-Training Quantization for LLMs](../Papers/quantizacao-e-compressao/2402.04291-billm-pushing-the-limit-of-post-training-quantization-for.md) | 2024 | metodo | 227 | #tema/quantizacao #tema/baixa-precisao #tema/pesos #tema/custo |
| [RPTQ: Reorder-based Post-training Quantization for Large Language Models](../Papers/quantizacao-e-compressao/2304.01089-rptq-reorder-based-post-training-quantization-for-large.md) | 2023 | metodo | 154 | #tema/quantizacao #tema/baixa-precisao #tema/pesos |
| [Merging Multi-Task Models via Weight-Ensembling Mixture of Experts](../Papers/ajuste-fino-e-fusao/2402.00433-merging-multi-task-models-via-weight-ensembling-mixture-of.md) | 2024 | metodo | 140 | #tema/fusao #tema/moe #tema/pesos |
| [PB-LLM: Partially Binarized Large Language Models](../Papers/quantizacao-e-compressao/2310.00034-pb-llm-partially-binarized-large-language-models.md) | 2023 | metodo | 120 | #tema/quantizacao #tema/baixa-precisao #tema/pesos |
| [Model Merging by Uncertainty-Based Gradient Matching](../Papers/ajuste-fino-e-fusao/2310.12808-model-merging-by-uncertainty-based-gradient-matching.md) | 2023 | metodo | 104 | #tema/fusao #tema/teoria #tema/otimizador #tema/pesos |
| [SVFT: Parameter-Efficient Fine-Tuning with Singular Vectors](../Papers/ajuste-fino-e-fusao/2405.19597-svft-parameter-efficient-fine-tuning-with-singular-vectors.md) | 2024 | metodo | 91 | #tema/peft #tema/lora #tema/pesos #tema/esparsidade |
| [Towards Scalable and Versatile Weight Space Learning](../Papers/interpretabilidade/2406.09997-towards-scalable-and-versatile-weight-space-learning.md) | 2024 | metodo | 68 | #tema/pesos #tema/interpretabilidade #tema/benchmark |
| [OPLoRA: Orthogonal Projection LoRA Prevents Catastrophic Forgetting during Parameter-Efficient Fine-Tuning](../Papers/ajuste-fino-e-fusao/2510.13003-oplora-orthogonal-projection-lora-prevents-catastrophic.md) | 2025 | metodo | 40 | #tema/lora #tema/peft #tema/esquecimento #tema/pesos #tema/teoria |
| [A Survey of Weight Space Learning: Understanding, Representation, and Generation](../Papers/interpretabilidade/2603.10090-a-survey-of-weight-space-learning-understanding.md) | 2026 | survey | 33 | #tema/pesos #tema/survey #tema/teoria |
| [Interpretability in Parameter Space: Minimizing Mechanistic Description Length with Attribution-based Parameter Decomposition](../Papers/interpretabilidade/2501.14926-interpretability-in-parameter-space-minimizing-mechanistic.md) | 2025 | metodo | 30 | #tema/interpretabilidade #tema/pesos #tema/circuitos |
| [BitNet v2: Native 4-bit Activations with Hadamard Transformation for 1-bit LLMs](../Papers/quantizacao-e-compressao/2504.18415-bitnet-v2-native-4-bit-activations-with-hadamard.md) | 2025 | metodo | 21 | #tema/quantizacao #tema/baixa-precisao #tema/pesos |
| [WeightBench: Evaluating Language Models as Weight-Space Programmers](../Papers/modelos-pequenos-e-local/2611.18553-weightbench-evaluating-language-models-as-weight-space.md) | 2026 | benchmark | 20 | #tema/pesos #tema/benchmark #tema/avaliacao |
| [SINQ: Sinkhorn-Normalized Quantization for Calibration-Free Low-Precision LLM Weights](../Papers/quantizacao-e-compressao/2509.22944-sinq-sinkhorn-normalized-quantization-for-calibration-free.md) | 2025 | metodo | 17 | #tema/quantizacao #tema/baixa-precisao #tema/pesos |
| [TWLA: Achieving Ternary Weights and Low-Bit Activations for LLMs via Post-Training Quantization](../Papers/quantizacao-e-compressao/2606.13054-twla-achieving-ternary-weights-and-low-bit-activations-for.md) | 2026 | metodo | 15 | #tema/quantizacao #tema/baixa-precisao #tema/pesos |
| [Leveraging Submodule Linearity Enhances Task Arithmetic Performance in LLMs](../Papers/ajuste-fino-e-fusao/2504.10902-leveraging-submodule-linearity-enhances-task-arithmetic.md) | 2025 | metodo | 15 | #tema/fusao #tema/teoria #tema/pesos #tema/otimizador |
| [PTQ1.61: Push the Real Limit of Extremely Low-Bit Post-Training Quantization Methods for Large Language Models](../Papers/quantizacao-e-compressao/2502.13179-ptq1-61-push-the-real-limit-of-extremely-low-bit-post.md) | 2025 | metodo | 14 | #tema/quantizacao #tema/baixa-precisao #tema/pesos |
| [Model Merging in the Era of Large Language Models: Methods, Applications, and Future Directions](../Papers/ajuste-fino-e-fusao/2603.09938-model-merging-in-the-era-of-large-language-models-methods.md) | 2026 | survey | 14 | #tema/fusao #tema/survey #tema/pesos #tema/moe #tema/evolutivo |
| [Weight Space Programming for Vision Language Model Repair](../Papers/codigo/2611.23615-weight-space-programming-for-vision-language-model-repair.md) | 2026 | analise | 9 | #tema/pesos #tema/multimodal #tema/visao #tema/interpretabilidade #tema/robustez |
| [PiCa: Parameter-Efficient Fine-Tuning with Column Space Projection](../Papers/ajuste-fino-e-fusao/2505.20211-pica-parameter-efficient-fine-tuning-with-column-space.md) | 2025 | metodo | 7 | #tema/peft #tema/lora #tema/teoria #tema/pesos |
| [LayerNorm: A key component in parameter-efficient fine-tuning](../Papers/ajuste-fino-e-fusao/2403.20284-layernorm-a-key-component-in-parameter-efficient-fine-tuning.md) | 2024 | analise | 7 | #tema/peft #tema/pesos #tema/esparsidade #tema/avaliacao |
| [H-Scale: Hessian-Guided Scale Refinement for NVFP4 Sub-Byte LLM Inference](../Papers/quantizacao-e-compressao/2608.28113-h-scale-hessian-guided-scale-refinement-for-nvfp4-sub-byte.md) | 2026 | metodo | 6 | #tema/quantizacao #tema/baixa-precisao #tema/pesos #tema/calibracao |
| [WeightCLIP: Aligning Datasets and Models for Weight Space Learning](../Papers/interpretabilidade/2607.03551-weightclip-aligning-datasets-and-models-for-weight-space.md) | 2026 | metodo | 5 | #tema/pesos #tema/embeddings |
| [All for 1-Bit: Towards Genuine 1-Bit Post-Training Quantization for LLMs](../Papers/quantizacao-e-compressao/2609.06161-all-for-1-bit-towards-genuine-1-bit-post-training.md) | 2026 | metodo | 4 | #tema/quantizacao #tema/baixa-precisao #tema/pesos |
| [Self-Upgrading Embodied Agents](../Papers/memoria-rag-contexto/2611.31117-self-upgrading-embodied-agents.md) | 2026 | metodo | 4 | #tema/agentes #tema/continual #tema/interpretabilidade #tema/robotica #tema/pesos |
| [NanoQuant: Efficient Sub-1-Bit Quantization of Large Language Models](../Papers/quantizacao-e-compressao/2602.06694-nanoquant-efficient-sub-1-bit-quantization-of-large.md) | 2026 | metodo | 3 | #tema/quantizacao #tema/baixa-precisao #tema/pesos #tema/custo |
| [Infinite-Parameter LLMs: Generating and Adapting Weights from Live Data](../Papers/pretreino-e-dados/2609.18842-infinite-parameter-llms-generating-and-adapting-weights.md) | 2026 | metodo | 2 | #tema/pesos #tema/lora #tema/memoria #tema/contexto-longo |
| [Softmax Reparameterization for Output-Head Quantization](../Papers/modelos-pequenos-e-local/2609.31291-softmax-reparameterization-for-output-head-quantization.md) | 2026 | metodo | 1 | #tema/quantizacao #tema/baixa-precisao #tema/modelos-pequenos #tema/pesos |
| [How Fragile Is On-Device Language Model Safety? Localizing Safety-Critical Parameters for Sparse Fault Analysis](../Papers/modelos-pequenos-e-local/2610.09000-how-fragile-is-on-device-language-model-safety-localizing.md) | 2026 | analise | 1 | #tema/seguranca #tema/on-device #tema/interpretabilidade #tema/pesos #tema/modelos-pequenos #tema/robustez |
| [Layer-wise CPU-GPU Scheduling for LLM Inference on Memory-Limited Consumer GPUs](../Papers/modelos-pequenos-e-local/2611.01393-layer-wise-cpu-gpu-scheduling-for-llm-inference-on-memory.md) | 2026 | sistema | 1 | #tema/gpu #tema/cpu #tema/serving #tema/latencia #tema/pesos |
| [Interfaces and Modules: A Scalable Representation for Weight-Space Learning across Architectures](../Papers/interpretabilidade/2610.21995-interfaces-and-modules-a-scalable-representation-for-weight.md) | 2026 | metodo | 1 | #tema/interpretabilidade #tema/pesos #tema/escala |
| [Weight Space Reasoning: Reading and Writing Weights of Computer Vision Models](../Papers/interpretabilidade/2612.13259-weight-space-reasoning-reading-and-writing-weights-of.md) | 2026 | metodo | 1 | #tema/interpretabilidade #tema/pesos #tema/multimodal #tema/visao |
| [The Communication Map of a Transformer](../Papers/interpretabilidade/2608.22007-the-communication-map-of-a-transformer.md) | 2026 | metodo | 1 | #tema/interpretabilidade #tema/circuitos #tema/atencao #tema/pesos |
| [Finite Probes Suffice: Identifiability and Universality for Weight-Space Learning](../Papers/interpretabilidade/2609.33901-finite-probes-suffice-identifiability-and-universality-for.md) | 2026 | metodo | 1 | #tema/pesos #tema/probing #tema/interpretabilidade #tema/teoria |
| [Unmerge: Efficient Machine Unlearning via Task Arithmetic](../Papers/ajuste-fino-e-fusao/2609.38895-unmerge-efficient-machine-unlearning-via-task-arithmetic.md) | 2026 | metodo | 1 | #tema/fusao #tema/privacidade #tema/pesos |
| [A Deafening Silence: Catastrophic Forgetting Lives in the Output Embeddings of Tokens the Data Never Speaks](../Papers/ajuste-fino-e-fusao/2610.09835-a-deafening-silence-catastrophic-forgetting-lives-in-the.md) | 2026 | analise | 1 | #tema/esquecimento #tema/continual #tema/otimizador #tema/lora #tema/pesos |
| [Not All Task Vectors Need Equal Rank: Energy-Proportional Allocation for Model Merging](../Papers/ajuste-fino-e-fusao/2609.24517-not-all-task-vectors-need-equal-rank-energy-proportional.md) | 2026 | metodo | 1 | #tema/fusao #tema/pesos #tema/teoria |
| [Orthogonal Yet Coupled: Decoupling Geometric Components for Model Merging](../Papers/ajuste-fino-e-fusao/2609.37564-orthogonal-yet-coupled-decoupling-geometric-components-for.md) | 2026 | metodo | 1 | #tema/fusao #tema/pesos #tema/teoria |
| [PGSB: Pretrained-Guided Shared Basis for LoRA Model Merging](../Papers/ajuste-fino-e-fusao/2610.14558-pgsb-pretrained-guided-shared-basis-for-lora-model-merging.md) | 2026 | metodo | 1 | #tema/lora #tema/peft #tema/fusao #tema/pesos |
| [AF-Muon: An AdamW-Free Muon Optimizer for Tied-Embedding Models](../Papers/pretreino-e-dados/2610.01395-af-muon-an-adamw-free-muon-optimizer-for-tied-embedding.md) | 2026 | metodo | 0 | #tema/otimizador #tema/embeddings #tema/pesos #tema/esparsidade |
| [Understanding the Weight Averaging Mechanism in LLM Training for Post-Training Quantization](../Papers/quantizacao-e-compressao/2610.05329-understanding-the-weight-averaging-mechanism-in-llm.md) | 2026 | analise | 0 | #tema/quantizacao #tema/pretreino #tema/pesos |
| [ProQuant: Preserving Expert Quality over Quantity in Ultra-Low-Bit Quantization of Mixture-of-Experts Models](../Papers/quantizacao-e-compressao/2610.30779-proquant-preserving-expert-quality-over-quantity-in-ultra.md) | 2026 | metodo | 0 | #tema/moe #tema/quantizacao #tema/baixa-precisao #tema/poda #tema/pesos |
| [LIRQuant: An Efficient Locally Isolated Rotation Quantization Method for Large Language Models](../Papers/quantizacao-e-compressao/2610.25675-lirquant-an-efficient-locally-isolated-rotation.md) | 2026 | metodo | 0 | #tema/quantizacao #tema/baixa-precisao #tema/pesos #tema/kernel #tema/latencia |
| [See it, Say it, Sorted: Mechanistic Diagnosis and Parameter-Space Mitigation of Emergent Misalignment in LLMs](../Papers/seguranca-e-honestidade/2609.34970-see-it-say-it-sorted-mechanistic-diagnosis-and-parameter.md) | 2026 | metodo | 0 | #tema/alinhamento #tema/interpretabilidade #tema/seguranca #tema/pesos |
| [How Language Structure Shapes Cross-Lingual Model Merging](../Papers/ajuste-fino-e-fusao/2612.27812-how-language-structure-shapes-cross-lingual-model-merging.md) | 2026 | analise | 0 | #tema/multilingue #tema/fusao #tema/traducao #tema/vies #tema/pesos |

## Recursos, repositórios e datasets (7)

- [chrishayuk/larql](https://github.com/chrishayuk/larql): Banco de dados computacional e engine de execução em Rust voltado a interpretabilidade mecanicista e engenharia de modelos.
- [Haiyang-W/TokenFormer](https://github.com/Haiyang-W/TokenFormer): Implementação oficial do TokenFormer, paper em destaque no ICLR 2025 que repensa o escalonamento de Transformers tratando parâmetros do modelo como tokens.
- [ai-safety-foundation/sparse_autoencoder](https://github.com/ai-safety-foundation/sparse_autoencoder): Implementação em Python de autoencoders esparsos (SAEs) para interpretabilidade mecanicista de modelos de linguagem.
- [weightspacelabs/theta-embeddings](https://huggingface.co/datasets/weightspacelabs/theta-embeddings): Tabelas com embeddings de 50 mil modelos em três backbones Theta (200M, 1B e 3B), cada modelo representado como um latente de 128 dimensões, com categorias grosseiras usadas para colorir os mapas.
- [lucidrains/mixture-of-experts](https://github.com/lucidrains/mixture-of-experts): Implementação em PyTorch de Mixture of Experts com gating esparso, voltada a aumentar massivamente a contagem de parâmetros de modelos de linguagem. Licença MIT.
- [OpenMOSS/Llamascopium](https://github.com/OpenMOSS/Llamascopium): Framework em Python para treinar, analisar e visualizar sparse autoencoders e outros métodos de interpretabilidade, incluindo rastreamento de circuitos. Focado em interpretabilidade mecanística de modelos de linguagem.
- [TransformerLensOrg/TransformerLens](https://github.com/TransformerLensOrg/TransformerLens): Biblioteca em Python, com licença MIT, para interpretabilidade mecanística de modelos de linguagem no estilo GPT.

## Posts (13)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [Quantização com grade espiral girada supera NF4 e INT4](../Posts/X/2026-12-25-quantizacao-com-grade-espiral-girada-supera-nf4-e.md) | @unifiedenergy11 | X | 2026-12-25 |
| [LLM escreve pesos de Transformers looped sem gradiente descendente](../Posts/X/2026-12-25-llm-escreve-pesos-de-transformers-looped-sem.md) | @AhmedHeaklAI | X | 2026-12-25 |
| [Stress test do Plato’s Key mostra direção forte sem transferir respostas](../Posts/X/2026-12-22-stress-test-do-platos-key-mostra-direcao-forte-sem.md) | @latentone_ | X | 2026-12-22 |
| [Plato’s Key gera novas linhas de pesquisa entre LLMs](../Posts/X/2026-12-21-platos-key-gera-novas-linhas-de-pesquisa-entre-llms.md) | @viviencheng__ | X | 2026-12-21 |
| [Fast Weight External Memory dá memória sem gradientes em tempo de teste](../Posts/X/2026-12-21-fast-weight-external-memory-da-memoria-sem.md) | @paperswithcodee | X | 2026-12-21 |
| [Sondas causais revelam dois mecanismos por trás do mesmo ganho](../Posts/X/2026-12-20-sondas-causais-revelam-dois-mecanismos-por-tras-do.md) | @gurtej__gill_ | X | 2026-12-20 |
| [Weight Space Labs apresenta Theta, modelo de fundação de redes neurais](../Posts/X/2026-12-18-weight-space-labs-apresenta-theta-modelo-de.md) | @WeightSpaceLabs | X | 2026-12-18 |
| [Post relata iWSP, método em que um agente escreve os pesos em código](../Posts/X/2026-12-18-post-relata-iwsp-metodo-em-que-um-agente-escreve-os.md) | @thesupermannx | X | 2026-12-18 |
| [Scaler 1: LoRA rank-32 para programar no espaço de pesos do Inkling-2-Mini](../Posts/X/2026-12-14-scaler-1-lora-rank-32-para-programar-no-espaco-de.md) | @HassamAbdulGani | X | 2026-12-14 |
| [Interpretabilidade mecânica acelera a auto-melhoria recursiva, argumenta autor](../Posts/X/2026-12-12-interpretabilidade-mecanica-acelera-a-auto-melhoria.md) | @policytensor | X | 2026-12-12 |
| [LLM atua como interpretador de outro LLM: pesos do GPT-2 ou Qwen vão no prompt](../Posts/X/2026-12-09-llm-atua-como-interpretador-de-outro-llm-pesos-do.md) | @xingyudang | X | 2026-12-09 |
| [Site mapeia a resposta do Qwen 3 ao ajustar neurônios individuais](../Posts/Threads/2026-10-28-site-mapeia-a-resposta-do-qwen-3-ao-ajustar.md) | @bryan.manuele | Threads | 2026-10-28 |
| [Bartowski muda quantização de GGUF para precisão por tensor medida](../Posts/X/2026-09-11-bartowski-muda-quantizacao-de-gguf-para-precisao.md) | @TeksEdge | X | 2026-09-11 |
