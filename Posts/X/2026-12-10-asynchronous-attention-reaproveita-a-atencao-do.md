---
titulo: "Asynchronous Attention reaproveita a atenção do token anterior para acelerar MoE"
autor: "@SohirMaskey"
rede: X
data: 2026-12-10
area: arquiteturas
url: https://x.com/SohirMaskey/status/2130971478275604605
tags: [post, rede/x, area/arquiteturas, tema/atencao, tema/moe, tema/esparsidade, tema/cpu, tema/contexto-longo]
---
# Asynchronous Attention reaproveita a atenção do token anterior para acelerar MoE

**@SohirMaskey** · X · 2026-12-10 · [post original](https://x.com/SohirMaskey/status/2130971478275604605)

## Resumo
O autor propõe o Asynchronous Attention, que usa as saídas de atenção do token anterior para calcular camadas MoE sem esperar a atenção. O post diz que a ideia combina com atenção esparsa, permite levar a atenção para a CPU e viabiliza comprimento de decodificação de 10M.

## Trecho original
> We introduce Asynchronous Attention.
>
> simple idea: use attention outputs from the previous token!
>
> → Compute MoE layers without waiting for attention.
> → Combine with sparse attention and even offload attention to the CPU.
> → 10M decode length no problem anymore.
>
> 🧵(1/x) https://t.co/qxkb0Yle1g

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
