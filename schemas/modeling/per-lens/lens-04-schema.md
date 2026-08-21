# Schema: Lente 04 — Behavior

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 2
**Agente:** agents/modeling/wave-2/lens-04-behavior.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: scenario_format
    options_catalog: "gherkin | spec_by_example | state_machines | decision_tables"
  - axis_id: state_machine_granularity
    options_catalog: "implicit | per_aggregate | systemic | durable_workflow"
  - axis_id: idempotency
    options_catalog: "best_effort | idempotency_keys | verified_in_contract"
  - axis_id: scenario_coverage
    options_catalog: "happy_path | plus_edge | complete | plus_degradation"
  - axis_id: policy_treatment
    options_catalog: "in_domain_code | externalized_engine | controlled_mix"
  - axis_id: ai_agent_behavior
    options_catalog: "no_agents | tested_by_evals | bdd_per_capability"
  - axis_id: living_documentation
    options_catalog: "separate_artifact | executable_in_ci | auto_generated"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Modelagem de comportamento BDD: cenarios, maquinas de estado, permissoes, idempotencia, side effects, contratos comportamentais.

## Referencias Cruzadas Esperadas

Alimenta: Lente 8 (testes), SDD (cenarios BDD). Alimentada por: Lente 1 (domain), briefing.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 4
  feeds:
    - endpoint: "lens-08"
      note: "testes"
      provenance: "both_sides"
    - endpoint: "lens-11"
      note: "behavior"
      provenance: "both_sides"
    - endpoint: "lens-13"
      note: "behavior"
      provenance: "both_sides"
    - endpoint: "sdd"
      note: "cenarios BDD"
      provenance: "external_endpoint"
  fed_by:
    - endpoint: "briefing"
      provenance: "external_endpoint"
    - endpoint: "lens-01"
      note: "domain"
      provenance: "both_sides"
    - endpoint: "lens-02"
      note: "comportamento"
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
  lens: 4
  strategic: false
  classes:
    - class: domain_model
      role: primary
      rationale: >-
        a maquina de estado e a regra de transicao vivem no mesmo artefato
        do dominio
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
