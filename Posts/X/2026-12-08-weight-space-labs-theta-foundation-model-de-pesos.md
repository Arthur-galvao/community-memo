---
titulo: "Weight Space Labs — Theta: Foundation Model de Pesos de Redes Neurais"
autor: "@WeightSpaceLabs"
rede: X
data: 2026-12-08
area: modelos-pequenos-e-local
url: https://x.com/WeightSpaceLabs/status/2130286280332505465
veredito: credível com ressalvas
tags: [post, rede/x, area/modelos-pequenos-e-local, tema/on-device, tema/quantizacao, veredito/credivel-com-ressalvas, relevancia/alta]
---
# Weight Space Labs — Theta: Foundation Model de Pesos de Redes Neurais

**@WeightSpaceLabs** (Boris Knyazev, Urban Lutz, Damian Falk, David Jin, Damian Borth et al. — Weight Space Labs / Univ. of St. Gallen) · 2026-12-08 · [post no X](https://x.com/WeightSpaceLabs/status/2130286280332505465) · [blog técnico](https://weightspacelabs.ai/theta/)

## Resumo técnico
- **O que é:** Família de autoencoders variacionais (cVAE) Transformer pré-treinados diretamente sobre **pesos de redes neurais** como modalidade de dados: **Theta-200M, Theta-1B e Theta-3B** (pesos abertos no Hugging Face + código no GitHub).
- **Dados:** 50.000 modelos curados de 3,2M+ do Hugging Face (934k com `safetensors` + metadata) → **~170B tokens de pesos** (cada token = 256 pesos linha-a-linha por neurônio; janela de 2.048 tokens = 524k pesos). Domínios: texto (24.653), visão (19.308), áudio (4.043), multimodal (245), outros; mediana 282M params (até ~3B).
- **Arquitetura:** Encoder/decoder simétrico sobre janelas de 2.048 tokens; bottleneck **2×** (256 → 128-d Gaussiano com KL); **LAPE** (Language-Augmented Positional Embedding: embed do nome e shape do tensor concatenado à posição `[row, col]`) + condicionamento por texto via AdaLN (drop 10%).
- **Treino:** 80k steps em 1 nó `8×H100`, optimizer Muon (`lr=2e-3`) + AdamW, `batch=1024` janelas (`2.1M` tokens/step), 3B em FP8 (~1 passagem sobre 170B tokens).

## Resultados reportados (e limites reais)
- **Embedding / Atlas (50k modelos, Theta-1B):** 94% dos vizinhos mais próximos caem no mesmo domínio usando apenas a média dos latentes 128-d (sem labels).
- **Reconstrução 2× + Refinamento latente:**
  - ResNet-50 ImageNet (original `76.3%`): `60.4%` direto → `67.4%` após 10 passos de Adam nos latentes (decoder congelado, sem dados de treino; BatchNorm re-estimado em 512 imagens sem label).
  - R² mediano de reconstrução nos 50k modelos com Theta-3B: `0.87` (visão `0.91`, texto/áudio `0.86`; 682 modelos < 0).
  - **Limite em LM:** Em um mini GPT-2 de **7.75M params** (LM1B, loss original `4.75`), a reconstrução fica em `6.5–7.7` e após 10 passos de refinamento cai para `5.8–6.3` — **ainda longe de lossless** e ainda não validado para reconstrução/otimização em LLMs ≥1B.
- **Otimização no espaço latente:**
  - CNN pequena de **14.666 pesos** (CIFAR-10, alvo 66%): `2.8×` menos **passos** que Adam (`2.822` vs `7.934` steps; `5.804` contra Adam tunado) usando Theta-200M congelado + *shell constraint* (`√128 ≈ 11.3`).
  - **Custo real por passo (crítico):** cada passo latente custa **4–6×** um passo de Adam no Theta-200M, **10–15×** no 1B e **~40×** no 3B — ou seja, em **wall-clock / FLOPs totais (`~2e14` vs `~2e13`) ainda é mais lento/caro que Adam direto** nos pesos.
- **Suavidade com KL:** perturbação com ruído Gaussiano no ResNet-18 degrada muito mais devagar com KL (`a=0.2`: `46.8%` vs `29.2%` sem KL).

## Avaliação crítica
- **Veredito:** `credível com ressalvas` — Trabalho sério, honesto nos números (inclusive admite custo 4–40× por passo e perda em LM), primeiro pré-treino dessa escala sobre pesos. Mas ainda está no estágio "GPT-1 do espaço de pesos": excelente para **embeddings/fingerprinting/busca de linhagem**, ainda imaturo para substituir Adam/LoRA em LLMs 1.7B–4B.
- **Relevância:** alta

---
Mapa: [Modelos pequenos e LLM local](../../Mapas/modelos-pequenos-e-local.md) · [Início](../../README.md)
