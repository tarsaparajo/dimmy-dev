# Schema: Lente 14 — Coupling

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 3
**Agente:** agents/modeling/wave-3/lens-14-coupling.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: monitored_types
    options_catalog: "structural_only | temporal | data | deploy | complete"
  - axis_id: shared_database
    options_catalog: "prohibited | accepted_monolith | accepted_with_contracts"
  - axis_id: dependency_inversion
    options_catalog: "not_applied | critical_boundaries | systemic_hexagonal"
  - axis_id: acl_strategy
    options_catalog: "none | external_only | all_bc_boundaries"
  - axis_id: composable_posture
    options_catalog: "none | partial_pbcs | systemic_mach"
  - axis_id: boundary_governance
    options_catalog: "none | import_linter | project_boundaries | formal_ci_gates"
  - axis_id: fan_out_mitigation
    options_catalog: "none | cache_circuit_breaker | broker_buffer | read_replicas"
  - axis_id: distributed_monolith
    options_catalog: "accepted | avoided | detected_by_blast_radius"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Acoplamento: tipos, blast radius, desacoplamento, composable/MACH, fan-out/fan-in, distributed monolith.

## Referencias Cruzadas Esperadas

Alimenta: Lente 12 (integracoes). Alimentada por: Lente 22 (sistemas), Lente 11 (eventos).

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 14
  feeds:
    - endpoint: "lens-12"
      note: "integracoes"
      provenance: "both_sides"
  fed_by:
    - endpoint: "lens-11"
      note: "eventos"
      provenance: "both_sides"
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
  lens: 14
  strategic: false
  classes:
    - class: package_boundary
      role: primary
      rationale: >-
        dependencia, blast radius e fronteira de modulo sao o artefato
    - class: external_contract
      role: secondary
      rationale: >-
        acoplamento a terceiro e acoplamento
    - class: systems_topology
      role: secondary
      rationale: >-
        a fronteira de pacote restringe a topologia possivel
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
