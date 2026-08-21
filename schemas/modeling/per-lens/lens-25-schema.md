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
  - axis_id: deployment_gate_composition
    options_catalog: "minimal_exit_code_checks | per_dimension_hard_gates | progressive_with_canary_gates | advisory_first_then_harden"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Release Engineering e Entrega Continua: branching, progressive delivery, DORA, artifact management, rollback, hotfix.

## Deployment Gate Policy (v1.59.0+)

Esta lente produz o `deployment_gate_policy` — o contrato unico de gates de deploy do projeto (applicability-gated, "pontes nao portoes"), conforme `schemas/modeling/deployment-gate-policy-schema.md`. A Lente 25 **compoe** (nao re-decide) as contribuicoes das lentes donas de cada threshold: Lente 8 (coverage), Lente 32 (static quality gate), Lente 12 (can-i-deploy de contrato), Lente 16/`core/security` (SAST/P0), Lente 21/EDD (eval thresholds via `metadata#quality_thresholds.deploy_gate`) e a propria Lente 25 (canary/rollback/DORA). O eixo `deployment_gate_composition` do DAG decide a **postura**; o policy resultante e materializado pelo `impl-devops` como required-check de CI que bloqueia a **promocao** a producao (nunca o `apply`, que segue human-gated). Preview consultivo pelo `/readiness launch`.

## Referencias Cruzadas Esperadas

Alimenta: Lente 19 (custo), Lente 18 (evolucao). Alimentada por: Lente 8 (testes), Lente 17 (observabilidade), Lente 23 (plataforma).

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 25
  feeds:
    - endpoint: "lens-08"
      note: "release"
      provenance: "both_sides"
    - endpoint: "lens-18"
      note: "evolucao"
      provenance: "both_sides"
    - endpoint: "lens-19"
      note: "custo"
      provenance: "both_sides"
  fed_by:
    - endpoint: "lens-08"
      note: "testes"
      provenance: "both_sides"
    - endpoint: "lens-09"
      note: "release"
      provenance: "both_sides"
    - endpoint: "lens-17"
      note: "observabilidade"
      provenance: "both_sides"
    - endpoint: "lens-23"
      note: "plataforma"
      provenance: "both_sides"
    - endpoint: "lens-31"
      note: "release"
      provenance: "both_sides"
    - endpoint: "lens-32"
      note: "gates CI de qualidade estatica"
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
  lens: 25
  strategic: false
  classes:
    - class: delivery_pipeline
      role: primary
      rationale: >-
        o workflow de CI/CD, o canary e o rollback sao o artefato
```


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
4. **`deployment_gate_policy` (v1.59.0+):** quando o projeto tem superficie de deploy, a lente produz o `deployment_gate_policy` conforme `schemas/modeling/deployment-gate-policy-schema.md` — applicability-gated (so entra gate cuja dimensao o projeto tem; "pontes nao portoes"), com `threshold_ref` sempre apontando a decisao da lente dona (nunca re-decide, P3). Projeto sem superficie de deploy: `deployment_gate_policy: null`.
