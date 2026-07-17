---
core_artifact_id: product-tribunal-{run_id}-roster-{nanoid}
canonical_topic: "product_tribunal"
type: core_artifact
core_kind: freeform
file_kind: tribunal_roster
tribunal_run_id: "{run_id}"
critique_target:
  path: "{target_path}"
  kind: "{product_vision | briefing | core_substrate}"
  version: "{target_version}"
non_binding_upstream: true
immutable_run: true
authorities_activated: [{authority_ids}]
authorities_dismissed: [{dismissed_ids}]
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Convocacao do Tribunal — {run_id}

> **A convocacao aprovada desta rodada** (o indice da rodada — nao ha `AGENTS.md`).
> **Alvo:** `{target_path}` (v{target_version}).
> **Estado:** material de trabalho nao-canonico.

## Alvo criticado

- **Path:** `{target_path}`
- **Tipo:** {product_vision | briefing | core_substrate}
- **Versao do briefing na leitura:** {target_version}
- **Afirmacoes ancoraveis detectadas:** {N}

## A autarquia convocada ({N}/7)

| # | Autoridade | `authority_id` | Municao de dominio | Substrato |
|---|-----------|----------------|--------------------|-----------|
| 01 | Product Strategy | `product-strategy` | {dominio} | `authority-01-product-strategy.md` |
| 02 | Business Model & Unit Economics | `business-model` | {dominio} | `authority-02-business-model.md` |
| ... | ... | ... | ... | ... |
| 07 | The Adversary (Pre-mortem) | `adversary-premortem` | {dominio} | `authority-07-adversary-premortem.md` |

## Autoridades dispensadas (auditavel)

| Autoridade | Por que dispensada nesta rodada |
|-----------|---------------------------------|
| {autoridade} | {justificativa — o alvo nao toca este territorio de forma criticavel} |

> O Adversary (07) **nunca** e dispensado — o piso adversarial e inviolavel.

## Como ler esta rodada

- Cada `authority-NN-*.md` e uma **critica completa** por uma lente senior, com achados ancorados no alvo, cada um com severidade, horizonte e trade-off.
- `_verdict.md` **sintetiza** todas as lentes e emite o **veredito de prontidao** (`advance` \| `iterate`).
- Estado nao-canonico: o que fazer com esta rodada e decisao do operador (canonizar, absorver, aprofundar, descartar).
