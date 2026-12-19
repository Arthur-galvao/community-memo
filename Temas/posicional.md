---
tags: [tema/posicional]
---
# Codificação posicional (positional encoding)

A codificação posicional informa a ordem dos tokens a um modelo que, sozinho, trataria a entrada como um conjunto sem sequência. As soluções vão de senoides e posições aprendidas a rotações relativas. O ponto delicado é a extrapolação: esquemas absolutos costumam falhar em textos maiores que os vistos no treino, enquanto rotações relativas generalizam melhor com mais complexidade.

**Temas vizinhos:** [Atenção (attention)](atencao.md), [Visão computacional (vision)](visao.md), [Multimodal](multimodal.md), [Contexto longo (long context)](contexto-longo.md), [Vídeo (video)](video.md), [Imagem (image)](imagem.md)

[Início](../README.md)

## Papers (16)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [Round and Round We Go! What makes Rotary Positional Encodings useful?](../Papers/arquiteturas/2410.06205-round-and-round-we-go-what-makes-rotary-positional.md) | 2024 | analise | 155 | #tema/posicional #tema/atencao #tema/interpretabilidade #tema/contexto-longo |
| [Forgetting Transformer: Softmax Attention with a Forget Gate](../Papers/arquiteturas/2503.02130-forgetting-transformer-softmax-attention-with-a-forget-gate.md) | 2025 | metodo | 82 | #tema/atencao #tema/recorrencia #tema/esquecimento #tema/posicional #tema/contexto-longo |
| [Physics of Language Models: Part 4.1, Architecture Design and the Magic of Canon Layers](../Papers/pretreino-e-dados/2512.17351-physics-of-language-models-part-4-1-architecture-design-and.md) | 2025 | metodo | 57 | #tema/atencao #tema/pretreino #tema/ssm #tema/posicional #tema/dados-sinteticos |
| [Tensor Product Attention Is All You Need](../Papers/arquiteturas/2501.06425-tensor-product-attention-is-all-you-need.md) | 2025 | metodo | 54 | #tema/atencao #tema/kv-cache #tema/posicional #tema/compressao-de-contexto |
| [CommVQ: Commutative Vector Quantization for KV Cache Compression](../Papers/inferencia/2506.18879-commvq-commutative-vector-quantization-for-kv-cache.md) | 2025 | metodo | 45 | #tema/kv-cache #tema/quantizacao #tema/baixa-precisao #tema/posicional |
| [How does GPT-2 Predict Acronyms? Extracting and Understanding a Circuit via Mechanistic Interpretability](../Papers/interpretabilidade/2405.04156-how-does-gpt-2-predict-acronyms-extracting-and.md) | 2024 | analise | 22 | #tema/interpretabilidade #tema/circuitos #tema/atencao #tema/posicional |
| [RoPEMover: Depth-Aware Object Relocation via Positional Embeddings](../Papers/ajuste-fino-e-fusao/2606.27332-ropemover-depth-aware-object-relocation-via-positional.md) | 2026 | metodo | 2 | #tema/posicional #tema/difusao #tema/imagem #tema/peft #tema/visao |
| [Native Position Reindexing for Sparse Attention](../Papers/arquiteturas/2611.37952-native-position-reindexing-for-sparse-attention.md) | 2026 | metodo | 1 | #tema/posicional #tema/esparsidade #tema/atencao #tema/contexto-longo #tema/kernel |
| [Layer-Aware Position Embeddings for Visual Token Pruning in Multimodal Large Language Models](../Papers/quantizacao-e-compressao/2609.23715-layer-aware-position-embeddings-for-visual-token-pruning-in.md) | 2026 | metodo | 1 | #tema/poda #tema/multimodal #tema/visao #tema/posicional |
| [Attention Is All You Need](../Papers/arquiteturas/1706.03762-attention-is-all-you-need.md) | 2017 | metodo |  | #tema/atencao #tema/posicional #tema/traducao |
| [Qwen2-VL: Enhancing Vision-Language Model's Perception of the World at Any Resolution](../Papers/multimodal-e-mundo/2409.12191-qwen2-vl-enhancing-vision-language-model-s-perception-of.md) | 2024 | modelo |  | #tema/multimodal #tema/visao #tema/imagem #tema/video #tema/posicional #tema/escala |
| [Qwen3-VL Technical Report](../Papers/multimodal-e-mundo/2511.21631-qwen3-vl-technical-report.md) | 2025 | modelo |  | #tema/multimodal #tema/visao #tema/video #tema/contexto-longo #tema/moe #tema/posicional |
| [Qwen2.5-VL Technical Report](../Papers/multimodal-e-mundo/2502.13923-qwen2-5-vl-technical-report.md) | 2025 | modelo |  | #tema/multimodal #tema/visao #tema/imagem #tema/video #tema/ocr #tema/posicional |
| [Qwen2.5-Omni Technical Report](../Papers/multimodal-e-mundo/2503.20215-qwen2-5-omni-technical-report.md) | 2025 | modelo |  | #tema/multimodal #tema/audio #tema/voz #tema/video #tema/posicional |
| [InternVL3: Exploring Advanced Training and Test-Time Recipes for Open-Source Multimodal Models](../Papers/multimodal-e-mundo/2504.10479-internvl3-exploring-advanced-training-and-test-time-recipes.md) | 2025 | modelo |  | #tema/multimodal #tema/visao #tema/pretreino #tema/posicional #tema/recompensa #tema/pesos-abertos |
| [Dynamic Positional Attention Modulation for Parameter-Efficient Fine-Tuning of Large Language Models](../Papers/ajuste-fino-e-fusao/2610.07848-dynamic-positional-attention-modulation-for-parameter.md) | 2026 | metodo | 0 | #tema/peft #tema/atencao #tema/posicional |

## Recursos, repositórios e datasets (2)

- [amitshekhariitbhu/transformers-explained](https://github.com/amitshekhariitbhu/transformers-explained): Explicação passo a passo da arquitetura Transformer, cobrindo a arquitetura completa, todas as variantes de atenção, embeddings posicionais e cada camada interna. Licença Apache-2.0.
- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/): Explicação visual do Transformer: embeddings, self-attention, multi-head attention, máscaras e codificação posicional. Tem traduções e uma atualização de 2025.
