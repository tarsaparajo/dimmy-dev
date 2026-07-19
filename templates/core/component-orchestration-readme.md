---
core_artifact_id: component-orchestration-readme-{nanoid}
canonical_topic: "component_orchestration"
type: core_artifact
core_kind: freeform
file_kind: component_orchestration_readme
immutable_run: true
non_binding_upstream: true
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Component Orchestration — {project_name}

> **README do topic `core/component-orchestration/`** (orientação; não há `AGENTS.md` nas pastas — o substrato de cada rodada é o `_component-orchestration.md`).
> **Materializado por:** `component-orchestration-writer`.
> **Skill fonte:** `component-orchestration-method`.
> **Estado:** material de trabalho **NÃO-canônico** (`pointed_from_briefing: false`).

## O que é esta pasta

Mapas de **saga de negócio cross-componente** — o `component-orchestration-writer` recebe um processo ponta-a-ponta e o mapeia em cinco stages: **O1 decomposição de componentes** (1:1 aos bounded contexts), **O2 grafo de orquestração** (a espinha da saga + ordem de execução), **O3 contratos de dados por edge**, **O4 camada de controle** (guards condicionais + retry automático + tratamento de erro + pontos HITL) e **O5 modelo de estado do processo** (a máquina de estado da saga + compensações). Existe para que a modelagem não deixe a brecha de um processo com gaps entre componentes.

- **Namespace per-processo** — cada processo tem sua subpasta `{process}/`; cada invocação cria uma rodada datada e imutável `component-orchestration-{run-id}/`.
- **Product-wide, a saga dinâmica ENTRE componentes** — distinto do `solution-design` (per-feature, o algoritmo DENTRO de um componente) e do `architecture-vision` (topologia macro estática).
- **A capacidade para na materialização.** O mapa é não-vinculante (os gates congelam); o operador decide canonizar (`/canonize`), absorver no briefing (`/ingest`) ou descartar. Os eixos que são de modelagem (coordenação, máquina de estado) ficam **deferidos ao DAG**, não decididos.

## Processos mapeados

| Processo | Rodada (run-id) | Statement | Componentes | Estados | Data |
|----------|-----------------|-----------|-------------|---------|------|
| `{process}` | `component-orchestration-{run_id}` | {process_statement} | {N} | {N estados} | {timestamp} |

## O que fazer com uma rodada (decisão do operador)

Canonizar (`/canonize core/component-orchestration/{process}/{run-id}/...`) para que a Lente 13 (primária, whole-substrate) + Lentes 11/4/1/22 (secundárias) leiam o mapa como input; absorver no briefing (`/ingest`); ou descartar. Os eixos deferidos ao DAG serão decididos pelas lentes da modelagem.
