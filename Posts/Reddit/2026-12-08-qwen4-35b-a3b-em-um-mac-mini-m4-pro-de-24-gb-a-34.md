---
titulo: "Qwen4-35B-A3B em um Mac Mini M4 Pro de 24 GB, a 34-44 tok/s"
autor: "u/Anick_16"
rede: Reddit
data: 2026-12-08
area: modelos-pequenos-e-local
url: https://www.reddit.com/r/ollama/comments/1yfow5g/finally_got_qwen435ba3b_running_smoothly_on_my/
tags: [post, rede/reddit, area/modelos-pequenos-e-local, tema/quantizacao, tema/on-device, tema/moe, tema/modelos-pequenos]
---
# Qwen4-35B-A3B em um Mac Mini M4 Pro de 24 GB, a 34-44 tok/s

**u/Anick_16** · Reddit r/ollama · 2026-12-08 · [post original](https://www.reddit.com/r/ollama/comments/1yfow5g/finally_got_qwen435ba3b_running_smoothly_on_my/)

## Resumo
O autor conta como fez o Qwen4-35B-A3B rodar com o Continue no VS Code em um Mac Mini M4 Pro de 24 GB, chegando a 34-44 tok/s sem swap. Ele relata problemas com o quant IQ1_M preso em loops de sintaxe, com o thinking padrão lento e com um erro de Jinja no provider do Ollama. A solução incluiu elevar o limite de memória com iogpu.wired_limit_mb=21504, usar o GGUF IQ2_XS da Bartowski com temperatura 1.0 e presença 1.5, e apontar o Continue para o endpoint do Ollama como provider openai.

## Trecho original
> Finally got Qwen4-35B-A3B running smoothly on my 24GB Mac Mini M4 Pro (34-44 tok/s, zero swap)
>
> Spent the evening getting Qwen4-35B-A3B working properly with Continue in VS Code on my 24GB Mac Mini M4 Pro, and I'm really happy with how fast it runs locally.
>
> I hit a few annoying issues at first. IQ1_M kept getting stuck in syntax loops, default high thinking took forever on basic prompts, and Continue's built-in Ollama provider kept throwing a Jinja error about role: "thinking". Once I sorted those out, it […]

---
Mapa: [Modelos pequenos e LLM local](../../Mapas/modelos-pequenos-e-local.md) · [Início](../../README.md)
