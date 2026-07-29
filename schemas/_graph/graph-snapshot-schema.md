# Schema: Graph Snapshot do Brain

**Tipo:** Schema de saida estruturada (indice global derivado do Brain)
**Consumidores:** brain-map agent (projeta), wave-reviewer, spec-reviewer, gap-radar, impl-executor (le)
**Fase:** Transversal
**Localizacao:** `{project-slug}-brain/_graph/edges.yaml` + `{project-slug}-brain/_graph/index.yaml` — **projecoes read-only do `brain.db` (v1.34.0)**
**Fonte do grafo (v1.34.0):** `schemas/_graph/sqlite-schema.md` (o `brain.db`)
**Schema base de cada edge:** schemas/_graph/edge-schema.md

> **v1.34.0 — este schema descreve a PROJECAO.** O grafo passa a viver no `{brain}/_graph/brain.db` (SQLite, fonte derivada dos `.md`). O `edges.yaml`/`index.yaml` sao **projecoes read-only ENXUTAS** geradas do `.db` para diffabilidade no git e para os consumidores graph-first que ja leem os YAMLs. Os formatos abaixo permanecem validos (os consumidores nao mudam), porem: (a) o `edges.yaml` projetado nao carrega `raw_snippet`/`notes`/`stale_history` por edge (vivem so no `.db`); (b) `canonical_description` no `node_index` e opcional; (c) o `edges_by_type_index` rico deixa de ser materializado no YAML (vira query no `.db`). Ver `schemas/_graph/sqlite-schema.md`.

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema (em paths de edge `source`/`target`, em `reverse_index` keys, em `cohesive_sets[].parts[]`, etc.) devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) permanece como identidade em chaves de mapa do grafo. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Proposito

O Graph Snapshot materializa o grafo de informacao do Brain em arquivo unico, queryavel, derivado dos frontmatters e `anchor_refs[]` de todos os artefatos. Substitui navegacao artefato-por-artefato por leitura unica.

Snapshot e **derivado**, **idempotente** e **track-aware**. Editar manualmente e proibido — toda mudanca vem do brain-map.

---

## Schema versioning (v1.3.0+)

| Schema version | Introduzido em plugin | Mudancas |
|----------------|------------------------|----------|
| `1.0`          | v1.2.0 (P16 baseline)  | Inicial: edges, totals, generator metadata. |
| `1.1`          | v1.3.0                 | Adiciona `cohesive_set_calculated_id` em `cohesive_sets[]` (id calculado por brain-map), `external_edits_detected[]` em `index.yaml`, `cohesive_set_autofix[]` no run report, `cohesive_set_inconsistency[]` (renomeado de warning para diagnostic). Compatibilidade reversa: consumidores 1.0 ignoram campos 1.1 silenciosamente. |
| `1.2`          | v1.5.0                 | (1) Alinhamento `edges.yaml` e `index.yaml` no mesmo `schema_version` (antes `index.yaml` ficava em `1.0` enquanto `edges.yaml` em `1.1` — divergencia que confundia consumidores). (2) Adiciona `auto_fix_runs[]` em `index.yaml` apontando para logs em `_graph/history/auto-fix-{run_id}.yaml` (suporte ao novo modo `auto-fix` do brain-map). (3) Schema_version sempre derivado do plugin canonico — alinhamento automatico em rebuild. |
| `1.3`          | v1.34.0                | **Grafo migrado para SQLite (`brain.db`).** O `.db` (ver `schemas/_graph/sqlite-schema.md`) e a fonte derivada dos `.md`; `edges.yaml`/`index.yaml` viram projecoes read-only enxutas. (1) `edges.yaml` projetado sem `raw_snippet`/`notes`/`stale_history` por edge (tabelas `edge_audit`/`edge_stale_history` no `.db`). (2) `node_index.canonical_description` opcional (antes obrigatorio). (3) `edges_by_type_index` rico deixa de ser materializado no YAML — vira query no `.db`. (4) `index.yaml` ganha `briefing_graph_drift[]` (detector briefing↔grafo) — **projetado nunca materializado; a tabela `briefing_graph_drift` foi REMOVIDA em v1.63.0 por não ter produtor nem consumidor (schema honesto)**. (5) History migra de `_graph/history/*.yaml` para a tabela `snapshots` do `.db` (janela ilimitada). (6) Contadores (`totals`, `sdd_progress`) derivados. Compatibilidade: consumidores 1.2 leem a projecao enxuta sem quebrar (campos removidos eram de auditoria, nao lidos em runtime). |
| `1.4`          | v1.67.0                | **Split de `broken_cause` (SECTION-ANCHOR DRIFT).** A causa da quebra de edge deixa de ser o rótulo composto `artifact_or_section_not_found` e passa a distinguir `artifact_not_found` (arquivo `to` ausente) de `section_not_found` (arquivo existe, `#seção` não resolve — heading renomeado/fragmentado). (1) `brain.db` ganha a coluna `edges.broken_cause`; a view `v_brokenness` projeta `COALESCE(broken_cause,'artifact_not_found')`. (2) `index.yaml#brokenness_index.broken[].cause` e `broken_transitions[].cause` carregam o valor desmembrado. (3) `index.yaml` (via gate report) ganha `section_anchor_autofix[]` (propostas de cura determinística) — consumido pela categoria de auto-fix `broken_section_anchor_with_renamed_heading`. Compatibilidade reversa: consumidores 1.3 leem a projeção sem quebrar (a chave `cause` já existia; só o valor estreitou). |
| `1.5`          | v1.69.0                | **Canonizacao track-aware (Canonize 360).** O `{repo-root}/core/` continua **GLOBAL e nao track-scoped** — o que se tornou track-aware e o **apontamento**. (1) Os nodes `core:` deixam de ser carimbados `track: trunk` incondicionalmente: `track`/`branch_slug` sao **derivados de `pointed_from_anchors[]`** (`derive_track_from_anchors` em `hooks/brain_rebuild.py`). (2) As entradas de `core_index[]` ganham `track`/`branch_slug` pela mesma derivacao. (3) As entradas de `core_drift_index[]` ganham `track`/`branch_slug` **derivados por-anchor** (cada edge sabe de qual anchor veio) e, num anchor de branch, `briefing_version_current` passa a ser a versao do **branch-briefing** (fallback: a do trunk). (4) `edges.metadata.{track,branch_slug}` dos `empirical_anchor`/`empirical_anchor_reverse` deixam de herdar a track ativa e passam a carregar a derivacao do proprio anchor. **Nenhum campo novo entra no header do artefato `core/`** — a dimensao de track e derivada do path. Compatibilidade reversa: puramente aditivo; consumidores 1.4 ignoram `track`/`branch_slug` nas duas listas, e um projeto **trunk-only** deriva exatamente os mesmos valores de antes (`trunk`/`null`). Normativo: `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1. |

**Regra v1.5.0+ (alinhamento de schema_version entre edges.yaml e index.yaml):** ambos os arquivos DEVEM ter o mesmo valor de `schema_version`. Brain-map no rebuild aplica o canonico do plugin atual em ambos. Consumidores que detectam divergencia entre `edges.yaml.schema_version` e `index.yaml.schema_version` reportam `schema_version_mismatch` (severidade `critical`, bloqueante) e instruem `/brain-map rebuild` para realinhar. Snapshots pre-1.5.0 onde `index.yaml` aparece em `1.0` e `edges.yaml` em `1.1`: brain-map aplica bump implicito de `index.yaml` para `1.1` no primeiro rebuild pos-upgrade, registrando a transicao em `schema_version_history[]` com `from: "1.0", to: "1.1", bump_reason: "alignment_with_edges_yaml"`.

**Detecao de bump:** brain-map em rebuild verifica `previous_snapshot.schema_version`. Se difere do corrente:
- Bump (current > previous): registrar transicao em `index.yaml#schema_version_history[]` com `{ from, to, bumped_at, bumped_by_plugin_version }`. Aceitavel — projeto migrou.
- Downgrade (current < previous): bloquear rebuild, "Snapshot anterior tem schema_version mais novo. Plugin foi rebaixado? Migracao reversa via `/migrate-project --rollback` necessaria antes de rebuild."

**Compatibilidade:** consumidores leem `schema_version` no init e validam:
- Se `schema_version > {versao_canonica_do_consumidor}`: warning informativo "Snapshot mais novo do que esperado — campos extras serao ignorados. Atualize plugin para usar features novas."
- Se `schema_version < {versao_canonica_minima}`: bloquear, "Snapshot defasado. Rode `/brain-map rebuild` para regenerar com schema atual."

## Estrutura do `edges.yaml`

```yaml
---
schema_version: "1.5"
generator: brain-map
project_slug: "{project-slug}"
generated_at: "{ISO-8601}"
generated_by: brain-map | brain-map-skill | hook
generator_run_id: "{ulid-or-uuid}"  # id do run que gerou este snapshot
active_track:
  type: trunk | branch
  branch_slug: string | null
totals:
  edges_total: integer
  edges_by_type: object             # { source: N, consumer: N, domain_ref: N, ... }
  edges_by_status: object           # { valid: N, stale: N, broken: N }
  artifacts_indexed: integer        # numero de artefatos do Brain varridos
  trunk_only_edges: integer         # edges presentes so no trunk
  branch_only_edges: integer        # edges presentes so na branch ativa
  shadowed_edges: integer           # edges do trunk sombreados por edges da branch
previous_snapshot_ref: string | null  # path do snapshot anterior (para diff entre runs)
---

edges:
  - id: "edge-{stable-hash}"
    from: string
    to: string
    type: string
    source_section: string | null
    target_section: string | null
    bidirectional_pair: string | null
    created_at: "{ISO-8601}"
    last_verified_at: "{ISO-8601}"
    status: valid | broken | stale
    evidence:
      discovered_in: string
      discovery_kind: frontmatter | anchor_refs | inline_link | manual
      raw_snippet: string | null
    metadata:
      track: trunk | branch
      branch_slug: string | null
      notes: string | null
  # ... uma entrada por edge
```

---

## Estrutura do `index.yaml` (indices auxiliares)

`index.yaml` e um arquivo **derivado de edges.yaml** que materializa indices para queries comuns. Brain-map regenera junto com edges.yaml.

```yaml
---
schema_version: "1.5"   # alinhado com edges.yaml.schema_version (canonico do plugin: hooks/brain_rebuild.py#SCHEMA_VERSION)
project_slug: "{project-slug}"
generated_at: "{ISO-8601}"
generator_run_id: "{ulid-or-uuid}"
source_snapshot: "_graph/edges.yaml"
---

# Indice de nodes semanticos (v0.11.0+): mapeia node_id estavel para path corrente
# node_id = "{phase}:{frontmatter.id}" (formato canonico). Phase derivada do prefixo do path:
# briefing/, modeling/, gates/, sdd/, specs/, evolution/, roadmap/, operational/, reviews/.
# v1.8.0+: namespace adicional `core:{core_artifact_id}` para artefatos sob {repo-root}/core/.
# Permite ao grafo sobreviver a renomeacoes/movimentacoes de arquivos: o id semantico nao muda
# mesmo se o path mudar. Quando brain-map detecta path novo + node_id ja conhecido, atualiza
# current_path e adiciona path antigo a previous_paths[]. Edges sao reescritos para apontar
# o path corrente; edges referenciando previous_paths sao auto-migrados (com warning de "renamed").
node_index:
  "modeling:lens-01-domain":
    current_path: "modeling/wave-2/lens-01-domain.md"
    previous_paths: []                  # paths anteriores conhecidos (max 5 mantidos)
    track: trunk | branch
    branch_slug: string | null
    last_seen_run_id: "{ulid-or-uuid}"
    canonical_description: "Lente 01 — Dominio (DDD, bounded contexts, linguagem ubiqua)"   # v1.9.0+; OPCIONAL desde v1.34.0 — so materializada quando o path nao e auto-explicativo (ver cascata abaixo)
  "sdd:slice-spec-delivery-007":
    current_path: "sdd/specs/slice-spec-delivery-007.md"
    previous_paths:
      - path: "sdd/deliveries/delivery-007/slice-spec.md"
        renamed_at_run_id: "01HXYW..."
        renamed_at: "{ISO-8601}"
    track: trunk
    branch_slug: null
    last_seen_run_id: "01HXYZ..."
    canonical_description: "Slice spec da delivery 007 — Checkout"   # v1.9.0+

  # v1.8.0+: nodes do namespace `core:` (artefatos sob {repo-root}/core/, fora do Brain)
  "core:cd-partner-discovery-engine-decisions-log":
    current_path: "core/partner-discovery/_engine-decisions-log.md"   # path relativo ao {repo-root}, NAO ao Brain
    previous_paths: []
    # v1.69.0+ (Canonize 360): track: trunk | branch, DERIVADO de pointed_from_anchors[].
    # O ARTEFATO core/ permanece GLOBAL e nao track-scoped (uma copia por tema, sem overlay
    # esparso de branch — §4.8 inalterado); o que se tornou track-aware e o APONTAMENTO.
    # Anchor com prefixo `briefing/branches/{NNN}-{slug}/` = anchor de BRANCH; o branch_slug
    # canonico e o slug SEM o prefixo numerico (_core/BRANCH_FOLDER_NAMING.md). Sem esse
    # prefixo = anchor de trunk. Regra do rollup: todos os anchors de branch do MESMO slug ->
    # (branch, slug); sem anchors, qualquer anchor de trunk, ou slugs MISTOS -> (trunk, null)
    # — trunk-dominante, pois o artefato e compartilhado. A dimensao de track e DERIVADA do
    # path, nunca um campo novo no header. Normativo: _core/ACTIVE_TRACK_RESOLUTION.md §4.8.1.
    track: trunk
    branch_slug: null
    last_seen_run_id: "01HXYZ..."
    # Campos extras especificos do namespace `core:` (v1.8.0+, lidos do header canonico — schemas/core/core-artifact-schema.md)
    core_artifact_id: "cd-partner-discovery-engine-decisions-log"
    core_kind: "decisions_log"                                         # mockup | empirical_report | decisions_log | data_sample | freeform
    canonical_topic: "partner-discovery"
    created_at: "2026-05-26T19:34:00+00:00"
    last_updated_at: "2026-05-27T02:28:47+00:00"
    briefing_version_at_creation: "0.11.0"
    briefing_version_at_last_update: "0.12.0"
    pointed_from_briefing: true
    pointed_from_anchors:
      - "briefing/parts/04-monetization.md#partner-discovery-engine"
    incoming_anchors_count: 5                                          # via reverse_index — edges empirical_anchor incoming
    outgoing_anchors_count: 0                                          # core/ nao aponta para Brain explicitamente
    validation_errors: []                                              # populado se header invalido (header ausente, campo obrigatorio faltando, etc.)
    validation_warnings: []

# Indice forward: para cada artefato, lista de edges que SAEM dele
forward_index:
  "modeling/wave-2/lens-01-domain.md":
    - edge_id: "edge-..."
      to: "briefing/briefing.md"
      type: "source"
    - edge_id: "edge-..."
      to: "modeling/wave-2/lens-04-behavior.md"
      type: "consumer"

# Indice reverso: para cada artefato, lista de edges que CHEGAM nele
reverse_index:
  "modeling/wave-2/lens-01-domain.md":
    - edge_id: "edge-..."
      from: "modeling/wave-2/lens-04-behavior.md"
      type: "domain_ref"
    - edge_id: "edge-..."
      from: "sdd/deliveries/delivery-001/slice-spec.md"
      type: "domain_ref"

# Indice de quebras: artefatos com edges em status broken/stale
brokenness_index:
  broken:
    - artifact: "modeling/wave-2/lens-04-behavior.md"
      edges:
        - edge_id: "edge-..."
          to: "modeling/wave-2/lens-99-inexistente.md"
          discovered_in: "modeling/wave-2/lens-04-behavior.md"
          cause: artifact_not_found   # v1.67.0+: artifact_not_found (arquivo ausente) | section_not_found (arquivo existe, #secao nao resolve — SECTION-ANCHOR DRIFT)
  stale:
    - artifact: "sdd/deliveries/delivery-001/slice-spec.md"
      edges:
        - edge_id: "edge-..."
          to: "modeling/wave-2/lens-01-domain.md"
          target_modified_at: "{ISO-8601}"
          spec_modified_at: "{ISO-8601}"

# Indice por tipo: para cada EdgeType, conjunto de edges
edges_by_type:
  source: ["edge-id-1", "edge-id-2", ...]
  consumer: ["edge-id-3", ...]
  domain_ref: [...]
  # ...

# Indice rico por tipo (v0.15.0+): acelera diff e queries em projetos grandes.
# Para cada EdgeType, alem da lista plana de edge_ids, materializa metadados pre-computados
# que reviewers e brain-trend consomem sem ter que reabrir cada edge.
edges_by_type_index:
  source:
    count: integer                   # cardinalidade — atalho para sumarios
    by_status:
      valid: integer
      stale: integer
      broken: integer
    by_track:
      trunk: integer
      "branches/{slug}": integer     # mapa por branch-slug
    by_phase:
      modeling: integer              # quantos edges desta type apontam para fase modeling
      sdd: integer
      gates: integer
      # ...
    last_changed_run_id: string      # run_id em que algum edge desta type teve add/remove/status change
    diff_hint:                       # facilita brain-trend diff: o que mudou em relacao ao snapshot anterior
      added_edge_ids: ["edge-..."]   # edges desta type novos neste run
      removed_edge_ids: ["edge-..."] # edges desta type removidos neste run
      status_changed_edge_ids: ["edge-..."]  # edges desta type cujo status mudou
  # ...mesma estrutura para cada EdgeType
  invalidates:
    count: integer
    by_status: { ... }
    # ...

# Indice de orfaos: artefatos sem nenhum consumer (potencialmente nao usados)
orphan_artifacts:
  - artifact: "modeling/wave-3/lens-XX-experimento.md"
    reason: "no incoming edges"

# Indice de conjuntos coesos (P19, v1.2.0+) — fragmentacao P17/P18
# Consumido por /brain-query cohesive {nome-base} e por revisores para detectar partial_substrate_read
cohesive_sets:
  "cs-{stable-hash}":
    parent: "modeling/wave-3/lens-22-systems.md"
    split_axis: applications | clients | phases | parts
    parts:
      - "modeling/wave-3/lens-22-systems/applications/backend.md"
      - "modeling/wave-3/lens-22-systems/applications/frontend.md"
      - "modeling/wave-3/lens-22-systems/applications/services.md"
    total_parts: 3
    detected_in_run_id: "01HXYZ..."
    last_seen_in_run_id: "01HXYZ..."
  # Fragmentacao recursiva: parte de um conjunto pode ser indice de outro
  "cs-{another-hash}":
    parent: "modeling/wave-3/lens-22-systems/applications/backend.md"
    split_axis: parts
    parts:
      - "modeling/wave-3/lens-22-systems/applications/backend/parts/auth.md"
      - "modeling/wave-3/lens-22-systems/applications/backend/parts/payments.md"
    total_parts: 2
    detected_in_run_id: "01HXYZ..."
    last_seen_in_run_id: "01HXYZ..."

# Indice de canonical_divergences (so quando track ativa = branch)
canonical_divergences_index:
  shadowed_in_branch:
    - artifact: "modeling/wave-2/lens-01-domain.md"
      trunk_edge_count: 5
      branch_edge_count: 7
      diff: { added: ["edge-..."], removed: ["edge-..."] }

# Transicoes de status detectadas neste run vs run anterior (v0.7.0+)
# Conforme _core/ANCHOR_RESOLUTION_PROTOCOL.md Secao 14
# Delta — limpo a cada novo rebuild que altera algum status. Nao e log historico.
# v1.63.0 — AGORA EMITIDO: projetado da tabela `transitions` do .db (populada por
# upsert_all a partir de compute_transitions), com JOIN em edges para from/to.
# Consumido por spec-reviewer, wave-reviewer, impl-reviewer, impl-executor,
# gap-radar, brain-trend. VOLATIL (detected_at_run_id/previous_run_id per-run):
# fora da asserção de idempotência do --self-test.
stale_transitions:
  - edge_id: "edge-a1b2c3d4e5f6"
    from: "sdd/deliveries/delivery-007/slice-spec.md"
    to: "modeling/wave-2/lens-04-behavior.md#cenario-checkout"
    transition: "valid -> stale"      # valid->stale | stale->broken | broken->stale
    detected_at_run_id: "01HXYZ..."
    previous_status: valid
    previous_run_id: "01HXYW..."
    last_modified_to: "{ISO-8601}"
    last_modified_from: "{ISO-8601}"
    metadata:
      track: trunk | branch
      bidirectional_pair: "edge-..." | null
broken_transitions:
  - edge_id: "edge-fedcba654321"
    from: "sdd/deliveries/delivery-007/tasks/task-003.md"
    to: "modeling/wave-2/lens-04-behavior.md#cenario-renomeado"
    transition: "valid -> broken"     # valid->broken | stale->broken
    detected_at_run_id: "01HXYZ..."
    previous_status: valid | stale
    previous_run_id: "01HXYW..."
    cause: section_not_found | artifact_not_found
resolved_transitions:
  # transicoes que reverteram drift (informativo)
  - edge_id: "edge-..."
    transition: "stale -> valid"      # stale->valid | broken->valid | broken->stale
    detected_at_run_id: "01HXYZ..."

# v1.8.0+ — Core Drift Index (alimenta findings core_drift no /radar)
# v1.63.0 — AGORA EMITIDO, version-based. Projetado da view v_core_drift (edges
# `empirical_anchor` com drift_detected=1). Cada entrada carrega EXATAMENTE os
# campos da view (subconjunto DETERMINISTICO) + suggested_action. O drift e
# puramente por SemVer: drift_detected=1 sse briefing.version corrente >
# core_artifact.briefing_version_at_last_update (version-wise).
# v1.69.0+ (Canonize 360): cada entrada carrega `track`/`branch_slug` DERIVADOS
# POR-ANCHOR (o edge sabe exatamente de qual anchor de pointed_from_anchors[] veio —
# mais preciso que o rollup do node, que e trunk-dominante em anchors mistos). Num
# anchor de BRANCH, `briefing_version_current` e a versao do BRANCH-BRIEFING
# (`briefing/branches/{NNN}-{slug}/branch-briefing.md`), NAO a do trunk: um artefato
# ancorado em branch compara seu briefing_version_at_last_update contra a versao da
# propria branch. Fallback para a versao do trunk quando o branch-briefing nao e
# legivel (degradacao graciosa — nunca drift falso). Um mesmo core/{tema}/ pode
# emitir entradas de trunk E de branch simultaneamente (uma por anchor).
core_drift_index:
  - edge_id: "edge-..."
    from: "briefing/parts/04-monetization.md"
    from_section: "#partner-discovery-engine"
    to: "core/partner-discovery/_engine-decisions-log.md"
    to_node_id: "core:cd-partner-discovery-engine-decisions-log"
    track: trunk                                    # v1.69.0+ — derivado do anchor `from`
    branch_slug: null                               # v1.69.0+ — slug canonico (sem prefixo NNN) ou null
    briefing_version_current: "0.13.2"
    core_artifact_briefing_version_at_last_update: "0.12.0"
    drift_magnitude: "1 minor + 2 patches behind"   # TEXT, version-based
    drift_severity: "info | medium | high | critical"
    suggested_action: "revisar se o briefing absorveu mudancas do core OU se o core precisa atualizar para {briefing_version_current}"
  # v1.69.0+ — a MESMA core/ ancorada tambem numa branch: compara contra a versao
  # do branch-briefing daquela branch (aqui 0.12.1), nao contra a do trunk (0.13.2).
  - edge_id: "edge-..."
    from: "briefing/branches/007-add-pix/branch-briefing.md"
    from_section: "#partner-discovery-engine"
    to: "core/partner-discovery/_engine-decisions-log.md"
    to_node_id: "core:cd-partner-discovery-engine-decisions-log"
    track: branch
    branch_slug: "add-pix"
    briefing_version_current: "0.12.1"              # versao do branch-briefing
    core_artifact_briefing_version_at_last_update: "0.12.0"
    drift_magnitude: "1 patch behind"
    drift_severity: "info"
    suggested_action: "revisar se o briefing absorveu mudancas do core OU se o core precisa atualizar para 0.12.1"
# Vazio -> `core_drift_index: []`. Degradacao graciosa (v1.63.0): header sem
# stamps / SemVer nao-parseavel / sem briefing.version -> sem entrada de drift
# (nunca excecao). Populado por edge_empirical_meta (so os forward
# empirical_anchor), node_core_meta e node_pointed_from_anchors, materializados
# do conjunto de core/**/*.md CANONIZADO (header pointed_from_briefing: true) —
# nodes core:{core_artifact_id} de primeira classe (nao-canonizados seguem
# referenced-only). Ver schemas/_graph/sqlite-schema.md (view v_core_drift).

# v1.64.0 — core_index: roster DETERMINISTICO de TODO core/**/*.md (canonizado +
# PRE-CANONICAL), enumeracao pura dos headers via build_core_index(repo_root).
# Fecha o furo em que a visao pre-canonical do project-structure-curator (idade +
# nudge de canonizacao) era consumidor sem produtor: o core_drift_index/node_index
# so materializam o CANONIZADO; este roster tambem lista o pre-canonical (o
# discover_canonized_core descartava os pointed_from_briefing: false). A idade em
# dias e o nudge (>14/>30) sao overlay de LEITURA do curator, NAO materializados
# (so created_at STAMPADO entra — o golden do fixture prova a idempotencia). O
# drift NAO se duplica aqui: fica no core_drift_index; o consumidor faz o join por
# path. Ordenado por path. Alimenta tambem radar/brain-query (roster completo).
# v1.69.0+ (Canonize 360): cada entrada ganha `track`/`branch_slug` pela MESMA
# derivacao do node `core:` (rollup de pointed_from_anchors[], trunk-dominante em
# anchors mistos). Pre-canonical (sem anchors) resolve para trunk/null. O artefato
# em si permanece GLOBAL — o roster nao vira pista paralela.
core_index:
  - path: "core/partner-discovery/_engine-decisions-log.md"
    canonical_topic: "partner-discovery"
    core_artifact_id: "cd-partner-discovery-engine-decisions-log"
    state: "canonized"                # canonized | pre_canonical
    created_at: "2026-05-26T19:34:00+00:00"
    pointed_from_anchors_count: 1
    track: trunk                      # v1.69.0+ — trunk | branch, derivado dos anchors
    branch_slug: null                 # v1.69.0+ — slug canonico (sem prefixo NNN) ou null
    archetype: null                   # A-M (opcional; null quando ausente)
    silence_canonization_alert: false
    canonization_alert_extended_until: null
  - path: "core/pricing-experiments/notes.md"
    canonical_topic: "pricing-experiments"
    core_artifact_id: "cd-pricing-experiments-notes"
    state: "pre_canonical"
    created_at: "2026-05-20T10:00:00+00:00"
    pointed_from_anchors_count: 0
    track: trunk                      # sem anchors -> trunk/null
    branch_slug: null
    archetype: "L"
    silence_canonization_alert: false   # header silence_canonization_alert
    canonization_alert_extended_until: null  # data de extensao do nudge (>agora=ativo)
# Vazio -> `core_index: []`. Degradacao graciosa: header sem created_at/archetype
# -> campo null, nunca excecao. silence_canonization_alert + o extended_until sao
# campos stampados (materializados); a comparacao do extended_until com "agora" e
# a idade em dias sao overlay de LEITURA do curator (nao materializados).

# v1.65.0 — lens_portal_consultation_index: mapa DETERMINÍSTICO por lente das duas
# consultas de portal. Projetado dos edges `consults_canonical` cujo
# `consultation_kind` é `lens_portal_taxonomy` ou `lens_portal_axis_cross` (via
# `edge_consults_meta`). A chave é o path da lente (o `from` do edge); os campos:
# `taxonomy`/`axis_cross` (bool — cada consulta de portal presente), `outcome`
# (`modeled` | `deferred` | `discarded`) e `complete` (= `taxonomy` AND
# `axis_cross`). `complete: false` significa que a lente NÃO consultou ambos os
# artefatos de portal (`taxonomy.md` + `axis-cross.md`). Propósito: torna as
# checagens 5.11.1/2/3 do `wave-reviewer` DETERMINÍSTICAS (contagem de engine, não
# cross-referência de edges pelo LLM), como `dependency_cycles`. Ordenado por path.
lens_portal_consultation_index:
  modeling/wave-2/lens-01-domain.md:
    taxonomy: true
    axis_cross: true
    outcome: modeled
    complete: true
# Vazio -> `lens_portal_consultation_index: {}`.

# v1.63.0 — Dependency Cycles (ciclos determinsticos no subgrafo depends_on)
# Detectados por DFS stdlib ORDENADA (detect_dependency_cycles). Cada ciclo e
# uma lista ordenada de paths (rotacionada para comecar no menor path). Vazio ->
# `dependency_cycles: []`. GATE: ciclo = erro de plano — bloqueia o rebuild
# independentemente do diff (`check`/`rebuild` sem `--apply` saem 2 quando ha ciclo).
dependency_cycles:
  - - "sdd/tasks/task-a.md"
    - "sdd/tasks/task-b.md"
```

> **Severidade version-based (v1.63.0 — o que o grafo MATERIALIZA):** `info` (1 patch atras), `medium` (1 minor atras), `high` (2+ minor atras), `critical` (1 major atras). Thresholds customizaveis por **eixo de versao** em `{slug}-brain/metadata.yaml#core_drift_thresholds` (ver `schemas/project/metadata-schema.md`); defaults em `_core/CORE_FOLDER_PROTOCOL.md#thresholds-de-drift-defaults-canonicos`. **`drift_magnitude_days` e a severidade-por-tempo (eixo de dias / `max(versao, tempo)`) NAO sao materializados** — sao **overlay de leitura do consumidor** (a view `v_core_drift` ja os exclui). Consumidores que queiram escalar por tempo derivam `drift_magnitude_days` de `node_core_meta.last_updated_at` (no `.db`) na leitura.

> **Canonizacao track-aware (v1.69.0+, Canonize 360) — o que o grafo materializa.** O `{repo-root}/core/` permanece **GLOBAL e nao track-scoped**: uma unica copia por tema, comum a trunk e a todas as branches, sem overlay esparso de branch. O que se tornou track-aware e o **APONTAMENTO**. Consequencias no snapshot: (a) `node_index["core:{id}"].track`/`.branch_slug` sao **derivados de `pointed_from_anchors[]`**, nao mais carimbados `trunk` incondicionalmente; (b) `core_index[]` carrega a mesma derivacao (rollup trunk-dominante); (c) `core_drift_index[]` carrega a derivacao **por-anchor** e compara um artefato ancorado em branch contra a versao do **branch-briefing** daquela branch (fallback: a do trunk); (d) `edges.metadata.{track,branch_slug}` dos `empirical_anchor`/`empirical_anchor_reverse` vem do anchor de origem, nao da track ativa do rebuild. Um mesmo `core/{tema}/` pode carregar anchors de trunk e de branch simultaneamente. **Nada disso adiciona campo ao header do artefato `core/`** — a dimensao de track e derivada do path do anchor. Fonte normativa: `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1 (registro no `branch-manifest.md#impact.transversal_reruns[]`, promocao human-gated no merge, reversao no abandono, guard `branch_canonization_desync`).

> **Politica:** core_drift e **alerta, nao bloqueio**. Edges com drift continuam `status: valid` (campo `status` do edge nao escala). `core_drift_index[]` alimenta finding `core_drift` no `briefing-radar` (passo 4.5) e no `gap-radar` (`core_drift_gaps`). Edges com drift recebem campos extras em `metadata.drift_detected`, `metadata.drift_magnitude`, `metadata.drift_severity` (ver `schemas/_graph/edge-schema.md#regras-especificas-de-empirical_anchor-v180`).

### Campo `canonical_description` no `node_index` (v1.9.0+)

Descricao enxuta de uma linha por artefato, populada pelo `brain-map` durante o rebuild. **Consumida pelo `project-structure-curator`** para renderizar a "Estrutura do Projeto" do `{repo-root}/AGENTS.md` (CLAUDE.md symlink) sem precisar reabrir arquivos individuais — token-efficient (curator opera read-from-snapshot-only).

**Cascata canonica de extracao (brain-map):**

1. **Frontmatter `description:`** do artefato (se existe) — fonte preferencial; operador pode controlar manualmente
2. **Frontmatter `discriminator:`** (P19 fragments) — para parts de cohesive sets
3. **Frontmatter `summary:`** se existir
4. **Primeiro `# H1` do conteudo** (apos frontmatter)
5. **`core_artifact_id` traduzido** (artefatos `core/`) — formato "Tema: {topic} — {kind}"
6. **Fallback canonico por path:**
   - `modeling/wave-N/lens-NN-{nome}.md` -> lookup em `_core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md` campo `lens_name` (fonte canonica v1.13.0+). Fallback historico: `_core/MODELING_FRAMEWORK.md` ("Lente NN — {Nome Humano}") — deprecated em v1.13.0.
   - `gates/architecture/adr-NNN-{nome}.md` -> "ADR-NNN — {Nome}"
   - `sdd/deliveries/{slug}/slice-spec.md` -> "Slice spec — {slug}"
   - Outros -> path-anchor sem extensao

**Tamanho recomendado:** ate 120 caracteres. Acima disso, truncar com `...` no display do curator.

**Idempotencia:** mesmo artefato em estado inalterado produz mesma `canonical_description` em runs consecutivos. Mudanca de descricao = sinal de edicao do artefato origem.

---

## Regras de Validacao

1. **edges.yaml e index.yaml sao gerados juntos.** Index sempre referencia o `generator_run_id` do snapshot que o originou. Diff entre `generator_run_id` no edges.yaml e no index.yaml = stale, brain-map deve regenerar.
2. **Idempotencia.** Re-rodar brain-map em estado inalterado do Brain produz arquivos byte-identicos (modulo `generated_at` e `generator_run_id`). Diferenca de conteudo entre runs = sinal de mudanca real, log explicito no relatorio.
3. **Track-aware.** `active_track` no header reflete a track ativa quando o snapshot foi gerado. Snapshot regenerado apos `/track <branch>` deve ter o novo `active_track`.
4. **previous_snapshot_ref.** Quando ha snapshot anterior na pasta `_graph/history/`, o novo snapshot referencia para auditoria. brain-map mantem ate `N=10` snapshots historicos por default.
5. **Edge ids globais e estaveis.** Mesmo `(from, to, type, source_section)` produz mesmo `id` independente de quando o snapshot foi gerado. Permite diff util entre snapshots.
6. **Sem editar manualmente.** Edits diretos em edges.yaml ou index.yaml sao sobrescritos no proximo run. Edges manuais (ex: `depends_on` em ADR) entram pelo frontmatter do artefato origem com `manual_edges:` (ver "Manual Edges" abaixo).

---

## Manual Edges (frontmatter `manual_edges:`)

Quando um agente precisa declarar edge que nao deriva de `sources[]`/`consumers[]`/`anchor_refs[]` (ex: ADR que declara `invalidates` outra ADR, lente que declara `depends_on` outra lente), o frontmatter do artefato origem ganha bloco opcional:

```yaml
manual_edges:
  - to: "gates/architecture/adr-001-monolito-modular.md"
    type: invalidates
    rationale: "branch decide microservicos por requisito de escalabilidade isolada"
    target_section: null
```

Brain-map varre `manual_edges:` ao construir edges.yaml e adiciona com `discovery_kind: manual`. Esses edges sobrevivem entre runs porque brain-map os re-extrai de cada artefato.

---

## Localizacao no Brain (Active Track)

```
{slug}-brain/
├── _graph/
│   ├── edges.yaml                    # snapshot principal, atualizado a cada run do brain-map
│   ├── index.yaml                    # indices auxiliares derivados
│   └── history/
│       ├── edges-{generator_run_id}.yaml   # snapshots historicos (N ultimos)
│       └── ...
├── briefing/
├── modeling/
└── ...
```

Em modo `active_track.type=branch`, brain-map ainda escreve em `_graph/` global do Brain (nao cria `_graph/branches/{slug}/`), mas marca cada edge com `metadata.track=branch` e `metadata.branch_slug=...`. Isso permite que um unico snapshot represente trunk + branches ativas com sombreamento correto.

---

## Ordem de Geracao (algoritmo do brain-map)

1. Resolver `active_track`.
2. Glob de todos os .md em `{brain}/` (exceto `_graph/` e `operational/logs/`).
3. Para cada arquivo:
   - Parsear frontmatter (`sources`, `consumers`, `anchor_refs`, `manual_edges`).
   - Para cada referencia encontrada, criar edge candidato.
   - Para `anchor_refs` tipados, criar edges com `type` correspondente (domain_ref, behavior_ref, etc.).
   - Para `sources` em frontmatter, criar edge `type: source` + edge reverso `type: consumer`.
4. Computar id estavel via hash de `"{from}|{to}|{type}|{source_section}"`.
5. Para cada edge candidato, validar status (valid/stale/broken) seguindo regras do edge-schema.
6. De-duplicar (mesmo id = mesmo edge); preservar `created_at` do snapshot anterior se existir.
7. Atualizar `last_verified_at` para todos os edges encontrados neste run.
8. Computar `bidirectional_pair` para edges com reverso natural.
9. Materializar edges.yaml.
10. Derivar index.yaml a partir de edges.yaml.
11. Mover snapshot anterior para `_graph/history/`.
12. Escrever edges.yaml + index.yaml novos.

Toda execucao: O(N artefatos + M edges); brain-map roda em segundos para Brain de tamanho realista (centenas a milhares de artefatos).
