---
core_artifact_id: council-readme-{nanoid}
canonical_topic: "council"
type: core_artifact
core_kind: freeform
file_kind: council_readme
immutable_run: true
non_binding_upstream: true
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Council — {project_name}

> **README do topic `core/council/`** (orientação; não há `AGENTS.md` nas pastas — o índice de cada rodada é o `_council.md`).
> **Materializado por:** `briefing-council`.
> **Skill fonte:** `council-archetypes`.
> **Estado:** material de trabalho **NÃO-canônico** (`pointed_from_briefing: false`).

## O que é esta pasta

Deliberações multi-perspectiva — o `briefing-council` recebe uma solicitação (criar copy, decidir naming/pricing, desenhar fluxo, comparar abordagens, julgar se uma ideia é boa), **projeta um conselho sob medida** de personas que servem de lente, passa a solicitação por cada lente, traça um panorama e destila a entrega.

- **Rodada datada `{assunto-slug}-{run-id}/`** — uma solicitação por rodada, datada e imutável; o assunto-slug é descritivo (SEM 'council').
- **`heuristics/` estável + `delivery-{run-id}/` append-only** — a metodologia (arquétipo + personas + panorama) é estável na rodada; cada entrega vive numa pasta datada própria. A mesma metodologia pode gerar várias entregas.
- **`council` == topic** — pasta == `canonical_topic` (sem remap, como `security`).
- **Vs os tribunais** — o tribunal é um roster **fixo** que **critica** um substrato; o Council **projeta** um conselho que **produz uma entrega**.
- **A capacidade para na materialização.** A entrega é não-vinculante; o operador decide canonizar (`/canonize`), absorver no briefing (`/ingest`) ou descartar. Council é âncora empírica genérica (sem consumo mandatório pelas lentes).

## Conselhos

| Assunto | Rodada (run-id) | Solicitação | Personas | Deliveries | Data |
|---------|-----------------|-------------|----------|------------|------|
| `{assunto-slug}` | `{assunto-slug}-{run_id}` | {request_statement} | {N} | {N deliveries} | {timestamp} |

## O que fazer com uma rodada (decisão do operador)

Canonizar (`/canonize core/council/{assunto-slug}-{run-id}/...`) — de uma entrega ou da rodada — para virar âncora empírica no briefing; absorver no briefing (`/ingest`); ou descartar.
