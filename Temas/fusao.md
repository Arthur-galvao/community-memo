---
tags: [tema/fusao]
---
# Fusão de modelos (model merging)

Fusão de modelos combina os pesos de redes ou adaptadores treinados separadamente, por média, interpolação ou métodos que respeitam a geometria dos parâmetros. A ideia é reaproveitar especializações sem servir várias cópias. O resultado é imprevisível: a fusão pode preservar capacidades ou degradá-las quando direções conflitantes interferem entre si.

**Temas vizinhos:** [Teoria](teoria.md), [Pesos (weights)](pesos.md), [LoRA (Low-Rank Adaptation)](lora.md), [Esquecimento catastrófico](esquecimento.md), [Multimodal](multimodal.md), [PEFT (ajuste eficiente de parâmetros)](peft.md)

[Início](../README.md)

## Papers (49)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [Personalized Soups: Personalized Large Language Model Alignment via Post-hoc Parameter Merging](../Papers/ajuste-fino-e-fusao/2310.11564-personalized-soups-personalized-large-language-model.md) | 2023 | metodo | 332 | #tema/rlhf #tema/fusao #tema/alinhamento #tema/recompensa |
| [Aya Expanse: Combining Research Breakthroughs for a New Multilingual Frontier](../Papers/ajuste-fino-e-fusao/2412.04261-aya-expanse-combining-research-breakthroughs-for-a-new.md) | 2024 | modelo | 171 | #tema/multilingue #tema/portugues #tema/traducao #tema/fusao #tema/pesos-abertos #tema/avaliacao |
| [Merging Multi-Task Models via Weight-Ensembling Mixture of Experts](../Papers/ajuste-fino-e-fusao/2402.00433-merging-multi-task-models-via-weight-ensembling-mixture-of.md) | 2024 | metodo | 140 | #tema/fusao #tema/moe #tema/pesos |
| [Model Merging by Uncertainty-Based Gradient Matching](../Papers/ajuste-fino-e-fusao/2310.12808-model-merging-by-uncertainty-based-gradient-matching.md) | 2023 | metodo | 104 | #tema/fusao #tema/teoria #tema/otimizador #tema/pesos |
| [Variational Learning is Effective for Large Deep Networks](../Papers/ajuste-fino-e-fusao/2402.17641-variational-learning-is-effective-for-large-deep-networks.md) | 2024 | metodo | 77 | #tema/otimizador #tema/teoria #tema/fusao |
| [Unlocking Efficient Long-to-Short LLM Reasoning with Model Merging](../Papers/ajuste-fino-e-fusao/2503.20641-unlocking-efficient-long-to-short-llm-reasoning-with-model.md) | 2025 | analise | 75 | #tema/fusao #tema/raciocinio #tema/orcamento-de-raciocinio #tema/cot #tema/custo |
| [Pangu Embedded: An Efficient Dual-system LLM Reasoner with Metacognition](../Papers/ajuste-fino-e-fusao/2505.22375-pangu-embedded-an-efficient-dual-system-llm-reasoner-with.md) | 2025 | modelo | 70 | #tema/raciocinio #tema/orcamento-de-raciocinio #tema/fusao #tema/destilacao #tema/rl #tema/modelos-pequenos |
| [Localize-and-Stitch: Efficient Model Merging via Sparse Task Arithmetic](../Papers/ajuste-fino-e-fusao/2408.13656-localize-and-stitch-efficient-model-merging-via-sparse-task.md) | 2024 | metodo | 69 | #tema/fusao #tema/esparsidade #tema/poda #tema/continual |
| [Bring Reason to Vision: Understanding Perception and Reasoning through Model Merging](../Papers/ajuste-fino-e-fusao/2505.05464-bring-reason-to-vision-understanding-perception-and.md) | 2025 | analise | 58 | #tema/fusao #tema/multimodal #tema/visao #tema/interpretabilidade |
| [When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers](../Papers/ajuste-fino-e-fusao/2504.10957-when-is-task-vector-provably-effective-for-model-editing-a.md) | 2025 | teoria | 51 | #tema/fusao #tema/teoria #tema/esquecimento |
| [Model Merging in Pre-training of Large Language Models](../Papers/ajuste-fino-e-fusao/2505.12082-model-merging-in-pre-training-of-large-language-models.md) | 2025 | analise | 46 | #tema/fusao #tema/pretreino #tema/moe #tema/escala #tema/pesos-abertos |
| [Aya Vision: Advancing the Frontier of Multilingual Multimodality](../Papers/ajuste-fino-e-fusao/2505.08751-aya-vision-advancing-the-frontier-of-multilingual.md) | 2025 | modelo | 42 | #tema/multimodal #tema/visao #tema/multilingue #tema/fusao #tema/esquecimento |
| [CAT Merging: A Training-Free Approach for Resolving Conflicts in Model Merging](../Papers/ajuste-fino-e-fusao/2505.06977-cat-merging-a-training-free-approach-for-resolving.md) | 2025 | metodo | 33 | #tema/fusao #tema/poda #tema/esparsidade |
| [A Systematic Study of In-the-Wild Model Merging for Large Language Models](../Papers/ajuste-fino-e-fusao/2511.21437-a-systematic-study-of-in-the-wild-model-merging-for-large.md) | 2025 | analise | 22 | #tema/fusao #tema/avaliacao #tema/benchmark #tema/pesos-abertos |
| [Analyzing Mitigation Strategies for Catastrophic Forgetting in End-to-End Training of Spoken Language Models](../Papers/ajuste-fino-e-fusao/2505.17496-analyzing-mitigation-strategies-for-catastrophic-forgetting.md) | 2025 | analise | 20 | #tema/esquecimento #tema/continual #tema/fusao #tema/lora #tema/audio #tema/voz |
| [Mediator: Memory-efficient LLM Merging with Less Parameter Conflicts and Uncertainty Based Routing](../Papers/ajuste-fino-e-fusao/2502.04411-mediator-memory-efficient-llm-merging-with-less-parameter.md) | 2025 | metodo | 17 | #tema/fusao #tema/moe #tema/roteamento #tema/esparsidade |
| [OptMerge: Unifying Multimodal LLM Capabilities and Modalities via Model Merging](../Papers/ajuste-fino-e-fusao/2505.19892-optmerge-unifying-multimodal-llm-capabilities-and.md) | 2025 | benchmark | 17 | #tema/fusao #tema/multimodal #tema/benchmark #tema/lora #tema/visao |
| [Leveraging Submodule Linearity Enhances Task Arithmetic Performance in LLMs](../Papers/ajuste-fino-e-fusao/2504.10902-leveraging-submodule-linearity-enhances-task-arithmetic.md) | 2025 | metodo | 15 | #tema/fusao #tema/teoria #tema/pesos #tema/otimizador |
| [Model Merging in the Era of Large Language Models: Methods, Applications, and Future Directions](../Papers/ajuste-fino-e-fusao/2603.09938-model-merging-in-the-era-of-large-language-models-methods.md) | 2026 | survey | 14 | #tema/fusao #tema/survey #tema/pesos #tema/moe #tema/evolutivo |
| [Orthogonal Model Merging](../Papers/ajuste-fino-e-fusao/2602.05943-orthogonal-model-merging.md) | 2026 | metodo | 8 | #tema/fusao #tema/esquecimento #tema/peft |
| [Model Merging with Functional Dual Anchors](../Papers/ajuste-fino-e-fusao/2510.21223-model-merging-with-functional-dual-anchors.md) | 2025 | metodo | 6 | #tema/fusao #tema/teoria |
| [Mergenetic: a Simple Evolutionary Model Merging Library](../Papers/ajuste-fino-e-fusao/2505.11427-mergenetic-a-simple-evolutionary-model-merging-library.md) | 2025 | sistema | 6 | #tema/fusao #tema/evolutivo #tema/reproducibilidade #tema/pesos-abertos |
| [Is Extending Modality The Right Path Towards Omni-Modality?](../Papers/ajuste-fino-e-fusao/2506.01872-is-extending-modality-the-right-path-towards-omni-modality.md) | 2025 | analise | 4 | #tema/multimodal #tema/fusao #tema/esquecimento #tema/avaliacao |
| [First-Order Predictable but Pairwise Fragile: Local Task Adaptation in Trained Transformers](../Papers/ajuste-fino-e-fusao/2607.16821-first-order-predictable-but-pairwise-fragile-local-task.md) | 2026 | analise | 4 | #tema/lora #tema/fusao #tema/teoria |
| [Can Model Merging Improve Aggregation in DiLoCo?](../Papers/ajuste-fino-e-fusao/2607.03011-can-model-merging-improve-aggregation-in-diloco.md) | 2026 | metodo | 2 | #tema/fusao #tema/treino-distribuido #tema/otimizador |
| [IQuest-Q1: Advancing Foundation Capabilities for Agentic CLI Systems](../Papers/ajuste-fino-e-fusao/2610.30949-iquest-q1-advancing-foundation-capabilities-for-agentic-cli.md) | 2026 | modelo | 2 | #tema/moe #tema/agentes #tema/instrucao #tema/rl #tema/fusao #tema/codigo |
| [Unmerge: Efficient Machine Unlearning via Task Arithmetic](../Papers/ajuste-fino-e-fusao/2609.38895-unmerge-efficient-machine-unlearning-via-task-arithmetic.md) | 2026 | metodo | 1 | #tema/fusao #tema/privacidade #tema/pesos |
| [SkillVec: Extracting Composable Skills via Weight-Space Editing](../Papers/ajuste-fino-e-fusao/2612.02295-skillvec-extracting-composable-skills-via-weight-space.md) | 2026 | metodo | 1 | #tema/lora #tema/fusao #tema/skills #tema/agentes #tema/multilingue |
| [DKL: Decoupled Knowledge Learning for Instruction-Tuned Language Models](../Papers/ajuste-fino-e-fusao/2609.02685-dkl-decoupled-knowledge-learning-for-instruction-tuned.md) | 2026 | metodo | 1 | #tema/fusao #tema/rag #tema/instrucao #tema/continual |
| [A Margin Perspective on LoRA: Robustness to Catastrophic Forgetting and Adapter Merging (MaLoRA)](../Papers/ajuste-fino-e-fusao/2611.14397-a-margin-perspective-on-lora-robustness-to-catastrophic.md) | 2026 | teoria | 1 | #tema/lora #tema/fusao #tema/teoria #tema/esquecimento #tema/peft |
| [SHIFT-LLM: Distribution Shift Correction in Depth-Pruned LLMs](../Papers/ajuste-fino-e-fusao/2608.25068-shift-llm-distribution-shift-correction-in-depth-pruned-llms.md) | 2026 | metodo | 1 | #tema/poda #tema/fusao #tema/peft #tema/calibracao |
| [Not All Task Vectors Need Equal Rank: Energy-Proportional Allocation for Model Merging](../Papers/ajuste-fino-e-fusao/2609.24517-not-all-task-vectors-need-equal-rank-energy-proportional.md) | 2026 | metodo | 1 | #tema/fusao #tema/pesos #tema/teoria |
| [Orthogonal Yet Coupled: Decoupling Geometric Components for Model Merging](../Papers/ajuste-fino-e-fusao/2609.37564-orthogonal-yet-coupled-decoupling-geometric-components-for.md) | 2026 | metodo | 1 | #tema/fusao #tema/pesos #tema/teoria |
| [PGSB: Pretrained-Guided Shared Basis for LoRA Model Merging](../Papers/ajuste-fino-e-fusao/2610.14558-pgsb-pretrained-guided-shared-basis-for-lora-model-merging.md) | 2026 | metodo | 1 | #tema/lora #tema/peft #tema/fusao #tema/pesos |
| [MergeMix: Optimizing Mid-Training Data Mixtures via Learnable Model Merging](../Papers/pretreino-e-dados/2601.17858-mergemix-optimizing-mid-training-data-mixtures-via.md) | 2026 | metodo |  | #tema/dados #tema/pretreino #tema/fusao #tema/escala |
| [Climate-ModernBERT: Revisiting Corpus Composition for Domain-Adaptive Continued Pretraining](../Papers/pretreino-e-dados/2609.07798-climate-modernbert-revisiting-corpus-composition-for-domain.md) | 2026 | modelo | 0 | #tema/pretreino #tema/dados #tema/fusao |
| [C-LoRA: Continual Low-Rank Adaptation for Pre-trained Visual Models](../Papers/ajuste-fino-e-fusao/2502.17920-c-lora-continual-low-rank-adaptation-for-pre-trained-visual.md) | 2025 | metodo |  | #tema/lora #tema/peft #tema/continual #tema/esquecimento #tema/fusao |
| [Efficient Inference for Large Reasoning Models: A Survey](../Papers/ajuste-fino-e-fusao/2503.23077-efficient-inference-for-large-reasoning-models-a-survey.md) | 2025 | survey |  | #tema/survey #tema/raciocinio #tema/orcamento-de-raciocinio #tema/latente #tema/fusao |
| [Reasoning Vectors: Transferring Chain-of-Thought Capabilities via Task Arithmetic](../Papers/ajuste-fino-e-fusao/2509.01363-reasoning-vectors-transferring-chain-of-thought.md) | 2025 | metodo |  | #tema/raciocinio #tema/fusao #tema/grpo #tema/rl #tema/cot |
| [UI-Venus-1.5 Technical Report](../Papers/ajuste-fino-e-fusao/2602.09082-ui-venus-1-5-technical-report.md) | 2026 | sistema |  | #tema/agentes #tema/uso-de-computador #tema/fusao #tema/rl #tema/multimodal #tema/relatorio-tecnico |
| [CoMerge: Conflict-Driven Preference Optimization for Multi-Task Model Merging](../Papers/ajuste-fino-e-fusao/2609.02273-comerge-conflict-driven-preference-optimization-for-multi.md) | 2026 | metodo | 0 | #tema/fusao #tema/dpo #tema/benchmark |
| [To Align or Not To Align: Check Your COMPASS Before You Train](../Papers/ajuste-fino-e-fusao/2610.18638-to-align-or-not-to-align-check-your-compass-before-you-train.md) | 2026 | metodo | 0 | #tema/fusao #tema/avaliacao #tema/multimodal |
| [Latent Merger: Latent-Space Composition of Hypernetwork-Generated LoRAs](../Papers/ajuste-fino-e-fusao/2611.33048-latent-merger-latent-space-composition-of-hypernetwork.md) | 2026 | metodo | 0 | #tema/lora #tema/fusao #tema/contexto-longo |
| [Geometry Conflict: Explaining and Controlling Forgetting in LLM Continual Post-Training](../Papers/ajuste-fino-e-fusao/2605.09608-geometry-conflict-explaining-and-controlling-forgetting-in.md) | 2026 | analise |  | #tema/fusao #tema/esquecimento #tema/continual #tema/teoria |
| [Altair-Nidhogg: Which Model-Merging Theories Hold for a One-Pass Decision Encoder? Soups, Task Arithmetic, TIES and DARE Against Joint Training and Prediction Ensembling](../Papers/ajuste-fino-e-fusao/2611.27550-altair-nidhogg-which-model-merging-theories-hold-for-a-one.md) | 2026 | analise | 0 | #tema/fusao #tema/benchmark #tema/estatistica |
| [Darwin Family: MRI-Trust-Weighted Evolutionary Merging for Training-Free Scaling of Language-Model Reasoning](../Papers/ajuste-fino-e-fusao/2605.14386-darwin-family-mri-trust-weighted-evolutionary-merging-for.md) | 2026 | metodo |  | #tema/fusao #tema/evolutivo #tema/hibrido #tema/ssm #tema/raciocinio #tema/avaliacao |
| [SOS-LoRA: Static Orthogonal-Subspace Low-Rank Adaptation with Fixed Multi-Scale Scaling](../Papers/ajuste-fino-e-fusao/2607.16252-sos-lora-static-orthogonal-subspace-low-rank-adaptation.md) | 2026 | metodo | 0 | #tema/lora #tema/peft #tema/fusao #tema/otimizador |
| [$α$Transfer: Coefficient Transfer for Efficient Model Merging](../Papers/ajuste-fino-e-fusao/2610.07819-transfer-coefficient-transfer-for-efficient-model-merging.md) | 2026 | metodo | 0 | #tema/fusao #tema/custo #tema/latencia #tema/reproducibilidade |
| [How Language Structure Shapes Cross-Lingual Model Merging](../Papers/ajuste-fino-e-fusao/2612.27812-how-language-structure-shapes-cross-lingual-model-merging.md) | 2026 | analise | 0 | #tema/multilingue #tema/fusao #tema/traducao #tema/vies #tema/pesos |

## Recursos, repositórios e datasets (3)

- [arcee-ai/mergekit](https://github.com/arcee-ai/mergekit): Conjunto de ferramentas em Python para fundir modelos de linguagem pré-treinados. Licença LGPL-3.0, com tópicos em LLaMA e fusão de modelos.
- [Merge Large Language Models with mergekit](https://huggingface.co/blog/mlabonne/merge-models): Tutorial sobre fusão de modelos, técnica que combina dois ou mais LLMs em um só modelo novo e barato, sem GPU. Revisa quatro métodos de merge com exemplos de configuração e usa o mergekit para criar o Marcoro14-7B-slerp, que chegou ao topo do Open LLM Leaderboard em 02/01/24. O código está disponível em notebook no GitHub e no Colab.
- [PEFT documentation](https://huggingface.co/docs/peft/main/en/index): Documenta??o oficial da biblioteca PEFT (Parameter-Efficient Fine-Tuning), que adapta modelos pr?-treinados grandes ajustando s? um pequeno n?mero de par?metros extras, com custo computacional e de armazenamento menor. A p?gina diz que a biblioteca ? integrada com Transformers, Diffusers e Accelerate e funciona como implementa??o de refer?ncia para muitos m?todos, al?m de listar guias de merging, quantiza??o e m?todos como LoRA, DoRA e AdaLoRA.

## Posts (1)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [Matilda Quokka 1: modelo aberto de 40B junta dois Qwen 27B com camada ponte](../Posts/X/2026-12-17-matilda-quokka-1-modelo-aberto-de-40b-junta-dois.md) | @vishalsingh2972 | X | 2026-12-17 |
