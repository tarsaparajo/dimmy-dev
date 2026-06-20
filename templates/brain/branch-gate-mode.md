# Branch Gate Mode — {gate} (branch: {branch-slug})

---
id: "gate-{architecture|stack}-mode-{branch-slug}"
gate: "{architecture | stack}"
mode: "{extend | reopen}"
branch_ref: "branch-{branch-slug}"
created_at: "{ISO-8601}"
created_by: "{architecture-gate | stack-gate}"

# Fontes (manifest da branch + ADRs canonicos do trunk afetados)
sources:
  - path: "briefing/branches/{NNN}-{branch-slug}/branch-manifest.md"   # v1.7.0+ — pasta numerada cronologicamente (NNN zero-padded); ver _core/BRANCH_FOLDER_NAMING.md
    type: manifest
    description: "Manifest da branch declarando intent e impact"

# Consumidores (ADRs da branch criados sob este modo)
consumers: []

# Edges manuais — em mode=reopen, declarar invalidates explicitos
# (sincronizado com adrs_invalidated[])
manual_edges: []
---

## Modo

**`{mode}`**

## Razao (declaracao da branch)

{justificativa-ancorada-no-briefing-e-intent-da-branch}

## Branch Intent

```yaml
purpose: "{extend | adjust | replace | correct_propagated}"   # do branch-manifest.md#intent
scope_statement: "{escopo-declarado}"
out_of_scope: ["{item-1}", "{item-2}"]
```

## Slots tocados

<!-- Lista das camadas/categorias que esta branch toca dentro do gate -->

```yaml
slots_touched:
  - slot: "{nome-da-camada-ou-categoria}"
    type: "{new_slot | existing_slot}"          # new_slot exigido para mode=extend
    rationale: "{por-que-esta-branch-toca-este-slot}"
```

## ADRs invalidados (apenas mode=reopen)

```yaml
adrs_invalidated:
  - trunk_adr_ref: "gates/{gate}/adr-NNN-*.md"
    branch_revision_adr_ref: "gates/branches/{NNN}-{branch-slug}/{gate}/adr-NNN-revision-*.md"   # v1.7.0+ — pasta numerada
    reason: "{razao-da-invalidacao}"
```

## Justificativa do usuario (apenas mode=reopen)

<!-- Texto livre registrado durante human-gate em duas etapas -->

> {justificativa-do-usuario}

```yaml
human_gate:
  etapa_1_at: "{ISO-8601}"
  etapa_1_alternatives_considered: ["{alt-1}", "{alt-2}"]
  etapa_2_at: "{ISO-8601}"
  etapa_2_user_confirmation: "{texto-de-confirmacao}"
```

## Cascata de invalidacao (apenas mode=reopen)

```yaml
invalidation_cascade:
  lenses_affected:
    - lens: <numero>
      wave: <N>
      reason: "{como-este-adr-invalidado-afeta-a-lente}"
      remodel_status: pending | in_progress | complete
  specs_affected:
    - spec_ref: "{path}"
      reason: "{como-afeta}"
```

## Consolidacao no merge

<!-- Preenchido quando a branch faz merge -->

```yaml
merge_resolution:
  merged_at: null | "{ISO-8601}"
  consolidated_adrs:
    - adr_ref: "gates/branches/{NNN}-{branch-slug}/{gate}/adr-NNN-*.md"   # v1.7.0+ — pasta numerada
      consolidated_into: "{path-no-consolidado}"
  trunk_adrs_superseded:                          # apenas mode=reopen
    - trunk_adr_ref: "gates/{gate}/adr-NNN-*.md"
      superseded_by: "{branch-revision-adr-ref}"
      flag_added: true
```
