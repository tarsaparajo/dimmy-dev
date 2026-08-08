---
id: briefing-part-06-dup-key
parent: briefing/briefing.md
split_axis: parts
discriminator: dup-key
status: draft
reading_contract: fragment_of_cohesive_set
status: ratified
---

# Parte 06 — fixture de chave duplicada

Fixture do detector `duplicate_frontmatter_key` (v1.74.0+). A chave `status`
aparece duas vezes com valores DIVERGENTES. Parsers permissivos aplicam
last-wins em silencio; parsers estritos erram. Um artefato que so funciona sob o
parser mais permissivo da cadeia nao e um artefato valido.
