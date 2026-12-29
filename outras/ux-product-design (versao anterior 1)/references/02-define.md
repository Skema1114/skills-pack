# Define (semana 5)

Objetivo da fase: converter insights em oportunidades priorizadas e hipóteses testáveis.

Sumário
1. How Might We
2. Mapeamento de oportunidades
3. Priorização
4. Card sorting e/ou tree testing
5. Hypothesis statements

---

## 1. How Might We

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

## 2. Mapeamento de oportunidades

**Objetivo:** ligar cada oportunidade a funcionalidades possíveis e ao benefício para o usuário e para o negócio.
**Destino:** FigJam (tabela).

**Tabela:** Oportunidade (HMW agrupados) · Funcionalidades possíveis · Benefício usuário · Benefício negócio · Métrica do brief afetada.

**Passo a passo:** agrupe HMW semelhantes em oportunidades (no exemplo de referência, ~50 HMW viraram ~15 oportunidades), depois liste funcionalidades.
**Pronto quando:** toda oportunidade se liga a ao menos uma métrica do brief.
**Fonte:** Torres (2021).

---

## 3. Priorização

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

## 4. Card sorting e/ou tree testing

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

## 5. Hypothesis statements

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

**Pronto quando:** cumpre o portão "Hipóteses priorizadas" do SKILL.md.
**Fonte:** Gothelf e Seiden (2016).
