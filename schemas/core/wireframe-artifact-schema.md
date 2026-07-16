# Schema: core/wireframes/ — Wireframe Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `wireframe-extractor` em `core/wireframes/`.
**Introduzido em:** v1.41.0
**Consumidor primario:** `wireframe-extractor` (escritor); `art-director` (consome como esqueleto a dirigir — pre-condicao HARD); `lens-06-ui-macro` + `lens-31-surfaces` + `lens-05-experience` (leitores quando canonizado); `wave-reviewer` + `spec-reviewer`.
**Skill protocolar:** `skills/wireframe-method/SKILL.md`.

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/wireframes/**/*.md` declara header canonico:

```yaml
---
core_artifact_id: "wireframe-{doc-slug}"        # ex: wireframe-readme, wireframe-home, wireframe-pricing
canonical_topic: "wireframes"                    # fixo (v1.41.0+)
wireframe_doc_kind: "readme | page"
page_id: "{slug-da-pagina} | null"               # so quando wireframe_doc_kind: page
page_kind: "landing | pricing | about | features | contact | app-screen | dashboard | auth | legal | other | null"
client: "{client-id} | null"                     # particao por superficie
enrichment_status: "listed_only | fully_enriched | canonized"
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                     # vira true apos /canonize core/wireframes/
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-06-ui-macro", "lens-31-surfaces", "lens-05-experience"]
consumed_by: ["art-direction"]                   # a art-direction espelha 1:1 estes page_id
canonical_description: "{1-2 linhas densas: o que esta pagina entrega ao usuario}"
---
```

> **NOTE:** especializa `schemas/core/core-artifact-schema.md`. `canonical_topic` fixo em `wireframes`. O wireframe e **deliberadamente cego a estetica** — o `wireframe-method` roda varredura mecanica que rejeita vocabulario estetico (ver invariantes).

## Estrutura canonica da pasta `core/wireframes/`

```
core/wireframes/
├── README.md               # Mapa de paginas + modelo de navegacao (wireframe_doc_kind: readme)
├── {page}.md               # cliente unico: um doc por pagina (wireframe_doc_kind: page)
└── {client}/               # multi-cliente: particao por superficie
    └── {page}.md
```

- **Cliente unico** -> arquivos flat em `core/wireframes/{page}.md`.
- **Multi-cliente** (metadata.applications.frontend.clients com >1) -> `core/wireframes/{client}/{page}.md`.
- O inventario de paginas e capturado no passo 1 do wireframe-method com **gate humano na lista** antes de detalhar.

## Estrutura canonica de um doc de pagina (`{page}.md`)

```markdown
# Wireframe — {Nome da pagina} ({page_id})

**Tipo de pagina:** {page_kind}. **Cliente:** {client}.

## {Nome da secao}  <!-- semeia o namespace de element key `{secao}` para a art-direction -->

{Substancia de conteudo, ZERO estetica:
 - headline: {TEXTO REAL da headline, na linguagem primaria — materializa o phrasebook do product-defense}
 - corpo: {TEXTO REAL do corpo, na linguagem primaria — o que a secao diz}
 - midia: {slot de imagem/video — O QUE mostra, nao COMO}
 - itens/cards: {lista do que se repete (em interface: linhas/widgets/campos)}
 - CTA: {ROTULO REAL da acao (texto) + destino}
 - intencao-estrutural: {OPCIONAL (v1.49.0+) — enum FECHADO: modal | retratil | tooltip | tabs |
   stepper | wizard | drawer | accordion | disclosure | lista | tabela | formulario | paginacao |
   busca-filtro | breadcrumb | toast-area | inline-edit |
   kanban | arrastar-soltar | canvas-de-nos | grade-de-dados | editor-rico | paleta-de-comandos |
   lista-virtualizada | grafico-area | calendario | upload-arquivos (v1.52.0+ — recursos de interacao ricos).
   Hint NAO-VINCULANTE. Sem carousel/slider/marquee/scroll/hover (motion — da art-direction).
   Os intents ricos v1.52.0+ declaram O QUE A SECAO E/COMO SE COMPORTA (arrastar-soltar e estrutura
   de interacao, nao motion; grafico-area e uma regiao que E um grafico, nao a estetica dele)}
 - componentizacao: {OPCIONAL (v1.49.0+) — primitivo | composto | null. Hint NAO-VINCULANTE}}

Em telas de INTERFACE (`page_kind: dashboard|app-screen|auth`), o `## {Nome}` e a REGIAO do shell
(`sidebar`/`topbar`/`canvas`/`table`/`card`/`modal`/`empty-state`...) e o conteudo descreve o que
a regiao contem (itens de navegacao, colunas, campos), ainda ZERO estetica.

## {proxima secao}
...

## Navegacao
{como esta pagina se liga as outras — links de entrada/saida.}
```

## Invariantes verificadas (pelo wireframe-method)

1. **Cego a estetica, nao a estrutura (varredura mecanica bloqueante, slot-scoped em v1.49.0+):** o sweep roda em DUAS etapas. **(1)** Valida os slots estruturais opcionais contra o **whitelist fechado** — `intencao-estrutural` em `modal|retratil|tooltip|tabs|stepper|wizard|drawer|accordion|disclosure|lista|tabela|formulario|paginacao|busca-filtro|breadcrumb|toast-area|inline-edit|kanban|arrastar-soltar|canvas-de-nos|grade-de-dados|editor-rico|paleta-de-comandos|lista-virtualizada|grafico-area|calendario|upload-arquivos` (v1.52.0+ adiciona os 10 ultimos — recursos de interacao ricos) e `componentizacao` em `primitivo|composto|null`; valor fora do enum (incl. `carousel`/`slider`/`marquee`/`scroll`/`hover`, que sao motion) = **bloqueio**. **(2)** So entao roda o grep de vocabulario estetico (`cor|paleta|hex|fonte|tipografia|font|animacao|hover|gradiente|sombra|shadow|parallax|scroll|shader|easing|blur|radius` e similares) = zero acertos, com as linhas dos slots estruturais ja excluidas do escopo. **Motivo tecnico do escopo:** `accordion` contem a substring `cor` e dispararia falso-positivo se o grep varresse o doc inteiro — a validacao por whitelist e exata, o grep e por substring; inverter a ordem quebra o sweep. Wireframe descreve O QUE + COMO SE COMPORTA, nunca COMO SE VE.
2. **Um doc por pagina:** sem consolidar multiplas paginas num arquivo.
3. **Namespace de secao semeado:** cada secao tem nome que vira namespace de element key na art-direction.
4. **Headline aponta para o phrasebook:** quando `core/product-defense/` existe, as headlines referenciam a substancia de copy, nao inventam.
5. **Inventario com gate:** a lista de paginas passou por human-gate antes do detalhamento.
6. **Texto real na linguagem primaria (v1.42.0+, Nivel 3):** headline/corpo/cta sao texto concreto na `product_locales.primary` (ortografia completa, com acentos — a prosa descritiva do doc segue Nivel 2 sem acento). Materializa o phrasebook quando product-defense existe; e adaptavel downstream pelo art-director (origem, nao contrato de forma).
7. **Intencao estrutural NAO-VINCULANTE (v1.49.0+):** os slots `intencao-estrutural` e `componentizacao` sao **hints**, nunca decisoes fechadas — **o wireframe declara intencao estrutural; a lente formaliza, valida ou substitui com justificativa**. A triagem e explicita e obrigatoria nas lentes: **Lente 6 (UI Macro)** tria os padroes de estrutura (Modal/Accordion/Stepper/Wizard/Disclosure e demais valores do enum); **Lente 7 (Components)** tria `primitivo vs composto`. Ambas registram o resultado em `decisions[].structural_intent_triage` (`validated` | `substituted`, com `justification`). Substituir sem justificativa e drift — finding `wireframe_structural_intent_untriaged` severidade `high` no wave-reviewer quando a lente consome wireframes com intencao declarada e nao registra a triagem. Escrever a intencao como decisao fechada inverte a autoridade da modelagem e e anti-padrao. **(v1.52.0+)** os intents ricos (`kanban`, `arrastar-soltar`, `canvas-de-nos`, `grade-de-dados`, `editor-rico`, `paleta-de-comandos`, `lista-virtualizada`, `grafico-area`, `calendario`, `upload-arquivos`) alimentam a triagem normalmente **e** sinalizam a Lente 7 a decisao de biblioteca de interacao (eixos v1.52.0+ do axis-cross: Drag-and-drop toolkit, Node-based canvas library, Data grid, etc.), congelada como ADR no Stack Gate via a skill `experience-stack-protocol`.
