---
id: slice-spec-001-payments
status: specified
description: "Slice spec da BRANCH checkout (fixture) — mesmo id do gemeo de trunk."
anchor_refs:
  domain_refs:
    - path: modeling/branches/001-checkout/wave-2/lens-01-domain.md
  data_refs:
    - path: modeling/wave-2/lens-01-domain.md
---

# Slice Spec 001 — Pagamentos (branch checkout, fixture)

Gemeo de BRANCH da delivery 001. Declara o MESMO `frontmatter.id` do gemeo de
trunk (`slice-spec-001-payments`) — segunda prova da colisao B-2, agora no
namespace `sdd:`, onde o sufixo tem de conviver com o filtro por PREFIXO
(`node_id LIKE 'sdd:slice-spec-%'`) de `derive_counters`: `@checkout` e SUFIXO,
entao a delivery de branch continua contando.

Sombreia o gemeo de trunk com edges divergentes (2 na branch, 1 no trunk,
nenhum par `(to, type)` em comum).
