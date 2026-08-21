---
description: "Consulta estruturada ao grafo materializado do Brain. Le apenas {slug}-brain/_graph/index.yaml e responde queries cirurgicas: 'quem consome lens-04?', 'quais specs estao stale ha mais de 3 runs?', 'quais ADRs invalidam ADR-007 do trunk?', 'quais artefatos estao orfaos?', 'qual task cobre invariante INV-12?'. Modo read-only — nunca muta o Brain."
argument-hint: "<query-type> [params]  | examples: consumers <path> | broken | stale [min-runs] | orphans | invalidates <adr-path> | tested-by <invariant-or-slo-path> | covers <task-id> | shadowed | by-type <edge-type>"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Grep, Glob, Bash]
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
| `shadowed`        | (nenhum)                                | Lista de artefatos cuja versao de branch sombreia a canonica do trunk (deriva de `canonical_divergences_index.shadowed_in_branch[]`). **v1.71.0+ — este query-type finalmente tem PRODUTOR:** de v0.7.0 ate v1.70.0 o `canonical_divergences_index` era chave documentada que o `index.yaml` nunca carregou, entao `shadowed` retornava sempre vazio (sem erro — apenas silencio, o pior modo de falha para uma consulta). Agora e emitido em toda run; numa run de trunk retorna vazio **por definicao** (`shadowed_in_branch: []` — nao ha branch a sombrear), o que a resposta deve dizer explicitamente em vez de exibir uma lista vazia crua. |
| `by-type`         | `<edge-type>`                           | Lista de edges com este `type` (deriva de `edges_by_type[<edge-type>]`).                        |
| `chronic-drift`   | `[min-episodes]` (default 5)            | Edges com `total_stale_episodes >= min-episodes` (drift cronico, v0.9.0+).                     |
| `derived-from`    | `<path-ancora>`                         | Cadeia de derivacao: artefatos cujo `derived_from` aponta path. Util para traçar lineage spec → task. |
| `node`            | `<node-id>` (`phase:id` ou `phase:id@{branch_slug}`) | Resolve `node_id` para path corrente + paths anteriores conhecidos (renomeacoes). Util para auditar movimentacao de arquivos. **v1.71.0+ — duas formas de endereco:** ver "Enderecamento por node_id" abaixo. |
| `renames`         | (nenhum)                                | Lista renomeacoes CONHECIDAS por node (deriva de `node_index[*].previous_paths[]` — FIFO de ate 5 paths antigos por node). **v1.154.0 — a rota anterior era FICTICIA nas duas formas:** este catalogo prometia `index.yaml#node_renames[]` (chave que o emissor NUNCA produziu) e o fallback SQL prometia `SELECT * FROM node_renames` (tabela que NUNCA existiu no DDL) — a query devolvia vazio para sempre, sem erro. O evento por-run vive apenas no report efemero do rebuild (`report.gate.node_renames`, exibido no ato); o rastro DURAVEL e `previous_paths[]`/`node_previous_paths`. |
| `finding-closed-by` | `[<path-do-relatorio>]` opcional | v1.159.0 — **a pergunta que ninguem fazia**: "o que fechou este achado?". Lista edges `finding_closed_by` (produtor -> achado), opcionalmente filtrados pelo relatorio de origem. O EdgeType existia desde v1.98.0 prometendo tornar a pergunta respondivel "sem ler prosa" — e nao havia query-type, passo de skill nem check que a fizesse: o pior write-only medido pela auditoria (8 de 29 tipos, 28%). Deriva de `edges_by_type[finding_closed_by]`. |
| `cohesive`        | `<nome-base>`                           | v1.2.0+ (P19). Retorna o conjunto coeso de fragmentos: arquivo-indice + todas as partes (paths + discriminadores), em ordem de leitura recomendada. Deriva de `index.yaml#cohesive_sets`. Capacidades que precisam ler substrato fragmentado usam isto como ponto de entrada — leitura parcial e detectada como `partial_substrate_read` pelos revisores. |
| `siblings`        | `<path-fragmento>`                      | v1.2.0+ (P19). Dado um path de parte (cohesive_fragment), retorna parent + must_read_together_with[]. Atalho quando a capacidade ja tem o path do fragmento mas precisa do conjunto coeso completo. |
| `core-artifacts`  | `[--topic <canonical_topic>]` opcional  | v1.8.0+. Lista todos os nodes `core:` indexados (artefatos sob `{repo-root}/core/`). Filtro opcional por `canonical_topic` (ex.: `--topic partner-discovery`). Retorna: `core_artifact_id`, `current_path`, `core_kind`, `canonical_topic`, `pointed_from_briefing`, `incoming_anchors_count`, `last_updated_at`, `briefing_version_at_last_update`, **`track`/`branch_slug`** (v1.69.0+) e **`pointed_from_anchors[]`** (v1.71.0+). **Fonte real:** deriva de `index.yaml#node_index` filtrado pelo namespace `core:` **so a partir de v1.71.0** — ate v1.70.0 esses extras existiam apenas nas tabelas `node_core_meta`/`node_pointed_from_anchors` do `.db`, e a projecao YAML carregava so o nucleo comum a todo node. Quem consultar via `.db` (o caminho preferencial) sempre teve os campos; quem cair no fallback `index.yaml` de um snapshot **pre-1.6** os vera ausentes — nesse caso, dizer "campo nao materializado neste snapshot; rode `/brain-map rebuild`" em vez de reportar vazio. Para o roster **completo** (canonizados **+ pre-canonical**) use `core_index[]`, nao o `node_index` (que so indexa o canonizado). |
| `core-drift`      | `[--severity <s>]` opcional             | v1.8.0+. Lista entries de `core_drift_index[]` (edges `empirical_anchor` com drift detectado entre a versao de briefing de referencia e `core_artifact.briefing_version_at_last_update`). Filtro opcional por severidade (`info`/`medium`/`high`/`critical`). Retorna: `edge_id`, `from` (Brain), `from_section`, `to` (core/), `to_node_id`, **`track`/`branch_slug`** (v1.69.0+ — derivados POR-ANCHOR), `briefing_version_current`, `core_artifact_briefing_version_at_last_update`, **`drift_magnitude`**, `drift_severity`, `suggested_action`. Deriva de `index.yaml#core_drift_index[]` / view `v_core_drift`. **v1.71.0+ — nomes corrigidos:** este catalogo prometia `drift_magnitude_version` + `drift_magnitude_days`; o campo real e **`drift_magnitude`** (um so, textual, version-based) e **nao existe eixo de dias** — a view o exclui e wall-clock e overlay de leitura (doutrina v1.64.0). Consultar os nomes antigos devolvia vazio. |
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
- `{slug}-brain/_graph/brain.db` existe (gerado por `/brain-map rebuild` — v1.34.0). Fallback: `{slug}-brain/_graph/index.yaml` (projecao) se o `.db` ainda nao existe.
- Snapshot deve estar fresco — se algum artefato e mais novo que o snapshot, recomendar `/brain-map check` antes de confiar no resultado.

## Instrucoes

1. Resolver `project_slug` e `active_track` lendo `metadata.yaml`.
2. **Fonte de consulta (v1.34.0):** verificar `{slug}-brain/_graph/brain.db`. Se existe -> consultar via SQL (`sqlite3` CLI ou Python stdlib). Se ausente -> **fallback** para `{slug}-brain/_graph/index.yaml` (projecao). Se AMBOS ausentes: instruir `/brain-map rebuild` e abortar.
3. Ler `meta` do `.db` (ou header do `index.yaml`): capturar `generator_run_id` e `generated_at` para citar no relatorio.
4. **Heuristica de freshness:** comparar `generated_at` do snapshot com `last_modified` do mais novo .md dentro de `{slug}-brain/` (excluindo `_graph/`). Se algum artefato e mais recente, anexar warning `snapshot_potentially_stale` e sugerir `/brain-map check`. Continuar (read-only nao bloqueia).
5. Validar `query-type` contra a tabela. Tipo invalido: imprimir tabela e abortar.
6. Validar params do `query-type` (path-ancora obrigatorio para `consumers`, `sources`, `invalidates`, `tested-by`, `covers`, `derived-from`; min-runs/min-episodes opcionais com default).
7. Resolver path-ancora se aplicavel via `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 2 (active_track + fallback esparso branch->trunk). Path nao existente nao bloqueia — resultado vazio com nota.
8. Executar a query. **Via `.db` (v1.34.0): cada query-type = 1 `SELECT`.** (Fallback via `index.yaml`: os mesmos indices projetados, entre parenteses.)
   - **`consumers <path>`:** `SELECT "from", type, status, source_section FROM v_reverse_index WHERE artifact=?` (fallback: `index.yaml#reverse_index[<path>]`).
   - **`sources <path>`:** `SELECT "to", type, status, target_section FROM v_forward_index WHERE artifact=?` (fallback: `forward_index[<path>]`).
   - **`broken`:** `SELECT * FROM v_brokenness WHERE status='broken'` (fallback: `brokenness_index.broken[]`).
   - **`stale [min-runs]`:** `SELECT e.*, h.consecutive_stale_runs FROM edges e JOIN edge_stale_history h ON h.edge_id=e.id WHERE e.status='stale' AND h.consecutive_stale_runs>=? ORDER BY h.consecutive_stale_runs DESC` (fallback: `brokenness_index.stale[]`).
   - **`orphans`:** `SELECT artifact FROM v_orphans` (fallback: `orphan_artifacts[]`).
   - **`invalidates <adr-path>`:** `SELECT from_path FROM edges WHERE type='invalidates' AND to_path=?` (fallback: `edges_by_type.invalidates` filtrado).
   - **`invalidations`:** `SELECT from_path, to_path, branch_slug, discovery_kind FROM edges WHERE type='invalidates'`.
   - **`tested-by <path>`:** `SELECT from_path FROM edges WHERE type='tested_by' AND to_path=?`.
   - **`covers <task-id>`:** `SELECT to_path FROM edges WHERE type='covers' AND from_node_id LIKE ?` (task id).
   - **`shadowed`:** ler `index.yaml#canonical_divergences_index.shadowed_in_branch[]` — **emitido desde v1.71.0**, sempre presente. Nao ha tabela `canonical_divergences` no `.db`: o indice e **derivado no emit**, contrastando as linhas de `edges` de cada pista (ver `schemas/_graph/sqlite-schema.md#contrato-de-projecao`). Quem consulta por SQL reproduz o contraste com um `GROUP BY` sobre `edges.track`/`edges.branch_slug`. Se o snapshot for **pre-1.6** (sem a chave), reportar "indice nao materializado neste snapshot — rode `/brain-map rebuild`", **nunca** "nenhuma divergencia".
   - **`by-type <edge-type>`:** `SELECT * FROM edges WHERE type=?`. Validar `<edge-type>` contra o catalogo (`schemas/_graph/edge-schema.md`).
   - **`chronic-drift [min-episodes]`:** `SELECT e.id, e.from_path, e.to_path, h.total_stale_episodes, h.consecutive_stale_runs FROM edges e JOIN edge_stale_history h ON h.edge_id=e.id WHERE h.total_stale_episodes>=? OR h.consecutive_stale_runs>=? ORDER BY h.total_stale_episodes DESC`. **(v1.34.0: agora trivial no `.db` — antes exigia varrer edges.yaml inteiro.)**
   - **`derived-from <path>`:** `SELECT from_path FROM edges WHERE type='derived_from' AND to_path=?`.
   - **`finding-closed-by [path]` (v1.159.0):** `SELECT from_path, to_path, metadata_json FROM edges WHERE type='finding_closed_by'` (+ `AND to_path LIKE ?` quando filtrado). A resposta tipada de "o que fechou isto?".
   - **`node <node-id>` (v0.11.0+; enderecamento de branch v1.71.0+):** `SELECT * FROM nodes WHERE node_id=?` (+ `node_previous_paths`). Input path-ancora -> `SELECT node_id FROM nodes WHERE current_path=?`. Para a resolucao da forma **bare** vs **qualificada por `@{branch_slug}`**, seguir "Enderecamento por node_id" abaixo — vale para `node` e para qualquer query que receba node_id como parametro.
   - **`renames` (v0.11.0+; rota corrigida v1.154.0):** `SELECT n.node_id, n.current_path, p.path AS previous_path FROM nodes n JOIN node_previous_paths p ON p.node_id = n.node_id ORDER BY n.node_id, p.position`. **Nao existe tabela `node_renames`** — a forma anterior desta linha a consultava e devolvia vazio para sempre. O rastro por-run nao e persistido; o que o `.db` guarda e o FIFO `node_previous_paths` (ate 5 por node), e e isso que a query lista.
9. Renderizar resultado em formato compacto:
   - Cabecalho com `query`, `params`, `snapshot_run_id`, `generated_at`, `freshness_warning` (se aplicavel).
   - Tabela ou lista enumerada conforme tipo da query.
   - Cada item declara `path`, `type`, `status`, `metadata.track` quando aplicavel, e `consecutive_stale_runs`/`total_stale_episodes` para queries de stale/chronic-drift.
   - Rodape com totais e proximos passos sugeridos (ex.: para `chronic-drift`, sugerir `/spec-review` ou `/wave-review` onde aplicavel; para `broken`, sugerir `/brain-map rebuild` apos correcao manual).
10. Nunca gravar. Nunca tocar artefatos do Brain. Resposta vai apenas para o usuario.

## Enderecamento por node_id — forma bare vs `@{branch_slug}` (v1.71.0+)

A partir do schema de grafo `1.6`, um artefato de **branch** tem node_id sufixado com o `branch_slug` canonico (sem o prefixo cronologico `NNN-` da pasta):

```
trunk   modeling:lens-01-domain
branch  modeling:lens-01-domain@checkout
```

Antes disso os dois gemeos disputavam a mesma chave e o trunk sobrescrevia a branch em silencio — o artefato de branch simplesmente **nao aparecia** no `node_index`, e os edges dele carregavam `from_node_id`/`to_node_id` `None`. Consultar um artefato de branch por node_id era impossivel; agora e possivel, e o preco e que a skill precisa desambiguar.

**Regra de resolucao de um node_id recebido como parametro:**

1. **Forma qualificada** (`phase:id@slug`): resolucao exata. Nao ha ambiguidade — se nao existe, e nao-encontrado (nao tentar cair para o trunk silenciosamente).
2. **Forma bare** (`phase:id`, sem `@`): **resolve o trunk primeiro.** Se existe um node de trunk com essa chave exata, e ele a resposta — e a resposta menciona, como nota, quantos gemeos de branch existem (`phase:id@*`) e quais sao seus slugs, para o operador saber que ha outras pistas.
3. **Forma bare sem node de trunk, com exatamente UM gemeo de branch:** resolver esse gemeo **com nota explicita** ("`phase:id` nao existe no trunk; resolvido para `phase:id@checkout` (branch `checkout`)"). Silencio aqui reintroduziria, do lado da leitura, a mesma confusao que o sufixo veio corrigir.
4. **Forma bare sem node de trunk, com DOIS OU MAIS gemeos de branch:** **nao escolher.** Listar todos os candidatos qualificados e pedir ao operador que reenvie com o sufixo. Adivinhar entre branches irmas e anti-padrao — pistas paralelas sao decisao humana (Principio Inviolavel 11).

**Onde a forma bare continua sendo a certa:** `pointed_from_anchors[]`, `forward_index`, `reverse_index` e `cohesive_sets` sao **path-keyed**, nao node-keyed — nenhuma dessas consultas muda, e nelas o endereco continua sendo o path do artefato (`branches/{NNN}-{slug}/...` para a branch). O sufixo `@{slug}` so existe no espaco de node_id.

## Notas

- **Read-only.** Nenhuma operacao de `/brain-query` muta arquivos (nem o `.db`). E modo seguro de exploracao do grafo. As consultas SQL sao SELECT puro.
- **`brain.db` e a fonte (v1.34.0).** Cada query e 1 `SELECT`. Nao reabrir lentes/specs/tasks individuais — o grafo materializado eliminou esse anti-padrao. Fallback para `index.yaml` (projecao) quando o `.db` nao existe.
- **`chronic-drift` deixou de ser excecao (v1.34.0):** antes exigia varrer o `edges.yaml` inteiro para o `stale_history`; agora e um JOIN trivial no `.db` (tabela `edge_stale_history`).
- **Caching trivial:** dentro de uma sessao, o `.db` e imutavel ate `/brain-map rebuild` rodar. Resultado de `/brain-query` permanece valido ate o snapshot mudar.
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
