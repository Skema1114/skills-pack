# Concept (semanas 6 e 7)

Objetivo da fase: gerar e testar conceitos que respondam às hipóteses priorizadas.

Sumário
1. Journey map as-is e to-be
2. Rascunho de funcionalidades
3. Moodboard
4. Crazy 8's
5. Wireframes mid/hi-fi
6. Teste de usabilidade moderado (4 usuários)

---

## 1. Journey map as-is e to-be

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

## 2. Rascunho de funcionalidades

**Objetivo:** listar o que o produto precisa ter para cumprir o to-be.
**Destino:** FigJam.

**Formato:** por etapa da jornada to-be, liste funcionalidades, ligadas à hipótese que atendem.
**Pronto quando:** todo Must have tem funcionalidade correspondente.

---

## 3. Moodboard

**Objetivo:** reunir referências visuais e de padrões de interface por tela.
**Destino:** FigJam.

**Estrutura:** uma coluna por tela ou componente crítico (ex.: busca, date-picker, opções, add-ons, dados do viajante, mapa). Cada referência com uma anotação: o que se aproveita dela.
**Regra:** referência de padrão de interface, não de estética pela estética. Inclua o design system do cliente, se existir.
**Pronto quando:** cada tela crítica tem 3+ referências anotadas.

---

## 4. Crazy 8's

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

## 5. Wireframes mid/hi-fi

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

## 6. Teste de usabilidade moderado (4 usuários)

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
**Pronto quando:** cumpre o portão "Journey to-be + wireframes testados" do SKILL.md.
**Fontes:** Rubin e Chisnell (2008); Nielsen e Landauer (1993).
