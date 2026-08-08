---
id: briefing-part-05-zero-extract
parent: briefing/briefing.md
split_axis: parts
discriminator: zero-extract
reading_contract: fragment_of_cohesive_set
sources: [{path: briefing/briefing.md, type: briefing, description: "fluxo YAML — dialeto que o extrator NAO le"}]
must_read_together_with:
  - briefing/parts/04-monetization.md
---

# Parte 05 — fixture de zero-extraction

Fixture do detector `frontmatter_zero_extraction` (v1.74.0+): a chave `sources`
esta em **YAML de fluxo**. E sintaxe valida, o parser aceita, e o extrator do
brain-map devolve ZERO entradas — sem nenhum sinal ate esta release. A chave
`must_read_together_with`, ao lado, usa bloco indentado e extrai normalmente:
serve de contraprova (o detector nao pode acusar a forma correta).
