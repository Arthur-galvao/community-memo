---
tags: [tema/continual]
---
# Aprendizado contínuo (continual learning)

Aprendizado contínuo é o treino sequencial em tarefas ou dados que chegam ao longo do tempo, sem esquecer o que foi aprendido antes. Ele permite atualizar o modelo sem retreiná-lo do zero a cada mudança. O equilíbrio é entre plasticidade e estabilidade: aprender rápido o novo tende a sobrescrever o antigo, e reter demais dificulta a adaptação.

**Temas vizinhos:** [Esquecimento catastrófico](esquecimento.md), [LoRA (Low-Rank Adaptation)](lora.md), [PEFT (ajuste eficiente de parâmetros)](peft.md), [Fusão de modelos (model merging)](fusao.md), [Agentes (agents)](agentes.md), [Ajuste por instruções (instruction tuning)](instrucao.md)

[Início](../README.md)

## Papers (25)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [Boosting Continual Learning of Vision-Language Models via Mixture-of-Experts Adapters](../Papers/multimodal-e-mundo/2403.11549-boosting-continual-learning-of-vision-language-models-via.md) | 2024 | metodo | 376 | #tema/multimodal #tema/moe #tema/peft #tema/continual #tema/esquecimento #tema/visao |
| [Continual Learning for Large Language Models: A Survey](../Papers/ajuste-fino-e-fusao/2402.01364-continual-learning-for-large-language-models-a-survey.md) | 2024 | survey | 355 | #tema/continual #tema/survey #tema/esquecimento #tema/instrucao #tema/alinhamento #tema/rag |
| [Scaling Diffusion Language Models via Adaptation from Autoregressive Models](../Papers/arquiteturas/2410.17891-scaling-diffusion-language-models-via-adaptation-from.md) | 2024 | modelo | 333 | #tema/difusao #tema/pretreino #tema/continual #tema/pesos-abertos #tema/escala |
| [Progressive Prompts: Continual Learning for Language Models](../Papers/ajuste-fino-e-fusao/2301.12314-progressive-prompts-continual-learning-for-language-models.md) | 2023 | metodo | 317 | #tema/continual #tema/esquecimento #tema/peft #tema/instrucao |
| [Localize-and-Stitch: Efficient Model Merging via Sparse Task Arithmetic](../Papers/ajuste-fino-e-fusao/2408.13656-localize-and-stitch-efficient-model-merging-via-sparse-task.md) | 2024 | metodo | 69 | #tema/fusao #tema/esparsidade #tema/poda #tema/continual |
| [LeanAgent: Lifelong Learning for Formal Theorem Proving](../Papers/matematica-e-ciencia/2410.06209-leanagent-lifelong-learning-for-formal-theorem-proving.md) | 2024 | metodo | 49 | #tema/continual #tema/esquecimento #tema/prova-formal #tema/lean #tema/evolutivo |
| [Analyzing Mitigation Strategies for Catastrophic Forgetting in End-to-End Training of Spoken Language Models](../Papers/ajuste-fino-e-fusao/2505.17496-analyzing-mitigation-strategies-for-catastrophic-forgetting.md) | 2025 | analise | 20 | #tema/esquecimento #tema/continual #tema/fusao #tema/lora #tema/audio #tema/voz |
| [Unforgotten Safety: Preserving Safety Alignment of Large Language Models with Continual Learning](../Papers/ajuste-fino-e-fusao/2512.10150-unforgotten-safety-preserving-safety-alignment-of-large.md) | 2025 | analise | 19 | #tema/seguranca #tema/alinhamento #tema/esquecimento #tema/continual |
| [Emergent Abilities of Large Language Models under Continued Pretraining for Language Adaptation](../Papers/pretreino-e-dados/2506.00288-emergent-abilities-of-large-language-models-under-continued.md) | 2025 | analise | 12 | #tema/continual #tema/esquecimento #tema/multilingue #tema/pretreino #tema/dados #tema/avaliacao |
| [ICARE: cross-domain text classification with incremental class-aware representation and distillation learning](../Papers/quantizacao-e-compressao/2611.24959-icare-cross-domain-text-classification-with-incremental.md) | 2026 | metodo | 5 | #tema/destilacao #tema/esquecimento #tema/continual |
| [EmbodiedCLBench: Evaluating Continual Learning for Self-Evolving Embodied Agents](../Papers/agentes/2610.13021-embodiedclbench-evaluating-continual-learning-for-self.md) | 2026 | benchmark | 5 | #tema/continual #tema/benchmark #tema/agentes #tema/robotica #tema/avaliacao |
| [ASCENT: Online Test-Time Training of Long-Horizon Agents via Self-Distillation of Verified Experience](../Papers/memoria-rag-contexto/2610.05303-ascent-online-test-time-training-of-long-horizon-agents-via.md) | 2026 | metodo | 5 | #tema/agentes #tema/destilacao #tema/rl #tema/lora #tema/continual #tema/memoria |
| [Self-Upgrading Embodied Agents](../Papers/memoria-rag-contexto/2611.31117-self-upgrading-embodied-agents.md) | 2026 | metodo | 4 | #tema/agentes #tema/continual #tema/interpretabilidade #tema/robotica #tema/pesos |
| [Can Coding Agents Sustain Continual Evolution without Forgetting?](../Papers/codigo/2611.03219-can-coding-agents-sustain-continual-evolution-without.md) | 2026 | analise | 3 | #tema/harness #tema/agentes #tema/esquecimento #tema/continual #tema/evolutivo |
| [Continual Learning Mechanisms Compose for Long-Horizon Memorization](../Papers/ajuste-fino-e-fusao/2609.06986-continual-learning-mechanisms-compose-for-long-horizon.md) | 2026 | analise | 3 | #tema/continual #tema/esquecimento #tema/lora #tema/peft #tema/dados #tema/reproducibilidade |
| [DKL: Decoupled Knowledge Learning for Instruction-Tuned Language Models](../Papers/ajuste-fino-e-fusao/2609.02685-dkl-decoupled-knowledge-learning-for-instruction-tuned.md) | 2026 | metodo | 1 | #tema/fusao #tema/rag #tema/instrucao #tema/continual |
| [A Deafening Silence: Catastrophic Forgetting Lives in the Output Embeddings of Tokens the Data Never Speaks](../Papers/ajuste-fino-e-fusao/2610.09835-a-deafening-silence-catastrophic-forgetting-lives-in-the.md) | 2026 | analise | 1 | #tema/esquecimento #tema/continual #tema/otimizador #tema/lora #tema/pesos |
| [Revisiting Continual Learning in Language Models: A Three-Interface Diagnosis of Stability and Plasticity](../Papers/ajuste-fino-e-fusao/2611.30151-revisiting-continual-learning-in-language-models-a-three.md) | 2026 | analise | 1 | #tema/continual #tema/esquecimento #tema/avaliacao #tema/estatistica #tema/interpretabilidade |
| [Knowledge Circuits for Knowledge Manipulation in Large Language Models](../Papers/interpretabilidade/2612.09775-knowledge-circuits-for-knowledge-manipulation-in-large.md) | 2026 | metodo | 0 | #tema/edicao-de-conhecimento #tema/circuitos #tema/interpretabilidade #tema/continual |
| [Beyond Data Scaling: Representation-Centric Continued Pre-training for Vision-Language-Action Models](../Papers/multimodal-e-mundo/2608.27550-beyond-data-scaling-representation-centric-continued-pre.md) | 2026 | metodo |  | #tema/robotica #tema/multimodal #tema/pretreino #tema/continual #tema/escala #tema/pesos-abertos |
| [C-LoRA: Continual Low-Rank Adaptation for Pre-trained Visual Models](../Papers/ajuste-fino-e-fusao/2502.17920-c-lora-continual-low-rank-adaptation-for-pre-trained-visual.md) | 2025 | metodo |  | #tema/lora #tema/peft #tema/continual #tema/esquecimento #tema/fusao |
| [Replay-Free Continual Low-Rank Adaptation with Dynamic Memory](../Papers/ajuste-fino-e-fusao/2411.00623-replay-free-continual-low-rank-adaptation-with-dynamic.md) | 2024 | metodo |  | #tema/lora #tema/peft #tema/continual #tema/esquecimento #tema/memoria |
| [Geometry Conflict: Explaining and Controlling Forgetting in LLM Continual Post-Training](../Papers/ajuste-fino-e-fusao/2605.09608-geometry-conflict-explaining-and-controlling-forgetting-in.md) | 2026 | analise |  | #tema/fusao #tema/esquecimento #tema/continual #tema/teoria |
| [EWC-IA3: Adapter Geometry Determines Forgetting in Continual Parameter-Efficient Fine-Tuning](../Papers/ajuste-fino-e-fusao/2612.04849-ewc-ia3-adapter-geometry-determines-forgetting-in-continual.md) | 2026 | analise | 0 | #tema/peft #tema/continual #tema/esquecimento #tema/lora #tema/visao |
| [LiT: Towards Efficient Training for Continual Learning Intelligence](../Papers/ajuste-fino-e-fusao/2611.41224-lit-towards-efficient-training-for-continual-learning.md) | 2026 | metodo | 0 | #tema/continual #tema/lora #tema/peft #tema/esquecimento #tema/rl |

## Recursos, repositórios e datasets (3)

- [Human-Agent-Society/reef](https://github.com/Human-Agent-Society/reef): Infraestrutura em Python para agentes que se aprimoram continuamente, com licença Apache-2.0. Os tópicos incluem aprendizado contínuo, inferência, treino de LLM e reinforcement learning.
- [aiming-lab/MetaClaw](https://github.com/aiming-lab/MetaClaw): Projeto em Python e MIT em que o agente aprende e evolui apenas conversando, segundo o autor. Os tópicos incluem aprendizado contínuo, LoRA, meta-aprendizado, aprendizado online e reinforcement learning.
- [pjlab-sys4nlp/llama-moe](https://github.com/pjlab-sys4nlp/llama-moe): Projeto em Python que constrói modelos Mixture-of-Experts a partir do LLaMA com pré-treinamento contínuo, publicado na EMNLP 2024. Licença Apache-2.0.

## Posts (1)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [Inkling 2 Mini roda em MacBook com world models simbólicos](../Posts/X/2026-12-22-inkling-2-mini-roda-em-macbook-com-world-models.md) | @ysu_nlp | X | 2026-12-22 |
