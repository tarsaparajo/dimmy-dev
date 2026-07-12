---
type: lens_portal_stack_refinement_axis_cross
lens_number: {NN}                                  # 01..32
lens_slug: "{slug-da-lente}"
stack_slug: "{slug-da-stack}"                      # ex.: slug de uma stack decidida no Stack Gate
portal_version: "1.0.0"
last_updated_at: "{ISO-8601}"
plugin_introduced_at: "1.33.0"
---

# Portal Axis-Cross — Lente {NN}: {Nome da Lente} (refinamento sob stack {Stack})

**Tipo:** Documento canonico de refinamento de eixos de decisao para uma STACK especifica.
**Heranca canonica:** complementa `_core/MODELING_PORTAL/core/lens-{NN}-{slug}/axis-cross.md`. NAO duplica; refina os eixos ja existentes com bindings conceituais da stack.
**Companheiro:** `_core/MODELING_PORTAL/stack-refinements/{stack-slug}/lens-{NN}-{slug}/taxonomy.md`.

> **Nivel — agnostico de API-literal:** bindings conceituais, nunca nomes literais de API (resolvidos via Context7 em runtime).

---

## Bindings conceituais sobre os eixos da lente

Quais eixos de decisao da lente ganham binding conceitual quando a stack e `{stack}`. Cada linha
mapeia um eixo (do core) a um padrao conceitual do ecossistema — recomendacao, nao imposicao.

| Eixo da lente (core) | Binding conceitual sob {stack} | Observacao |
|----------------------|-------------------------------|------------|
| `{eixo}` | [padrao conceitual do ecossistema] | recomendacao |

---

## Regras invalidas stack-specific

Combinacoes que, sob esta stack, sao incoerentes e disparam PAUSA (human-gate) na modelagem —
extensao das regras invalidas do core.

| Regra | Combinacao | Acao |
|-------|-----------|------|
| `{R-nova}` | [combinacao stack-specific] | PAUSAR / AVISAR |

---

## Referencias cruzadas

- **Axis-cross core desta lente:** `_core/MODELING_PORTAL/core/lens-{NN}-{slug}/axis-cross.md`
- **Taxonomy do refinamento:** `_core/MODELING_PORTAL/stack-refinements/{stack-slug}/lens-{NN}-{slug}/taxonomy.md`
- **Indice:** `_core/MODELING_PORTAL/README.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | {ISO-8601} | Versao inicial. |
