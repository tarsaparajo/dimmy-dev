---
core_artifact_id: "content-legal-{slug}-{nanoid}"
canonical_topic: "content_corpus"
content_doc_kind: "piece"
content_family: "F4"
content_group: "legal"
sensitivity: "legal_requires_human_gate"
human_gate_at: null
legal_disclaimer_present: true
pre_modeling_draft: true
reconciled_after_lenses_at: null
voice_ref: "core/brand/04-brand-voice.md"
degraded_without_voice: false
locale: "{locale_primario}"
i18n_key_prefix: "{prefixo | null}"
enrichment_status: "{status}"
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-20-governance", "lens-28-privacy", "lens-29-content"]
canonical_description: "{termos de uso | politica de privacidade | politica de cookies} — RASCUNHO sob human-gate"
---

# {Título do documento legal}

> ## ⚠ Este documento é um RASCUNHO e NÃO é aconselhamento jurídico
>
> Ele foi redigido a partir do que o briefing e `core/compliance/` declaram sobre o que o produto
> faz. **Exige revisão jurídica humana antes de entrar no produto.** O plugin rascunha; nunca
> publica.
>
> | Campo | Valor |
> |---|---|
> | `pre_modeling_draft` | {true enquanto as Lentes 20/28 não fecharam} |
> | `human_gate_at` | {timestamp da aprovação — OBRIGATÓRIO} |
> | `reconciled_after_lenses_at` | {timestamp da reconciliação pós-modelagem} |

## Substância

| Origem | O que ela sustenta |
|---|---|
| `core/compliance/{domínio}.md` | {o regime e a obrigação} |
| briefing §{seção} | {o que o produto de fato faz} |

**Obrigações com dono em outro protocolo entram como cross-reference, nunca duplicadas:**

| Obrigação | Dono downstream | Referência |
|---|---|---|
| {…} | {security domínio N / devops / data-vision / Lente N / processo humano} | {…} |

## O texto

{O texto real, em Nível 3 no locale primário. Reflete o que o produto FAZ, conforme materializado —
 nunca o que seria bom que ele fizesse.}

## Reconciliação

{Fechadas as Lentes 20 e 28, `/content refresh legal` volta e ajusta. Registrar aqui o que mudou
 e por quê. O human-gate e o disclaimer valem NAS DUAS passadas.}
