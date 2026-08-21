# Schema: core/brand/ — Brand Identity Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `brand-designer` em `core/brand/`.
**Introduzido em:** v1.41.0
**Consumidor primario:** `brand-designer` (escritor dos docs 00-04); **`brand-art-director` (escritor de `direction/`, `composition/` e `image-direction.md`, v1.147.0+)**; **`brand-asset-producer` (escritor de `assets/institutional/` e `brand-book/plates/`)**; `lens-24-positioning` + `lens-06-ui-macro` + `lens-29-content` + `lens-05-experience` (leitores quando canonizado); `art-director` (consome `01-brand-universe.md` + `03-brand-decisions.md`); `wave-reviewer` + `spec-reviewer`. **Consumidores de VOZ (v1.147.0+):** `/content`, `/interaction-inventory`, `/offer-design`, `wireframe-extractor`, `impl-*` via `content-writing-protocol`.
**Skill protocolar:** `skills/brand-method/SKILL.md` (a mini-pipeline B0-B7) + **`brand-direction-method`, `brand-composition-method`, `image-direction-method`, `brandbook-method` (v1.147.0+)** + `_core/DESIGN_PORTAL/` (arquetipos-lente + **`ART_DIRECTION_CANON`**).
**Templates:** `templates/core/brand-{readme,brief,universe,logo-brief,decisions,voice,art-direction,composition-grammar,composition-case,image-direction}.md` + `templates/core/brandbook-{plan,plate}.md`.

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/brand/*.md` declara header canonico:

```yaml
---
core_artifact_id: "brand-{doc-slug}"           # ex: brand-readme, brand-brief, brand-universe, brand-logo-brief, brand-decisions
canonical_topic: "brand_identity"               # fixo (v1.41.0+)
brand_doc_kind: "readme | brand_brief | brand_universe | logo_brief | brand_decisions | verification | brand_book
                 | brand_voice | brand_direction | composition_grammar | composition_case | image_direction
                 | brandbook_plan | brandbook_plate"     # os seis ultimos: v1.147.0+
stage_progress: "B0 | B1 | B2 | B3 | B4a | B4b | B4c | B4.5 | B5 | B6 | B7 | complete"
                 # estagio corrente da mini-pipeline (lido por /branding status e /design status)
                 # v1.147.0+: B4 desmembrado em B4a (typography lock), B4b (palette lock), B4c (o resto)
concept_phase: "conceptual | concretization"    # DESIGN_TAXONOMY §1 — documentos conceituais NAO carregam hex/nome-de-fonte
enrichment_status: "listed_only | fully_enriched | canonized"
expressiveness_target: "restrained | balanced | expressive | maximal | null"  # posicao-alvo no espectro (crava no B0)
# v1.147.0+ — locks do B4. Declarados no `03-brand-decisions.md`; lidos como pre-condicao
# HARD por /brand-direction, /brand-composition, /image-direction e /brandbook.
typography_locked: false                        # true apos o gate G5a
palette_locked: false                           # true apos o gate G5b
# v1.147.0+ — so no `brand-book/00-plan.md`. `render` recusa rodar sem ele.
plan_approved: false
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                    # vira true apos /canonize core/brand/
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-24-positioning", "lens-06-ui-macro", "lens-29-content", "lens-05-experience"]
canonical_description: "{1-2 linhas densas: o que este doc de marca estabelece}"
---
```

> **NOTE:** especializa `schemas/core/core-artifact-schema.md`. `canonical_topic` fixo em `brand_identity`. O campo `concept_phase` faz cumprir o principio "conceito precede selecao" (DESIGN_TAXONOMY §1): um doc `concept_phase: conceptual` (B0-B3) com hex ou nome-de-fonte e finding; um doc `concretization` (B4) sem ancoragem no universo aprovado tambem.

## Estrutura canonica da pasta `core/brand/`

```
core/brand/
├── README.md                # Visao geral + inventario + estado da mini-pipeline (brand_doc_kind: readme)
├── 00-brand-brief.md        # Substancia estrategica: valores, publico, postura, arquetipo de marca (persona),
│                            #   big idea candidata, posicao-alvo no espectro (brand_doc_kind: brand_brief; B0; conceptual)
├── 01-brand-universe.md     # Universo conceitual: conceito imagetico, tratamento fotografico, conceito de logo,
│                            #   mundo de cor (SEM hex), carater tipografico (SEM nome de fonte), voice & tone
│                            #   (brand_doc_kind: brand_universe; B2; conceptual)
├── 02-logo-brief.md         # Briefing de logomarca: tipo no espectro de marcas, preferencias do operador,
│                            #   contextos de uso, o-que-NAO-pode; pronto para execucao (brand_doc_kind: logo_brief; B3)
├── 03-brand-decisions.md    # Concretizacao NOMEADA: paleta com hex + regras primary/accent/neutral, tipografia
│                            #   nomeada + fallbacks + drama de escala, spec de direcao de logo, regras de imagem,
│                            #   temperamento de motion (preview p/ art-direction), bloco narrativo de tokens
│                            #   reference->semantic (brand_doc_kind: brand_decisions; B4; concretization)
├── 04-brand-voice.md        # (v1.147.0+) A VOZ OPERACIONAL: quatro eixos com posicao E razao (formalidade,
│                            #   calor, densidade, autoridade), modulacao por canal, lexico de voz, pares
│                            #   certo/errado, e a fronteira model-facing DECLARADA
│                            #   (brand_doc_kind: brand_voice; B7)
├── _verification.md         # Varredura anti-template + costura + rastreabilidade (brand_doc_kind: verification; B5)
├── direction/               # (v1.147.0+) A DIRECAO DE ARTE INSTITUCIONAL — a marca FORA do produto
│   ├── 00-brand-art-direction.md   # os sete eixos do ART_DIRECTION_CANON §4 nas sete camadas do §3
│   │                               #   (brand_doc_kind: brand_direction)
│   └── _references.md              # LAZY — referencias do operador destiladas em ARQUETIPO (nunca copia)
├── composition/             # (v1.147.0+) O SISTEMA DE COMPOSICAO — a geometria que gera as pecas
│   ├── 00-grammar.md        #   unidade, grid, assinatura no sistema, imagem+tipo, cor em superficie,
│   │                        #   principio de escala (brand_doc_kind: composition_grammar)
│   └── cases/{case}.md      #   um doc AUTO-SUFICIENTE por caso de aplicacao, com escala tipografica
│                            #   POR FORMATO (brand_doc_kind: composition_case)
├── image-direction.md       # (v1.147.0+) A DIRECAO DE IMAGEM nos nove eixos em correspondencia LITERAL
│                            #   com o image-prompt-craft + tratamento de pessoas + variacoes por colecao
│                            #   (brand_doc_kind: image_direction)
├── brand-book/              # OPCIONAL — o brand book IMAGETICO (v1.147.0+ — antes eram capitulos .md)
│   ├── 00-plan.md           #   FASE 1: arco + TODAS as laminas por escrito (7 campos cada), sob gate
│   │                        #   bloqueante `plan_approved` (brand_doc_kind: brandbook_plan)
│   └── plates/              #   FASE 2: uma lamina por arquivo
│       ├── plate-NN.md      #     a spec da lamina (brand_doc_kind: brandbook_plate)
│       ├── plate-NN.{webp|png}  # a lamina gerada
│       └── plate-NN-sidecar.md  # proveniencia (schema brand-asset-sidecar-schema.md)
└── assets/                  # Ativos de imagem gerados (v1.41.0+ — versionados no git) + sidecars .md
    ├── _asset-plan.md       #   (v1.147.0+) LAZY — o plano de demanda INSTITUCIONAL, com estado por peca
    │                        #   (pending | generated | treatment_pending | approved | waived).
    │                        #   `approved` e o UNICO que conta como pronto.
    ├── institutional/       #   (v1.147.0+) os ativos do UNIVERSO DA MARCA — reusaveis em qualquer peca
    │   ├── {slug}.{webp|png}
    │   └── {slug}.md        #     sidecar de proveniencia
    ├── {slug}.{webp|png}    #   (compatibilidade: ativos pre-v1.147.0 na raiz de assets/)
    └── {slug}.md
```

> **A fronteira das duas familias de ativo (v1.147.0+).** Os ativos em `core/brand/assets/institutional/` pertencem ao **universo da marca** e sao reusaveis em qualquer peca institucional; os de `core/art-direction/assets/` pertencem a **uma secao de uma pagina do produto**. Confundi-los produz o erro mais comum de acervo: usar no site a imagem feita para o brand book (quase sempre mais simbolica do que a pagina precisa), ou regerar para o brand book uma imagem que ja existia. Pastas, planos de demanda e sidecars distintos, por desenho.

- **Ordem numerica** reflete a sequencia da mini-pipeline; a bifurcacao B1 (direction cards) vive DENTRO do fluxo do `brand-method` e materializa a decisao no `00-brand-brief.md` (a direcao escolhida) + `01-brand-universe.md` (o universo da direcao vencedora) — nao gera arquivo proprio.
- **`03-brand-decisions.md` e o unico doc `concretization`** — o unico que carrega hex e nome de fonte. Tudo antes e conceitual. **(v1.147.0+)** os docs de `direction/`, `composition/` e `image-direction.md` **referenciam os tokens** desse doc; hex solto neles e finding.
- **(v1.147.0+) A ordem de dependencia dentro do tema e HARD em tres pontos:** `direction/` exige `typography_locked` **e** `palette_locked`; `composition/cases/` exige o eixo 4 de `direction/`; `brand-book/plates/` exige `plan_approved` **e** os ativos institucionais que as laminas referenciam em estado `approved`.

## Estrutura canonica de um doc de marca

```markdown
# Brand — {Titulo do documento}

**Estagio:** {B0..B6}. **Fase:** {conceptual | concretization}. **Briefing:** v{X.Y.Z}.

## {secoes narrativas densas conforme o doc}

{Prosa de diretor de branding senior. Presente do indicativo, decisao narrada
nunca oferecida. Cada secao tem uma tese. Conceito antes de selecao. Para o
`03-brand-decisions.md`, blocos de tokens em ```yaml (reference + semantic).}

## Rastreabilidade (obrigatoria — LENS_APPLICATION_PROTOCOL §4)

| Decisao | Ancora de projecao | Trecho literal da substancia |
|---|---|---|
| ... | ... | ... (briefing / product-defense / brand-brief — NUNCA a lente) |
```

## Invariantes verificadas (pelo brand-method, B5)

1. **Conceito precede selecao:** docs `conceptual` sem hex/nome-de-fonte; `03-brand-decisions.md` ancorado no universo `01`.
2. **Anti-template:** slugs de arquetipo do DESIGN_PORTAL = zero no substrato; meta-discurso = zero; toda decisao maior ancorada na substancia (nao na lente).
3. **Costura:** nomes conceituais de cor + enums identicos em todas as ocorrencias.
4. **Nivel 1 do idioma:** nao aplicavel ao conteudo (o brand e conteudo de projeto — Nivel 2/3); mas nomes tecnicos de token em ingles.
5. **Espectro:** `expressiveness_target` cravado no B0 e coerente com as decisoes do B4.
6. **(v1.147.0+) Locks antes da direcao:** `direction/`, `composition/` e `image-direction.md` so existem com `typography_locked: true` e `palette_locked: true`. Sem materia nomeada, o que se escreve nao e direcao — e descricao de sentimento, que ja existe no universo.
7. **(v1.147.0+) Sete camadas na direcao:** todo doc de `direction/` passa as varreduras do `ART_DIRECTION_CANON` §7 — sete camadas presentes, sete eixos com secao propria (ou inaplicabilidade **com razao**), **resultado inegociavel** por caso, e a tabela de rastreabilidade.
8. **(v1.147.0+) Escala por formato:** nenhum `composition_case` reusa a escala tipografica de outro sem declarar que a compartilha e por que. Uma escala unica atravessando 9:16 e 16:9 esta errada em pelo menos um.
9. **(v1.147.0+) Caso com dono:** todo `composition_case` corresponde a um caso declarado no eixo 4 de `direction/`; nenhum caso declarado fica sem doc. **Nos dois sentidos** — caso sem doc e promessa; doc sem caso e artefato que ninguem usa.
10. **(v1.147.0+) Gate de plano:** `brand-book/plates/` so e gerado com `plan_approved: true`. Lamina cujo `asset_ref` aponta ativo em estado diferente de `approved` e invalida.
11. **(v1.147.0+) Voz em eixos, nao em adjetivos:** `04-brand-voice.md` declara os quatro eixos com **posicao e razao**, a modulacao por canal, e a **fronteira model-facing** explicita. Minimo de oito pares certo/errado cobrindo ao menos quatro canais.
