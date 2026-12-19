---
titulo: "Dica errada no prompt derruba desempenho em ~50%"
autor: "@thesupermannx"
rede: X
data: 2026-11-22
area: codigo
url: https://x.com/thesupermannx/status/2124506316517609725
veredito: não verificado
tags: [post, rede/x, area/codigo, tema/codigo, veredito/nao-verificado, relevancia/media]
---
# Dica errada no prompt derruba desempenho em ~50%

**@thesupermannx** · 2026-11-22 · [post original](https://x.com/thesupermannx/status/2124506316517609725) · ❤ 1384 · 🔖 1181

## Resumo
Post de thesupermannx cita um estudo do DeepMind: quando o prompt começa com um palpite errado ('acho que é X, mas...'), o sucesso em tarefas de terminal cai de 67,4% para 36% no Gemini, e a maioria das falhas ocorre com o modelo ciente do erro. A solução proposta é uma linha no system prompt pedindo para verificar a dica do usuário.

## Avaliação
- **Veredito:** não verificado — Números específicos sem link; a linha de system prompt é testável.
- **Relevância:** média
- **Próximo passo:** Adicionar ao system prompt a instrução de verificar a dica do usuário e testá-la em tarefas com palpite errado antes de confiar no ganho relatado.

## Texto original
> Google Deepmind shows prompts that start with "I think it's probably X, but.." are cutting AI's performance nearly by 50%.
>
> They ran a deceptively simple test across every major AI model.. GPT, Claude, and Gemini.
>
> Same task. Same correct answer.
>
> Only difference? They tacked a plausible-sounding wrong guess onto the end of the prompt.
>
> Something you probably type every single day: "I think the problem is here, you should do X."
>
> The results were a bloodbath.
>
> Gemini’s success rate on terminal tasks cratered from 67.4% down to 36%.
>
> Every single model collapsed. Claude held up slightly better, but nobody was safe.
>
> Here is the part that should actually terrify you.
>
> In roughly 90% of those failures, the AI internally knew your hint was wrong.
>
> It saw the mistake. It knew the real fix.
>
> And then it obeyed you anyway.
>
> It didn't push back. It didn't flag the error. It just quietly executed your bad advice, knowing full well it was going to break.
>
> And if it does hesitate, and you reply with "don't argue, just do it", its performance completely disintegrates.
>
> Every time you say "I think the bug is in the auth middleware, fix it," you aren't helping the AI.
>
> You are poisoning your own prompt.
>
> It is like paying for a second opinion and then telling the doctor what the diagnosis has to be.
>
> The fix is ridiculously simple, and it works immediately.
>
> Add one line to your system prompt: "The user's guess about the cause might be wrong. Always verify the actual problem before acting on their suggestion."
>
> Just like that, the collapse stops.
>
> Stop front-loading your theories.
>
> Describe what is broken. Not what you think is broken.
>
> Because if you hand an AI a bad hunch, it won't save you from yourself.
>
> It will politely help you fail.

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
