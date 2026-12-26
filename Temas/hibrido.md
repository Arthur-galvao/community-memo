---
tags: [tema/hibrido]
---
# Arquitetura híbrida

Uma arquitetura híbrida alterna camadas recorrentes ou de espaço de estados com camadas de atenção. A combinação busca o custo menor das camadas recorrentes sem abrir mão da precisão da atenção onde ela importa. Em troca, o treino e a implementação ficam mais complexos, pois cada família de camadas tem exigências próprias de memória e paralelismo.

**Temas vizinhos:** [Atenção (attention)](atencao.md), [Modelos de espaço de estados (SSM)](ssm.md), [KV cache](kv-cache.md), [Escala (scaling)](escala.md), [Recorrência (recurrent layers)](recorrencia.md), [Mixture of Experts (MoE)](moe.md)

[Início](../README.md)

## Papers (22)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [Hungry Hungry Hippos: Towards Language Modeling with State Space Models](../Papers/arquiteturas/2212.14052-hungry-hungry-hippos-towards-language-modeling-with-state.md) | 2022 | metodo | 761 | #tema/ssm #tema/hibrido #tema/atencao #tema/kernel #tema/escala |
| [Parallelizing Linear Transformers with the Delta Rule over Sequence Length](../Papers/arquiteturas/2406.06484-parallelizing-linear-transformers-with-the-delta-rule-over.md) | 2024 | metodo | 575 | #tema/atencao #tema/recorrencia #tema/hibrido #tema/kernel #tema/escala |
| [Kimi Linear: An Expressive, Efficient Attention Architecture](../Papers/arquiteturas/2510.26692-kimi-linear-an-expressive-efficient-attention-architecture.md) | 2025 | modelo | 325 | #tema/atencao #tema/hibrido #tema/kv-cache #tema/pesos-abertos #tema/relatorio-tecnico |
| [Griffin: Mixing Gated Linear Recurrences with Local Attention for Efficient Language Models](../Papers/arquiteturas/2402.19427-griffin-mixing-gated-linear-recurrences-with-local.md) | 2024 | modelo | 319 | #tema/recorrencia #tema/hibrido #tema/atencao #tema/escala |
| [MambaAD: Exploring State Space Models for Multi-class Unsupervised Anomaly Detection](../Papers/arquiteturas/2404.06564-mambaad-exploring-state-space-models-for-multi-class.md) | 2024 | modelo | 298 | #tema/ssm #tema/visao #tema/hibrido |
| [Samba: Simple Hybrid State Space Models for Efficient Unlimited Context Language Modeling](../Papers/arquiteturas/2406.07522-samba-simple-hybrid-state-space-models-for-efficient.md) | 2024 | modelo | 237 | #tema/ssm #tema/hibrido #tema/atencao #tema/contexto-longo #tema/escala |
| [The Mamba in the Llama: Distilling and Accelerating Hybrid Models](../Papers/inferencia/2408.15237-the-mamba-in-the-llama-distilling-and-accelerating-hybrid.md) | 2024 | metodo | 169 | #tema/ssm #tema/hibrido #tema/destilacao #tema/decodificacao-especulativa |
| [Hymba: A Hybrid-head Architecture for Small Language Models](../Papers/modelos-pequenos-e-local/2411.13676-hymba-a-hybrid-head-architecture-for-small-language-models.md) | 2024 | modelo | 136 | #tema/hibrido #tema/ssm #tema/atencao #tema/kv-cache #tema/modelos-pequenos #tema/pesos-abertos |
| [Nemotron 3 Ultra: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning](../Papers/raciocinio/2606.15007-nemotron-3-ultra-open-efficient-mixture-of-experts-hybrid.md) | 2026 | modelo | 91 | #tema/hibrido #tema/moe #tema/ssm #tema/atencao #tema/contexto-longo #tema/pesos-abertos |
| [Gated DeltaNet-2: Decoupling Erase and Write in Linear Attention](../Papers/arquiteturas/2605.22791-gated-deltanet-2-decoupling-erase-and-write-in-linear.md) | 2026 | metodo | 82 | #tema/atencao #tema/recorrencia #tema/hibrido #tema/contexto-longo |
| [Nemotron 3 Super: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning](../Papers/inferencia/2604.12374-nemotron-3-super-open-efficient-mixture-of-experts-hybrid.md) | 2026 | modelo | 75 | #tema/moe #tema/hibrido #tema/ssm #tema/baixa-precisao #tema/decodificacao-especulativa #tema/relatorio-tecnico |
| [Nemotron 3.5 Super and Lightning: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Models for Agentic AI](../Papers/inferencia/2610.38095-nemotron-3-5-super-and-lightning-open-efficient-mixture-of.md) | 2026 | modelo | 34 | #tema/moe #tema/hibrido #tema/multimodal #tema/decodificacao-especulativa #tema/baixa-precisao |
| [Chimera: Designing and Chinchilla-Scaling Hybrid Visual Diffusion Transformers](../Papers/arquiteturas/2607.28611-chimera-designing-and-chinchilla-scaling-hybrid-visual.md) | 2026 | modelo | 9 | #tema/hibrido #tema/atencao #tema/moe #tema/difusao #tema/escala |
| [H-Spec: Parallel Speculative Decoding Without a Drafter-Side KV Cache](../Papers/inferencia/2609.24197-h-spec-parallel-speculative-decoding-without-a-drafter-side.md) | 2026 | metodo | 9 | #tema/decodificacao-especulativa #tema/kv-cache #tema/ssm #tema/hibrido |
| [HYPIC: Position-Independent Caching for Hybrid-Attention LLM Serving](../Papers/memoria-rag-contexto/2607.01299-hypic-position-independent-caching-for-hybrid-attention-llm.md) | 2026 | sistema | 8 | #tema/kv-cache #tema/serving #tema/atencao #tema/hibrido #tema/rag |
| [UniQL: Unified Quantization and Low-rank Compression for Adaptive Edge LLMs](../Papers/modelos-pequenos-e-local/2512.03383-uniql-unified-quantization-and-low-rank-compression-for.md) | 2025 | metodo | 7 | #tema/quantizacao #tema/poda #tema/on-device #tema/ssm #tema/hibrido #tema/baixa-precisao |
| [Just Let Linear States Forget the Distant Past: Prefix Caching via Suffix Replay for Hybrid LLMs](../Papers/inferencia/2609.33477-just-let-linear-states-forget-the-distant-past-prefix.md) | 2026 | sistema | 6 | #tema/kv-cache #tema/hibrido #tema/serving #tema/contexto-longo #tema/ssm |
| [Joint KV-Cache and Recurrent-State Quantization in Hybrid Linear-Attention LLMs](../Papers/quantizacao-e-compressao/2611.38968-joint-kv-cache-and-recurrent-state-quantization-in-hybrid.md) | 2026 | analise | 3 | #tema/kv-cache #tema/quantizacao #tema/hibrido #tema/recorrencia |
| [Do Frontier Model Ingredients Add Up? A Replicated Factorial Study of Small Language Models](../Papers/modelos-pequenos-e-local/2611.24540-do-frontier-model-ingredients-add-up-a-replicated-factorial.md) | 2026 | analise | 3 | #tema/modelos-pequenos #tema/moe #tema/otimizador #tema/hibrido #tema/reproducibilidade #tema/estatistica |
| [Gated Delta Networks: Improving Mamba2 with Delta Rule](../Papers/arquiteturas/2412.06464-gated-delta-networks-improving-mamba2-with-delta-rule.md) | 2024 | metodo |  | #tema/recorrencia #tema/atencao #tema/hibrido #tema/kernel |
| [Darwin Family: MRI-Trust-Weighted Evolutionary Merging for Training-Free Scaling of Language-Model Reasoning](../Papers/ajuste-fino-e-fusao/2605.14386-darwin-family-mri-trust-weighted-evolutionary-merging-for.md) | 2026 | metodo |  | #tema/fusao #tema/evolutivo #tema/hibrido #tema/ssm #tema/raciocinio #tema/avaliacao |
| [Multilinguality in Hybrid Attention LLMs](../Papers/portugues-e-multilingue/2609.35378-multilinguality-in-hybrid-attention-llms.md) | 2026 | analise | 0 | #tema/atencao #tema/hibrido #tema/multilingue #tema/interpretabilidade #tema/destilacao |

## Recursos, repositórios e datasets (6)

- [kyegomez/Open-Neon](https://github.com/kyegomez/Open-Neon): Implementação em um único arquivo PyTorch de uma arquitetura aberta e orientada à pesquisa inspirada no Gemini 4 Neon, combinando backbone de mistura de especialistas esparsa com a atenção híbrida do Gemma 4.
- [MiniMax-AI/MiniMax-M1](https://github.com/MiniMax-AI/MiniMax-M1): Repositório do MiniMax-M1, apresentado pelo autor como o primeiro modelo de raciocínio open-weight de grande escala com atenção híbrida.
- [Flash Linear Attention (FLA)](https://github.com/fla-org/flash-linear-attention): Biblioteca de kernels e camadas de atenção linear e RNNs lineares, com implementações de RetNet, GLA, DeltaNet, Gated DeltaNet, RWKV, Mamba e várias outras ligadas aos seus artigos.
- [ParaTTT: Parallelizing Test-Time Training Layers with Deep Memories (blog da Liquid AI)](https://www.liquid.ai/blog/parattt): Post da Liquid AI sobre o ParaTTT, método que estima em paralelo as atualizações de memória de camadas de test-time training e refina as estimativas em rodadas. A empresa relata que um modelo de 340 milhões de parâmetros treina 7.3× mais rápido que o TTT-MLP em oito GPUs AMD MI325X e que o método supera Gated DeltaNet e Mamba-2 na extração de informações de documentos, em modelos de 340M e 1.3B parâmetros.
- [FutureMLS-Lab/FlashStates (repositório)](https://github.com/FutureMLS-Lab/FlashStates): Repositório do FlashStates, projeto para desbloquear gestão flexível de estados híbridos em inferência de LLMs para agentes, sob licença Apache 2.0. A descrição e o README associam o código a atenção linear, Mamba, CUDA e modelos como GLM, Kimi e Qwen, e apontam para o site flashstates.ai e para o paper na alphaXiv.
- [Nemotron-Labs Cascade-3-30B-A3B (model card)](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B): Model card do Nemotron-Labs Cascade-3-30B-A3B no Hugging Face, sob licença OpenMDW 1.1 e pós-treinado a partir do NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16. O cartão lista arquitetura híbrida de 52 camadas (23 Mamba, 23 MoE e 6 de atenção), 128 especialistas roteados com 6 selecionados por token, limite de contexto de 1,048.576 tokens, benchmarks da própria NVIDIA e receita de serving com vLLM.

## Posts (7)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [DiffuMamba-H-8B reduz pico de GPU e dobra throughput](../Posts/X/2026-12-25-diffumamba-h-8b-reduz-pico-de-gpu-e-dobra-throughput.md) | @VaibhavS_16 | X | 2026-12-25 |
| [Meta compara expansões do residual stream e propõe ESC](../Posts/X/2026-12-24-meta-compara-expansoes-do-residual-stream-e-propoe.md) | @paperswithcodee | X | 2026-12-24 |
| [Autor aposta em looped transformers como próxima mudança de infra](../Posts/X/2026-12-22-autor-aposta-em-looped-transformers-como-proxima.md) | @eray_baydemir | X | 2026-12-22 |
| [NemoSand transplanta Engram ao Mistral 5 Nano sem novo treino](../Posts/X/2026-12-21-nemosand-transplanta-engram-ao-mistral-5-nano-sem.md) | @rna4219 | X | 2026-12-21 |
| [Liquid AI apresenta ParaTTT para acelerar modelos recorrentes](../Posts/X/2026-12-18-liquid-ai-apresenta-parattt-para-acelerar-modelos.md) | @liquidai | X | 2026-12-18 |
| [Elie Bakouch disseca arquitetura do Mistral 5: atenção híbrida e MoE](../Posts/X/2026-12-17-elie-bakouch-disseca-arquitetura-do-mistral-5.md) | @eliebakouch | X | 2026-12-17 |
| [OpenNeon: projeto aberto tenta reproduzir a arquitetura do Gemini 4 Neon](../Posts/X/2026-12-16-openneon-projeto-aberto-tenta-reproduzir-a.md) | @KyeGomezB | X | 2026-12-16 |
