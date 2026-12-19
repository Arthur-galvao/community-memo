---
tags: [tema/reparo]
---
# Reparo de bugs (bug fixing)

Reparo de bugs é o processo de encontrar a causa de uma falha e alterar o sistema para eliminá-la. Com LLMs, isso envolve ler mensagens de erro, navegar pelo código, propor uma correção e confirmar o resultado com testes. A correção superficial apaga o sintoma, mas pode voltar; a mudança estrutural é mais cara e arriscada, porém costuma evitar a recorrência.

**Temas vizinhos:** [Código (code generation)](codigo.md), [Agentes (agents)](agentes.md), [Engenharia de software (SWE)](swe.md), [Testes (testing)](testes.md), [Verificação (verification)](verificacao.md), [Autocorreção (self-correction)](autocorrecao.md)

[Início](../README.md)

## Papers (13)

| Paper | Ano | Tipo | Citações | Temas |
|---|---|---|---|---|
| [Debug like a Human: A Large Language Model Debugger via Verifying Runtime Execution Step-by-step](../Papers/codigo/2402.16906-debug-like-a-human-a-large-language-model-debugger-via.md) | 2024 | metodo | 242 | #tema/codigo #tema/reparo #tema/autocorrecao #tema/verificacao |
| [Copiloting the Copilots: Fusing Large Language Models with Completion Engines for Automated Program Repair](../Papers/codigo/2309.00608-copiloting-the-copilots-fusing-large-language-models-with.md) | 2023 | metodo | 197 | #tema/codigo #tema/reparo #tema/testes |
| [SpecRover: Code Intent Extraction via LLMs](../Papers/codigo/2408.02232-specrover-code-intent-extraction-via-llms.md) | 2024 | sistema | 164 | #tema/agentes #tema/codigo #tema/swe #tema/reparo #tema/custo |
| [RepairLLaMA: Efficient Representations and Fine-Tuned Adapters for Program Repair](../Papers/ajuste-fino-e-fusao/2312.15698-repairllama-efficient-representations-and-fine-tuned.md) | 2023 | metodo | 140 | #tema/peft #tema/codigo #tema/reparo #tema/lora |
| [CodeMonkeys: Scaling Test-Time Compute for Software Engineering](../Papers/raciocinio/2501.14723-codemonkeys-scaling-test-time-compute-for-software.md) | 2025 | sistema | 73 | #tema/agentes #tema/codigo #tema/swe #tema/orcamento-de-raciocinio #tema/testes #tema/reparo |
| [Harness-R1: Learning to Edit Executable Runtime Harnesses from Agent Failure Trajectories](../Papers/agentes/2608.02276-harness-r1-learning-to-edit-executable-runtime-harnesses.md) | 2026 | metodo | 35 | #tema/harness #tema/rl #tema/agentes #tema/reparo #tema/grpo |
| [Scaling Test-Time Compute for Agentic Coding](../Papers/raciocinio/2604.16529-scaling-test-time-compute-for-agentic-coding.md) | 2026 | metodo | 23 | #tema/agentes #tema/codigo #tema/swe #tema/orcamento-de-raciocinio #tema/verificacao #tema/reparo |
| [SWE-Doctor: Guiding Software Engineering Agents with Runtime Diagnosis from Multi-Faceted Bug Reproduction Tests](../Papers/codigo/2607.00990-swe-doctor-guiding-software-engineering-agents-with-runtime.md) | 2026 | metodo | 12 | #tema/agentes #tema/swe #tema/reparo #tema/testes #tema/verificacao |
| [SHERLOC: Structured Diagnostic Localization for Code Repair Agents](../Papers/codigo/2606.24820-sherloc-structured-diagnostic-localization-for-code-repair.md) | 2026 | metodo | 8 | #tema/agentes #tema/reparo #tema/swe #tema/ferramentas #tema/custo |
| [ExeCRE: Execution-Consistency Guided Reliability Estimation for Self-Correcting Code Generation](../Papers/raciocinio/2608.04439-execre-execution-consistency-guided-reliability-estimation.md) | 2026 | metodo | 1 | #tema/codigo #tema/autocorrecao #tema/verificacao #tema/testes #tema/estatistica #tema/reparo |
| [From Code to Correctness: Closing the Last Mile of Code Generation with Hierarchical Debugging](../Papers/codigo/2410.01215-from-code-to-correctness-closing-the-last-mile-of-code.md) | 2024 | metodo |  | #tema/codigo #tema/reparo #tema/agentes #tema/testes |
| [Same Issues, Different Fixes: Code Quality in LLM-Generated and Human-Written Patches](../Papers/codigo/2612.23351-same-issues-different-fixes-code-quality-in-llm-generated.md) | 2026 | analise | 0 | #tema/avaliacao #tema/codigo #tema/swe #tema/reparo #tema/estatistica |
| [Is Self-Repair a Silver Bullet for Code Generation?](../Papers/codigo/2306.09896-is-self-repair-a-silver-bullet-for-code-generation.md) | 2023 | analise |  | #tema/codigo #tema/reparo #tema/autocorrecao #tema/avaliacao |

## Recursos, repositórios e datasets (2)

- [SWE-agent (GitHub)](https://github.com/SWE-agent/SWE-agent): Repositório do SWE-agent, que permite a um LLM usar ferramentas para resolver issues do GitHub de forma autônoma. O README recomenda migrar para o mini-swe-agent, versão em cerca de 100 linhas de Python que o projeto reporta ter alcançado 65% no SWE-bench Verified.
- [NVIDIA/AutoFA (repositório)](https://github.com/NVIDIA/AutoFA): Repositório da NVIDIA para o AutoFA, research preview de análise automatizada de falhas para modelos e harnesses de agentes. Segundo a descrição e o README, ele diagnostica modos de falha conhecidos e revela falhas emergentes em traces de agentes, construindo um banco de conhecimento reutilizável de verificações. O projeto roda com Claude Code ou Codex e traz licença Apache 2.0 para código e CC BY 4.0 para conteúdo.

## Posts (2)

| Post | Autor | Rede | Data |
|---|---|---|---|
| [Skills populares de agentes de código pioraram o desempenho em teste](../Posts/X/2026-12-17-skills-populares-de-agentes-de-codigo-pioraram-o.md) | @FeiziSoheil | X | 2026-12-17 |
| [NVIDIA abre AutoFA para diagnosticar falhas em traces de agentes](../Posts/X/2026-12-16-nvidia-abre-autofa-para-diagnosticar-falhas-em.md) | @NVIDIAAI | X | 2026-12-16 |
