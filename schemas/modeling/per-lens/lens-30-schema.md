# Schema: Lente 30 — Support

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 8
**Agente:** agents/modeling/wave-8/lens-30-support.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: support_model
    options_catalog: "reactive_only | reactive_proactive | plus_success"
  - axis_id: hitl
    options_catalog: "none | exception | structured_with_sla"
  - axis_id: internal_tooling
    options_catalog: "none | basic_admin | dedicated_backoffice | plus_automation"
  - axis_id: escalation
    options_catalog: "none | manual | automated_by_severity | plus_runbooks"
  - axis_id: self_service
    options_catalog: "none | knowledge_base | plus_chatbot | plus_community"
  - axis_id: customer_success
    options_catalog: "none | per_tier | dedicated_per_account"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Suporte, Operacao Humana e Success: suporte reativo/proativo, HITL, ferramentas internas, customer success, escalacao.

## Referencias Cruzadas Esperadas

Alimenta: Lente 5 (experiencia). Alimentada por: Lente 17 (observabilidade), Lente 2 (requisitos).

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 30
  feeds:
    - endpoint: "lens-05"
      note: "experiencia"
      provenance: "both_sides"
  fed_by:
    - endpoint: "lens-02"
      note: "requisitos"
      provenance: "both_sides"
    - endpoint: "lens-17"
      note: "observabilidade"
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
  lens: 30
  strategic: false
  classes:
    - class: human_operation
      role: primary
      rationale: >-
        a macro, o runbook e o fluxo de escalacao sao o artefato
    - class: observability_surface
      role: secondary
      rationale: >-
        suporte sem sinal descobre o incidente pelo cliente
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
