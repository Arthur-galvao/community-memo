---
titulo: "Cache do Neon cai após 30 s"
autor: "@bebuu_ai"
rede: X
data: 2026-11-19
area: codigo
url: https://x.com/bebuu_ai/status/2123414001912861014
veredito: verificado parcial
tags: [post, rede/x, area/codigo, tema/codigo, veredito/verificado-parcial, relevancia/alta]
---
# Cache do Neon cai após 30 s

**@bebuu_ai** · 2026-11-19 · [post original](https://x.com/bebuu_ai/status/2123414001912861014) · ❤ 487 · 🔖 95

## Resumo
Post de bebuu_ai com telemetria de 2.031 chamadas em 195 sessões: o cache de prompt do Gemini 4 Neon cai de ~85% com intervalo < 15 s para 33,6% com > 30 s e 9% com 1–2 min, enquanto o Hydrogen mantém ~90,9%. Também aponta que o CLI v1.5.11/12 envia o mesmo sessionId vazio em sessões diferentes. Dados do próprio autor, sem repo.

## Avaliação
- **Veredito:** verificado parcial — A queda para 33,6%/9% entre 30 s e 2 min não se reproduziu; o `sessionID` fixo se confirmou.
- **Relevância:** alta
- **Próximo passo:** Não trocar o Neon por pausas de até 2 min. O ponto a olhar é o handoff entre orquestrador e worker, onde o cache realmente zera.

## Verificação empírica (2026-11-26)
- **30 s–2 min: refutado.** `gemini-4-neon` segurou 86–95% de cache-hit até 2 min; só zerou em > 5 min. O 33,6% / 9% do post não se reproduziu.
- **Causa real dos wipes 0%:** o handoff `Orchestrator-Neon ↔ flash-worker`, com 54–64% de wipes — não o intervalo entre turnos.
- **`sessionID` fixo: confirmado.** `-3750763034362895579` repetido em 15–20/11; corrigido em 21/11.


## Texto original
> Found an interesting reason why Gemini 4 Neon and Carbon burn through Antigravity's weekly quota so quickly.
>
> A telemetry dump covering 2,031 API calls across 195 sessions shows that Neon prompt caching drops dramatically when there's a delay between turns.
>
> For example, when the gap is under 15 seconds, cache hits are around 85%. But once it goes beyond 30 seconds, they drop to just 33.6%. After 1–2 minutes, it's down to only 9%.
>
> Interestingly, Hydrogen maintains around 90.9% cache hits.
>
> But there's another problem.
>
> Antigravity CLI v1.5.11 and v1.5.12 reportedly send the exact same empty-string hash as the sessionId across different sessions.
>
> So the CLI may not be identifying sessions properly either.
>
> This could explain why Neon and Carbon consume so much more quota, especially during longer coding tasks where the agent spends time thinking or executing tools.

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
