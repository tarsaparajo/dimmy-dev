# Schema: Lente 27 — Teams

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 3
**Agente:** agents/modeling/wave-3/lens-27-teams.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: team_topology
    options_catalog: "no_formal | stream_aligned | team_topologies_full"
  - axis_id: ownership_model
    options_catalog: "shared | per_bc | per_bc_with_sla"
  - axis_id: interaction_modes
    options_catalog: "collaboration | x_as_a_service | facilitating"
  - axis_id: conway_alignment
    options_catalog: "not_considered | aligned | deliberately_shaped"
  - axis_id: cognitive_load
    options_catalog: "not_measured | monitored | actively_managed"
  - axis_id: platform_team
    options_catalog: "none | informal | formal_with_api"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Times e topologia organizacional: Team Topologies, ownership por bounded context, Conway, stream-aligned vs platform.

## Referencias Cruzadas Esperadas

Alimenta: Lente 22 (sistemas). Alimentada por: Lente 1 (domain), Lente 22 (sistemas).

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 27
  feeds:
    - endpoint: "lens-22"
      note: "sistemas"
      provenance: "both_sides"
  fed_by:
    - endpoint: "lens-01"
      note: "domain"
      provenance: "both_sides"
    - endpoint: "lens-22"
      note: "sistemas"
      provenance: "both_sides"
    - endpoint: "lens-32"
      note: "ownership por metrica de qualidade"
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
  lens: 27
  strategic: false
  classes:
    - class: human_operation
      role: primary
      rationale: >-
        o time, a carga cognitiva e o ownership sao o artefato
    - class: package_boundary
      role: secondary
      rationale: >-
        Conway: a fronteira de time vira fronteira de pacote, com ou sem
        decisao
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
