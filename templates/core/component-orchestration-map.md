---
core_artifact_id: component-orchestration-{process}-{run_id}-map-{nanoid}
canonical_topic: "component_orchestration"
type: core_artifact
core_kind: freeform
file_kind: component_orchestration_map
orchestration_run_id: "{run_id}"
process_target:
  process_slug: "{process}"
  process_statement: "{o processo em uma frase}"
  source_anchor: "{briefing/parts/...#processo | core/product-vision/...#processo}"
non_binding_upstream: true
immutable_run: true
coordination_lean: "{orchestrated | choreographed | mixed}"
components: []
orchestration: []
process_state: { states: [], transitions: [], compensations: [] }
hitl_points: []
open_decisions: []
deferred_axes: []
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Component Orchestration — {process_statement} (`{process}`)

> **Mapa da saga cross-componente, NÃO-VINCULANTE (`non_binding_upstream: true`).** Este mapa decompõe o processo em componentes e desenha o fluxo/estado entre eles para a modelagem consumir — mas **não congela** nada (os gates congelam) e **não modela** a orquestração (isso é a Lente 13). Os eixos de modelagem ficam **deferidos ao DAG**.

## O1 — Componentes (1:1 aos bounded contexts)

| # | Componente | Bounded context | Responsabilidade | I/O contract |
|---|------------|-----------------|------------------|--------------|
| 1 | `{id}` | {bounded_context_ref} | {o que faz no processo} | in: {...} → out: {...} |

## O2 — Grafo de orquestração (a espinha da saga)

**Lean de coordenação (não-vinculante, deferido à Lente 13/11):** {orchestrated | choreographed | mixed} — {racional breve}.

```mermaid
flowchart TD
  A[{componente 1}] --> B[{componente 2}]
  B -->|{guard}| C[{componente 3}]
```

| Passo | De → Para | Ordem/condição |
|-------|-----------|----------------|
| S1 | `{from}` → `{to}` | {sequencial / condicional} |

## O3 — Contratos de dados por edge

| Passo | Edge | Dado que trafega | Evolução do envelope da saga |
|-------|------|------------------|------------------------------|
| S1 | `{from}` → `{to}` | `{data}` | {o que este passo adiciona/consome} |

## O4 — Camada de controle (guards, retry, erro, HITL)

| Passo | Guard condicional | Retry policy | On error | HITL |
|-------|-------------------|--------------|----------|------|
| S1 | `{guard | —}` | {retry_policy} | {on_error} | {ponto HITL, se houver} |

## O5 — Modelo de estado do processo (a saga)

**Estados:** `{estado_1}` → `{estado_2}` → ... (+ ramos de falha).

```mermaid
stateDiagram-v2
  [*] --> pending
  pending --> paid: payment.approved
  pending --> payment_failed: payment.declined
```

**Compensações (rollback):**

| Falha de | Ação de compensação | Estado resultante |
|----------|---------------------|-------------------|
| `{step}` | {desfazer o quê} | `{estado}` |

## Eixos deferidos ao DAG (P3 — não decididos aqui)

| Decisão | Eixo de modelagem (lens-NN#eixo) | Por que é deferida |
|---------|----------------------------------|--------------------|
| {modelo de coordenação} | `lens-13-orchestration#{eixo}` | a Lente 13 owna a decisão de orquestração |
| {padrão de evento/outbox} | `lens-11-events#{eixo}` | a Lente 11 owna a decisão de eventos |
| {granularidade da máquina de estado} | `lens-04-behavior#{eixo}` | a Lente 4 owna a máquina de estado formal |

## Decisões abertas (cards P0)

- **{decisão}** — Opções: {...}. Recomendação: {...}. Custo de deixar aberto: {...}.
