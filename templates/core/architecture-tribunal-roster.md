---
core_artifact_id: architecture-tribunal-{run_id}-roster-{nanoid}
canonical_topic: "architecture_tribunal"
type: core_artifact
core_kind: freeform
file_kind: tribunal_roster
tribunal_run_id: "{run_id}"
critique_target:
  path: "{target_path}"
  kind: "{architecture_vision | harness_system | product_vision | core_substrate}"
  version: "{target_version}"
non_binding_upstream: true
immutable_run: true
authorities_activated: [{authority_ids}]
authorities_dismissed: [{dismissed_ids}]
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Convocacao do Architecture Tribunal — {run_id}

> **A convocacao aprovada desta rodada** (o indice — nao ha `AGENTS.md`).
> **Alvo:** `{target_path}` (v{target_version}). **Estado:** material de trabalho nao-canonico.

## Alvo criticado

- **Path:** `{target_path}`  ·  **Tipo:** {architecture_vision | harness_system | product_vision | core_substrate}  ·  **Versao:** {target_version}
- **Afirmacoes ancoraveis detectadas:** {N}
- {Quando o alvo e product-vision: "os substratos core/harness/ e core/system-planes/ nao foram materializados — a arquitetura e criticada como IMPLICADA pela visao; a ausencia e ela propria a critica."}

## A autarquia convocada ({N}/5)

| # | Autoridade | `authority_id` | Municao de dominio | Substrato |
|---|-----------|----------------|--------------------|-----------|
| 01 | Harness / Agentic-Architecture | `harness-architecture` | {dominio} | `authority-01-harness-architecture.md` |
| 02 | System / Integration | `system-integration` | {dominio} | `authority-02-system-integration.md` |
| 03 | Reliability / Failure | `reliability-failure` | {dominio} | `authority-03-reliability-failure.md` |
| 04 | Cost / Unit-Economics | `cost-unit-economics` | {dominio} | `authority-04-cost-unit-economics.md` |
| 05 | The Adversary (Architecture Pre-mortem) | `adversary-architecture` | {dominio} | `authority-05-adversary-architecture.md` |

## Autoridades dispensadas (auditavel)

| Autoridade | Por que dispensada nesta rodada |
|-----------|---------------------------------|
| {autoridade} | {justificativa} |

> O Adversary (05) **nunca** e dispensado — o piso adversarial e inviolavel.

## Linha estrategica

{Quando o strategic-intent gate detectou forks tecnicos (simplicidade vs optionality, custo vs resiliencia, autonomia agentica vs controle): "A linha escolhida esta em `_strategic-intent.md`; a critica corre ao longo dela." Quando nao houve forks: "Sem bifurcacoes estrategicas nesta rodada."}

## Como ler esta rodada

- `_strategic-intent.md` (quando presente) declara a **linha estrategica** — as autoridades criticam ao longo dela.
- Cada `authority-NN-*.md` e uma **critica completa** por uma lente tecnica senior (achados ancorados, com severidade/horizonte/trade-off).
- `_verdict.md` sintetiza, lista as suposicoes declaradas e emite o **veredito de prontidao** (`advance` \| `iterate`).
