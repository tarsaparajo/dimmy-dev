---
description: "Consulta estruturada ao grafo materializado do Brain. Le apenas {slug}-brain/_graph/index.yaml e responde queries cirurgicas: 'quem consome lens-04?', 'quais specs estao stale ha mais de 3 runs?', 'quais ADRs invalidam ADR-007 do trunk?', 'quais artefatos estao orfaos?', 'qual task cobre invariante INV-12?'. Modo read-only — nunca muta o Brain."
argument-hint: "<query-type> [params]  | examples: consumers <path> | broken | stale [min-runs] | orphans | invalidates <adr-path> | tested-by <invariant-or-slo-path> | covers <task-id> | shadowed | by-type <edge-type>"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash
---

# /brain-query — Consulta ao Grafo Materializado

## Contexto

O grafo materializado (`{slug}-brain/_graph/index.yaml`) ja contem todas as relacoes entre artefatos do Brain. Esta skill traduz perguntas naturais frequentes em leituras O(grep) sobre o `index.yaml`, sem reabrir artefatos individuais. **Read-only** — nunca grava, nunca muta. Quando o usuario quer entender estrutura sem modificar nada, esta e a porta de entrada.

Diferente de `/brain-map` (que **regenera** o snapshot), `/brain-query` **consulta** o snapshot existente. Se o snapshot esta defasado, esta skill recomenda `/brain-map check` ou `/brain-map rebuild` mas nunca executa essas operacoes.

## Argumentos

Sintaxe: `/brain-query <query-type> [params]`

Query types suportados:

| Query type        | Params                                  | O que retorna                                                                                  |
|-------------------|-----------------------------------------|------------------------------------------------------------------------------------------------|
| `consumers`       | `<path-ancora>`                         | Lista de artefatos que consomem o path (deriva de `index.yaml#reverse_index[<path>]`).         |
| `sources`         | `<path-ancora>`                         | Lista de artefatos que o path consome (deriva de `index.yaml#forward_index[<path>]`).          |
| `broken`          | (nenhum)                                | Lista de edges com `status: broken` (deriva de `brokenness_index.broken[]`).                   |
| `stale`           | `[min-runs]` (default 1)                | Lista de edges `status: stale` com `consecutive_stale_runs >= min-runs`.                       |
| `orphans`         | (nenhum)                                | Lista de artefatos sem nenhum edge incoming (deriva de `orphan_artifacts[]`).                  |
| `invalidates`     | `<adr-path>`                            | Lista de revision-ADRs que invalidaram este ADR (deriva de `edges_by_type.invalidates`).        |
| `invalidations`   | (nenhum)                                | Lista de TODAS as invalidacoes ativas (canonico ↔ branch).                                     |
| `tested-by`       | `<invariant-or-slo-or-scenario-path>`   | Lista de tasks/specs que cobrem este alvo (deriva de `edges_by_type.tested_by`).               |
| `covers`          | `<task-id>`                             | Lista de invariantes/SLOs/cenarios cobertos por esta task (deriva de `edges_by_type.covers`).  |
| `shadowed`        | (nenhum)                                | Lista de edges de branch que sombreiam edges canonicos de trunk (deriva de `canonical_divergences_index`). |
| `by-type`         | `<edge-type>`                           | Lista de edges com este `type` (deriva de `edges_by_type[<edge-type>]`).                        |
| `chronic-drift`   | `[min-episodes]` (default 5)            | Edges com `total_stale_episodes >= min-episodes` (drift cronico, v0.9.0+).                     |
| `derived-from`    | `<path-ancora>`                         | Cadeia de derivacao: artefatos cujo `derived_from` aponta path. Util para traçar lineage spec → task. |
| `node`            | `<node-id>` (formato `phase:id`)        | Resolve `node_id` para path corrente + lista paths anteriores conhecidos (renomeacoes). Util para auditar movimentacao de arquivos. |
| `renames`         | (nenhum)                                | Lista renomeacoes detectadas no ultimo run de `/brain-map rebuild` (deriva de `index.yaml#node_renames[]`).                       |
| `cohesive`        | `<nome-base>`                           | v1.2.0+ (P19). Retorna o conjunto coeso de fragmentos: arquivo-indice + todas as partes (paths + discriminadores), em ordem de leitura recomendada. Deriva de `index.yaml#cohesive_sets`. Capacidades que precisam ler substrato fragmentado usam isto como ponto de entrada — leitura parcial e detectada como `partial_substrate_read` pelos revisores. |
| `siblings`        | `<path-fragmento>`                      | v1.2.0+ (P19). Dado um path de parte (cohesive_fragment), retorna parent + must_read_together_with[]. Atalho quando a capacidade ja tem o path do fragmento mas precisa do conjunto coeso completo. |
| `core-artifacts`  | `[--topic <canonical_topic>]` opcional  | v1.8.0+. Lista todos os nodes `core:` indexados (artefatos sob `{repo-root}/core/`). Filtro opcional por `canonical_topic` (ex.: `--topic partner-discovery`). Retorna: `core_artifact_id`, `current_path`, `core_kind`, `canonical_topic`, `pointed_from_briefing`, `incoming_anchors_count`, `last_updated_at`, `briefing_version_at_last_update`. Deriva de `index.yaml#node_index` filtrado pelo namespace `core:`. |
| `core-drift`      | `[--severity <s>]` opcional             | v1.8.0+. Lista entries de `core_drift_index[]` (edges `empirical_anchor` com drift detectado entre `briefing.version` corrente e `core_artifact.briefing_version_at_last_update`). Filtro opcional por severidade (`info`/`medium`/`high`/`critical`). Retorna: `edge_id`, `from` (Brain), `to` (core/), `briefing_version_current`, `core_artifact_briefing_version_at_last_update`, `drift_magnitude_version`, `drift_magnitude_days`, `drift_severity`, `suggested_action`. Deriva de `index.yaml#core_drift_index[]`. |
| `empirical-anchors` | `<path-do-briefing>`                  | v1.8.0+. Lista artefatos `core/` apontados por uma secao especifica do briefing (edges tipo `empirical_anchor` cujo `from` casa o path passado). Retorna: `to_node_id` (`core:cd-{tema}-{slug}`), `to` (path do artefato `core/`), `target_section`, `drift_detected`, `drift_severity` (se aplicavel). Reverso natural: para "quem do briefing aponta para este `core/`?" use `/brain-query consumers core/{tema}/...md`. |

Sem argumento: imprimir esta tabela com exemplos.

## Quando usar

- Antes de tocar uma lente: "quem consome lens-04 hoje?" — `/brain-query consumers modeling/wave-2/lens-04-behavior.md`.
- Antes de aprovar um spec-review: "quais specs estao com stale cronico?" — `/brain-query chronic-drift 5`.
- Em revisao de branch: "quais ADRs do trunk foram invalidados?" — `/brain-query invalidations`.
- Diagnostico rapido: "quais artefatos sao orfaos no grafo?" — `/brain-query orphans`.
- Validacao de cobertura: "qual task cobre invariante INV-12?" — `/brain-query tested-by sdd/specs/slice-checkout.md#invariant-inv-12`.
- Validacao de cobertura reverso: "quais invariantes esta task cobre?" — `/brain-query covers task-042`.

## Pre-requisitos

- `metadata.yaml` existe e tem `project_slug`.
- `{slug}-brain/_graph/index.yaml` existe (gerado por `/brain-map rebuild` em algum momento).
- Snapshot deve estar fresco — se `last_verified_at` do snapshot e mais antigo que `last_modified` de qualquer artefato, recomendar `/brain-map check` antes de confiar no resultado.

## Instrucoes

1. Resolver `project_slug` e `active_track` lendo `metadata.yaml`.
2. Verificar existencia de `{slug}-brain/_graph/index.yaml`. Se ausente: instruir o usuario a rodar `/brain-map rebuild` primeiro e abortar a query.
3. Carregar `index.yaml` (uma unica leitura). Capturar `generator_run_id` e `generated_at` para citar no relatorio.
4. **Heuristica de freshness:** comparar `generated_at` do snapshot com `last_modified` do mais novo .md dentro de `{slug}-brain/` (excluindo `_graph/`). Se algum artefato e mais recente que o snapshot, anexar warning `snapshot_potentially_stale` no comeco do relatorio e sugerir `/brain-map check`. Continuar a query mesmo assim — operacao read-only nao bloqueia.
5. Validar `query-type` contra a tabela. Tipo invalido: imprimir tabela e abortar.
6. Validar params do `query-type` (path-ancora obrigatorio para `consumers`, `sources`, `invalidates`, `tested-by`, `covers`, `derived-from`; min-runs/min-episodes opcionais com default).
7. Resolver path-ancora se aplicavel via `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 2 (active_track + fallback esparso branch->trunk). Path nao existente nao bloqueia — apenas gera resultado vazio com nota.
8. Executar a leitura sobre `index.yaml`:
   - **`consumers <path>`:** `index.yaml#reverse_index[<path>]` -> lista de `{from, type, status, source_section}`.
   - **`sources <path>`:** `index.yaml#forward_index[<path>]` -> lista de `{to, type, status, target_section}`.
   - **`broken`:** `index.yaml#brokenness_index.broken[]` -> lista de edges com causa (`artifact_not_found` vs `section_not_found`).
   - **`stale [min-runs]`:** `index.yaml#brokenness_index.stale[]` -> filtrar por `metadata.stale_history.consecutive_stale_runs >= min-runs` (default 1). Ordenar desc por `consecutive_stale_runs`.
   - **`orphans`:** `index.yaml#orphan_artifacts[]`.
   - **`invalidates <adr-path>`:** `index.yaml#edges_by_type.invalidates` -> filtrar `to == <adr-path>` -> lista de `from` (revision-ADRs).
   - **`invalidations`:** `index.yaml#edges_by_type.invalidates` -> lista completa com `from`, `to`, `metadata.branch_slug`, `discovery_kind`.
   - **`tested-by <path>`:** `index.yaml#edges_by_type.tested_by` -> filtrar `to == <path>` -> lista de tasks/specs em `from`.
   - **`covers <task-id>`:** `index.yaml#edges_by_type.covers` -> filtrar `from` apontando task com id matching -> lista de invariantes/SLOs/cenarios em `to`.
   - **`shadowed`:** `index.yaml#canonical_divergences_index.shadowed_in_branch[]`.
   - **`by-type <edge-type>`:** `index.yaml#edges_by_type[<edge-type>]` integral. Validar que `<edge-type>` pertence ao catalogo em `schemas/_graph/edge-schema.md` — type fora do catalogo: erro com sugestao do mais proximo.
   - **`chronic-drift [min-episodes]`:** varrer `edges.yaml` (necessario aqui, nao apenas `index.yaml`) coletando edges com `metadata.stale_history.total_stale_episodes >= min-episodes` ou `consecutive_stale_runs >= min-episodes`. Ordenar desc.
   - **`derived-from <path>`:** `index.yaml#edges_by_type.derived_from` -> filtrar `to == <path>` -> lista de artefatos derivados.
   - **`node <node-id>` (v0.11.0+):** `index.yaml#node_index[<node-id>]` -> retornar `current_path`, `previous_paths[]`, `track`, `branch_slug`, `last_seen_run_id`. Quando o input e path-ancora (formato com `/`), resolver para node_id consultando `node_index` reverso (varredura linear sobre valores).
   - **`renames` (v0.11.0+):** `index.yaml#node_renames[]` -> lista de `{node_id, from_path, to_path, detected_at_run_id}`. Mostra apenas renomeacoes do ultimo run; runs anteriores ficam em `_graph/history/`.
9. Renderizar resultado em formato compacto:
   - Cabecalho com `query`, `params`, `snapshot_run_id`, `generated_at`, `freshness_warning` (se aplicavel).
   - Tabela ou lista enumerada conforme tipo da query.
   - Cada item declara `path`, `type`, `status`, `metadata.track` quando aplicavel, e `consecutive_stale_runs`/`total_stale_episodes` para queries de stale/chronic-drift.
   - Rodape com totais e proximos passos sugeridos (ex.: para `chronic-drift`, sugerir `/spec-review` ou `/wave-review` onde aplicavel; para `broken`, sugerir `/brain-map rebuild` apos correcao manual).
10. Nunca gravar. Nunca tocar artefatos do Brain. Resposta vai apenas para o usuario.

## Notas

- **Read-only.** Nenhuma operacao de `/brain-query` muta arquivos. E modo seguro de exploracao do grafo.
- **`index.yaml` e fonte unica.** Nao reabrir lentes/specs/tasks individuais para obter informacao que ja esta no snapshot — esse e exatamente o anti-padrao que o grafo materializado eliminou.
- **Excecao para `chronic-drift`:** essa query precisa varrer `edges.yaml` para acessar `metadata.stale_history` por edge (nao agregado em `index.yaml`). Ainda assim e leitura unica, sem abrir artefatos do Brain.
- **Caching trivial:** dentro de uma sessao, snapshots sao imutaveis ate `/brain-map rebuild` rodar. Resultado de `/brain-query` permanece valido ate o snapshot mudar.
- **Cite sempre `generator_run_id`.** Auditoria depende de saber qual snapshot respondeu a query.
- **Schemas-fonte:** `schemas/_graph/edge-schema.md` (catalogo de EdgeType), `schemas/_graph/graph-snapshot-schema.md` (estrutura de `index.yaml`). Protocolo de active_track: `_core/ACTIVE_TRACK_RESOLUTION.md`. Protocolo de ancora: `_core/ANCHOR_RESOLUTION_PROTOCOL.md`.
- **Quando o usuario pede algo fora do catalogo:** se a pergunta nao mapeia para um query-type da tabela, sugerir o mais proximo e explicar o que ele retorna. Nao inventar query-type novo sem atualizar este SKILL.md.

## Exemplos de uso

```
/brain-query consumers modeling/wave-2/lens-04-behavior.md
/brain-query stale 3
/brain-query invalidations
/brain-query tested-by sdd/specs/slice-checkout.md#invariant-inv-12
/brain-query covers task-042
/brain-query chronic-drift 5
/brain-query orphans
/brain-query by-type adr_ref
```
