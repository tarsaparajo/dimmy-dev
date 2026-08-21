---
core_artifact_id: "brandbook-plate-{NN}-{nanoid}"
canonical_topic: "brand_identity"
brand_doc_kind: "brandbook_plate"
stage_progress: "B6"
concept_phase: "concretization"
enrichment_status: "{status}"
expressiveness_target: "{target}"
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-24-positioning"]
canonical_description: "Lamina {NN} do brand book: a spec, o veredito de QA e a proveniencia"
---

# Plate {NN} — {papel}

## Spec (do plano aprovado)

| Campo | Valor |
|---|---|
| `content` | {verbatim do plano — nao parafrasear} |
| `asset_ref` | {slug do ativo aprovado, ou null} |
| `composition_case` | {slug} |
| `type_treatment` | {…} |
| `palette_role` | {…} |
| `non_negotiable` | {o criterio do QA} |

## Arquivo

`plate-{NN}.{webp|png}`

## QA

| Campo | Valor |
|---|---|
| Tentativas | {n de 3} |
| Veredito vs `non_negotiable` | {passa / nao passa} |
| Grid respeitado | {sim/nao} |
| Assinatura na posicao + area segura | {sim/nao} |
| Tipografia e paleta corretas | {sim/nao} |
| Aprovacao do operador | {timestamp} |
| Tratamento humano | {null | entrada em `_asset-treatments.md`} |

## Harmonia do livro

| Campo | Valor |
|---|---|
| Veredito | {harmonious / outlier_regenerated / pending} |
