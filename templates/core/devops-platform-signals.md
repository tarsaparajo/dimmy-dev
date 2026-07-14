---
core_artifact_id: "devops-platform-signals"
canonical_topic: "devops_architecture"
devops_doc_kind: "platform_signals"
domain_id: null
binding_status: "non_binding_signal"
enrichment_status: "{fully_enriched | canonized}"
platform_archetype_declared: "{cloud_primitives | managed_paas | hybrid | container_platform}"
created_at: "{ISO-8601}"
last_updated_at: "2026-07-13T22:05:14+00:00"
briefing_version_at_creation: "{X.Y.Z}"
briefing_version_at_last_update: "0.3.0"
pointed_from_briefing: false
pointed_from_anchors: []
related_lenses: ["lens-23-platform", "lens-25-release"]
canonical_description: "Sinais de plataforma/stack citados pelo operador — nao-vinculantes, consumidos pelo Stack Gate."
---

# Sinais de Plataforma (nao-vinculantes)

> **Contrato canonico.** Este anexo captura, verbatim, os nomes concretos de stack/plataforma que o operador citou no pre-gate D1-D5. E **nao-vinculante** (`binding_status: non_binding_signal`) — **nao congela nada**. O Stack Gate (Onda 7-8) e o unico ponto de congelamento; ele consome estes sinais conforme a coluna `signal_class`:
>
> - **`operator_selected`** — o operador escolheu explicitamente esta stack. O Stack Gate a apresenta como **opcao principal/recomendacao default** da categoria; so diverge se o operador contrariar explicitamente no proprio gate (evita o gate "alucinar" uma alternativa a uma escolha ja tomada).
> - **`mentioned`** — a stack foi citada como ideia/tendencia. Entrada ponderada; o gate pondera junto com as modelagens e pode divergir com racional.
>
> Papeis/dominios sem sinal declarado sao grau de liberdade total do gate.

## Sinais capturados

| Tecnologia (verbatim) | Dominio / papel que instancia | signal_class | Nota / trade-off |
|-----------------------|-------------------------------|--------------|------------------|
| {ex: GitHub Actions} | ci-quality-gates + cd-gitops-progressive-delivery | operator_selected | {ex: operador ja usa; CI provider default do Stack Gate} |
| {ex: Terraform} | iac-provisioning-drift | operator_selected | {...} |
| {ex: Supabase} | runtime-platform-scaling + data-lifecycle-operations | mentioned | {ex: cogitado; gate pondera vs alternativas} |
| {...} | {...} | {operator_selected \| mentioned} | {...} |

## Nota de consumo pelo Stack Gate

O `gate-stack` (Onda 7-8) le este anexo como sinal. Divergencia entre o sinal e a decisao final do gate:
- Para `operator_selected`: o gate mantem a escolha como recomendacao default; divergir exige contrariedade explicita do operador no gate, registrada com racional.
- Para `mentioned`: o gate pode divergir com racional proprio.

Divergencia pos-gate (o gate fechou diferente do sinal) e reconciliada por `/devops refresh` — os ADRs do gate prevalecem sobre este anexo.
