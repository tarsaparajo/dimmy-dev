# Schema: Lente 01 — Domain

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 2
**Agente:** agents/modeling/wave-2/lens-01-domain.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: ddd_adoption
    options_catalog: "full | light | no_ddd_crud"
  - axis_id: bc_granularity
    options_catalog: "coarse | fine | per_business_domain | per_capability"
  - axis_id: context_relationships
    options_catalog: "shared_kernel | customer_supplier | conformist | partnership | acl_mandatory"
  - axis_id: discovery_technique
    options_catalog: "event_storming | domain_storytelling | documentation_analysis | legacy_reverse"
  - axis_id: ubiquitous_language
    options_catalog: "glossary_per_context | linter_enforced | formal_dsl"
  - axis_id: model_evolution
    options_catalog: "continuous_refactoring | explicit_versioning | context_branching"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Modelagem de dominio DDD: entidades, value objects, agregados, bounded contexts, context map, linguagem ubiqua, event storming.

## Referencias Cruzadas Esperadas

Alimenta: Lente 4 (comportamento), Lente 11 (eventos), Lente 22 (sistemas), Lente 27 (times). Alimentada por: briefing, Lente 24, Lente 2, Architecture Gate ADRs.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 1
  feeds:
    - endpoint: "lens-03"
      note: "domain"
      provenance: "both_sides"
    - endpoint: "lens-04"
      note: "comportamento"
      provenance: "both_sides"
    - endpoint: "lens-09"
      note: "domain"
      provenance: "both_sides"
    - endpoint: "lens-10"
      note: "domain"
      provenance: "both_sides"
    - endpoint: "lens-11"
      note: "eventos"
      provenance: "both_sides"
    - endpoint: "lens-22"
      note: "sistemas"
      provenance: "both_sides"
    - endpoint: "lens-27"
      note: "times"
      provenance: "both_sides"
  fed_by:
    - endpoint: "briefing"
      provenance: "external_endpoint"
    - endpoint: "gate-architecture"
      provenance: "external_endpoint"
    - endpoint: "lens-02"
      provenance: "both_sides"
    - endpoint: "lens-24"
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
  lens: 1
  strategic: false
  classes:
    - class: domain_model
      role: primary
      rationale: >-
        o modelo de dominio E o artefato: entidades, agregados e
        invariantes nascem aqui
    - class: persistence_schema
      role: secondary
      rationale: >-
        a entidade precede a tabela; mudanca de agregado reabre o schema
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
