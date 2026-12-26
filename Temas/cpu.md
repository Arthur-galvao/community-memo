---
tags: [tema/cpu]
---
# CPU (unidade central de processamento)

A CPU é um processador de propósito geral, com poucos núcleos poderosos, caches grandes e mecanismos sofisticados de controle. Em IA, trabalhos sobre CPU costumam investigar inferência em modelos pequenos, pré e pós-processamento, orquestração de dados e cargas irregulares que não se encaixam bem em aceleradores. Ela perde em vazão para operações matriciais densas, mas continua essencial para lógica complexa e para conduzir o restante do sistema.

**Temas vizinhos:** [Execução no dispositivo (on-device)](on-device.md), [Serving](serving.md), [GPU (unidade de processamento gráfico)](gpu.md), [Quantização](quantizacao.md), [Modelos pequenos (small language models)](modelos-pequenos.md), [Kernels de GPU](kernel.md)

[Início](../README.md)

## Papers (20)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [PowerInfer: Fast Large Language Model Serving with a Consumer-grade GPU](../Papers/modelos-pequenos-e-local/2312.12456-powerinfer-fast-large-language-model-serving-with-a.md) | 2023 | sistema | 473 | #tema/serving #tema/on-device #tema/gpu #tema/cpu #tema/esparsidade |
| [The Optimal BERT Surgeon: Scalable and Accurate Second-Order Pruning for Large Language Models](../Papers/quantizacao-e-compressao/2203.07259-the-optimal-bert-surgeon-scalable-and-accurate-second-order.md) | 2022 | metodo | 172 | #tema/poda #tema/esparsidade #tema/cpu #tema/latencia #tema/modelos-pequenos |
| [Fast On-device LLM Inference with NPUs](../Papers/modelos-pequenos-e-local/2407.05858-fast-on-device-llm-inference-with-npus.md) | 2024 | sistema | 170 | #tema/on-device #tema/cpu #tema/gpu #tema/kernel #tema/latencia #tema/energia |
| [Fast Inference of Mixture-of-Experts Language Models with Offloading](../Papers/arquiteturas/2312.17238-fast-inference-of-mixture-of-experts-language-models-with.md) | 2023 | sistema | 162 | #tema/moe #tema/quantizacao #tema/serving #tema/cpu |
| [Agile-Quant: Activation-Guided Quantization for Faster Inference of LLMs on the Edge](../Papers/modelos-pequenos-e-local/2312.05693-agile-quant-activation-guided-quantization-for-faster.md) | 2023 | sistema | 82 | #tema/quantizacao #tema/on-device #tema/kernel #tema/modelos-pequenos #tema/cpu |
| [MNN-LLM: A Generic Inference Engine for Fast Large Language Model Deployment on Mobile Devices](../Papers/modelos-pequenos-e-local/2506.10443-mnn-llm-a-generic-inference-engine-for-fast-large-language.md) | 2025 | sistema | 37 | #tema/on-device #tema/serving #tema/quantizacao #tema/cpu #tema/gpu #tema/kernel |
| [RetroInfer: A Vector Storage Engine for Scalable Long-Context LLM Inference](../Papers/modelos-pequenos-e-local/2505.02922-retroinfer-a-vector-storage-engine-for-scalable-long.md) | 2025 | sistema | 27 | #tema/kv-cache #tema/contexto-longo #tema/serving #tema/embeddings #tema/gpu #tema/cpu |
| [HeadInfer: Memory-Efficient LLM Inference by Head-wise Offloading](../Papers/modelos-pequenos-e-local/2502.12574-headinfer-memory-efficient-llm-inference-by-head-wise.md) | 2025 | sistema | 23 | #tema/kv-cache #tema/contexto-longo #tema/gpu #tema/cpu |
| [LLMPi: Optimizing LLMs for High-Throughput on Raspberry Pi](../Papers/quantizacao-e-compressao/2504.02118-llmpi-optimizing-llms-for-high-throughput-on-raspberry-pi.md) | 2025 | sistema | 22 | #tema/quantizacao #tema/on-device #tema/cpu #tema/energia #tema/modelos-pequenos |
| [Squat: Quant Small Language Models on the Edge](../Papers/modelos-pequenos-e-local/2402.10787-squat-quant-small-language-models-on-the-edge.md) | 2024 | metodo | 22 | #tema/quantizacao #tema/on-device #tema/modelos-pequenos #tema/kernel #tema/cpu |
| [SmallThinker: A Family of Efficient Large Language Models Natively Trained for Local Deployment](../Papers/modelos-pequenos-e-local/2507.20984-smallthinker-a-family-of-efficient-large-language-models.md) | 2025 | modelo | 13 | #tema/modelos-pequenos #tema/moe #tema/on-device #tema/quantizacao #tema/cpu #tema/kv-cache |
| [Prima.cpp: Fast 30-70B LLM Inference on Heterogeneous and Low-Resource Home Clusters](../Papers/inferencia/2504.08791-prima-cpp-fast-30-70b-llm-inference-on-heterogeneous-and.md) | 2025 | sistema | 8 | #tema/serving #tema/on-device #tema/cpu #tema/gpu |
| [Is Your NPU Ready for LLMs? Dissecting the Hidden Efficiency Bottlenecks in Mobile LLM Inference](../Papers/modelos-pequenos-e-local/2607.05475-is-your-npu-ready-for-llms-dissecting-the-hidden-efficiency.md) | 2026 | analise | 7 | #tema/on-device #tema/cpu #tema/gpu #tema/energia #tema/serving #tema/avaliacao |
| [FlashAttention for Scalable Vector Architectures](../Papers/modelos-pequenos-e-local/2608.18656-flashattention-for-scalable-vector-architectures.md) | 2026 | sistema | 4 | #tema/atencao #tema/kernel #tema/cpu #tema/on-device #tema/modelos-pequenos #tema/quantizacao |
| [SSD-LLaMA: SSD-Native Inference for Trillion-Parameter MoE at 1+ Token/s on a Consumer PC](../Papers/modelos-pequenos-e-local/2609.18110-ssd-llama-ssd-native-inference-for-trillion-parameter-moe.md) | 2026 | sistema | 4 | #tema/serving #tema/moe #tema/esparsidade #tema/on-device #tema/cpu #tema/gpu |
| [Layer-wise CPU-GPU Scheduling for LLM Inference on Memory-Limited Consumer GPUs](../Papers/modelos-pequenos-e-local/2611.01393-layer-wise-cpu-gpu-scheduling-for-llm-inference-on-memory.md) | 2026 | sistema | 1 | #tema/gpu #tema/cpu #tema/serving #tema/latencia #tema/pesos |
| [PowerInfer-2: Fast Large Language Model Inference on a Smartphone](../Papers/modelos-pequenos-e-local/2406.06282-powerinfer-2-fast-large-language-model-inference-on-a.md) | 2024 | sistema |  | #tema/on-device #tema/esparsidade #tema/serving #tema/cpu #tema/memoria |
| [Ternix: Learning and Deploying Ternary Language Models with Shared Scaling](../Papers/modelos-pequenos-e-local/2611.36480-ternix-learning-and-deploying-ternary-language-models-with.md) | 2026 | modelo | 0 | #tema/baixa-precisao #tema/quantizacao #tema/on-device #tema/cpu #tema/destilacao |
| [Little Brains, Big Feats: Exploring Compact Language Models](../Papers/modelos-pequenos-e-local/2606.30062-little-brains-big-feats-exploring-compact-language-models.md) | 2026 | benchmark | 0 | #tema/rag #tema/modelos-pequenos #tema/on-device #tema/cpu #tema/avaliacao #tema/benchmark |
| [Where Does the Energy Go? Profiling LLM Agent Inference on Blackwell GPUs](../Papers/agentes/2609.29707-where-does-the-energy-go-profiling-llm-agent-inference-on.md) | 2026 | analise |  | #tema/energia #tema/gpu #tema/cpu #tema/serving #tema/custo #tema/latencia |

## Recursos, repositórios e datasets (10)

- [alibaba/MNN](https://github.com/alibaba/MNN): Engine de inferência leve em C++ da Alibaba, testado em escala e voltado a LLMs on-device e Edge AI de alta performance, com suporte a ARM e Vulkan.
- [FareedKhan-dev/kimi-k3-in-c](https://github.com/FareedKhan-dev/kimi-k3-in-c): O autor descreve uma implementação em C99 portátil que roda inferência do Kimi K3, de 2,78 trilhões de parâmetros, em uma única CPU com 8,24 GB de RAM. Sem BLAS, sem framework e sem GPU, com licença Apache-2.0.
- [kvcache-ai/ktransformers](https://github.com/kvcache-ai/ktransformers): Framework em Python e Apache-2.0 para experimentar otimizações heterogêneas de inferência e fine-tuning de LLMs.
- [Dicklesworthstone/franken_ocr](https://github.com/Dicklesworthstone/franken_ocr): Motor de OCR em Rust puro que roda só na CPU, feito para o Baidu Unlimited-OCR, um VLM de 3B com mistura de especialistas derivado do DeepSeek-OCR, e modelos parecidos. Usa kernels próprios int8 e int4, com SIMD AVX512 e NEON, sem framework de ML, Python ou GPU.
- [hyperionaidev/smolmaxxing](https://github.com/hyperionaidev/smolmaxxing): Versão customizada do llama.cpp em C voltada a rodar diferentes LLMs nos menores dispositivos possíveis, com foco em AI de borda, quantização e modelos on-device. Licença MIT.
- [mozilla-ai/llamafile](https://github.com/mozilla-ai/llamafile): Distribui e executa LLMs em um único arquivo executável, multiplataforma. Usa GGUF e llama.cpp para inferência local em C++.
- [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp): Implementação de inferência de LLMs em C/C++ sobre a biblioteca ggml, com licença MIT. O repositório existe desde março de 2023 e tem 139.808 estrelas no GitHub.
- [pnnbao97/VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS): Sistema de texto para fala em vietnamita com clonagem de voz instantânea, rodando on-device com inferência em tempo real em CPU e áudio em 48kHz. Licença Apache-2.0.
- [Tiiny-AI/PowerInfer](https://github.com/Tiiny-AI/PowerInfer): Sistema em C++ para serving de LLMs em alta velocidade na implantação local, segundo o autor. O foco é inferência em máquina própria.
- [datawhalechina/handy-ollama](https://github.com/datawhalechina/handy-ollama): Material didático em chinês para aprender Ollama na prática, com deploy de LLMs na CPU. Cobre GGUF, LangChain, LlamaIndex, agentes e RAG.

## Posts (3)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [Chip Elberta projeta 1.408 tok/s a 25W para 32 agentes](../Posts/X/2026-12-25-chip-elberta-projeta-1-408-tok-s-a-25w-para-32.md) | @crazyMLguy | X | 2026-12-25 |
| [Asynchronous Attention reaproveita a atenção do token anterior para acelerar MoE](../Posts/X/2026-12-10-asynchronous-attention-reaproveita-a-atencao-do.md) | @SohirMaskey | X | 2026-12-10 |
| [Como montar um LLM local: dúvida sobre hardware com orçamento quase zero](../Posts/Reddit/2026-12-01-como-montar-um-llm-local-duvida-sobre-hardware-com.md) | u/Izekun64 | Reddit | 2026-12-01 |
