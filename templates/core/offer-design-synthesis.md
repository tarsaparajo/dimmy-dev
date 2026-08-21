---
core_artifact_id: "offer-design-synthesis-{nanoid}"
canonical_topic: "offer_design"
offer_doc_kind: "synthesis"
offer_id: null
run_id: null
synthesis_revision: 1
enrichment_status: "{status}"
ethics_verdict: "{passed | passed_with_notes | blocked}"
price_decision_owner: "operator"
degraded_without_defense: false
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-24-positioning", "lens-09-variability", "lens-19-cost", "lens-02-requirements"]
canonical_description: "A arquitetura comercial consolidada: como as ofertas se relacionam e o veredito etico do conjunto"
---

# Offer Synthesis — a arquitetura comercial

> **Artefato ESTAVEL**, versionado por `synthesis_revision`. E o mapa que os consumidores leem.

## As ofertas e como se relacionam

| Oferta | Papel | Publico | Degrau na escada |
|---|---|---|---|
| {…} | {…} | {…} | {…} |

## Canibalizacao

{O que compete com o que, e por que isso e aceitavel (ou o que muda para deixar de ser).}

## A escada de compromisso

{A sequencia gratuito -> baixo -> principal, com o valor real entregue em cada degrau.}

## Veredito etico consolidado

| Campo | Valor |
|---|---|
| `ethics_verdict` | {passed / passed_with_notes / blocked} |
| Decisoes com nota | {N} |
| Cross-refs de compliance | {…} |

## O que vai para cada consumidor

| Consumidor | O que ele tira daqui |
|---|---|
| `/content` | e-mails de campanha (F1) |
| `wireframe-extractor` | as secoes de pricing e landing |
| `lens-24-positioning` | o posicionamento comercial |
| `lens-09-variability` | tiering e entitlements |
| `lens-19-cost` | unit economics e o custo da reversao de risco |
