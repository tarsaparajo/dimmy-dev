# Schema: Lente 15 — Opportunities

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 0
**Agente:** agents/modeling/wave-0/lens-15-opportunities.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: horizon
    options_catalog: "short | short_medium | short_medium_long"
  - axis_id: opportunity_types
    options_catalog: "feature_plays | plus_platform | plus_adjacent | plus_ecosystem"
  - axis_id: optionality_posture
    options_catalog: "not_preserved | preserved_with_cost | preserved_by_design"
  - axis_id: activation_signals
    options_catalog: "qualitative | quantitative | mixed_weighted"
  - axis_id: discard_discipline
    options_catalog: "eternal_backlog | periodic_review | kill_criteria"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Oportunidades de expansao: feature plays, platform plays, adjacent possibles, optionality real, sinais de ativacao, custo de manter opcoes.

## Referencias Cruzadas Esperadas

Alimenta: Lente 19 (custo), Lente 24 (posicionamento). Alimentada por: briefing, Lente 24, Lente 2.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 15
  feeds:
    - endpoint: "lens-19"
      note: "custo"
      provenance: "both_sides"
    - endpoint: "lens-24"
      note: "posicionamento"
      provenance: "both_sides"
  fed_by:
    - endpoint: "briefing"
      provenance: "external_endpoint"
    - endpoint: "lens-02"
      provenance: "both_sides"
    - endpoint: "lens-19"
      note: "oportunidades"
      provenance: "both_sides"
    - endpoint: "lens-24"
      provenance: "both_sides"
    - endpoint: "lens-26"
      note: "oportunidades"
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
  lens: 15
  strategic: true
  strategic_rationale: >-
    Oportunidade e sobre o produto que ainda NAO EXISTE. Um artefato so
    pertence a esta lente enquanto ninguem o escreveu — e nesse instante ele
    nao esta no diff de nenhuma fatia.
  classes: []
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
