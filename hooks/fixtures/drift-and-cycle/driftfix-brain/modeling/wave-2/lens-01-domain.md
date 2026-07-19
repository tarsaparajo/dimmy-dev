---
lens_number: 1
wave: 2
provenance:
  consults_canonical:
    - path: _core/MODELING_PORTAL/core/lens-01-domain/taxonomy.md
      consultation_kind: lens_portal_taxonomy
      outcome: modeled
      portal_version_at_consultation: "1.0.0"
    - path: _core/MODELING_PORTAL/core/lens-01-domain/axis-cross.md
      consultation_kind: lens_portal_axis_cross
      outcome: modeled
      portal_version_at_consultation: "1.0.0"
---

# Lente 01 — Domain (fixture)

Lente fixture que consulta o portal canonico (taxonomy + axis-cross) via
`provenance.consults_canonical`. Prova o `lens_portal_consultation_index`
deterministico: `complete: true` (ambos os edges de portal presentes,
consultation_kind lens_portal_taxonomy + lens_portal_axis_cross).
