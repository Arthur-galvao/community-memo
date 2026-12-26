---
tags: [tema/otimizador]
---
# Otimizador

O otimizador decide como transformar o gradiente em atualizações dos parâmetros, seja com SGD e momento, seja com métodos adaptativos. Ele influencia a velocidade da convergência e a estabilidade diante de escalas de gradiente muito diferentes. Métodos mais sofisticados cobram memória extra e mais sensibilidade a hiperparâmetros, além de comunicação pesada no treino distribuído.

**Temas vizinhos:** [PEFT (ajuste eficiente de parâmetros)](peft.md), [Teoria](teoria.md), [Escala (scaling)](escala.md), [LoRA (Low-Rank Adaptation)](lora.md), [Pré-treino (pretraining)](pretreino.md), [Treino distribuído](treino-distribuido.md)

[Início](../README.md)

## Papers (55)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](../Papers/pos-treino-e-rl/2507.19457-gepa-reflective-prompt-evolution-can-outperform.md) | 2025 | metodo | 858 | #tema/otimizador #tema/rl #tema/evolutivo #tema/agentes |
| [Muon is Scalable for LLM Training](../Papers/pretreino-e-dados/2502.16982-muon-is-scalable-for-llm-training.md) | 2025 | metodo | 585 | #tema/otimizador #tema/pretreino #tema/escala #tema/moe #tema/pesos-abertos |
| [GDPO: Group reward-Decoupled Normalization Policy Optimization for Multi-reward RL Optimization](../Papers/pos-treino-e-rl/2601.05242-gdpo-group-reward-decoupled-normalization-policy.md) | 2026 | metodo | 273 | #tema/grpo #tema/rl #tema/recompensa #tema/otimizador #tema/codigo |
| [NorMuon: Making Muon more efficient and scalable](../Papers/pretreino-e-dados/2510.05491-normuon-making-muon-more-efficient-and-scalable.md) | 2025 | metodo | 107 | #tema/otimizador #tema/pretreino #tema/treino-distribuido |
| [Model Merging by Uncertainty-Based Gradient Matching](../Papers/ajuste-fino-e-fusao/2310.12808-model-merging-by-uncertainty-based-gradient-matching.md) | 2023 | metodo | 104 | #tema/fusao #tema/teoria #tema/otimizador #tema/pesos |
| [Variational Learning is Effective for Large Deep Networks](../Papers/ajuste-fino-e-fusao/2402.17641-variational-learning-is-effective-for-large-deep-networks.md) | 2024 | metodo | 77 | #tema/otimizador #tema/teoria #tema/fusao |
| [Seeing is Believing: Brain-Inspired Modular Training for Mechanistic Interpretability](../Papers/interpretabilidade/2305.08746-seeing-is-believing-brain-inspired-modular-training-for.md) | 2023 | metodo | 67 | #tema/interpretabilidade #tema/otimizador |
| [DePT: Decomposed Prompt Tuning for Parameter-Efficient Fine-tuning](../Papers/ajuste-fino-e-fusao/2309.05173-dept-decomposed-prompt-tuning-for-parameter-efficient-fine.md) | 2023 | metodo | 60 | #tema/peft #tema/lora #tema/otimizador #tema/custo |
| [QuEST: Stable Training of LLMs with 1-Bit Weights and Activations](../Papers/quantizacao-e-compressao/2502.05003-quest-stable-training-of-llms-with-1-bit-weights-and.md) | 2025 | metodo | 31 | #tema/quantizacao #tema/baixa-precisao #tema/otimizador #tema/kernel |
| [LiMuon: Light and Fast Muon Optimizer for Large Models](../Papers/pretreino-e-dados/2509.14562-limuon-light-and-fast-muon-optimizer-for-large-models.md) | 2025 | metodo | 28 | #tema/otimizador #tema/pretreino #tema/escala |
| [Low-rank Orthogonalization for Large-scale Matrix Optimization with Applications to Foundation Model Training](../Papers/pretreino-e-dados/2509.11983-low-rank-orthogonalization-for-large-scale-matrix.md) | 2025 | metodo | 25 | #tema/otimizador #tema/teoria |
| [MuLoCo: Muon is a practical inner optimizer for DiLoCo](../Papers/pretreino-e-dados/2505.23725-muloco-muon-is-a-practical-inner-optimizer-for-diloco.md) | 2025 | metodo | 23 | #tema/treino-distribuido #tema/otimizador #tema/escala |
| [The Newton-Muon Optimizer](../Papers/pretreino-e-dados/2604.01472-the-newton-muon-optimizer.md) | 2026 | metodo | 21 | #tema/otimizador #tema/teoria #tema/estatistica |
| [Bayesian Parameter-Efficient Fine-Tuning for Overcoming Catastrophic Forgetting](../Papers/ajuste-fino-e-fusao/2402.12220-bayesian-parameter-efficient-fine-tuning-for-overcoming.md) | 2024 | metodo | 20 | #tema/lora #tema/peft #tema/esquecimento #tema/otimizador #tema/estatistica |
| [LoRA meets Riemannion: Muon Optimizer for Parametrization-independent Low-Rank Adapters](../Papers/pretreino-e-dados/2507.12142-lora-meets-riemannion-muon-optimizer-for-parametrization.md) | 2025 | metodo | 17 | #tema/lora #tema/peft #tema/otimizador |
| [Leveraging Submodule Linearity Enhances Task Arithmetic Performance in LLMs](../Papers/ajuste-fino-e-fusao/2504.10902-leveraging-submodule-linearity-enhances-task-arithmetic.md) | 2025 | metodo | 15 | #tema/fusao #tema/teoria #tema/pesos #tema/otimizador |
| [Muon Optimizer Accelerates Grokking](../Papers/pretreino-e-dados/2504.16041-muon-optimizer-accelerates-grokking.md) | 2025 | analise | 14 | #tema/otimizador #tema/estatistica #tema/teoria |
| [How Learning Rate Decay Wastes Your Best Data in Curriculum-Based LLM Pretraining](../Papers/pretreino-e-dados/2511.18903-how-learning-rate-decay-wastes-your-best-data-in-curriculum.md) | 2025 | analise | 14 | #tema/dados #tema/pretreino #tema/otimizador #tema/escala |
| [Effective Quantization of Muon Optimizer States](../Papers/pretreino-e-dados/2509.23106-effective-quantization-of-muon-optimizer-states.md) | 2025 | metodo | 14 | #tema/quantizacao #tema/otimizador #tema/baixa-precisao |
| [Sharp Capacity Scaling of Spectral Optimizers in Learning Associative Memory](../Papers/pretreino-e-dados/2603.26554-sharp-capacity-scaling-of-spectral-optimizers-in-learning.md) | 2026 | teoria | 14 | #tema/otimizador #tema/teoria #tema/escala #tema/memoria |
| [To Use or not to Use Muon: How Simplicity Bias in Optimizers Matters](../Papers/pretreino-e-dados/2603.00742-to-use-or-not-to-use-muon-how-simplicity-bias-in-optimizers.md) | 2026 | teoria | 12 | #tema/otimizador #tema/teoria |
| [Know Where You're Going: Meta-Learning for Parameter-Efficient Fine-Tuning](../Papers/ajuste-fino-e-fusao/2205.12453-know-where-you-re-going-meta-learning-for-parameter.md) | 2022 | metodo | 11 | #tema/peft #tema/otimizador #tema/multilingue |
| [DMuon: Efficient Distributed Muon Training with Near-Adam Overhead](../Papers/pretreino-e-dados/2606.27153-dmuon-efficient-distributed-muon-training-with-near-adam.md) | 2026 | sistema | 10 | #tema/otimizador #tema/treino-distribuido #tema/gpu #tema/kernel |
| [Rethinking Data Curation in LLM Training: Online Reweighting Offers Better Generalization than Offline Methods](../Papers/pretreino-e-dados/2605.05227-rethinking-data-curation-in-llm-training-online-reweighting.md) | 2026 | metodo | 6 | #tema/dados #tema/pretreino #tema/otimizador |
| [WinQ: Accelerating Quantization-Aware Training of Language Models Around Saddle Points](../Papers/quantizacao-e-compressao/2605.17471-winq-accelerating-quantization-aware-training-of-language.md) | 2026 | metodo | 6 | #tema/quantizacao #tema/otimizador #tema/baixa-precisao #tema/teoria |
| [Towards Understanding the Power and Limits of the Muon Optimizer: A River-Valley Perspective](../Papers/pretreino-e-dados/2606.21514-towards-understanding-the-power-and-limits-of-the-muon.md) | 2026 | teoria | 5 | #tema/otimizador #tema/teoria #tema/escala |
| [How Inner Optimizers Shape Replica Scaling](../Papers/pretreino-e-dados/2610.19064-how-inner-optimizers-shape-replica-scaling.md) | 2026 | analise | 4 | #tema/treino-distribuido #tema/otimizador #tema/escala #tema/estatistica |
| [DOCSCHISEL: Adaptive Tool Documentation Optimization Framework for LLM Agents](../Papers/agentes/2608.10037-docschisel-adaptive-tool-documentation-optimization.md) | 2026 | metodo | 4 | #tema/ferramentas #tema/agentes #tema/harness #tema/otimizador |
| [Scale Weight Decay and Train Better](../Papers/pretreino-e-dados/2607.23777-scale-weight-decay-and-train-better.md) | 2026 | metodo | 3 | #tema/otimizador #tema/escala #tema/pretreino #tema/moe |
| [Do Frontier Model Ingredients Add Up? A Replicated Factorial Study of Small Language Models](../Papers/modelos-pequenos-e-local/2611.24540-do-frontier-model-ingredients-add-up-a-replicated-factorial.md) | 2026 | analise | 3 | #tema/modelos-pequenos #tema/moe #tema/otimizador #tema/hibrido #tema/reproducibilidade #tema/estatistica |
| [Approximate Muon with low-rank adapters](../Papers/ajuste-fino-e-fusao/2608.14492-approximate-muon-with-low-rank-adapters.md) | 2026 | metodo | 3 | #tema/otimizador #tema/lora #tema/peft |
| [ExpertMuon-Compass: Alignment-Guided Step Sizes for Mixture-of-Experts Training](../Papers/pretreino-e-dados/2610.04140-expertmuon-compass-alignment-guided-step-sizes-for-mixture.md) | 2026 | metodo | 2 | #tema/otimizador #tema/moe #tema/teoria #tema/estatistica |
| [Scaling Muon for Diffusion Transformers](../Papers/pretreino-e-dados/2608.20818-scaling-muon-for-diffusion-transformers.md) | 2026 | metodo | 2 | #tema/otimizador #tema/difusao #tema/escala #tema/kernel #tema/gpu |
| [TaRA: Training-Aware Low-Rank Adaptation Initialization](../Papers/ajuste-fino-e-fusao/2609.02639-tara-training-aware-low-rank-adaptation-initialization.md) | 2026 | metodo | 2 | #tema/lora #tema/peft #tema/otimizador |
| [Can Model Merging Improve Aggregation in DiLoCo?](../Papers/ajuste-fino-e-fusao/2607.03011-can-model-merging-improve-aggregation-in-diloco.md) | 2026 | metodo | 2 | #tema/fusao #tema/treino-distribuido #tema/otimizador |
| [Agentic Systems for Calibrating Cosmological Simulations](../Papers/matematica-e-ciencia/2610.40685-agentic-systems-for-calibrating-cosmological-simulations.md) | 2026 | metodo | 1 | #tema/agentes #tema/ciencia #tema/otimizador #tema/ferramentas |
| [Normalized Low-Rank Adaptation](../Papers/ajuste-fino-e-fusao/2608.31036-normalized-low-rank-adaptation.md) | 2026 | metodo | 1 | #tema/lora #tema/peft #tema/otimizador #tema/esquecimento |
| [Full Fine-Tuning is not the Problem: Why Adam Fails and SGD Succeeds in Few-Shot CLIP Adaptation](../Papers/ajuste-fino-e-fusao/2611.11152-full-fine-tuning-is-not-the-problem-why-adam-fails-and-sgd.md) | 2026 | analise | 1 | #tema/peft #tema/otimizador #tema/visao #tema/avaliacao |
| [A Deafening Silence: Catastrophic Forgetting Lives in the Output Embeddings of Tokens the Data Never Speaks](../Papers/ajuste-fino-e-fusao/2610.09835-a-deafening-silence-catastrophic-forgetting-lives-in-the.md) | 2026 | analise | 1 | #tema/esquecimento #tema/continual #tema/otimizador #tema/lora #tema/pesos |
| [ZeRO: Memory Optimizations Toward Training Trillion Parameter Models](../Papers/arquiteturas/1910.02054-zero-memory-optimizations-toward-training-trillion.md) | 2019 | sistema |  | #tema/treino-distribuido #tema/gpu #tema/otimizador #tema/escala #tema/memoria |
| [Quantization Everywhere with Rotated Fourier Surrogate](../Papers/arquiteturas/2612.00568-quantization-everywhere-with-rotated-fourier-surrogate.md) | 2026 | metodo | 0 | #tema/quantizacao #tema/baixa-precisao #tema/otimizador #tema/kernel |
| [Motif 2 12.7B technical report](../Papers/pretreino-e-dados/2511.07464-motif-2-12-7b-technical-report.md) | 2025 | modelo |  | #tema/pesos-abertos #tema/relatorio-tecnico #tema/atencao #tema/pretreino #tema/otimizador #tema/escala |
| [AF-Muon: An AdamW-Free Muon Optimizer for Tied-Embedding Models](../Papers/pretreino-e-dados/2610.01395-af-muon-an-adamw-free-muon-optimizer-for-tied-embedding.md) | 2026 | metodo | 0 | #tema/otimizador #tema/embeddings #tema/pesos #tema/esparsidade |
| [Rennala NSGD: Asynchronous Stochastic Optimization Beyond Euclidean Geometry](../Papers/pretreino-e-dados/2610.38773-rennala-nsgd-asynchronous-stochastic-optimization-beyond.md) | 2026 | teoria | 0 | #tema/otimizador #tema/treino-distribuido #tema/teoria #tema/estatistica |
| [TACO: Ternary Absolute-max Column-wise One-sparse Optimizer for LLM Fine-Tuning](../Papers/pretreino-e-dados/2610.02199-taco-ternary-absolute-max-column-wise-one-sparse-optimizer.md) | 2026 | metodo | 0 | #tema/otimizador #tema/peft #tema/gpu #tema/treino-distribuido |
| [DMuon-2: Scaling Matrix Optimizers in Data Parallelism with Topology-Aware Matrix Ownership and Communication](../Papers/pretreino-e-dados/2611.07084-dmuon-2-scaling-matrix-optimizers-in-data-parallelism-with.md) | 2026 | sistema | 0 | #tema/treino-distribuido #tema/otimizador #tema/gpu |
| [When Momentum Becomes Stale: Avoidable Forgetting in Muon at Language Model Data Switches](../Papers/pretreino-e-dados/2612.10927-when-momentum-becomes-stale-avoidable-forgetting-in-muon-at.md) | 2026 | analise | 0 | #tema/otimizador #tema/pretreino #tema/dados #tema/esquecimento |
| [Proximal Policy Optimization Algorithms](../Papers/pos-treino-e-rl/1707.06347-proximal-policy-optimization-algorithms.md) | 2017 | metodo |  | #tema/otimizador #tema/rl #tema/recompensa |
| [Aligning Training and Rollout Policies for End-to-End FP4 RL on Mixture-of-Experts LLMs](../Papers/quantizacao-e-compressao/2611.04376-aligning-training-and-rollout-policies-for-end-to-end-fp4.md) | 2026 | metodo | 0 | #tema/moe #tema/quantizacao #tema/baixa-precisao #tema/rl #tema/otimizador |
| [MiniCPM: Unveiling the Potential of Small Language Models with Scalable Training Strategies](../Papers/modelos-pequenos-e-local/2404.06395-minicpm-unveiling-the-potential-of-small-language-models.md) | 2024 | modelo |  | #tema/modelos-pequenos #tema/escala #tema/pretreino #tema/otimizador #tema/pesos-abertos |
| [Rotated Manifold Optimization for Low-Rank Adaptation](../Papers/ajuste-fino-e-fusao/2609.34264-rotated-manifold-optimization-for-low-rank-adaptation.md) | 2026 | metodo | 0 | #tema/lora #tema/peft #tema/otimizador #tema/teoria |
| [Flat-LoRA: Low-Rank Adaptation over a Flat Loss Landscape](../Papers/ajuste-fino-e-fusao/2409.14396-flat-lora-low-rank-adaptation-over-a-flat-loss-landscape.md) | 2024 | metodo |  | #tema/lora #tema/peft #tema/otimizador |
| [Mitigating Forgetting in Low Rank Adaptation](../Papers/ajuste-fino-e-fusao/2512.17720-mitigating-forgetting-in-low-rank-adaptation.md) | 2025 | metodo |  | #tema/lora #tema/peft #tema/esquecimento #tema/estatistica #tema/otimizador |
| [SOS-LoRA: Static Orthogonal-Subspace Low-Rank Adaptation with Fixed Multi-Scale Scaling](../Papers/ajuste-fino-e-fusao/2607.16252-sos-lora-static-orthogonal-subspace-low-rank-adaptation.md) | 2026 | metodo | 0 | #tema/lora #tema/peft #tema/fusao #tema/otimizador |
| [LAARA: Layer-Aware Adaptive Rank Allocation for Parameter-Efficient Fine-Tuning](../Papers/ajuste-fino-e-fusao/2607.19391-laara-layer-aware-adaptive-rank-allocation-for-parameter.md) | 2026 | metodo | 0 | #tema/lora #tema/peft #tema/otimizador #tema/estatistica |

## Recursos, repositórios e datasets (2)

- [labmlai/annotated_deep_learning_paper_implementations](https://github.com/labmlai/annotated_deep_learning_paper_implementations): Mais de 60 implementações e tutoriais de papers de deep learning com notas ao lado do código, cobrindo transformers, otimizadores, GANs, aprendizado por reforço, CapsNet e destilação. Escrito em Python com PyTorch, licença MIT.
- [DeepSpeed](https://github.com/microsoft/DeepSpeed): Biblioteca de otimização para tornar treino e inferência distribuídos fáceis, eficientes e efetivos. O repositório lista os modelos de grande escala treinados com ela.

## Posts (4)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [Gated and Higher-Rank Delta Learning generaliza atualizações residuais](../Posts/X/2026-12-25-gated-and-higher-rank-delta-learning-generaliza.md) | @yifanzhang_ | X | 2026-12-25 |
| [Nesterov Policy Optimization estabiliza RL assíncrono sem esquecimento](../Posts/X/2026-12-25-nesterov-policy-optimization-estabiliza-rl.md) | @paperswithcodee | X | 2026-12-25 |
| [Agente via MCP altera LR schedule usando índice de 360 técnicas](../Posts/X/2026-12-24-agente-via-mcp-altera-lr-schedule-usando-indice-de.md) | @wthagi | X | 2026-12-24 |
| [PhiloLM: modelo de 112M treinado do zero só com textos de filosofia](../Posts/Reddit/2026-11-21-philolm-modelo-de-112m-treinado-do-zero-so-com.md) | u/antcroca159 | Reddit | 2026-11-21 |
