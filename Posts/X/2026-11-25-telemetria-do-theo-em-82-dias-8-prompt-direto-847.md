---
titulo: "Telemetria do Theo em 82 dias: 8% prompt direto, 847 turnos/dia"
autor: "@namcios"
rede: X
data: 2026-11-25
area: agentes
url: https://x.com/namcios/status/2125382102346600715
veredito: não verificado
tags: [post, rede/x, area/agentes, tema/harness, veredito/nao-verificado, relevancia/alta]
---
# Telemetria do Theo em 82 dias: 8% prompt direto, 847 turnos/dia

**@namcios** · 2026-11-25 · [post original](https://x.com/namcios/status/2125382102346600715) · ❤ 683 · 🔖 845

## Resumo
Segundo o autor, Theo divulgou 100% da telemetria dos últimos 82 dias: só 8% dos tokens vêm de prompts diretos, com média de 847 turnos de agente por dia para 82 prompts humanos. Ele destaca delegação sem recursão, vários modelos e provedores — metade das 6.786 delegações cruza provedores, e o Claude é o gerente em 88% dos casos —, agentes que revisam o próprio trabalho com browser, verificação visual e CI, e uma infraestrutura de 16 máquinas com contas distribuídas e proxies. A lição é criar as condições para a IA trabalhar de forma assíncrona, em vez de ser o gargalo.

## Avaliação
- **Veredito:** não verificado — Relato/opinião sem verificação independente; plausível, mas não confirmado.
- **Relevância:** alta

## Texto original
> mina de ouro isso aqui
>
> o theo soltou 100% da telemetria dele dos últimos 82 dias e dá pra ver como que um AI power user de verdade trabalha
>
> tem muita coisa prática aqui que quase ninguém faz, o tipo de coisa que separa um cara como ele do resto que usa IA como chat bot
>
> o mais surreal: só 8% dos tokens vem de prompt direto dele, a gigantesca maioria vem de agentes autônomos - uma média de 847 turnos de agente por dia pra 82 prompts humanos
>
> delegação é claramente uma parte chave do setup dele, e o mais importante é que não tem delegação recursiva. um agente orquestra distribuindo várias tarefas em paralelo pra agentes especializados, sem agente chamando agente chamando agente
>
> um dos maiores benefícios disso é que ele trabalha 24 horas por dia. como os agentes não precisam dele estar ali pra dar prompts, tudo continua funcionando e os agentes trabalham enquanto ele dorme. quando ele acorda ele usa muito o celular pra revisar o que rodou de madrugada e despachar as próximas threads
>
> outra característica muito forte do setup dele é usar vários modelos - metade das 6.786 delegações dele cruza provedores. o claude (fable ou opus) funciona como o gerente em 88% dos casos, delegando execução e revisão pra codex, gemini e proxies customizados. isso é algo que digo bastante por aqui - usar um lab pra revisar o que outro lab produz é indispensável. geralmente usava claude pra executar, codex pra revisar, mas desde o neon trouxe o gemini mais pro jogo e tem ficado muito claude faz gemini revisa ou vice versa
>
> outra coisa muito importante em setup sério de IA é dar as ferramentas necessárias pros agentes revisarem seu trabalho de forma que um humano o faria. se vc tá fazendo um front end isso seria dar uso do browser pro agente fazer QA. isso faz a diferença, e da pra ver que o theo faz bastante isso
>
> os agentes dele usam muito link/watch de PR e verificação visual - html_preview, automação de browser e preview mobile. agentes precisam conseguir acompanhar CI sozinhos também
>
> a infraestrutura escondida por trás de tudo isso é surreal: 16 máquinas, sendo 1 linux headless funcionando como máquina 24/7, 2 dev boxes linux principais, macs locais e 3 máquinas windows dedicadas só pra delegar teste/repro de windows
>
> ele roda 3 contas da openai e 2 contas da anthropic distribuídas nas máquinas pra não bater limites, tem muito proxy custom de modelos e também acesso a modelos antes do lançamento público
>
> a grande lição no final das contas é simples - pra ter um setup sério de IA vc tem que deixar de ser o bottleneck. sair do modo “eu falo com a IA” pro modo “eu crio as condições pra IA trabalhar”. isso requer montar o ambiente, dar o contexto limpo, escolher os modelos certos e fazer triagem do trabalho assíncrono
>
> eu rodo um setup bem parecido no dia a dia do trabalho e pros meus projetos pessoais e to compartilhando aqui exatamente como montar esses fluxos com agentes e bots na prática. se vc curte esse tipo de conteúdo real, acompanha por aqui

---
Mapa: [Agentes, ferramentas e orquestração](../../Mapas/agentes.md) · [Início](../../README.md)
