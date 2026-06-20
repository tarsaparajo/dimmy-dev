# Schema: Sync Report (Relatorio de Sincronizacao Brain ↔ App)

**Tipo:** Schema de saida estruturada
**Consumidores:** skill `/sync`, agente `gap-radar` (consumidor downstream para auditoria), agentes que leem relatorios operacionais (`self-improve`, futuras integracoes de telemetria)
**Fase:** Transversal (operational/reports)
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md`

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) e a identidade. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Posicao no fluxo

`/sync` produz relatorio no path `{brain}/operational/reports/sync-{run_id}.md` (operacional — fora do grafo, sem reverse-link). Diferente de `wave-review` e `spec-review`, sync-report nao bloqueia pipeline — e diagnostico cirurgico para detectar drift Brain ↔ Code antes de chegar ao PR-review.

Em modo `--all-tracks`, o relatorio consolida sub-relatorios de todas as tracks (trunk + cada branch ativa nao mergeada/arquivada) em um unico arquivo, com secao final de cross-track summary.

Operadores consumidores:
- **Usuario humano:** le relatorio para decidir proximo passo (atualizar Brain via `/feature`/`/fix`, atualizar App via `/implement`, ou aceitar drift com override).
- **`gap-radar`:** quando rodado de forma standalone, le relatorios anteriores para evitar reduplicacao.
- **`self-improve`:** le agregado de relatorios para detectar padroes recorrentes (ex.: certa lente sempre drifta).

---

## Estrutura (YAML + Markdown)

Cabecalho YAML obrigatorio:

```yaml
---
id: "sync-report-{run_id}"
type: sync-report
status: completed
created_at: "{ISO-8601}"
project_slug: "{project-slug}"
sync_run:
  run_id: string                          # ULID/UUID gerado por /sync
  scope: "full" | string | "--all-tracks" # "full" | nome de area | "--all-tracks"
  generated_at: "{ISO-8601}"
  graph_snapshot_run_id: string           # run_id do _graph/index.yaml consultado
  snapshot_stale: boolean                 # true se snapshot estava defasado quando sync rodou
  active_track:                           # track ativa quando sync rodou (em --all-tracks: track corrente quando comando foi invocado)
    type: trunk | branch
    branch_slug: string | null
  mode: single_track | all_tracks         # single_track: relatorio simples. all_tracks: contem sub-relatorios + cross-track summary.

# Frontmatter de grafo — sync-report e folha (nao recebe consumers)
sources:                                  # snapshot do grafo + metadata + briefing global
  - path: string
    type: graph_snapshot | metadata | briefing | branch_manifest
    description: string
consumers: []                             # back-fillado vazio por design (relatorio operacional)
manual_edges: []                          # geralmente vazio
---
```

Corpo:

```markdown
## Resumo executivo

{N} achados totais — {C} critical, {H} high, {M} medium, {L} low.
Recomendacao geral: {recommended_action}

## Findings ({mode = single_track})

### Brain sem App ({N})
- {brain_path} (severidade) — {motivo}
  Sugestao: {sugestao}

### App sem Brain ({N})
- {app_path} (severidade) — codigo sem spec ancorada
  Sugestao: {sugestao}

### Spec ↔ Code drift ({N})
- spec: {spec_path}#{section} -> code: {app_path}
  Divergencia: {detalhe}
  Severidade: {critical | high | medium | low}
  Sugestao: {sugestao}

### Tasks concluidas vs codigo ({N})
- task: {task_id} (concluida em {date})
  Codigo divergente: {arquivo}
  Sugestao: {sugestao}

### Stale critico ({N})
- aresta: {from} -> {to} (stale por {N} runs)
  Severidade derivada de stale_history: {medium|high|critical}
  Sugestao: {sugestao}
```

Em modo `--all-tracks`, secao de findings e substituida por:

```markdown
## Sub-relatorios por track

### Track: trunk
{findings agrupados por categoria, mesmo formato do single_track}

### Track: branches/{slug-1}
{idem}

### Track: branches/{slug-2}
{idem}

## Cross-track summary

### Tracks auditadas ({N})
- trunk
- branches/{slug-1}
- branches/{slug-2}

### Divergencias canonicas ativas ({N})
Branches que sombreiam canonico do trunk de forma incompativel:
- branches/{slug}: {brain_path} sombreia {trunk_path} — divergencia em {field}
  Severidade: {critical | high}
  Origem: {extend | reopen}
  Justificativa registrada em manifest: {sim | nao}
  Sugestao: {sugestao}

### Drift agregado por categoria
- Brain sem App: {N} (trunk: {n}, branches: {n1+n2+...})
- App sem Brain: {N} (trunk: {n}, branches: {n1+n2+...})
- Spec ↔ Code drift: {N} (trunk: {n}, branches: {n1+n2+...})
- Tasks concluidas vs codigo: {N}
- Stale critico: {N}

### Pre-merge readiness por branch
Para cada branch nao-mergeada:
- branches/{slug}: pronta_para_merge: {true|false}
  Bloqueadores: {lista de findings critical}
  Recomendacao: {sugestao acionavel}
```

Ao final (independente do mode):

```markdown
## Override registrados

{lista de overrides aplicados em sub-relatorios anteriores que ainda valem}

## Proximo passo recomendado

{recommended_next_step}
```

---

## Categorias de Findings

Mesmas categorias produzidas por `gap-radar` quando consumido por `/sync`:

| Categoria | Definicao | Severidade default |
|---|---|---|
| `brain_without_app` | Artefato do Brain (spec, plan, task, ADR) sem implementacao detectavel em `{slug}-app/` | medium |
| `app_without_brain` | Codigo em `{slug}-app/` sem spec/contrato ancorado no Brain | medium |
| `spec_code_drift` | Spec referencia API/component/file que nao existe no codigo, ou codigo implementa endpoint que diverge da spec | high |
| `tasks_done_vs_code` | Task com `status: done` cujo codigo esta divergente da spec referenciada | high |
| `stale_critical` | Edge em `stale` apontando para artefato modelado com alteracao recente sem sincronia com codigo. Severidade escala via thresholds canonicos | medium / high / critical |

Severidade escalada conforme thresholds canonicos de `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 14.7 (`consecutive_stale_runs >= 3` -> high; `>= 6` -> critical; `total_stale_episodes >= 5` -> high; `consecutive_broken_runs >= 2` -> critical).

---

## Cross-Track Summary (apenas modo `--all-tracks`)

Bloco unico que consolida visao multi-branch antes de merge ou auditoria geral. Componentes obrigatorios:

### `tracks_audited[]`
Lista canonica de tracks auditadas. Trunk sempre presente. Branches: apenas as nao-mergeadas/arquivadas registradas em `metadata.yaml#tracks.branches[]`.

### `canonical_divergences_active[]`
Para cada par (branch, trunk_path) onde a branch sombreia o canonico de forma incompativel:

```yaml
- branch_slug: string
  brain_path: string                      # path da branch (em branches/{slug}/...)
  trunk_path: string                      # path canonico sombreado
  divergence_field: string                # campo/secao com divergencia
  severity: critical | high
  origin: extend | reopen | dag_axis_reopened | modeling_semantic_shift
  manifest_justification_present: boolean # branch-manifest.md#canonical_divergences[] tem entrada justificando?
  suggested_action: string
```

Severidade `critical` quando `manifest_justification_present: false` (divergencia nao declarada). Severidade `high` quando declarada — mesmo justificada, mantida no relatorio para visibilidade pre-merge.

#### Algoritmo de `manifest_justification_present` (v0.15.0+)

Determinar se uma divergencia detectada tem entrada correspondente em `branch-manifest.md#canonical_divergences[]`:

```
manifest_justification_present(divergencia, branch-manifest):
  origin = divergencia.origin

  if origin == "reopen":
    # Procurar em adr_invalidations[]
    for entry in branch-manifest.canonical_divergences.adr_invalidations:
      if entry.trunk_adr_ref == divergencia.trunk_path
         and entry.branch_revision_adr_ref == divergencia.brain_path
         and entry.user_justification not empty
         and entry.human_gate_etapa_1 not empty
         and entry.human_gate_etapa_2 not empty:
        return True
    return False

  if origin == "extend":
    # Extends nao geram entrada em adr_invalidations[].
    # Procurar em gates[<gate>].adr_refs[] da branch (branch-manifest -> gates_status).
    # Extend e legitimo por padrao se _mode.md == extend e ADR existe; nao precisa justificativa adicional.
    if exists branch-manifest.gates.<gate>.adr_refs containing divergencia.brain_path:
      return True
    return False

  if origin == "dag_axis_reopened":
    # Procurar em dag_axis_reopened[]
    for entry in branch-manifest.canonical_divergences.dag_axis_reopened:
      if entry.lens == divergencia.affected_lens
         and entry.wave == divergencia.affected_wave
         and entry.axis_name == divergencia.divergence_field
         and entry.rationale not empty:
        return True
    return False

  if origin == "modeling_semantic_shift":
    # Procurar em modeling_semantic_shifts[]
    for entry in branch-manifest.canonical_divergences.modeling_semantic_shifts:
      if entry.lens == divergencia.affected_lens
         and entry.concept == divergencia.divergence_field
         and entry.branch_position not empty:
        return True
    return False

  # Origin desconhecido — tratar como nao-justificado (conservador)
  return False
```

**Regras complementares:**

1. **Match exato.** Path comparison usa path canonico (resolvido — nao depende de delimitadores literais). Field comparison usa campo declarado em `divergence_field`.
2. **Justificativa vazia conta como nao-presente.** `user_justification: ""` ou `rationale: " "` (so whitespace) e tratado como ausente. Validador deve `strip()` e checar tamanho > 0.
3. **Reopen exige duas etapas.** Se `human_gate_etapa_1` ou `human_gate_etapa_2` ausente em entrada de `adr_invalidations[]`, justificativa e considerada **incompleta** mesmo com `user_justification` preenchido — finding emitido com severidade `critical` mesmo com manifest entry presente, citando `evidence.incomplete_manifest_entry: missing_human_gate_step`.
4. **Extend implicito.** Quando `origin: extend` e ADR aparece em `gates.<gate>.adr_refs[]` mas NAO em `canonical_divergences.adr_invalidations[]`: justificativa considerada presente (extend nao invalida — registro em adr_refs basta).
5. **Override em `accepted_drift`.** Findings com `accepted_drift: true` declarado em `branch-manifest.md#accepted_drift[]` continuam aparecendo no relatorio com flag `accepted_at: <ISO-8601>` e `acceptance_rationale`, mas NAO bloqueiam merge. Override e ortogonal a `manifest_justification_present` — uma divergencia pode ter justificativa presente E ser explicitamente aceita (ambos os flags `true`).
6. **Branch sem `branch-manifest.md`.** Se manifesto ausente, `manifest_justification_present: false` para toda divergencia da branch + finding adicional de severidade `critical` `missing_branch_manifest`.

### `aggregated_drift_by_category`
Contagem total e breakdown por track. Formato:

```yaml
brain_without_app:
  total: integer
  by_track:
    trunk: integer
    "branches/{slug}": integer
app_without_brain: { total, by_track }
spec_code_drift: { total, by_track }
tasks_done_vs_code: { total, by_track }
stale_critical: { total, by_track }
```

### `pre_merge_readiness_by_branch[]`
Para cada branch nao-mergeada:

```yaml
- branch_slug: string
  ready_for_merge: boolean                # false se ha findings critical bloqueantes
  blockers:                               # findings critical que bloqueiam merge
    - finding_id: string
      category: string
      summary: string
  recommendation: string                  # acao acionavel (resolver na branch | propagar ao trunk antes | aceitar override)
```

`ready_for_merge: true` exige zero findings `critical` nao-overridados. Findings `high` nao bloqueiam mas sao destacados na recomendacao.

### `branch_staleness_warning` (v0.15.0+)

Para cada branch ativa, computar tempo decorrido desde criacao da branch (campo `tracks.branches[<slug>].created_at` em `metadata.yaml`) ate `<agora>`, e tempo decorrido desde a ultima atividade na branch (`tracks.branches[<slug>].last_activity_at`).

```yaml
branch_staleness_warning:
  - branch_slug: string
    created_at: "{ISO-8601}"
    last_activity_at: "{ISO-8601}"
    days_since_creation: integer
    days_since_last_activity: integer
    base_at_run: string                 # snapshot do trunk em que a branch derivou
    runs_drift_from_trunk: integer      # quantos runs do trunk aconteceram desde base_at_run
    severity: info | medium | high | critical
    recommendation: string
```

**Thresholds canonicos para severity (v0.15.0+, ajustaveis via `metadata.yaml#quality_thresholds.branch_staleness`):**

| Condicao                                                                   | Severity | Recomendacao                                                                          |
|-----------------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------|
| `days_since_last_activity >= 14` E `days_since_last_activity < 30`         | medium   | Branch atrasada — considere mergear ou arquivar                                        |
| `days_since_last_activity >= 30` E `days_since_last_activity < 60`         | high     | Branch potencialmente abandonada — re-validar intent ou arquivar                       |
| `days_since_last_activity >= 60`                                           | critical | Branch quase certamente abandonada — arquivar ou justificar abertura prolongada       |
| `runs_drift_from_trunk >= 20` E `days_since_creation >= 14`                | high     | Branch divergiu muito do trunk — risco alto de conflito no merge                      |
| `runs_drift_from_trunk >= 50`                                              | critical | Branch fora-de-sincronia critica — rebase contra trunk antes de continuar             |

Override por projeto via `metadata.yaml#quality_thresholds.branch_staleness.{medium_days, high_days, critical_days, drift_high, drift_critical}`. Validacao: `medium_days < high_days < critical_days` estritamente.

Warning aparece em `/sync --all-tracks` no bloco `Cross-Track Summary`. Nao bloqueia operacao — branch staleness e contexto operacional, nao gate. Override e sempre permitido com justificativa em `branch-manifest.md#staleness_acknowledged`.

---

## Severidades

- `critical`: drift que bloqueia merge ou e regulatorio. Aparece em destaque no resumo executivo. Em modo `--all-tracks`, contribui para `pre_merge_readiness_by_branch[].ready_for_merge: false`.
- `high`: drift relevante exigindo acao consciente, nao bloqueante.
- `medium`: drift por endereçar, pode ser deferred.
- `low`: anotacao de qualidade.

---

## Path de Gravacao

`/sync` grava o relatorio em path operacional:
- Modo single_track: `{brain}/operational/reports/sync-{run_id}.md`
- Modo `--all-tracks`: `{brain}/operational/reports/sync-{run_id}-all-tracks.md`

`operational/reports/` esta **fora do grafo** — nao gera reverse-link, nao aparece em queries graph-first, nao e auditado por `wave-reviewer`/`spec-reviewer`. E pasta operacional pura.

Re-execucao: cada `/sync` gera novo `run_id`. Relatorios anteriores nao sao sobrescritos — preservar historico para tendencia (`/brain-trend` futuro pode consumir).

---

## Override de Findings

Overrides em sync-report seguem semantica diferente de wave-review/spec-review:

- `/sync` e read-only sobre o Brain canonico — nao bloqueia pipeline. "Override" aqui significa **aceitar drift** com justificativa registrada.
- Usuario invoca `OVERRIDE: <justificativa>` por finding. Reviewer registra `accepted_drift: true` + rationale + timestamp no relatorio.
- Aceita-se override de qualquer severidade (incluindo `critical`), porque o efeito do override em sync-report e **documentar drift consciente**, nao desbloquear pipeline.
- Override nao remove o finding do relatorio — adiciona campo `accepted_drift_log[]`.

---

## Diferencas em relacao a wave-review e spec-review

| Aspecto | sync-report | wave-review | spec-review |
|---|---|---|---|
| Escopo | Brain ↔ Code (cross-fase) | Onda de modelagem | Spec SDD individual |
| Bloqueio | Nao bloqueia pipeline (operacional) | Bloqueia avanco para proxima onda | Bloqueia /plan/task/implement da fatia |
| Path | `operational/reports/` (fora do grafo) | `reviews/wave-N/_review.md` (no grafo) | `reviews/spec-review/{id}.md` (no grafo) |
| Modo multi-track | `--all-tracks` (cross-track summary) | Apenas track corrente | Apenas track corrente |
| Reverse-link | Nao gera | Gera | Gera |
| Override semantica | Documenta drift aceito | Desbloqueia avanco | Desbloqueia downstream skills |

---

## Compatibilidade

- **Pre-v0.13.0:** `/sync` produzia relatorio markdown livre sem schema formal — relatorios antigos nao validam contra este schema mas permanecem legiveis.
- **v0.13.0+:** todo novo `/sync` produz relatorio conformante. Relatorios antigos podem coexistir; `gap-radar` e `self-improve` toleram ambos os formatos durante perdiodo de transicao.

---

## Rationale

Antes de v0.13.0, `/sync` em projeto multi-track produzia relatorio em formato livre. Isso causava:
1. Visao cross-track ad-hoc — usuario tinha que ler N sub-relatorios sequencialmente para detectar divergencia entre branches.
2. `gap-radar` em modo standalone nao podia consumir relatorio anterior de `/sync` para evitar reduplicacao (formato instavel).
3. `self-improve` nao tinha como detectar padroes longitudinais (mesma lente sempre drifta? mesma branch sempre carrega divergencias canonicas?).

Schema formal resolve as tres lacunas: cross-track summary canonico, formato estavel para consumo downstream, agregacao por categoria/track auditavel.
