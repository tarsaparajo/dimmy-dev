# Schema: Lente 05 — Experience

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 5
**Agente:** agents/modeling/wave-5/lens-05-experience.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: research_depth
    options_catalog: "initial_only | continuous_structured | continuous_plus_telemetry"
  - axis_id: persona_granularity
    options_catalog: "single | per_role | per_segment | plus_jtbd"
  - axis_id: accessibility
    options_catalog: "best_effort | wcag_aa | wcag_aa_plus_aaa_critical | aaa_audited"
  - axis_id: i18n
    options_catalog: "single_locale | multi_locale_fallback | multi_locale_cultural"
  - axis_id: ui_states
    options_catalog: "happy_only | happy_loading_error | complete"
  - axis_id: onboarding
    options_catalog: "self_service_linear | adaptive_per_role | human_assisted | hybrid"
  - axis_id: dark_patterns
    options_catalog: "undisciplined | prohibited_list | periodic_audit | ethical_approval"
  - axis_id: perceived_latency
    options_catalog: "not_treated | budget_per_interaction | budget_per_journey"
  - axis_id: cross_surface
    options_catalog: "single | multiple_identical | multiple_adapted"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Experiencia: personas operacionais, jornadas, acessibilidade, i18n, estados de UI, onboarding, dark patterns, latencia percebida.

## Referencias Cruzadas Esperadas

Alimenta: Lente 6 (UI macro), Lente 7 (componentes), Lente 31 (superficies). Alimentada por: briefing, Lente 24, Lente 2.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 5
  feeds:
    - endpoint: "lens-06"
      note: "UI macro"
      provenance: "both_sides"
    - endpoint: "lens-07"
      note: "componentes"
      provenance: "both_sides"
    - endpoint: "lens-29"
      note: "experiencia"
      provenance: "both_sides"
    - endpoint: "lens-31"
      note: "superficies"
      provenance: "both_sides"
  fed_by:
    - endpoint: "briefing"
      provenance: "external_endpoint"
    - endpoint: "lens-02"
      provenance: "both_sides"
    - endpoint: "lens-24"
      provenance: "both_sides"
    - endpoint: "lens-30"
      note: "experiencia"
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
  lens: 5
  strategic: false
  classes:
    - class: user_surface
      role: primary
      rationale: >-
        a jornada atravessa as telas; sem ela a superficie e um conjunto
        de paginas sem percurso
    - class: analytics_surface
      role: secondary
      rationale: >-
        a jornada e o que a instrumentacao mede; evento sem jornada nao
        responde nada
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
