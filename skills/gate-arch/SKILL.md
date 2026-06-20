---
description: "Executa Architecture Decision Gate entre Onda 1 e Onda 2. Aciona o agente architecture-gate que aplica as 14 camadas de decisao arquitetural estrategica."
argument-hint: ""
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
---

# /gate-arch — Architecture Decision Gate

## Contexto

O usuario quer executar o Architecture Decision Gate, que fica entre a Onda 1 e a Onda 2 da pipeline de modelagem.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Ler `metadata.yaml#active_track`. Resolver path de gravacao via track ativa (trunk: `{brain}/gates/architecture/`; branch: `{brain}/gates/branches/{slug}/architecture/`). Se ausente: auto-migrar para `{ type: trunk }` e avisar.
3. Em branch: declarar `mode: extend | reopen` em `_mode.md`. `extend` = slot novo (1 etapa human-gate, ADR `adr-NNN-extend-*.md`). `reopen` = invalida ADR canonico (2 etapas human-gate; ADR `adr-NNN-revision-*.md`; severidade `critical` em `branch-manifest.md#canonical_divergences.adr_invalidations[]`).
4. Verificar pre-requisitos: Ondas 0 e 1 devem estar concluidas.
5. Se pre-requisitos nao atendidos, alertar e listar o que falta.
6. **Snapshot freshness gate (P16, ANTES do write):** invocar `/brain-map check`. Se reportar diff (`stale=true`), pausar e oferecer ao usuario: (a) `/brain-map rebuild` antes de prosseguir (recomendado), ou (b) prosseguir registrando `evidence.graph_snapshot.stale_at_read: true` (auditavel). Capturar `run_id` corrente de `_graph/index.yaml` e `consulted_at` ISO-8601 — o agente DEVE incluir `evidence.graph_snapshot.run_id` no frontmatter de cada ADR gerado.
7. Acionar o agente `architecture-gate`.
8. O agente aplica as 14 camadas de decisao arquitetural estrategica (STRATEGIC_ARCHITECTURAL_CHOICES.md na integra).
9. Para cada camada, o agente propoe posicao com racional e pede confirmacao (human-gate). Em branch + `reopen`: human-gate em duas etapas com justificativa registrada.
10. ADRs sao gerados em `{brain}/gates/architecture/` (trunk) ou `{brain}/gates/branches/{slug}/architecture/` (branch), com `evidence.graph_snapshot` preenchido (P16, v1.2.0+).
11. Atualizar progresso da track ativa em `metadata.yaml#tracks` (v0.12.0+):
    - Trunk: `tracks.trunk.gates_completed.architecture: passed`. Atualizar `last_activity_at`.
    - Branch: `tracks.branches[<slug>].gates_completed.architecture: extend | reopen` conforme `_mode.md` declarado no passo 3. Atualizar `last_activity_at`.
    - Se `tracks` ausente em metadata legado: auto-migrar conforme regra 7 do schema (mover qualquer progresso pre-existente para `tracks.trunk`, inicializar `tracks.branches: {}`, avisar usuario) antes de escrever.
12. **Back-link reverso automatico** (conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 13): apos cada ADR gravado com `sources[]`/`manual_edges[]` (briefing + lentes ancoradas das Ondas 0-1), invocar `/brain-map reverse-link-only` para back-fillar `consumers[]` nos artefatos referenciados. Quando o gate fecha multiplas camadas em sequencia, invocar uma unica vez ao final do gate para amortizar custo. Em modo `reopen` na branch, edges de tipo `invalidates` sao gerados automaticamente a partir de `replaces_trunk_adr`. Idempotente, sem human-gate.
13. Acionar `/brain-map rebuild` para atualizar mapa textual + snapshot do grafo.

## Pre-requisitos

- Onda 0 completa (Lentes 24, 2, 15).
- Onda 1 completa (Lentes 20, 28, 16).

## Sessao concorrente (heartbeat)

> Esta skill **delega** mutacao para o agente `architecture-gate` (write-enabled). O agente honra o protocolo `_core/SESSION_HEARTBEAT_PROTOCOL.md` — quando o agente edita ADR, o hook PostToolUse atualiza `_graph/.session-heartbeat.yaml` e detecta concorrencia. A skill em si nao precisa emitir heartbeat (nao escreve diretamente).
>
> **Importante:** se em manutencao futura esta skill passar a editar artefatos diretamente (sem delegar para o agente), adicionar secao `## Detecao de Sessao Concorrente` apontando para o protocolo. Sem o agente intermediario, a skill assume responsabilidade do heartbeat.
