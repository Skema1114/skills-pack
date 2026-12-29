# Discovery (semanas 1 a 4)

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

## 1. Kickoff e Design Brief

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

## 2. Entender e questionar o problema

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

## 3. Desk research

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

## 4. Análise de competidores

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

## 5. Survey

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

## 6. Entrevistas com usuários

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

## 7. Jobs to be Done

**Objetivo:** descrever o progresso que o usuário quer fazer, independente de solução.
**Destino:** FigJam (tabela).

**Formato job story:** "Quando [situação], quero [motivação], para que [resultado esperado], sem [dor]."

**Tabela:** Job · Necessidade funcional · Necessidade emocional · Dor · Job story.

**Passo a passo:** derive os jobs das entrevistas (não invente), 4 a 6 jobs, cada um ligado a ao menos 2 participantes.
**Pronto quando:** cada job story cita evidência de origem.
**Fontes:** Christensen et al. (2016); Klement (2016); Ulwick (2005).

---

## 8. Análise heurística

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

## 9. Síntese e Insight Deck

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

**Pronto quando:** cumpre o portão "Insight Deck" do SKILL.md.
**Fontes:** Holtzblatt e Beyer (2017); Hall (2019).
