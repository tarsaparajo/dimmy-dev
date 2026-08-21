# Schema: Lente 12 — Integrations

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 4
**Agente:** agents/modeling/wave-4/lens-12-integrations.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: contract_first
    options_catalog: "none | partial_public | systemic"
  - axis_id: exposed_api_style
    options_catalog: "rest | graphql | grpc | trpc | multi_per_consumer"
  - axis_id: external_integration_style
    options_catalog: "sync | webhooks | polling | streaming | event_driven | mixed"
  - axis_id: versioning_model
    options_catalog: "path | header | content_negotiation | always_breaking"
  - axis_id: deprecation_policy
    options_catalog: "no_window | 30_days | 90_plus_days | negotiated"
  - axis_id: sandbox_parity
    options_catalog: "none | simple | error_parity | latency_rate_parity"
  - axis_id: bff_posture
    options_catalog: "none | single_shared | per_surface"
  - axis_id: resilience_patterns
    options_catalog: "none | retries_backoff | circuit_breakers | complete"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Integracoes: contract-first, OpenAPI/AsyncAPI/gRPC, webhooks, resilience patterns, sandbox parity, BFF.

## Referencias Cruzadas Esperadas

Alimenta: Lente 10 (structural). Alimentada por: Lente 22 (sistemas), Lente 14 (acoplamento).

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 12
  feeds:
    - endpoint: "lens-10"
      note: "structural"
      provenance: "both_sides"
  fed_by:
    - endpoint: "lens-10"
      note: "integracoes"
      provenance: "both_sides"
    - endpoint: "lens-14"
      note: "acoplamento"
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
  lens: 12
  strategic: false
  classes:
    - class: external_contract
      role: primary
      rationale: >-
        o contrato de API, o adapter e o sandbox sao o artefato
    - class: package_boundary
      role: secondary
      rationale: >-
        todo contrato externo e uma fronteira de pacote em disfarce
```


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
