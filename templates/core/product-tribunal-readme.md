---
core_artifact_id: product-tribunal-readme-{nanoid}
canonical_topic: "product_tribunal"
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

# Product Tribunal — {project_name}

> **Este e o README do topic `core/product-tribunal/`** (orientacao do topic; nao ha `AGENTS.md` nas pastas do Tribunal — o indice de cada rodada e o proprio `_roster.md` dela).
> **Materializado por:** `product-tribunal`.
> **Skill protocolar canonica fonte:** `product-tribunal-board`.
> **Estado:** material de trabalho **NAO-canonico** (`pointed_from_briefing: false`).

## O que e esta pasta

Esta pasta guarda as **rodadas do Product Tribunal** — o conselho canonico fixo de 7 autoridades senioras de produto & negocio (a autarquia) que critica rigorosamente um substrato upstream ja materializado (por padrao `core/product-vision/`).

- **Cada rodada e datada e imutavel** — `product-tribunal-{run-id}/`. Rodar de novo cria uma rodada nova; as anteriores nunca sao sobrescritas. E historico comparavel: a mesma autarquia julgando a visao em momentos diferentes.
- **Cada rodada contem** o `_roster.md` (a convocacao), uma `authority-NN-*.md` por autoridade ativada (uma critica completa por lente) e o `_verdict.md` (a sintese + o veredito de prontidao).
- **A capacidade para aqui.** Ela materializa a critica e nada mais. O que fazer com ela e decisao do operador.

## Historico de rodadas

| Rodada (run-id) | Alvo (+versao) | Autoridades | Veredito | Data |
|-----------------|----------------|-------------|----------|------|
| `product-tribunal-{run_id}` | {target_path} v{target_version} | {N}/7 | {advance\|iterate} | {timestamp} |

## O que fazer com uma rodada (decisao do operador)

A critica nasce **nao-canonica** e solta. Voce decide, no momento do projeto:

- **Canonizar** um substrato especifico que valeu — `/canonize core/product-tribunal/{run-id}/{substrato}.md` (aponta no briefing + vira ancora empirica).
- **Absorver** um trecho no briefing — `/ingest` do que voce quer levar adiante.
- **Aprofundar** — iterar a visao a partir dos achados e rodar o Tribunal de novo, gerando uma rodada mais atual para comparar.
- **Descartar** — a rodada fica como historico; nada obriga a integra-la.
