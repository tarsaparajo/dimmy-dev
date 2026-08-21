---
core_artifact_id: "content-readme-{nanoid}"
canonical_topic: "content_corpus"
content_doc_kind: "readme"
content_family: null
content_group: null
sensitivity: "normal"
human_gate_at: null
legal_disclaimer_present: false
pre_modeling_draft: false
reconciled_after_lenses_at: null
voice_ref: "core/brand/04-brand-voice.md"
degraded_without_voice: false
locale: "{locale_primario}"
i18n_key_prefix: null
enrichment_status: "{status}"
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-29-content", "lens-20-governance", "lens-28-privacy"]
canonical_description: "Inventario e estado do corpus de conteudo do produto"
---

# Content Corpus — {projeto}

## Estado contra o denominador

| Família | Grupo | Peças no inventário | Escritas | Waived (com razão) |
|---|---|---|---|---|
| F1 | notifications | {N} | {M} | {K} |
| F1 | emails/transactional | {…} | {…} | {…} |
| F1 | emails/marketing | {…} | {…} | {…} |
| F4 | legal | {…} | {…} | {…} |
| F5 | help | {…} | {…} | {…} |
| F6 | seo · products · project_specific | {…} | {…} | {…} |

## Pendências de gate legal

{Toda peça F4 sem `human_gate_at` ou sem `legal_disclaimer_present: true` é
 `content_fidelity_gap / legal_gate_missing` (`critical`).}

## Reconciliação pendente

{Peças com `pre_modeling_draft: true` e `reconciled_after_lenses_at: null` depois de as
 Lentes 20/28 fecharem.}

## A fronteira

O `core/` é a **fonte**; o código é a **materialização**. Quando divergem, quem se ajusta é o
`core/` — e o ajuste é feito, não adiado. *Um corpus que diverge do produto por três releases
deixa de ser consultado, e um corpus não consultado é pior que nenhum, porque parece cobertura.*
