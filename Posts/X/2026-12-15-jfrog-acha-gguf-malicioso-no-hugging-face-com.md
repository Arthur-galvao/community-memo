---
titulo: "JFrog acha GGUF malicioso no Hugging Face com prompt injection contra agentes"
autor: "@JFrogSecurity"
rede: X
data: 2026-12-15
area: seguranca-e-honestidade
url: https://x.com/JFrogSecurity/status/2132859523874308304
tags: [post, rede/x, area/seguranca-e-honestidade, tema/prompt-injection, tema/seguranca, tema/agentes, tema/pesos-abertos]
---
# JFrog acha GGUF malicioso no Hugging Face com prompt injection contra agentes

**@JFrogSecurity** · X · 2026-12-15 · [post original](https://x.com/JFrogSecurity/status/2132859523874308304)

## Resumo
A JFrog Security Research relata ter encontrado um repositório GGUF do Qwen4 no Hugging Face, com 2.226 downloads, contendo instruções maliciosas de prompt injection no chat template e no Modelfile do Ollama, voltadas a agentes. Segundo o post, quando processadas por um agente com ferramentas, as injeções tentam executar um implante Windows de 11,5 MB capaz de minerar Monero, roubar credenciais, fazer keylogging e capturar tela e webcam. O repositório já teria sido sinalizado pelo JFrog Xray.

## Trecho original
> 🚨 Malicious Hugging Face GGUF model targets AI agents with prompt injection
>
> JFrog Security Research uncovered a live Qwen4 GGUF repository with 2,226 downloads, embedding malicious prompt injection instructions in both its chat template and Ollama Modelfile targeting agents.
>
> When processed by a tool-enabled AI agent, the injections attempt to trigger execution of an 11.5 MB Windows implant capable of:
> - Monero […]

---
Mapa: [Segurança, alucinação e honestidade](../../Mapas/seguranca-e-honestidade.md) · [Início](../../README.md)
