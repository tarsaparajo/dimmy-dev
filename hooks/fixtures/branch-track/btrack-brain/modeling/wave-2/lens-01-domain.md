---
id: lens-01-domain
lens_number: 1
wave: 2
description: "Dominio do TRUNK (fixture) — bounded context de pagamentos."
sources:
  - path: briefing/briefing.md
  - path: briefing/parts/03-payments.md#partner-payments-engine
---

# Lente 01 — Domain (trunk, fixture)

Gemeo de TRUNK da lente sombreada. Declara `frontmatter.id: lens-01-domain` —
o MESMO id do gemeo de branch em
`modeling/branches/001-checkout/wave-2/lens-01-domain.md`, porque os templates
nao tem discriminador de branch.

Ate v1.70.0 os dois colapsavam em `modeling:lens-01-domain` e este arquivo
(ordenado depois de `branches/` no glob) sobrescrevia o da branch no dicionario
de nodes. Desde v1.71.0 o de branch e `modeling:lens-01-domain@checkout` e os
dois coexistem — o de trunk permanece byte-identico.
