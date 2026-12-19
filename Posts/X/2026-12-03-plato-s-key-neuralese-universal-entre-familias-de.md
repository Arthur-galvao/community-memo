---
titulo: "Plato's Key: neuralese universal entre famílias de LLMs (~5000× bandwidth)"
autor: "@ayanicband"
rede: X
data: 2026-12-03
area: interpretabilidade
url: https://x.com/ayanicband/status/2128592941367357859
veredito: hype
tags: [post, rede/x, area/interpretabilidade, veredito/hype, relevancia/media]
---
# Plato's Key: neuralese universal entre famílias de LLMs (~5000× bandwidth)

**@ayanicband** · 2026-12-03 · [post original](https://x.com/ayanicband/status/2128592941367357859) · ❤ 656 · 🔖 579

## Resumo
Segundo o autor, o Plato's Key permite comunicação entre LLMs de famílias diferentes por vetores latentes em vez de texto, com cerca de 5,000× mais banda que o inglês e até 25× mais velocidade. Ele treina um tradutor entre SmolLM2 e Qwen2.5 e usa rotações de Procrustes por camada para incluir modelos como TinyLlama e OLMo-2 reusando o mesmo tradutor. No MBPP misturado, a versão neuralese ficou em 93.4% contra 94.2% em inglês, mas caiu para 46.5% contra 85.5% no HotpotQA e 5% contra 28% na geração de código, além de enviar ~1.8 MB por documento contra ~358 bytes de texto.

## Avaliação
- **Veredito:** hype — Números/claims extraordinários sem fonte primária verificável no post; tratar como hype até reproduzir.
- **Relevância:** média

## Texto original
> ok one more application of Plato's Key: Universal Neuralese
>
> tldr: a universal language that LLMs from different families can speak to each other in, with ~5,000x higher bandwidth than English and up to 25x faster, using latent internal vectors instead of words
>
> for agent swarms this matters a lot. right now, when AI agents collaborate, each worker spends seconds writing out an English summary word by word just for a coordinator model to re-read it. skipping English lets workers read in parallel and hand off what they found in a single forward pass
>
> we train one small translator that turns SmolLM2's internal states into 64 KV-cache vectors and writes them straight into every layer of Qwen2.5's memory (with RoPE alignment). that shared KV space is the "universal neuralese"
>
> to make it universal across model families, Plato's Key lets you add completely different models (TinyLlama, OLMo-2) without training a new translator. you fit one closed-form Procrustes rotation per layer on unlabeled text to line up the new model's internal space with SmolLM2's, and reuse the exact same frozen translator
>
> we tested a mixed 4-family agent swarm (SmolLM2, TinyLlama, OLMo-2 reporting to Qwen2.5) on MBPP, where 8 workers each read a Python file and Qwen has to pick the file that matches the task without ever seeing the code. in the English version, workers write summaries word by word (~4,060 ms). in the neuralese version, each worker sends 64 vectors straight into Qwen's memory (~163 ms, up to 25x faster)
>
> using pure Procrustes rotations, the mixed 4-family swarm gets 93.4% vs 94.2% in English (59.5% vs 69.7% when all function and variable names are stripped out)
>
> the gist comes through, but exact details like proper nouns and edge cases blur. on HotpotQA Wikipedia retrieval, the neuralese swarm gets 46.5% accuracy vs 85.5% for the english one. and on generating code from
> a packet it's 5% vs 28%. it also sends ~1.8 MB per doc vs ~358 bytes of text, so it makes more sense inside a GPU cluster than over a slow network.

---
Mapa: [Interpretabilidade](../../Mapas/interpretabilidade.md) · [Início](../../README.md)
