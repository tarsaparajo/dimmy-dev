# Schema: Lente 19 — Cost

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 7
**Agente:** agents/modeling/wave-7/lens-19-cost.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: unit_economics_granularity
    options_catalog: "total_only | per_request | per_tenant | per_feature | per_journey"
  - axis_id: finops_posture
    options_catalog: "none | showback_informal | showback_formal | chargeback"
  - axis_id: cost_tagging
    options_catalog: "none | per_environment | per_bc | per_bc_feature_tenant"
  - axis_id: ai_cost
    options_catalog: "not_treated | aggregate | per_tenant_feature | plus_auto_caps"
  - axis_id: budget_policy
    options_catalog: "none | monthly | alerts_50_80_100 | plus_kill_switches"
  - axis_id: margin_modeling
    options_catalog: "none | per_plan | per_tenant | per_tenant_feature"
  - axis_id: ux_cost_tradeoff
    options_catalog: "not_considered | big_decisions | instrumented_per_feature"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Custo e Unit Economics: FinOps, custo por request/tenant/token, margem, trade-off UX vs custo.

## Referencias Cruzadas Esperadas

Alimenta: Lente 15 (oportunidades). Alimentada por: Lente 23 (plataforma), Lente 25 (release).

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
