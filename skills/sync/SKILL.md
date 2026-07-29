---
description: "Sincroniza Brain e App. Resolve active_track, invoca freshness gate do grafo, le _graph/index.yaml e edges.yaml, compara Brain ↔ {slug}-app/ via gap-radar com contexto de track. Detecta drift Brain ↔ Code antes de PR-review."
argument-hint: "[area especifica | full | --all-tracks]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /sync — Sincronizacao Brain ↔ App

## Contexto

O usuario quer verificar se o Brain (fonte da verdade documental) e o `{slug}-app/` (codigo) estao sincronizados. `/sync` e uma das poucas portas do plugin para detectar drift Brain ↔ Code antes que o desalinhamento apareca em PR-review.

A skill opera como **read-only sobre o Brain canonico** (nunca muta artefatos do Brain) mas e **write-enabled sobre relatorio operacional** em `{slug}-brain/operational/reports/sync-{run_id}.md`. Permissao `Edit/Write/Bash` e necessaria para gerar o relatorio e (opcionalmente) acionar `/brain-map rebuild` antes de comparar.

## Instrucoes

### 1. Resolver contexto do projeto

Localizar `metadata.yaml` na pasta corrente. Se ausente: parar com mensagem orientando `/init`.

### 1.1. Deteccao de Edicao Externa (v1.4.1+)

Apos ler `metadata.yaml`, verificar `last_external_edit_detected_at` (campo escrito por `brain-map` quando detecta external_edits via `external_edits_detected[]`):
- Se ausente ou `null`: prosseguir.
- Se presente e `(now - timestamp) < 24h`: emitir warning canonico exatamente como `_core/BRAIN_ROOT_RESOLUTION.md` §4.4 prescreve:
  ```
  [!] Edicao externa detectada no Brain em {timestamp}.

  O grafo materializado pode estar defasado em relacao a edges semanticas
  introduzidas/removidas externamente. Findings de revisao podem ser stale.

  Recomendacao: rodar `/brain-map rebuild` antes de prosseguir, ou aceitar
  leitura informativa marcando o report com `stale_run_id: true` no relatorio.

  Prosseguir? (s/N)
  ```
- Se `n`: abortar `/sync`.
- Se `s`: prosseguir; o relatorio carrega `external_edit_warned: true` no header e o operador pode acionar `/brain-map rebuild` antes do passo 4 via opcao `r` do freshness gate.
- Se `(now - timestamp) >= 24h`: tratar como informativo, sem warning bloqueante.
- Cachear `external_edit_warned: true` por sessao para nao repetir.

### 2. Resolver active_track (skill read-only — nao auto-migra)

Ler `metadata.yaml#active_track`. Se ausente:
> "active_track ausente. /sync e read-only e nao auto-migra. Rode `/track` ou `/init` para registrar a track ativa antes de sincronizar."

Parar.

Capturar tambem `metadata.yaml#tracks` para enriquecer relatorio com progresso da track.

### 3. Interpretar argumento

- **`full`** ou sem argumento: sincronizacao completa (todas as areas modeladas com contraparte em `{slug}-app/`).
- **`--all-tracks`**: enumera **cada track registrada em `tracks.branches[]` + trunk**, gera um sub-relatorio por track e consolida em relatorio final unico. Util antes de planejar merge ou ao auditar projeto inteiro.
- **Area especifica** (ex.: `auth`, `payments`, `checkout`): restringe a comparacao aos artefatos do Brain cuja primeira heading ou `bounded_context` da Lente 4 bate com a area, e aos arquivos de `{slug}-app/` cujo path contem o termo.

### 4. Snapshot freshness gate (graph-first)

Antes de comparar qualquer coisa:

1. Ler `{brain}/_graph/index.yaml` e capturar `run_id` corrente, `generated_at`.
2. Invocar `/brain-map check` (dry-run, sem mutacao) para validar que o snapshot reflete o estado atual do Brain.
3. Caso `/brain-map check` reporte diff nao-vazio:
   ```
   Snapshot do grafo desatualizado:
     Ultimo run: {run_id} em {generated_at}
     Modificados desde entao: {N}

   Recomendacao: rodar /brain-map rebuild antes de /sync para resultado preciso.
   Sincronizar contra snapshot stale produz falsos negativos (drift mascarado).

   Opcoes:
     [r] Rodar /brain-map rebuild agora.
     [w] Prosseguir com warning (relatorio cita `snapshot_stale: true`).
     [n] Cancelar.
   ```
   - `r`: invocar `/brain-map rebuild` e re-ler `_graph/index.yaml` antes de seguir.
   - `w`: prosseguir; relatorio carrega `snapshot_stale: true` no header.
   - `n`: abortar.

### 5. Carregar grafo (uma unica vez, contrato graph-first)

Ler dos arquivos do snapshot:
- `_graph/edges.yaml` — todas as arestas com `metadata.track`, `status` (`valid`/`stale`/`broken`), `discovery_kind`.
- `_graph/index.yaml` — `forward_index`, `reverse_index`, `brokenness_index.{valid,stale,broken}`, `edges_by_type`, `orphan_artifacts`, `canonical_divergences_index.shadowed_in_branch`.

Filtrar por track:
- Se ` (v1.71.0+ — antes declarado sem produtor)active_track.type=trunk`: considerar arestas com `metadata.track == trunk` ou ausente (legado).
- Se `active_track.type=branch`: considerar arestas com `metadata.track == "branches/<slug>"` **e** trunk como canonico (fallback esparso). Nao cruzar para outras branches (Princípio 11).

Capturar:
- `broken[]` — destinos que sumiram (artefatos deletados, secoes renomeadas).
- `stale[]` — destinos modificados depois do origem (drift potencial).
- `orphan_artifacts[]` — artefatos do Brain sem `consumers[]` nem `sources[]` (exceto raiz canonica).
- `shadowed_in_branch[]` — quando active_track e branch, quais artefatos da branch sombreiam canonico do trunk.

### 6. Acionar `gap-radar` com contexto de track e snapshot pre-carregado

Invocar o agente `gap-radar` passando:
- `active_track` resolvido.
- `run_id` do snapshot consultado.
- Lista pre-computada de `broken`, `stale`, `orphan_artifacts`, `shadowed_in_branch` pertinentes a track.
- Argumento de escopo (`full` | area | track especifica em modo `--all-tracks`).

Antes de v0.12.4 a skill apenas instruia "acionar gap-radar". Em v0.12.4+, a skill **prepara o snapshot, resolve track, e entrega o subset graph-first ao agente** — `gap-radar` nao precisa re-resolver o grafo artefato-por-artefato. Isso fecha o drift conhecido onde `/sync` em projeto multi-track produzia relatorio cruzando trunk e branch (gap-radar lia ambos sem filtro).

`gap-radar` retorna findings classificados em:
- **Brain sem App**: artefatos do Brain (specs, plans, tasks, ADRs) sem implementacao detectavel em `{slug}-app/`.
- **App sem Brain**: codigo em `{slug}-app/` sem spec/contrato ancorado no Brain (codigo orfao).
- **Spec ↔ Code drift**: spec referencia API/component/file que nao existe no codigo, ou codigo implementa endpoint/component que diverge da spec.
- **Tasks concluidas vs codigo**: tasks com `status: done` cujo codigo esta divergente da spec referenciada.
- **Stale critico**: arestas em `stale` apontando para artefatos modelados que tiveram alteracao recente sem sincronia com codigo.

### 7. Apresentar relatorio

Relatorio conforma com `schemas/quality/sync-report-schema.md` (v0.13.0+). Header YAML obrigatorio:

```yaml
---
id: "sync-report-{run_id}"
type: sync-report
status: completed
created_at: "{ISO-8601}"
project_slug: "{project-slug}"
sync_run:
  run_id: "{ULID|UUID gerado agora}"
  active_track: { type, branch_slug }
  graph_snapshot_run_id: "{run_id consultado}"
  snapshot_stale: false | true
  scope: "full | <area> | --all-tracks"
  mode: single_track | all_tracks
  generated_at: "{ISO-8601}"
sources: [{ path: "_graph/index.yaml", type: graph_snapshot, ... }, ...]
consumers: []
manual_edges: []
---
```

Corpo agrupado por severidade (`critical` -> `high` -> `medium` -> `low`):

```
## Brain sem App ({N})
  - {brain_path} (severidade) — {motivo}
    Sugestao: criar {arquivo|funcao|componente} em {slug}-app/{path-sugerido}/

## App sem Brain ({N})
  - {slug}-app/{path} (severidade) — codigo sem spec ancorada
    Sugestao: rodar /spec para o {bounded-context} desse codigo, ou justificar como helper/util sem contrato

## Spec ↔ Code drift ({N})
  - spec: {spec_path}#{section} -> code: {slug}-app/{path}
    Divergencia: {detalhe}
    Severidade: {critical | high | medium | low}
    Sugestao: atualizar Brain (`/feature` rota Modelagem) ou atualizar codigo (`/implement` ou `/fix`)

## Tasks concluidas vs codigo ({N})
  - task: {task_id} (concluida em {date})
    Codigo divergente: {arquivo}
    Sugestao: revisar via `/review` ou abrir bug via `/fix`

## Stale critico ({N})
  - aresta: {from} -> {to} (stale por {N} runs)
    Severidade derivada de stale_history: {medium|high|critical}
    Sugestao: re-modelar lente afetada ou propagar mudanca ao Brain
```

### 7.1. Agregar pending_overrides[] em metadata.yaml (v1.4.2+)

> **Contrato canonico de agregacao** — `/sync` e a porta unica que agrega overrides ativos de todos os reviews (wave-review + spec-review) em `metadata.yaml#pending_overrides[]`, conforme `schemas/quality/wave-review-schema.md` e `spec-review-schema.md` Secao "TTL de Override". Reviewers nao escrevem em metadata diretamente (read-only sobre metadata).

1. **Varrer reviews da track ativa:**
   - Trunk: `{brain}/reviews/wave-*/_review.md` + `{brain}/reviews/spec-review/*.md`.
   - Branch: `{brain}/reviews/branches/{slug}/wave-*/_review.md` + `{brain}/reviews/branches/{slug}/spec-review/*.md`.
   - Em `--all-tracks`: varrer todas as tracks.

2. **Para cada relatorio**, extrair findings com `user_override` preenchido:
   - `finding_id`: id do finding.
   - `review_path`: path do `_review.md` que contem o override.
   - `category`: categoria do finding.
   - `severity`: critical | high (medium/low/info nao bloqueavam, nao precisam override).
   - `overridden_at`: `user_override.at`.
   - `expires_at`: `user_override.expires_at`.
   - `renewals_count`: `user_override.renewals_count` (default 0).
   - `rationale_summary`: primeiros 200 chars de `user_override.rationale`.
   - `status`: `active` se `now < expires_at`; `expired` caso contrario.

3. **Filtrar overrides que NAO devem aparecer em pending_overrides[]:**
   - `expired` ja re-emergido em review subsequente: omitir (o re-emerged finding pode ter um novo override que substitui o antigo).
   - `accepted_blocker: false`: omitir (override informativo, nao bloqueador).

4. **Escrever em `metadata.yaml#pending_overrides[]`:**
   - Substituir o array inteiro com a lista nova (re-agregacao completa, idempotente).
   - Estrutura conforme schema:
     ```yaml
     pending_overrides:
       - finding_id: "wr-005"
         review_path: "reviews/wave-2/_review.md"
         category: "internal_incoherences"
         severity: "critical"
         overridden_at: "2026-04-15T10:30:00Z"
         expires_at: "2026-04-29T10:30:00Z"
         renewals_count: 0
         rationale_summary: "Decisao adiada para iteracao 3 — equipe vai validar com stakeholder"
         status: "active"
     ```

5. **Calcular alertas <3 dias antes da expiracao** e incluir no resumo do relatorio:
   - Para cada override `active` cujo `(expires_at - now) < 3 dias`: incluir em `expiring_soon[]` no header do relatorio + alerta visivel ao usuario.

6. **Modo `--all-tracks`:** consolidar pending_overrides de **todas as tracks** em `metadata.yaml#pending_overrides[]` (track-discriminado pelo path em `review_path`).

7. **Permissao de escrita:** este passo escreve em `metadata.yaml` — Princípio 11 (apenas write-enabled auto-migram) aplica-se: `/sync` ja escreve em `operational/reports/`, esta agregacao e operacional, nao canonica. Diff em `metadata.yaml` mostrado ao usuario antes de gravar (human-gate informativo, nao bloqueante — o usuario pode rejeitar e seguir sem agregar).

### 8. Gravar relatorio no Brain (operational)

Persistir relatorio completo em `{brain}/operational/reports/sync-{run_id}.md` (pasta operacional — nao e canonica, fica fora do grafo, nao gera reverse-link). Apresentar ao usuario apenas o resumo executivo + caminho do relatorio completo.

Incluir no resumo executivo: `pending_overrides_total: N`, `expiring_soon: M (em <3 dias)` se houver.

### 9. NAO corrigir automaticamente

Apresentar findings + sugestoes; **nunca** mutar Brain ou App. O usuario decide proximo passo:
- Atualizar Brain: `/feature` (rota Modelagem ou Gate) ou `/fix` (rota Brain).
- Atualizar App: `/implement` (continuar fatia ativa) ou `/fix` (correcao isolada).
- Aceitar drift: registrar override em `operational/reports/sync-{run_id}.md` com justificativa textual.

## Modo `--all-tracks`

Quando o argumento e `--all-tracks`:
1. Iterar sobre `metadata.tracks.trunk` + cada `metadata.tracks.branches[<slug>]` que nao esteja `merged: true` ou `archived: true`.
2. Para cada track: rodar fluxo passos 4-7 isoladamente, com `active_track` simulado para aquela track (nao alterar o `active_track` real persistido em metadata).
3. Consolidar em relatorio unico conformante com `schemas/quality/sync-report-schema.md` (modo `all_tracks`):
   - `sync_run.mode: all_tracks`
   - Sub-relatorios por track (mesma estrutura que single_track) sob secao "Sub-relatorios por track".
   - Bloco final "Cross-track summary" com:
     - `tracks_audited[]`: lista canonica.
     - `canonical_divergences_active[]`: para cada par (branch, trunk_path) onde branch sombreia canonico — severity `critical` se nao declarada em manifest, `high` se declarada. Determinacao de `manifest_justification_present` segue algoritmo canonico em `schemas/quality/sync-report-schema.md` Secao "Algoritmo de manifest_justification_present" (match por origin: reopen → adr_invalidations[]; extend → gates.<gate>.adr_refs[]; dag_axis_reopened → dag_axis_reopened[]; modeling_semantic_shift → modeling_semantic_shifts[]).
     - `aggregated_drift_by_category`: contagem total + breakdown por track.
     - `pre_merge_readiness_by_branch[]`: para cada branch, `ready_for_merge: bool` (false se ha findings critical nao-overridados) + lista de bloqueadores + recomendacao acionavel.
4. Path do relatorio: `{brain}/operational/reports/sync-{run_id}-all-tracks.md`.

## Cuidados

- **Read-only sobre o Brain canonico.** /sync nao escreve em `briefing/`, `modeling/`, `gates/`, `sdd/`, `specs/`, `reviews/`, `evolution/`. Escreve apenas em `operational/reports/`.
- **Read-only sobre o App.** /sync nao toca em `{slug}-app/`. Apenas le.
- **Nao auto-migra metadata.** Se `active_track` ou `tracks` ausente, parar com mensagem e remeter ao `/track` / `/init`. Auto-migracao em skill read-only viola Princípio 11 (apenas write-enabled auto-migram).
- **Snapshot stale produz warning, nao bloqueio.** Sincronizar contra snapshot desatualizado e melhor que nao sincronizar — mas o relatorio carrega `snapshot_stale: true` para auditoria.
- **Princípio 8 (fluxo bidirecional).** /sync nao decide para qual lado propagar a divergencia. Apresenta opcoes; usuario escolhe.
