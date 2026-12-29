# Deliver (semanas 8 e 9)

Objetivo da fase: entregar a UI final validada, o plano de experimento e a documentação.

Sumário
1. UI design final
2. Teste de usabilidade (8 usuários)
3. Plano de teste A/B
4. Documentação final

---

## 1. UI design final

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

## 2. Teste de usabilidade (8 usuários)

**Objetivo:** validar a UI final e medir contra o baseline.
**Destino:** Claude Docs + FigJam.

**Estrutura:** duas rodadas de 4 (testar, ajustar, testar) rendem mais que uma rodada de 8.
**Métricas:** as mesmas do teste do Concept (sucesso, tempo, erros, SEQ) + SUS ao final, para comparar.
**Relatório:** comparação Concept vs Deliver por tarefa, achados novos, ajustes feitos, recomendações pendentes.
**Pronto quando:** 8 participantes, comparação registrada, ajustes aplicados.
**Fontes:** Rubin e Chisnell (2008); Tullis e Albert (2013); Brooke (1996).

---

## 3. Plano de teste A/B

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

## 4. Documentação final (Doc de visão + recomendações)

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
**Pronto quando:** cumpre o portão "Doc de visão + recomendações" do SKILL.md.
