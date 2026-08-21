---
core_artifact_id: "content-inventory-{nanoid}"
canonical_topic: "content_corpus"
content_doc_kind: "inventory"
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
related_lenses: ["lens-29-content", "lens-20-governance", "lens-28-privacy", "lens-30-support"]
canonical_description: "O universo declarado de conteudo do produto — o denominador que semeia o content_surface_inventory da Lente 29"
---

# Content Inventory — o universo declarado

> **Nenhuma escrita comeca antes do gate.** A lista e decisao de produto: quantas pecas, que papel
> cumprem, se o produto de fato as quer. O agente propoe; o operador aprova.
>
> Este inventario **semeia** o `content_surface_inventory` da Lente 29 — que ate aqui nascia vazio
> ou era montado do zero na modelagem.

## As pecas

{Toda peca com `source_excerpt`. Inventar demanda por simetria — "todo produto tem newsletter" —
 enche o corpus de conteudo que ninguem pediu, e cada linha inventada vira texto escrito.}

```yaml
pieces:
  - piece_id: "{slug}"
    surface: "{onde ela aparece}"
    family: "{F1 | F4 | F5 | F6}"     # F2/F3 sao da implementacao — model-facing
    group: "{notifications | emails_transactional | emails_marketing | products | legal | seo | help | onboarding | project_specific}"
    substance_source: ["{graph-first — NUNCA vazio}"]
    authoring_owner: "content-writer"
    sensitivity: "{normal | legal_requires_human_gate}"
    source_excerpt: "{o trecho que originou a peca}"
    status: "{pending | written | waived}"
    waive_reason: null
```

## O universo

| Campo | Valor |
|---|---|
| `universe_size` | {N pecas} |
| `universe_source` | {de onde saiu a lista} |
| **`gate_approved_at`** | {timestamp — OBRIGATORIO antes de qualquer escrita} |

## Fora deste corpus, por exclusao declarada

**F2 (model-facing) e F3 (schema-como-conteudo)** — prompt de sistema, descricao de tool, prompt de
guardrail, rubrica de judge, item de golden, descricao de campo de schema. Eles nao carregam voz de
marca (precisao semantica governa) e dependem de decisoes que **so existem no impl-time**. Escreve-los
aqui seria escrever contra um contrato que ainda nao existe. Ficam com o `content-writing-protocol`
F2/F3 e com `impl-backend`/`impl-eval-executor`.
