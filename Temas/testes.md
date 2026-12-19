---
tags: [tema/testes]
---
# Testes (testing)

Testes são verificações automáticas que comparam o comportamento observado de um sistema ao esperado. Em IA, eles fornecem sinal objetivo para modelos e agentes corrigirem seu próprio trabalho. A cobertura nunca é completa: testes fracos dão falsa segurança, enquanto uma suíte longa demais encarece a manutenção e atrasa o ciclo de desenvolvimento.

**Temas vizinhos:** [Código (code generation)](codigo.md), [Avaliação (evaluation)](avaliacao.md), [Benchmark](benchmark.md), [Agentes (agents)](agentes.md), [Verificação (verification)](verificacao.md), [Engenharia de software (SWE)](swe.md)

[Início](../README.md)

## Papers (44)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [Teaching Large Language Models to Self-Debug](../Papers/codigo/2304.05128-teaching-large-language-models-to-self-debug.md) | 2023 | metodo | 1643 | #tema/codigo #tema/autocorrecao #tema/raciocinio #tema/testes |
| [An Empirical Evaluation of Using Large Language Models for Automated Unit Test Generation](../Papers/codigo/2302.06527-an-empirical-evaluation-of-using-large-language-models-for.md) | 2023 | metodo | 760 | #tema/codigo #tema/testes #tema/avaliacao |
| [CodeT: Code Generation with Generated Tests](../Papers/codigo/2207.10397-codet-code-generation-with-generated-tests.md) | 2022 | metodo | 735 | #tema/codigo #tema/testes #tema/verificacao #tema/benchmark |
| [CodeRL: Mastering Code Generation through Pretrained Models and Deep Reinforcement Learning](../Papers/codigo/2207.01780-coderl-mastering-code-generation-through-pretrained-models.md) | 2022 | metodo | 652 | #tema/codigo #tema/rl #tema/recompensa #tema/testes |
| [LEVER: Learning to Verify Language-to-Code Generation with Execution](../Papers/codigo/2302.08468-lever-learning-to-verify-language-to-code-generation-with.md) | 2023 | metodo | 442 | #tema/codigo #tema/verificacao #tema/reranking #tema/testes |
| [Multi-lingual Evaluation of Code Generation Models](../Papers/portugues-e-multilingue/2210.14868-multi-lingual-evaluation-of-code-generation-models.md) | 2022 | benchmark | 279 | #tema/codigo #tema/multilingue #tema/benchmark #tema/avaliacao #tema/testes |
| [Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses](../Papers/agentes/2604.25850-agentic-harness-engineering-observability-driven-automatic.md) | 2026 | metodo | 219 | #tema/harness #tema/agentes #tema/codigo #tema/swe #tema/testes #tema/memoria |
| [Copiloting the Copilots: Fusing Large Language Models with Completion Engines for Automated Program Repair](../Papers/codigo/2309.00608-copiloting-the-copilots-fusing-large-language-models-with.md) | 2023 | metodo | 197 | #tema/codigo #tema/reparo #tema/testes |
| [On the Evaluation of Large Language Models in Unit Test Generation](../Papers/codigo/2406.18181-on-the-evaluation-of-large-language-models-in-unit-test.md) | 2024 | analise | 186 | #tema/testes #tema/avaliacao #tema/benchmark #tema/codigo |
| [RLTF: Reinforcement Learning from Unit Test Feedback](../Papers/codigo/2307.04349-rltf-reinforcement-learning-from-unit-test-feedback.md) | 2023 | metodo | 168 | #tema/rl #tema/recompensa #tema/testes #tema/codigo |
| [SWE-Bench+: Enhanced Coding Benchmark for LLMs](../Papers/codigo/2410.06992-swe-bench-enhanced-coding-benchmark-for-llms.md) | 2024 | analise | 163 | #tema/avaliacao #tema/benchmark #tema/contaminacao #tema/testes |
| [Coder Reviewer Reranking for Code Generation](../Papers/codigo/2211.16490-coder-reviewer-reranking-for-code-generation.md) | 2022 | metodo | 147 | #tema/codigo #tema/reranking #tema/verificacao #tema/testes |
| [Execution-based Code Generation using Deep Reinforcement Learning](../Papers/codigo/2301.13816-execution-based-code-generation-using-deep-reinforcement.md) | 2023 | metodo | 139 | #tema/rl #tema/recompensa #tema/codigo #tema/testes |
| [UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench](../Papers/codigo/2506.09289-utboost-rigorous-evaluation-of-coding-agents-on-swe-bench.md) | 2025 | metodo | 95 | #tema/swe #tema/testes #tema/avaliacao #tema/codigo #tema/agentes |
| [FEA-Bench: A Benchmark for Evaluating Repository-Level Code Generation for Feature Implementation](../Papers/codigo/2503.06680-fea-bench-a-benchmark-for-evaluating-repository-level-code.md) | 2025 | benchmark | 93 | #tema/benchmark #tema/avaliacao #tema/codigo #tema/swe #tema/testes |
| [CodeMonkeys: Scaling Test-Time Compute for Software Engineering](../Papers/raciocinio/2501.14723-codemonkeys-scaling-test-time-compute-for-software.md) | 2025 | sistema | 73 | #tema/agentes #tema/codigo #tema/swe #tema/orcamento-de-raciocinio #tema/testes #tema/reparo |
| [CodeScope: An Execution-based Multilingual Multitask Multidimensional Benchmark for Evaluating LLMs on Code Understanding and Generation](../Papers/portugues-e-multilingue/2311.08588-codescope-an-execution-based-multilingual-multitask.md) | 2023 | benchmark | 73 | #tema/benchmark #tema/codigo #tema/avaliacao #tema/multilingue #tema/testes |
| [CodeJudgeBench: Benchmarking LLM-as-a-Judge for Coding Tasks](../Papers/avaliacao/2507.10535-codejudgebench-benchmarking-llm-as-a-judge-for-coding-tasks.md) | 2025 | benchmark | 71 | #tema/avaliacao #tema/juiz-llm #tema/benchmark #tema/codigo #tema/testes #tema/vies |
| [CodeContests+: High-Quality Test Case Generation for Competitive Programming](../Papers/codigo/2506.05817-codecontests-high-quality-test-case-generation-for.md) | 2025 | dataset | 57 | #tema/dados #tema/testes #tema/codigo #tema/agentes #tema/avaliacao |
| [SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents](../Papers/codigo/2605.21384-specbench-measuring-reward-hacking-in-long-horizon-coding.md) | 2026 | benchmark | 44 | #tema/benchmark #tema/swe #tema/avaliacao #tema/recompensa #tema/testes |
| [Dynamic Scaling of Unit Tests for Code Reward Modeling](../Papers/codigo/2501.01054-dynamic-scaling-of-unit-tests-for-code-reward-modeling.md) | 2025 | metodo | 40 | #tema/codigo #tema/testes #tema/recompensa #tema/rl #tema/modelos-pequenos |
| [HARDTESTGEN: A High-Quality RL Verifier Generation Pipeline for LLM Algorithmic Coding](../Papers/codigo/2505.24098-hardtestgen-a-high-quality-rl-verifier-generation-pipeline.md) | 2025 | metodo | 27 | #tema/testes #tema/verificacao #tema/recompensa #tema/rl #tema/dados-sinteticos |
| [SWE-World: Building Software Engineering Agents in Docker-Free Environments](../Papers/codigo/2602.03419-swe-world-building-software-engineering-agents-in-docker.md) | 2026 | sistema | 26 | #tema/agentes #tema/swe #tema/testes #tema/rl #tema/avaliacao |
| [SWE-Bench Pro Verified: A Reliable Benchmark for Software Engineering Agents](../Papers/codigo/2609.08149-swe-bench-pro-verified-a-reliable-benchmark-for-software.md) | 2026 | benchmark | 17 | #tema/avaliacao #tema/benchmark #tema/contaminacao #tema/testes #tema/agentes |
| [SWE-Doctor: Guiding Software Engineering Agents with Runtime Diagnosis from Multi-Faceted Bug Reproduction Tests](../Papers/codigo/2607.00990-swe-doctor-guiding-software-engineering-agents-with-runtime.md) | 2026 | metodo | 12 | #tema/agentes #tema/swe #tema/reparo #tema/testes #tema/verificacao |
| [GameLogicBench: Evaluating Coding Agents on Runtime Game Logic with Tick-Level State Assertions](../Papers/avaliacao/2609.21562-gamelogicbench-evaluating-coding-agents-on-runtime-game.md) | 2026 | benchmark | 6 | #tema/avaliacao #tema/benchmark #tema/agentes #tema/codigo #tema/testes |
| [MindForge: Teaching Small Language Models Whole-Life-Cycle Software Engineering via Source-Free Program Synthesis](../Papers/modelos-pequenos-e-local/2607.27146-mindforge-teaching-small-language-models-whole-life-cycle.md) | 2026 | metodo | 5 | #tema/agentes #tema/codigo #tema/swe #tema/dados-sinteticos #tema/testes #tema/modelos-pequenos |
| [Trial by Trace: Benchmarking AI Agent Harnesses for Reliability and Failure Attribution](../Papers/agentes/2610.32285-trial-by-trace-benchmarking-ai-agent-harnesses-for.md) | 2026 | benchmark | 4 | #tema/harness #tema/avaliacao #tema/benchmark #tema/agentes #tema/testes |
| [ExeCRE: Execution-Consistency Guided Reliability Estimation for Self-Correcting Code Generation](../Papers/raciocinio/2608.04439-execre-execution-consistency-guided-reliability-estimation.md) | 2026 | metodo | 1 | #tema/codigo #tema/autocorrecao #tema/verificacao #tema/testes #tema/estatistica #tema/reparo |
| [What Makes Good Data for Training Coding Agents? A Systematic Study on SWE-Gym](../Papers/codigo/2611.30207-what-makes-good-data-for-training-coding-agents-a.md) | 2026 | analise | 1 | #tema/avaliacao #tema/dados #tema/testes #tema/agentes #tema/contaminacao |
| [Beyond Execution: Auditing Experimental Fidelity in LLM-Driven Scientific Research](../Papers/matematica-e-ciencia/2608.26753-beyond-execution-auditing-experimental-fidelity-in-llm.md) | 2026 | metodo | 1 | #tema/agentes #tema/avaliacao #tema/reproducibilidade #tema/verificacao #tema/benchmark #tema/testes |
| [A Trust Ledger and an Execution Check for CPG-Based C-to-Lean 4 Autoformalization: Separating Declined from Silently Incorrect Translations](../Papers/matematica-e-ciencia/2609.38237-a-trust-ledger-and-an-execution-check-for-cpg-based-c-to.md) | 2026 | metodo | 1 | #tema/lean #tema/verificacao #tema/codigo #tema/reproducibilidade #tema/testes |
| [From Code to Correctness: Closing the Last Mile of Code Generation with Hierarchical Debugging](../Papers/codigo/2410.01215-from-code-to-correctness-closing-the-last-mile-of-code.md) | 2024 | metodo |  | #tema/codigo #tema/reparo #tema/agentes #tema/testes |
| [Evaluating Large Language Models Trained on Code](../Papers/codigo/2107.03374-evaluating-large-language-models-trained-on-code.md) | 2021 | modelo |  | #tema/codigo #tema/benchmark #tema/avaliacao #tema/testes |
| [FullStack Bench: Evaluating LLMs as Full Stack Coders](../Papers/codigo/2412.00535-fullstack-bench-evaluating-llms-as-full-stack-coders.md) | 2024 | benchmark |  | #tema/benchmark #tema/avaliacao #tema/codigo #tema/multilingue #tema/testes |
| [Training Thermodynamic Language Models for Code by Semantic Mutational Learning](../Papers/codigo/2612.29391-training-thermodynamic-language-models-for-code-by-semantic.md) | 2026 | metodo | 0 | #tema/verificacao #tema/codigo #tema/testes #tema/recompensa |
| [BioCoder: A Benchmark for Bioinformatics Code Generation with Large Language Models](../Papers/codigo/2308.16458-biocoder-a-benchmark-for-bioinformatics-code-generation.md) | 2023 | benchmark |  | #tema/benchmark #tema/avaliacao #tema/biologia #tema/codigo #tema/testes |
| [Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation](../Papers/codigo/2305.01210-is-your-code-generated-by-chatgpt-really-correct-rigorous.md) | 2023 | benchmark |  | #tema/avaliacao #tema/benchmark #tema/testes #tema/codigo |
| [Program Synthesis with Large Language Models](../Papers/codigo/2108.07732-program-synthesis-with-large-language-models.md) | 2021 | benchmark |  | #tema/benchmark #tema/avaliacao #tema/codigo #tema/testes |
| [Measuring Coding Challenge Competence With APPS](../Papers/codigo/2105.09938-measuring-coding-challenge-competence-with-apps.md) | 2021 | benchmark |  | #tema/benchmark #tema/avaliacao #tema/codigo #tema/testes |
| [GitChameleon: Unmasking the Version-Switching Capabilities of Code Generation Models](../Papers/codigo/2411.05830-gitchameleon-unmasking-the-version-switching-capabilities.md) | 2024 | benchmark |  | #tema/benchmark #tema/avaliacao #tema/codigo #tema/testes |
| [Spec2Repo: Benchmarking Coding Agents on Software Generation from Behavioral Specifications](../Papers/codigo/2612.13254-spec2repo-benchmarking-coding-agents-on-software-generation.md) | 2026 | benchmark | 0 | #tema/benchmark #tema/codigo #tema/agentes #tema/testes |
| [TMin: Efficiently Post-Training Terminal Agents Enables Studying Reward Hacking with Academic Compute](../Papers/codigo/2612.04874-tmin-efficiently-post-training-terminal-agents-enables.md) | 2026 | sistema | 0 | #tema/rl #tema/recompensa #tema/agentes #tema/testes #tema/custo #tema/pesos-abertos |
| [Longtail-SWE: High-Quality SWE Tasks for Underrepresented Languages](../Papers/avaliacao/2611.10304-longtail-swe-high-quality-swe-tasks-for-underrepresented.md) | 2026 | benchmark | 0 | #tema/swe #tema/codigo #tema/benchmark #tema/avaliacao #tema/testes #tema/agentes |

## Recursos, repositórios e datasets (16)

- [confident-ai/deepeval](https://github.com/confident-ai/deepeval): Framework em Python para avaliar modelos de linguagem, com métricas de avaliação conforme os tópicos do repositório. Licença Apache-2.0.
- [BoundaryML/baml](https://github.com/BoundaryML/baml): Linguagem de programação para agentes, com foco em dados estruturados e guardrails, implementada em Rust.
- [Exorust/TorchLeet](https://github.com/Exorust/TorchLeet): Conjunto de 65 problemas de entrevista de ML e IA em notebooks Jupyter, inspirado no LeetCode e focado em PyTorch, com auto-grader e tutor de IA via MCP.
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills): Conjunto de skills de engenharia em JavaScript para agentes de código, com licença MIT. A descrição cita compatibilidade com Antigravity, Claude Code, Codex e Cursor.
- [openai/evals](https://github.com/openai/evals): Framework em Python para avaliar LLMs e sistemas baseados em LLM, junto com um registro open-source de benchmarks.
- [rudrankriyam/Foundation-Models-Framework-Lab](https://github.com/rudrankriyam/Foundation-Models-Framework-Lab): Laboratório prático em Swift e MIT para criar, testar e avaliar apps com o Foundation Models framework da Apple, em iOS e macOS.
- [openai/openai_humaneval](https://huggingface.co/datasets/openai/openai_humaneval): Dataset da OpenAI com 164 problemas de programação em Python, cada um com assinatura de função, docstring, corpo e vários testes unitários. Os problemas foram escritos à mão para garantir que não estivessem no conjunto de treino de modelos de geração de código.
- [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo): Ferramenta em TypeScript para testar prompts, agentes e sistemas RAG, comparar modelos como GPT, Claude, Gemini e DeepSeek e fazer red teaming e varredura de vulnerabilidades. Integra linha de comando e CI/CD, e a descrição diz que é usada por OpenAI e Anthropic.
- [openhackai/OpenHack](https://github.com/openhackai/OpenHack): Harness open source de pentest que usa agentes e LLMs em segurança ofensiva, com SAST. Em TypeScript, licença AGPL-3.0.
- [harbor-framework/terminal-bench-1](https://github.com/harbor-framework/terminal-bench-1): Benchmark em Python para medir LLMs em tarefas complexas executadas no terminal, em ambientes reais. Serve para comparar agentes que usam o shell como ferramenta.
- [akto-api-security/akto](https://github.com/akto-api-security/akto): Plataforma de segurança em Java para proteger agentes de IA, servidores MCP, LLMs e aplicações de IA generativa. Inclui guardrails, testes de segurança, red teaming e cobertura das listas OWASP para LLM, agentes e MCP.
- [garrytan/gstack](https://github.com/garrytan/gstack): Ferramenta em TypeScript para confiar em código escrito por agentes: faz revisão, QA, bloqueia comandos destrutivos e gera PRs que carregam as próprias evidências. Feita para o Claude Code e outros agentes de código. Licença MIT.
- [princeton-nlp/SWE-bench_Verified](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified): Subconjunto de 500 amostras do conjunto de teste do SWE-bench, validadas por humanos. Reúne 500 pares de issue e pull request de repositórios Python populares, e a avaliação é feita por testes unitários que usam o comportamento pós-PR como solução de referência.
- [Jwuthri/Tracely-ai](https://github.com/Jwuthri/Tracely-ai): CI/CD nativo de traces para agentes de IA: falhas em produção viram testes de regressão que bloqueiam o PR. O autor descreve detecção automática, agrupamento, congelamento em casos herméticos e replay em CI a custo zero.
- [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss): Biblioteca open-source em Python para avaliar e testar agentes LLM, incluindo red teaming, segurança, justiça e validação de modelos. Licença Apache-2.0.
- [HumanEval](https://github.com/openai/human-eval): Repositório oficial do HumanEval, conjunto de problemas de programação com testes unitários usado para avaliar modelos de código.

## Posts (2)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [Pedir mudança mínima ao agente de código reduz o patch em 40%](../Posts/X/2026-12-14-pedir-mudanca-minima-ao-agente-de-codigo-reduz-o.md) | @rohanpaul_ai | X | 2026-12-14 |
| [Pergunta: em qual etapa você nunca deixaria um agente de código agir sozinho](../Posts/Threads/2026-12-10-pergunta-em-qual-etapa-voce-nunca-deixaria-um.md) | @param.harrison | Threads | 2026-12-10 |
