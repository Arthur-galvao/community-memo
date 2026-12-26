---
tags: [mapa]
---
# Comunidade: X, Reddit e Threads

[Início](README.md)

## O que aparece aqui

São 401 posts públicos da coleta principal em nove lotes: 154 do X, 146 do Reddit e 101 do Threads. Desses, 314 viraram notas úteis e 87 foram descartados por serem anúncios vazios, autopromoção, perguntas sem conteúdo, fofoca ou fora do tema. Os lotes 10 a 14 acrescentam 138 posts novos (a coleta de 17 a 19/12/2026, o complemento da Context.dev e os bookmarks novos), todos aproveitados: a maioria do X, mais itens do Hacker News e do Reddit. Essa contagem cobre a coleta de X, Reddit e Threads; o total de posts do cérebro inclui também os pacotes anteriores do X, Instagram e Threads. Os itens de 17 a 19/12/2026 estão destacados em [Atualizações recentes](Atualizacoes-recentes.md).

O X concentra o noticiário de lançamentos: DeepSeek V4.1-Flash-1214, Qwen4, Amazon Ergo, Qwen-Image-2.1 e modelos da K2. Muitas notas repetem o anúncio oficial e devem ser lidas como alegação da empresa. O mesmo perfil aparece repetidas vezes explicando inferência e retrieval em threads didáticas.

O Reddit traz mais experiência de uso e discussão. Há relatos de desempenho local, críticas a benchmarks, auditorias de papers e debates sobre custo de assinaturas. O Threads é o mais fraco dos três: só 45 dos 101 posts foram aproveitados, e muitos dos restantes eram perguntas curtas ou divulgação de projeto próprio.

Os temas mais frequentes são agentes e harnesses, memória e RAG, inferência local, avaliação e segurança. Interpretabilidade aparece em menor volume, mas com posts densos. Português e multilingue quase não aparece, salvo um benchmark de tradução.

## O que vale abrir primeiro

- [Cache de prefixo: como acertos de cache cortam custo de inferência](https://x.com/_avichawla/status/2126972446658163129): explica por que só prefixo idêntico byte a byte gera acerto.
- [Como funciona um harness de agente, a partir de um mini-harness open-source](https://x.com/PawelHuryn/status/2127728994149683710): o autor descreve loop, ferramentas e contexto a partir do projeto dele.
- [Uber descreve gateway MCP com milhares de serviços desabilitados por padrão](https://www.threads.com/@ikrambagban.dev/post/DgWn-j2CQbz): 800 servidores e 5000 ferramentas, todos desligados até o time dono habilitar.
- [Google e Anthropic tratam retrieval como serviço à parte, não pipeline no app](https://x.com/_avichawla/status/2126230926518890644): argumento sobre embeddings desatualizados e infraestrutura acoplada.
- [Centenas de papers de ML usaram randn() do MATLAB, R ou Python para gerar dados](https://www.reddit.com/r/MachineLearning/comments/1yjh08x/hundreds_of_machine_learning_papers_caught_using/): relato de auditoria da Blacklight em periódicos da Nature.
- [Solução de Navier-Stokes da OpenAI não bate com a verificação em Lean](https://x.com/ValerioCapraro/status/2108153427742032300): prova verificada em Lean não garante que o enunciado formal é o teorema pretendido.
- [KV-streams: remover turnos descartados direto do KV cache no agentic RL](https://x.com/_avichawla/status/2105966570690461851): segundo o post, treino de agentes quase 2x mais rápido ao evitar re-prefill.
- [Por que ainda se interessa por RAG se dizem que RAG morreu?](https://www.reddit.com/r/Rag/comments/1y90fgd/i_wonder_why_do_you_guys_are_still_interesting_in/): defesa de RAG combinado com agentes.
- [JFrog acha GGUF malicioso no Hugging Face com prompt injection contra agentes](https://x.com/JFrogSecurity/status/2132859523874308304): caso de segurança em repositório de modelo.
- [uzu roda Qwen3.5 9B a 92 tok/s no M5, 4x acima do llama.cpp](https://x.com/_avichawla/status/2115010493899502058): medição do autor e explicação do limite de banda de memória.
- [DeepSeek lança V4.1-Flash-1214 com mais autonomia e chamadas paralelas de ferramentas](https://x.com/deepseek_ai/status/2132452693746864478): anúncio oficial, com a ressalva de que os números são da empresa.

## Cuidado ao ler

Quase tudo aqui é alegação de autor, não fato verificado. Números de tok/s, benchmarks e ganhos de custo vêm de posts próprios, muitas vezes divulgando projeto ou modelo do próprio autor. Anúncios de modelo repetem o material de divulgação, então trate desempenho como afirmação da empresa. Posts de pré-print, listas especulativas de lançamentos futuros e threads com tom de "breaking" não têm revisão. O caso da solução de Navier-Stokes vem de um post sem o artigo original. Onde a nota diz que o post não traz dados, é isso mesmo: serve como pista, não como evidência.

## Todos os posts por área

- [Arquiteturas e atenção](Mapas/arquiteturas.md) (52)
- [Pré-treino, dados e escala](Mapas/pretreino-e-dados.md) (16)
- [Pós-treino, RL e alinhamento](Mapas/pos-treino-e-rl.md) (31)
- [Raciocínio e computação em tempo de teste](Mapas/raciocinio.md) (27)
- [Inferência e serving](Mapas/inferencia.md) (78)
- [Quantização, poda e destilação](Mapas/quantizacao-e-compressao.md) (21)
- [Modelos pequenos e LLM local](Mapas/modelos-pequenos-e-local.md) (62)
- [Agentes, ferramentas e orquestração](Mapas/agentes.md) (201)
- [Código e engenharia de software](Mapas/codigo.md) (62)
- [Memória, RAG e contexto longo](Mapas/memoria-rag-contexto.md) (61)
- [Avaliação e benchmarks](Mapas/avaliacao.md) (48)
- [Interpretabilidade](Mapas/interpretabilidade.md) (27)
- [Segurança, alucinação e honestidade](Mapas/seguranca-e-honestidade.md) (27)
- [Multimodal, voz, vídeo e modelos de mundo](Mapas/multimodal-e-mundo.md) (53)
- [Matemática, prova formal e ciência](Mapas/matematica-e-ciencia.md) (24)
- [Ajuste fino, fusão e aprendizado contínuo](Mapas/ajuste-fino-e-fusao.md) (5)
- [Português e multilíngue](Mapas/portugues-e-multilingue.md) (3)
- [Design, ferramentas e produtividade](Mapas/design-e-produtividade.md) (42)
- [Notícias e mercado](Mapas/noticias.md) (21)
