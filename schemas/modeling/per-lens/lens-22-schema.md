# Schema: Lente 22 — Systems

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 3
**Agente:** agents/modeling/wave-3/lens-22-systems.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: topology
    options_catalog: "monolith | modular_monolith | service_based | microservices | serverless_first | hybrid | composable_mach"
  - axis_id: decomposition
    options_catalog: "by_layer | by_domain | by_capability | by_team"
  - axis_id: boundary_posture
    options_catalog: "logical_code | logical_linter | physical_deployables"
  - axis_id: multi_region
    options_catalog: "single | active_passive | active_active"
  - axis_id: resilience_target
    options_catalog: "best_effort | slos_per_service | chaos_staging | chaos_production"
  - axis_id: degradation_model
    options_catalog: "full_failure | feature_flag | circuit_breaker | provider_fallback"
  - axis_id: conway_posture
    options_catalog: "ignored | ad_hoc | explicit_alignment | deliberate_reorgs"
  - axis_id: architectural_style
    options_catalog: "undeclared | declared | declared_verified"
  - axis_id: multi_surface_decomposition
    options_catalog: "single_system | dedicated_per_surface | central_plus_bff"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Sistemas / Arquitetura de Referencia: fronteiras, subsistemas, topologia, fluxos criticos, propriedades sistemicas, degradacao, Lei de Conway.

## Referencias Cruzadas Esperadas

Alimenta: Lente 14 (acoplamento), Lente 3 (dados), Lente 23 (plataforma). Alimentada por: Lente 1 (domain), Lente 11 (eventos), Architecture Gate.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 22
  feeds:
    - endpoint: "lens-03"
      note: "dados"
      provenance: "both_sides"
    - endpoint: "lens-12"
      note: "sistemas"
      provenance: "both_sides"
    - endpoint: "lens-14"
      note: "acoplamento"
      provenance: "both_sides"
    - endpoint: "lens-23"
      note: "plataforma"
      provenance: "both_sides"
    - endpoint: "lens-27"
      note: "sistemas"
      provenance: "both_sides"
  fed_by:
    - endpoint: "gate-architecture"
      provenance: "external_endpoint"
    - endpoint: "lens-01"
      note: "domain"
      provenance: "both_sides"
    - endpoint: "lens-11"
      note: "eventos"
      provenance: "both_sides"
    - endpoint: "lens-27"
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
  lens: 22
  strategic: false
  classes:
    - class: systems_topology
      role: primary
      rationale: >-
        o servico, a fila, o cache e a fronteira de rede sao o artefato
```


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
