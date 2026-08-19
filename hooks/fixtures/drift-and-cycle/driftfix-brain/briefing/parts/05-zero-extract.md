---
id: briefing-part-05-zero-extract
parent: briefing/briefing.md
split_axis: parts
discriminator: zero-extract
reading_contract: fragment_of_cohesive_set
sources: [{path: briefing/briefing.md, type: briefing, description: "fluxo YAML — LIDO desde a v1.120.0"}]
consumers:
  - caminho: briefing/parts/04-monetization.md
    tipo: briefing
must_read_together_with:
  - briefing/parts/04-monetization.md
---

# Parte 05 — fixture de zero-extraction

Fixture de tres formas, uma por proposito.

`sources` esta em **YAML de fluxo top-level**. Ate a v1.119.0 o extrator devolvia
ZERO para ela e o detector `frontmatter_zero_extraction` (v1.74.0+) era o unico
sinal. Desde a v1.120.0 a forma e **lida** (`_split_flow_sequence`): serve de
contraprova de que afiar o extrator desligou o alarme pelo motivo certo.

`consumers` usa **sub-chaves fora do vocabulario fechado** (`caminho`/`tipo` em
vez de `path`/`type`). O parser YAML aceita, `_list_of_maps` descarta cada
sub-chave desconhecida, o item fica vazio e a chave extrai ZERO — e e este o
dialeto que o detector precisa continuar acusando.

`must_read_together_with` usa bloco indentado e extrai normalmente: serve de
contraprova de que o detector nao acusa a forma correta.
