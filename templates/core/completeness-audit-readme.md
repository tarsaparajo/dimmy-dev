---
core_artifact_id: completeness-audit-readme-{nanoid}
canonical_topic: "completeness_audit"
type: core_artifact
core_kind: freeform
file_kind: completeness_readme
immutable_run: true
non_binding_upstream: true
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Completeness Audit — {project_name}

> **README do topic `core/completeness-audit/`** (orientacao; nao ha `AGENTS.md` nas pastas — o substrato de cada rodada e o `_completeness-report.md`).
> **Materializado por:** `completeness-audit`.
> **Skill fonte:** `completeness-audit-method`.
> **Estado:** material de trabalho **NAO-canonico** (`pointed_from_briefing: false`).

## O que e esta pasta

Rodadas do **Completeness Audit** — o auditor que detecta o **essencial-mas-AUSENTE** (capabilities, engines, jornadas, telas, affordances, requisitos nao-funcionais que o produto exige e que o substrato nao descreve) sobre um substrato materializado (default `core/product-vision/`; parametrizavel para o briefing), **elicita e destrincha os requisitos latentes** que percebe, e adapta o registro por alvo.

- **Cada rodada e datada e imutavel** — `completeness-audit-{run-id}/`. Rodar de novo cria uma rodada nova.
- **Distinto do Deepen:** o Deepen aprofunda o **briefing** (o que ja existe); este acha o **essencial-mas-ausente** num **substrato** e propoe no registro do alvo. Distinto do `/foresight` (que expande com o que enriqueceria): aqui e so o **essencial** para o produto prometido.
- **A capacidade para na materializacao.** As propostas sao nao-vinculantes; o operador decide aplicar (editar o alvo / `/product-vision refresh` / `/ingest`), canonizar ou descartar.

## Historico de rodadas

| Rodada (run-id) | Alvo (+versao) | Registro | Gaps | Data |
|-----------------|----------------|----------|------|------|
| `completeness-audit-{run_id}` | {target_path} v{target_version} | {product_vision\|briefing} | {N} | {timestamp} |

## O que fazer com uma rodada (decisao do operador)

Aplicar as propostas (editando o alvo no registro dele), canonizar (`/canonize`), absorver requisitos elicitados no briefing (`/ingest`), ou descartar. Requisitos deferidos ao DAG serao decididos pelas lentes da modelagem.
