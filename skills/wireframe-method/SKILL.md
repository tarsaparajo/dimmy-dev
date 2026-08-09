---
name: wireframe-method
description: Metodologia canonica da extracao de wireframes — o esqueleto das paginas/telas do produto, um arquivo por pagina, secoes com conteudo puro e ZERO estetica. Consumida internamente pelo agente wireframe-extractor. Preserva a cegueira deliberada a design e o semeio do namespace de element keys para a art-direction.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Wireframe Method — O Esqueleto das Paginas

## O que esta skill produz

Os **wireframes esqueleticos** das paginas e telas do produto, materializados em `core/wireframes/` — um arquivo por pagina, cada um descrevendo as secoes e seu CONTEUDO (headline, corpo, midia, cards, CTA) com ZERO estetica. E o esqueleto que a art-direction veste.

A disciplina central e a **cegueira deliberada a ESTETICA — nao a ESTRUTURA** (v1.49.0+). O wireframe descreve O QUE cada secao entrega e, quando relevante, COMO ela se comporta; nunca COMO ela se ve. Nada de cor, fonte, animacao, layout visual, sombra, gradiente. Essa cegueira e uma virtude: separar o conteudo da estetica permite que a art-direction depois projete a personalidade sobre um esqueleto neutro, em vez de herdar decisoes visuais tomadas por acidente na extracao.

A estrutura de interacao (um conteudo que so faz sentido dentro de um modal, de um accordion, de um stepper) e **declaravel como hint**, porque e substancia do conteudo, nao vestimenta dele. Mas e hint: **o wireframe declara intencao estrutural; a lente formaliza, valida ou substitui com justificativa**. Sem tokens, sem motion, sem excecao.

---

## Contrato de invocacao

O agente `wireframe-extractor` chega com: o briefing; `core/product-vision/` e `core/product-defense/` (quando existem — as fontes das paginas e das headlines); `metadata.yaml#applications.frontend.clients` (para particionar por superficie). O trabalho tem dois passos com um gate entre eles.

---

## Passo 1 — Inventario de paginas (com gate)

Extraia do briefing + product-vision + product-defense a lista de paginas/telas do produto. Considere as superficies declaradas em `applications.frontend.clients` — um produto multi-cliente tem inventarios separados por cliente. Cada pagina ganha: um `page_id` (slug), um `page_kind` (landing, pricing, about, features, contact, app-screen, dashboard, auth, legal, other), e o cliente a que pertence.

**Quando o bloco `applications:` NAO existe (v1.87.0+).** O `render_init.py` documenta, no proprio cabecalho do template, que `product_locales:` e `applications:` sao **removidos integralmente** quando o operador adia a captura no `/init`. Sao duas pecas do mesmo plugin, e a segunda apaga a entrada da primeira. Comportamento canonico:

- **Fallback:** cliente unico, arquivos flat. Nao inventar clientes.
- **Aviso obrigatorio ao operador** quando o inventario de paginas descreve **mais de uma superficie** e o bloco nao existe: *"o inventario sugere N superficies e `metadata.yaml#applications` nao esta declarado; os wireframes saem em cliente unico. Rode `/init` (captura adiada) ou declare o bloco antes de prosseguir."* Ate a v1.86.0 a queda em cliente unico era **silenciosa**, e um produto com clientes genuinamente assimetricos recebia um substrato silenciosamente errado — **o pior modo de falha, porque o resultado parece completo.**

**Terceira forma canonica: substrato unico com assimetria declarada por regiao (v1.87.0+).** Alem de `flat` (um cliente) e `{client}/{page}.md` (varios), existe a forma que a pratica mostrou ser a melhor resposta na maioria dos casos: **um doc por pagina**, com a diferenca entre clientes declarada **por regiao dentro do doc**. A razao e que **a diferenca entre dois clientes costuma ser de PERMISSAO, nao de conteudo** — a mesma tela, com uma regiao a mais ou a menos —, e duplicar N paginas por cliente transforma uma pagina em duas que divergem com o tempo. Escolher entre as tres e decisao do gate de inventario: duplicar quando o conteudo diverge de fato; declarar por regiao quando o que diverge e acesso.

**Gate na lista de paginas.** Antes de detalhar qualquer pagina, o operador aprova o inventario. Isto evita detalhar paginas que nao existem ou esquecer paginas que existem — o inventario e a fundacao.

---

## Passo 2 — Detalhar cada pagina

Para cada pagina aprovada, escreva `core/wireframes/{page}.md` (cliente unico) ou `core/wireframes/{client}/{page}.md` (multi-cliente). A pagina e uma sequencia de secoes (ou de regioes de shell, em telas de interface) ordenadas. Cada uma tem:

- **Nome da secao/regiao** — que semeia o namespace de element key para a art-direction. Em paginas de MARKETING (landing/pricing/about...), a secao narrativa (a secao "hero" gera keys `hero.*`). Em telas de INTERFACE (dashboard/app-screen/auth), a REGIAO do shell (`sidebar`, `topbar`, `canvas`, `table`, `card`, `modal`, `empty-state`... — ver DESIGN_TAXONOMY secao 7). O nome e a fronteira entre o wireframe e a direcao.
- **headline** — o **texto real** da headline, escrito na linguagem primaria do produto (ver "Texto na linguagem primaria" abaixo), derivado do phrasebook `core/product-defense/02-copy-foundations.md` quando existe (nao inventar do zero; materializar a substancia do phrasebook).
- **corpo** — o **texto real** do corpo, na linguagem primaria — o que a secao diz, escrito.
- **midia** — o slot de imagem/video: O QUE mostra, nunca COMO (a estetica da imagem e da art-direction).
- **itens/cards** — o que se repete e quantos (em interface: linhas de tabela, widgets, campos de formulario).
- **cta** — o **rotulo real** da acao (texto) + o destino.
- **intencao-estrutural** (OPCIONAL, v1.49.0+) — o COMO SE COMPORTA da secao, quando o conteudo so faz sentido sob uma estrutura. Valor de um **enum whitelisted FECHADO**: `modal`, `retratil`, `tooltip`, `tabs`, `stepper`, `wizard`, `drawer`, `accordion`, `disclosure`, `lista`, `tabela`, `formulario`, `paginacao`, `busca-filtro`, `breadcrumb`, `toast-area`, `inline-edit`, `kanban`, `arrastar-soltar`, `canvas-de-nos`, `grade-de-dados`, `editor-rico`, `paleta-de-comandos`, `lista-virtualizada`, `grafico-area`, `calendario`, `upload-arquivos` (v1.52.0+ adiciona os 10 ultimos — recursos de interacao ricos que a Lente 7 tria e o Stack Gate materializa via `experience-stack-protocol`). Valor fora do enum = bloqueio. Omitir e o default legitimo — a secao sem estrutura declarada e uma secao cuja estrutura a lente decide do zero.
- **componentizacao** (OPCIONAL, v1.49.0+) — `primitivo | composto | null`. Sinaliza se o que se repete na secao parece um atomo reusavel ou um arranjo de atomos. Nao e a decisao de componentizacao — e o sinal que a Lente 7 tria.

**Exclusoes explicitas do enum (v1.49.0+).** `carousel`, `slider`, `marquee`, `scroll` e `hover` NAO entram — sao vocabulario de **motion**, proibido no wireframe (a fisica do movimento e da art-direction, ver `art-direction-method` camada L3). Banda repetida de conteudo se expressa via `itens/cards` (quantos e o que se repete), nunca via um nome de widget que ja embute movimento. O enum e fechado precisamente para impedir que estrutura vire porta dos fundos da estetica. **(v1.52.0+)** os recursos de interacao ricos (`arrastar-soltar`, `canvas-de-nos`, `grade-de-dados`, etc.) SAO estrutura/comportamento — declaram O QUE A SECAO E (uma secao que E um quadro arrastavel, um canvas de nos, uma grade), nunca a estetica dela; por isso entram no enum. `arrastar-soltar` e estrutura de interacao, nao a animacao do arraste (essa e L3).

E, ao fim, o modelo de **navegacao** — como a pagina/tela se liga as outras.

### A intencao estrutural NAO e vinculante (doutrina v1.49.0+)

O wireframe e **cego a ESTETICA, nao a ESTRUTURA**. Dizer que um conteudo vive num `modal` ou num `accordion` nao e descrever COMO a pagina se ve — e descrever O QUE ela entrega e sob que comportamento o conteudo faz sentido. Cor, fonte, sombra e movimento continuam integralmente proibidos; a estrutura de interacao, nao.

Mas o wireframe **declara intencao estrutural; a lente formaliza, valida ou substitui com justificativa**. Os slots `intencao-estrutural` e `componentizacao` sao **hints nao-vinculantes** — o wireframe registra o que o extrator entendeu do briefing, nao fecha a decisao. Quem decide e a modelagem:

- **Lente 6 (UI Macro)** faz a triagem dos padroes de estrutura (Modal / Accordion / Stepper / Wizard / Disclosure e demais valores do enum): valida a intencao declarada, ou a substitui por outra com justificativa registrada.
- **Lente 7 (Components)** faz a triagem de `primitivo vs composto`: a hierarquia real de componentizacao e decisao da lente, ancorada no design system, nao do wireframe.

Ambas registram o resultado em `decisions[].structural_intent_triage` — `validated` ou `substituted`. **Substituir sem justificativa e drift.** Escrever a intencao como decisao fechada ("a secao E um modal, ponto") inverte a autoridade e e anti-padrao.

### Texto na linguagem primaria (invariante v1.42.0+)

O texto do wireframe (headline, corpo, rotulos de cta) e **texto real e concreto**, nao "intencao" — e e escrito na **linguagem primaria do produto** (`metadata.yaml#product_locales.primary`), porque e a partir dele que a modelagem e a implementacao materializam a copy. O texto e **objeto de primeira classe** (conteudo Nivel 3 — ortografia CORRETA e COMPLETA do locale primario, com acentos e diacriticos; a prosa DESCRITIVA do doc, fora do texto-de-produto, continua Nivel 2 sem acento). Quando `core/product-defense/` existe, o texto materializa o phrasebook (nao inventa uma mensagem nova); sem ele, o wireframe deriva o texto minimo do briefing.

**O texto e origem, nao contrato de forma.** Downstream, o art-director tem autonomia para adaptar a FORMA desse texto (encurtar, reformular, re-hierarquizar) para encaixar na direcao de arte — a MENSAGEM permanece fiel. O wireframe fornece o texto; a art-direction o refina; o implementador usa o texto final da art-direction. Ver a autonomia textual em `art-direction-method`.

---

## Verificacao (a cegueira, mecanicamente imposta)

- **Sweep estetico slot-scoped (bloqueante, v1.49.0+) — em DUAS etapas, nesta ordem:**

  **Etapa 1 — validar os slots estruturais contra o enum.** Extrair do doc as linhas dos slots `intencao-estrutural:` e `componentizacao:`. Cada valor de `intencao-estrutural` deve pertencer ao enum whitelisted fechado (`modal`, `retratil`, `tooltip`, `tabs`, `stepper`, `wizard`, `drawer`, `accordion`, `disclosure`, `lista`, `tabela`, `formulario`, `paginacao`, `busca-filtro`, `breadcrumb`, `toast-area`, `inline-edit`, `kanban`, `arrastar-soltar`, `canvas-de-nos`, `grade-de-dados`, `editor-rico`, `paleta-de-comandos`, `lista-virtualizada`, `grafico-area`, `calendario`, `upload-arquivos`); cada valor de `componentizacao` deve ser `primitivo`, `composto` ou `null`. **Valor fora do enum = bloqueio** — inclusive (e sobretudo) os banidos `carousel`/`slider`/`marquee`/`scroll`/`hover`, que sao motion disfarcado de estrutura.

  **Etapa 2 — rodar o grep estetico no RESTANTE do doc**, com o escopo recortado e por **fronteira de palavra**.

  **Escopo (v1.87.0+) — o que sai ANTES de grepar.** Excluir do texto varrido, nesta ordem: (a) o **bloco de frontmatter inteiro**; (b) as linhas dos slots estruturais (`intencao-estrutural:`, `componentizacao:`); (c) os **nomes canonicos de slot e de campo** (`corpo`, `core_artifact_id`, `core_kind`, `type: core_artifact`, `midia`, `itens`, `cta`). O que sobra e prosa de conteudo — que e o unico lugar onde estetica seria contrabando.

  **Casamento (v1.87.0+) — por fronteira de palavra, nunca substring.** `\bcor\b`, `\bfonte\b`, e assim por diante. Termos: `cor`, `paleta`, `hex`, `fonte`, `tipografia`, `font`, `animacao`, `hover`, `gradiente`, `sombra`, `shadow`, `parallax`, `scroll`, `shader`, `easing`, `blur`, `radius` = zero acertos.

  **Sensibilidade a locale (v1.87.0+).** Em pt-BR, **`fonte` significa origem de dados**. Qualquer produto que leia dados de terceiros tem fontes — com saude, latencia e credenciamento — e nenhuma relacao com tipografia. O termo so conta como acerto quando **qualificado**: `fonte tipografica`, `familia de fonte`, `fonte serifada`. Isolado, nao e acerto.

  **Por que o recorte e o casamento sao obrigatorios, e nao refinamento cosmetico.** Medido num substrato de catorze arquivos: **146 acertos brutos, ZERO reais.** Eles se distribuiam em tres classes, todas falso-positivo por construcao — (1) **estrutural inevitavel**: o proprio schema MANDA o slot de conteudo se chamar `corpo` e os campos de cabecalho se chamarem `core_artifact_id`/`core_kind`/`type: core_artifact`, e todos contem `cor`, de modo que **nenhum wireframe valido podia evita-los**; (2) **homonimo de dominio**: `fonte`; (3) **substring em palavra comum**: `corrija`, `correspondente`, `recorrencia`, `ancorada`, `corrente`, `recorte`, `acervo`, `marco`, e ate o path `core/brand/`. A varredura e declarada **bloqueante** — e a 146 para 0 o agente honesto queima esforco substancial e o desatento carimba. **Nos dois casos ela deixa de ser controle**, e o plugin trata como portao algo que ninguem consegue ler.

  **Motivo da ORDEM (preservado):** `accordion` contem a substring `cor`. Por isso os slots estruturais sao validados PRIMEIRO contra o whitelist (validacao exata, nao substring) e so entao o restante vai ao grep. Inverter a ordem quebra o sweep.

  Um wireframe que descreve estetica falhou no seu unico proposito.
- **Um doc por pagina:** sem consolidar multiplas paginas num arquivo.
- **Namespace semeado:** cada secao tem um nome que serve de namespace de element key.
- **Headline referenciada:** quando `product-defense` existe, as headlines apontam para o phrasebook.
- **Inventario com gate:** a lista de paginas passou por human-gate.

---

## A escrita (leis)

1. **O QUE + COMO SE COMPORTA (estrutura), nunca COMO SE VE (estetica).** Conteudo e estrutura de interacao entram; cor, fonte, sombra, movimento e layout visual, jamais. A estrutura declarada e hint nao-vinculante (v1.49.0+) — a lente formaliza, valida ou substitui com justificativa.
2. **Presente do indicativo, direto.** A secao apresenta, oferece, lista.
3. **Materializar a substancia, nao inventar.** O texto real deriva do phrasebook do product-defense (quando existe); nao se inventa uma mensagem nova.
4. **Um arquivo por pagina.**
5. **Texto na linguagem primaria (Nivel 3).** O texto-de-produto (headline/corpo/cta) e escrito na linguagem primaria do projeto, com ortografia completa. A prosa descritiva do doc (nomes de regiao, notas) segue Nivel 2 (sem acento). O texto e adaptavel downstream pelo art-director — e origem, nao contrato de forma.

---

## Anti-padroes

- **O wireframe estetico:** descrever cor, fonte, animacao — a violacao cardinal.
- **A pagina-monolito:** varias paginas num arquivo so.
- **A copy inventada:** escrever headlines novas em vez de apontar para o product-defense.
- **A secao sem nome:** deixar a art-direction sem o namespace de element key.
- **A intencao vinculante (v1.49.0+):** escrever a estrutura como decisao fechada — "esta secao E um wizard de 3 passos, a Lente 6 implementa" — em vez de hint. O wireframe declara intencao; quem decide e a lente. Inverter essa autoridade rouba da modelagem a triagem que e dela, e transforma um extrator de conteudo em arquiteto de UI por acidente.
- **A estetica contrabandeada via estrutura (v1.49.0+):** usar o slot estrutural como porta dos fundos para o vocabulario proibido — declarar `carousel` (que embute movimento), `scroll`, `hover`, ou anexar ao valor do enum um adjetivo visual ("`modal` suave com sombra", "`accordion` que desliza"). O enum e FECHADO e o valor e atomico exatamente para fechar essa porta: motion e da art-direction (L3), nao do wireframe.

---

## Entrega

Os artefatos ficam em `core/wireframes/` conforme `schemas/core/wireframe-artifact-schema.md`. Ao fim, o agente atualiza o `README.md` (mapa de paginas + navegacao), roda `/brain-map rebuild` e SUGERE seguir para `/art-direction` (que exige estes wireframes) e/ou `/canonize core/wireframes/`. O relatorio ao operador destaca o inventario de paginas e o modelo de navegacao.
