# Schema: Lente 02 — Requirements

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 0
**Agente:** agents/modeling/wave-0/lens-02-requirements.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: requirement_format
    options_catalog: "user_stories | use_cases | job_stories | spec_by_example | formal_with_ids"
  - axis_id: prioritization
    options_catalog: "moscow | kano | rice | wsjf | cost_of_delay"
  - axis_id: nfr_treatment
    options_catalog: "part_of_story | dedicated_story | fitness_functions | slos_with_error_budget"
  - axis_id: traceability_depth
    options_catalog: "minimal | medium | complete | complete_with_evidence"
  - axis_id: negative_scope
    options_catalog: "implicit | per_release | permanent_catalog"
  - axis_id: requirement_origin
    options_catalog: "top_down | continuous_discovery | customer_feedback | regulatory | technical"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Requisitos funcionais e nao-funcionais, restricoes, premissas, stakeholders, criterios de aceite, trade-offs, metricas de sucesso, rastreabilidade, analise de impacto, INVEST, MoSCoW, Kano.

## Referencias Cruzadas Esperadas

Alimenta: todas as lentes subsequentes, Lente 4 (comportamento), Lente 8 (testes), Lente 17 (observabilidade). Alimentada por: briefing, Lente 24.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 2
  feeds:
    - endpoint: "all-downstream-lenses"
      provenance: "external_endpoint"
    - endpoint: "lens-01"
      provenance: "both_sides"
    - endpoint: "lens-04"
      note: "comportamento"
      provenance: "both_sides"
    - endpoint: "lens-05"
      provenance: "both_sides"
    - endpoint: "lens-08"
      note: "testes"
      provenance: "both_sides"
    - endpoint: "lens-15"
      provenance: "both_sides"
    - endpoint: "lens-17"
      note: "observabilidade"
      provenance: "both_sides"
    - endpoint: "lens-20"
      provenance: "both_sides"
    - endpoint: "lens-26"
      note: "requisitos"
      provenance: "both_sides"
    - endpoint: "lens-30"
      note: "requisitos"
      provenance: "both_sides"
  fed_by:
    - endpoint: "briefing"
      provenance: "external_endpoint"
    - endpoint: "lens-24"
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
  lens: 2
  strategic: true
  strategic_rationale: >-
    Requisitos e um eixo TRANSVERSAL, nao um territorio: o NFR incide sobre
    o artefato de outra lente (latencia e da plataforma, disponibilidade e
    da topologia). Governar uma classe seria reivindicar o artefato alheio.
  classes: []
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
