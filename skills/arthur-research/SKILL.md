---
name: arthur-research
description: "Método universal de pesquisa de Arthur (2026-12-19): o funil amplo→estreito usado para QUALQUER assunto. Ancore na data de hoje; escreva o cartão de restrições e expectativas antes de buscar; descubra amplo primeiro (leaderboards, benchmarks, fóruns, X, Hugging Face new/trending); faça a lista curta pelo sinal relevante à tarefa; verifique na fonte primária do domínio; rode um teste de encaixe na tarefa real; aplique critérios de descarte pré-definidos; e colha achados laterais em achados.md. Use para qualquer pesquisa, levantamento, comparação ou recomendação — técnica ou não — e ao escrever ou coordenar briefs de pesquisa."
metadata:
  origin: arthur-method-2026-12-19
  version: "1.2.0"
  scope: universal
---

# Arthur Research System — universal funnel

Não é só para modelos: é o fluxo usado para **toda** pesquisa, qualquer assunto. Um funil, não uma busca. Cada fonte é usada para o que ela é boa: a camada ampla **nomina**, a fonte primária **verifica**, o teste de encaixe **decide**. Comece amplo, termine estreito, descarte rápido, colha no caminho.

Combina com `deep-research` (orquestração multi-agente): `deep-research` diz como dividir e coordenar; esta skill diz como buscar, julgar e reportar.

## Núcleo — todo assunto

### Regras não negociáveis
1. **Âncora de data.** Brief e relatório começam com a data de hoje. Cheque lançamentos/atualizações dos últimos 30–90 dias (fontes oficiais, arXiv, GitHub releases, Hugging Face new, imprensa). Nomeie data de lançamento e versão para toda recomendação. Números sempre com data; números de fornecedor marcados como **vendor**. Um item de seis meses atrás geralmente é a resposta errada; recomendação velha significa refazer, não nota de rodapé.
2. **Fonte primária para a verdade.** Papers (arXiv HTML/PDF), docs oficiais, código, configs, filings, datasets — não manchetes. A camada ampla só nomina.
3. **Limites do caso.** Respeite as restrições do cartão (hardware, idioma, licença, custo, tempo, legal/ético, tamanho). Nada que exija inferência local, GPU, treino, instalação ou download acima do limite definido. Navegador só via ferramenta leve/definida pelo ambiente; no máximo 10 páginas por worker. Sem scripts pesados em paralelo. Sem API paga sem aprovação.

### Passo 0 — Antes de buscar (escrito, não mental)
Escreva um **cartão de restrições** compacto:
- Limites duros do caso (hardware, idioma, licença, custo, tempo, legal/ético, tamanho).
- Formato da tarefa e o que é "bom" vs "ruim" para ESTE assunto (o que precisa ser verdade para a resposta ser útil aqui).
- **Critérios de descarte** decididos antes (ex.: sem evidência no idioma necessário, sem artefato público, licença incompatível, pesado demais). Quem falhar é cortado na hora, sem custo afundado.

### Passo 1 — Descoberta ampla (sem julgar ainda)
Colete 10–20 nomes/opções da camada ampla do domínio (ver plug-ins abaixo): leaderboards, benchmarks públicos, fóruns, X, feeds de novidades/trending, agregadores. Reporte candidatos encontrados **fora** de qualquer lista já entregue a você. Nunca deixe um único número agregado escolher o vencedor. Fóruns/X são melhores para modos de falha e anedotas; exija 2 fontes independentes e nunca tire ranking deles.

**O ponto de entrada depende do assunto — não há ordem fixa.** Às vezes benchmark primeiro (Artificial Analysis → Hugging Face); às vezes fóruns e X primeiro. Comece onde o sinal é mais denso para a pergunta. A descoberta também é **oportunista**: olhar o X enquanto espera agentes (e salvar bookmarks) produz novidades e papers que pertencem ao funil ou a `achados.md`.

### Passo 2 — Lista curta
Top 3–5 pelo **sinal relevante** (os 2 sub-scores/sinais mais próximos da tarefa, não o agregado), custo e plausibilidade. Todo o resto vai para a lista de descarte com um motivo em uma linha.

### Passo 3 — Verificação na fonte primária
Para cada finalista, abra o artefato primário do domínio (ver plug-ins) e confirme: identidade, especificações reais, versão/data, licença/termos, disponibilidade e cobertura das necessidades do cartão. Separe **evidência** de **inferência**; marque o que não foi verificado.

### Passo 4 — Teste de encaixe, e satisfazer
A tarefa real, não uma impressão: um pequeno teste real contra o uso concreto do usuário, com rubrica e números, não opinião. Não encaixou → descarte, siga em frente.

**Sem evidência? Teste.** Quando uma dúvida não pode ser respondida por fonte nenhuma (ex.: não há evidência em PT-BR para um modelo), rode o menor probe empírico — um smoke test com entrada real — em vez de chutar ou descartar por princípio.

**Pare no bom o suficiente.** O objetivo é uma opção satisfatória que passe no cartão de restrições, não a melhor absoluta. Quando um candidato é claramente bom o bastante, pare a busca, nomeie o vice e diga o que continua em aberto, em vez de caçar um vencedor perfeito.

### Passo 5 — Decidir e reportar
- Veredito em 2 frases, depois uma tabela: data, especificações-chave, veredito de encaixe, custo.
- Vencedores **por faixa de orçamento** quando o custo varia (grátis/local, barato, melhor) com custo em R$ e US$.
- Seção **"Não resolvido / Conflitante"**: divergências entre fontes, alegações de fornecedor não verificadas, dados ausentes.
- Se recomendou algo mais velho que a alternativa mais nova, diga por que a mais nova foi rejeitada.

### Colher enquanto pesquisa
Mantenha `achados.md` ao lado do relatório. **Interessante = algo que pode agregar valor real no futuro** — mesmo que não seja a resposta: um modelo, paper, ferramenta, técnica, modo de falha, detalhe de benchmark, contato, dataset.
`tipo (paper/repo/modelo/post/recurso/...) | título | URL ou ID | data | por que importa | onde poderia ser usado | status (novo/verificado/descartado)`.
Teto de ~10 entradas, uma linha cada. **Capture, não persiga.** Achados laterais nunca entram no relatório principal nem desviam a busca limitada. O coordenador deduplica e entrega a lista; itens duráveis vão para memória ou vault, o resto é arquivado com a data.

### Coordenando uma frente de pesquisa
- Decomponha em 3–5 sub-perguntas sem sobreposição.
- Gere no máximo 2–3 workers por lead em modelo leve/grátis (lento é ok porque cada fatia é pequena; tempo de parede ≈ worker mais lento + merge, não a soma). Variante mais forte só para conferir números críticos no fim.
- Cada worker: ângulo distinto, escopo de fontes, orçamento de 8–12 passos de ferramenta, fontes primárias, devolve achados verificados + lacunas. Worker travado: cancele e continue.
- Workers recebem a regra de data e a regra de verificação do domínio; devem devolver achados parciais, não ficar em loop.
- Merge: todos os mergers leem todas as saídas dos workers; divida por seção do relatório (método, custos, riscos, lacunas), não por fatia de achados; o lead faz a passada final de consistência. No máximo uma rodada de follow-up.
- O lead confere a data de todo item recomendado antes de aceitar.

### Entregáveis
- `relatorio.md` — relatório com as seções acima, autocontido, caminhos absolutos.
- `achados.md` — achados laterais, formatados para futura ingestão em vault.
- Resposta do coordenador: ≤100 palavras, veredito + links.

## Plug-ins de domínio (Passo 1 camada ampla → Passo 3 fonte primária)

| Domínio | Camada ampla (nomina) | Fonte primária (verifica) |
|---|---|---|
| Modelos de IA / quants | Artificial Analysis Intelligence Index + sub-scores, HF new/trending, X, fóruns, issues do GitHub | **Hugging Face**: repo ID exato, model card, `config.json` (contagem real de parâmetros), lista de arquivos e GGUF/quants, licença, último commit, downloads, grafo `base_model:finetune/quantized` |
| Papers / métodos | arXiv new/listing, contagem de citações, Papers-with-Code, X/fóruns | Texto completo arXiv HTML/PDF, repositório de código oficial, replicações independentes |
| Ferramentas / bibliotecas open-source | Hacker News/GitHub trending, posts comparativos, fóruns | Repo, releases, issues, testes/benchmarks, docs |
| Produtos / serviços / preço | Reviews, fóruns, X, agregadores | Docs oficiais, página de preço, ToS, changelog |
| Fatos / estatísticas / mercados | Notícias, agregadores, wikis | Filings, estatísticas oficiais, datasets primários |

Quando o assunto é **modelos de IA**, vale também o overlay de modelo: exija evidência no idioma necessário ou declare ausente; cheque o encaixe de hardware antes do teste de encaixe (ex.: 30B denso ≈ 17–18 GB em Q4, pede offload/24 GB; 30B-A3B MoE roda com offload em 8 GB); benchmarks de fornecedor marcados como vendor; sem repositório oficial = diga isso.
