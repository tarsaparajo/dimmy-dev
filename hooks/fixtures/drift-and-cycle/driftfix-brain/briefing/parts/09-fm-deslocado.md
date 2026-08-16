# Parte 09 — fixture de frontmatter deslocado

---
id: briefing-part-09-fm-deslocado
parent: briefing/briefing.md
split_axis: parts
discriminator: fm-deslocado
reading_contract: fragment_of_cohesive_set
sources: []
must_read_together_with:
  - briefing/parts/04-monetization.md
---

Fixture do detector `frontmatter_not_at_position_zero` (v1.110.0+).

O bloco YAML acima esta **integro e bem formado** — e comeca na linha 3, nao na
linha 1. `split_frontmatter` usa `re.match`, que ancora no INICIO da string:
para o motor, este arquivo simplesmente **nao tem frontmatter**. `id`, `parent`,
`sources` e `must_read_together_with` nao sao lidos, e nada reclama — porque
ausencia de frontmatter e um estado legitimo, indistinguivel deste.

E a assinatura exata do defeito medido nos proprios templates do plugin: 12 de
14 tinham linha 1 diferente de `---`, e quatro deles sao semeados verbatim pelo
`render_init.py` em todo `/init`.
