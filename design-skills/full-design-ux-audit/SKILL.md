---
name: full-design-ux-audit
description: Orquestrador único que une todas as skills de Design, UX, Acessibilidade, Interação, Microcopy e Design Systems — além dos MCPs mobile-layout-tester e app-security-check — para executar uma auditoria completa em uma única chamada. Use sempre que o usuário pedir "auditoria completa", "faz todas as verificações", "verifica tudo (UX, UI, acessibilidade, mobile e segurança)", ou quiser revisar um app, site, tela ou repositório por inteiro.
---

# Full Design, UX & App Audit (Skill Unificadora)

Esta skill é o **ponto de entrada único** para rodar todas as verificações de Design, UX, Micro-interações, Acessibilidade, Responsividade e Segurança/Conformidade em um projeto, tela, URL ou código.

Em vez de duplicar regras longas, ela coordena as skills especializadas e os MCPs disponíveis de forma seletiva conforme o tipo de insumo recebido (código, URL, screenshot ou Figma).

---

## Como decidir o que rodar (por tipo de entrada)

1. **Se houver repositório/código local:** rode os Pilares 1 a 6 sobre os componentes/telas + **Pilar 7B (`app-security-check`)**.
2. **Se houver URL rodando ou HTML local:** rode os Pilares 1 a 6 + **Pilar 7A (`mobile-layout-tester`)**.
3. **Se houver apenas imagem/screenshot/mockup ou link do Figma:** rode os Pilares 1 a 6 (carregando `figma-design-to-code` / `design-handoff` se for Figma) e sinalize que os MCPs automatizados dependem de código/URL.
4. **Se houver código + URL:** execute **todos os 7 pilares completos**.

Carregue os `SKILL.md` ou `references/` das skills filhas **apenas quando precisar de critérios profundos** daquele pilar, evitando desperdício de contexto.

---

## Os 7 Pilares de Verificação

### Pilar 1 — Direção Visual, Hierarquia & "Anti-cara de IA"
*Base: `design-fundamentals`, `frontend-design`, `design-elevation`*
- [ ] A informação/métrica principal salta aos olhos em até 3 segundos com hierarquia clara?
- [ ] Todo espaçamento respeita grade de 4pt / 8pt sem valores soltos?
- [ ] A escala tipográfica é intencional e enxuta (idealmente 4 níveis em telas de app, ex.: `72 / 28 / 16 / 13`), com títulos bem ancorados e corpo entre 45–75 caracteres?
- [ ] Há no máximo 1 cor de destaque usada com propósito (sem gradiente roxo clichê, sem cards idênticos genéricos, sem emojis decorativos em títulos e sem *"Bem-vindo de volta"* inútil)?
- [ ] Imagens contextuais usam espaço de forma intencional (*edge-to-edge* quando apropriado) e camadas translúcidas (*glass*) mantêm contraste legível?
- [ ] Tema/luz ambiente faz sentido para o contexto de uso?

### Pilar 2 — Usabilidade, Heurísticas & Leis de UX
*Base: `design-critique` (`references/heuristics-and-laws.md`)*
- [ ] **10 Heurísticas de Nielsen:** visibilidade de status, linguagem do usuário, controle/desfazer, consistência, prevenção de erros, reconhecimento > memória, eficiência, minimalismo, recuperação de erros e ajuda contextual.
- [ ] **10 Leis de UX essenciais:**
  1. **Fitts:** botões principais grandes e perto da zona de toque/ação.
  2. **Hick:** poucas opções simultâneas; uso de *progressive disclosure*.
  3. **Jakob:** padrões familiares em navegação, ícones e formulários.
  4. **Miller:** blocos agrupados (chunks de 3–5/7 itens).
  5. **Proximidade:** itens relacionados agrupados visualmente.
  6. **Von Restorff:** elemento/CTA principal visualmente distinto.
  7. **Zeigarnik:** barras de progresso / etapas restantes visíveis em fluxos longos.
  8. **Limiar de Doherty:** resposta/feedback em `< 400–500ms` (ou skeleton/loader imediato).
  9. **Pico-Fim:** clímax satisfatório e tela final/confirmação bem resolvida.
  10. **Posição Serial:** itens mais importantes no início e fim de listas/barras.
- [ ] **Auditoria de Excise:** há cliques, navegações, modais de confirmação desnecessários ou formulários redundantes que podem virar ação direta + *Undo*?

### Pilar 3 — Acessibilidade (WCAG 2.2 AA)
*Base: `accessibility-audit` / `accessibility-review`*
- [ ] Contraste ≥ `4.5:1` para texto normal e ≥ `3:1` para texto grande/ícones/bordas funcionais.
- [ ] Navegação completa por teclado (`Tab`, `Shift+Tab`, `Enter`, `Esc`) e anel de foco visível (`2px`, ≥ 3:1).
- [ ] Semântica HTML correta (`button`, `a`, `main`, `nav`, landmarks, headings em ordem) e `aria-label` apenas onde necessário.
- [ ] Cor nunca é o único indicador de estado ou erro.
- [ ] Alvos de toque ≥ `44×44px` e layout funcional mesmo com fonte ampliada (`150%–200%`) e `prefers-reduced-motion`.

### Pilar 4 — Interação, Estados & Micro-interações
*Base: `interaction-design` (`references/microinteraction-specimen-catalog.md`)*
- [ ] Todo controle interativo cobre todos os estados necessários: `default`, `hover`, `focus`, `active`, `disabled`, `loading`, `empty`, `error`, `success`.
- [ ] Loaders têm ciclo explícito `enter → loading → done` (sem flicker em respostas <100ms e com resolução clara).
- [ ] Transições de navegação (tab bars) e micro-interações dão feedback imediato (<100ms) sem bloquear toques consecutivos.
- [ ] Gestos (`swipe`, `drag`, `hold`) sempre têm alternativa clicável visível e `Undo`.

### Pilar 5 — UX Writing & Microcopy
*Base: `ux-writing` / `ux-copy`*
- [ ] Voz ativa e CTAs específicos do resultado (*"Salvar alterações"*, nunca *"Enviar"* genérico), com consistência entre botão e toast/confirmação.
- [ ] Mensagens de erro dizem **o que aconteceu + como resolver** sem culpar o usuário.
- [ ] *Empty states* explicam o valor e trazem uma ação clara.

### Pilar 6 — Design System & Consistência Técnica
*Base: `design-systems` / `design-system`, `design-handoff`*
- [ ] Cores, espaçamentos, tipografia, raios e elevação vêm de tokens/variáveis (sem hex/px mágicos duplicados).
- [ ] Variantes e props de componentes seguem nomenclatura consistente e cobrem responsividade.

### Pilar 7 — Verificações Automatizadas via MCP
Execute as ferramentas MCP sempre que os insumos estiverem disponíveis:

#### 7A. Responsividade Mobile & Font Scaling (`mobile-layout-tester`)
- Chame `test_mobile_layout` na URL do projeto usando ao menos `["android-compact", "iphone-15", "pixel-8"]` e `font_scales: [1.0, 1.5]`.
- Verifique:
  - `horizontalOverflowPx == 0`
  - `clippedTextElements` vazio (nenhum texto cortado com fonte 1.5x)
  - `offscreenInteractive` vazio
  - `smallTouchTargets` (`< 44×44px`, Lei de Fitts)
  - `firstContentfulPaint` (Limiar de Doherty ≤ 500ms)

#### 7B. Segurança, LGPD, OWASP & Pré-lançamento (`app-security-check`)
- Chame `verify_app` passando `scan_path` para o diretório do projeto (ou `scan_project`).
- Verifique os 54 requisitos, destacando imediatamente falhas críticas detectadas: `.env`/chaves expostas, segredos hardcoded ou no histórico Git, SQLi, XSS, CORS `*`, cookies sem `HttpOnly`/`Secure`, stack traces expostos, cálculo de preço/quantidade no client, rate limit e páginas legais/LGPD/IA.

---

## Formato de Entrega Consolidado

Apresente o resultado sempre nesta estrutura objetiva:

1. **Resumo Executivo (Placar dos 7 Pilares)** — tabela rápida com status (`OK`, `Atenção`, `Crítico`, `N/A`) por pilar.
2. **Bloqueadores Críticos (P0)** — segurança, acessibilidade bloqueante e quebras mobile (overflow/texto cortado).
3. **Achados por Pilar** — para cada item: `[O que está errado] + [Princípio/Heurística/Requisito] + [Onde está (arquivo/seletor/tela)] + [Correção exata]`.
4. **Plano de Ação Priorizado** — `P0 (corrigir antes de publicar)` → `P1 (alto impacto UX/UI)` → `P2 (polimento)`.
