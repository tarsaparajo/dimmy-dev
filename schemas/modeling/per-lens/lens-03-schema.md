# Schema: Lente 03 — Data

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 3
**Agente:** agents/modeling/wave-3/lens-03-data.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: database_categories
    options_catalog: "relational_only | relational_kv | relational_document | polyglot_complete"
  - axis_id: consistency_model
    options_catalog: "strong_global | strong_local_eventual | eventual_crdt | causal"
  - axis_id: cqrs_position
    options_catalog: "none | per_sensitive_context | systemic"
  - axis_id: schema_evolution
    options_catalog: "always_additive | additive_with_window | big_bang"
  - axis_id: lineage
    options_catalog: "not_tracked | analytical_pipelines | end_to_end_audit"
  - axis_id: cdc
    options_catalog: "no | yes"
  - axis_id: id_strategy
    options_catalog: "uuid_v4 | uuid_v7_ulid | sequential | snowflake | per_bc_namespaced"
  - axis_id: storage_tier
    options_catalog: "oltp_only | oltp_warehouse | oltp_warehouse_lake"
  - axis_id: vector_store
    options_catalog: "none | pgvector | dedicated_external"
  - axis_id: retention_policy
    options_catalog: "indefinite | per_category | per_legal_basis"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Dados: persistencia, schemas, consistencia, CQRS, CDC, data lineage, schema evolution, vector stores, IDs, tiers.

## Referencias Cruzadas Esperadas

Alimenta: Lente 11 (eventos via CDC), SDD (schemas de dados). Alimentada por: Lente 1 (domain), Lente 22 (sistemas).

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 3
  feeds:
    - endpoint: "lens-11"
      note: "eventos via CDC"
      provenance: "both_sides"
    - endpoint: "lens-21"
      note: "dados). Consumida em implementacao por: `impl-eval-executor` (executa EDD"
      provenance: "both_sides"
    - endpoint: "sdd"
      note: "schemas de dados"
      provenance: "external_endpoint"
  fed_by:
    - endpoint: "lens-01"
      note: "domain"
      provenance: "both_sides"
    - endpoint: "lens-22"
      note: "sistemas"
      provenance: "both_sides"
    - endpoint: "lens-28"
      note: "dados"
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
  lens: 3
  strategic: false
  classes:
    - class: persistence_schema
      role: primary
      rationale: >-
        schema, migracao, indice e lineage sao o artefato desta lente
```


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
