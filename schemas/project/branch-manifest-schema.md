# Schema: Branch Manifest (Evolution Branch)

**Tipo:** Schema de saida estruturada
**Consumidores:** evolving-router, evolving-feature, briefing-ingest, sdd-slice, sdd-planner, gap-radar, wave-reviewer, spec-reviewer, decision-axes-gate, architecture-gate, stack-gate
**Fase:** Evolving
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real, onde `NNN` e o indice cronologico zero-padded da branch (3 digitos). O `branch_slug` canonico (sem prefixo) continua sendo a identidade em manifestos, anchors, grafo e identidades. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Descricao

O branch-manifest e o artefato de rastreamento de uma evolution branch — uma pista paralela de evolucao do produto. Cada branch representa uma demanda (feature nova, nova superficie, refinamento, ajuste estrategico, correcao com propagacao) que precisa de seu proprio briefing escopado, ciclo de modelagem, decisoes de gate (DAG, Architecture, Stack), specs, e rastreabilidade ponta a ponta.

A partir de v0.4.0, branches tem **pista paralela completa**: alem de `briefing/branches/{slug}/`, existem `modeling/branches/{slug}/`, `gates/branches/{slug}/`, `reviews/branches/{slug}/`, `sdd/branches/{slug}/`, e `specs/branches/{slug}/`. Cada pasta da branch e **esparsa** — so contem o que a branch tocou; o que nao foi tocado e lido por fallback do trunk (canonico).

O manifesto NAO contem conteudo de briefing — esse vive em `branch-briefing.md` ao lado. O manifesto contem metadata, tracking de impacto, status de remodelagem por lente, status de gate (extend/reopen), divergencias canonicas detectadas, e rastreabilidade SDD.

---

## Localizacao

```
{slug}-brain/briefing/branches/{branch-slug}/branch-manifest.md
```

---

## Estrutura

### Frontmatter

```yaml
---
id: "branch-{slug}"
title: string                              # titulo descritivo (ex: "App mobile iOS/Android")
type: feature | new_surface | refinement | strategic_adjustment | correction_with_propagation
status: briefing | routing | modeling | sdd | implementing | propagating | merged | abandoned
# NOTA (v1.66.0 — Evolving 360): `implementing` e `propagating` passam a ser ESCRITOS de fato
# (fechando enum_value_no_writer da Categoria Y, antes um rotulo reservado-e-isento da v1.65.0):
#   - `implementing`: escrito pelo `impl-orchestrator` quando a PRIMEIRA task da branch inicia
#     (impl-orchestrator.md — transicao sdd -> implementing na branch ativa).
#   - `propagating`: escrito pelo `evolving-feature` ao entrar na fase de propagacao do ripple
#     (Camada 1.5 transversal + camadas Brain->codigo) antes do merge (evolving-feature.md).
# Fluxo pleno: briefing -> routing -> modeling -> sdd -> implementing -> propagating -> merged|abandoned.
# `evolving-router` continua escrevendo briefing/routing/modeling/sdd + merged/abandoned.
route: null | A | B | C | D | E | F        # preenchida pelo evolving-router apos briefing pronto (F = re-run transversal, v1.66.0+)
created_at: "{ISO-8601}"
merged_at: null | "{ISO-8601}"
abandoned_at: null | "{ISO-8601}"
created_by: user                           # sempre human-gate na criacao

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                                   # briefing trunk + ADRs canonicos potencialmente afetados
  - path: string
    type: briefing | adr | other
    description: string
consumers: []                              # back-filled pelo brain-map — branch-briefing, lentes remodeladas, gates da branch, specs da branch
manual_edges: []                           # edges declaradas explicitamente — invalidates de ADRs do trunk, supersedes etc.
# Cada manual_edge (sincronizado com canonical_divergences.adr_invalidations[]):
#   - to: "gates/architecture/adr-NNN-*.md"
#     type: invalidates
#     rationale: "branch decide microservicos por requisito de escalabilidade isolada"
#     target_section: null
---
```

> **Nota sobre o grafo.** O manifest da branch e no central no grafo: declara `invalidates` para ADRs canonicos via `manual_edges` (espelhado em `canonical_divergences.adr_invalidations[]`). O `brain-map` materializa esses edges com severity `critical` no index.

### Corpo

#### 1. Origem

```yaml
origin:
  source: user_request | implementation_discovery | qa_finding | external_change
  description: string                      # por que esta branch existe — declaracao explicita do proposito
  origin_ref: null | string                # ref ao artefato que originou (ex: task que revelou a lacuna)
intent:
  purpose: extend | adjust | replace | correct_propagated  # intencionalidade declarada da branch
  scope_statement: string                  # o que ESTA dentro do escopo desta branch
  out_of_scope: string[]                   # o que esta declaradamente FORA do escopo
  i18n_targets: string[]                   # OPCIONAL (v1.0.0+) — locales BCP-47 adicionados/alterados por esta branch
                                           # Obrigatorio quando branch_slug casa com pattern `^i18n-.*` (preenchido pelo evolving-router)
                                           # Em outras branches: omitir ou array vazio
                                           # Consumido por: spec-reviewer (drift `high` se spec adiciona locale fora desta lista),
                                           # evolving-router (propagacao ao merge para metadata.product_locales.supported[])
  applications_in_scope:                   # OBRIGATORIO em v1.2.0+ (P18 — Particao por aplicacao e cliente).
                                           # Declara explicitamente quais aplicacoes (e clientes, quando aplicavel) esta branch toca.
                                           # Apenas aplicacoes/clientes listados aqui podem ter modelagem/spec gravada na branch.
                                           # Toque fora desta lista = application_scope_drift (severidade critical em spec-reviewer e wave-reviewer).
                                           # Em branches mistas (backend + frontend + i18n), listar tudo aqui.
                                           # Consumido por: spec-reviewer, wave-reviewer, sdd-slice, evolving-router, agentes de lente Grupo B/C.
    backend:                               # array de service ids do metadata.applications.backend.services[]
      - "<service-id>"                     # ex.: "api-core", "payments-service", "monolith"
    frontend:                              # array de client ids do metadata.applications.frontend.clients[]
      - "<client-id>"                      # ex.: "web", "mobile", "extension"
    services:                              # array de worker ids do metadata.applications.services.workers[]
      - "<worker-id>"                      # ex.: "event-processor"
```

> **Por que `intent`:** consumido pelo `spec-reviewer` (categoria `branch_intent_drift`) e pelo `wave-reviewer` para verificar se artefatos da branch cumprem a intencionalidade declarada. Sem isso, o revisor nao tem como medir desvio.

> **Por que `i18n_targets` (v1.0.0+):** branches `i18n-*` podem adicionar **um ou multiplos locales numa unica expansao**. O campo materializa a lista BCP-47 de locales-alvo da branch (ex.: `["es-ES", "fr-FR", "de-DE"]` em uma expansao tripla). O `spec-reviewer` usa a lista para detectar specs que tocam locale nao-declarado (drift `high`); o `evolving-router` propaga a lista para `metadata.product_locales.supported[]` ao merge.

#### 2. Escopo de Impacto

Preenchido pelo `evolving-router` apos o briefing da branch estar pronto e a rota ter sido classificada.

```yaml
impact:
  touches_briefing_global: boolean         # precisa propagar para o consolidado?
  briefing_global_sections_affected:       # quais secoes do consolidado mudam
    - section: string                      # ex: "2. Dominios e Bounded Contexts"
      propagation_strategy: append | extend | replace
      description: string                  # o que muda nessa secao

  touches_modeling: boolean
  lenses_to_remodel:
    - lens: integer                        # numero da lente (1-31)
      wave: integer                        # onda (0-8)
      phase: 1 | 2                         # fase afetada
      status: pending | in_progress | complete
      reason: string                       # o que muda nessa lente por causa desta branch
      branch_path: string                  # path resolvido: modeling/branches/{slug}/wave-N/lens-NN-*.md

  waves_with_dag:                          # ondas para as quais a branch tem DAG proprio
    - wave: integer
      reason: string                       # por que esta onda precisa DAG na branch
      mode: independent | derived_from_trunk  # eixos novos vs eixos reabertos do trunk
      status: pending | in_progress | complete
      branch_path: string                  # modeling/branches/{slug}/wave-N/_dag.md

  gates_affected:
    - gate: architecture | stack
      mode: reopen | extend                # reopen: invalida ADRs existentes. extend: adiciona decisoes novas sem invalidar existentes
      reason: string                       # por que o gate e afetado
      status: pending | reopened | extended | resolved
      adr_refs: string[]                   # refs aos ADRs criados (gates/branches/{slug}/{gate}/adr-NNN-*.md)
      mode_doc_ref: string                 # ref ao _mode.md (gates/branches/{slug}/{gate}/_mode.md)

  transversal_reruns:                      # v1.66.0+ (Evolving 360) — capacidades transversais/da fase de briefing
                                           # re-executadas por esta branch (rebrand, re-scan de seguranca, re-harness,
                                           # re-architecture-vision, deepen, etc). Preenchido pelo evolving-router
                                           # (deteccao de superficie transversal, Rota F) + evolving-feature (ripple Camada 1.6).
                                           # Enforcement: quando um re-run muda a postura canonica, a lente consumidora do core/{cap}/
                                           # deve declarar o consumo — coberto pela categoria EXISTENTE canonical_core_consumption do
                                           # wave-reviewer. E consumido pela propria capacidade transversal ao re-rodar em contexto de
                                           # branch (monta o contexto holistico, ACTIVE_TRACK_RESOLUTION.md#49).
    - capability: security | harness | system-planes | data-vision | devops | compliance | architecture-vision | brand | product-defense | solution-design | component-orchestration | deepen | completeness-audit | product-vision
                                           # v1.70.0+: `compliance` (Rota F do evolving-router re-roda `/compliance`).
                                           # Sem ele, um re-run da postura regulatoria nao podia ser registrado e o guard
                                           # `branch_canonization_desync` (v1.69.0+) nunca via re-run de compliance.
      trigger: string                      # a superficie que a branch tocou que exige o re-run
                                           # (ex.: "nova rota de pagamento -> re-scan de seguranca")
      mode: overwrite_refresh | dated_round  # refresh in-place do core/{cap}/ (posture designers) vs
                                           # nova rodada datada (tribunais/council/solution-design/completeness-audit)
      status: pending | in_progress | complete
      round_ref: null | string             # path do artefato/rodada produzida (core/{cap}/... ou core/{cap}/{run}/)
      track_origin: string                 # branch_slug que originou o re-run (para reconciliacao pos-merge do core/ global)
      canonized_in_branch: false           # v1.69.0+ (Canonize 360) — true quando `/canonize` rodou NESTA branch sobre o
                                           # substrato. O artefato core/{cap}/ continua GLOBAL; o que e track-aware e o
                                           # APONTAMENTO (bloco "Apontamento Canonico" no briefing da track ativa).
                                           # Escrito por `/canonize` quando active_track.type = branch.
      canonical_anchors: []                # v1.69.0+ — os paths gravados pelo `/canonize` nesta branch, no formato
                                           # `briefing/branches/{NNN}-{slug}/...#secao` (branch-briefing.md ou suas parts/).
                                           # Track e DERIVADA do path (prefixo branches/), nunca um campo proprio.
                                           # Registro historico do que a branch gravou — NAO reescrito na promocao.
      canonization_promotion: null | pending | promoted | reverted
                                           # v1.69.0+ — estado da reconciliacao do apontamento no fecho da branch.
                                           # `pending` escrito por `/canonize` junto com canonized_in_branch;
                                           # `promoted` (bloco promovido ao trunk, anchors de branch trocados por anchors
                                           # de trunk) ou `reverted` (apontamento desfeito; o substrato permanece
                                           # materializado e global) escritos pelo `evolving-router` (§8.1bis no merge,
                                           # §8.3 no abandono). `null` quando canonized_in_branch: false.
      required_changes:                    # v1.66.0+ (E6) — o ripple Brain->codigo: o que precisa mudar para encaixar a peca.
                                           # A capacidade transversal NAO le codigo cru; usa o retrato do grafo/tasks
                                           # (implementation_record.files_touched[]/wiring_materialized[] + gap-radar brain_code_alignment).
        - target: brain | code             # onde a mudanca cai
          anchor: string                   # path/ancora afetada (spec, lente, {slug}-app/subpasta)
          change: string                   # descricao da mudanca requerida ("para encaixar X, alterar Y")
          disposition: route_to_sdd | defer  # vira spec/task via SDD, ou registra em roadmap/deferred_work

  design_affected:                         # v1.126.0+ — as PAGINAS / ELEMENT KEYS do
                                           #   substrato de design que citam vocabulario
                                           #   revogado por esta evolucao.
    - artifact: string                     #   core/wireframes/... | core/art-direction/...
      element_keys: [string]               #   as chaves afetadas
      revoked_by: string                   #   a decisao/ADR que as revogou
      replaced_by: string | null           #   O QUE OCUPA O LUGAR. Um elemento que sai
                                           #   deixa ORFAOS — token declarado, requisito de
                                           #   acessibilidade, ordem de leitura. Medido: o
                                           #   requisito "e um grupo operavel por teclado"
                                           #   sobreviveu ao controle removido e, mantido,
                                           #   teria produzido o DEFEITO INVERSO: dar
                                           #   affordance de controle a um texto
                                           #   informativo, o que MENTE SOBRE
                                           #   INTERATIVIDADE exatamente para quem usa
                                           #   teclado ou leitor de tela.
  # v1.126.0 — por que o design entra na cascata.
  #
  # A classificacao de impacto cobria `briefing`, `gates`, `modeling`, `sdd`,
  # `code`. As pastas de design entram no fluxo por `/canonize` (uma vez, PARA
  # CIMA) e **nunca recebiam propagacao de volta**. Medido: uma decisao de
  # produto atravessou briefing, gate, conformidade e lentes — e o substrato de
  # design **ainda especificava o elemento que a decisao existia para
  # eliminar**, nomeado, tokenizado, com estados de foco, em TRES arquivos.
  # **Quem implementasse a partir do design construiria exatamente a coisa
  # proibida** — e o `art_direction_fidelity_gap` nao pegaria, porque a direcao
  # de arte estava internamente COERENTE (com a decisao revogada): *a
  # fidelidade estaria perfeita e o produto estaria errado*.
  #
  # E o design e **a camada mais proxima do implementador e a mais literal**:
  # uma element key nomeada com token e estado e praticamente pseudo-codigo.
  # *Uma lente em drift produz um modelo confuso; um wireframe em drift produz
  # o botao errado.*
  core_artifacts_affected:                 # v1.66.0+ — substratos core/ que esta branch impacta (mesmo sem re-run completo)
    - core_topic: string                   # ex.: "security", "brand", "architecture-vision"
      relation: reruns | consumes | invalidates_assumption
      note: string

canonical_divergences:                     # divergencias detectadas em relacao ao trunk canonico
  adr_invalidations:                       # ADRs do trunk invalidados por reopen
    - trunk_adr_ref: string                # gates/architecture/adr-NNN-*.md
      branch_revision_adr_ref: string      # gates/branches/{slug}/architecture/adr-NNN-revision-*.md
      severity: critical
      human_gate_etapa_1: string           # ISO-8601 da etapa 1
      human_gate_etapa_2: string           # ISO-8601 da etapa 2
      user_justification: string           # justificativa registrada
  dag_axis_reopened:                       # eixos do DAG do trunk reabertos
    - lens: integer
      wave: integer
      axis_name: string
      trunk_choice: string
      branch_choice: string
      severity: high | critical
      rationale: string
  modeling_semantic_shifts:                # lente da branch alterou semantica de conceito do trunk
    - lens: integer
      wave: integer
      concept: string
      trunk_position: string
      branch_position: string
      severity: high | critical
      detected_by: wave-reviewer | spec-reviewer | manual

cross_wave_cascade_overrides:              # v0.15.0+ — branch declara que cascata cross-onda esta intencionalmente fora-de-escopo
  - triggered_lens: integer                # lente que mudou e disparou regra de cascata
    expected_cascade_waves: integer[]      # ondas que a regra exige abrir (ex.: [5] para Lente 31)
    rationale: string                      # por que a cascata nao se aplica nesta branch (ex.: "branch experimental — so explora hipotese")
    declared_at: "{ISO-8601}"
    declared_by: user                      # so usuario pode declarar override
```

#### 3. Registro de Relacionamento Branch ↔ Trunk (v1.7.0+ — renomeado de "Propagacao para Briefing Global")

Rastreia o registro humano-gateado do relacionamento entre o `branch-briefing.md` e o trunk (`briefing/briefing.md`), secao por secao. **v1.7.0+:** `briefing-consolidated.md` foi descontinuado; o registro nao mais mutaciona um arquivo derivado, apenas captura a confirmacao do operador sobre como a branch se relaciona com o trunk (append/extend/replace) — visivel via grafo materializado.

```yaml
global_propagation:
  status: pending | partial | complete | not_needed
  sections_propagated:                     # secoes ja mergeadas no consolidado
    - section: string
      propagated_at: "{ISO-8601}"
      strategy_used: append | extend | replace
  sections_pending: string[]               # secoes que faltam mergear
  human_gate_log:                          # log de aprovacoes de merge
    - timestamp: "{ISO-8601}"
      section: string
      decision: approved | rejected | deferred
      rationale: string
```

#### 4. Rastreabilidade SDD

Conecta a branch com artefatos de SDD gerados ou afetados por ela. Artefatos SDD da branch vivem em `sdd/branches/{slug}/` e `specs/branches/{slug}/`.

```yaml
sdd_tracking:
  new_deliveries: string[]                 # delivery-ids criados por esta branch (sdd/branches/{slug}/deliveries/)
  existing_specs_affected: string[]        # specs existentes (no trunk) que mudam
  existing_slices_affected: string[]       # fatias existentes que mudam
  branch_specs:                            # specs criadas/modificadas dentro da branch
    - spec_id: string
      status: draft | reviewed | accepted
      branch_path: string                  # specs/branches/{slug}/{spec_id}.md
      spec_review_ref: null | string       # ref ao relatorio do spec-reviewer
  paralyzed_slices:                        # fatias paralisadas pela propagacao desta branch
    - slice_ref: string                    # referencia a fatia
      reason: invalidated_spec | invalidated_local_decisions
      status: paralyzed | reopened | resolved
      reopened_under_branch: boolean       # reabriu sob regra desta branch?
  substrate_update_needed: boolean         # substrato precisa re-consolidar?
  substrate_update_status: null | pending | complete
```

#### 5. Rastreabilidade de Reviews

```yaml
reviews:
  wave_reviews:                            # relatorios do wave-reviewer da branch
    - wave: integer
      review_ref: string                   # reviews/branches/{slug}/wave-N/_review.md
      timestamp: "{ISO-8601}"
      blockers_count: integer
      override_log: object[]
  spec_reviews:                            # relatorios do spec-reviewer da branch
    - spec_id: string
      review_ref: string                   # reviews/branches/{slug}/spec-review/{spec_id}.md
      timestamp: "{ISO-8601}"
      blockers_count: integer
      override_log: object[]
```

---

## Regras de Validacao

1. `id` deve ser unico no projeto e seguir formato `branch-{kebab-case}`.
2. `status` segue progressao: `briefing` → `routing` → `modeling` → `sdd` → `implementing` → `propagating` → `merged`. `abandoned` e estado terminal alternativo.
3. `route` e `null` enquanto `status` for `briefing`. Preenchido pelo router ao mudar para `routing`.
4. `impact` e preenchido integralmente pelo `evolving-router` na transicao `briefing` → `routing`.
5. `intent.purpose` e obrigatorio ANTES de qualquer artefato da branch ser produzido em modeling/sdd/specs.
6. `intent.scope_statement` e `intent.out_of_scope` sao input do `spec-reviewer` (categoria `branch_intent_drift`) e do `wave-reviewer` da branch.
7. `global_propagation.human_gate_log` e append-only.
8. `lenses_to_remodel[].status` e atualizado pelo `evolving-feature` a cada lente concluida.
9. `waves_with_dag[].status` e atualizado pelo `decision-axes-gate` em modo branch.
10. `paralyzed_slices` e preenchido quando a propagacao para o consolidado invalida fatias em execucao.
11. `gates_affected` com `mode: reopen` e evento serio — exige human-gate enfatico em DUAS etapas. `mode: extend` e evento relevante — exige human-gate normal. Ambos geram ADRs (revisao ou complementar) em `gates/branches/{slug}/{gate}/`.
12. **`intent.i18n_targets` (v1.0.0+):**
    - Quando `id` casa com regex `^branch-i18n-.*` (slug `i18n-*`): campo e **obrigatorio** e nao-vazio. Cada item e codigo BCP-47 valido (regex permissiva `^[a-z]{2,3}(-[A-Z]{2})?$`). Ausencia ou vazio bloqueia operacao do `spec-reviewer` e do `evolving-router`.
    - Quando `id` nao casa com pattern `i18n-*`: campo e opcional e tipicamente omitido ou array vazio. Spec-reviewer ignora drift de locale para essas branches.
    - Locales declarados em `i18n_targets` **nao podem incluir** o `metadata.product_locales.primary` corrente — branches `i18n-*` adicionam **novos** locales, nao reescrevem o principal. Tentativa de declarar primary em `i18n_targets`: severidade `error_init`, mensagem "primary do produto so muda em branch com purpose: replace".
    - Locales declarados **nao podem ja constar** em `metadata.product_locales.supported[]` — duplicidade indica que a branch nao adiciona nada novo. Severidade `error_init` com mensagem orientando revisao do escopo.
13. `canonical_divergences` e append-only e atualizado por agentes que detectam divergencia (decision-axes-gate em modo branch, architecture-gate/stack-gate em modo branch, wave-reviewer, spec-reviewer).
14. `canonical_divergences.adr_invalidations[].severity` e sempre `critical`.
15. `canonical_divergences.dag_axis_reopened[].severity` e `high` por default; `critical` se o eixo reaberto e dependencia de outras lentes ja modeladas no trunk.
16. Toda referencia a artefato externo (`origin_ref`, `adr_refs`, `slice_ref`, `branch_path`, `review_ref`, delivery-ids) deve apontar para artefato existente com identificador estavel.
17. Campo `created_by` e sempre `user` — criacao de branch exige human-gate.
18. Paths de branch usam `branches/{slug}/` em todas as fases — nao misturar com paths de trunk.
19. **`impact.transversal_reruns[].canonized_in_branch` / `.canonical_anchors[]` / `.canonization_promotion` (v1.69.0+, Canonize 360):**
    - **Quem escreve o inicio:** `/canonize` (e o `briefing-ingest --from-core` que ele reusa) quando `active_track.type = branch` — grava o bloco "Apontamento Canonico" no `branch-briefing.md` (ou suas `parts/`), bumpa a versao do **proprio branch-briefing** (nunca a do trunk) e marca `canonized_in_branch: true` + `canonical_anchors[]` + `canonization_promotion: pending` na entrada correspondente.
    - **Quem escreve o fim:** `evolving-router` — `promoted` na promocao human-gated ao trunk no merge (§8.1bis), `reverted` na recusa da promocao (§8.1bis) ou no abandono da branch (§8.3). Nenhum outro agente escreve estes tres campos.
    - **Coerencia:** `canonized_in_branch: false` implica `canonical_anchors: []` e `canonization_promotion: null`. `canonized_in_branch: true` exige `canonical_anchors[]` nao-vazio com todos os paths prefixados por `briefing/branches/{NNN}-{slug}/` — a track e derivada do path, nao ha campo de track.
    - **Quem le:** o guard `branch_canonization_desync` do `/plugin-coherence-check` — branch `merged`/`abandoned` com `canonization_promotion: pending`, ou artefato `core/` que ainda carrega anchors de branch encerrada, e drift (irmao de `core_refresh_pending_merge_desync`).
    - **O artefato nao muda de natureza:** `core/{cap}/` permanece **global** (nao track-scoped). Estes campos rastreiam o **apontamento**, nunca a posse do substrato. Contrato normativo: `_core/ACTIVE_TRACK_RESOLUTION.md#481-canonizacao-track-aware`.

---

## Ciclo de Vida

```
branch criada (status: briefing)
  → iteracoes de briefing (multiplas, aos poucos)
  → readiness avaliada
  → evolving-router classifica rota e impacto (status: routing)
  → DAG da branch para ondas afetadas (decision-axes-gate em modo branch)
  → remodelagem das lentes afetadas em modeling/branches/{slug}/
  → wave-review da branch para cada onda tocada (reviews/branches/{slug}/wave-N/)
  → gates afetados (architecture-gate ou stack-gate em modo branch — extend ou reopen)
  → SDD: novas deliveries em sdd/branches/{slug}/ ou atualizacao de existentes (status: sdd)
  → specs em specs/branches/{slug}/
  → spec-review da branch (reviews/branches/{slug}/spec-review/)
  → implementacao (status: implementing)
  → propagacao ao consolidado com human-gate por secao (status: propagating)
  → tudo concluido (status: merged)
```

---

## Estrutura Fisica de Branch (v0.4.0+)

```
{slug}-brain/
├── briefing/branches/{slug}/
│   ├── branch-briefing.md
│   ├── branch-manifest.md                # ESTE schema
│   └── (gate-adrs/ — DEPRECATED, migrar para gates/branches/{slug}/)
├── modeling/branches/{slug}/
│   ├── _readme.md                        # quais ondas/lentes a branch tocou
│   ├── wave-N/
│   │   ├── _dag.md                       # DAG da branch (so para ondas tocadas)
│   │   ├── lens-NN-*.md                  # lentes remodeladas
│   │   └── _review.md                    # NAO — reviews moram em reviews/
├── reviews/branches/{slug}/
│   ├── wave-N/_review.md                 # wave-reviewer da branch
│   └── spec-review/{spec_id}.md          # spec-reviewer da branch
├── gates/branches/{slug}/
│   ├── architecture/
│   │   ├── _mode.md                      # extend | reopen + justificativa
│   │   ├── adr-NNN-extend-*.md
│   │   └── adr-NNN-revision-*.md
│   └── stack/
│       ├── _mode.md
│       ├── adr-NNN-extend-*.md
│       └── adr-NNN-revision-*.md
├── sdd/branches/{slug}/
│   ├── deliveries/
│   ├── plans/
│   └── tasks/
└── specs/branches/{slug}/
    └── {spec_id}.md
```

---

## Relacao com Loops Aninhados do SDD

### Loop Externo (SDD ↔ Pipeline Macro)

Quando a propagacao de uma branch para o consolidado invalida lentes que fundamentam fatias em execucao:
1. Lentes afetadas sao remodeladas (rastreado em `lenses_to_remodel[]`)
2. Fatias em execucao que dependem dessas lentes sao avaliadas:
   - Se evolucao **invalida** spec/decisoes locais: fatia **paralisa** (registrado em `paralyzed_slices[]`)
   - Se evolucao e **compativel**: fatia segue, evolucao vira input do proximo Recorte
3. Fatias paralisadas reabrem sob regra nova apos remodelagem

### Loop Interno (dentro do SDD)

Deliveries criadas por uma branch seguem o loop interno normalmente:
Recorte → Spec → Decisoes Locais → Plano → Fatias → Tasks → Testes → Codigo → descoberta → volta ao nivel certo.

### Descoberta que gera Branch (Loop Externo → Branch)

Quando o SDD descobre lacuna que toca o briefing:
1. `evolving-router` avalia se cabe abrir branch (human-gate)
2. Branch criada com `origin.source: implementation_discovery` e `origin.origin_ref` apontando para a task/fatia que revelou a lacuna
3. Fatia original e **paralisada** ate a branch ser resolvida
