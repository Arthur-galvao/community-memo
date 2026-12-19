---
titulo: "Hipótese do bilhete premiado: 90% dos pesos podem sair"
autor: "@neuron.machinelearning"
rede: Instagram
data: 2026-11-07
area: quantizacao-e-compressao
url: https://www.instagram.com/p/DfbtXMLCI-y/
tags: [post, rede/instagram, area/quantizacao-e-compressao]
---
# Hipótese do bilhete premiado: 90% dos pesos podem sair

**@neuron.machinelearning** · Instagram · 2026-11-07 · [post original](https://www.instagram.com/p/DfbtXMLCI-y/)

## Resumo
O post cita a Lottery Ticket Hypothesis (Frankle e Carbin, melhor artigo da ICLR 2019): toda rede grande esconde uma sub-rede pequena, o "bilhete vencedor", que treina tão bem quanto a original. O autor diz ter testado em 1.797 dígitos escritos à mão: com 8% dos pesos restaram 97,2% de acurácia (rede completa: 97,4%); com 28%, 97,8%, um pouco acima da completa; com 1,6%, 92,2%, enquanto a mesma estrutura com pesos iniciais aleatórios cai a 81,4%. A ressalva é que o bilhete só funciona com os pesos iniciais originais. O método é treinar, podar os 35% menores pesos, voltar ao início e repetir. O código completo é prometido a quem comentar "TICKET".

> **Atenção:** o post pede um comentário ou follow para liberar o material; aqui está só o que a legenda mostra.

## Texto original
> MIT researchers found you can delete 90% of a neural network and keep its accuracy. We tested it ourselves.
>
> The Lottery Ticket Hypothesis (Frankle & Carbin, ICLR 2019 best paper): every big network hides a small “winning ticket” subnetwork that trains just as well on its own.
>
> Our run on 1,797 handwritten digits:
> → 8% of the weights left: 97.2% accuracy (full network: 97.4%)
> → 28% left: 97.8%, slightly better than the full network
> → 1.6% left: 92.2%, while the same structure with random starting weights drops to 81.4%
>
> The catch: the ticket only works with its original starting weights. Re-initialize it and the advantage is gone.
>
> The method is simple. Train, prune the smallest 35%, rewind to the start, repeat.
>
> Swipe through for the algorithm, the code and where it stops working.
>
> Comment “TICKET” and I’ll send you the full code plus every result.
>
> #machinelearning #deeplearning #pytorch #neuralnetworks #datascience

---
Mapa: [Quantização, poda e destilação](../../Mapas/quantizacao-e-compressao.md) · [Início](../../README.md)
