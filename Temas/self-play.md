---
tags: [tema/self-play]
---
# Self-play

No self-play, o modelo gera problemas, soluções ou adversários e aprende com o resultado desse embate consigo mesmo. A abordagem reduz a dependência de dados rotulados e permite treinar além do corpus humano em domínios verificáveis. O risco é o colapso: sem verificadores externos e filtragem, o modelo pode otimizar um sinal que ele próprio produz e degradar suas respostas.

**Temas vizinhos:** [Aprendizado por reforço (RL)](rl.md), [Raciocínio (reasoning)](raciocinio.md), [Recompensa (reward)](recompensa.md), [Agentes (agents)](agentes.md), [Verificação (verification)](verificacao.md), [Busca (search)](busca.md)

[Início](../README.md)

## Papers (26)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [Self-Rewarding Language Models](../Papers/pos-treino-e-rl/2401.10020-self-rewarding-language-models.md) | 2024 | metodo | 868 | #tema/recompensa #tema/juiz-llm #tema/dpo #tema/self-play #tema/alinhamento |
| [Self-Play Fine-Tuning Converts Weak Language Models to Strong Language Models](../Papers/pos-treino-e-rl/2401.01335-self-play-fine-tuning-converts-weak-language-models-to.md) | 2024 | metodo | 737 | #tema/self-play #tema/instrucao #tema/dpo #tema/rl |
| [ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search](../Papers/pos-treino-e-rl/2406.03816-rest-mcts-llm-self-training-via-process-reward-guided-tree.md) | 2024 | metodo | 559 | #tema/raciocinio #tema/busca #tema/verificacao #tema/recompensa #tema/self-play |
| [Absolute Zero: Reinforced Self-play Reasoning with Zero Data](../Papers/pos-treino-e-rl/2505.03335-absolute-zero-reinforced-self-play-reasoning-with-zero-data.md) | 2025 | metodo | 477 | #tema/rl #tema/self-play #tema/raciocinio #tema/dados-sinteticos #tema/verificacao |
| [rStar-Math: Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking](../Papers/pos-treino-e-rl/2501.04519-rstar-math-small-llms-can-master-math-reasoning-with-self.md) | 2025 | metodo | 392 | #tema/raciocinio #tema/busca #tema/recompensa #tema/matematica #tema/self-play |
| [Self-Play Preference Optimization for Language Model Alignment](../Papers/pos-treino-e-rl/2405.00675-self-play-preference-optimization-for-language-model.md) | 2024 | metodo | 307 | #tema/rlhf #tema/dpo #tema/rl #tema/self-play #tema/recompensa |
| [Learning Performance-Improving Code Edits](../Papers/codigo/2302.07867-learning-performance-improving-code-edits.md) | 2023 | metodo | 198 | #tema/codigo #tema/dados #tema/avaliacao #tema/self-play |
| [Toward Self-Improvement of LLMs via Imagination, Searching, and Criticizing](../Papers/raciocinio/2404.12253-toward-self-improvement-of-llms-via-imagination-searching.md) | 2024 | metodo | 176 | #tema/raciocinio #tema/busca #tema/self-play #tema/recompensa #tema/rl |
| [Mutual Reasoning Makes Smaller LLMs Stronger Problem-Solvers](../Papers/modelos-pequenos-e-local/2408.06195-mutual-reasoning-makes-smaller-llms-stronger-problem-solvers.md) | 2024 | metodo | 169 | #tema/raciocinio #tema/self-play #tema/busca #tema/verificacao #tema/modelos-pequenos #tema/cot |
| [A Minimaximalist Approach to Reinforcement Learning from Human Feedback](../Papers/pos-treino-e-rl/2401.04056-a-minimaximalist-approach-to-reinforcement-learning-from.md) | 2024 | metodo | 165 | #tema/rlhf #tema/rl #tema/recompensa #tema/self-play #tema/teoria |
| [SPIRAL: Self-Play on Zero-Sum Games Incentivizes Reasoning via Multi-Agent Multi-Turn Reinforcement Learning](../Papers/pos-treino-e-rl/2506.24119-spiral-self-play-on-zero-sum-games-incentivizes-reasoning.md) | 2025 | metodo | 122 | #tema/self-play #tema/multiagente #tema/rl #tema/raciocinio #tema/agentes |
| [AutoAgent: A Fully-Automated and Zero-Code Framework for LLM Agents](../Papers/memoria-rag-contexto/2502.05957-autoagent-a-fully-automated-and-zero-code-framework-for-llm.md) | 2025 | sistema | 68 | #tema/agentes #tema/ferramentas #tema/multiagente #tema/self-play #tema/harness |
| [Vision-Zero: Scalable VLM Self-Improvement via Strategic Gamified Self-Play](../Papers/multimodal-e-mundo/2509.25541-vision-zero-scalable-vlm-self-improvement-via-strategic.md) | 2025 | metodo | 45 | #tema/multimodal #tema/self-play #tema/rl #tema/recompensa #tema/raciocinio #tema/agentes |
| [From Context to Skills: Can Language Models Learn from Context Skillfully?](../Papers/agentes/2604.27660-from-context-to-skills-can-language-models-learn-from.md) | 2026 | metodo | 27 | #tema/skills #tema/agentes #tema/self-play #tema/raciocinio |
| [EvoRubrics: Dynamic Rubrics as Rewards via Adversarial Co-Evolution for LLM Reinforcement Learning](../Papers/pos-treino-e-rl/2606.23038-evorubrics-dynamic-rubrics-as-rewards-via-adversarial-co.md) | 2026 | metodo | 26 | #tema/recompensa #tema/rl #tema/grpo #tema/juiz-llm #tema/self-play #tema/alinhamento |
| [SPADE: Self-Play in Adaptive Synthetic Executable Environments](../Papers/pos-treino-e-rl/2608.19197-spade-self-play-in-adaptive-synthetic-executable.md) | 2026 | metodo | 22 | #tema/self-play #tema/rl #tema/agentes #tema/ferramentas #tema/dados-sinteticos |
| [More Convincing, Not More Correct: Self-Play Reward Hacking of Reference-Free LLM Judges](../Papers/avaliacao/2607.05904-more-convincing-not-more-correct-self-play-reward-hacking.md) | 2026 | analise | 19 | #tema/recompensa #tema/self-play #tema/juiz-llm #tema/alinhamento |
| [Chain-of-Thought Reasoning is a Policy Improvement Operator](../Papers/raciocinio/2309.08589-chain-of-thought-reasoning-is-a-policy-improvement-operator.md) | 2023 | metodo | 18 | #tema/raciocinio #tema/cot #tema/rl #tema/self-play |
| [Self-Taught Self-Correction for Small Language Models](../Papers/modelos-pequenos-e-local/2503.08681-self-taught-self-correction-for-small-language-models.md) | 2025 | metodo | 9 | #tema/autocorrecao #tema/self-play #tema/modelos-pequenos #tema/raciocinio #tema/dados-sinteticos |
| [Self-Improving Language Models with Bidirectional Evolutionary Search](../Papers/codigo/2605.28814-self-improving-language-models-with-bidirectional.md) | 2026 | metodo | 6 | #tema/busca #tema/raciocinio #tema/self-play #tema/verificacao |
| [From RLVR to RLSVR: Task Transformation Induces Self-Verifiable Rewards for Open-Ended LLM Self-Improvement](../Papers/pos-treino-e-rl/2607.23802-from-rlvr-to-rlsvr-task-transformation-induces-self.md) | 2026 | metodo | 4 | #tema/self-play #tema/rl #tema/verificacao #tema/recompensa #tema/dados-sinteticos |
| [Self-Play Pretraining with Zero Data](../Papers/pretreino-e-dados/2609.30063-self-play-pretraining-with-zero-data.md) | 2026 | metodo | 3 | #tema/dados-sinteticos #tema/self-play #tema/pretreino #tema/rl |
| [Co-RL: Unsupervised Reasoning Emerges from Diverse Cohort in Multi-agent RL](../Papers/multimodal-e-mundo/2608.17253-co-rl-unsupervised-reasoning-emerges-from-diverse-cohort-in.md) | 2026 | metodo | 3 | #tema/rl #tema/multiagente #tema/recompensa #tema/self-play #tema/multimodal #tema/raciocinio |
| [Training LLMs for Multi-Agent Collaboration with Verifiable Information Rewards](../Papers/pos-treino-e-rl/2610.17893-training-llms-for-multi-agent-collaboration-with-verifiable.md) | 2026 | metodo | 1 | #tema/multiagente #tema/agentes #tema/recompensa #tema/self-play #tema/verificacao |
| [Skill Issue: Are Skills Language-Invariant in LLMs?](../Papers/portugues-e-multilingue/2608.25832-skill-issue-are-skills-language-invariant-in-llms.md) | 2026 | benchmark | 1 | #tema/multilingue #tema/avaliacao #tema/raciocinio #tema/agentes #tema/self-play |
| [Toolformer: Language Models Can Teach Themselves to Use Tools](../Papers/agentes/2302.04761-toolformer-language-models-can-teach-themselves-to-use-tools.md) | 2023 | metodo |  | #tema/ferramentas #tema/agentes #tema/self-play #tema/instrucao |

## Posts (1)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [Meta Superintelligence Labs e agentes de software por self-play](../Posts/Reddit/2025-12-26-meta-superintelligence-labs-e-agentes-de-software.md) | u/44th--Hokage | Reddit | 2025-12-26 |
