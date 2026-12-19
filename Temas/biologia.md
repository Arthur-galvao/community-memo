---
tags: [tema/biologia]
---
# Biologia

Biologia investiga sequências, sistemas e processos vivos, da escala molecular à dos organismos. Em IA, textos desta tag costumam tratar de análise de dados experimentais, literatura científica, predição de estruturas e problemas de genômica. Os dados são ruidosos, de alta dimensionalidade e mudam rápido, então a confiança do modelo pode superar a evidência disponível.

**Temas vizinhos:** [Agentes (agents)](agentes.md), [Ciência](ciencia.md), [Benchmark](benchmark.md), [Modelos pequenos (small language models)](modelos-pequenos.md), [Quantização](quantizacao.md), [Sistemas multiagente (multi-agent)](multiagente.md)

[Início](../README.md)

## Papers (13)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [The Rise of Small Language Models in Healthcare: A Comprehensive Survey](../Papers/modelos-pequenos-e-local/2504.17119-the-rise-of-small-language-models-in-healthcare-a.md) | 2025 | survey | 62 | #tema/modelos-pequenos #tema/survey #tema/biologia #tema/privacidade #tema/quantizacao |
| [AI Scientists for Building Virtual-Cell Models](../Papers/matematica-e-ciencia/2508.02276-ai-scientists-for-building-virtual-cell-models.md) | 2025 | sistema | 23 | #tema/agentes #tema/multiagente #tema/biologia #tema/ciencia #tema/planejamento |
| [Bolmo: Byteifying the Next Generation of Language Models](../Papers/arquiteturas/2512.15586-bolmo-byteifying-the-next-generation-of-language-models.md) | 2025 | modelo | 15 | #tema/tokenizacao #tema/pesos-abertos #tema/codigo #tema/biologia |
| [PaperSearchQA: Learning to Search and Reason over Scientific Papers with RLVR](../Papers/matematica-e-ciencia/2601.18207-papersearchqa-learning-to-search-and-reason-over-scientific.md) | 2026 | dataset | 10 | #tema/rag #tema/agentes #tema/dados #tema/benchmark #tema/verificacao #tema/biologia |
| [Towards a Medical AI Scientist](../Papers/matematica-e-ciencia/2603.28589-towards-a-medical-ai-scientist.md) | 2026 | sistema | 9 | #tema/agentes #tema/ciencia #tema/biologia #tema/avaliacao #tema/multiagente |
| [An immune world model for multiscale forecasting and therapeutic hypothesis generation](../Papers/matematica-e-ciencia/2609.14709-an-immune-world-model-for-multiscale-forecasting-and.md) | 2026 | modelo | 4 | #tema/modelo-de-mundo #tema/biologia #tema/agentes #tema/ciencia #tema/evolutivo |
| [Mechanistic Interpretability of Antibody Language Models Using SAEs](../Papers/interpretabilidade/2512.05794-mechanistic-interpretability-of-antibody-language-models.md) | 2025 | analise | 3 | #tema/sae #tema/interpretabilidade #tema/steering #tema/biologia |
| [Chaining thoughts and LLMs to learn DNA structural biophysics](../Papers/matematica-e-ciencia/2403.01332-chaining-thoughts-and-llms-to-learn-dna-structural.md) | 2024 | analise | 3 | #tema/biologia #tema/cot #tema/instrucao #tema/ciencia |
| [MedPsy: State-of-the-Art Small Medical Language Models for Efficient Edge Deployment](../Papers/modelos-pequenos-e-local/2611.02011-medpsy-state-of-the-art-small-medical-language-models-for.md) | 2026 | modelo | 2 | #tema/modelos-pequenos #tema/on-device #tema/quantizacao #tema/biologia #tema/energia #tema/latencia |
| [MedSWE-Bench: A Benchmark for Biomedical Software Engineering Agents](../Papers/codigo/2612.01540-medswe-bench-a-benchmark-for-biomedical-software.md) | 2026 | benchmark | 1 | #tema/benchmark #tema/agentes #tema/swe #tema/ciencia #tema/biologia #tema/multilingue |
| [Sage-Med-Harness: Scaling Medical Agents with a Co-Evolving Component Ecosystem](../Papers/agentes/2612.02356-sage-med-harness-scaling-medical-agents-with-a-co-evolving.md) | 2026 | sistema | 0 | #tema/harness #tema/agentes #tema/ferramentas #tema/biologia |
| [BioCoder: A Benchmark for Bioinformatics Code Generation with Large Language Models](../Papers/codigo/2308.16458-biocoder-a-benchmark-for-bioinformatics-code-generation.md) | 2023 | benchmark |  | #tema/benchmark #tema/avaliacao #tema/biologia #tema/codigo #tema/testes |
| [Circuit Tracing in Autoregressive Protein Language Models](../Papers/interpretabilidade/2606.16044-circuit-tracing-in-autoregressive-protein-language-models.md) | 2026 | metodo |  | #tema/interpretabilidade #tema/circuitos #tema/sae #tema/biologia |

## Recursos, repositórios e datasets (8)

- [ElanaPearl/InterPLM](https://github.com/ElanaPearl/InterPLM): Projeto que descobre features interpretáveis em modelos de linguagem de proteínas usando sparse autoencoders (SAEs). Escrito em Python, licença MIT.
- [Idavidrein/gpqa](https://huggingface.co/datasets/Idavidrein/gpqa): Dataset de perguntas de múltipla escolha muito difíceis, escritas e validadas por especialistas em biologia, física e química. Segundo o card, especialistas acertam só 34% quando respondem perguntas de outra área, mesmo com acesso ao Google por mais de 30 minutos.
- [qiaojin/PubMedQA](https://huggingface.co/datasets/qiaojin/PubMedQA): Dataset de question answering que pede respostas sim, não ou talvez a perguntas de pesquisa (por exemplo, se estatinas pré-operatórias reduzem fibrilação atrial) usando os abstracts correspondentes. As 500 perguntas do pqa_labeled formam o conjunto de teste, com leaderboard oficial.
- [openscientist-io/openscientist](https://github.com/openscientist-io/openscientist): Projeto em Python sob Apache-2.0 descrito como um co-cientista de IA, com tópicos em geração de hipóteses, automação de pesquisa, descoberta científica e bioinformática. Os tópicos citam LLM agents e doença de Alzheimer.
- [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills): Biblioteca de skills que propõe transformar qualquer agente em AI Scientist. O autor afirma 177 skills validados e mais de 100 bases científicas em biologia, química, medicina e drug discovery, compatível com Cursor, Claude Code, Codex e o padrão Agent Skills.
- [neginb/OpenMedReason](https://huggingface.co/datasets/neginb/OpenMedReason): Dataset de VQA médica com chain-of-thought ancorado na imagem: cada exemplo junta uma imagem biomédica, uma questão de múltipla escolha e uma trajetória de referência que vai da evidência visual ao conhecimento médico, raciocínio clínico e resposta. O split de teste adiciona uma rubrica por exemplo para medir o raciocínio.
- [FreedomIntelligence/Awesome-AI4Med](https://github.com/FreedomIntelligence/Awesome-AI4Med): Lista curada de modelos de linguagem médicos, sistemas multimodais, datasets e benchmarks da área de saúde.
- [shibing624/medical](https://huggingface.co/datasets/shibing624/medical): Dataset médico em chinês de texto puro, com dados de enciclopédia para pré-treino, dados de instruction tuning e dados para modelo de recompensa.
