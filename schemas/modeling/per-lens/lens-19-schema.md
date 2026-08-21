# Schema: Lente 19 — Cost

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 7
**Agente:** agents/modeling/wave-7/lens-19-cost.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: unit_economics_granularity
    options_catalog: "total_only | per_request | per_tenant | per_feature | per_journey"
  - axis_id: finops_posture
    options_catalog: "none | showback_informal | showback_formal | chargeback"
  - axis_id: cost_tagging
    options_catalog: "none | per_environment | per_bc | per_bc_feature_tenant"
  - axis_id: ai_cost
    options_catalog: "not_treated | aggregate | per_tenant_feature | plus_auto_caps"
  - axis_id: budget_policy
    options_catalog: "none | monthly | alerts_50_80_100 | plus_kill_switches"
  - axis_id: margin_modeling
    options_catalog: "none | per_plan | per_tenant | per_tenant_feature"
  - axis_id: ux_cost_tradeoff
    options_catalog: "not_considered | big_decisions | instrumented_per_feature"
  - axis_id: tax_inputs_posture
    options_catalog: "not_considered | operator_declared_aggregate | operator_declared_per_jurisdiction_human_gated"  # (v1.53.0+)
  - axis_id: pricing_substrate_delivery
    options_catalog: "qualitative_only | phase_2_leve_with_handoff"  # (v1.53.0+)
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Custo e Unit Economics: FinOps, custo por request/tenant/token, margem, trade-off UX vs custo.

## Referencias Cruzadas Esperadas

Alimenta: Lente 15 (oportunidades), **Lente 24 (posicionamento — via `pricing_inputs` da fase 2 leve, v1.53.0+)**, **Lente 26 (analytics — contrato de cost-attribution, v1.53.0+)**. Alimentada por: Lente 23 (plataforma), Lente 25 (release).

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 19
  feeds:
    - endpoint: "lens-15"
      note: "oportunidades"
      provenance: "both_sides"
    - endpoint: "lens-24"
      note: "posicionamento — via `pricing_inputs` da fase 2 leve, v1.53.0+"
      provenance: "both_sides"
    - endpoint: "lens-26"
      note: "analytics — contrato de cost-attribution, v1.53.0+"
      provenance: "both_sides"
  fed_by:
    - endpoint: "lens-15"
      note: "custo"
      provenance: "both_sides"
    - endpoint: "lens-23"
      note: "plataforma"
      provenance: "both_sides"
    - endpoint: "lens-24"
      note: "custo"
      provenance: "both_sides"
    - endpoint: "lens-25"
      note: "release"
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
  lens: 19
  strategic: false
  classes:
    - class: model_invocation
      role: primary
      rationale: >-
        o token e a unidade de custo do produto agentico
    - class: observability_surface
      role: secondary
      rationale: >-
        custo sem telemetria e estimativa
    - class: entitlement_surface
      role: secondary
      rationale: >-
        o tier e onde a margem por plano e decidida
```

## Campos de Fase 2 leve (v1.53.0+, opcionais)

> A Lente 19 permanece agnostica na Fase 1 (fora do conjunto obrigatorio de 15 lentes de Fase 2). A partir de v1.53.0 ela ganha uma **fase 2 leve OPCIONAL** (opt-in via `/phase2 19`, pos-Stack Gate), que materializa o substrato de precificacao com numeros reais. Estes campos vivem EXCLUSIVAMENTE no arquivo separado `modeling/wave-7/lens-19-cost.phase-2.md` (convencao P17 — Fase 2 em arquivo proprio); nao aparecem no output de Fase 1. A fase 2 leve NAO seta `phase_2_completed` (nao e uma das 15 lentes obrigatorias).

```yaml
phase_2_leve:                          # so em modeling/wave-7/lens-19-cost.phase-2.md
  unit_economics_table:                # tabela de custo real por cenario
    - scenario: baseline | pico | crescimento
      cost_per_user: number            # custo de infra/IA por usuario no cenario
      cost_per_action: number          # custo por acao chave (definida com o operador)
      cost_per_ai_credit: number | null  # custo por credito de IA quando o produto usa IA
      pricing_source: aws_pricing_mcp | provider_web_search  # de onde vieram os numeros reais
      computed_at: string              # ISO-8601 — usado para deteccao de staleness vs ADR do Stack Gate
  cogs_components:                     # componentes de COGS (reusa vocabulario do eixo COGS v1.13.0+)
    - component: string                # ex: infrastructure | third_party_apis | ai_inference | support | hosting_commissions
      monthly_cost: number
  margin_scenarios:                    # margem vs o pricing model JA modelado na Lente 24
    - plan_or_tenant: string
      price_ref: string                # ancora ao pricing_model / preco da Lente 24 (posicionamento)
      cogs: number
      gross_margin_pct: number
  tax_inputs:                          # SEMPRE declarados pelo operador — o plugin NUNCA infere aliquota
    - jurisdiction: string
      effective_tax_burden_pct: number
      declared_by: operator            # OBRIGATORIO fixo — nunca inferido
      declared_at: string              # ISO-8601
      human_gate_evidence: string      # referencia ao human-gate onde o operador declarou
  pricing_inputs:                      # hand-off consumido por Lente 24 / readiness launch / impl-devops re-verify
    cogs_summary: string
    margin_floor: number               # margem minima aceitavel (net de imposto quando tax_inputs presente)
    ltv_cac_ref: string | null         # ancora ao LTV:CAC modelado (Lente 24)
    consumers: [string]                # ex: [lens-24-refresh, readiness-launch, impl-devops-reverify]
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
4. **(v1.53.0+)** Os campos `phase_2_leve` sao validos EXCLUSIVAMENTE em `modeling/wave-7/lens-19-cost.phase-2.md` — presenca no output de Fase 1 e invalida.
5. **(v1.53.0+)** Todo item de `tax_inputs[]` deve ter `declared_by: operator` (valor fixo) e `human_gate_evidence` preenchido — imposto inferido pelo plugin e bloqueio (`tax_input_not_operator_declared`). O plugin nunca chuta aliquota.
6. **(v1.53.0+)** Quando `pricing_substrate_delivery == phase_2_leve_with_handoff`, o `.phase-2.md` deve existir com `unit_economics_table[]` nao-vazio e `pricing_inputs` preenchido. `computed_at` de cada linha e comparado ao timestamp dos ADRs do Stack Gate pelo `/readiness launch` (dimensao 8) para deteccao de staleness.
