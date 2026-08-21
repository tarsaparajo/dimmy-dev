# Schema: Lente 24 — Positioning

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 0
**Agente:** agents/modeling/wave-0/lens-24-positioning.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: go_to_market
    options_catalog: "sales_led | product_led | community_led | hybrid"
  - axis_id: competitive_category
    options_catalog: "existing | new_category | reframe"
  - axis_id: primary_moats
    options_catalog: "string[]  # network_effect, switching_cost, proprietary_data, brand, scale, integration, ip"
  - axis_id: pricing_model
    options_catalog: "flat | per_seat | per_usage | per_tier | freemium | hybrid"
  - axis_id: channels
    options_catalog: "string[]  # self_service, app_stores, marketplaces, partners, direct_sales"
  - axis_id: buyer_persona
    options_catalog: "same_as_user | distinct | multiple"
  - axis_id: seo_strategy
    options_catalog: "none | basic | content_led | programmatic"
  - axis_id: brand_voice
    options_catalog: "informal | documented | documented_with_glossary"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Posicionamento e narrativa de produto: proposta de valor, job-to-be-done, publico-alvo, categoria de mercado, concorrentes, moats, narrativa, tom de voz, identidade verbal e visual, pricing, canais, SEO.

## Referencias Cruzadas Esperadas

Alimenta: Lente 2 (requisitos), Lente 5 (experiencia), Lente 15 (oportunidades), Lente 19 (custo). Alimentada por: briefing.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 24
  feeds:
    - endpoint: "lens-01"
      provenance: "both_sides"
    - endpoint: "lens-02"
      note: "requisitos"
      provenance: "both_sides"
    - endpoint: "lens-05"
      note: "experiencia"
      provenance: "both_sides"
    - endpoint: "lens-15"
      note: "oportunidades"
      provenance: "both_sides"
    - endpoint: "lens-19"
      note: "custo"
      provenance: "both_sides"
    - endpoint: "lens-20"
      provenance: "both_sides"
    - endpoint: "lens-29"
      note: "posicionamento"
      provenance: "both_sides"
  fed_by:
    - endpoint: "briefing"
      provenance: "external_endpoint"
    - endpoint: "lens-15"
      note: "posicionamento"
      provenance: "both_sides"
    - endpoint: "lens-19"
      note: "posicionamento — via `pricing_inputs` da fase 2 leve, v1.53.0+"
      provenance: "both_sides"
```

## Territorio Governado (v1.152.0+)

> **Bloco autoritativo.** O bloco YAML abaixo e a **fonte da verdade** do
> territorio desta lente. O mapa `_core/LENS_TERRITORY_MAP.md` e DERIVADO
> destes blocos por `hooks/derive_lens_territory.py` — nunca escrito a mao.
> Ausencia do bloco **derruba o derivador**: e o que garante 32/32 e impede
> uma lente de sumir do denominador em silencio.
>
> **A classe e universal; o glob e do projeto.** Um Next+Drizzle e um
> Django+Postgres realizam `persistence_schema` com caminhos diferentes — a
> traducao classe -> caminho vive em `sdd/substrate.md#territory_map`, sob
> human-gate.

```yaml
governs:
  lens: 24
  strategic: true
  strategic_rationale: >-
    Posicionamento decide o que o produto E no mercado. Nenhum arquivo do
    repositorio muda quando ele muda — e essa e a definicao de estar fora do
    territorio.
  classes: []
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
