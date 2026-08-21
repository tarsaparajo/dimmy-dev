---
core_artifact_id: cd-pricing-experiments-notes
type: core_artifact
core_kind: freeform
archetype: L
created_at: "2026-05-20T10:00:00+00:00"
last_updated_at: "2026-05-20T10:00:00+00:00"
briefing_version_at_creation: "0.11.0"
briefing_version_at_last_update: "0.11.0"
pointed_from_briefing: false
pointed_from_anchors: []
canonical_topic: pricing-experiments
# v1.154.0 — fixture do contador que era 0 ESTRUTURAL: as tres sub-chaves de
# `inapplicable_areas[]` estavam fora do vocabulario do extrator, entao este
# bloco existia no schema, era escrito pelos agentes, e devolvia len()==0 para
# sempre — "avaliado e excluido" indistinguivel de "esquecido".
applicability_status: partially_applicable
inapplicable_areas:
  - area: multi-region-pricing
    reason: "single-region por decisao C1 do fixture"
    revisit_when: "expansao internacional"
  - area: enterprise-tiering
    reason: "sem cliente enterprise no horizonte do fixture"
---

# Pricing Experiments (fixture)

Artefato empirico PRE-CANONICAL (`pointed_from_briefing: false`). Existe em
`core/` mas ainda nao foi apontado pelo briefing via `/canonize`. NAO vira node
`core:` nem edge — mas ENTRA no `core_index[]` como `state: pre_canonical`, para
que a visao pre-canonical do `project-structure-curator` (idade + nudge de
canonizacao) tenha fonte de dados. `created_at` estampado alimenta o overlay de
idade computado no read-time (nao materializado no roster).
