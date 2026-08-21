---
core_artifact_id: "brandbook-plan-{nanoid}"
canonical_topic: "brand_identity"
brand_doc_kind: "brandbook_plan"
stage_progress: "B6"
concept_phase: "concretization"
enrichment_status: "{status}"
expressiveness_target: "{target}"
plan_approved: false
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-24-positioning"]
canonical_description: "O plano do brand book: o arco + todas as laminas por escrito, sob gate bloqueante"
---

# Brandbook Plan — Fase 1

> **`render` recusa rodar sem `plan_approved: true`.** Essa recusa e o mecanismo, nao uma
> cortesia: ela impede que o livro seja decidido lamina a lamina no meio da producao — o que
> produz sequencia sem argumento e faz cada correcao custar uma geracao paga.

## O arco

{TRES A CINCO movimentos. Cada um nomeia as laminas que o compoem e o que o leitor deve sentir
 ou entender ao fim dele. Um brand book sem arco e um catalogo de elementos.}

## As laminas

{Cada lamina com os SETE campos. Nenhum e opcional.}

```yaml
plates:
  - plate: 01
    role: "{o papel na sequencia}"
    content: |
      {O TEXTO REAL da lamina, na voz da marca (Nivel 3) — headline, apoio, legenda.}
    asset_ref: "{slug do ativo APROVADO em assets/institutional/}"   # null se so-tipografica
    composition_case: "{slug de composition/cases/}"
    type_treatment: "{escala, peso e hierarquia, derivados do caso}"
    palette_role: "{quais papeis de cor: fundo, texto, acento}"
    non_negotiable: "{a frase que declara o que a lamina DEVE entregar — o criterio do QA}"
```

## Gate de plano

| Campo | Valor |
|---|---|
| `plan_approved` | {false ate o gate} |
| Aprovado em | {timestamp} |
| Laminas | {N} |
