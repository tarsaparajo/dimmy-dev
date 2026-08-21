# Schema: Lente 18 — Evolution

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 8
**Agente:** agents/modeling/wave-8/lens-18-evolution.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: adr_practice
    options_catalog: "none | informal_wiki | versioned_repo | versioned_linked_reviewed"
  - axis_id: deprecation_policy
    options_catalog: "no_window | 30_days | 90_plus_sunset | negotiated_per_consumer"
  - axis_id: default_change_strategy
    options_catalog: "big_bang | strangler_fig | expand_contract | canary_shadow | mixed"
  - axis_id: sunset_telemetry_driven
    options_catalog: "no | yes"
  - axis_id: breaking_change_policy
    options_catalog: "prohibited_public | with_long_window | major_version_only"
  - axis_id: legacy_treatment
    options_catalog: "continuous_refactor | strangler_fig | acl_encapsulation | rewrite_with_flag"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Evolucao: ADRs, deprecation policy, strangler fig, expand-contract, sunset telemetria-driven, lifecycle de features.

## Referencias Cruzadas Esperadas

Alimenta: SDD (ADRs sao ancora). Alimentada por: Lente 25 (release), Architecture Gate, Stack Gate.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 18
  feeds:
    - endpoint: "sdd"
      note: "ADRs sao ancora"
      provenance: "external_endpoint"
  fed_by:
    - endpoint: "gate-architecture"
      provenance: "external_endpoint"
    - endpoint: "gate-stack"
      provenance: "external_endpoint"
    - endpoint: "lens-25"
      note: "release"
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
  lens: 18
  strategic: true
  strategic_rationale: >-
    Evolucao governa o TEMPO de um artefato (deprecacao, strangler, sunset),
    nao o artefato. O territorio dela e a linha do tempo de qualquer classe,
    o que a torna secundaria em todas e primaria em nenhuma.
  classes: []
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
