# Schema: core/brand/ — Brand Identity Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `brand-designer` em `core/brand/`.
**Introduzido em:** v1.41.0
**Consumidor primario:** `brand-designer` (escritor); `lens-24-positioning` + `lens-06-ui-macro` + `lens-29-content` + `lens-05-experience` (leitores quando canonizado); `art-director` (consome `01-brand-universe.md` + `03-brand-decisions.md`); `brand-asset-producer` (consome universo para prompt-craft); `wave-reviewer` + `spec-reviewer`.
**Skill protocolar:** `skills/brand-method/SKILL.md` (a mini-pipeline B0-B6) + `_core/DESIGN_PORTAL/` (arquetipos-lente).
**Templates:** `templates/core/brand-{readme,brief,universe,logo-brief,decisions}.md`.

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/brand/*.md` declara header canonico:

```yaml
---
core_artifact_id: "brand-{doc-slug}"           # ex: brand-readme, brand-brief, brand-universe, brand-logo-brief, brand-decisions
canonical_topic: "brand_identity"               # fixo (v1.41.0+)
brand_doc_kind: "readme | brand_brief | brand_universe | logo_brief | brand_decisions | verification | brand_book"
stage_progress: "B0 | B1 | B2 | B3 | B4 | B5 | B6 | complete"   # estagio corrente da mini-pipeline (lido por /design status)
concept_phase: "conceptual | concretization"    # DESIGN_TAXONOMY §1 — documentos conceituais NAO carregam hex/nome-de-fonte
enrichment_status: "listed_only | fully_enriched | canonized"
expressiveness_target: "restrained | balanced | expressive | maximal | null"  # posicao-alvo no espectro (crava no B0)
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
├── _verification.md         # Varredura anti-template + costura + rastreabilidade (brand_doc_kind: verification; B5)
├── brand-book/              # OPCIONAL (B6) — capitulos .md do brand book referenciando assets/
│   └── *.md
└── assets/                  # Ativos de imagem gerados (v1.41.0+ — versionados no git) + sidecars .md
    ├── {slug}.{webp|png}    #   (herdam canonical_topic: brand_identity do pai)
    └── {slug}.md            #   sidecar de proveniencia (schema brand-asset-sidecar-schema.md)
```

- **Ordem numerica** reflete a sequencia da mini-pipeline; a bifurcacao B1 (direction cards) vive DENTRO do fluxo do `brand-method` e materializa a decisao no `00-brand-brief.md` (a direcao escolhida) + `01-brand-universe.md` (o universo da direcao vencedora) — nao gera arquivo proprio.
- **`03-brand-decisions.md` e o unico doc `concretization`** — o unico que carrega hex e nome de fonte. Tudo antes e conceitual.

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
