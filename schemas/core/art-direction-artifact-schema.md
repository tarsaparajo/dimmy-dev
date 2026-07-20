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
art_doc_kind: "readme | paradigm_map | page | motion_language | element_keys"
page_id: "{slug-da-pagina} | null"              # so quando art_doc_kind: page (casa com o page_id do wireframe)
client: "{client-id} | null"                    # particao por superficie (metadata.applications.frontend.clients)
surface_kind: "marketing | interface | null"   # v1.42.0+ — marketing (site) vs interface (dashboard/app/auth). so em paradigm_map e page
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
├── _element-keys.md        # Inventario de coerencia: registro de TODO element key + enums de token por secao
│                           #   (art_doc_kind: element_keys) — a fonte de verdade da costura
├── _motion-language.md     # Camada de motion transversal: spine de scroll, transicoes de pagina, preloader,
│                           #   shaders/canvas narrados (art_doc_kind: motion_language)
├── pages/                  # Um doc por pagina do wireframe (mesmos page_id)
│   ├── {page}.md           #   L1-L4 por secao: arco da pagina, art-direction milimetrica, tokens por secao,
│   └── ...                 #   motion por secao, adaptacao responsiva multi-tier, resultado inegociavel (art_doc_kind: page)
└── assets/                 # Ativos de imagem gerados por secao (v1.41.0+ — versionados) + sidecars .md
    ├── _asset-treatments.md #   manifesto de tratamento humano (v1.49.0+, lazy — schema asset-treatments-schema.md)
    ├── {slug}.{webp|png}   #   (herdam canonical_topic: art_direction do pai)
    └── {slug}.md           #   sidecar (schema brand-asset-sidecar-schema.md)
```

- **`pages/{page}.md` espelha 1:1 as paginas do wireframe** (`core/wireframes/` -> mesmo `page_id`). Multi-cliente: `pages/{client}/{page}.md`.
- **`_element-keys.md` e a autoridade de costura** — todo key aparece la uma vez; toda ocorrencia nos pages referencia identicamente.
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
  format: {webp | png | mp4}
  transparency_required: {true | false}
  target_dimensions: "{ex: 1536x1024 | aspect 16:9}"
  video_intent: {none | still_to_video}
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

## Rastreabilidade (obrigatoria — LENS_APPLICATION_PROTOCOL §4)
| Decisao | Ancora de projecao | Trecho literal da substancia |
|---|---|---|
| ... | ... | ... (wireframe / brand-decisions / brand-universe — NUNCA a lente/referencia) |
```

## Invariantes verificadas (pelo art-direction-method)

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
