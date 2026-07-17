---
core_artifact_id: completeness-audit-{run_id}-report-{nanoid}
canonical_topic: "completeness_audit"
type: core_artifact
core_kind: freeform
file_kind: completeness_report
audit_run_id: "{run_id}"
audit_target:
  path: "{target_path}"
  kind: "{product_vision | briefing | core_substrate}"
  version: "{target_version}"
target_register: "{product_vision | briefing}"
gaps:
  - id: "G1"
    gap_class: "{implied-and-required | missing-capability | missing-journey | missing-affordance | silent-edge-path | unstated-nfr}"
    priority: "{P0 | P1 | P2}"
    anchor: "{alvo#secao}"
    elicited_requirements:
      - statement: "O sistema DEVE {...}"
        req_kind: "{functional | journey | ux | nfr | compliance}"
        open_decision: {true | false}
deferred_axes: [{lens-NN#eixo}]
gaps_count: {N}
non_binding_upstream: true
immutable_run: true
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Relatorio de Completude — {run_id}

> **Os gaps essenciais-mas-ausentes detectados no alvo, os requisitos latentes elicitados, e as propostas de preenchimento — no registro do alvo.** Nao-vinculante; o operador decide aplicar/canonizar/descartar. Alvo: `{target_path}` (v{target_version}); registro: **{target_register}**.

## Panorama

- **Gaps detectados:** {N} ({X} P0, {Y} P1, {Z} P2).
- **Requisitos elicitados:** {M}.
- **Deferidos ao DAG (modelagem):** {K} — ver `deferred_axes`.

## Gaps + requisitos elicitados

### G1 — {titulo curto}  `[{gap_class} | {P0|P1|P2}]`

- **Onde (ancora):** §{secao} — "{trecho citado, curto}".
- **Gap:** {o essencial-mas-ausente — por que o produto prometido precisa disto}.
- **Requisito(s) elicitado(s):**
  - `[{req_kind}]` **O sistema DEVE {enunciado explicito}**, porque {ancora}. {open_decision? "-> decisao de produto aberta (card abaixo)"}.
- **Proposta de preenchimento ({target_register}):** {a prosa, no registro do alvo, que preencheria o gap — product-vision narrativo OU briefing tecnico}.

{Para gaps P0 com decisao de produto aberta, incluir o card:}

> **Decisao aberta (P0):** {a pergunta de produto}.
> **Opcoes:** (a) {...} (b) {...}.
> **Recomendacao:** ({opcao}) — {racional ancorado no alvo}.
> **Custo de deixar ausente:** {o que a modelagem/produto propaga errado se o gap ficar aberto}.

### G2 — {...}

{... mesmo formato ...}

## Deferido ao DAG (nao preenchido aqui — a modelagem decide)

| Gap candidato | Eixo de DAG | Lente |
|---------------|-------------|-------|
| {gap} | {eixo} | {lens-NN} |

## Aplicacao (decisao do operador)

- **Aplicar no alvo:** editar `{target_path}` no registro dele com as propostas P1/P2 (as P0 apos decidir os cards).
- **Absorver no briefing:** `/ingest` dos requisitos elicitados que valem.
- **Canonizar:** `/canonize core/completeness-audit/{run_id}/...` para apontar no briefing.
- **Descartar:** a rodada fica como historico.
