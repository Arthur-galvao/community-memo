---
tags: [mapa]
---
# Repositórios e datasets

[Início](README.md)

## O que aparece aqui

Os 12 lotes trazem 766 entradas, 546 repositórios do GitHub e 220 datasets do Hugging Face. Depois da revisão, 750 ficaram como úteis e 16 foram descartadas.

A área com mais itens é multimodal-e-mundo (100), seguida por agentes (85) e pretreino-e-dados (81). Também aparecem avaliação (63), pós-treino-e-rl (49), memória e RAG (46), inferência (43), código (42) e ajuste fino e fusão (40).

A maioria dos repos são ferramentas e frameworks: motores de inferência, bibliotecas de treino, servidores MCP, guias e surveys. Os datasets cobrem instrução, diálogo, raciocínio, código, dados científicos e visão.

Entre os descartes estão um repositório de curso, uma API de corretagem fora do tema, uma base de marketing, um gateway que agrupa contas para usar modelos gratuitos, um plugin com suporte a múltiplas contas e um dataset unfiltered que remove recusas do ShareGPT.

## O que vale abrir primeiro

- [llama.cpp: inferência de LLMs em C/C++](https://github.com/ggml-org/llama.cpp): motor em C/C++ sobre a biblioteca ggml, com 139.808 estrelas no GitHub.
- [BitNet: framework de inferência para LLMs de 1 bit](https://github.com/microsoft/BitNet): framework oficial da Microsoft, em C++.
- [DeepSeek-MoE: especialização em mixture-of-experts](https://github.com/deepseek-ai/DeepSeek-MoE): repositório do trabalho sobre especialização de especialistas em modelos MoE.
- [Kimi-VL: modelo visão-linguagem MoE](https://github.com/MoonshotAI/Kimi-VL): raciocínio multimodal, contexto longo e capacidades agênticas, segundo o projeto.
- [LightRAG: RAG simples e rápido](https://github.com/HKUDS/LightRAG): implementação de retrieval-augmented generation apresentada na EMNLP 2025.
- [HELM: avaliação holística de modelos de fundação](https://github.com/stanford-crfm/helm): framework em Python do CRFM de Stanford para avaliação reproduzível e transparente.
- [PEFT: fine-tuning eficiente em parâmetros](https://github.com/huggingface/peft): biblioteca da Hugging Face com LoRA e adapters.
- [QLoRA: ajuste fino eficiente de LLMs quantizados](https://github.com/artidoro/qlora): código da técnica que combina quantização com LoRA.
- [llamafile: LLMs em um único arquivo](https://github.com/mozilla-ai/llamafile): distribuição e execução de LLMs com um arquivo só.
- [lmsys-chat-1M: um milhão de conversas reais com LLMs](https://huggingface.co/datasets/lmsys/lmsys-chat-1m): coletadas de 210 mil IPs únicos no demo do Vicuna e no Chatbot Arena, entre abril e agosto de 2023.
- [OpenHermes-2.5: dataset por trás dos modelos](https://huggingface.co/datasets/teknium/OpenHermes-2.5): compilação de fontes abertas e dados sintéticos, segundo o autor.
- [PubMedQA: perguntas biomédicas](https://huggingface.co/datasets/qiaojin/PubMedQA): perguntas de pesquisa com respostas sim, não ou talvez, usando os abstracts correspondentes.

## Cuidado ao ler

As descrições vêm dos próprios autores e são material de divulgação. Números como estrelas e downloads foram coletados no momento da coleta e mudam com o tempo. Vários resumos repetem alegações do autor, como o AirLLM rodar modelos de até 2,8 trilhões de parâmetros em uma GPU de 4GB, o Headroom falar em 20% a 95% menos tokens e o dataset mental_health_counseling_conversations citar mais de 100 mil downloads desde 2023. Nada disso foi verificado de forma independente. Itens marcados como util:false trazem motivo curto e ficam fora da contagem útil.

## Por área

- [Arquiteturas e atenção](Mapas/arquiteturas.md): 31 repositórios, 0 datasets
- [Pré-treino, dados e escala](Mapas/pretreino-e-dados.md): 25 repositórios, 56 datasets
- [Pós-treino, RL e alinhamento](Mapas/pos-treino-e-rl.md): 28 repositórios, 21 datasets
- [Raciocínio e computação em tempo de teste](Mapas/raciocinio.md): 17 repositórios, 11 datasets
- [Inferência e serving](Mapas/inferencia.md): 43 repositórios, 0 datasets
- [Quantização, poda e destilação](Mapas/quantizacao-e-compressao.md): 15 repositórios, 0 datasets
- [Modelos pequenos e LLM local](Mapas/modelos-pequenos-e-local.md): 28 repositórios, 0 datasets
- [Agentes, ferramentas e orquestração](Mapas/agentes.md): 77 repositórios, 8 datasets
- [Código e engenharia de software](Mapas/codigo.md): 35 repositórios, 7 datasets
- [Memória, RAG e contexto longo](Mapas/memoria-rag-contexto.md): 46 repositórios, 0 datasets
- [Avaliação e benchmarks](Mapas/avaliacao.md): 33 repositórios, 30 datasets
- [Interpretabilidade](Mapas/interpretabilidade.md): 15 repositórios, 1 datasets
- [Segurança, alucinação e honestidade](Mapas/seguranca-e-honestidade.md): 29 repositórios, 7 datasets
- [Multimodal, voz, vídeo e modelos de mundo](Mapas/multimodal-e-mundo.md): 53 repositórios, 47 datasets
- [Matemática, prova formal e ciência](Mapas/matematica-e-ciencia.md): 22 repositórios, 14 datasets
- [Ajuste fino, fusão e aprendizado contínuo](Mapas/ajuste-fino-e-fusao.md): 29 repositórios, 11 datasets
- [Português e multilíngue](Mapas/portugues-e-multilingue.md): 8 repositórios, 3 datasets
