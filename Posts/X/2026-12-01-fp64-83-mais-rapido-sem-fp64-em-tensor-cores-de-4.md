---
titulo: "FP64 83× mais rápido sem FP64 em Tensor Cores de 4 bits (ETH)"
autor: "@thesupermannx"
rede: X
data: 2026-12-01
area: inferencia
url: https://x.com/thesupermannx/status/2127768392946045424
veredito: não verificado
tags: [post, rede/x, area/inferencia, tema/latencia, veredito/nao-verificado, relevancia/media]
---
# FP64 83× mais rápido sem FP64 em Tensor Cores de 4 bits (ETH)

**@thesupermannx** · 2026-12-01 · [post original](https://x.com/thesupermannx/status/2127768392946045424) · ❤ 2275 · 🔖 1594

## Resumo
Segundo o post, pesquisadores da ETH Zurich, incluindo Torsten Hoefler, criaram um framework de otimização para o "Ozaki Scheme II", que emula multiplicação matricial exata em 64 bits usando operações de baixa precisão em Tensor Cores de IA. Em GPUs Blackwell, a emulação de FP64 em FP4 de 4 bits na B300 rodou até 83× mais rápido que o FP64 nativo, e o esquema FP8 reduziu as multiplicações necessárias de 42 para 30. Segundo o post, os autores provaram que seus esquemas de 59 multiplicações em FP4 e 16 em INT8 atingem o piso teórico, recombinando os restos pelo Teorema Chinês do Resto.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** média

## Texto original
> Researchers made FP64 math 83x faster.. without using FP64.
>
> ETH Zurich proved you can run 64-bit scientific math on 4-bit AI Tensor Cores, and make it 83× faster than native hardware.
>
> There is a quiet crisis happening inside modern GPUs.
>
> To chase AI workloads, chipmakers like NVIDIA and AMD are gutting traditional FP64 (double-precision) silicon.
>
> On NVIDIA's Blackwell B300, both FP64 and INT8 throughput got cut back. On the upcoming Rubin architecture, NVIDIA isn't even quoting native FP64 matrix rates, only emulated ones.
>
> Scientists and HPC engineers need 64-bit precision. Modern AI hardware only gives them FP8, FP6, and FP4.
>
> So researchers at ETH Zurich (including Torsten Hoefler) solved the hardware bottleneck with pure math.
>
> They built a unified optimization framework for "Ozaki Scheme II"—a technique that emulates exact 64-bit matrix multiplication using swarms of ultra-fast, low-precision AI operations.
>
> Previously, engineers had to hand-craft these emulation schemes one format at a time.
>
> ETH Zurich turned the entire problem into a combinatorial optimization search that automatically finds the fewest possible low-precision matrix multiplies for any format—INT8, FP8, FP6, or FP4.
>
> Then they ran their custom kernels on three NVIDIA Blackwell GPUs (B200, B300, and RTX PRO 6000).
>
> The results are wild:
>
> • On the B300, emulating FP64 on 4-bit FP4 Tensor Cores ran up to 83× faster than native FP64
> • Across all three Blackwell GPUs, every emulated format (INT8, FP8, and FP4) beat native FP64
> • Their FP8 scheme cut the required matrix multiplies from the previous best of 42 down to 30
> • They produced the first-ever Ozaki II schemes for FP6
> • They mathematically proved their 59-multiply FP4 scheme (and 16-multiply INT8 scheme) hits the theoretical floor, you cannot do it in fewer steps within that moduli range
>
> How do you get exact 64-bit precision out of a 4-bit format that only holds 15 distinct numbers?
>
> Ancient number theory.
>
> They scale the 64-bit matrices into integers, break them into remainders across carefully chosen moduli, and fire dozens of tiny matrix multiplies through the GPU's AI Tensor Cores.
>
> At the end, the Chinese Remainder Theorem stitches those low-precision remainders back into the exact 64-bit answer.
>
> It takes 59 separate 4-bit operations to replace a single 64-bit one.
>
> Yet because AI Tensor Cores are so absurdly fast compared to starved FP64 units, doing 59× the work still finishes up to 83× faster.

---
Mapa: [Inferência e serving](../../Mapas/inferencia.md) · [Início](../../README.md)
