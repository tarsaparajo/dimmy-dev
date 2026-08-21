---
description: "Analise temporal de tendencia do grafo do Brain. Le {slug}-brain/_graph/edges.yaml + history/ + metadata.stale_history dos edges atuais e produz relatorio de tendencia: drift acelerando? edges cronicos? hot-spots por fase? velocidade de resolucao? Read-only — nao muta o grafo, apenas projeta tendencia sobre snapshots historicos."
argument-hint: "[--last=N] [--phase=<phase>] [--top=N] [--severity=<low|medium|high|critical>] [--output=<path>]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Glob, Grep, Bash]
---

# /brain-trend — Analise Temporal de Tendencia do Grafo

## Contexto

O grafo materializado captura estado em cada run de `/brain-map rebuild`. **v1.34.0+:** os snapshots anteriores vivem na tabela `snapshots` do `{slug}-brain/_graph/brain.db` (janela ilimitada; substitui o antigo cap de 10 arquivos em `_graph/history/`). Cada edge carrega `metadata.stale_history` persistente com contadores cumulativos (`first_stale_detected_at`, `total_stale_episodes`, `consecutive_stale_runs`, `last_resolved_at`, etc — v0.8.2+).

Esta skill **analisa tendencia ao longo do tempo** combinando:
1. **Cumulativo por edge** (`metadata.stale_history` no `edges.yaml` corrente).
2. **Trajetoria entre runs** (varredura sobre `history/`).

E produz um relatorio acionavel: drift esta acelerando? quais edges sao cronicamente quebrados? qual fase concentra mais drift? velocidade media de resolucao? Hot-spots por subsistema?

**Read-only.** Nao muta `_graph/`, nao toca artefatos do Brain. Saida vai para o usuario (e opcionalmente para arquivo via `--output`).

## Argumentos

| Filtro                | Valores                       | Efeito                                                                                          |
|-----------------------|-------------------------------|-------------------------------------------------------------------------------------------------|
| `--last=<N>`          | inteiro (default 5)           | Limita analise aos ultimos N runs (snapshot atual + N-1 historicos). Max 10 (limite do `history/`). |
| `--phase=<phase>`     | `briefing` ... `reviews`      | Filtra metricas por fase canonica.                                                              |
| `--top=<N>`           | inteiro (default 10)          | Quantos edges/nodes hot-spot reportar.                                                          |
| `--severity=<s>`      | `low` ... `critical`          | Filtra `chronic_drift_findings` por severidade derivada de `stale_history` (thresholds canonicos em `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 14.7). |
| `--output=<path>`     | path                          | Grava relatorio em arquivo markdown alem de imprimir. Default: apenas stdout.                    |
| `--include-resolved`  | (sem valor)                   | Inclui edges que voltaram a `valid` recentemente (default: omitidos para focar em drift ativo). |

Sem argumento: roda com defaults (`--last=5 --top=10`).

## Quando usar

- Antes de `/wave-review` ou `/spec-review` para entender contexto longitudinal de drift na fase.
- Periodicamente (semanal/mensal) como auditoria de saude do grafo.
- Apos onda de mudancas grandes (refactor, branch merge) para ver impacto no drift.
- Quando `gap-radar`/`wave-reviewer`/`spec-reviewer` reportam findings cronicos repetidos — `/brain-trend` da contexto historico.
- Para identificar fase ou subsistema "doloroso" que concentra drift.

## Pre-requisitos

- `metadata.yaml` com `project_slug`.
- `{slug}-brain/_graph/brain.db` existe (v1.34.0 — contem a tabela `snapshots` com o historico + `edge_stale_history` com o cumulativo por edge). Fallback: `edges.yaml` + `_graph/history/*.yaml` em projetos ainda nao migrados.
- Ideal: a tabela `snapshots` tem ao menos 2 linhas (caso contrario, analise reduz a foto do estado atual sem tendencia).

## Instrucoes

1. Resolver `project_slug` e `active_track` em `metadata.yaml`.
2. Validar argumentos (`--last` agora **sem clamp de 10** — v1.34.0, a tabela `snapshots` guarda historico ilimitado; `--top` >= 1; `--severity` no enum).
3. **Fonte (v1.34.0):** abrir `{slug}-brain/_graph/brain.db`. Fallback para `edges.yaml`+`_graph/history/*.yaml` se o `.db` nao existe.
4. **Serie temporal via SQL:** `SELECT run_id, generated_at, totals_json, metrics_json FROM snapshots ORDER BY generated_at DESC LIMIT ?` (`--last`). **(v1.34.0: substitui o glob de `_graph/history/edges-*.yaml`; janela ilimitada — resolve a limitacao de 10 snapshots.)** Fallback: glob `_graph/history/edges-*.yaml`, ordenar por `generated_at`.
   > **(v1.71.0+) `metrics_json` e sempre `NULL`.** A coluna existe no DDL desde v1.34.0 mas o `upsert_all` a grava hard-coded `None` — nenhuma metrica agregada por run e persistida. **Nao derivar nada dela**, e nao apresentar ausencia de valor como "sem drift" ou "tendencia estavel": e ausencia de INSTRUMENTO. Toda tendencia real desta skill sai de `totals_json` (contagens agregadas por run), de `edge_stale_history` (cumulativo por edge) e da tabela `transitions` (deltas de status por run). Consequencia direta: **nao ha serie historica de core drift** — ver a nota "Core drift NAO tem serie historica" em Notas.
5. Para cada run: extrair `totals` (edges_total, edges_by_status) de `totals_json`. Cachear `runs[i] = { run_id, generated_at, edges_total, edges_by_status }`. O `stale_history` cumulativo por edge vem de `SELECT * FROM edge_stale_history` (nao mais de varrer edges.yaml).
6. Computar metricas:

   **6.1 Tendencia agregada (sequencia temporal sobre `--last` runs):**
   - Serie de `edges_total` por run.
   - Serie de `edges_by_status.broken` e `edges_by_status.stale` por run.
   - **Velocidade de drift** (delta de stale+broken entre runs consecutivos): media e desvio. Aceleracao = ultimo delta vs media.
   - **Velocidade de resolucao**: numero de transicoes `(stale|broken) -> valid` por run, derivada de `index.yaml#resolved_transitions[]` quando disponivel.
   - **(v1.84.0) Serie por CAUSA de stale**: `transitions.cause` passa a ser preenchida tambem em stale, entao a tendencia pode ser quebrada em `semantic_drift` x `content_changed` x `phase2_reprocessing`. **Nao comparar series que atravessem o schema 1.7 -> 1.8**: ate a 1.7 um `touch` produzia stale e a causa era sempre nula, entao a queda de volume na virada e **mudanca de instrumento**, nunca melhora de saude do grafo.

   **6.2 Edges cronicos (cumulativo via `metadata.stale_history`):**
   - Top `--top` edges por `total_stale_episodes` (drift recorrente).
   - Top `--top` edges por `consecutive_stale_runs` (drift atualmente prolongado).
   - Top `--top` edges por `consecutive_broken_runs` (broken nao resolvido — critico).
   - Filtrar por `--severity` aplicando thresholds canonicos da Secao 14.7 do `ANCHOR_RESOLUTION_PROTOCOL.md`:
     - `consecutive_stale_runs >= 3` -> high
     - `consecutive_stale_runs >= 6` -> critical
     - `total_stale_episodes >= 5` -> high
     - `total_stale_episodes >= 5` AND `consecutive_stale_runs >= 3` -> critical
     - `consecutive_broken_runs >= 2` -> critical

   **6.3 Hot-spots por fase (apos `--phase` filter, se aplicavel):**
   - Para cada fase canonica, contar: edges drifted (stale + broken) totais; edges drifted unicos (deduped por `id`); soma de `total_stale_episodes`; razao `drifted/total` na fase.
   - Ranquear fases por razao decrescente — fase com maior densidade de drift e o hot-spot.

   **6.4 Hot-spots por node:**
   - Para cada `node_id` (de `index.yaml#node_index`, v0.11.0+), contar edges incoming + outgoing com `status` em [stale, broken]. Top `--top` nodes mais problematicos.

   **6.5 Detectar transicoes recentes:**
   - Diff entre snapshot atual e snapshot[-2] sobre o conjunto de edges com `metadata.stale_history.consecutive_stale_runs` ou `consecutive_broken_runs` que aumentaram. Lista de "drift novos" deste run.
   - Edges que tiveram `last_resolved_at` no run mais recente (drift resolvidos). Incluidos apenas se `--include-resolved`.

   **6.6 Ediges descobertos via `discovery_kind: revision_adr` (v0.9.0+):**
   - Quantos edges `invalidates` foram emitidos automaticamente vs declarados manualmente. Tendencia ao longo dos runs (`--last`).

   **6.7 Renomeacoes de node (v0.11.0+; rota corrigida v1.154.0):**
   - Listar os nodes com `previous_paths[]` nao-vazio (`node_index` na projecao; `node_previous_paths` no `.db`). Indica artefatos com identidade movediça.
   - **A serie POR RUN nao e materializada** — a forma anterior deste passo prometia `node_renames[]` "do run atual e dos anteriores", uma chave que a projecao nunca emitiu (o evento vive so no report efemero do rebuild). Vale aqui a mesma regra do core drift abaixo: se o operador pedir a tendencia por run, declarar a lacuna e oferecer a derivacao por `git log` do proprio `index.yaml` — nunca inventar numero.

   **6.7.1 Limitacao conhecida — rename cross pre/post `node_id` (v0.15.0+):**
   - `node_renames[]` so detecta renomeacao quando o artefato tem `id:` no frontmatter em **ambos** os snapshots (antes e depois). Renomeacoes que cruzam o limite "sem id → com id" ou "com id → sem id" ficam invisiveis: o artefato aparece como "novo" no run que ganha id e como "deletado" no run que perde id.
   - **Tambem invisivel:** rename + mudanca de id no mesmo run (ex.: `lens-04-domain.md` → renomeado para `lens-04-behavior.md` E `id: lens-04-domain` → `id: lens-04-behavior`). Sem ancora estavel para correlacionar pre/post.
   - **Mitigacao:** `brain-trend` exibe na secao "Renomeacoes" um sub-bloco `suspected_renames_by_path_similarity` que aplica heuristica de **distancia de Levenshtein** entre paths de artefatos `deleted` e `created` no mesmo run, com threshold default `<=0.3 * max(len(a), len(b))` (paths "muito parecidos"). Cada entrada sugere "possivel rename, verificar manualmente". Severidade `info`.
   - **Falsos positivos esperados:** dois artefatos novos com nomes proximos (ex.: `lens-29-content-a.md` + `lens-29-content-b.md`) viram suspeita. Usuario revisa.
   - **Como evitar a limitacao a longo prazo:** garantir que todo artefato no Brain tenha `id:` no frontmatter desde a criacao (regra ja em `schemas/project/*` desde v0.10.0). Artefatos legados pre-id sao a fonte primaria desta limitacao.

7. Renderizar relatorio em markdown:

   ```
   # Brain Graph Trend — {project_slug}
   Run analisada (mais recente): {run_id} ({generated_at})
   Janela: ultimos {N} runs
   Filtros: phase={phase|all}, severity={severity|all}

   ## Tendencia agregada
   | Run | generated_at | edges_total | valid | stale | broken |
   |---|---|---|---|---|---|
   | ... | ... | ... | ... | ... | ... |

   Velocidade de drift media: {N edges/run}
   Aceleracao: {valor} ({tendencia: estavel | acelerando | desacelerando})
   Velocidade de resolucao: {N edges/run resolvidos}

   ## Edges cronicos (top {N})
   | edge_id | from | to | type | total_episodes | consecutive_runs | severity |
   |---|---|---|---|---|---|---|
   | ... | ... | ... | ... | ... | ... | ... |

   ## Hot-spots por fase
   | fase | drifted/total | densidade |
   |---|---|---|
   | ... | ... | ... |

   ## Hot-spots por node
   | node_id | edges_drifted | total_episodes_sum |
   |---|---|---|
   | ... | ... | ... |

   ## Drift novos neste run
   {lista}

   ## Drift resolvidos (se --include-resolved)
   {lista}

   ## Renomeacoes de node (ultimos N runs)
   {lista}

   ## Core drift — FOTO DO RUN CORRENTE (v1.8.0+; escopo corrigido em v1.71.0+)
   Estado corrente do `index.yaml#core_drift_index[]` — **nao e serie temporal**. Ver a nota
   "Core drift nao tem serie historica" em Notas antes de prometer tendencia aqui.

   | edge_id | from (Brain) | to (core/) | track / branch_slug | briefing_version_current | at_last_update | drift_magnitude | severidade | acao sugerida |
   |---|---|---|---|---|---|---|---|---|
   | ... | ... | ... | trunk \| branch/{slug} | ... | ... | "1 minor + 2 patches behind" | info..critical | ... |

   Distribuicao de severidade no run corrente: critical {N} | high {N} | medium {N} | info {N}
   Distribuicao por pista (v1.69.0+): trunk {N} | branch {N} (por slug: {slug}: {N} ...)
   Delta vs run anterior: **so disponivel se o operador tiver o `index.yaml` do run anterior
   no git** — derivar por `git diff` do `index.yaml`, declarando explicitamente que a
   comparacao veio do versionamento, nao do `.db`. Sem isso: "delta indisponivel".

   ## Recomendacoes
   - {derivadas das metricas: ex.: "fase X concentra 70% do drift — priorizar review", "edge Y broken ha 4 runs — corrigir ancora", "core/{tema}/{artefato} esta com drift critical no run corrente — atualizar o core/ OR absorver o delta via /canonize"}
   ```

8. Imprimir relatorio. Se `--output` fornecido, gravar tambem em arquivo (cria pasta se necessario; tipicamente `{slug}-brain/operational/reports/trend-{run_id-prefix}.md`).
9. Citar `run_id` do snapshot atual e `run_ids` dos snapshots historicos consultados em rodape para auditoria.

## Notas

- **Read-only.** Nenhuma operacao muta `_graph/` ou artefatos do Brain. Saida e relatorio textual; arquivo opcional vai para `operational/reports/` (fora do escopo do `brain-map`).
- **Janela ilimitada (v1.34.0+).** O historico de snapshots vive na tabela `snapshots` do `{slug}-brain/_graph/brain.db` (janela ilimitada — sem o antigo cap de 10 arquivos em `_graph/history/`). `--last N` limita a serie aos N mais recentes via `LIMIT N`; sem `--last`, usa toda a serie. Fallback (sem `.db`): glob `_graph/history/edges-*.yaml`.
- **`metadata.stale_history` e cumulativa.** Contadores como `total_stale_episodes` refletem historia inteira — tendencia cumulativa nao depende de quantos snapshots sobreviveram.
- **Core drift NAO tem serie historica (de-escopo honesto, v1.71.0+).** Ate v1.70.0 esta skill prometia um "Core drift historico" computado "consumindo `index.yaml#core_drift_index[]` em **cada snapshot historico**". Esse insumo nao existe:
  1. **Nao ha arquivo de snapshot por run desde v1.34.0.** `_graph/history/edges-{run_id}.yaml` foi aposentado quando o grafo migrou para o `.db`; o `index.yaml` corrente e sobrescrito a cada rebuild. Nao ha `index.yaml` de runs passados para varrer.
  2. **A tabela `snapshots` do `.db` nao guarda drift.** Ela persiste `run_id`, `generated_at`, `active_track_*` e `totals_json` (contagens de edges por tipo/status + `artifacts_indexed`). A coluna `metrics_json` — o unico lugar onde uma serie de drift caberia — e gravada **hard-coded `None`** pelo `upsert_all`. Coluna declarada, nunca populada.
  3. **`edge_stale_history` nao cobre core drift.** Ela e longitudinal de verdade, mas registra apenas episodios de `stale`/`broken`. Um edge `empirical_anchor` com drift permanece `status: valid` por doutrina (core_drift e **alerta, nao bloqueio** — `graph-snapshot-schema.md#politica`), entao nunca entra nesses contadores.

  **O que a skill PODE afirmar longitudinalmente** (e so isso): (a) `edge_stale_history` — episodios e runs consecutivos de `stale`/`broken` por edge, cumulativos desde sempre; (b) a tabela `transitions` — os deltas de status por `run_id`, que se acumulam entre runs; (c) `snapshots.totals_json` — a evolucao das contagens agregadas. Nada disso e drift Brain↔`core/`.

  **O que a skill deve dizer sobre core drift:** apresenta-lo como **foto do run corrente**, com distribuicao de severidade e por pista. Se o operador pedir tendencia de core drift explicitamente, responder que a serie **nao e materializada**, oferecer a derivacao por `git log`/`git diff` do proprio `index.yaml` (que e versionado e diffavel — este e o unico historico real de core drift que existe hoje) e nao inventar numero. Prometer tendencia sem insumo e pior do que declarar a lacuna: produz um relatorio confiante e falso.
- **Severidade vem do protocolo canonico.** Thresholds em `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 14.7. Mudanca de threshold deve ser sincronizada com `gap-radar`/`wave-reviewer`/`spec-reviewer`.
- **Sem snapshots historicos.** Se a tabela `snapshots` tem so uma linha (projeto novo ou primeira run apos rebuild), skill reporta "tendencia indisponivel — execute mais rebuilds para acumular historico" e produz apenas snapshot estatico (foto do estado atual com `stale_history` cumulativa).
- **I/O eficiente.** A serie vem de um unico `SELECT` no `.db` (nao de N arquivos YAML). Skill prioriza leitura unica; nao re-le artefatos do Brain.
- Schemas-fonte: `schemas/_graph/edge-schema.md` (`metadata.stale_history`), `schemas/_graph/graph-snapshot-schema.md` (`*_transitions[]`, `node_index` — cujo `previous_paths[]` e o rastro de renomeacao; nao ha chave `node_renames` na projecao). Protocolo canonico de severidade: `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 14.7.

## Exemplos de uso

```
/brain-trend
/brain-trend --last=10 --top=20
/brain-trend --phase=modeling --severity=critical
/brain-trend --include-resolved --output=trend-2026-04.md
/brain-trend --phase=sdd --top=5
```
