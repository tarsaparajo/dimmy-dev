# Schema: Lente 23 — Platform

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 7
**Agente:** agents/modeling/wave-7/lens-23-platform.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: execution_category
    options_catalog: "kubernetes | paas_ecs_cloudrun | serverless | vms | managed_paas | mixed"
  - axis_id: provider_model
    options_catalog: "single_cloud | multi_cloud | hybrid | on_premise_cloud"
  - axis_id: iac
    options_catalog: "none | partial | complete_terraform_pulumi_cdk | plus_drift_gitops"
  - axis_id: network_topology
    options_catalog: "public_flat | public_private | plus_peering | plus_service_mesh | plus_zero_trust"
  - axis_id: multi_region
    options_catalog: "single | active_passive | active_active | plus_tenant_isolation"
  - axis_id: edge_posture
    options_catalog: "none | cdn_only | edge_functions | significant_compute"
  - axis_id: lock_in_posture
    options_catalog: "deliberate | portability_wrappers | true_multi_cloud"
  - axis_id: sandbox_environments
    options_catalog: "dev_staging_prod | plus_review_apps | plus_per_pr | plus_persistent_per_feature"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Plataforma e Infraestrutura de Execucao: cloud, IaC, rede, multi-regiao, seguranca de plataforma, sandboxes.

## Referencias Cruzadas Esperadas

Alimenta: Lente 25 (release), Lente 19 (custo). Alimentada por: Lente 22 (sistemas), Architecture Gate, Stack Gate.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 23
  feeds:
    - endpoint: "lens-19"
      note: "custo"
      provenance: "both_sides"
    - endpoint: "lens-25"
      note: "release"
      provenance: "both_sides"
  fed_by:
    - endpoint: "gate-architecture"
      provenance: "external_endpoint"
    - endpoint: "gate-stack"
      provenance: "external_endpoint"
    - endpoint: "lens-22"
      note: "sistemas"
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
  lens: 23
  strategic: false
  classes:
    - class: delivery_pipeline
      role: primary
      rationale: >-
        IaC, ambiente e rede sao o artefato
    - class: systems_topology
      role: secondary
      rationale: >-
        a plataforma materializa a topologia que a Lente 22 desenha
```


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
