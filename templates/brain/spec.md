# Template: Spec de Comportamento da Fatia
# Localização (trunk): {project-slug}-brain/sdd/deliveries/{delivery-id}/slice-spec.md
# Localização (branch, v1.7.0+): {project-slug}-brain/sdd/branches/{NNN}-{branch-slug}/deliveries/{delivery-id}/slice-spec.md (NNN = indice cronologico zero-padded — ver _core/BRANCH_FOLDER_NAMING.md)
# Schema: schemas/sdd/slice-spec-schema.md
# Schemas do grafo: schemas/_graph/edge-schema.md, schemas/_graph/graph-snapshot-schema.md
# Anchor format: paths em sources[]/anchor_refs[]/manual_edges[] sao SEMPRE relativos ao Brain root (sem prefixo {slug}-brain/).

---
id: "slice-spec-{delivery-id}"
version: "0.1.0"
project_slug: "{project-slug}"
delivery_ref: "delivery-{id}"
date: "{ISO-8601}"
status: draft

traceability: bidirectional
coverage: measurable
non_goals: explicit
acceptance: testable

# Active Track (Princípio 11 — resolucao de path antes da escrita)
active_track:
  type: "{trunk | branch}"
  branch_slug: "{branch-slug-or-null}"

# Fontes (artefatos do Brain que alimentaram esta spec — alimenta o grafo)
sources:
  - path: "sdd/deliveries/{delivery-id}/delivery-cut.md"
    type: sdd
    description: "Recorte de entrega que originou esta spec"
  # adicione aqui demais fontes ancoradas (briefing, lentes, ADRs, contratos)

# Consumidores (artefatos que consomem esta spec — back-filled pelo brain-map)
consumers: []

# Edges manuais (declaracoes explicitas que nao derivam de sources/anchor_refs)
# Tipos seguem catalogo canonico: schemas/_graph/edge-schema.md
# Use para depends_on, invalidates, supersedes, derived_from, covers, tested_by quando aplicavel
manual_edges: []

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id de _graph/index.yaml consultado pela skill produtora ANTES do write.
# Sem evidence, spec-reviewer bloqueia (categoria graph_evidence_missing, severidade critical).
evidence:
  graph_snapshot:
    run_id: "{ULID|UUID do run_id de _graph/index.yaml}"
    consulted_at: "{ISO-8601}"
    stale_at_read: false                       # true se /brain-map check reportou diff e usuario optou prosseguir
---

## 1. Rastreabilidade Bidirecional

### Spec -> Pipeline Macro
<!-- Cada elemento desta spec aponta para artefato do Brain -->

### Cobertura
<!-- Elementos da pipeline cobertos e nao cobertos -->

## 2. Anchor Refs Tipados

<!-- Famílias tipadas conforme schemas/_graph/edge-schema.md (EdgeType vocabulary) -->
<!-- Cada path eh relativo ao Brain root, sem prefixo {slug}-brain/ -->

### domain_refs
<!-- Referencias a lens-01-domain -->

### behavior_refs
<!-- Referencias a lens-04-behavior (cenarios BDD) -->

### event_refs
<!-- Referencias a lens-11-events (eventos de dominio consumidos/emitidos pela fatia) -->

### data_refs
<!-- Referencias a lens-03-data -->

### nfr_refs
<!-- Referencias a NFRs (lens-17-observability, lens-21-harness, lens-19-cost) — SLOs, observability hooks, cost ceilings -->

### contract_refs
<!-- Referencias a contratos em sdd/contracts/ -->

### adr_refs
<!-- Referencias a ADRs dos gates -->

### component_refs
<!-- Referencias a lens-07-components -->

### privacy_refs
<!-- Referencias a lens-28-privacy (dados sensiveis tocados pela fatia) -->

### threat_refs
<!-- Referencias a lens-16-risks (ameacas e mitigacoes aplicaveis a fatia) -->

## 3. Cenarios BDD

<!-- Formato: Given/When/Then com referencia ao behavior_ref -->

## 4. Invariantes

<!-- Invariantes de dominio que devem ser preservados -->

## 5. SLOs da Fatia

<!-- Metricas e alvos derivados dos requisitos -->

## 6. Nao-Objetivos

<!-- O que esta spec NAO faz, com referencia a outra fatia quando aplicavel -->

## 7. Criterios de Aceitacao

<!-- Criterios testaveis mapeados para testes (deterministico) ou evals (estocastico) -->
