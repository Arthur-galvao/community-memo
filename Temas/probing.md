---
tags: [tema/probing]
---
# Sondagem (probing)

Sondagem é o treino de classificadores simples sobre representações internas para testar que informação está codificada nelas. Ela indica quais propriedades são linearmente decodificáveis em cada camada. O cuidado é que a sonda pode aprender a tarefa por conta própria, revelando informação presente na representação que talvez não seja usada pelo modelo.

**Temas vizinhos:** [Interpretabilidade](interpretabilidade.md), [Avaliação (evaluation)](avaliacao.md), [Multilíngue (multilingual)](multilingue.md), [Segurança (security)](seguranca.md), [Circuitos (circuits)](circuitos.md), [Multimodal](multimodal.md)

[Início](../README.md)

## Papers (35)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [How multilingual is Multilingual BERT?](../Papers/portugues-e-multilingue/1906.01502-how-multilingual-is-multilingual-bert.md) | 2019 | analise | 1961 | #tema/multilingue #tema/probing #tema/interpretabilidade #tema/traducao |
| [X-FACTR: Multilingual Factual Knowledge Retrieval from Pretrained Language Models](../Papers/portugues-e-multilingue/2010.06189-x-factr-multilingual-factual-knowledge-retrieval-from.md) | 2020 | benchmark | 179 | #tema/multilingue #tema/benchmark #tema/avaliacao #tema/probing |
| [A Practical Review of Mechanistic Interpretability for Transformer-Based Language Models](../Papers/interpretabilidade/2407.02646-a-practical-review-of-mechanistic-interpretability-for.md) | 2024 | survey | 166 | #tema/survey #tema/interpretabilidade #tema/circuitos #tema/probing #tema/sae |
| [What Do VLMs NOTICE? A Mechanistic Interpretability Pipeline for Gaussian-Noise-free Text-Image Corruption and Evaluation](../Papers/interpretabilidade/2406.16320-what-do-vlms-notice-a-mechanistic-interpretability-pipeline.md) | 2024 | metodo | 41 | #tema/interpretabilidade #tema/multimodal #tema/visao #tema/probing #tema/atencao |
| [The Non-Linear Representation Dilemma: Is Causal Abstraction Enough for Mechanistic Interpretability?](../Papers/interpretabilidade/2507.08802-the-non-linear-representation-dilemma-is-causal-abstraction.md) | 2025 | teoria | 37 | #tema/interpretabilidade #tema/teoria #tema/circuitos #tema/probing |
| [Prompt Injection as Role Confusion](../Papers/seguranca-e-honestidade/2603.12277-prompt-injection-as-role-confusion.md) | 2026 | analise | 36 | #tema/prompt-injection #tema/interpretabilidade #tema/seguranca #tema/agentes #tema/probing |
| [HyperDAS: Towards Automating Mechanistic Interpretability with Hypernetworks](../Papers/interpretabilidade/2503.10894-hyperdas-towards-automating-mechanistic-interpretability.md) | 2025 | metodo | 13 | #tema/interpretabilidade #tema/probing #tema/circuitos |
| [Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations](../Papers/codigo/2609.19101-monitoring-and-discovering-reward-hacking-with-internal.md) | 2026 | analise | 11 | #tema/interpretabilidade #tema/probing #tema/seguranca #tema/monitoramento #tema/recompensa #tema/avaliacao |
| [Your Agentic LLMs Secretly Encode Indirect Prompt-Injection Exposure in Hidden States](../Papers/seguranca-e-honestidade/2608.02657-your-agentic-llms-secretly-encode-indirect-prompt-injection.md) | 2026 | analise | 11 | #tema/prompt-injection #tema/interpretabilidade #tema/agentes #tema/seguranca #tema/probing |
| [Rethinking LLM-as-a-Judge: Representation-as-a-Judge with Small Language Models via Semantic Capacity Asymmetry](../Papers/avaliacao/2601.22588-rethinking-llm-as-a-judge-representation-as-a-judge-with.md) | 2026 | metodo | 10 | #tema/avaliacao #tema/juiz-llm #tema/probing #tema/interpretabilidade #tema/modelos-pequenos |
| [Unlocking the Black Box of Latent Reasoning: An Interpretability-Guided Approach to Intervention](../Papers/interpretabilidade/2606.01243-unlocking-the-black-box-of-latent-reasoning-an.md) | 2026 | metodo | 10 | #tema/interpretabilidade #tema/latente #tema/raciocinio #tema/probing |
| [Perfect Detection, Failed Control: The Geometry of Knowing vs. Steering in Language Models](../Papers/pos-treino-e-rl/2606.24952-perfect-detection-failed-control-the-geometry-of-knowing-vs.md) | 2026 | analise | 9 | #tema/interpretabilidade #tema/steering #tema/probing #tema/alucinacao |
| [Challenges in Mechanistically Interpreting Model Representations](../Papers/interpretabilidade/2402.03855-challenges-in-mechanistically-interpreting-model.md) | 2024 | analise | 4 | #tema/interpretabilidade #tema/probing #tema/honestidade #tema/seguranca |
| [Open-Weight Masked Introspection: Measuring What Language Models Can Report About Their Own Computation](../Papers/interpretabilidade/2608.20569-open-weight-masked-introspection-measuring-what-language.md) | 2026 | analise | 4 | #tema/interpretabilidade #tema/honestidade #tema/avaliacao #tema/probing #tema/monitoramento |
| [Geospatial Mechanistic Interpretability of Large Language Models](../Papers/interpretabilidade/2505.03368-geospatial-mechanistic-interpretability-of-large-language.md) | 2025 | analise | 4 | #tema/interpretabilidade #tema/sae #tema/probing |
| [PiCo: Physics-Informed Concept Probing for Geo-Foundation Models](../Papers/matematica-e-ciencia/2610.20973-pico-physics-informed-concept-probing-for-geo-foundation.md) | 2026 | analise | 3 | #tema/interpretabilidade #tema/probing #tema/visao #tema/multimodal #tema/avaliacao |
| [What LLM Forecasters Know but Don't Say: Probing Internal Representations for Calibration and Faithfulness](../Papers/raciocinio/2607.08046-what-llm-forecasters-know-but-don-t-say-probing-internal.md) | 2026 | analise | 2 | #tema/probing #tema/interpretabilidade #tema/calibracao #tema/cot #tema/raciocinio |
| [U-Space: Uncovering When and Why Uncertainty Arises in Language Models](../Papers/interpretabilidade/2610.09087-u-space-uncovering-when-and-why-uncertainty-arises-in.md) | 2026 | metodo | 2 | #tema/interpretabilidade #tema/calibracao #tema/abstencao #tema/probing |
| [MI-MIDI: Mechanistic Interpretability of Text-to-MIDI Generation Models via Probing, Lenses and Steering](../Papers/interpretabilidade/2608.06638-mi-midi-mechanistic-interpretability-of-text-to-midi.md) | 2026 | analise | 2 | #tema/interpretabilidade #tema/audio #tema/probing #tema/steering #tema/multimodal |
| [Lingua Franca or Probing Artifact? Rethinking Latent Language in Multilingual LLMs](../Papers/portugues-e-multilingue/2609.00155-lingua-franca-or-probing-artifact-rethinking-latent.md) | 2026 | analise | 2 | #tema/interpretabilidade #tema/multilingue #tema/probing #tema/latente #tema/avaliacao |
| [Subliminal Clocks: Latent Time Modelling in Diffusion Language Models](../Papers/arquiteturas/2607.01774-subliminal-clocks-latent-time-modelling-in-diffusion.md) | 2026 | analise | 1 | #tema/difusao #tema/interpretabilidade #tema/probing #tema/steering #tema/latente |
| [Mechanistic Interpretability of Structure-Aware Numerical Reasoning in LLaMA 3.1 8B](../Papers/interpretabilidade/2608.18419-mechanistic-interpretability-of-structure-aware-numerical.md) | 2026 | analise | 1 | #tema/interpretabilidade #tema/matematica #tema/probing #tema/circuitos #tema/raciocinio |
| [Finite Probes Suffice: Identifiability and Universality for Weight-Space Learning](../Papers/interpretabilidade/2609.33901-finite-probes-suffice-identifiability-and-universality-for.md) | 2026 | metodo | 1 | #tema/pesos #tema/probing #tema/interpretabilidade #tema/teoria |
| [A Closer Look at Language Model Introspection: Probing Information and Reporting](../Papers/interpretabilidade/2611.15267-a-closer-look-at-language-model-introspection-probing.md) | 2026 | analise | 1 | #tema/interpretabilidade #tema/probing #tema/honestidade |
| [Train Once, Transfer Where? Better Alignment Does Not Mean Better Probe Transfer](../Papers/seguranca-e-honestidade/2611.41870-train-once-transfer-where-better-alignment-does-not-mean.md) | 2026 | analise | 1 | #tema/interpretabilidade #tema/probing #tema/seguranca #tema/embeddings #tema/monitoramento |
| [Multilingual Emotion Neurons in Large Audio-Language Models](../Papers/portugues-e-multilingue/2608.08772-multilingual-emotion-neurons-in-large-audio-language-models.md) | 2026 | analise | 1 | #tema/interpretabilidade #tema/audio #tema/multilingue #tema/probing |
| [Verbalising Model's Computation for Chain-of-Thought Faithfulness Detection](../Papers/raciocinio/2610.23275-verbalising-model-s-computation-for-chain-of-thought.md) | 2026 | metodo | 0 | #tema/cot #tema/interpretabilidade #tema/avaliacao #tema/probing #tema/honestidade |
| [Chain-of-Thought Oversight Requires Separate Evidence for Faithfulness and Monitorability](../Papers/raciocinio/2611.01620-chain-of-thought-oversight-requires-separate-evidence-for.md) | 2026 | posicao | 0 | #tema/cot #tema/monitoramento #tema/interpretabilidade #tema/probing #tema/avaliacao |
| [Doomed from the Start: Early Abort of LLM Agent Episodes via a Recall-Controlled Probe Cascade](../Papers/agentes/2607.06503-doomed-from-the-start-early-abort-of-llm-agent-episodes-via.md) | 2026 | metodo |  | #tema/agentes #tema/interpretabilidade #tema/probing #tema/custo #tema/latencia |
| [MechELK: A Mechanistic Interpretability Framework for Eliciting Latent Knowledge in Large Language Models](../Papers/interpretabilidade/2605.28825-mechelk-a-mechanistic-interpretability-framework-for.md) | 2026 | metodo | 0 | #tema/interpretabilidade #tema/sae #tema/probing #tema/honestidade #tema/seguranca |
| [A Mechanistic Interpretability Study of an Astronomy Foundation Model](../Papers/interpretabilidade/2611.15653-a-mechanistic-interpretability-study-of-an-astronomy.md) | 2026 | analise | 0 | #tema/interpretabilidade #tema/multimodal #tema/ciencia #tema/probing #tema/circuitos |
| [Beyond Transcription: Mechanistic Interpretability in ASR](../Papers/interpretabilidade/2508.15882-beyond-transcription-mechanistic-interpretability-in-asr.md) | 2025 | analise |  | #tema/interpretabilidade #tema/audio #tema/voz #tema/probing #tema/alucinacao |
| [Linguistic and Orientation Anchoring: Diagnosing VLM Failures in Fine-Grained Visual Matching](../Papers/interpretabilidade/2612.16273-linguistic-and-orientation-anchoring-diagnosing-vlm.md) | 2026 | analise | 0 | #tema/multimodal #tema/visao #tema/interpretabilidade #tema/probing #tema/robustez |
| [Where Are Language-Specific Features Represented in Multilingual LLMs? Everywhere](../Papers/portugues-e-multilingue/2610.25505-where-are-language-specific-features-represented-in.md) | 2026 | analise | 0 | #tema/multilingue #tema/portugues #tema/interpretabilidade #tema/probing |
| [Cross-lingual Functional Vectors for Emotion Detection in Large Language Models](../Papers/portugues-e-multilingue/2608.29613-cross-lingual-functional-vectors-for-emotion-detection-in.md) | 2026 | analise | 0 | #tema/interpretabilidade #tema/steering #tema/multilingue #tema/probing |

## Recursos, repositórios e datasets (1)

- [jacksonjp0311-gif/cortex-artificial-cognition](https://github.com/jacksonjp0311-gif/cortex-artificial-cognition): Bancada local em 3D e harness interativo de interpretabilidade mecanicista para o Qwen4-35B-A3B. Inclui logit lens exato em GGUF, ablação causal de 4 canais e telemetria por camada em streaming SSE.

## Posts (4)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [Atenção linear do Qwen3.5 já teria neurônios interpretáveis](../Posts/X/2026-12-24-atencao-linear-do-qwen3-5-ja-teria-neuronios.md) | @treetowntree | X | 2026-12-24 |
| [Sondas causais revelam dois mecanismos por trás do mesmo ganho](../Posts/X/2026-12-20-sondas-causais-revelam-dois-mecanismos-por-tras-do.md) | @gurtej__gill_ | X | 2026-12-20 |
| [Platonic Self-Refinement: técnica dobra recall factual usando hidden states](../Posts/X/2026-12-16-platonic-self-refinement-tecnica-dobra-recall.md) | @ludocomito | X | 2026-12-16 |
| [Princípios para interpretabilidade voltada à descoberta](../Posts/X/2026-12-12-principios-para-interpretabilidade-voltada-a.md) | @ChenhaoTan | X | 2026-12-12 |
