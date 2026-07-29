---
id: slice-spec-002-checkout
status: specified
description: "Slice spec so da BRANCH checkout (fixture) — sem gemeo de trunk."
anchor_refs:
  domain_refs:
    - path: modeling/branches/001-checkout/wave-2/lens-01-domain.md
---

# Slice Spec 002 — Checkout (branch checkout, fixture)

Delivery que existe SO na branch. Nao tem gemeo de trunk, entao nao entra no
`shadowed_in_branch[]` — mas conta em `deliveries_spec` da track `checkout`
(que fica em 2, contra 1 do trunk).
