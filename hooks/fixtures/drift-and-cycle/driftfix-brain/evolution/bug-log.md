---
total_entries: 2
entries:
  - entry_id: BUG-001
    date: "2026-08-20T10:00:00+00:00"
    severity: medium
    status: fixed
    brain_impact:
      brain_update_needed: true
      brain_update_ref: modeling/wave-2/lens-01-domain.md
  - entry_id: BUG-002
    date: "2026-08-20T11:00:00+00:00"
    severity: low
    status: open
    brain_impact:
      brain_update_needed: false
manual_edges: []
---

# Bug Log (fixture)

BUG-001 declara `brain_update_needed: true` com `brain_update_ref` e NAO tem
`manual_edges[]` para o alvo — o caso que a regra 7 do bug-log-schema promete
bloquear desde a v0.10.0 sem validador em lugar nenhum (v1.157.0 o cria:
`bug_brain_impact_unlinked`). BUG-002 (`false`) e a contraprova viva.
