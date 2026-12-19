---
titulo: "Meta Muse: defesas contra prompt injection no nível do sistema operacional"
autor: "@DeepLearningAI"
rede: X
data: 2026-09-21
area: seguranca-e-honestidade
url: https://x.com/DeepLearningAI/status/2102070383398502862
tags: [post, rede/x, area/seguranca-e-honestidade, tema/agentes, tema/seguranca, tema/prompt-injection, tema/harness]
---
# Meta Muse: defesas contra prompt injection no nível do sistema operacional

**@DeepLearningAI** · X · 2026-09-21 · [post original](https://x.com/DeepLearningAI/status/2102070383398502862)

## Resumo
A DeepLearning.AI argumenta que defesas contra prompt injection não devem depender só do treino do modelo. No agente Muse, da Meta, assume-se que o modelo vai ser enganado e a segurança fica no nível do sistema operacional: o modelo nunca vê credenciais reais, as ferramentas rodam em containers Linux isolados e um gatekeeper independente verifica as chamadas de saída. O post remete a uma análise completa.

## Trecho original
> Prompt injection defenses shouldn't rely solely on a model’s own training.
>
> Meta's Muse agent assumes the model will be tricked; instead, it builds security at the OS level.
>
> 🔑 Model never handles real credentials
> 🛡️ Tools run in isolated Linux containers
> 🛑 Independent gatekeeper verifies outbound calls
>
> Read the full analysis:  https://t.co/OVQk5qw6VE
>
> #DeepLearningAI #AIAgents #AISecurity

---
Mapa: [Segurança, alucinação e honestidade](../../Mapas/seguranca-e-honestidade.md) · [Início](../../README.md)
