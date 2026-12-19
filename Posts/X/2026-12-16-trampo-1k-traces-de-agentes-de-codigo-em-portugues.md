---
titulo: "trampo-1k: traces de agentes de código em português"
autor: "@SynastrIADEV"
rede: X
data: 2026-12-16
area: codigo
url: https://x.com/SynastrIADEV/status/2133312170867748875
veredito: credível com ressalvas
tags: [post, rede/x, area/codigo, tema/codigo, tema/harness, veredito/credivel-com-ressalvas, relevancia/media]
---
# trampo-1k: traces de agentes de código em português

**@SynastrIADEV** · 2026-12-16 · [post original](https://x.com/SynastrIADEV/status/2133312170867748875) · ❤ 61 · 🔖 20

## Resumo
A SynastrIA abriu o trampo-1k, um dataset com traces de agentes de código em português do Brasil. As sessões foram geradas com um Qwen local em sandbox, usando OpenCode, OpenHands e Claude Code. Segundo o post, ele foi usado no Uirapuru U2.

## Avaliação
- **Veredito:** credível com ressalvas — O dataset existe, é aberto e tem os três harnesses citados; a qualidade das respostas não foi avaliada.
- **Relevância:** média
- **Próximo passo:** Ler uma amostra por harness antes de usar em fine-tuning ou avaliação.

## Verificação (2026-12-18)
Fonte: [página do dataset](https://huggingface.co/datasets/SynastriaNetworks/trampo-1k) e contagem direta do arquivo `treino_pt.jsonl` (248 MB, licença MIT).

- **Tamanho:** o arquivo tem 3.168 linhas, mais do que os "~1000" do post, com 3.168 tarefas diferentes em 1.371 repositórios.
- **Por harness:** Claude Code 1.069, OpenCode 962, OpenHands 734 e 403 linhas sem esse campo preenchido.
- **Modelo:** segundo a página, Qwen3.8 27B rodando localmente, em sandbox.
- **Limites que os autores admitem:** boa parte é correção de bug, e as respostas podem ter erros de código ou raciocínio. Eles indicam o uso para avaliação ou fine-tuning leve.
- **Contradição na página:** em português, diz que as perguntas foram traduzidas sinteticamente; em inglês, que foram traduzidas à mão.

## Texto original
> Abrimos o trampo-1k.
>
> ~1000 traces de agentes de código em português do Brasil, gerados com Qwen local em sandbox, rodando OpenCode, OpenHands e Claude Code.
>
> Usamos ele no Uirapuru U2.
>
> https://huggingface.co/datasets/SynastriaNetworks/trampo-1k

---
Mapa: [Código e engenharia de software](../../Mapas/codigo.md) · [Início](../../README.md)
