---
core_artifact_id: architecture-tribunal-readme-{nanoid}
canonical_topic: "architecture_tribunal"
type: core_artifact
core_kind: freeform
file_kind: tribunal_readme
immutable_run: true
non_binding_upstream: true
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Architecture Tribunal — {project_name}

> **README do topic `core/architecture-tribunal/`** (orientacao; nao ha `AGENTS.md` nas pastas do Tribunal — o indice de cada rodada e o `_roster.md`).
> **Materializado por:** `architecture-tribunal`.
> **Skills fonte:** `tribunal-protocol` (motor) + `architecture-tribunal-board` (roster tecnico).
> **Estado:** material de trabalho **NAO-canonico** (`pointed_from_briefing: false`).

## O que e esta pasta

Rodadas do **Architecture Tribunal** — a autarquia tecnica de 5 autoridades senioras (Harness/Agentic-Architecture, System/Integration, Reliability/Failure, Cost/Unit-Economics, e o Adversary tecnico) que criticam adversarialmente o **design agentico e de sistema** implicado por um substrato upstream (default `core/architecture-vision/`; fallback `core/harness/`+`core/system-planes/`; fallback `core/product-vision/`).

- **Cada rodada e datada e imutavel** — `architecture-tribunal-{run-id}/`. Rodar de novo cria uma rodada nova; as anteriores nunca sao sobrescritas.
- **Complementa `/harness` e `/system-planes`** (que PRODUZEM a postura) — este a **contesta** antes dos gates. Nao duplica; consome o vocabulario deles.
- **A capacidade para na materializacao.** O que fazer com a rodada e decisao do operador.

## Historico de rodadas

| Rodada (run-id) | Alvo (+versao) | Autoridades | Veredito | Data |
|-----------------|----------------|-------------|----------|------|
| `architecture-tribunal-{run_id}` | {target_path} v{target_version} | {N}/5 | {advance\|iterate} | {timestamp} |

## O que fazer com uma rodada (decisao do operador)

Canonizar (`/canonize core/architecture-tribunal/{run-id}/{substrato}.md`), absorver (`/ingest`), aprofundar (revisar a arquitetura e rodar de novo), ou descartar. Nada obriga a integracao.
