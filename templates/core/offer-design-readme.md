---
core_artifact_id: "offer-design-readme-{nanoid}"
canonical_topic: "offer_design"
offer_doc_kind: "readme"
offer_id: null
run_id: null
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
canonical_description: "Inventario e estado das rodadas de desenho de oferta"
---

# Offer Design — {projeto}

## Estado

| Oferta | Rodada | Veredito etico | Estado |
|---|---|---|---|
| {offer-id} | {run_id} | {passed / …} | {…} |

## O universo declarado

Ver `_recon.md` (revisao {n}): **{N} ofertas**, fonte `{universe_source}`.

## Fronteira

Esta capacidade estrutura a **proposta**. O que o produto E vem de `core/product-defense/`
(e prevalece em divergencia); o que o mercado entrega vem de `core/benchmark/`; quando cada
capacidade chega vem de `core/launch-strategy/`. **O numero do preco e do operador.**
