---
core_artifact_id: product-tribunal-{run_id}-verdict-{nanoid}
canonical_topic: "product_tribunal"
type: core_artifact
core_kind: freeform
file_kind: tribunal_verdict
tribunal_run_id: "{run_id}"
critique_target:
  path: "{target_path}"
  kind: "{product_vision | briefing | core_substrate}"
  version: "{target_version}"
authorities_activated: [{authority_ids}]
findings_ledger_count: {N}
readiness_verdict: "{advance | iterate}"
declared_assumptions:
  - fork_id: "{Fn}"
    assumed: "{opcao mais defensavel}"
    rationale: "{racional}"
non_binding_upstream: true
immutable_run: true
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Veredito do Tribunal — {run_id}

> **A sintese integradora.** Nao e uma autoridade — le todas as criticas e destila o que nenhuma lente sozinha tem. Alvo: `{target_path}` (v{target_version}).

## Convergencias

- {onde autoridades diferentes apontam o mesmo perigo por caminhos distintos — o sinal mais forte}.

## Tensoes entre autoridades

- {onde as criticas se contradizem — a tensao mais produtiva primeiro (ex.: Growth quer velocidade, Risk quer contencao)}.

## O risco unico mais afiado

- {se o operador so puder enderecar UMA coisa antes de avancar, e esta — com a autoridade que a levantou}.

## Maior ponto cego coletivo

- {o que NENHUMA autoridade cobriu mas o alvo precisa — a lacuna que ate a autarquia deixou}.

## Suposicoes declaradas

- {cada fork que o operador deixou aberto no strategic-intent gate: a opcao mais defensavel que a autarquia adotou + por que — a critica a tratou como premissa, nao como fato. Se nao houve forks abertos, "nenhuma — a linha estrategica foi decidida integralmente no gate"}.

## Ledger de achados (severidade x horizonte)

| Achado | Autoridade | Severidade | Horizonte | Revisao recomendada |
|--------|-----------|-----------|-----------|---------------------|
| F1     | {autoridade} | `{severity}` | `{horizon}` | {revisao} |
| ...    | ...          | ...          | ...          | ... |

## Veredito de prontidao

**{advance | iterate}** — {justificativa em 2 a 4 linhas: a visao esta solida o bastante para seguir (canonizar / gates / destilacao), ou ha achados `critical`/`high` que pedem outra passada antes de congelar}.

**As tres revisoes de maior alavancagem antes de avancar:**
1. {revisao 1}.
2. {revisao 2}.
3. {revisao 3}.

> Este veredito e insumo do loop de iteracao do operador — **nao** e um comando. O operador decide o que fazer com a rodada.
