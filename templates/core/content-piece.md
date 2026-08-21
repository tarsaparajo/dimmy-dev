---
core_artifact_id: "content-{group}-{slug}-{nanoid}"
canonical_topic: "content_corpus"
content_doc_kind: "piece"
content_family: "{F1 | F5 | F6}"
content_group: "{grupo}"
sensitivity: "normal"
human_gate_at: null
legal_disclaimer_present: false
pre_modeling_draft: false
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
related_lenses: ["lens-29-content"]
canonical_description: "{o que esta peca de conteudo entrega}"
---

# {Titulo da peca}

> **Nivel 3** no locale primario: ortografia completa, **sem travessao**, **sem emoji** por padrao
> (override so com sanção declarada de marca). Voz e modulação de canal conforme
> `core/brand/04-brand-voice.md`.

## Contexto

| Campo | Valor |
|---|---|
| Superfície | {onde aparece} |
| Gatilho | {o que a dispara} |
| Substância | {as fontes, graph-first} |
| Chave de i18n | {prefixo.chave | não aplicável} |

## O texto

{O texto real. Materializado — não inventado: ancora no phrasebook, na lente ou no `core/` que
 modela o território. Respeita o **espaço negativo** do product-defense.}

## Notas de materialização

{O que a implementação precisa saber para adaptar sem mudar a mensagem: limite de caracteres do
 canal, variáveis interpoladas, o que muda entre plataformas.}
