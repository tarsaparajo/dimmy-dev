# Branch Manifest — {branch-slug}

<!--
Template canonico do branch-manifest. Estrutura completa, regras de validacao e
semanticas dos campos consumidos pelos revisores estao em
`schemas/project/branch-manifest-schema.md`. Consumido por:
evolving-router, evolving-feature, briefing-ingest, sdd-slice, sdd-planner,
gap-radar, wave-reviewer, spec-reviewer, decision-axes-gate, architecture-gate, stack-gate.
-->

---
id: "branch-{branch-slug}"
title: "{titulo-descritivo}"
type: "{feature | new_surface | refinement | strategic_adjustment | correction_with_propagation}"
status: briefing
route: null
created_at: "{ISO-8601}"
merged_at: null
abandoned_at: null
created_by: user

# Fontes (briefing trunk no momento de criacao + ADRs canonicos potencialmente afetados)
sources:
  - path: "briefing/briefing.md"
    type: briefing
    description: "Briefing canonico do trunk no momento de criacao da branch"

# Consumidores (briefing da branch, lentes remodeladas, gates da branch, specs da branch)
# Back-filled pelo brain-map.
consumers: []

# Edges manuais — registrar invalidates explicitos da branch sobre ADRs do trunk
# (sincronizado com canonical_divergences.adr_invalidations)
manual_edges: []
# Exemplo (mode=reopen):
#   - to: "gates/architecture/adr-003-monolito-modular.md"
#     type: invalidates
#     rationale: "branch decide microservicos por requisito de escalabilidade isolada"
#     target_section: null
---

## 1. Origem

```yaml
origin:
  source: "{user_request | implementation_discovery | qa_finding | external_change}"
  description: "{por-que-esta-branch-existe}"
  origin_ref: null

intent:
  purpose: "{extend | adjust | replace | correct_propagated}"
  scope_statement: "{o-que-esta-dentro-do-escopo}"
  out_of_scope: []
  # i18n_targets: ["en-US"]            # OPCIONAL — preencher apenas se branch tem pattern i18n-* ou adiciona/altera locales
  applications_in_scope:                # OBRIGATORIO em v1.2.0+ (P18) — declara aplicacoes que esta branch toca
    backend: []                         # ex.: ["api-core"] ou ["monolith"] ou [] se branch nao toca backend
    frontend: []                        # ex.: ["mobile", "web"] ou [] se branch nao toca frontend
    services: []                        # ex.: ["event-processor"] ou [] se branch nao toca services
```

## 2. Escopo de Impacto

<!-- Preenchido pelo evolving-router apos briefing pronto -->

```yaml
impact:
  touches_briefing_global: null
  briefing_global_sections_affected: []

  touches_modeling: null
  lenses_to_remodel: []
  # Cada item: { lens, wave, phase, status, reason, branch_path }

  waves_with_dag: []
  # Cada item: { wave, reason, mode (independent | derived_from_trunk), status, branch_path }

  gates_affected: []
  # Cada item: { gate, mode (reopen | extend), reason, status, adr_refs[], mode_doc_ref }

  transversal_reruns: []
  # v1.66.0+ (Evolving 360) — capacidades transversais / da fase de briefing re-executadas por esta
  # branch (rebrand, re-scan de seguranca, re-harness, re-compliance, deepen, etc).
  # Preenchido pelo evolving-router (Rota F) + evolving-feature (ripple Camada 1.6).
  # Cada item: { capability, trigger, mode (overwrite_refresh | dated_round), status, round_ref,
  #              track_origin, canonized_in_branch, canonical_anchors[], canonization_promotion,
  #              required_changes[] }
  # capability: security | harness | system-planes | data-vision | devops | compliance (v1.70.0+) |
  #             architecture-vision | brand | product-defense | solution-design |
  #             component-orchestration | deepen | completeness-audit | product-vision
  # canonized_in_branch / canonical_anchors[] / canonization_promotion sao v1.69.0+ (Canonize 360):
  #   o artefato core/{cap}/ permanece GLOBAL; o que e track-aware e o APONTAMENTO gravado no
  #   briefing da track ativa, promovido ao trunk no merge sob human-gate.
  # Cada item de required_changes: { target (brain | code), anchor, change,
  #                                  disposition (route_to_sdd | defer) }
  # Roster completo dos campos: schemas/project/branch-manifest-schema.md#impact.transversal_reruns

  core_artifacts_affected: []
  # v1.66.0+ — substratos core/ que esta branch impacta mesmo sem re-run completo.
  # Cada item: { core_topic, relation (reruns | consumes | invalidates_assumption), note }
  # Roster completo: schemas/project/branch-manifest-schema.md#impact.core_artifacts_affected

canonical_divergences:
  adr_invalidations: []
  # Cada item: { trunk_adr_ref, branch_revision_adr_ref, severity, human_gate_etapa_1, human_gate_etapa_2, user_justification }

  dag_axis_reopened: []
  # Cada item: { lens, wave, axis_name, trunk_choice, branch_choice, severity, rationale }

  modeling_semantic_shifts: []
  # Cada item: { lens, wave, concept, trunk_position, branch_position, severity, detected_by }
```

## 3. Propagacao para Briefing Global

```yaml
global_propagation:
  status: pending
  sections_propagated: []
  sections_pending: []
  human_gate_log: []
```

## 4. Rastreabilidade SDD

```yaml
sdd_tracking:
  new_deliveries: []
  existing_specs_affected: []
  existing_slices_affected: []
  branch_specs: []
  # Cada item: { spec_id, status, branch_path, spec_review_ref }
  paralyzed_slices: []
  substrate_update_needed: null
  substrate_update_status: null
```

## 5. Rastreabilidade de Reviews

```yaml
reviews:
  wave_reviews: []
  # Cada item: { wave, review_ref, timestamp, blockers_count, override_log }

  spec_reviews: []
  # Cada item: { spec_id, review_ref, timestamp, blockers_count, override_log }
```
