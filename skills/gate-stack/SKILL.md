---
description: "Executa Stack Decision Gate entre Onda 7 e Fase 2/Onda 8. Aciona o agente stack-gate que retroanalisa Ondas 0-7 e define stack tecnologica."
argument-hint: ""
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep]
---

# /gate-stack — Stack Decision Gate

## Contexto

O usuario quer executar o Stack Decision Gate, que fica entre a Onda 7 e a Fase 2/Onda 8 da pipeline de modelagem.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Ler `metadata.yaml#active_track`. Resolver path de gravacao via track ativa (trunk: `{brain}/gates/stack/`; branch: `{brain}/gates/branches/{slug}/stack/`). Se ausente: auto-migrar para `{ type: trunk }` e avisar.
3. Em branch: declarar `mode: extend | reopen` em `_mode.md`. `extend` = slot novo (1 etapa human-gate, ADR `adr-NNN-extend-*.md`). `reopen` = invalida ADR canonico (2 etapas human-gate; ADR `adr-NNN-revision-*.md`; severidade `critical` em `branch-manifest.md#canonical_divergences.adr_invalidations[]`).
4. Verificar pre-requisitos: Ondas 0-7 e Architecture Gate devem estar concluidos.
5. Se pre-requisitos nao atendidos, alertar e listar o que falta.
6. **Snapshot freshness gate (P16, ANTES do write):** invocar `/brain-map check`. Se reportar diff (`stale=true`), pausar e oferecer ao usuario: (a) `/brain-map rebuild` antes de prosseguir (recomendado), ou (b) prosseguir registrando `evidence.graph_snapshot.stale_at_read: true` (auditavel). Capturar `run_id` corrente de `_graph/index.yaml` e `consulted_at` ISO-8601 — o agente DEVE incluir `evidence.graph_snapshot.run_id` no frontmatter de cada ADR de stack gerado.
7. Acionar o agente `stack-gate`.
8. O agente retroanalisa todas as modelagens das Ondas 0-7 e os ADRs do Architecture Gate para definir a stack tecnologica. **(v1.49.0+)** Havendo web client na decisao da Lente 7 (cruzada com a Lente 31), o agente surfa explicitamente a decisao de Storybook (default recomendado: adotar; operador pode recusar) e registra `storybook: adopted | declined` + racional no ADR de design tooling — o contrato que `/storybook` e `impl-executor` leem a jusante.
9. Em branch + `reopen`: human-gate em duas etapas com justificativa registrada antes de invalidar ADR canonico.
10. Decisoes de stack sao geradas em `{brain}/gates/stack/` (trunk) ou `{brain}/gates/branches/{slug}/stack/` (branch), com `evidence.graph_snapshot` preenchido (P16, v1.2.0+).
11. Atualizar progresso da track ativa em `metadata.yaml#tracks` (v0.12.0+):
    - Trunk: `tracks.trunk.gates_completed.stack: passed`. Atualizar `last_activity_at`.
    - Branch: `tracks.branches[<slug>].gates_completed.stack: extend | reopen` conforme `_mode.md` declarado no passo 3. Atualizar `last_activity_at`.
    - Se `tracks` ausente em metadata legado: auto-migrar conforme regra 7 do schema (mover qualquer progresso pre-existente para `tracks.trunk`, inicializar `tracks.branches: {}`, avisar usuario) antes de escrever.
12. **Back-link reverso automatico** (conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 13): apos cada ADR de stack gravado com `sources[]`/`manual_edges[]` (briefing + ADRs do Architecture Gate + lentes ancoradas das Ondas 0-7), invocar `/brain-map reverse-link-only` para back-fillar `consumers[]` nos artefatos referenciados. Para o gate inteiro, invocar uma unica vez ao final para amortizar custo. Em modo `reopen` na branch, edges de tipo `invalidates` sao gerados automaticamente a partir de `replaces_trunk_adr`. Idempotente, sem human-gate.
13. Acionar `/brain-map rebuild` para atualizar mapa textual + snapshot do grafo.
14. Apos Stack Gate, a Fase 2 e habilitada para as 15 lentes que tem contextualizacao pos-stack.

## Pre-requisitos

- Ondas 0-7 completas (as 27 lentes das Ondas 0-7 na Fase 1).
- Architecture Gate passado.

## Achados devolvidos: entrada e fechamento (v1.98.0+)

O canal de devolucao (v1.76.0) foi desenhado **com o remetente e o vigia, e sem o destinatario**. Quem escreve `finding_state` e o revisor que **acabou de descobrir** o achado — e ele, por definicao, so pode escrever `aberto`. Quem **resolve** e uma onda posterior, um gate ou o SDD: invocacao diferente, agente diferente, **sem instrucao de voltar**. O enum tinha tres valores e **um unico alcancavel**.

Medido: **6 de 32** achados marcados `aberto` ja haviam sido fechados por trabalho posterior — **4 deles `high`**. E isso nao e acaso: *o trabalho posterior prioriza `high`, entao a classe com maior probabilidade de estar falsamente aberta e exatamente a que mais pesa em qualquer gate*. **O vies do erro e sempre na direcao que TRAVA a entrega.**

### Passo de ABERTURA (entrada obrigatoria)

Antes de comecar, consultar as arestas `finding_returned_to` cujos alvos estao no escopo desta execucao e **apresenta-las como entrada**. O snapshot as entrega — nao varrer.

O cross-check e obrigatorio (`_core/EMPTY_EXTRACTION_INVARIANT.md`): reportar **quantas devolucoes existem no escopo** ao lado de **quantas casaram o filtro**. Zero casadas com N existentes e **erro de leitura**, nunca ausencia de divida.

### Passo de FECHAMENTO (tres saidas, obrigatorio escolher uma)

Ao terminar, para **cada acao** de cada achado apresentado na abertura, declarar:

- **`absorvido`** — com o artefato/secao que a absorveu (`closes_findings[]` no proprio artefato produtor);
- **`recusado`** — com racional registrado (sem ele o motor **normaliza para `aberto`**: recusa sem racional e omissao com aparencia de decisao);
- **`aberto`** — **com a razao de nao ter dado**. Esta terceira saida e a que impede o passo de virar teatro: nao dar conta e legitimo; **nao dizer nada nao e**.

**O estado e da ACAO, nao do achado.** Um achado com tres acoes tem tres donos, e `finding_state` e **derivado**: `absorvido` quando todas fecham, `parcial` quando algumas, `aberto` quando nenhuma.

## Sessao concorrente (heartbeat)

> Esta skill **delega** mutacao para o agente `stack-gate` (write-enabled). O agente honra o protocolo `_core/SESSION_HEARTBEAT_PROTOCOL.md` — quando o agente edita ADR de stack, o hook PostToolUse atualiza `_graph/.session-heartbeat.yaml` e detecta concorrencia. A skill em si nao precisa emitir heartbeat (nao escreve diretamente).
>
> **Importante:** se em manutencao futura esta skill passar a editar artefatos diretamente (sem delegar para o agente), adicionar secao `## Detecao de Sessao Concorrente` apontando para o protocolo. Sem o agente intermediario, a skill assume responsabilidade do heartbeat.
