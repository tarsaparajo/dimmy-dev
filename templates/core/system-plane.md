---
core_artifact_id: "system-plane-{plane_id}-{nanoid}"
canonical_topic: "system_planes"
plane_id: "{plane_id}"
plane_number: {plane_number}
plane_name: "{plane_name}"
harness_dimensions_materialized: [{dimensions}]
enrichment_status: "{status}"
archetype_identified: "{archetype}"
stack_bindings_declared: {bool}
stack_bindings_declared_in_briefing: [{stacks}]
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: [{lenses}]
file_kind: "plane_readme"
---

# Plane {plane_number} — {plane_name}

**Harness Dimensions materializadas:** `[{dimensions}]`
**Arquetipo neste projeto:** {archetype}.
**Status:** {status}.

## Funcao no projeto

{2-4 paragrafos densos sobre como este plane se manifesta no projeto especifico.}

## Contratos de fronteira

### Input contract
{Schema do que recebe do plane anterior.}

### Output contract
{Schema do que entrega para o proximo plane.}

### Side outputs (quando aplicavel)
{Eventos para Observability, audit entries para Persistence, etc.}

## Componentes recorrentes presentes neste projeto

Ver `components.md`.

## Eixos de decisao escolhidos

Ver `decisions.md` — eixos com opcao escolhida + racional + trade-offs + stack binding.

## Failure modes aplicaveis

Ver `failure-modes.md` — linhas gerais.

## Anti-padroes possiveis neste plane

Ver `failure-modes.md` secao anti-padroes + `../../_anti-patterns-catalog.md` para cross-plane.

## Stack bindings (quando aplicavel)

Ver `stack-bindings.md` — quando briefing declarou stack, mapeamento canonico.

## Cross-references com outras lentes

{Lentes consumidoras + pontos de cruzamento.}

> Para detalhamento na modelagem (Lente {N}): {pontos a destrinchar}.
