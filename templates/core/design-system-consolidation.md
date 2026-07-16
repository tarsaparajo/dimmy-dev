---
core_artifact_id: "design-system-{doc-slug}"
canonical_topic: "design_system"
ds_doc_kind: "tokens | element_inventory | motion_summary | shells_paradigms | asset_inventory | lexicon_pointers"
binding_status: "derived_consolidation"
pointed_from_briefing: false
derived_from:
  - source: "{fonte-consolidada}"
    version: "{version-ou-hash}"
graph_run_id: "{run_id}"
generated_at: "{ISO-8601}"
regenerable: true
---

# {Titulo do doc consolidado}

> Derivado de {fontes}. Nao editar a mao — regenerar via `/design consolidate`.

<!-- Para ds_doc_kind: tokens — as 3 camadas DTCG como blocos JSON dentro do .md (P15). Referencia SEMPRE nomes das camadas 1-2 (nunca hex solto). -->

## Reference (primitivos — de core/brand/03-brand-decisions.md)

```json
{
  "color": { "ink": { "$value": "#...", "$type": "color" } },
  "font": { "display": { "$value": "...", "$type": "fontFamily" } },
  "space": { "unit": { "$value": "8px", "$type": "dimension" } }
}
```

## Semantic (papel — de core/art-direction/ blocos por secao)

```json
{
  "surface": { "page": { "$value": "{color.paper}", "$type": "color" } },
  "text": { "heading": { "$value": "{color.ink}", "$type": "color" } }
}
```

## Component (aplicacao — de core/art-direction/ por element key)

```json
{
  "pricing": { "card": { "border": { "$value": "{surface.page}", "$type": "color" } } }
}
```

<!-- Para os demais ds_doc_kind (element_inventory / motion_summary / shells_paradigms / asset_inventory / lexicon_pointers): substituir os blocos JSON acima pela consolidacao correspondente da fonte, sempre com proveniencia declarada. -->
