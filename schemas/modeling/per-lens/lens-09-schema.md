# Schema: Lente 09 — Variability

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 4
**Agente:** agents/modeling/wave-4/lens-09-variability.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: entitlements_flags_policies
    options_catalog: "no_distinction | logical_distinction | physical_distinction"
  - axis_id: precedence_hierarchy
    options_catalog: "single_global | global_tenant | global_tenant_user_context"
  - axis_id: propagation_policy
    options_catalog: "eager_push | lazy_pull | hybrid_cache_ttl"
  - axis_id: policy_engine
    options_catalog: "in_code | opa | cedar | casbin | custom"
  - axis_id: schema_driven
    options_catalog: "none | partial_forms | complete_ui_workflows_agents"
  - axis_id: tenant_tiering
    options_catalog: "none | features_only | features_plus_topology"
  - axis_id: ai_runtime_config
    options_catalog: "none | versioned_files | managed_externally"
  - axis_id: config_validation
    options_catalog: "none | schema | schema_dryrun | schema_dryrun_rollback"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Variabilidade e configuracao: entitlements, feature flags, policies, hierarquia, tiering, schema-driven, AI runtime config.

## Referencias Cruzadas Esperadas

Alimenta: Lente 25 (release). Alimentada por: Lente 1 (domain), Architecture Gate.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 9
  feeds:
    - endpoint: "lens-25"
      note: "release"
      provenance: "both_sides"
  fed_by:
    - endpoint: "gate-architecture"
      provenance: "external_endpoint"
    - endpoint: "lens-01"
      note: "domain"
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
  lens: 9
  strategic: false
  classes:
    - class: entitlement_surface
      role: primary
      rationale: >-
        flag, plano e policy sao o artefato: quem pode o que
    - class: user_surface
      role: secondary
      rationale: >-
        a flag muda o que a tela mostra; superficie sem entitlement mente
        sobre o acesso
    - class: security_surface
      role: secondary
      rationale: >-
        entitlement e autorizacao vestida de produto
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
