# Schema: Lente 17 — Observability

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 6
**Agente:** agents/modeling/wave-6/lens-17-observability.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: pillars_covered
    options_catalog: "logs_only | logs_metrics | logs_metrics_traces | complete"
  - axis_id: instrumentation
    options_catalog: "custom | opentelemetry | vendor_specific"
  - axis_id: collection
    options_catalog: "push_agents | otel_collector | mixed"
  - axis_id: slos
    options_catalog: "none | internal | per_critical_journey | per_tenant"
  - axis_id: synthetic_telemetry
    options_catalog: "none | critical_journeys | all_journeys_plus_rum"
  - axis_id: rum
    options_catalog: "none | web_only | web_mobile_extension"
  - axis_id: ai_observability
    options_catalog: "none | tokens_latency | complete"
  - axis_id: tech_vs_business
    options_catalog: "same_dashboard | separate | plus_per_tenant"
  - axis_id: anti_noise
    options_catalog: "undisciplined | noise_budget | oncall_rotation_slo"
  - axis_id: cross_surface_correlation
    options_catalog: "none | correlation_ids_propagated"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Observabilidade: logs, metricas, traces, SLIs/SLOs, error budgets, telemetria sintetica, RUM, observabilidade de IA.

## Referencias Cruzadas Esperadas

Alimenta: Lente 25 (release — metricas DORA). Alimentada por: Lente 13 (orquestracao), Lente 21 (harness).

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 17
  feeds:
    - endpoint: "lens-25"
      note: "release — metricas DORA"
      provenance: "both_sides"
    - endpoint: "lens-26"
      note: "observabilidade"
      provenance: "both_sides"
    - endpoint: "lens-30"
      note: "observabilidade"
      provenance: "both_sides"
  fed_by:
    - endpoint: "lens-02"
      note: "observabilidade"
      provenance: "both_sides"
    - endpoint: "lens-13"
      note: "orquestracao"
      provenance: "both_sides"
    - endpoint: "lens-21"
      note: "harness"
      provenance: "both_sides"
    - endpoint: "lens-32"
      note: "trend dashboard de qualidade estatica"
      provenance: "upstream_only"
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
  lens: 17
  strategic: false
  classes:
    - class: observability_surface
      role: primary
      rationale: >-
        SLI, span, metrica e alerta sao o artefato
    - class: delivery_pipeline
      role: secondary
      rationale: >-
        o marcador de deploy e o que liga sintoma a mudanca
```


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
