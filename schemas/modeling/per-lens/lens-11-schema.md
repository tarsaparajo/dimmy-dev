# Schema: Lente 11 — Events

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 2
**Agente:** agents/modeling/wave-2/lens-11-events.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: event_driven_posture
    options_catalog: "sync_only | selective | systemic"
  - axis_id: event_types
    options_catalog: "domain_only | domain_integration | domain_integration_ecosystem"
  - axis_id: delivery_guarantee
    options_catalog: "at_most_once | at_least_once_idempotent | exactly_once_outbox"
  - axis_id: ordering
    options_catalog: "no_guarantee | per_partition | global"
  - axis_id: reliable_publishing
    options_catalog: "dual_write | transactional_outbox | event_sourcing"
  - axis_id: saga_posture
    options_catalog: "no_sagas | cross_domain | systemic"
  - axis_id: cqrs_projections
    options_catalog: "none | sensitive_contexts | systemic"
  - axis_id: schema_registry
    options_catalog: "none | file_in_repo | dedicated_with_governance"
  - axis_id: event_versioning
    options_catalog: "additive_only | additive_with_window | parallel_versions"
  - axis_id: replay
    options_catalog: "none | on_demand | standard_recovery"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Eventos e causalidade: event-driven, eventos de dominio/integracao/ecossistema, schemas, garantias, sagas, CQRS, outbox, replay.

## Referencias Cruzadas Esperadas

Alimenta: Lente 13 (orquestracao), Lente 14 (acoplamento). Alimentada por: Lente 1 (domain), Lente 4 (behavior).

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 11
  feeds:
    - endpoint: "lens-13"
      note: "orquestracao"
      provenance: "both_sides"
    - endpoint: "lens-14"
      note: "acoplamento"
      provenance: "both_sides"
    - endpoint: "lens-22"
      note: "eventos"
      provenance: "both_sides"
  fed_by:
    - endpoint: "lens-01"
      note: "domain"
      provenance: "both_sides"
    - endpoint: "lens-03"
      note: "eventos via CDC"
      provenance: "both_sides"
    - endpoint: "lens-04"
      note: "behavior"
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
  lens: 11
  strategic: false
  classes:
    - class: event_contract
      role: primary
      rationale: >-
        o evento, seu payload e sua versao sao o artefato
```


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
