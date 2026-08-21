# Schema: Lente 26 — Analytics

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 8
**Agente:** agents/modeling/wave-8/lens-26-analytics.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: event_taxonomy
    options_catalog: "none | ad_hoc | structured_naming | automated_governance"
  - axis_id: warehouse
    options_catalog: "none | single_warehouse | warehouse_plus_lake | lakehouse"
  - axis_id: semantic_layer
    options_catalog: "none | dbt | cube | custom"
  - axis_id: experimentation
    options_catalog: "none | manual_ab | platform_ab | bayesian_bandit"
  - axis_id: north_star
    options_catalog: "none | single_metric | metric_tree | metric_tree_per_segment"
  - axis_id: data_democratization
    options_catalog: "engineering_only | self_service_bi | embedded_analytics"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Dados de Produto e Experimentacao: taxonomia de eventos, warehouse, A/B testing, north star, semantic layer.

## Referencias Cruzadas Esperadas

Alimenta: Lente 15 (oportunidades). Alimentada por: Lente 17 (observabilidade), Lente 2 (requisitos), Stack Gate.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 26
  feeds:
    - endpoint: "lens-15"
      note: "oportunidades"
      provenance: "both_sides"
  fed_by:
    - endpoint: "gate-stack"
      provenance: "external_endpoint"
    - endpoint: "lens-02"
      note: "requisitos"
      provenance: "both_sides"
    - endpoint: "lens-17"
      note: "observabilidade"
      provenance: "both_sides"
    - endpoint: "lens-19"
      note: "analytics — contrato de cost-attribution, v1.53.0+"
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
  lens: 26
  strategic: false
  classes:
    - class: analytics_surface
      role: primary
      rationale: >-
        a taxonomia de evento, o experimento e a metrica de produto sao o
        artefato
    - class: event_contract
      role: secondary
      rationale: >-
        evento de produto e evento; o nome e o payload envelhecem igual
```


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
