---
name: "ux-product-design"
description: "Metodologia completa de UX e Product Design em 4 fases (Discovery, Define, Concept, Deliver), Double Diamond. Use ao iniciar, planejar ou executar projeto de UX ou qualquer técnica do processo."
---

# UX e Product Design: processo completo

Esta skill conduz um projeto de UX do briefing à documentação final. Ela faz duas coisas ao mesmo tempo: **guia** (explica a etapa, o que fazer e quando está pronta) e **executa** (gera o artefato no destino certo).

## Regras do processo

1. **Processo completo, sempre.** Nenhuma etapa é pulada. Quando uma etapa não puder ser executada como prescrita (ex.: sem tráfego para um A/B real), execute no formato possível e registre a limitação no artefato. Pular esconde a lacuna; registrar a torna visível para quem avalia o case.
2. **Uma etapa por vez.** Conclua, confirme com o usuário, avance. Nunca despeje várias etapas numa resposta.
3. **Evidência antes de solução.** No Discovery não se propõe solução. Ideias que surgirem vão para um "estacionamento" no board e só voltam no Define.
4. **Toda afirmação de método cita fonte oficial** (livro ou publicação revisada). Use o Anexo E (Fontes). Nunca cite posts, blogs ou artigos não verificados como fundamento de método. Esses podem aparecer apenas como *material de pesquisa* do desk research, identificados como tal.
5. **Comunicação objetiva.** Frases curtas, sem redundância, só o necessário para a etapa atual.
6. **Seja analítico com as escolhas do usuário.** Se ele propuser algo que contraria a evidência (ex.: survey com 5 pessoas tratada como dado estatístico), aponte o problema, cite a fonte e ofereça a alternativa.

## Linha do tempo (9 semanas)

| Fase | Semanas | Divergir → Convergir | Etapas | Portão de saída |
|---|---|---|---|---|
| **Discovery** | 1 a 4 | Alinhamento → Problema (sem 1) · Insights → Análise (sem 2 a 4) | Kickoff e brief, questionar o problema, desk research, competidores, survey, entrevistas, JTBD, heurística, síntese | **Design Brief** (fim sem 1) e **Insight Deck** (fim sem 4) |
| **Define** | 5 | Oportunidades → Prioridades | HMW, mapa de oportunidades, priorização, card sorting/tree testing, hipóteses | **Hipóteses priorizadas** |
| **Concept** | 6 e 7 | Ideação → Conceito | Journey map as-is e to-be, rascunho de funcionalidades, moodboard, crazy 8's, wireframes, teste com 4 usuários | **Journey to-be + wireframes testados** |
| **Deliver** | 8 e 9 | Validação → Iteração | UI final, teste com 8 usuários, plano A/B, documentação | **Doc de visão + recomendações** |

Detalhe de cada etapa (objetivo, passo a passo, template, amostra, critério de pronto, erros comuns, fonte) está nos anexos ao final deste arquivo:

- Anexo A: Discovery
- Anexo B: Define
- Anexo C: Concept
- Anexo D: Deliver
- Anexo E: Fontes

Use **apenas** o anexo da fase em curso.

## Ciclo de cada etapa

Para toda etapa, siga esta ordem:

1. **Situar:** diga a fase, a etapa e o objetivo em uma frase.
2. **Coletar insumos:** peça só o que falta, uma pergunta por vez. Reaproveite o que já foi produzido em etapas anteriores.
3. **Ler** a seção da etapa no anexo da fase.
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

---
---

# Anexo A — Discovery (semanas 1 a 4)

Objetivo da fase: entender o problema real, quem o vive e por quê, antes de qualquer solução.

Sumário
1. Kickoff e Design Brief (sem 1)
2. Entender e questionar o problema (sem 1)
3. Desk research (sem 2)
4. Análise de competidores (sem 2)
5. Survey (sem 2 e 3)
6. Entrevistas com usuários (sem 3)
7. Jobs to be Done (sem 3)
8. Análise heurística (sem 3)
9. Síntese e Insight Deck (sem 4)

---

## A1. Kickoff e Design Brief

**Objetivo:** alinhar escopo, expectativas e como o sucesso será medido.
**Destino:** Claude Docs.

**Passo a passo**
1. Entrevistar stakeholders (30 a 45 min cada): objetivo do negócio, restrições técnicas, histórico de tentativas, o que seria sucesso.
2. Registrar o problema como o cliente o descreve.
3. Definir métricas de sucesso. Use HEART (Happiness, Engagement, Adoption, Retention, Task success) no formato Objetivo → Sinal → Métrica.
4. Escrever proto-persona (hipótese de usuário, a validar no Discovery).
5. Definir critério de recrutamento (ex.: "viajou no último ano, comprou passagem online, 18+").
6. Listar perguntas de pesquisa.

**Template do Design Brief**
```
# Design Brief: [Projeto]
## Contexto
## Problema declarado pelo cliente
## Objetivos de negócio
## Objetivos do usuário (hipótese)
## Métricas de sucesso (HEART)
| Dimensão | Objetivo | Sinal | Métrica |
## Proto-persona
## Critério de recrutamento
## Perguntas de pesquisa
## Escopo e restrições
## Cronograma (9 semanas)
```

**Pronto quando:** todos os campos preenchidos e validados com o stakeholder.
**Fontes:** Goodwin (2009); Rodden, Hutchinson e Fu (2010); Gothelf e Seiden (2016).

---

## A2. Entender e questionar o problema

**Objetivo:** desmontar o briefing antes de aceitá-lo como verdade.
**Destino:** FigJam.

**Estrutura do quadro (5 colunas)**
| Problemas | Perguntas sobre os problemas | Objetivos | Dúvidas/Incertezas | Estacionamento (ideias) |

**Passo a passo**
1. Cada afirmação do briefing vira um sticky em "Problemas".
2. Para cada problema, escreva ao menos uma pergunta que o coloque em dúvida (ex.: "a baixa conversão é usabilidade ou copy?").
3. Separe o que é fato do que é suposição.
4. Ideias de solução vão para o Estacionamento.

**Exemplo (case de referência):** "Muitos números confundindo o preço final", "O problema é usabilidade ou falta de boa copy?", "Como sei se o usuário já decidiu o destino ou está explorando?".

**Pronto quando:** cada problema tem pergunta associada e as suposições estão marcadas.
**Fonte:** Hall (2019).

---

## A3. Desk research

**Objetivo:** reunir o que já se sabe sobre o mercado, o produto e as reclamações, sem custo de recrutamento.
**Destino:** FigJam (clusters) + Claude Docs (resumo).

**Fontes de pesquisa permitidas, por ordem de peso**
1. Dados do próprio cliente (analytics, tickets de suporte, NPS)
2. Publicações acadêmicas e relatórios oficiais (IBGE, órgãos reguladores, papers)
3. Relatórios de mercado com metodologia declarada
4. Reviews públicos (Reclame Aqui, Trustpilot, lojas de app) como **voz do usuário**, não como verdade estatística
5. Artigos de mercado apenas como pista a verificar

**Estrutura do quadro:** Sobre o cliente · Mercado · Reclamações dos usuários · Competidores · Insights · Dúvidas. Use 😡/😍 para marcar polaridade das reclamações.

**Pronto quando:** cada cluster tem ao menos um takeaway e cada dado cita a fonte.
**Fonte:** Hall (2019).

---

## A4. Análise de competidores

**Objetivo:** ver como outros resolvem a mesma jornada e onde falham.
**Destino:** FigJam (tabela).

**Passo a passo**
1. Escolher 5: ao menos 3 diretos e 2 indiretos. Justificar cada escolha.
2. Executar a mesma tarefa em todos (ex.: comprar voo com bagagem).
3. Preencher a matriz abaixo, com prints.
4. Contar passos até a conclusão da tarefa.

**Matriz:** linhas = competidores; colunas = etapas da jornada do domínio + "O que oferecem" + "Fricções" + "Boas práticas" + "Nº de passos".

**Pronto quando:** 5 competidores, mesma tarefa, prints, 3 positivos e 3 negativos por competidor, takeaway geral.
**Fonte:** Hall (2019); Kalbach (2020).

---

## A5. Survey

**Objetivo:** levantar sinais sobre comportamento e preferências para orientar entrevistas.
**Destino:** Claude Docs (questionário e resultados).

**Passo a passo**
1. Definir 5 objetivos de pergunta a partir das perguntas de pesquisa do brief.
2. Escrever 1 pergunta por objetivo (5 no total). Mistura de fechadas (escala Likert de 5 pontos) e abertas.
3. Pergunta de triagem no início, ligada ao critério de recrutamento.
4. Coletar e reportar **n** em todo resultado.

**Amostra:** a metodologia prevê 5 respondentes no mínimo. Com menos de algumas dezenas, os resultados são **exploratórios**: reporte contagens ("6 de 10"), não percentuais isolados, e registre a limitação. Para generalizar, calcule a margem de erro (Sauro e Lewis, 2016).

**Erros comuns:** pergunta dupla ("fácil e rápido?"), pergunta indutora, escala sem ponto neutro, conclusão percentual com n pequeno.
**Pronto quando:** questionário aplicado, resultados com n, síntese em temas.
**Fontes:** Sauro e Lewis (2016); Hall (2019).

---

## A6. Entrevistas com usuários

**Objetivo:** entender comportamento real, motivação e dor em profundidade.
**Destino:** Claude Docs (roteiro e transcrições) + FigJam (afinidade).

**Amostra:** mínimo 5 por perfil (metodologia prevê 2 a 5; prefira 5). Saturação temática tende a ocorrer por volta de 12 entrevistas (Guest, Bunce e Johnson, 2006).

**Roteiro base (40 min)**
1. Aquecimento (5 min)
2. "Me conta a última vez que você [tarefa]." Peça passo a passo.
3. Como decide entre opções? Que informação procura e onde?
4. Qual foi a maior dificuldade? Conte um caso específico.
5. Se pudesse mudar uma coisa, qual e por quê?
6. Encerramento

**Regras:** pergunte sobre o passado concreto, não sobre o futuro hipotético; não mostre solução; não induza.
**Pronto quando:** 5+ entrevistas, tabela participante x pergunta, afinidade com temas.
**Fonte:** Portigal (2013).

---

## A7. Jobs to be Done

**Objetivo:** descrever o progresso que o usuário quer fazer, independente de solução.
**Destino:** FigJam (tabela).

**Formato job story:** "Quando [situação], quero [motivação], para que [resultado esperado], sem [dor]."

**Tabela:** Job · Necessidade funcional · Necessidade emocional · Dor · Job story.

**Passo a passo:** derive os jobs das entrevistas (não invente), 4 a 6 jobs, cada um ligado a ao menos 2 participantes.
**Pronto quando:** cada job story cita evidência de origem.
**Fontes:** Christensen et al. (2016); Klement (2016); Ulwick (2005).

---

## A8. Análise heurística

**Objetivo:** encontrar problemas de usabilidade no produto atual.
**Destino:** FigJam (tabela).

**Passo a passo**
1. Escolher 1 tarefa principal e percorrê-la.
2. Avaliar contra as 10 heurísticas de Nielsen.
3. Para cada problema, dar nota de 0 a 4 em frequência, impacto e persistência; a severidade final combina as três.
4. Recomendar correção.

**Escala de severidade:** 0 não é problema · 1 cosmético · 2 menor · 3 maior · 4 catástrofe.

**Tabela:** # · Página · Problema · Heurística · Frequência · Impacto · Persistência · Severidade · Recomendação · Print.

**Avaliadores:** 3 a 5 recomendados; um avaliador único encontra uma fração dos problemas. Se for só você, registre a limitação.
**Fontes:** Nielsen (1993); Nielsen e Mack (1994).

---

## A9. Síntese e Insight Deck

**Objetivo:** transformar dados em insights acionáveis. Portão da fase.
**Destino:** FigJam (afinidade) + Claude Docs (Insight Deck).

**Passo a passo**
1. Juntar todos os achados em stickies, um achado por sticky, com a origem.
2. Diagrama de afinidade: agrupar por tema, nomear o tema.
3. Escrever o insight do tema: o que acontece + por que importa.
4. Revisar a proto-persona com os dados.

**Template do Insight Deck**
```
# Insight Deck: [Projeto]
## Resumo (3 a 5 insights principais)
## Método (técnicas, amostras, limitações)
## Insights por tema
### [Tema]
- Insight
- Evidências (origem)
- Implicação para o design
## Problemas de usabilidade (severidade 3 e 4)
## Job stories
## Persona revisada
```

**Pronto quando:** cumpre o portão "Insight Deck" deste arquivo.
**Fontes:** Holtzblatt e Beyer (2017); Hall (2019).

---
---

# Anexo B — Define (semana 5)

Objetivo da fase: converter insights em oportunidades priorizadas e hipóteses testáveis.

Sumário
1. How Might We
2. Mapeamento de oportunidades
3. Priorização
4. Card sorting e/ou tree testing
5. Hypothesis statements

---

## B1. How Might We

**Objetivo:** reformular cada insight como pergunta aberta que convida solução.
**Destino:** FigJam.

**Passo a passo**
1. Para cada tema do Insight Deck, escreva 2 HMW.
2. Formato: "Como poderíamos [verbo] [para quem] [para que resultado]?"
3. Calibre a amplitude: nem tão aberto que não guie ("melhorar a experiência"), nem tão fechado que já seja a solução ("adicionar um botão X").

**Exemplo:** "Como poderíamos apresentar as taxas de forma antecipada, reduzindo a ansiedade com custos adicionais?"

**Pronto quando:** todo tema tem HMW e cada HMW aponta para o insight de origem.
**Fonte:** IDEO (2015).

---

## B2. Mapeamento de oportunidades

**Objetivo:** ligar cada oportunidade a funcionalidades possíveis e ao benefício para o usuário e para o negócio.
**Destino:** FigJam (tabela).

**Tabela:** Oportunidade (HMW agrupados) · Funcionalidades possíveis · Benefício usuário · Benefício negócio · Métrica do brief afetada.

**Passo a passo:** agrupe HMW semelhantes em oportunidades (no exemplo de referência, ~50 HMW viraram ~15 oportunidades), depois liste funcionalidades.
**Pronto quando:** toda oportunidade se liga a ao menos uma métrica do brief.
**Fonte:** Torres (2021).

---

## B3. Priorização

**Objetivo:** decidir o que entra primeiro, com critério explícito.
**Destino:** FigJam.

**Sequência obrigatória**
1. **Matriz impacto x esforço (2x2):** posicione cada oportunidade. Impacto = efeito nas métricas do brief + severidade dos problemas que resolve. Esforço = estimativa validada com dev quando possível.
2. **MoSCoW:** a partir da matriz.
   - Must have → 1º trimestre
   - Should have → 2º trimestre
   - Could have → backlog
   - Won't have → revisitar

**Alternativas** (quando o contexto pedir): Now/Next/Later para roadmaps sem datas; RICE quando houver dados de alcance.

**Regra:** registre o porquê de cada Must have. Priorização sem justificativa é opinião.
**Pronto quando:** toda oportunidade está classificada e os Must have têm justificativa.
**Fontes:** Clegg e Barker (1994); Gothelf e Seiden (2016).

---

## B4. Card sorting e/ou tree testing

**Objetivo:** validar como o usuário agrupa e encontra informação (arquitetura de informação).
**Destino:** Claude Docs (plano) + FigJam (quadro de resultados).

**Escolha**
- **Card sorting aberto:** usuários criam categorias. Use quando a estrutura ainda não existe.
- **Card sorting fechado:** usuários distribuem cards em categorias dadas. Use para validar uma estrutura proposta.
- **Tree testing:** usuários encontram itens numa árvore sem interface. Use para testar navegação.

**Plano:** Objetivo · Público · Ferramenta · Instruções · Cards (15 a 30) · Categorias (fechado) · Perguntas pós-teste ("alguma categoria ficou confusa? como renomearia?").

**Amostra:** card sorting precisa de mais participantes que testes de usabilidade para estabilizar agrupamentos; registre n e a limitação se ficar abaixo do recomendado na fonte.
**Pronto quando:** resultado consolidado e decisão de estrutura registrada.
**Fonte:** Spencer (2009).

---

## B5. Hypothesis statements

**Objetivo:** transformar prioridades em apostas testáveis. Portão da fase.
**Destino:** Claude Docs.

**Formato**
```
Nós acreditamos que [solução]
vai ajudar [quem] a [resultado]
porque [evidência do Discovery].
Saberemos que acertamos quando [métrica do brief] [mudar quanto].
```

**Regras:** 3 a 4 hipóteses, cada uma ligada a um Must have; a evidência cita a origem; a métrica é observável no Concept ou Deliver.

**Exemplos do board de referência:** "criar um itinerário de viagem personalizado (help me choose, journey builder)"; "otimizar a venda integrando gestão de detalhes, conversão e upsell de serviços extras".

**Pronto quando:** cumpre o portão "Hipóteses priorizadas" deste arquivo.
**Fonte:** Gothelf e Seiden (2016).

---
---

# Anexo C — Concept (semanas 6 e 7)

Objetivo da fase: gerar e testar conceitos que respondam às hipóteses priorizadas.

Sumário
1. Journey map as-is e to-be
2. Rascunho de funcionalidades
3. Moodboard
4. Crazy 8's
5. Wireframes mid/hi-fi
6. Teste de usabilidade moderado (4 usuários)

---

## C1. Journey map as-is e to-be

**Objetivo:** mostrar a experiência atual com dados reais e a experiência proposta.
**Destino:** FigJam.

**Linhas do mapa (as-is)**
1. Etapa (fase ampla: Descobrir · Agir · Checkout · Depois)
2. Ações
3. Objetivos e experiência
4. Citações reais de participantes (com ID: "P3")
5. Emoções (curva)
6. Pensamentos e sentimentos
7. Dores
8. Oportunidades
9. Front-end (o que a interface deve oferecer)
10. Backstage (sistemas, APIs, regras de negócio)

**To-be:** mesmas etapas, com as oportunidades Must have aplicadas e a curva emocional esperada. Coloque as duas versões lado a lado.

**Base:** um cenário com a persona revisada (ex.: "Ana quer visitar a família no aniversário da mãe, orçamento apertado").
**Regra:** no as-is, tudo vem do Discovery. Nada inventado.
**Pronto quando:** as-is e to-be lado a lado, cada dor ligada a evidência.
**Fonte:** Kalbach (2020).

---

## C2. Rascunho de funcionalidades

**Objetivo:** listar o que o produto precisa ter para cumprir o to-be.
**Destino:** FigJam.

**Formato:** por etapa da jornada to-be, liste funcionalidades, ligadas à hipótese que atendem.
**Pronto quando:** todo Must have tem funcionalidade correspondente.

---

## C3. Moodboard

**Objetivo:** reunir referências visuais e de padrões de interface por tela.
**Destino:** FigJam.

**Estrutura:** uma coluna por tela ou componente crítico (ex.: busca, date-picker, opções, add-ons, dados do viajante, mapa). Cada referência com uma anotação: o que se aproveita dela.
**Regra:** referência de padrão de interface, não de estética pela estética. Inclua o design system do cliente, se existir.
**Pronto quando:** cada tela crítica tem 3+ referências anotadas.

---

## C4. Crazy 8's

**Objetivo:** gerar variedade de ideias rapidamente antes de convergir.
**Destino:** FigJam (fotos ou desenhos + anotações).

**Passo a passo**
1. Definir o objetivo com um HMW e um cenário.
2. Folha dobrada em 8; 8 ideias em 8 minutos, 1 minuto cada.
3. Com participantes (2+), cada um apresenta; anote as ideias em stickies.
4. Votar e combinar as melhores.

**Pronto quando:** sessão com ao menos 2 participantes, ideias anotadas, escolha registrada.
**Fonte:** Knapp, Zeratsky e Kowitz (2016).

---

## C5. Wireframes mid/hi-fi

**Objetivo:** materializar o conceito escolhido no fluxo completo.
**Destino:** Figma Design.

**Passo a passo**
1. Fluxo da tarefa principal de ponta a ponta (ex.: busca → opções → tarifa → assentos → bagagem → dados → revisão → confirmação).
2. Mid-fi primeiro: estrutura, hierarquia, conteúdo real (nunca lorem ipsum em pontos de decisão como preço).
3. Cada tela anotada com a hipótese que endereça.
4. Protótipo navegável para o teste.

**Pronto quando:** fluxo completo, protótipo navegável, Must have cobertos.
**Fonte:** Cooper et al. (2014).

---

## C6. Teste de usabilidade moderado (4 usuários)

**Objetivo:** validar se o conceito resolve as dores antes da UI final.
**Destino:** Claude Docs (plano e relatório) + FigJam (achados).

**Plano**
```
## Objetivo do teste
## Hipóteses testadas
## Participantes (critério de recrutamento do brief)
## Cenário (contexto da persona)
## Tarefas (3 a 5, com critério de sucesso cada)
## Métricas: sucesso na tarefa, tempo, erros, SEQ por tarefa
## Roteiro: boas-vindas, pensar em voz alta, tarefas, perguntas finais
```

**Amostra:** a metodologia prevê 4. Cinco usuários por rodada encontram a maior parte dos problemas recorrentes (Nielsen e Landauer, 1993); com 4, registre a limitação. O que compensa é iterar: testar, corrigir, testar de novo.

**Relatório:** achado · tarefa · nº de participantes afetados · severidade (0 a 4) · citação · recomendação · ajuste feito.
**Pronto quando:** cumpre o portão "Journey to-be + wireframes testados" deste arquivo.
**Fontes:** Rubin e Chisnell (2008); Nielsen e Landauer (1993).

---
---

# Anexo D — Deliver (semanas 8 e 9)

Objetivo da fase: entregar a UI final validada, o plano de experimento e a documentação.

Sumário
1. UI design final
2. Teste de usabilidade (8 usuários)
3. Plano de teste A/B
4. Documentação final

---

## D1. UI design final

**Objetivo:** aplicar os ajustes do teste do Concept em alta fidelidade.
**Destino:** Figma Design.

**Passo a passo**
1. Partir dos wireframes ajustados.
2. Usar o design system do cliente; se não existir, definir tokens mínimos (cor, tipografia, espaçamento, estados).
3. Cobrir estados: vazio, carregando, erro, sucesso, desabilitado.
4. Verificar acessibilidade: contraste WCAG 2.2 AA, rótulos de campos (leitor de tela), foco visível, alvos de toque.
5. Revisar padrões enganosos: preço total sempre visível, nada pré-selecionado que gere custo, opção gratuita tão visível quanto a paga.

**Pronto quando:** fluxo completo, estados cobertos, checklist de acessibilidade e de padrões enganosos aprovado.
**Fontes:** W3C (2023); Gray et al. (2018); Brignull (2023).

---

## D2. Teste de usabilidade (8 usuários)

**Objetivo:** validar a UI final e medir contra o baseline.
**Destino:** Claude Docs + FigJam.

**Estrutura:** duas rodadas de 4 (testar, ajustar, testar) rendem mais que uma rodada de 8.
**Métricas:** as mesmas do teste do Concept (sucesso, tempo, erros, SEQ) + SUS ao final, para comparar.
**Relatório:** comparação Concept vs Deliver por tarefa, achados novos, ajustes feitos, recomendações pendentes.
**Pronto quando:** 8 participantes, comparação registrada, ajustes aplicados.
**Fontes:** Rubin e Chisnell (2008); Tullis e Albert (2013); Brooke (1996).

---

## D3. Plano de teste A/B

**Objetivo:** definir como validar a solução com tráfego real após o lançamento.
**Destino:** Claude Docs.

**Importante:** A/B exige tráfego real e volume suficiente. Com poucos usuários, entregue o **plano**, não resultados. Registre isso no documento.

**Template**
```
# Plano A/B: [nome]
## Contexto e objetivo
## Hipótese: Nós acreditamos que [mudança] vai [efeito] em [métrica].
## Hipótese nula: a mudança não tem efeito significativo em [métrica].
## Variante A (controle) / Variante B
## Público-alvo (primário e secundário)
## Métrica primária (uma só) e métricas de guarda
## Tamanho de amostra e duração (calculados antes de começar)
## Critério de decisão: significância (p < 0,05) e efeito mínimo relevante
## Riscos e mitigações
## Ferramentas
## Resultados esperados
```

**Erros comuns:** várias métricas primárias, parar o teste ao ver resultado bom, não calcular amostra antes.
**Pronto quando:** todos os campos preenchidos e amostra calculada.
**Fonte:** Kohavi, Tang e Xu (2020).

---

## D4. Documentação final (Doc de visão + recomendações)

**Objetivo:** registrar o projeto para o cliente e como case de portfólio. Portão final.
**Destino:** Claude Docs.

**Estrutura**
```
# [Projeto]: Doc de visão e recomendações
## Resumo (problema, solução, resultado em 5 linhas)
## Contexto e problema
## Métricas de sucesso (do brief) e status
## Processo (fase a fase: técnica → achado → decisão)
## Insights principais
## Hipóteses e como foram validadas
## Solução (telas-chave + justificativa)
## Resultados dos testes (Concept vs Deliver)
## Limitações registradas
## Recomendações e roadmap (Should, Could, A/B)
## Próximos passos
```

**Regra:** cada decisão de design aponta para a evidência que a sustenta.
**Pronto quando:** cumpre o portão "Doc de visão + recomendações" deste arquivo.

---
---

# Anexo E — Fontes oficiais por técnica

Use apenas estas fontes (ou equivalentes: livros e publicações revisadas) para fundamentar decisões de método.

| Técnica | Fonte |
|---|---|
| Processo (Double Diamond) | Design Council. *A Study of the Design Process*, 2005; *Framework for Innovation*, 2019. |
| Entrevista com stakeholders | Goodwin, K. *Designing for the Digital Age*. Wiley, 2009. |
| Pesquisa em geral, desk research | Hall, E. *Just Enough Research*. 2. ed. A Book Apart, 2019. |
| Métricas (HEART) | Rodden, K.; Hutchinson, H.; Fu, X. Measuring the User Experience on a Large Scale. *CHI*, 2010. |
| Proto-persona, hipóteses | Gothelf, J.; Seiden, J. *Lean UX*. 2. ed. O'Reilly, 2016. |
| Personas, design de interação | Cooper, A. et al. *About Face*. 4. ed. Wiley, 2014. |
| Survey, amostras, margem de erro | Sauro, J.; Lewis, J. *Quantifying the User Experience*. 2. ed. Morgan Kaufmann, 2016. |
| Entrevistas | Portigal, S. *Interviewing Users*. Rosenfeld Media, 2013. |
| Saturação em entrevistas | Guest, G.; Bunce, A.; Johnson, L. How Many Interviews Are Enough? *Field Methods*, 18(1), 2006. |
| Jobs to be Done | Christensen, C. et al. *Competing Against Luck*. Harper, 2016. · Ulwick, A. *What Customers Want*. McGraw-Hill, 2005. · Klement, A. *When Coffee and Kale Compete*, 2016. |
| Heurísticas e severidade | Nielsen, J. *Usability Engineering*. Academic Press, 1993. · Nielsen, J.; Mack, R. *Usability Inspection Methods*. Wiley, 1994. |
| Nº de usuários em teste | Nielsen, J.; Landauer, T. A Mathematical Model of the Finding of Usability Problems. *INTERCHI*, 1993. |
| Síntese, afinidade | Holtzblatt, K.; Beyer, H. *Contextual Design*. 2. ed. Morgan Kaufmann, 2017. |
| How Might We | IDEO. *The Field Guide to Human-Centered Design*, 2015. |
| Oportunidades | Torres, T. *Continuous Discovery Habits*. Product Talk, 2021. |
| MoSCoW | Clegg, D.; Barker, R. *Case Method Fast-Track: A RAD Approach*. Addison-Wesley, 1994. |
| Card sorting | Spencer, D. *Card Sorting*. Rosenfeld Media, 2009. |
| Journey map | Kalbach, J. *Mapping Experiences*. 2. ed. O'Reilly, 2020. |
| Crazy 8's | Knapp, J.; Zeratsky, J.; Kowitz, B. *Sprint*. Simon & Schuster, 2016. |
| Teste de usabilidade | Rubin, J.; Chisnell, D. *Handbook of Usability Testing*. 2. ed. Wiley, 2008. |
| Métricas de UX, SUS | Tullis, T.; Albert, B. *Measuring the User Experience*. 2. ed. Morgan Kaufmann, 2013. · Brooke, J. SUS: A Quick and Dirty Usability Scale, 1996. |
| Acessibilidade | W3C. *Web Content Accessibility Guidelines (WCAG) 2.2*, 2023. |
| Padrões enganosos | Gray, C. et al. The Dark (Patterns) Side of UX Design. *CHI*, 2018. · Brignull, H. *Deceptive Patterns*, 2023. |
| Teste A/B | Kohavi, R.; Tang, D.; Xu, Y. *Trustworthy Online Controlled Experiments*. Cambridge University Press, 2020. |