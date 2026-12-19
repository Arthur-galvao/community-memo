---
tags: [tema/ocr]
---
# OCR (reconhecimento óptico de caracteres)

OCR é o reconhecimento óptico de caracteres, ou seja, a extração de texto a partir de imagens de documentos, formulários e cenas. Ele faz a ponte entre papel ou captura de tela e dados legíveis por máquina. Documentos limpos são resolvidos com rapidez, mas layouts complexos, caligrafia, baixa resolução e tabelas exigem modelos visuais mais caros e revisão cuidadosa.

**Temas vizinhos:** [Multimodal](multimodal.md), [Visão computacional (vision)](visao.md), [Benchmark](benchmark.md), [Modelos pequenos (small language models)](modelos-pequenos.md), [Multilíngue (multilingual)](multilingue.md), [Avaliação (evaluation)](avaliacao.md)

[Início](../README.md)

## Papers (15)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [SmolDocling: An ultra-compact vision-language model for end-to-end multi-modal document conversion](../Papers/multimodal-e-mundo/2503.11576-smoldocling-an-ultra-compact-vision-language-model-for-end.md) | 2025 | modelo | 73 | #tema/multimodal #tema/ocr #tema/modelos-pequenos #tema/visao #tema/dados |
| [olmOCR 2: Unit Test Rewards for Document OCR](../Papers/pos-treino-e-rl/2510.19817-olmocr-2-unit-test-rewards-for-document-ocr.md) | 2025 | sistema | 66 | #tema/ocr #tema/multimodal #tema/rl #tema/recompensa #tema/visao |
| [Qianfan-OCR: A Unified End-to-End Model for Document Intelligence](../Papers/multimodal-e-mundo/2603.13398-qianfan-ocr-a-unified-end-to-end-model-for-document.md) | 2026 | modelo | 29 | #tema/multimodal #tema/ocr #tema/cot #tema/visao #tema/benchmark |
| [HunyuanOCR-1.5: Making Lightweight OCR VLMs Faster and Better](../Papers/multimodal-e-mundo/2607.04884-hunyuanocr-1-5-making-lightweight-ocr-vlms-faster-and-better.md) | 2026 | modelo | 24 | #tema/multimodal #tema/ocr #tema/modelos-pequenos #tema/decodificacao-especulativa #tema/multilingue #tema/benchmark |
| [Baseer: A Vision-Language Model for Arabic Document-to-Markdown OCR](../Papers/multimodal-e-mundo/2509.18174-baseer-a-vision-language-model-for-arabic-document-to.md) | 2025 | modelo | 13 | #tema/multimodal #tema/ocr #tema/multilingue #tema/visao #tema/benchmark |
| [MORE: A Multilingual Document Parsing Benchmark and Evaluation](../Papers/portugues-e-multilingue/2607.02956-more-a-multilingual-document-parsing-benchmark-and.md) | 2026 | benchmark | 4 | #tema/multimodal #tema/ocr #tema/multilingue #tema/benchmark #tema/avaliacao #tema/visao |
| [ICDAR2026 Competition on Multimodal Reasoning over Documents in Multiple Domains](../Papers/memoria-rag-contexto/2609.25055-icdar2026-competition-on-multimodal-reasoning-over.md) | 2026 | benchmark | 3 | #tema/multimodal #tema/visao #tema/ocr #tema/benchmark #tema/agentes |
| [Small yet Assistive: Spatially-Aware Post-Training for Low Vision](../Papers/modelos-pequenos-e-local/2609.28757-small-yet-assistive-spatially-aware-post-training-for-low.md) | 2026 | modelo | 1 | #tema/multimodal #tema/visao #tema/ocr #tema/on-device #tema/quantizacao #tema/modelos-pequenos |
| [SAVIOR: Sample-efficient Adaptation of Vision-Language Models for OCR Representation](../Papers/multimodal-e-mundo/2611.27319-savior-sample-efficient-adaptation-of-vision-language.md) | 2026 | dataset | 1 | #tema/ocr #tema/multimodal #tema/dados #tema/avaliacao #tema/visao |
| [EXAONE 4.5 Technical Report](../Papers/pretreino-e-dados/2604.08644-exaone-4-5-technical-report.md) | 2026 | modelo | 0 | #tema/multimodal #tema/visao #tema/ocr #tema/contexto-longo #tema/pesos-abertos #tema/relatorio-tecnico |
| [Qwen-VL: A Versatile Vision-Language Model for Understanding, Localization, Text Reading, and Beyond](../Papers/multimodal-e-mundo/2308.12966-qwen-vl-a-versatile-vision-language-model-for-understanding.md) | 2023 | modelo |  | #tema/multimodal #tema/visao #tema/imagem #tema/ocr #tema/instrucao |
| [OCRBench: On the Hidden Mystery of OCR in Large Multimodal Models](../Papers/multimodal-e-mundo/2305.07895-ocrbench-on-the-hidden-mystery-of-ocr-in-large-multimodal.md) | 2023 | benchmark |  | #tema/benchmark #tema/ocr #tema/multimodal #tema/avaliacao #tema/imagem |
| [Qwen2.5-VL Technical Report](../Papers/multimodal-e-mundo/2502.13923-qwen2-5-vl-technical-report.md) | 2025 | modelo |  | #tema/multimodal #tema/visao #tema/imagem #tema/video #tema/ocr #tema/posicional |
| [MultiFinBen: A Multilingual, Multimodal, and Difficulty-Aware Benchmark for Financial LLM Evaluation](../Papers/portugues-e-multilingue/2506.14028-multifinben-a-multilingual-multimodal-and-difficulty-aware.md) | 2025 | benchmark |  | #tema/benchmark #tema/multimodal #tema/multilingue #tema/avaliacao #tema/ocr |
| [Escriba-OCR: A 1B Vision-Language Model for Error-Preserving Transcription of Handwritten Portuguese Essays](../Papers/portugues-e-multilingue/2611.29874-escriba-ocr-a-1b-vision-language-model-for-error-preserving.md) | 2026 | modelo | 0 | #tema/ocr #tema/portugues #tema/multimodal #tema/visao #tema/modelos-pequenos #tema/quantizacao |

## Recursos, repositórios e datasets (16)

- [opendataloader-project/opendataloader-pdf](https://github.com/opendataloader-project/opendataloader-pdf): Parser de PDF open-source que converte documentos em dados prontos para IA, com saída em JSON, Markdown e HTML segundo os tópicos. Suporta OCR e caixas delimitadoras, em Java e licença Apache-2.0.
- [HuggingFaceM4/Docmatix](https://huggingface.co/datasets/HuggingFaceM4/Docmatix): Dataset massivo para perguntas e respostas visuais sobre documentos (DocVQA), usado no fine-tuning do modelo visão-linguagem Idefics3. Faz parte do lançamento do Idefics3, em inglês e com licença MIT.
- [allenai/olmocr](https://github.com/allenai/olmocr): Kit de ferramentas da Allen AI para linearizar PDFs e montar datasets de treino para LLMs. Em Python, licença Apache-2.0.
- [studio-dots-ai/dots.ocr](https://github.com/studio-dots-ai/dots.ocr): Modelo de linguagem e visão único para análise de layout de documentos multilíngues. Em Python, licença MIT.
- [umlx5h/LLPlayer](https://github.com/umlx5h/LLPlayer): Player de mídia para aprendizado de idiomas, com legendas duplas, legendas geradas por IA, tradução em tempo real e recursos de ASR, OCR e LLM local via Ollama e Whisper.
- [paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx): Sistema de gestão de documentos mantido pela comunidade que escaneia, indexa e arquiva documentos, com OCR e recursos de aprendizado de máquina. É uma aplicação Django com front-end Angular.
- [ciddwd/overlay-translator](https://github.com/ciddwd/overlay-translator): Tradutor de tela em tempo real para Android, sem root, pensado para jogos, visual novels e mangás. Usa OCR local ou na nuvem, LLMs offline, vários serviços de tradução e TTS, exibindo o texto sobre a tela.
- [Dicklesworthstone/franken_ocr](https://github.com/Dicklesworthstone/franken_ocr): Motor de OCR em Rust puro que roda só na CPU, feito para o Baidu Unlimited-OCR, um VLM de 3B com mistura de especialistas derivado do DeepSeek-OCR, e modelos parecidos. Usa kernels próprios int8 e int4, com SIMD AVX512 e NEON, sem framework de ML, Python ou GPU.
- [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR): Toolkit em Python da PaddlePaddle para OCR que converte documentos PDF ou imagens em dados estruturados para LLMs, com suporte a mais de 100 idiomas. Também faz parsing de documentos e extração de informação de chaves (KIE). Licença Apache-2.0.
- [jev-chat/jev-chat-jarvis](https://github.com/jev-chat/jev-chat-jarvis): Assistente de decisão de chat para Android, Windows, macOS e iOS, escrito em Kotlin. Antes da resposta, lê a conversa, julga intenção e risco e rascunha respostas que você preenche com um toque; o envio continua sendo seu. Licença MIT.
- [Unstructured-IO/unstructured](https://github.com/Unstructured-IO/unstructured): Solução de ETL em código aberto que converte documentos complexos em formatos limpos e estruturados para modelos de linguagem. O autor menciona ainda uma plataforma enterprise para partição, enriquecimento, chunking e embeddings.
- [Zipstack/unstract](https://github.com/Zipstack/unstract): Plataforma de extração de dados não estruturados guiada por LLM, voltada a implantações via API e workflows de ETL. Os tópicos incluem OCR, extração de PDF e saída estruturada em JSON.
- [opendatalab/MinerU](https://github.com/opendatalab/MinerU): Ferramenta em Python que transforma documentos complexos, como PDFs e arquivos do Office, em Markdown ou JSON prontos para fluxos de agentes. Inclui análise de layout e OCR.
- [datalab-to/marker](https://github.com/datalab-to/marker): Ferramenta em Python que converte PDF, DOCX e EPUB em Markdown e JSON com alta precisão, usando OCR e modelos de deep learning. Licença Apache-2.0 e mais de 41 mil estrelas.
- [allenai/olmOCR-bench](https://huggingface.co/datasets/allenai/olmOCR-bench): Benchmark da Allen AI com 1.403 PDFs e 7.010 casos de teste que verificam propriedades esperadas na saída de um bom sistema de OCR. Avalia a conversão fiel de documentos para markdown, preservando texto e estrutura.
- [OCR Arena 2.0](https://ocrarena.ai/): Ferramenta gratuita da Extend para avaliar modelos de OCR nos próprios documentos, comparando 16 modelos entre LLMs gerais, OCR de pesos abertos e APIs de documentos, com o mesmo documento para todos. Permite comparar dois modelos lado a lado, rodar avaliações no navegador com juiz-LLM ou executar benchmarks pelo agente de código via servidor MCP. Diz que as chaves ficam na aba do navegador, que cada modelo usa o prompt ou as configurações documentadas pelo fabricante e que prompts e método de julgamento são publicados.

## Posts (7)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [OCR Arena 2.0 compara 16 modelos de OCR nos seus próprios documentos com juiz-LLM](../Posts/X/2026-12-18-ocr-arena-2-0-compara-16-modelos-de-ocr-nos-seus.md) | @kushalbyatnal | X | 2026-12-18 |
| [GPT-6.3 Astra reconstruiu 4 documentos triturados em 20 minutos](../Posts/Reddit/2026-12-15-gpt-6-3-astra-reconstruiu-4-documentos-triturados.md) | u/WaqarKhanHD | Reddit | 2026-12-15 |
| [Churro Document Studio: GUI desktop open source para reconhecer manuscritos históricos](../Posts/Reddit/2026-12-13-churro-document-studio-gui-desktop-open-source-para.md) | u/DanielVeres | Reddit | 2026-12-13 |
| [OCRia-nano-1: OCR de PDF em CPU com 8 milhões de parâmetros](../Posts/Instagram/2026-11-29-ocria-nano-1-ocr-de-pdf-em-cpu-com-8-milhoes-de.md) | @fabianocarvalhojr | Instagram | 2026-11-29 |
| [OXR converte PDFs e scans em Markdown ou JSON](../Posts/Instagram/2026-11-26-oxr-converte-pdfs-e-scans-em-markdown-ou-json.md) | @gittrend.io | Instagram | 2026-11-26 |
| [RAG sobre 7.400 PDFs de contratos com layouts inconsistentes: extração de seções](../Posts/Reddit/2026-11-23-rag-sobre-7-400-pdfs-de-contratos-com-layouts.md) | u/(deleted) | Reddit | 2026-11-23 |
| [TextFold: leitura em cinco níveis de detalhe](../Posts/Instagram/2026-11-15-textfold-leitura-em-cinco-niveis-de-detalhe.md) | @gittrend.io | Instagram | 2026-11-15 |
