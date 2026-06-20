# Schema: Lente 25 — Release

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 7
**Agente:** agents/modeling/wave-7/lens-25-release.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: branching
    options_catalog: "trunk_based | gitflow | github_flow"
  - axis_id: release_cadence
    options_catalog: "continuous_per_commit | daily | weekly | monthly_train"
  - axis_id: artifact_management
    options_catalog: "rebuild_per_env | promote_same_artifact | plus_sbom_signing"
  - axis_id: progressive_delivery
    options_catalog: "none | canary | blue_green | shadow | feature_flags | ring"
  - axis_id: multi_service_orchestration
    options_catalog: "independent | coordinated_window | synchronized"
  - axis_id: rollback
    options_catalog: "none | manual | automated_by_metrics | plus_data_handling"
  - axis_id: hotfix_process
    options_catalog: "same_as_normal | separate_fast_track | plus_minimal_gates"
  - axis_id: dora_metrics
    options_catalog: "not_tracked | tracked | tracked_with_targets | tracked_actionable"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Release Engineering e Entrega Continua: branching, progressive delivery, DORA, artifact management, rollback, hotfix.

## Referencias Cruzadas Esperadas

Alimenta: Lente 19 (custo), Lente 18 (evolucao). Alimentada por: Lente 8 (testes), Lente 17 (observabilidade), Lente 23 (plataforma).


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
