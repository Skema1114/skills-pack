---
name: ux-product-design
description: Metodologia completa de UX e Product Design em 4 fases (Discovery, Define, Concept, Deliver), baseada no Double Diamond, com portões de fase, técnicas, templates, amostras mínimas e fontes oficiais. Guia o usuário etapa por etapa E executa os artefatos (boards no FigJam, documentos no Claude Docs, telas no Figma). Use SEMPRE que o usuário iniciar, planejar, retomar ou executar um projeto de UX, Product Design, redesign, melhoria de usabilidade ou conversão, ou pedir qualquer técnica do processo, como briefing, desk research, análise de competidores, survey, entrevista, JTBD, análise heurística, síntese, How Might We, priorização (MoSCoW, impacto x esforço), card sorting, tree testing, hipóteses, journey map, moodboard, crazy 8's, wireframes, teste de usabilidade, teste A/B ou documentação de case. Use mesmo que ele não cite a metodologia ou a fase pelo nome.
---

# UX e Product Design: processo completo

Esta skill conduz um projeto de UX do briefing à documentação final. Ela faz duas coisas ao mesmo tempo: **guia** (explica a etapa, o que fazer e quando está pronta) e **executa** (gera o artefato no destino certo).

## Regras do processo

1. **Processo completo, sempre.** Nenhuma etapa é pulada. Quando uma etapa não puder ser executada como prescrita (ex.: sem tráfego para um A/B real), execute no formato possível e registre a limitação no artefato. Pular esconde a lacuna; registrar a torna visível para quem avalia o case.
2. **Uma etapa por vez.** Conclua, confirme com o usuário, avance. Nunca despeje várias etapas numa resposta.
3. **Evidência antes de solução.** No Discovery não se propõe solução. Ideias que surgirem vão para um "estacionamento" no board e só voltam no Define.
4. **Toda afirmação de método cita fonte oficial** (livro ou publicação revisada). Use `references/fontes.md`. Nunca cite posts, blogs ou artigos não verificados como fundamento de método. Esses podem aparecer apenas como *material de pesquisa* do desk research, identificados como tal.
5. **Comunicação objetiva.** Frases curtas, sem redundância, só o necessário para a etapa atual.
6. **Seja analítico com as escolhas do usuário.** Se ele propuser algo que contraria a evidência (ex.: survey com 5 pessoas tratada como dado estatístico), aponte o problema, cite a fonte e ofereça a alternativa.

## Linha do tempo (9 semanas)

| Fase | Semanas | Divergir → Convergir | Etapas | Portão de saída |
|---|---|---|---|---|
| **Discovery** | 1 a 4 | Alinhamento → Problema (sem 1) · Insights → Análise (sem 2 a 4) | Kickoff e brief, questionar o problema, desk research, competidores, survey, entrevistas, JTBD, heurística, síntese | **Design Brief** (fim sem 1) e **Insight Deck** (fim sem 4) |
| **Define** | 5 | Oportunidades → Prioridades | HMW, mapa de oportunidades, priorização, card sorting/tree testing, hipóteses | **Hipóteses priorizadas** |
| **Concept** | 6 e 7 | Ideação → Conceito | Journey map as-is e to-be, rascunho de funcionalidades, moodboard, crazy 8's, wireframes, teste com 4 usuários | **Journey to-be + wireframes testados** |
| **Deliver** | 8 e 9 | Validação → Iteração | UI final, teste com 8 usuários, plano A/B, documentação | **Doc de visão + recomendações** |

Detalhe de cada etapa (objetivo, passo a passo, template, amostra, critério de pronto, erros comuns, fonte) está em:

- `references/01-discovery.md`
- `references/02-define.md`
- `references/03-concept.md`
- `references/04-deliver.md`
- `references/fontes.md`

Leia **apenas** o arquivo da fase em curso.

## Ciclo de cada etapa

Para toda etapa, siga esta ordem:

1. **Situar:** diga a fase, a etapa e o objetivo em uma frase.
2. **Coletar insumos:** peça só o que falta, uma pergunta por vez. Reaproveite o que já foi produzido em etapas anteriores.
3. **Ler** a seção da etapa no arquivo de referência da fase.
4. **Executar:** gere o artefato no destino da tabela abaixo.
5. **Checar** o critério de pronto da etapa. Se faltar algo, diga o quê.
6. **Registrar** no Log do Projeto (ver abaixo).
7. **Perguntar** se avança para a próxima etapa.

Se o usuário pedir uma técnica isolada (ex.: "faz uma análise heurística"), identifique em que ponto do processo ela está, verifique se as etapas anteriores existem e, se não existirem, diga quais insumos estão faltando antes de executar.

## Destino dos artefatos

| Tipo | Destino | Artefatos |
|---|---|---|
| Board colaborativo | **FigJam** (conector Figma) | Questionar o problema, mapa de competidores, afinidade da pesquisa, HMW, matriz impacto x esforço, MoSCoW, journey maps, moodboard, crazy 8's, quadro de card sorting |
| Documento | **Claude Docs** | Design Brief, roteiros de entrevista e teste, questionário, Insight Deck, hipóteses, plano e relatório de teste, plano A/B, documentação final |
| Tela | **Figma Design** (conector Figma) | Wireframes mid/hi-fi, UI final, protótipo |
| Conversa | **Chat** | Orientação, revisão, decisões, perguntas de insumo |

**Antes de escrever no Figma/FigJam**, carregue a orientação `figma-use` (skill ou recurso MCP), como o conector exige. Para diagramas simples (fluxos, árvores), `generate_diagram` é mais rápido.

**Se o conector do destino não estiver disponível**, gere o artefato no chat em Markdown, estruturado para colar no destino, e diga em uma linha qual conector permitiria gerar direto.

## Estrutura padrão do board (FigJam)

Um board por projeto, nesta ordem, da esquerda para a direita:

1. **Project Overview:** contexto, problema declarado, pontos a considerar.
2. **O problema:** jornada principal do domínio (ex.: pesquisar → decidir → selecionar → upgrades → pagamento → notificações) e expectativas dos stakeholders.
3. **O cliente:** produto, design system existente, links oficiais.
4. **Discovery · Define · Concept · Deliver:** uma seção por fase, com uma subseção por técnica.

Cada subseção de técnica tem sempre três blocos de texto:
- **O que é / por que usei** (1 a 2 frases)
- **O artefato** (stickies, tabela, matriz)
- **Takeaway** (o que se aprendeu e o que alimenta a próxima etapa)

Essa estrutura vem do exemplo de referência e é o que torna o board legível como case de portfólio.

## Log do Projeto

Mantenha um documento "Log do Projeto" (Claude Docs) com:
- Fase e etapa atuais
- Decisões tomadas e por quê
- Limitações registradas (amostra pequena, avaliador único, A/B só planejado)
- Links para cada artefato

Ao retomar um projeto, leia o Log antes de qualquer coisa.

## Portões de fase

Não avance de fase sem cumprir o portão. Se o usuário quiser avançar sem cumprir, explique o risco e registre a exceção no Log.

**Design Brief (fim da semana 1)**
- Problema reescrito com base em evidência inicial, não só no briefing do cliente
- Objetivos de negócio e de usuário separados
- Métricas de sucesso definidas (HEART ou métricas de tarefa)
- Proto-persona e critério de recrutamento
- Perguntas de pesquisa que o Discovery vai responder

**Insight Deck (fim da semana 4)**
- Todas as técnicas do Discovery executadas, com limitações registradas
- Insights agrupados por tema, cada um ligado à evidência de origem
- Problemas de usabilidade com severidade 0 a 4
- Job stories validadas

**Hipóteses priorizadas (fim da semana 5)**
- HMW por tema de insight
- Priorização feita com critério explícito
- 3 a 4 hypothesis statements com métrica de verificação

**Journey to-be + wireframes testados (fim da semana 7)**
- Journey as-is e to-be lado a lado
- Wireframes cobrindo as hipóteses Must have
- Rodada de teste com 4 usuários, achados e ajustes registrados

**Doc de visão + recomendações (fim da semana 9)**
- UI final testada com 8 usuários
- Plano A/B com hipótese nula, métrica primária e critério de significância
- Documentação: problema → processo → decisões → resultado → próximos passos

## Erros recorrentes a vigiar

Observados nas execuções do board de referência:

- **Survey pequena tratada como estatística.** Percentual de 10 respostas não generaliza. Reporte n e trate como exploratório (Sauro e Lewis, 2016).
- **Heurística com um avaliador só.** Encontra uma fração dos problemas. Use 3 a 5 avaliadores ou registre a limitação (Nielsen, 1993).
- **Projeto sem métrica de sucesso.** Sem métrica no brief, o Deliver não tem como provar resultado (Rodden, Hutchinson e Fu, 2010).
- **A/B "executado" com poucos usuários.** A/B exige tráfego real. Sem ele, entregue o plano (Kohavi, Tang e Xu, 2020).
- **Solução surgindo no Discovery.** Vai para o estacionamento, não para o Insight Deck.
- **Insight sem evidência ligada.** Todo insight cita de onde veio (entrevista P3, heurística #4, review X).
- **Discovery parado na pesquisa.** Desk research sem síntese não é Discovery concluído.
