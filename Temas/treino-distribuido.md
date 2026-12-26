---
tags: [tema/treino-distribuido]
---
# Treino distribuído

No treino distribuído, vários aceleradores dividem os dados, as camadas ou os próprios tensores do modelo. A divisão viabiliza modelos que não caberiam em um único dispositivo e reduz o tempo total de treino. O preço é a comunicação constante entre máquinas, que muitas vezes vira o gargalo e exige um equilíbrio cuidadoso entre paralelismo e complexidade operacional.

**Temas vizinhos:** [GPU (unidade de processamento gráfico)](gpu.md), [Otimizador](otimizador.md), [Escala (scaling)](escala.md), [Aprendizado por reforço (RL)](rl.md), [Mixture of Experts (MoE)](moe.md), [Decodificação especulativa (speculative decoding)](decodificacao-especulativa.md)

[Início](../README.md)

## Papers (24)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [AReaL: A Large-Scale Asynchronous Reinforcement Learning System for Language Reasoning](../Papers/codigo/2505.24298-areal-a-large-scale-asynchronous-reinforcement-learning.md) | 2025 | sistema | 372 | #tema/rl #tema/treino-distribuido #tema/gpu #tema/raciocinio |
| [Insights into DeepSeek-V3: Scaling Challenges and Reflections on Hardware for AI Architectures](../Papers/arquiteturas/2505.09343-insights-into-deepseek-v3-scaling-challenges-and.md) | 2025 | analise | 136 | #tema/moe #tema/kv-cache #tema/treino-distribuido #tema/baixa-precisao #tema/gpu #tema/relatorio-tecnico |
| [NorMuon: Making Muon more efficient and scalable](../Papers/pretreino-e-dados/2510.05491-normuon-making-muon-more-efficient-and-scalable.md) | 2025 | metodo | 107 | #tema/otimizador #tema/pretreino #tema/treino-distribuido |
| [MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement](../Papers/agentes/2610.11959-mimo-v2-6-scaling-reinforcement-learning-towards-self.md) | 2026 | modelo | 47 | #tema/rl #tema/moe #tema/treino-distribuido #tema/recompensa #tema/multimodal |
| [SpecForge: A Flexible and Efficient Open-Source Training Framework for Speculative Decoding](../Papers/inferencia/2603.18567-specforge-a-flexible-and-efficient-open-source-training.md) | 2026 | sistema | 38 | #tema/decodificacao-especulativa #tema/treino-distribuido #tema/pesos-abertos #tema/reproducibilidade |
| [MuLoCo: Muon is a practical inner optimizer for DiLoCo](../Papers/pretreino-e-dados/2505.23725-muloco-muon-is-a-practical-inner-optimizer-for-diloco.md) | 2025 | metodo | 23 | #tema/treino-distribuido #tema/otimizador #tema/escala |
| [FedSpaLLM: Federated Pruning of Large Language Models](../Papers/quantizacao-e-compressao/2410.14852-fedspallm-federated-pruning-of-large-language-models.md) | 2024 | metodo | 18 | #tema/poda #tema/esparsidade #tema/privacidade #tema/treino-distribuido |
| [Breaking Entropy Bounds: Accelerating RL Training via MTP with Rejection Sampling](../Papers/inferencia/2606.12370-breaking-entropy-bounds-accelerating-rl-training-via-mtp.md) | 2026 | metodo | 16 | #tema/decodificacao-especulativa #tema/rl #tema/treino-distribuido |
| [Accelerating RL Post-Training Rollouts via System-Integrated Speculative Decoding](../Papers/inferencia/2604.26779-accelerating-rl-post-training-rollouts-via-system.md) | 2026 | sistema | 15 | #tema/decodificacao-especulativa #tema/rl #tema/treino-distribuido #tema/serving |
| [DMuon: Efficient Distributed Muon Training with Near-Adam Overhead](../Papers/pretreino-e-dados/2606.27153-dmuon-efficient-distributed-muon-training-with-near-adam.md) | 2026 | sistema | 10 | #tema/otimizador #tema/treino-distribuido #tema/gpu #tema/kernel |
| [Scaling Scientific Discovery Environments for Turn-Level Agentic RL](../Papers/matematica-e-ciencia/2607.28990-scaling-scientific-discovery-environments-for-turn-level.md) | 2026 | metodo | 6 | #tema/rl #tema/agentes #tema/verificacao #tema/dados #tema/treino-distribuido #tema/ciencia |
| [ClawGym II: Exploring Black-Box RL on Agent Harness](../Papers/agentes/2608.16798-clawgym-ii-exploring-black-box-rl-on-agent-harness.md) | 2026 | metodo | 5 | #tema/harness #tema/rl #tema/grpo #tema/agentes #tema/treino-distribuido |
| [How Inner Optimizers Shape Replica Scaling](../Papers/pretreino-e-dados/2610.19064-how-inner-optimizers-shape-replica-scaling.md) | 2026 | analise | 4 | #tema/treino-distribuido #tema/otimizador #tema/escala #tema/estatistica |
| [Efficient Long-context Language Model Training by Core Attention Disaggregation](../Papers/memoria-rag-contexto/2510.18121-efficient-long-context-language-model-training-by-core.md) | 2025 | sistema | 3 | #tema/treino-distribuido #tema/atencao #tema/contexto-longo #tema/gpu #tema/escala |
| [Can Model Merging Improve Aggregation in DiLoCo?](../Papers/ajuste-fino-e-fusao/2607.03011-can-model-merging-improve-aggregation-in-diloco.md) | 2026 | metodo | 2 | #tema/fusao #tema/treino-distribuido #tema/otimizador |
| [TeleChat to Xing4: Advancing Frontier Agentic Models on Domestic Chips and Frameworks](../Papers/inferencia/2611.22115-telechat-to-xing4-advancing-frontier-agentic-models-on.md) | 2026 | modelo | 1 | #tema/relatorio-tecnico #tema/treino-distribuido #tema/decodificacao-especulativa #tema/esparsidade #tema/agentes |
| [Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism](../Papers/arquiteturas/1909.08053-megatron-lm-training-multi-billion-parameter-language.md) | 2019 | sistema |  | #tema/treino-distribuido #tema/gpu #tema/escala #tema/kernel |
| [Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity](../Papers/arquiteturas/2101.03961-switch-transformers-scaling-to-trillion-parameter-models.md) | 2021 | metodo |  | #tema/moe #tema/esparsidade #tema/treino-distribuido #tema/baixa-precisao |
| [ZeRO: Memory Optimizations Toward Training Trillion Parameter Models](../Papers/arquiteturas/1910.02054-zero-memory-optimizations-toward-training-trillion.md) | 2019 | sistema |  | #tema/treino-distribuido #tema/gpu #tema/otimizador #tema/escala #tema/memoria |
| [GShard: Scaling Giant Models with Conditional Computation and Automatic Sharding](../Papers/arquiteturas/2006.16668-gshard-scaling-giant-models-with-conditional-computation.md) | 2020 | sistema |  | #tema/moe #tema/treino-distribuido #tema/escala #tema/esparsidade |
| [Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](../Papers/pretreino-e-dados/2104.04473-efficient-large-scale-language-model-training-on-gpu.md) | 2021 | sistema |  | #tema/treino-distribuido #tema/escala #tema/gpu #tema/pesos-abertos |
| [Rennala NSGD: Asynchronous Stochastic Optimization Beyond Euclidean Geometry](../Papers/pretreino-e-dados/2610.38773-rennala-nsgd-asynchronous-stochastic-optimization-beyond.md) | 2026 | teoria | 0 | #tema/otimizador #tema/treino-distribuido #tema/teoria #tema/estatistica |
| [TACO: Ternary Absolute-max Column-wise One-sparse Optimizer for LLM Fine-Tuning](../Papers/pretreino-e-dados/2610.02199-taco-ternary-absolute-max-column-wise-one-sparse-optimizer.md) | 2026 | metodo | 0 | #tema/otimizador #tema/peft #tema/gpu #tema/treino-distribuido |
| [DMuon-2: Scaling Matrix Optimizers in Data Parallelism with Topology-Aware Matrix Ownership and Communication](../Papers/pretreino-e-dados/2611.07084-dmuon-2-scaling-matrix-optimizers-in-data-parallelism-with.md) | 2026 | sistema | 0 | #tema/treino-distribuido #tema/otimizador #tema/gpu |

## Recursos, repositórios e datasets (18)

- [THUDM/slime](https://github.com/THUDM/slime): Framework de treinamento de LLMs voltado para escala de RL, segundo a descrição do projeto. Escrito em Python, sob licença Apache-2.0.
- [kubeflow/trainer](https://github.com/kubeflow/trainer): Componente do Kubeflow para treinamento distribuído de modelos de IA e fine-tuning de LLMs em Kubernetes, com suporte a GPUs.
- [whitecircle/halo](https://github.com/whitecircle/halo): Framework open-source da White Circle em Python para treinar modelos grandes de linguagem e multimodais. Os tópicos incluem treino distribuído, GRPO, LoRA, PEFT, MoE e paralelismo de modelo.
- [stas00/ml-engineering](https://github.com/stas00/ml-engineering): Livro aberto sobre engenharia de machine learning, com material sobre GPUs, inferência, redes, depuração, escalabilidade e PyTorch. Escrito em Python sob CC-BY-SA-4.0.
- [NVIDIA-NeMo/labs-molt](https://github.com/NVIDIA-NeMo/labs-molt): Framework de reinforcement learning em Python sob Apache-2.0, descrito como escalável, agêntico e nativo do HuggingFace, com cerca de 9 mil linhas. Os tópicos citam RLVR, RLHF, FSDP e paralelismo de contexto, especialistas e tensores.
- [Vxtzq/CrowdGPT](https://github.com/Vxtzq/CrowdGPT): Framework open source em HTML sob GPL-3.0 que busca treinar IA de forma colaborativa sem data centers, com tópicos em dataset e pesos de modelo.
- [AI-Hypercomputer/maxtext](https://github.com/AI-Hypercomputer/maxtext): Implementação de LLM em JAX descrita como simples, performante e escalável, com suporte a modelos como Gemma, Llama, Mistral e DeepSeek. Em Python, licença Apache-2.0.
- [OpenRLHF/OpenRLHF](https://github.com/OpenRLHF/OpenRLHF): Framework de aprendizado por reforço para agentes em LLMs, descrito como fácil de usar, escalável e de alto desempenho, baseado em Ray. Suporta PPO, DAPO, REINFORCE++, VLM, TIS, vLLM e RL assíncrono. Python, licença Apache-2.0.
- [hiyouga/EasyR1](https://github.com/hiyouga/EasyR1): Framework eficiente e escalável de treinamento RL multimodal baseado no veRL, escrito em Python.
- [radixark/miles](https://github.com/radixark/miles): Framework de RL voltado a empresas para pós-treino de LLM e VLM, derivado do slime e evoluindo em conjunto com ele. Licença Apache-2.0.
- [PaddlePaddle/PaddleNLP](https://github.com/PaddlePaddle/PaddleNLP): Biblioteca em Python para NLP e LLMs com um grande zoo de modelos, incluindo BERT, ERNIE e LLaMA. Os tópicos citam treino distribuído, compressão, embeddings e busca neural.
- [Megatron-LM](https://github.com/NVIDIA/Megatron-LM): Framework para pré-treino e pós-treino distribuído de modelos generativos de IA. Publica guias de instalação e resumos de desempenho com configurações de paralelismo e throughput de treino.
- [DeepSpeed](https://github.com/microsoft/DeepSpeed): Biblioteca de otimização para tornar treino e inferência distribuídos fáceis, eficientes e efetivos. O repositório lista os modelos de grande escala treinados com ela.
- [GPT-NeoX](https://github.com/EleutherAI/gpt-neox): Implementação de transformers autorregressivos com paralelismo de modelo em GPUs, baseada em Megatron e DeepSpeed. É a biblioteca da EleutherAI para treinar LLMs em escala, usada por dezenas de organizações e em modelos como Pythia e StableLM.
- [verl: Volcano Engine Reinforcement Learning for LLMs](https://github.com/verl-project/verl): Biblioteca de treino com RL para LLMs iniciada pelo time ByteDance Seed e versão aberta do framework HybridFlow. Suporta PPO, GRPO, DAPO, GSPO, ReMax, REINFORCE++, RLOO e PRIME, com backends FSDP, Megatron-LM, vLLM e SGLang.
- [DeepSpeed-Chat](https://github.com/microsoft/DeepSpeedExamples/tree/master/applications/DeepSpeed-Chat): Sistema aberto que implementa o pipeline InstructGPT de três etapas (SFT, reward model e RLHF com PPO) em escala. O Hybrid Engine acelera geração e treino, com ganhos reportados de até 15× sobre sistemas de RLHF anteriores.
- [verl](https://github.com/volcengine/verl): Biblioteca de treino por reforço para LLMs inspirada no Volcano Engine. É usada para rodar algoritmos como GRPO e PPO em modelos de raciocínio.
- [Axolotl — Free and Open Source LLM Fine-tuning Framework](https://docs.axolotl.ai/): Framework aberto para ajuste fino de LLMs, com referência de configuração e guias de LoRA, otimizações de LoRA, QLoRA com FSDP e MoE LoRA em NVFP4. A documentação cita suporte recente a modelos como Mistral Large 4 e melhorias de treino distribuído com LoRA.

## Posts (7)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [Polyphase Looped Language Models treina loops com mais estabilidade](../Posts/X/2026-12-25-polyphase-looped-language-models-treina-loops-com.md) | @zekunwang28 | X | 2026-12-25 |
| [Nesterov Policy Optimization estabiliza RL assíncrono sem esquecimento](../Posts/X/2026-12-25-nesterov-policy-optimization-estabiliza-rl.md) | @paperswithcodee | X | 2026-12-25 |
| [Lab brasileiro treina embeddings abertos por cerca de US$ 4](../Posts/X/2026-12-24-lab-brasileiro-treina-embeddings-abertos-por-cerca.md) | @daayoff | X | 2026-12-24 |
| [Prime Intellect detalha INTELLECT-4: 5M rollouts em 9.5 dias de RL](../Posts/X/2026-12-19-prime-intellect-detalha-intellect-4-5m-rollouts-em.md) | @PrimeIntellect | X | 2026-12-19 |
| [Livro do time de pós-treino da Hugging Face cobre o pipeline de treinar um LLM](../Posts/Reddit/2026-12-15-livro-do-time-de-pos-treino-da-hugging-face-cobre-o.md) | u/lewtun | Reddit | 2026-12-15 |
| [NVIDIA usa TensorRT LLM como rollout no NeMo RL e lidera tempo de treino GRPO](../Posts/X/2026-12-14-nvidia-usa-tensorrt-llm-como-rollout-no-nemo-rl-e.md) | @NVIDIAAIInfra | X | 2026-12-14 |
| [DeepSeek: V4.1-Flash-1214 melhora em kernels e infraestrutura usados no próprio treino](../Posts/X/2026-12-14-deepseek-v4-1-flash-1214-melhora-em-kernels-e.md) | @deepseek_ai | X | 2026-12-14 |
