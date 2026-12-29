# Skills de Design, UX, Figma & MCPs

Acervo organizado de **Agent Skills** (formato `SKILL.md` + `references/`, `templates/`, `examples/` e `scripts/`) e **servidores MCP locais** para agentes de IA trabalharem com **Product Design, UX, UI, Acessibilidade, Micro-interações, Design Systems, Figma, Responsividade Mobile e Segurança pré-lançamento**.

> **Resumo do repositório**
> - **49 pastas de skills** distribuídas em 4 categorias (**43 skills únicas** + 6 snapshots marcados como `(versao anterior 1)`).
> - **1 skill orquestradora (`full-design-ux-audit`)** que une todas as verificações de Design, UX, Acessibilidade, Micro-interações, Copy, Tokens e MCPs em uma única chamada.
> - **2 servidores MCP locais** (sem dependências externas de pacotes) em `mcps/`: `app-security-check` e `mobile-layout-tester`.

---

## Estrutura do repositório

```text
.
├── design-skills/   # 11 skills completas (inclui a orquestradora full-design-ux-audit)
├── figma/           # 22 pastas (19 skills únicas + 3 versões anteriores) para MCP e Plugin API
├── outras/          # 9 pastas (6 skills únicas + 3 versões anteriores) — metodologia, UI e motion
├── plugin-design/   # 7 skills enxutas de gatilho rápido
├── mcps/            # 2 servidores MCP locais (stdio JSON-RPC 2.0)
├── LEIA-ME.md       # Índice resumido original
└── README.md        # Esta documentação
```

---

## Skill principal: Auditoria Completa (`full-design-ux-audit`)

Se quiser rodar **todas as verificações de uma vez só** em um projeto, tela, URL ou repositório, use a skill unificadora [`design-skills/full-design-ux-audit/SKILL.md`](design-skills/full-design-ux-audit/SKILL.md).

Ela executa até **7 pilares**, adaptando-se automaticamente aos insumos disponíveis (código, URL, screenshot ou link do Figma):

1. **Direção Visual, Hierarquia & "Anti-cara de IA"** (`design-fundamentals`, `frontend-design`, `design-elevation`): métrica principal em destaque, grid de 8pt, escala tipográfica enxuta (até 4 níveis em apps), imagem *edge-to-edge* + camadas *glass* com leitura, luz ambiente e remoção de clichês (gradiente roxo genérico, emojis decorativos, *"Bem-vindo de volta"* sem função).
2. **Usabilidade, Heurísticas & Leis de UX** (`design-critique`): 10 Heurísticas de Nielsen + 10 Leis de UX (Fitts, Hick, Jakob, Miller, Proximidade, Von Restorff, Zeigarnik, Limiar de Doherty, Pico-Fim, Posição Serial) + auditoria de *excise*.
3. **Acessibilidade WCAG 2.2 AA** (`accessibility-audit`): contraste (4.5:1 / 3:1), teclado e foco visível, semântica HTML/ARIA, alvos de toque ≥ 44×44px, escala de fonte (150%–200%) e `prefers-reduced-motion`.
4. **Interação, Estados & 52 Micro-interações** (`interaction-design` + `references/microinteraction-specimen-catalog.md`): cobertura de estados (`default`, `hover`, `focus`, `active`, `disabled`, `loading`, `empty`, `error`, `success`), ciclo de loaders (`enter → loading → done`), tab bars com parâmetros físicos e micro-interações táteis.
5. **UX Writing & Microcopy** (`ux-writing` / `ux-copy`): voz ativa, CTAs claros, mensagens de erro úteis e *empty states* orientados à ação.
6. **Design System & Tokens** (`design-systems`): consistência de tokens, remoção de valores hardcoded e variantes documentadas.
7. **Verificações Automatizadas via MCP**:
   - **`mobile-layout-tester`**: testa a URL em múltiplos aparelhos Android/iOS e escalas de fonte (`1.0x`, `1.5x`).
   - **`app-security-check`**: varre o repositório e avalia os 54 requisitos de segurança, LGPD, OWASP e pré-lançamento.

### Como chamar

```text
Use a skill full-design-ux-audit e faça todas as verificações neste projeto (ou nesta URL / tela).
```

---

## Catálogo completo das Skills e como usar

> **Dica de uso:** você não precisa decorar comandos. Basta mencionar o tema do trabalho ou citar o nome da skill no prompt. Pastas com `(versao anterior 1)` são snapshots históricos e não precisam ser instaladas junto com as atuais.

### 1. `design-skills/` (11 skills)

| Skill | O que faz | Exemplo de pedido |
| :--- | :--- | :--- |
| **`full-design-ux-audit`** | Orquestradora única dos 7 pilares (UI, UX, WCAG, interações, copy, tokens + MCPs). | *"Rode a `full-design-ux-audit` neste projeto"* |
| **`accessibility-audit`** | Auditoria WCAG 2.2 (níveis A, AA, AAA), teclado, leitor de tela, contraste e templates de relatório. | *"Audite a acessibilidade WCAG desta página"* |
| **`design-critique`** | Crítica estruturada por heurísticas de Nielsen, 10 Leis de UX, postura de produto, IA e *excise*. | *"Critique esta interface com `design-critique`"* |
| **`design-elevation`** | Eleva entregáveis (HTML, dashboards, PPTX, XLSX, PDFs) usando tokens Tailwind e exemplares (Linear, Stripe, Carbon, Polaris). | *"Eleve o visual deste dashboard/relatório"* |
| **`design-ops`** | Design Sprints, processo de handoff, rituais de time, padrões de documentação e Design QA. | *"Monte um checklist de Design QA e handoff"* |
| **`design-systems`** | Criação, auditoria e governança de design systems, tokens, hierarquia e documentação de componentes. | *"Audite ou estruture nosso design system"* |
| **`interaction-design`** | Máquinas de estado, gestos, prevenção de erros e catálogo de 52 micro-interações (16 loaders, 6 tab bars, 30 tiny taps). | *"Desenhe os estados e micro-interações deste fluxo"* |
| **`journey-mapping`** | Mapas de jornada do cliente, *service blueprints*, mapas de experiência e empatia. | *"Crie o service blueprint deste fluxo"* |
| **`ux-research`** | Planejamento de pesquisa, roteiros de entrevista, testes de usabilidade e rubricas de síntese. | *"Monte um roteiro de teste de usabilidade"* |
| **`ux-strategy`** | Análise competitiva, *Jobs to Be Done*, *opportunity mapping*, proposta de valor e métricas de UX. | *"Mapeie oportunidades e JTBD deste produto"* |
| **`ux-writing`** | Redação e auditoria de microcopy (CTAs, erros, *empty states*, onboarding, tom de voz e legibilidade). | *"Revise a microcopy e mensagens de erro"* |

### 2. `figma/` (19 skills únicas + 3 versões anteriores)

| Skill | O que faz | Quando usar |
| :--- | :--- | :--- |
| **`figma-use`** | Guia obrigatório para executar ações via ferramenta MCP `use_figma` (Plugin API). | Sempre antes de criar/editar nós no Figma |
| **`figma-create-new-file`** | Pré-requisito para criar arquivos Figma Design, FigJam ou Slides. | *"Crie um novo arquivo no Figma/FigJam"* |
| **`figma-design-to-code`** | Pré-requisito de `get_design_context` para transformar telas do Figma em código fiel. | *"Implemente esta tela do Figma em código"* |
| **`figma-to-code`** | Converte frames, links ou screenshots do Figma em HTML/CSS ou React com tokens. | *"Converta este frame/print em React"* |
| **`figma-generate-design`** | Constrói ou atualiza telas/modais/dashboards no Figma a partir de código ou descrição. | *"Monte esta página do app no Figma"* |
| **`figma-generate-library`** | Cria coleções de variáveis/tokens, temas light/dark e componentes com variantes no Figma. | *"Gere a biblioteca de tokens/componentes no Figma"* |
| **`figma-code-connect`** | Cria e mantém arquivos `.figma.ts`/`.figma.js` mapeando componentes Figma ↔ código. | *"Configure Code Connect para estes componentes"* |
| **`figma-code-workflows`** | Importa HTML ou projetos locais para Figma (Design layers, Code Layers ou Make). | *"Importe este HTML como layers editáveis no Figma"* |
| **`figma-swiftui`** | Tradução bidirecional SwiftUI ↔ Figma para iOS e iPadOS. | *"Implemente este Figma em SwiftUI"* |
| **`figma-generate-diagram`** | Pré-requisito para gerar fluxogramas, ERDs, sequências e arquiteturas no FigJam. | *"Gere um diagrama de arquitetura no FigJam"* |
| **`figma-use-figjam`** | Padrões específicos para manipular quadros e notas no FigJam via `use_figma`. | *"Organize este fluxo/quadro no FigJam"* |
| **`figma-use-slides`** | Regras de grid, layout e propriedades para apresentações no Figma Slides. | *"Crie um deck no Figma Slides"* |
| **`figma-spec`** | Criação, leitura e revisão de PRDs, RFCs e specs dentro do Figma. | *"Escreva ou revise a spec no Figma"* |
| **`figma-use-motion`** | Cria e edita animações e keyframes no Figma via `use_figma`. | *"Anime este componente no Figma"* |
| **`figma-implement-motion`** | Traduz animações do Figma para código de produção (CSS/Motion/GSAP). | *"Implemente esta animação do Figma no código"* |
| **`figma-3d-transforms`** | Profundidade, perspectiva, rotação 3D e isometria no Figma. | *"Aplique perspectiva 3D neste card no Figma"* |
| **`figma-shaders`** | Pré-requisito para criar ou editar shaders e efeitos procedurais no Figma. | *"Crie um shader procedural no Figma"* |
| **`figma-generative-plugins`** | Pré-requisito para criar ou atualizar plugins generativos no Figma. | *"Crie um plugin generativo para Figma"* |
| **`video-interaction-mapper`** | Extrai frames-chave de gravações de tela (`.mp4`/`.webm`) via scripts Python e cria storyboard no Figma. | *"Mapeie os estados desta gravação de tela no Figma"* |

### 3. `outras/` (6 skills únicas + 3 versões anteriores)

| Skill | O que faz | Exemplo de pedido |
| :--- | :--- | :--- |
| **`ux-product-design`** | Metodologia completa Double Diamond em português (*Discovery, Define, Concept, Deliver*). | *"Conduza este projeto de UX do zero"* |
| **`design-fundamentals`** | Pensamento de diretor de design em português para evitar visual genérico em qualquer saída visual. | *"Aplique direção visual neste painel/HTML/PDF"* |
| **`frontend-design`** | Direção estética, tipografia e layout autoral para UIs web/app (com regras anti-"cara de IA"). | *"Crie uma interface web com identidade própria"* |
| **`brand-guidelines`** | Aplica paleta e tipografia oficiais da Anthropic em artefatos. | *"Formate este material no padrão Anthropic"* |
| **`propulsor-canvas-art`** | Criação de arte visual estática em `.png` e `.pdf` (pôsteres e peças gráficas). | *"Crie um pôster ou peça gráfica em PNG/PDF"* |
| **`remotion-motion-graphics`** | Criação e edição programática de vídeos e motion graphics em React com Remotion. | *"Crie um vídeo animado com Remotion"* |

### 4. `plugin-design/` (7 skills enxutas de gatilho rápido)

| Skill | O que faz | Exemplo de pedido |
| :--- | :--- | :--- |
| **`accessibility-review`** | Checklist rápido WCAG 2.1 AA (contraste, teclado, toque e leitor de tela). | *"Check a11y desta página"* |
| **`design-critique`** | Versão enxuta de crítica rápida (ao instalar globalmente, prefira a versão completa de `design-skills/`). | *"Review this design"* |
| **`design-handoff`** | Gera spec para engenharia (layout, tokens, props, estados, breakpoints e animações). | *"Gere o spec de handoff desta tela"* |
| **`design-system`** | Auditoria rápida de valores hardcoded e nomenclatura em componentes. | *"Procure valores hardcoded neste componente"* |
| **`research-synthesis`** | Sintetiza entrevistas, surveys, tickets e NPS em temas e recomendações. | *"Sintetize estas transcrições de entrevista"* |
| **`user-research`** | Plano rápido de pesquisa, guia de entrevista, survey ou teste de usabilidade. | *"Crie um guia de entrevista com usuários"* |
| **`ux-copy`** | Escrita/revisão rápida de CTAs, mensagens de erro, *empty states* e onboarding. | *"Qual texto usar neste botão/empty state?"* |

---

## Servidores MCP incluídos (`mcps/`)

### 1. `app-security-check` (`mcps/app-security-check/`)
Servidor MCP em **Python 3 (apenas stdlib)** via `stdio` (JSON-RPC 2.0) com **54 requisitos** (Segurança, LGPD, Consumidor, IA/Operação, OWASP Top 10 e Kit Pré-lançamento) e **varredura estática automática**.
- **Ferramentas:**
  - `list_requirements` — lista e filtra os 54 requisitos por categoria ou severidade.
  - `get_requirement` — detalhes e evidência esperada de um item (`1`–`54`).
  - `scan_project` — analisa um diretório de código em busca de `.env`/chaves expostas, segredos hardcoded, arquivos sensíveis no histórico Git, concatenação SQL, sinks de XSS, CORS `*`, cookies inseguros, bypass de TLS, stack traces expostos, leitura de preço no client, lockfiles e documentos legais/LGPD.
  - `verify_app` — consolida avaliação manual + `scan_project` em um relatório pontuado priorizando falhas críticas.
  - `import_security_report` — importa relatório de teste de segurança executado em ambiente próprio/autorizado para evidenciar o item `#36`.
  - `export_checklist` — exporta o checklist completo em Markdown ou JSON.

### 2. `mobile-layout-tester` (`mcps/mobile-layout-tester/`)
Servidor MCP em **Node.js (zero dependências externas)** que controla o **Google Chrome headless via CDP** para testar responsividade mobile real antes do lançamento.
- **Requisitos de sistema:** Node.js 22+ (com `WebSocket` e `fetch` nativos) e Google Chrome/Chromium instalado (ou variável `CHROME_PATH`).
- **Ferramentas:**
  - `list_device_presets` — lista presets Android/iOS (`android-compact`, `iphone-se`, `iphone-15`, `pixel-8`, `iphone-16-pro-max`, `tablet-portrait`) e escalas de fonte (`1.0`, `1.25`, `1.5`, `2.0`).
  - `test_mobile_layout` — executa matriz de aparelhos × escalas de fonte detectando overflow horizontal, textos cortados/estourando container, controles fora da tela, alvos de toque `< 44×44px` (Lei de Fitts) e métricas de carregamento (Limiar de Doherty), com captura opcional de screenshots PNG.
  - `check_single_viewport` — inspeção detalhada de um único viewport customizado.

---

## Como instalar em um ambiente novo

### 1. Instalar as Skills (Antigravity / agentes compatíveis)

Clone o repositório e copie as pastas ativas (excluindo as variantes `(versao anterior 1)` e evitando sobrescrever `design-skills/design-critique` pela versão enxuta de `plugin-design/`) para `~/.agents/skills/`, criando os symlinks em `~/.gemini/skills/`:

```bash
git clone <URL_DO_SEU_REPO> skills-design-ux
cd skills-design-ux

mkdir -p ~/.agents/skills ~/.gemini/skills

# Instala todas as skills únicas (design-skills tem prioridade sobre plugin-design em nomes repetidos)
for dir in plugin-design/* outras/* figma/* design-skills/*; do
  [ -d "$dir" ] || continue
  base="$(basename "$dir")"
  case "$base" in
    *"(versao anterior"*) continue ;;
  esac
  rm -rf "$HOME/.agents/skills/$base"
  cp -r "$dir" "$HOME/.agents/skills/$base"
  ln -sfn "../../.agents/skills/$base" "$HOME/.gemini/skills/$base"
done
```

### 2. Registrar os Servidores MCP

Adicione os servidores abaixo em `~/.gemini/config/mcp_config.json` substituindo `/CAMINHO/PARA/skills-design-ux` pelo caminho absoluto do repositório clonado:

```json
{
  "mcpServers": {
    "app-security-check": {
      "command": "python3",
      "args": [
        "/CAMINHO/PARA/skills-design-ux/mcps/app-security-check/server.py"
      ]
    },
    "mobile-layout-tester": {
      "command": "node",
      "args": [
        "/CAMINHO/PARA/skills-design-ux/mcps/mobile-layout-tester/server.mjs"
      ]
    }
  }
}
```

Se já possuir outros servidores (como `figma`), basta manter as entradas existentes dentro de `"mcpServers"`. No Antigravity CLI, abra uma nova sessão ou execute `/mcp` para recarregar os servidores.

---

## Segurança e transparência do acervo

Auditoria estática realizada em todo o acervo:
- **Zero** padrões de prompt injection, exfiltração ou comandos destrutivos (`curl | bash`, acesso a credenciais ou variáveis privadas).
- Todos os scripts auxiliares usam execução local sem `shell=True` (`ffmpeg`/`ffprobe` no `video-interaction-mapper`, `git log` no `app-security-check`, Chrome headless no `mobile-layout-tester`).
- **Nota sobre atribuição:** a skill de terceiros `figma/figma-to-code/SKILL.md` contém uma sugestão opcional de crédito ao autor original ao finalizar uma tarefa; não traz risco de execução e pode ser editada se preferir respostas sem linha de atribuição.
