# Schema: Lente 28 — Privacy

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 1
**Agente:** agents/modeling/wave-1/lens-28-privacy.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: privacy_posture
    options_catalog: "best_effort | privacy_by_design | privacy_first"
  - axis_id: consent_model
    options_catalog: "implicit | explicit_opt_in | granular_per_purpose | dynamic_progressive"
  - axis_id: data_classification
    options_catalog: "none | binary_pii_not | multi_level | automated_discovery"
  - axis_id: anonymization
    options_catalog: "none | pseudonymization | anonymization | differential_privacy"
  - axis_id: dsar_process
    options_catalog: "manual | semi_automated | fully_automated"
  - axis_id: dpia
    options_catalog: "not_required | per_feature | systematic"
  - axis_id: cross_border
    options_catalog: "unrestricted | adequacy_decisions | sccs | data_localization"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Privacy Engineering: Privacy by Design, consentimento, DPIA, direitos do titular, minimizacao, anonimizacao, base legal, fluxo de dados pessoais.

## Referencias Cruzadas Esperadas

Alimenta: Lente 3 (dados), Lente 16 (risks). Alimentada por: Lente 20 (governance), briefing.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 28
  feeds:
    - endpoint: "lens-03"
      note: "dados"
      provenance: "both_sides"
    - endpoint: "lens-16"
      note: "risks"
      provenance: "both_sides"
  fed_by:
    - endpoint: "briefing"
      provenance: "external_endpoint"
    - endpoint: "lens-20"
      note: "governance"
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
  lens: 28
  strategic: false
  classes:
    - class: security_surface
      role: primary
      rationale: >-
        consentimento, base legal e minimizacao sao o artefato
    - class: persistence_schema
      role: secondary
      rationale: >-
        retencao e PII sao decisoes sobre a coluna, nao sobre a prosa
    - class: user_surface
      role: secondary
      rationale: >-
        o fluxo de consentimento e uma tela, e ela precisa dizer a verdade
    - class: analytics_surface
      role: secondary
      rationale: >-
        rastreamento sem base legal e coleta ilegal com dashboard
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
