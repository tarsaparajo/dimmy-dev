---
# Template: Saida de Lente
# Localização (trunk): {project-slug}-brain/modeling/wave-{N}/lens-{NN}-{nome}.md
# Localização (branch, v1.7.0+): {project-slug}-brain/modeling/branches/{NNN}-{branch-slug}/wave-{N}/lens-{NN}-{nome}.md (NNN = indice cronologico zero-padded — ver _core/BRANCH_FOLDER_NAMING.md)
# Schema: schemas/modeling/lens-output-schema.md + schemas/modeling/per-lens/lens-{NN}-schema.md
# Anchor format: paths em sources[]/manual_edges[].path/to sao SEMPRE relativos ao Brain root (sem prefixo {slug}-brain/).
id: "lens-{NN}-{nome}"
lens_number: {NN}
lens_name: "{nome}"
wave: {N}
phase: {phase-number}
version: "0.1.0"
project_slug: "{project-slug}"
bounded_contexts_touched: []
last_updated: "{ISO-8601}"
active_track:
  type: "{trunk | branch}"
  branch_slug: "{branch-slug-or-null}"

sources:
  - path: "briefing/briefing.md"
    type: briefing
    description: "Briefing do projeto"
  - path: "modeling/wave-{N}/_dag.md"
    type: dag
    description: "Decision Axes Gate da onda — escopo decidido para os eixos desta lente"

# Famílias de anchor refs por lente (preenchidas conforme aplicável; ver _core/ANCHOR_RESOLUTION_PROTOCOL.md Tabela 1.3):
# - domain_refs[]   (lentes que dependem de Lente 1 - Domain)
# - behavior_refs[] (lentes que dependem de Lente 4 - Behavior)
# - event_refs[]    (lentes que dependem de Lente 11 - Events)
# - data_refs[]     (lentes que dependem de Lente 3 - Data)
# - nfr_refs[]      (lentes que dependem de Lente 17 - Observability / 21 - Harness / 19 - Cost)
# - contract_refs[] (lentes que dependem de Lente 12 - Integrations)
# - adr_refs[]      (lentes que dependem de gates)
# - component_refs[](lentes que dependem de Lente 7 - Components)
# - privacy_refs[]  (lentes que dependem de Lente 28 - Privacy)
# - threat_refs[]   (lentes que dependem de Lente 16 - Risks)

# Decisoes TRANSVERSAIS desta lente (v1.140.0+) — as que valem para um TIPO de fatia.
# Vazio e o default: `decision_axes` local viaja por ancora; ESTAS viajam por lift no SDD.
transversal_decisions: []
# Exemplo:
#   - axis_id: "lens-05.estados-de-ui"
#     statement: "Toda tela declara os seis estados de carregamento."
#     applies_to: { surface: user_surface, condition: null }
#     obligation: "A fatia declara empty/loading/partial/error/success/offline por tela."
#     verifiable_as: acceptance_criterion
#     source_anchor: "modeling/wave-5/lens-05-experience.md#estados-de-ui"
#     waived_for: []

consumers: []                                  # back-filled pelo brain-map

manual_edges: []                               # edges declaradas explicitamente fora de sources/cross_references
# Exemplo:
#   - to: "modeling/wave-2/lens-04-behavior.md#cenario-X"
#     type: depends_on
#     rationale: "esta lente reusa o cenario X como base"
#     target_section: "#cenario-X"

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id de _graph/index.yaml consultado pela skill produtora ANTES do write.
# Sem evidence, wave-reviewer bloqueia (categoria graph_evidence_missing, severidade critical).
evidence:
  graph_snapshot:
    run_id: "{ULID|UUID do run_id de _graph/index.yaml}"
    consulted_at: "{ISO-8601}"
    stale_at_read: false                       # true se /brain-map check reportou diff e usuario optou prosseguir
---

# {Nome da Lente}

## 1. Resumo Executivo

**Pertinencia:** <!-- por que esta lente e pertinente ao projeto -->

**Eixos recebidos do DAG:** <!-- lista referenciando _dag.md#lens-{NN} (eixos sao decididos pelo DAG, nao pela lente — Princípio 12) -->

**Eixos nao pertinentes:** <!-- eixos ignorados com justificativa -->

**Decisoes principais:** <!-- decisoes-chave tomadas nesta lente, dentro do escopo dos eixos decididos -->

## 2. Eixos Decididos pelo DAG (read-only mirror de _dag.md)

<!-- Para cada eixo recebido do _dag.md desta onda: identificador, escolha registrada no DAG, instanciação concreta na lente -->

## 2.5 Consulta Canonica e Provenance (v1.73.0+)

<!--
  Registro da consulta obrigatoria ao portal canonico (passo 4.6). Schema:
  `schemas/modeling/lens-output-schema.md` §2.5 + regras 14-16.

  REGRA 14 — `axis_combination_coherence` so carrega veredito quando AMBAS as
  consultas tem `outcome: modeled`. Qualquer `deferred` ⇒ `not_evaluated`.
  REGRA 15 — todo `deferred` carrega `failed_absolute_path` (o path ABSOLUTO
  tentado). Sem ele a afirmacao de inexistencia nao e falseavel.
-->

```yaml
decisions:
  - decision_type: portal_consultation
    taxonomy_practices_applied: []
    axis_combination_coherence: coherent | acceptable | antipattern | invalid_override | not_evaluated
    archetype_identified: null
    premature_detection_outcome: null
    antipattern_override_rationale: null
    portal_taxonomy_version: null
    portal_axis_cross_version: null

provenance:
  consults_canonical:
    - to: "{plugin_root}/_core/MODELING_PORTAL/core/lens-{NN}-{slug}/taxonomy.md"
      consultation_kind: lens_portal_taxonomy
      outcome: modeled
      failed_absolute_path: null
      portal_version_at_consultation: null
    - to: "{plugin_root}/_core/MODELING_PORTAL/core/lens-{NN}-{slug}/axis-cross.md"
      consultation_kind: lens_portal_axis_cross
      outcome: modeled
      failed_absolute_path: null
      portal_version_at_consultation: null
```

## 3. Modelagem Detalhada

<!-- Conteudo especifico da lente conforme schema per-lens -->

## 4. Fluxo de Dados neste Nivel

<!-- Como fluxo de dados e tratado no nivel de granularidade desta lente -->

## 5. Referencias Cruzadas

### Alimenta
<!-- Lentes e artefatos que esta modelagem alimenta — relação inversa de "depende de" -->

### Depende de
<!-- Lentes e artefatos dos quais esta modelagem depende -->

### Tensoes
<!-- Tensoes com outras lentes e como resolver -->

## 6. Lacunas Detectadas

<!-- Lacunas que devem ser devolvidas a ondas anteriores -->
<!-- severity: blocking | important | minor -->
