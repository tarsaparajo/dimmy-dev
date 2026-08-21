# Schema: Lente 13 — Orchestration

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 6
**Agente:** agents/modeling/wave-6/lens-13-orchestration.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: execution_category
    options_catalog: "sync_only | plus_queues | plus_workflow_engine | plus_dag_engine"
  - axis_id: coordination_model
    options_catalog: "orchestration_central | choreography | hybrid"
  - axis_id: workflow_engine
    options_catalog: "none | custom_over_queue | temporal_cadence | step_functions | inngest_hatchet | airflow_batch"
  - axis_id: retry_policy
    options_catalog: "none | fixed | exponential_backoff_jitter | per_error_type"
  - axis_id: human_in_the_loop
    options_catalog: "none | exception_email | first_class_with_sla"
  - axis_id: cancellation
    options_catalog: "unsupported | by_signal | cascade_compensation"
  - axis_id: workflow_versioning
    options_catalog: "none_break_in_flight | explicit_versioned"
  - axis_id: ai_agents_orchestrated
    options_catalog: "none | opaque_steps | first_class_with_contract"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Orquestracao: workers, workflows duraveis, filas, DAGs, sagas, human-in-the-loop, retry policies, agentes IA orquestrados.

## Referencias Cruzadas Esperadas

Alimenta: Lente 21 (harness), Lente 17 (observabilidade). Alimentada por: Lente 11 (eventos), Lente 4 (behavior).

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 13
  feeds:
    - endpoint: "lens-17"
      note: "observabilidade"
      provenance: "both_sides"
    - endpoint: "lens-21"
      note: "harness"
      provenance: "both_sides"
  fed_by:
    - endpoint: "lens-04"
      note: "behavior"
      provenance: "both_sides"
    - endpoint: "lens-11"
      note: "eventos"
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
  lens: 13
  strategic: false
  classes:
    - class: event_contract
      role: primary
      rationale: >-
        a saga e o compensador sao contrato entre passos, com a mesma
        fisica do evento
    - class: human_operation
      role: secondary
      rationale: >-
        o ponto de HITL e onde a orquestracao devolve a decisao a um
        humano
```


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
