# Schema: Lente 20 — Governance

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 1
**Agente:** agents/modeling/wave-1/lens-20-governance.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: frameworks
    options_catalog: "lgpd_gdpr | plus_sectoral | plus_soc2 | plus_iso27001 | plus_market_specific"
  - axis_id: compliance_posture
    options_catalog: "reactive | proactive_partial | compliance_first"
  - axis_id: raci_model
    options_catalog: "informal | per_bc | per_bc_with_review"
  - axis_id: audit_trails
    options_catalog: "general_logs | sensitive_action_logs | immutable_with_correlation | immutable_signed"
  - axis_id: data_residency
    options_catalog: "unrestricted | per_market | plus_physical_isolation"
  - axis_id: change_management
    options_catalog: "informal | peer_review | formal_approval | plus_dual_control"
  - axis_id: access_review
    options_catalog: "none | annual | quarterly | continuous_scim"
  - axis_id: environment_segregation
    options_catalog: "dev_prod | dev_staging_prod | plus_sandbox | plus_compliance_dedicated"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Governanca e compliance: frameworks regulatorios, certificacoes, controles, RACI, ownership, auditoria, consentimento, data residency, segregacao.

## Referencias Cruzadas Esperadas

Alimenta: Lente 28 (privacy), Lente 16 (risks). Alimentada por: briefing, Lente 24, Lente 2.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 20
  feeds:
    - endpoint: "lens-16"
      note: "risks"
      provenance: "both_sides"
    - endpoint: "lens-28"
      note: "privacy"
      provenance: "both_sides"
  fed_by:
    - endpoint: "briefing"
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
  lens: 20
  strategic: false
  classes:
    - class: security_surface
      role: primary
      rationale: >-
        a obrigacao regulatoria e o registro de auditoria sao o artefato
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
