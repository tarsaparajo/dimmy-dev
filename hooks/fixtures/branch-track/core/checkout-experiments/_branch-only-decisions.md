---
core_artifact_id: cd-checkout-experiments-decisions
type: core_artifact
core_kind: decisions_log
created_at: "2026-07-02T10:00:00+00:00"
last_updated_at: "2026-07-03T10:00:00+00:00"
briefing_version_at_creation: "0.4.0"
briefing_version_at_last_update: "0.4.0"
pointed_from_briefing: true
pointed_from_anchors:
  - briefing/branches/001-checkout/branch-briefing.md#apontamento-canonico
canonical_topic: checkout-experiments
---

# Checkout Experiments — Decisions Log (fixture)

Artefato empirico CANONIZADO **so na branch** `checkout`: o unico anchor tem o
prefixo `briefing/branches/{NNN}-{slug}/`.

O ARTEFATO segue GLOBAL (nao ha overlay de `core/` por branch — §4.8); o que e
track-aware e o APONTAMENTO. Efeitos derivados esperados:

- node `core:cd-checkout-experiments-decisions` com `track: branch` +
  `branch_slug: checkout` (e a mesma derivacao no `core_index[]`);
- drift comparado contra a versao do **branch-briefing** (`0.5.0`), nao contra a
  do trunk (`0.20.0`): `0.4.0` fica 1 minor atras -> `drift_severity: medium`.
  Contra o trunk seriam 16 minors -> `high`. E a asserção que discrimina os dois
  eixos; com o `branch-briefing.md` ilegivel, o fallback e o trunk (-> `high`).
