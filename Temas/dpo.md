---
tags: [tema/dpo]
---
# Otimização direta de preferências (DPO)

A otimização direta de preferências ajusta a política usando diretamente pares de respostas preferidas e rejeitadas. A perda vem de uma forma fechada do objetivo do RLHF e dispensa treinar um modelo de recompensa separado ou amostrar da política. Em troca, o método exige pares de boa qualidade, precisa manter duas passagens do modelo na memória e é sensível a exemplos fora da distribuição.

**Temas vizinhos:** [Recompensa (reward)](recompensa.md), [Aprendizado por reforço (RL)](rl.md), [Alinhamento (alignment)](alinhamento.md), [Avaliação (evaluation)](avaliacao.md), [Aprendizado por reforço com feedback humano (RLHF)](rlhf.md), [Ajuste por instruções (instruction tuning)](instrucao.md)

[Início](../README.md)

## Papers (25)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [Diffusion Model Alignment Using Direct Preference Optimization](../Papers/pos-treino-e-rl/2311.12908-diffusion-model-alignment-using-direct-preference.md) | 2023 | metodo | 1089 | #tema/dpo #tema/alinhamento #tema/difusao #tema/imagem #tema/recompensa |
| [DeepSeek LLM: Scaling Open-Source Language Models with Longtermism](../Papers/pos-treino-e-rl/2401.02954-deepseek-llm-scaling-open-source-language-models-with.md) | 2024 | modelo | 925 | #tema/dpo #tema/pretreino #tema/escala #tema/pesos-abertos #tema/relatorio-tecnico |
| [Self-Rewarding Language Models](../Papers/pos-treino-e-rl/2401.10020-self-rewarding-language-models.md) | 2024 | metodo | 868 | #tema/recompensa #tema/juiz-llm #tema/dpo #tema/self-play #tema/alinhamento |
| [Self-Play Fine-Tuning Converts Weak Language Models to Strong Language Models](../Papers/pos-treino-e-rl/2401.01335-self-play-fine-tuning-converts-weak-language-models-to.md) | 2024 | metodo | 737 | #tema/self-play #tema/instrucao #tema/dpo #tema/rl |
| [What Makes Good Data for Alignment? A Comprehensive Study of Automatic Data Selection in Instruction Tuning](../Papers/pos-treino-e-rl/2312.15685-what-makes-good-data-for-alignment-a-comprehensive-study-of.md) | 2023 | analise | 519 | #tema/instrucao #tema/dados #tema/dpo #tema/avaliacao |
| [WebThinker: Empowering Large Reasoning Models with Deep Research Capability](../Papers/agentes/2504.21776-webthinker-empowering-large-reasoning-models-with-deep.md) | 2025 | metodo | 426 | #tema/agentes #tema/web #tema/ferramentas #tema/dpo #tema/rl #tema/raciocinio |
| [Multi-Modal Hallucination Control by Visual Information Grounding](../Papers/multimodal-e-mundo/2403.14003-multi-modal-hallucination-control-by-visual-information.md) | 2024 | metodo | 349 | #tema/multimodal #tema/alucinacao #tema/dpo #tema/visao |
| [Self-Play Preference Optimization for Language Model Alignment](../Papers/pos-treino-e-rl/2405.00675-self-play-preference-optimization-for-language-model.md) | 2024 | metodo | 307 | #tema/rlhf #tema/dpo #tema/rl #tema/self-play #tema/recompensa |
| [Reinforcement Learning from Human Feedback](../Papers/pos-treino-e-rl/2504.12501-reinforcement-learning-from-human-feedback.md) | 2025 | survey | 134 | #tema/rlhf #tema/dpo #tema/rl #tema/recompensa #tema/destilacao #tema/avaliacao |
| [Ovis2.5 Technical Report](../Papers/pos-treino-e-rl/2508.11737-ovis2-5-technical-report.md) | 2025 | modelo | 119 | #tema/multimodal #tema/visao #tema/relatorio-tecnico #tema/dpo #tema/grpo #tema/pesos-abertos |
| [Phi-4-Mini-Reasoning: Exploring the Limits of Small Reasoning Language Models in Math](../Papers/modelos-pequenos-e-local/2504.21233-phi-4-mini-reasoning-exploring-the-limits-of-small.md) | 2025 | metodo | 55 | #tema/raciocinio #tema/cot #tema/dados-sinteticos #tema/dpo #tema/rl #tema/modelos-pequenos |
| [Language Imbalance Driven Rewarding for Multilingual Self-improving](../Papers/portugues-e-multilingue/2410.08964-language-imbalance-driven-rewarding-for-multilingual-self.md) | 2024 | metodo | 40 | #tema/dpo #tema/rl #tema/multilingue #tema/recompensa #tema/instrucao |
| [Process-based Self-Rewarding Language Models](../Papers/pos-treino-e-rl/2503.03746-process-based-self-rewarding-language-models.md) | 2025 | metodo | 37 | #tema/raciocinio #tema/matematica #tema/recompensa #tema/juiz-llm #tema/dpo |
| [Reinforcement Learning from Human Feedback: A Statistical Perspective](../Papers/pos-treino-e-rl/2604.02507-reinforcement-learning-from-human-feedback-a-statistical.md) | 2026 | survey | 4 | #tema/rlhf #tema/dpo #tema/estatistica #tema/avaliacao #tema/alinhamento |
| [Advancing Polish Language Modeling through Tokenizer Optimization in the Bielik v3 7B and 11B Series](../Papers/pretreino-e-dados/2604.10799-advancing-polish-language-modeling-through-tokenizer.md) | 2026 | modelo | 1 | #tema/tokenizacao #tema/multilingue #tema/pretreino #tema/dpo #tema/grpo #tema/relatorio-tecnico |
| [Emergent Unfaithfulness: How Alignment Training Causes Language Models to Silently Override Task Faithfulness](../Papers/raciocinio/2610.00568-emergent-unfaithfulness-how-alignment-training-causes.md) | 2026 | analise | 1 | #tema/alinhamento #tema/honestidade #tema/cot #tema/avaliacao #tema/seguranca #tema/dpo |
| [It Takes Two: Your GRPO Is Secretly DPO](../Papers/pos-treino-e-rl/2510.00977-it-takes-two-your-grpo-is-secretly-dpo.md) | 2025 | metodo |  | #tema/grpo #tema/dpo #tema/rl #tema/recompensa |
| [Tulu 3: Pushing Frontiers in Open Language Model Post-Training](../Papers/pos-treino-e-rl/2411.15124-tulu-3-pushing-frontiers-in-open-language-model-post.md) | 2024 | sistema |  | #tema/instrucao #tema/dpo #tema/rl #tema/recompensa #tema/avaliacao #tema/dados |
| [Preference Optimization with Multi-Sample Comparisons](../Papers/pos-treino-e-rl/2410.12138-preference-optimization-with-multi-sample-comparisons.md) | 2024 | metodo |  | #tema/dpo #tema/rlhf #tema/alinhamento #tema/recompensa |
| [A General Theoretical Paradigm to Understand Learning from Human Preferences](../Papers/pos-treino-e-rl/2310.12036-a-general-theoretical-paradigm-to-understand-learning-from.md) | 2023 | teoria |  | #tema/dpo #tema/rlhf #tema/recompensa #tema/teoria #tema/alinhamento |
| [Robust Direct Preference Optimization under Preference Label-Flip Attacks](../Papers/pos-treino-e-rl/2610.24945-robust-direct-preference-optimization-under-preference.md) | 2026 | metodo | 0 | #tema/dpo #tema/rlhf #tema/recompensa #tema/robustez #tema/seguranca |
| [StepAudio 3 Music Technical Report](../Papers/pos-treino-e-rl/2609.16034-stepaudio-3-music-technical-report.md) | 2026 | sistema |  | #tema/audio #tema/multimodal #tema/dpo #tema/moe #tema/difusao |
| [LexReward: A Taxonomy-Driven Reward Framework for Legal Language Models](../Papers/pos-treino-e-rl/2609.39071-lexreward-a-taxonomy-driven-reward-framework-for-legal.md) | 2026 | metodo | 0 | #tema/recompensa #tema/dpo #tema/juiz-llm #tema/avaliacao |
| [CoMerge: Conflict-Driven Preference Optimization for Multi-Task Model Merging](../Papers/ajuste-fino-e-fusao/2609.02273-comerge-conflict-driven-preference-optimization-for-multi.md) | 2026 | metodo | 0 | #tema/fusao #tema/dpo #tema/benchmark |
| [Manacá-1B-Instruct-2: Reproducible Safety Alignment for a Native Brazilian-Portuguese LLM. Negative DPO Results, a Controlled Composition Scan, and a Silent Failure Mode of the LLM Judge](../Papers/portugues-e-multilingue/2610.20570-manaca-1b-instruct-2-reproducible-safety-alignment-for-a.md) | 2026 | modelo | 0 | #tema/portugues #tema/dpo #tema/alinhamento #tema/seguranca #tema/avaliacao #tema/pesos-abertos |

## Recursos, repositórios e datasets (13)

- [walkinglabs/hands-on-modern-rl](https://github.com/walkinglabs/hands-on-modern-rl): Currículo prático open-source que vai de conceitos básicos de RL até alinhamento de LLMs, RLVR e sistemas agênticos. Os tópicos incluem DPO, GRPO, PPO e PyTorch.
- [huggingface/alignment-handbook](https://github.com/huggingface/alignment-handbook): Receitas robustas da Hugging Face para alinhar modelos de linguagem a preferências humanas e de IA, construídas sobre Transformers.
- [oumi-ai/oumi](https://github.com/oumi-ai/oumi): Plataforma em Python sob Apache-2.0 para ajuste fino (SFT e RL), avaliação e implantação de modelos abertos como Qwen, Gemma e outros LLMs e VLMs agênticos. Os tópicos citam DPO, GRPO e LLM-as-a-judge.
- [modelscope/ms-swift](https://github.com/modelscope/ms-swift): Da ModelScope, permite usar PEFT ou parâmetros completos para CPT, SFT, DPO e GRPO em mais de 600 LLMs e 300 MLLMs, incluindo Qwen, DeepSeek, GLM, InternLM, Llama e Gemma. Aceito na AAAI 2025.
- [MakazhanAlpamys/Soup](https://github.com/MakazhanAlpamys/Soup): Faz fine-tuning de LLMs a partir de um único YAML. Segundo o autor, o layer streaming permite treinar um modelo 8B em uma GPU de notebook com 4 GB, com suporte a LoRA, DPO e GGUF.
- [mlabonne/orpo-dpo-mix-40k](https://huggingface.co/datasets/mlabonne/orpo-dpo-mix-40k): Mistura de datasets de preferência em inglês de alta qualidade, montada para treino com ORPO ou DPO, combinando fontes como Capybara-Preferences, distilabel-intel-orca-dpo-pairs e ultrafeedback-binarized-preferences-cleaned. Licença Apache-2.0.
- [Intel/orca_dpo_pairs](https://huggingface.co/datasets/Intel/orca_dpo_pairs): Dataset da Intel com 12 mil exemplos no estilo Orca, vindos do Open-Orca/OpenOrca, em pares para DPO. Licença Apache-2.0.
- [shibing624/MedicalGPT](https://github.com/shibing624/MedicalGPT): Projeto que treina um modelo GPT médico com um pipeline inspirado no ChatGPT, cobrindo pré-treino incremental, SFT, RLHF, DPO, ORPO e GRPO. Licença Apache-2.0.
- [TRL - Transformers Reinforcement Learning (documentação)](https://huggingface.co/docs/trl/index): Documentação da biblioteca TRL, que reúne treinadores para SFT, GRPO, DPO, modelagem de recompensa e destilação sobre transformers. Na versão v1.20.0, o AsyncGRPOTrainer passa a ser estável, desacoplando a geração em vLLM do treino para acelerar o GRPO.
- [Fine-tune Llama 2 with DPO](https://huggingface.co/blog/dpo-trl): Post que explica a diferença entre DPO e PPO e mostra o ajuste fino do Llama 2 7B com QLoRA usando o DPOTrainer do TRL em pares de preferência do dataset stack-exchange.
- [Reinforcement Learning from Human Feedback (livro)](https://rlhfbook.com/): Livro aberto sobre RLHF e pós-treinamento de LLMs, cobrindo instruction tuning, modelos de recompensa, rejection sampling, RL, destilação on-policy e algoritmos de alinhamento direto. Vem acompanhado de curso, código e biblioteca para comparar completudes em cada etapa do pós-treinamento.
- [Preference Tuning LLMs with Direct Preference Optimization Methods](https://huggingface.co/blog/pref-tuning): Avaliação empírica de DPO, IPO e KTO em modelos de 7B, com varredura de hiperparâmetros como beta e avaliação no MT-Bench. Conclui que DPO é o mais robusto no conjunto, e inclui adendo sobre um erro corrigido na implementação de IPO no TRL.
- [TRL (Transformers Reinforcement Learning)](https://huggingface.co/docs/trl): Biblioteca completa para treinar modelos de linguagem com SFT, GRPO, DPO, modelagem de recompensa e outros métodos. Inclui o AsyncGRPOTrainer estável, que desacopla geração e treino com um servidor vLLM. Documenta integrações com PEFT, DeepSpeed, Unsloth e vLLM.

## Posts (2)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [Alinhamento geral de chat melhora 14B em 9,2 pontos em código](../Posts/X/2026-12-25-alinhamento-geral-de-chat-melhora-14b-em-9-2-pontos.md) | @che_shr_cat | X | 2026-12-25 |
| [SFT, DPO e RLVR explicados pelas formas de supervisão](../Posts/X/2026-10-14-sft-dpo-e-rlvr-explicados-pelas-formas-de-supervisao.md) | @_avichawla | X | 2026-10-14 |
