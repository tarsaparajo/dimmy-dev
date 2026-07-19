---
core_artifact_id: council-{assunto-slug}-{council_run_id}-council-index-{nanoid}
canonical_topic: "council"
type: core_artifact
core_kind: freeform
file_kind: council_index
council_run_id: "{council_run_id}"
request_target:
  assunto_slug: "{assunto-slug}"
  request_statement: "{a solicitação em uma frase}"
  source_anchor: "{briefing/parts/...#secao | core/product-vision/...#secao | null}"
immutable_run: true
non_binding_upstream: true
delivery_refs: []
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# {request_title} — índice da rodada

> **Este é o `_council.md`** — o índice desta rodada do Council (NÃO há `AGENTS.md`; o `_council.md` é o substrato-índice, evitando o guard `substrate_filename_violation`).
> **Materializado por:** `briefing-council`.
> **Skill protocolar canônica fonte:** `council-archetypes`.
> **Briefing fonte:** v{briefing_version}. **Estado:** pré-canonical (`pointed_from_briefing: false`). **Data:** {timestamp}.

## Solicitação

{solicitação normalizada — o que foi pedido, critério de sucesso, restrições, fora de escopo}.

## Estrutura da rodada

Esta rodada tem duas camadas:

- **A metodologia vive em `heuristics/`** (estável na rodada) — o arquétipo do conselho, as respostas de cada persona-lente e o panorama. É o rastro de COMO as entregas foram produzidas.
- **As entregas vivem em pastas `delivery-{run-id}/`** (append-only) — cada entrega é a resposta efetiva à solicitação. A mesma `heuristics/` pode gerar várias entregas datadas.

## Roster de personas (em `heuristics/`)

| # | Persona | Lente | Frameworks âncora |
|---|---------|-------|-------------------|
| 01 | {nome} | {lente} | {frameworks} |
| NN | {nome} | {lente} | {frameworks} |

| Arquivo de metodologia | O que é |
|---------|---------|
| `heuristics/_council-archetype.md` | O arquétipo projetado — personas, metodologia, universo taxonômico, frameworks |
| `heuristics/persona-NN-{nome}.md` | A solicitação vista pela lente de cada persona |
| `heuristics/_panorama.md` | A visão integrada (convergências, tensões, ângulo mais forte, ponto cego coletivo) |

## Ledger de deliveries (`delivery_refs`)

| Delivery (run-id) | Pasta | O que é |
|-------------------|-------|---------|
| `{delivery_run_id}` | `delivery-{delivery_run_id}/` | {descrição da entrega} |

## Regra append-only (IMPORTANTE)

- A `heuristics/` é **estável na rodada**. Nova entrega usando esta metodologia ⇒ **nova** pasta `delivery-{novo-run-id}/` (reusa a `heuristics/`); nunca muta uma entrega passada.
- Mudança **material** da metodologia (novas personas, frameworks diferentes) ⇒ **nova rodada** `{assunto-slug}-{novo-run-id}/`, não edição in-place.

## Canonização

Esta rodada nasce **pré-canonical** (`pointed_from_briefing: false`). Canonizável via `/canonize core/council/{assunto-slug}-{run-id}/...` (uma entrega ou a rodada) quando estabilizada, para virar âncora empírica no briefing.
