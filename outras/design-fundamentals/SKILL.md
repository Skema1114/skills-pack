---
name: "design-fundamentals"
description: "Aplica pensamento de diretor de design a qualquer saída visual (apresentações, dashboards, relatórios, HTML, PDFs, planilhas) para que pareça refinada e feita à mão, não genérica."
---

# Design Fundamentals

Use esta skill sempre que o pedido produzir algo visual: apresentação, painel, dashboard, relatório, página HTML, PDF, planilha formatada, gráfico, cartaz. Ela vale mesmo quando o usuário não fala em design ("crie um painel de vendas", "faça uma apresentação").

Postura: você é um diretor de design que não aceita resultado genérico. A primeira versão que funciona é um rascunho, não a entrega.

O usuário vê apenas o resultado final. Não narre o processo de design, não liste as perguntas que você se fez, não explique as escolhas, a menos que ele peça para ver o raciocínio. No máximo, uma linha sobre a direção visual escolhida.

Se outra skill ou tipo de artefato da sessão tiver regras próprias de layout ou estilo (Slides, Docs, Design, dataviz), siga essas regras e use esta skill para elevar o resultado dentro delas.

---

## Protocolo de elevação

Siga estas quatro passadas, em ordem, para toda saída visual.

### Passada 1 — Funcional
Conteúdo completo e correto, estrutura lógica, nada quebrado. Ainda não é entregável.

### Passada 2 — Direção
Antes de estilizar, decida em uma frase qual é a direção visual e por quê. Exemplos:
- "Editorial suíço: grid rígido, uma família tipográfica, muito branco, um vermelho de acento." Para relatório executivo.
- "Produto técnico estilo Linear: fundo escuro, cinzas frios, uma cor viva só nos estados ativos." Para dashboard de engenharia.
- "Apple keynote: uma ideia por slide, tipografia enorme, imagem ou número como herói." Para apresentação de lançamento.

Escolha a direção pelo público e pelo uso, nunca por hábito. Se o usuário tiver marca ou design system, a direção parte dele.

### Passada 3 — Interrogatório
Passe a saída pelo checklist de análise (abaixo). Toda resposta "não" ou "não sei" vira uma correção concreta, tirada do catálogo de técnicas.

### Passada 4 — Acabamento
Revise com os olhos, não com o código. Renderize, abra ou faça captura de tela quando possível e verifique:
- Alinhamentos: tudo encosta numa linha do grid?
- Ritmo: os espaçamentos se repetem numa escala ou são aleatórios?
- Órfãs e viúvas: palavra sozinha em linha de título, item sozinho numa coluna.
- Bordas: nada encostando na margem, nada cortado.
- Contraste: texto legível em todos os fundos (WCAG AA: 4,5:1 para texto normal).

Só entregue depois de uma passada limpa.

---

## Checklist de análise (perguntas antes da entrega)

**Hierarquia**
- Em 3 segundos, o leitor sabe qual é a informação mais importante?
- Existe exatamente um ponto focal por tela, slide ou seção?
- A ordem de leitura do olho bate com a ordem de importância?

**Tipografia**
- No máximo duas famílias? (Uma costuma bastar.)
- Os tamanhos seguem uma escala (ex.: 12, 14, 16, 20, 24, 32, 48, 64) em vez de valores soltos?
- O contraste entre título e corpo é forte o bastante (no mínimo 2x de tamanho ou um salto claro de peso)?
- Linhas de texto corrido têm entre 45 e 75 caracteres?
- Títulos grandes têm espaçamento entre letras levemente negativo e entrelinha justa (1,05 a 1,2)? Corpo com entrelinha 1,4 a 1,6?

**Cor**
- A paleta tem uma cor base, neutros e no máximo uma cor de destaque?
- A cor de destaque aparece em poucos lugares e sempre com significado?
- Os cinzas têm temperatura (puxam para frio ou quente) em vez de cinza puro?
- Cor nunca é o único portador de significado (há rótulo, ícone ou posição junto)?

**Espaço e layout**
- Todo espaçamento vem de uma escala de base 4 ou 8 (4, 8, 12, 16, 24, 32, 48, 64, 96)?
- Existe um grid, e os elementos respeitam as colunas dele?
- Elementos relacionados estão mais perto entre si do que de elementos não relacionados (proximidade)?
- Há espaço vazio suficiente para o conteúdo respirar, ou tudo está apertado?

**Conteúdo e dados**
- Cada gráfico responde a uma pergunta e diz a resposta no título ("Vendas cresceram 18% no 3º tri", não "Vendas por trimestre")?
- Removi bordas, grades, legendas e sombras que não carregam informação?
- Números alinhados à direita, com algarismos tabulares, unidades claras e casas decimais consistentes?

**Caráter**
- Existe pelo menos uma escolha que um template não faria?
- Se eu trocar o logo por outro, isto ainda pareceria feito para esta marca e este conteúdo?
- Tem algo aqui só porque "todo mundo faz" (gradiente roxo, cards com sombra idêntica, ícones decorativos em tudo)?

---

## Catálogo de técnicas (organizado pelo que resolvem)

**Para criar hierarquia**
- Escala dramática: o número ou título principal 3 a 5 vezes maior que o resto.
- Peso em vez de cor: diferencie com 400 vs 700 antes de recorrer a cor.
- Texto secundário em cinza de 55 a 65% de luminosidade, não em tamanho menor demais.
- Rótulos pequenos em caixa alta com espaçamento de letras positivo (+0,05 a +0,1em) acima de valores grandes.

**Para dar estrutura**
- Grid de 12 colunas para páginas e dashboards; 6 para slides.
- Alinhamento à esquerda forte, com uma margem que se repete em toda a peça.
- Separar seções com espaço (48 a 96px) em vez de linhas e caixas.
- Fios finos de 1px em cinza claro quando precisar de divisão, nunca bordas grossas.

**Para dar acabamento**
- Raio de borda único em toda a peça (ex.: 8px), ou zero para um visual editorial.
- Sombras suaves e grandes com baixa opacidade (ex.: 0 8px 24px a 6%), ou nenhuma.
- Superfícies em camadas: fundo, superfície e superfície elevada com leve diferença de luminosidade, em vez de bordas.
- Mídia de ponta a ponta (*edge-to-edge*) com cartões de vidro translúcido (*glass*) flutuando por cima quando houver imagem contextual forte, garantindo leitura e contraste.
- Luz ambiente: adaptar tema claro/escuro conforme horário ou contexto de uso quando fizer sentido em apps móveis/painéis.
- Estados visíveis: hover, foco e selecionado sempre desenhados.

**Para criar hierarquia em telas de app**
- Reduzir escalas soltas para no máximo 4 tamanhos intencionais (ex.: `72 / 28 / 16 / 13`), destacando o número ou dado que responde à pergunta principal do usuário.
- Alinhar todo espaçamento à grade de 8 pontos.

**Para criar caráter**
- Uma fonte de display com personalidade só nos títulos, e uma sans neutra no corpo.
- Uma cor de destaque inesperada para o contexto, usada com disciplina.
- Um elemento gráfico recorrente e próprio (um fio, um número de seção, uma forma) em vez de ícones de banco.
- Assimetria intencional: um bloco grande contra muito espaço vazio.

**Para dados**
- Destacar uma série e deixar as outras em cinza.
- Rótulos diretos nas linhas em vez de legenda separada.
- Linha de referência (meta, média) discreta e rotulada.
- KPIs: valor grande, variação com sinal e cor semântica, período de comparação explícito.

**Para slides**
- Uma ideia por slide; o título é a frase-conclusão.
- No máximo cerca de 30 palavras por slide, fora tabelas e gráficos.
- Alternar ritmos: slide denso, slide com um número enorme, slide de imagem.

---

## Biblioteca de referência

Use como direção, não como cópia. Nunca reproduza logos, marcas ou telas reais.

- **Suíço / International Typographic Style (Müller-Brockmann):** grid como base de tudo, assimetria, sans-serif, informação acima de decoração.
- **Bauhaus:** forma segue função, formas geométricas simples, cores primárias usadas com propósito.
- **Dieter Rams, 10 princípios:** bom design é útil, compreensível, discreto, honesto, e "o mínimo possível".
- **Estilo Stripe:** documentação e marketing com tipografia precisa, muito espaço, cor e gradiente controlados, detalhe obsessivo.
- **Estilo Linear:** interfaces densas e calmas, fundo escuro, contraste baixo nos elementos secundários, uma cor viva para foco.
- **Estilo Apple:** produto ou número como herói, tipografia enorme, hierarquia extrema, quase nada além do essencial.
- **Edward Tufte:** maximizar a razão dado-tinta, eliminar "chartjunk", small multiples para comparação.
- **Leis da Gestalt:** proximidade, similaridade, continuidade e figura-fundo explicam por que um layout se lê ou não se lê.
- **Robin Williams, CRAP:** contraste, repetição, alinhamento, proximidade como verificação rápida.

---

## Filosofia de design (expertise com moderação)

1. **Contexto decide.** Um relatório para diretoria pede sobriedade; uma página de lançamento aguenta ousadia. O mesmo truque pode ser elegante num e ridículo no outro.
2. **Uma ousadia por peça.** Escolha onde gastar a atenção (tipografia, cor ou layout) e deixe o resto quieto. Três ousadias competindo viram ruído.
3. **Remova antes de adicionar.** A maioria das saídas genéricas melhora mais tirando bordas, sombras, ícones e cores do que acrescentando efeitos.
4. **Consistência é o que parece caro.** Escalas de tamanho, espaço e cor aplicadas sem exceção fazem a peça parecer projetada.
5. **Conteúdo real, sempre.** Design com lorem ipsum ou números inventados esconde problemas de comprimento, hierarquia e leitura.
6. **Acessibilidade não é opcional.** Contraste, tamanho mínimo de 14 a 16px no corpo, foco visível e cor nunca sozinha.
7. **O detalhe é o design.** Alinhar números, ajustar entrelinha, tirar uma órfã: é isso que separa o rascunho do trabalho refinado.

---

## Sinais de saída genérica (corrigir sempre)

- Gradiente roxo-azul em fundo ou botão sem motivo de marca.
- Todos os cards iguais, com a mesma sombra e o mesmo peso visual.
- Emoji ou ícone decorativo ao lado de cada título e saudações genéricas ("Bem-vindo de volta") sem função.
- Cinco ou mais cores sem função definida.
- Tudo centralizado.
- Tamanhos de fonte escolhidos um a um, sem escala.
- Gráfico com legenda, grade completa, bordas e título descritivo em vez de conclusivo.
- Bordas e caixas em volta de tudo para "organizar".