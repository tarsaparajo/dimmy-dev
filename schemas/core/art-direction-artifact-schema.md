# Schema: core/art-direction/ — Front-end Art Direction Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `art-director` em `core/art-direction/`.
**Introduzido em:** v1.41.0
**Consumidor primario:** `art-director` (escritor); `lens-06-ui-macro` + `lens-07-components` + `lens-05-experience` + `lens-31-surfaces` (leitores quando canonizado); `impl-frontend` (surface canonizada -> executor, com contrato de fidelidade); `brand-asset-producer` (consome slots de imagem); `wave-reviewer` + `spec-reviewer`.
**Skill protocolar:** `skills/art-direction-method/SKILL.md` (micro-pipeline em camadas L0-L4) + `_core/DESIGN_PORTAL/` (page-paradigms + motion-archetypes + imagery-archetypes).
**Templates:** `templates/core/art-direction-{readme,page,motion-language}.md`.

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/art-direction/*.md` declara header canonico:

```yaml
---
core_artifact_id: "art-direction-{doc-slug}"   # ex: art-direction-readme, art-direction-paradigm-map, art-direction-page-home
canonical_topic: "art_direction"                # fixo (v1.41.0+)
art_doc_kind: "readme | paradigm_map | page | motion_language | element_keys | image_demand
               | experience_direction | craft_standards"   # image_demand: v1.86.0+;
                                                            # os dois ultimos: v1.148.0+ (camada L0-bis)
page_id: "{slug-da-pagina} | null"              # so quando art_doc_kind: page (casa com o page_id do wireframe)
client: "{client-id} | null"                    # particao por superficie (metadata.applications.frontend.clients)
surface_kind: "marketing | interface | null"   # v1.42.0+ — marketing (site) vs interface (dashboard/app/auth). so em paradigm_map e page
marketing_surface: "present | absent | null"   # v1.87.0+ — so em paradigm_map. INVENTARIO de superficie, decidido no L0.
                                                #   `absent` exige `marketing_surface_rationale` e torna `page-paradigms` +
                                                #   `expression_level` inaplicaveis POR RAZAO REGISTRADA — sem ele, um
                                                #   `expression_level: null` nao distingue "nao se aplica" de "o gate nao rodou"
marketing_surface_rationale: "{texto} | null"  # v1.87.0+ — obrigatorio quando marketing_surface: absent
brand_presence: "quiet | subtle | expressive | null"  # v1.42.0+ — so paginas de interface: quanto da marca transparece (DESIGN_TAXONOMY 5c)
expression_level: "restrained | balanced | authorial | null"  # v1.49.0+ — so paginas de marketing (interface usa brand_presence); decidido no gate L0
layer_progress: "L0 | L1 | L2 | L3 | L4 | complete"  # camada corrente (lido por /design status)
image_mode: "generated | placeholder"           # gate de modo de imagem (decidido no inicio da art-direction)
enrichment_status: "listed_only | fully_enriched | canonized"
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                    # vira true apos /canonize core/art-direction/
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-06-ui-macro", "lens-07-components", "lens-05-experience", "lens-31-surfaces"]
canonical_description: "{1-2 linhas densas: a direcao de arte estabelecida por este doc}"
---
```

> **NOTE:** especializa `schemas/core/core-artifact-schema.md`. `canonical_topic` fixo em `art_direction`. Pre-condicao HARD (verificada pelo `art-direction-method`): exige `core/wireframes/` + `core/brand/03-brand-decisions.md` — sem eles nao ha o que dirigir.

## Estrutura canonica da pasta `core/art-direction/`

```
core/art-direction/
├── README.md               # Visao geral + inventario + modo de imagem + estado das camadas (art_doc_kind: readme)
├── 00-paradigm-map.md      # L0: paradigma de pagina por pagina (spine + excecoes) + referencias de inspiracao
│                           #   interpretadas (art_doc_kind: paradigm_map)
├── _experience-direction.md  # (v1.148.0+) L0-bis — a DIRECAO GERAL de UI/UX nos doze eixos do
│                           #   ART_DIRECTION_CANON §5: hierarquia, tipografia em interface, materiais,
│                           #   DOUTRINA DE ESTADOS, ESTRATEGIA DE RESPONSIVIDADE, iconografia, tema,
│                           #   GRAMATICA DE FORMULARIOS, data-viz (gated), acessibilidade, feedback e
│                           #   wayfinding, som e haptica (opcional). UMA VEZ por projeto — estas decisoes
│                           #   valem para o produto inteiro e, escritas por pagina, DIVERGEM
│                           #   (art_doc_kind: experience_direction)
├── _craft-standards.md     # (v1.148.0+) L0-bis — a especializacao do INTERFACE_CRAFT_CANON para este
│                           #   produto, com a RAZAO quando diverge. Divergir e legitimo; divergir em
│                           #   silencio nao e. (art_doc_kind: craft_standards)
├── _element-keys.md        # Inventario de coerencia: registro de TODO element key + enums de token por secao
│                           #   (art_doc_kind: element_keys) — a fonte de verdade da costura
├── _motion-language.md     # Camada de motion transversal: spine de scroll, transicoes de pagina, preloader,
│                           #   shaders/canvas narrados (art_doc_kind: motion_language)
├── _image-demand.md        # v1.86.0+ — INVENTARIO DE DEMANDA DE IMAGEM: toda imagem que este produto
│                           #   precisa, de onde a demanda veio, e em que estado ela esta. E o registro
│                           #   das imagens APROVADAS E FIXADAS (art_doc_kind: image_demand)
├── pages/                  # Um doc por pagina do wireframe (mesmos page_id)
│   ├── {page}.md           #   L1-L4 por secao: arco da pagina, art-direction milimetrica, tokens por secao,
│   └── ...                 #   motion por secao, adaptacao responsiva multi-tier, resultado inegociavel (art_doc_kind: page)
└── assets/                 # Ativos de imagem gerados (v1.41.0+ — versionados) + sidecars .md
    ├── _asset-treatments.md #   manifesto de tratamento humano (v1.49.0+, lazy — schema asset-treatments-schema.md)
    ├── {slug}.{webp|png}   #   ativo de SLOT DE PAGINA (herdam canonical_topic: art_direction do pai)
    ├── {slug}.md           #   sidecar (schema brand-asset-sidecar-schema.md)
    └── collections/        #   v1.86.0+ — ativos EDITORIAIS/DE PRODUTO, agrupados por conjunto
        └── {set}/          #     um diretorio por conjunto (ex.: `hero-editorial`, `catalogo-avatares`)
            ├── {slug}.{webp|png}
            └── {slug}.md   #     mesmo sidecar; `asset_role` distingue o papel
```

- **`pages/{page}.md` espelha 1:1 as paginas do wireframe** (`core/wireframes/` -> mesmo `page_id`). Multi-cliente: `pages/{client}/{page}.md`.
- **`_element-keys.md` e a autoridade de costura** — todo key aparece la uma vez; toda ocorrencia nos pages referencia identicamente. **(v1.86.0+)** cada entrada declara `key_kind: text | image | container`: sem o discriminador nao havia como saber, do proprio inventario, **quais keys sao slots de imagem** — a informacao existia so espalhada nos blocos `asset_spec` dos docs de pagina, e quem quisesse a lista tinha de varrer as paginas uma a uma. Com ele, o inventario de demanda (`_image-demand.md`) se cruza com a costura por comparacao de conjunto.
- **Telas de interface** (`surface_kind: interface`) decupam por REGIAO de shell (`sidebar`/`topbar`/`canvas`/`table`/`card`/`modal`/`empty-state`...) no lugar de secoes narrativas, e dirigem os ESTADOS (empty/loading/error) como cidadaos de primeira classe. O `brand_presence` decidido no L0 calibra o quanto da marca aparece.

## Estrutura canonica de um doc de pagina (`pages/{page}.md`)

```markdown
# Art Direction — {Nome da pagina} ({page_id})

**Superficie:** {marketing | interface}. **Paradigma/shell:** {herdado do 00-paradigm-map}. **Modo de imagem:** {generated | placeholder}. {se interface: **Brand presence:** {quiet | subtle | expressive}.} {se marketing: **Expression level:** {restrained | balanced | authorial}.}

## Arco da pagina (L1)
{Densidade, espaco negativo, drama de escala tipografica, arco de contraste entre secoes.
 Prosa de diretor de arte. "A pagina respira: hero colossal -> prova densa -> CTA quieto."}

## Secoes (L2-L4)

### {secao} — element key namespace `{secao}`
{L2: narrativa milimetrica de composicao e hierarquia do olho. Element keys nomeados
 (regex `^[a-z][a-z0-9-]*(\.[a-z][a-z0-9-]*)*$`, JAMAIS tags HTML). Descricao de imagem
 por slot (alimenta image-prompt-craft OU vira spec de placeholder fiel).}

```yaml
# tokens da secao (L2) — referenciam reference/semantic de 03-brand-decisions; SEM hex solto
tokens:
  {secao}.{elemento}:
    color: {semantic-token-name}
    type: {semantic-token-name}
    space: {semantic-token-name}
```

```yaml
# spec de asset por slot de imagem (L2, v1.49.0+) — so em image_mode: generated
asset_spec:
  element_key: "{secao}.{slot}"
  format: {webp | png | svg | mp4}   # svg: v1.87.0+ (ativo que precisa de curva; chega por vetorizacao)
  transparency_required: {true | false}
  target_dimensions: "{ex: 1536x1024 | aspect 16:9}"
  video_intent: {none | still_to_video}
                                     # v1.96.0+ — quando `still_to_video`, o slot exige o
                                     #   ciclo de DUAS fases: still aprovada primeiro, video
                                     #   depois (`hooks/generate_video.py`). Ver a fronteira
                                     #   L3-x-video-asset abaixo — confundi-las produz mp4
                                     #   onde caberia CSS, ou promessa de codigo onde so
                                     #   filme entrega.
  vector_required: {true | false}          # v1.87.0+ — o ativo precisa de CURVA, nao de pixel
```

**Texto final (por element key textual):** {o texto do wireframe (linguagem primaria) adaptado
 a direcao de arte — o texto que o implementador usa. A mensagem permanece fiel ao phrasebook;
 a forma e do diretor. Ex.: `hero.manifesto` -> "Texto final aqui".}

**Motion (L3):** {marketing: reveals com easing personality, variantes split-text, stagger, pinned
 scenes narradas. Interface: micro-feedback (hover/press/focus, toasts) + panel-state-transitions
 (skeleton, expansao/colapso), calmo e assinado sutilmente. Vocabulario capability-level, SEM lib.
 Degradacao prefers-reduced-motion declarada.}

**Adaptacao responsiva (L4):** {por tier (wide/medium/compact): o que colapsa/reordena/substitui/escala/oculta-e-revela; deltas de token por tier; transformacao de navegacao (nav persistente -> hamburger/bottom-bar); interacoes touch do compact. Vocabulario capability-level (DESIGN_TAXONOMY secao 8b), SEM breakpoint numerico nem lib.}

**Resultado inegociavel:** {uma frase — o contrato de fidelidade que o implementador persegue.}

## `_image-demand.md` — o inventario de demanda de imagem (v1.86.0+)

**O problema que ele resolve.** Ate a v1.85.0 o unico registro de "que imagens este produto precisa" era o conjunto dos blocos `asset_spec` espalhados pelos docs de pagina — um por slot, sem lugar nenhum que os somasse. Isso cobre a imagem que serve a **uma secao de uma pagina** e nao cobre a classe que existe em quase todo produto: a imagem **editorial ou de produto**, gerada uma vez e **reusada** por varias superficies (o retrato de um artigo, a arte de um card de catalogo, o avatar gerado de um item). Ela nao pertence a um slot; ela pertence ao **conteudo**. Sem inventario, ela nao tem estado, nao tem dono e nao tem como ser declarada aprovada.

**O que ele e.** Um arquivo unico (`art_doc_kind: image_demand`) que enumera toda imagem que o produto precisa — de slot e de conteudo —, de onde a demanda veio, e em que estado ela esta. E o registro do que ja foi **aprovado e fixado**.

```yaml
---
core_artifact_id: "art-direction-image-demand"
canonical_topic: "art_direction"
art_doc_kind: "image_demand"
# ... demais campos do header canonico
---

Corpo: uma tabela unica.

| id | origem | tipo | **media** | conjunto | element_key / referencia | estado | fixado em |
|----|--------|------|-----------|----------|--------------------------|--------|-----------|
| `hero.backdrop` | `wireframe:home#hero` | `page_slot` | `image` | — | `hero.backdrop` | `approved` | 2026-08-09 |
| `hero.cinematic` | `art-direction:home#hero` | `page_slot` | **`video`** | — | `hero.cinematic` | `generated` | — |
| `editorial-lancamento-01` | `briefing:parte-04` | `editorial` | `image` | `hero-editorial` | `secao: lancamentos` | `generated` | — |
| `avatar-arquetipo-01` | `briefing:parte-07` | `product` | `image` | `catalogo-avatares` | `item: arquetipo-01` | `pending` | — |
```

**`origem`** e obrigatoria e diz **quem pediu**: `wireframe:{page}#{secao}` (slot que o wireframe declarou), `art-direction:{page}#{element_key}` (slot que a direcao criou no L2), ou `briefing:{parte}` (demanda de conteudo que o agente identificou lendo o produto). Demanda sem origem e demanda inventada.

**`tipo`** governa onde o ativo vive e como e reusado:

| tipo | o que e | onde materializa | reuso |
|---|---|---|---|
| `page_slot` | imagem de uma secao de uma pagina | `assets/{slug}.{ext}` | uma superficie |
| `editorial` | imagem de conteudo (cabecalho de artigo, arte de secao, ilustracao de tema) | `assets/collections/{set}/` | **N superficies** |
| `product` | imagem que representa um item do produto (card de catalogo, avatar gerado, arte de item) | `assets/collections/{set}/` | **N superficies** |
| `brand` | imagem do brand book | `core/brand/assets/` | transversal |

**`media`** e `image | video`, e a demanda de video entra **no mesmo inventario** — mesmo ciclo de estado, mesma origem obrigatoria, mesmo registro de "aprovado e fixado". Um inventario paralelo so para video produziria duas listas do mesmo produto que divergem no primeiro mes.

**Video e SEMPRE derivado de uma still aprovada** (`still_ref` na linha, ou a linha irma de `media: image` com o mesmo `element_key`). A cadeia inteira de Design produz e aprova o pixel; o video **anima** esse pixel, nao recomeca dele. Uma linha `media: video` sem still aprovada correspondente e demanda mal formada — nao ha o que animar, e gerar do prompt sozinho descarta a aprovacao humana e produz **outra cena**.

**`estado`** e o ciclo de vida, e ele existe para que "aprovada" seja um **fato registrado** e nao uma lembranca:

| estado | significa |
|---|---|
| `pending` | a demanda existe; nao ha ativo |
| `generated` | ha ativo em disco; **nao** passou pelo gate do operador |
| `treatment_pending` | o ativo depende de tratamento humano (ver `_asset-treatments.md`) |
| `approved` | **fixado** — o operador aprovou; o ativo e verdade de produto e pode ser consumido |
| `waived` | a demanda foi dispensada, com razao registrada |

**`fixado em`** e preenchido **so** com `approved`, e a data e a do gate. Um ativo `generated` nunca e entregue ao implementador como final — a mesma regra que ja vale para `treatment_pending`.

**Regra de reuso.** Um ativo `editorial` ou `product` aprovado e **reutilizavel por qualquer superficie**: o `consumed_by[]` do sidecar acumula as superficies que o usam, e a imagem NAO e regerada por superficie nova. Regerar o que ja foi aprovado desfaz o gate do operador e quebra a coerencia da colecao.

**Lazy.** O arquivo so nasce quando ha demanda a registrar. Um produto sem imagem nenhuma nao o materializa.

## Rastreabilidade (obrigatoria — LENS_APPLICATION_PROTOCOL §4)
| Decisao | Ancora de projecao | Trecho literal da substancia |
|---|---|---|
| ... | ... | ... (wireframe / brand-decisions / brand-universe — NUNCA a lente/referencia) |
```

## Invariantes verificadas (pelo art-direction-method)

> **(v1.148.0+) A camada L0-bis e verificada como as demais.** `_experience-direction.md` declara os **doze eixos** do `ART_DIRECTION_CANON` §5 em secao propria (eixo inaplicavel declara a **razao**, nunca omite), com as sete camadas do §3 — inclusive o **resultado inegociavel** e a tabela de rastreabilidade. `_craft-standards.md` cobre a baseline do `INTERFACE_CRAFT_CANON` com a **razao de cada divergencia**. A ausencia da L0-bis significa que o L2 esta decidindo **por pagina** o que e do produto inteiro — e a divergencia so aparece quando duas telas do mesmo produto validam formulario de jeitos diferentes.

1. **Cega a stack:** nomes de lib/framework/propriedade-de-plataforma = zero.
2. **Element keys validos:** regex conforme; nenhum segmento e tag HTML (`div`, `span`, `section`, `h1`...); costura contra `_element-keys.md` byte-identica.
3. **Anti-template:** slugs de arquetipo do DESIGN_PORTAL = zero; toda decisao L0/L3 com ancora "porque desta marca".
4. **Tokens ancorados:** blocos de token referenciam nomes semantic/reference da marca; hex solto = zero.
5. **Fidelidade:** toda secao tem "resultado inegociavel" (o contrato que impl-frontend/impl-reviewer verificam).
6. **Anti-copia de referencia:** nenhuma decisao ancora em referencia de inspiracao do operador sem ordem explicita.
7. **Texto final por element key textual** (v1.42.0+): presente, na linguagem primaria, fiel ao phrasebook na mensagem (forma adaptavel).
8. **Superficie e brand presence** (v1.42.0+): `surface_kind` em toda pagina; `brand_presence` em toda pagina de interface (nunca default); interface decupada por regiao + estados.
9. **Expression level** (v1.49.0+): `expression_level` em toda pagina de marketing, decidido no gate L0 (proposta derivada do espectro de expressividade da marca — nunca default silencioso); o motion do L3 e coerente com o dial (`authorial` = repertorio pleno; `balanced` = reveals + um momento-assinatura; `restrained` = reveals + micro-interacoes). Motion fora do dial e drift.
10. **Spec de asset e tratamento humano** (v1.49.0+): em `image_mode: generated`, todo slot de imagem carrega `asset_spec` completo (`element_key`, `format`, `transparency_required`, `target_dimensions`, `video_intent`). Slot cujo `asset_spec` o gerador **nao cumpre integralmente** — `video_intent: still_to_video`, compositing, ou transparencia recusada mesmo com `--background transparent` — exige entrada OBRIGATORIA no manifesto `assets/_asset-treatments.md` (`schemas/core/asset-treatments-schema.md`), com `instruction` + `target_filename` + `status`. Still crua entregue como final, sem entrada no manifesto, e drift: quem consome asset le o STATUS, e `pending` nao vira codigo.
