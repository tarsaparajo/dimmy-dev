---
description: "Exporta o grafo materializado do Brain para formato visualizavel (Graphviz DOT ou Mermaid). Le {slug}-brain/_graph/edges.yaml + index.yaml, aplica filtros opcionais (subgrafo por fase, por edge-type, por track, por node_id raiz com profundidade), e produz arquivo .dot ou .mmd em {slug}-brain/_graph/exports/. Read-only — nao muta o grafo, apenas projeta."
argument-hint: "<format> [filters]  | format: dot | mermaid  | filters: --phase=<phase> --edge-type=<type> --track=<trunk|branch> --root=<node-id> --depth=<N> --status=<valid|stale|broken> --output=<path>"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Glob, Grep, Bash]
---

# /brain-graph-export — Exporta Grafo do Brain para DOT ou Mermaid

## Contexto

O grafo materializado em `_graph/edges.yaml` + `index.yaml` e queryavel programaticamente via `/brain-query`, mas para entendimento humano e auditoria visual costuma ser util projeta-lo em formato grafico. Esta skill traduz o snapshot em **Graphviz DOT** (para renderizacao via `dot -Tsvg`) ou **Mermaid** (para embedar em markdown ou visualizar em editores que suportam Mermaid nativamente).

**Read-only** sobre o Brain — nao toca artefatos nem regenera snapshot. Escreve apenas em `{slug}-brain/_graph/exports/<filename>` (pasta criada se ausente, fora do escopo gerenciado pelo `brain-map`).

Filtros sao essenciais: o grafo completo de um projeto realista tem centenas de nodes e milhares de edges — visualizar tudo e ilegivel. Subgrafos por fase, por edge-type, ou por node-raiz com profundidade limitada tornam a visualizacao util.

## Argumentos

Sintaxe: `/brain-graph-export <format> [filters]`

**Formatos suportados:**
- `dot`: Graphviz DOT (extensao `.dot`). Renderizar com `dot -Tsvg arquivo.dot -o arquivo.svg`.
- `mermaid`: Mermaid `flowchart TD` (extensao `.mmd`). Renderizar via mermaid-cli ou colar em editor markdown que suporta.

**Filtros (todos opcionais — combinaveis com AND):**

| Filtro              | Valores                                      | Efeito                                                                                            |
|---------------------|----------------------------------------------|---------------------------------------------------------------------------------------------------|
| `--phase=<phase>`   | `briefing`, `modeling`, `gates`, `sdd`, `specs`, `evolution`, `roadmap`, `operational`, `reviews`, `core` (v1.8.0+) | So inclui edges cujo `from` OU `to` esta na fase indicada. Phase `core` filtra nodes do namespace `core:` (artefatos sob `{repo-root}/core/`). |
| `--edge-type=<t>`   | qualquer tipo do catalogo `edge-schema.md` (incluindo `empirical_anchor` v1.8.0+) | So inclui edges com `type` indicado. Aceitar multiplos via virgula: `--edge-type=adr_ref,covers`. Para visualizar vinculos Brain x core/: `--edge-type=empirical_anchor`. |
| `--track=<t>`       | `trunk`, `branch`                            | So inclui edges com `metadata.track` indicado. Em `branch`, opcional combinar com `--branch=<slug>`. |
| `--branch=<slug>`   | slug de branch                               | So inclui edges com `metadata.branch_slug` igual. Implica `--track=branch`.                       |
| `--root=<node-id>`  | node_id (formato `phase:id`) ou path-ancora  | Centra o grafo em um node especifico, traçando vizinhanca ate `--depth`.                          |
| `--depth=<N>`       | inteiro (default 2 quando `--root` presente) | Profundidade da BFS a partir do `--root`. So aplicavel com `--root`.                              |
| `--status=<s>`      | `valid`, `stale`, `broken`                   | So inclui edges com `status` indicado. Multiplos via virgula. Default: todos.                     |
| `--output=<path>`   | path relativo a `{slug}-brain/_graph/exports/` ou absoluto | Caminho do arquivo de saida. Default: `<phase-or-all>-<format-ext>-{run_id}.<ext>`.    |
| `--include-orphans` | (sem valor)                                  | Inclui artefatos orfaos (sem edges) como nodes isolados. Default: omitidos.                       |

Sem argumento: imprimir esta tabela com exemplos.

## Quando usar

- Auditoria visual do grafo apos `/brain-map rebuild` (ex.: ver dependencias entre lentes da Onda 2).
- Documentar uma branch: `--track=branch --branch=<slug>` projeta apenas o subgrafo da branch.
- Investigar drift cronico: `--status=stale,broken` mostra os pontos quebrados.
- Centrar em um artefato: `--root=modeling:lens-04-domain --depth=2` mostra vizinhanca imediata.
- Anexar imagem em PR ou wiki: `mermaid` embeda direto em markdown.

## Pre-requisitos

- `metadata.yaml` com `project_slug`.
- `{slug}-brain/_graph/edges.yaml` e `{slug}-brain/_graph/index.yaml` existem (caso contrario, instruir `/brain-map rebuild` primeiro).
- Para renderizar DOT: usuario tem `graphviz` instalado (`dot --version`). Skill nao roda renderizacao — apenas gera o `.dot`.
- Para renderizar Mermaid: usuario tem `mermaid-cli` (`mmdc`) ou editor que suporta. Skill apenas gera o `.mmd`.

## Instrucoes

1. Resolver `project_slug` e `active_track` em `metadata.yaml`.
2. **Fonte (v1.34.0):** verificar `{slug}-brain/_graph/brain.db`. Se existe -> consultar via SQL. Fallback: `edges.yaml`+`index.yaml`. Ausentes ambos: instruir `/brain-map rebuild` e abortar.
3. Validar `<format>`: deve ser `dot` ou `mermaid`. Outro: imprimir tabela e abortar.
4. Parsear filtros. Validar valores conforme tabela acima — filtro invalido (ex.: `--phase=foo`) aborta com erro indicando opcoes validas.
5. Ler `meta` do `.db` (ou header do `edges.yaml`): cachear `generator_run_id` e `generated_at`.
6. **Aplicar filtros como `WHERE`/CTE no `.db`** (v1.34.0 — os filtros viram uma unica query; fallback: filtragem sequencial sobre `edges.yaml`):
   1. **`--phase`**: `WHERE from_path LIKE 'phase/%' OR to_path LIKE 'phase/%'`.
   2. **`--edge-type`**: `WHERE type IN (...)`.
   3. **`--track` / `--branch`**: `WHERE track=? / branch_slug=?`.
   4. **`--status`**: `WHERE status IN (...)`.
   5. **`--root` + `--depth`**: **CTE recursivo** (BFS) a partir do node-raiz ate profundidade N — `WITH RECURSIVE reach(node, d) AS (SELECT ?,0 UNION SELECT e.to_path, r.d+1 FROM edges e JOIN reach r ON e.from_path=r.node WHERE r.d < ?) SELECT * FROM edges WHERE from_path IN (SELECT node FROM reach)`. Resolver raiz (path-ancora ou node_id via tabela `nodes`). Aplicado **apos** os filtros anteriores.
   6. **`--include-orphans`**: `SELECT artifact FROM v_orphans` -> adicionar como nodes isolados.
7. Construir grafo de saida:
   - **Nodes:** uniao de `from` e `to` dos edges filtrados. Cada node usa `node_id` como label primario quando resolvivel (via `index.yaml#node_index`); cai para path-ancora quando node_id null. **v1.8.0+:** nodes do namespace `core:` (artefatos sob `{repo-root}/core/`) tem path-anchor relativo ao `{repo-root}` (formato `core/{tema}/...md`), distinto dos paths do Brain. Label canonico = `core_artifact_id` quando resolvivel.
   - **Edges:** mantém `type` como label da aresta. Estilo opcional: cor por `status` (verde valid, amarelo stale, vermelho broken; v1.8.0+: laranja para edges `empirical_anchor` com `metadata.drift_severity >= medium`); estilo de linha por `discovery_kind` (solido frontmatter/anchor_refs, tracejado manual/inline_link, ponto-traco revision_adr).
   - **Subgrafos:** agrupar nodes por fase (`briefing`, `modeling`, `gates`, ...) usando `subgraph cluster_<phase>` (DOT) ou `subgraph <phase>` (Mermaid). **v1.8.0+:** cluster `cluster_core` agrupa nodes do namespace `core:` quando presentes — visualmente distinto do Brain (recomendacao: borda dupla ou cor `#f5f5dc` para evidenciar que vive fora do Brain).
8. Gerar saida no formato indicado:
   - **DOT:** `digraph BrainGraph { rankdir=LR; node [shape=box]; subgraph cluster_briefing { ... }; "node1" -> "node2" [label="domain_ref", color="green"]; ... }`. Header com `// generated_by: dimmy-dev /brain-graph-export, run_id: <run_id>, generated_at: <iso>, filters: <filters-aplicados>`.
   - **Mermaid:** `flowchart TD\n  subgraph briefing\n    n1[briefing:briefing]\n  end\n  ...\n  n1 -->|domain_ref| n2`. Header em comentario `%% ` com mesmo metadata.
9. Determinar path de saida:
   - Se `--output` fornecido: usar (relativo a `{slug}-brain/_graph/exports/` se nao for absoluto).
   - Default: `{slug}-brain/_graph/exports/{filter-summary}-{run_id-prefix}.{ext}` onde `filter-summary` codifica os filtros aplicados (ex.: `phase-modeling-status-valid`).
10. Garantir que `{slug}-brain/_graph/exports/` existe; criar se ausente.
11. Escrever arquivo via Write.
12. Reportar ao usuario:
    - Path do arquivo gerado.
    - `run_id` consultado (auditoria — visualizacao reflete grafo no momento daquele run).
    - Contagens: nodes incluidos, edges incluidos, edges descartados por filtro.
    - Comando sugerido para renderizar (ex.: `dot -Tsvg <path> -o <path>.svg` ou `mmdc -i <path> -o <path>.svg`).
    - Aviso se filtros produziram zero edges (export vazio).

## Notas

- **Nao muta o Brain.** Saida vai apenas para `{slug}-brain/_graph/exports/` — pasta separada de `_graph/edges.yaml`/`index.yaml` (gerenciados pelo `brain-map`). Pasta `exports/` pode ser limpa com seguranca; sera regerada a cada export.
- **Snapshot do momento.** Visualizacao reflete o `run_id` consultado. Para visualizacao atualizada, rodar `/brain-map rebuild` antes.
- **Combinar filtros.** Filtros sao AND. Ex.: `mermaid --phase=sdd --status=stale --track=trunk` mostra apenas edges stale do trunk envolvendo SDD.
- **Renderizacao externa.** Skill gera fonte; o usuario decide ferramenta (graphviz `dot`, mermaid-cli `mmdc`, editor markdown, etc.).
- **Subgrafos por fase.** Ajuda visual gigantesca em grafos grandes. Cada fase vira cluster — relacoes intra-fase ficam densas no cluster, inter-fase aparecem como arestas entre clusters.
- **Cor por status nao e configuravel.** Verde/amarelo/vermelho fixos para criar leitura imediata de saude.
- **`--root` mais `--depth=1`** gera ego-graph: util para entender quem o artefato consome e quem o consome.
- Schemas-fonte: `schemas/_graph/edge-schema.md` (catalogo), `schemas/_graph/graph-snapshot-schema.md` (estrutura de `index.yaml` consumida).

## Exemplos de uso

```
/brain-graph-export dot --phase=modeling
/brain-graph-export mermaid --status=stale,broken
/brain-graph-export dot --track=branch --branch=feat-checkout-pix
/brain-graph-export mermaid --root=modeling:lens-04-domain --depth=2
/brain-graph-export dot --edge-type=adr_ref,invalidates --output=adr-graph.dot
/brain-graph-export mermaid --phase=sdd --include-orphans
```
