---
titulo: "Laya: modelo aberto de 421M treinado com RLCD para a arquitetura Jev"
autor: "u/Nandakishor_ml"
rede: Reddit
data: 2026-09-18
area: arquiteturas
url: https://www.reddit.com/r/reinforcementlearning/comments/1wjifhe/made_the_horizontal_opensource_model_for_jev_with/
tags: [post, rede/reddit, area/arquiteturas, tema/rl, tema/modelos-pequenos, tema/pesos-abertos, tema/dados]
---
# Laya: modelo aberto de 421M treinado com RLCD para a arquitetura Jev

**u/Nandakishor_ml** · Reddit r/reinforcementlearning · 2026-09-18 · [post original](https://www.reddit.com/r/reinforcementlearning/comments/1wjifhe/made_the_horizontal_opensource_model_for_jev_with/)

## Resumo
O autor diz ter treinado o Laya, modelo de decisão não autorregressivo de 421M parâmetros que combina um encoder ModernBERT-large bidirecional com uma cabeça Transformer para resolver esquemas tipados em uma única passada de cerca de 35 ms. Segundo ele, o treino usou um corpus de mais de 25 mil exemplos anotados por humanos e rodou em uma única RTX 6000 Pro de 96 GB. Ele descreve o RLCD aplicado como uma abordagem de reinforcement learning por policy gradient e disponibiliza espaço no HF, benchmark, modelo e repositório.

## Trecho original
> Made the horizontal open-source model for Jev with RLCD, and it surpasses all the Jev benchmarks. HF space, benchmark, model, repo
>
> Thanks for the exceptional support (https://www.reddit.com/r/reinforcementlearning/comments/1wihdun/i_literally_build_the_jev_architecture_one_year/) and for the dozens of requests to make a generic model, run benchmarks, and create an HF space so anyone can test it. So here you go, guys. I trained an improved model on a large data corpus, its now called Laya. It is trained on a single RTX 6000 Pro (96 GB VRAM); the […]

---
Mapa: [Arquiteturas e atenção](../../Mapas/arquiteturas.md) · [Início](../../README.md)
