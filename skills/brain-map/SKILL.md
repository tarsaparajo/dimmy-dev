---
description: "Regenera o mapa textual do Brain (AGENTS.md; substrato real, CLAUDE.md e symlink) e o snapshot do grafo materializado (_graph/edges.yaml + index.yaml). Modos: rebuild (default), check (dry-run), reverse-link-only (back-fill de consumers[]), auto-fix (v1.5.0+ — corrige automaticamente quebras detectaveis com diff antes/depois e human-gate). v1.9.0+: rebuild invoca project-structure-curator no passo final para manter {repo-root}/AGENTS.md vivo (com CLAUDE.md symlink) (estrutura + apontamentos core/ + versoes plugin/briefing)."
argument-hint: "[rebuild|check|reverse-link-only|auto-fix] [--status-only <task-path>]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /brain-map — Mapa do Brain + Grafo Materializado

## Contexto

O usuario quer atualizar o estado consultavel do Brain. Sao dois artefatos que andam juntos:

1. **Mapa textual:** `{slug}-brain/AGENTS.md` (substrato real; CLAUDE.md e symlink) — arvore completa do Brain com descricao de uma linha por artefato. Lido por humanos e por agentes que precisam de visao panoramica.
2. **Grafo materializado:** `{slug}-brain/_graph/edges.yaml` (snapshot principal) + `{slug}-brain/_graph/index.yaml` (indices auxiliares forward/reverse/broken/orphan/canonical). Eliminam navegacao artefato-por-artefato em runtime — `wave-reviewer`, `spec-reviewer`, `gap-radar`, `impl-executor` leem o snapshot uma unica vez para responder perguntas estruturais ("quem consome lens-04?", "ancoras quebradas?", "artefatos orfaos?", "qual o sombreamento branch x trunk?").

Esta skill aciona o agente `brain-map` no modo apropriado.

## Argumentos

- Sem argumento: `rebuild` (default).
- `rebuild`: **(v1.38.0 — nucleo deterministico)** aciona o agente `brain-map`, que roda `hooks/brain_rebuild.py rebuild`, revisa o report JSON no human-gate, comita via `--apply` (`brain.db` + edges.yaml + index.yaml + AGENTS.md com CLAUDE.md symlink), e aplica o residuo (back-fill de consumers[], autofix P19) + invoca `project-structure-curator`. Historico vive na tabela `snapshots` do `.db` (v1.34.0 — `_graph/history/` aposentado).
- `check`: dry-run. Roda `hooks/brain_rebuild.py check` (mesmo pipeline, **nao grava**), reporta diff vs snapshot em disco. Usar antes de wave-review/spec-review. **(v1.85.0)** O "nao grava" passou a valer tambem para o caminho de upgrade de schema: ate a v1.84.0, quando o `.db` estava numa versao anterior, o `check` **apagava o banco real** antes de montar o temporario — e descartava o temporario. Agora ele anuncia `schema_version_upgrade_pending` e nao toca em nada.
- `rebuild --apply --allow-schema-downgrade` **(v1.85.0)**: escape para o caso em que o snapshot em disco foi gerado por um plugin **mais novo**. Sem a flag, a escrita **aborta** (exit 1) — reescrever o snapshot na versao corrente perderia os campos que a versao posterior materializa. O modo dry continua avisando e seguindo.
- `rebuild --status-only <task-path>`: **(v1.38.0)** fast-path para done-flip trivial (`pending->done`) — 1 invocacao, sem gate. Recusa se qualquer outro arquivo mudou.
- `reverse-link-only`: nao regenera AGENTS.md (substrato real; CLAUDE.md e symlink) nem snapshot inteiro. Apenas faz back-fill de `consumers[]` no frontmatter dos artefatos-alvo dos edges descobertos desde o ultimo run. Mais barato — usar apos um agente escrever artefato com novos `sources[]` ou `anchor_refs[]` apontando para alvos.
- `auto-fix` (v1.5.0+): le snapshot corrente, detecta categorias de quebra **automaticamente corrigiveis**, propoe diff antes/depois por correcao com **human-gate por correcao** (aprovar/rejeitar/editar) e aplica as aprovadas. Pre-requisito: snapshot fresh (executa `check` interno antes; se diff != 0, sugere `rebuild` e aborta). Categorias suportadas: (1) `broken_anchor_with_renamed_target` — quando `from` referencia path que nao existe mas existe path semanticamente similar (Levenshtein <= 3 ou prefix-match em `git log --diff-filter=R`); (2) `missing_back_link` — quando edge tem `to` valido com frontmatter editavel mas `consumers[]` nao lista a `from`; (3) `frontmatter_inconsistency` — `sources[]` declarado em uma direcao mas `consumers[]` correspondente ausente do destino, ou vice-versa; (4) `bidirectional_pair_drift` — par bidirecional com apenas um lado materializado. Cada correcao recebe `evidence{}` com explicacao da deteccao. NAO suporta: criacao de artefatos novos, alteracao de conteudo semantico fora do frontmatter, fix de divergencias canonicas (revisao humana sempre).

### Sintaxe de flags suplementares (v1.1.0+)

Aplicaveis a `rebuild`, `check`, e `reverse-link-only`:

- `--target <path-ancora>`: escopo do back-fill ou diff a um artefato especifico (path relativo ao Brain root). Aplicavel principalmente a `reverse-link-only` para back-fillar so o destino tocado. Pode ser repetido (`--target a.md --target b.md`) para multiplos paths em uma execucao. Sem `--target`: opera sobre todo delta descoberto desde ultimo run.
- `--track <trunk|branch:<slug>>`: forca resolucao de track explicita, sobrescrevendo `metadata.yaml#active_track` apenas para esta execucao. Util quando o hook PostToolUse passa `--track` derivado do estado da sessao (Finding G8/v1.1.0+) para garantir consistencia em execucoes paralelas. Sem `--track`: agente le `active_track` do `metadata.yaml`.
- Compatibilidade: ordem livre. Exemplos canonicos:
  ```
  /brain-map reverse-link-only --target sdd/deliveries/checkout/slice-spec.md
  /brain-map reverse-link-only --target reviews/qa/2026-04-28T14-32-09Z.md --track trunk
  /brain-map check --track branch:mobile-app
  ```

## Quando usar

- Apos modelar uma onda completa (atualizar AGENTS.md, com CLAUDE.md symlink, + sincronizar grafo com novas lentes).
- Apos gerar `delivery-cut` ou `slice-spec` (novos `anchor_refs[]` precisam virar edges; `consumers[]` reverso das lentes ancoradas precisa ser back-filled).
- Apos commit de varios artefatos (consolidar grafo).
- Antes de `/wave-review` ou `/spec-review` (rodar `check` para confirmar que snapshot esta fresh).
- Periodicamente em projetos grandes (manter `_graph/history/` util para auditoria).
- Apos rebuild detectar `broken` edges ou `frontmatter_inconsistency_index` nao-vazio: rodar `auto-fix` para resolver categorias mecanicas com human-gate por correcao (v1.5.0+).

## Pre-requisitos

- `metadata.yaml` existe e tem `project_slug` definido.
- `active_track` em `metadata.yaml` (se ausente: brain-map auto-migra para `{ type: trunk }` — comportamento documentado em `_core/ACTIVE_TRACK_RESOLUTION.md`).
- Brain tem ao menos um artefato modelado (caso contrario, snapshot sera vazio mas valido).

## Instrucoes

1. Resolver contexto do projeto lendo `metadata.yaml`.
2. Capturar `project_slug` e `active_track` (auto-migrar se ausente, conforme `_core/ACTIVE_TRACK_RESOLUTION.md`).
3. Reportar a track ativa para o usuario antes de prosseguir.
4. Determinar o modo:
   - Sem argumento: `rebuild`.
   - Com argumento: validar que o valor e um dos modos suportados (`rebuild`, `check`, `reverse-link-only`, `auto-fix`, ou `rebuild --status-only <task-path>`); caso contrario, listar opcoes e pedir esclarecimento.
5. Acionar agente `brain-map` passando `mode: <...>`.
6. O agente:
   - Resolve `active_track`.
   - **Modo `rebuild` (v1.38.0 — nucleo deterministico):**
     - Roda `python3 "${CLAUDE_PLUGIN_ROOT}/hooks/brain_rebuild.py" rebuild --self-check --root {repo-root}` (dry-report). O script faz TODO o grunt work deterministico: varredura incremental SHA-256, extracao de edges, node_id/rename/auto-migracao, id+status, UPSERT no `brain.db`, projecao enxuta de `edges.yaml`/`index.yaml` (schema 1.3), geracao do `AGENTS.md` (arvore sem historia), contadores derivados. Detalhes em `agents/transversal/brain-map.md#fluxo-de-operacao-modo-rebuild`.
     - Revisa o **report JSON** (totais, incremental, diff, `gate`). Exit `0` limpo (nada a fazer) / `2` gate.
     - **Human-gate** (exit 2): apresenta `new_broken`/`new_stale`/`node_renames`/`cohesive_set_autofix`/`inline_link_ambiguous`/`consumers_backfill`/`frontmatter_warnings`.
     - Comita: `python3 "${CLAUDE_PLUGIN_ROOT}/hooks/brain_rebuild.py" rebuild --apply --root {repo-root}` (grava `.db` + YAMLs + `AGENTS.md` + symlink + `sdd_progress`).
     - Aplica o residuo semantico (edits cirurgicos de `consumers[]` back-fill + autofix P19 aprovado — o AGENTE escreve, nao o script; "no reverse writes").
     - **Apos o agente `brain-map` RETORNAR, o ORQUESTRADOR invoca `project-structure-curator`** (trunk-only): atualiza `{repo-root}/AGENTS.md` (linha `**Plugin:** vX.Y.Z`, `**Briefing atual:** vX.Y.Z`, secoes Estrutura + core/). Read-from-snapshot-only. **(v1.88.0)** ate aqui a instrucao vivia como sub-passo do proprio `brain-map`, que e um subagente — e subagente nao aciona subagente: o passo **nunca rodou**, em nenhum projeto, e o mapa raiz que se declara automatico foi mantido a mao em sete operacoes consecutivas medidas. O detector `root_agents_md_stale` (v1.85.0) cobre a promessa enquanto ela depender do orquestrador. Ver `_core/AGENT_INVOCATION_BOUNDARY.md`.
   - **Modo `check`:** roda `python3 "${CLAUDE_PLUGIN_ROOT}/hooks/brain_rebuild.py" check --root {repo-root}` — mesmo pipeline, **nao grava**, imprime o mesmo report JSON. Exit `2` se ha drift; `0` se o grafo em disco ja reflete a realidade.
   - **Modo `rebuild --status-only <task-path>`:** roda `python3 "${CLAUDE_PLUGIN_ROOT}/hooks/brain_rebuild.py" rebuild --status-only <task-path> --apply --root {repo-root}`. Fast-path done-flip; recusa (`refused: true`, exit 2) se qualquer outro arquivo mudou.
   - **Modo `reverse-link-only`:**
     - Le snapshot atual.
     - Identifica edges descobertos desde o ultimo back-fill (delta).
     - Para cada edge novo cujo destino e artefato com frontmatter editavel: faz back-fill de `consumers[]` no destino apontando o artefato origem.
     - Nao regenera AGENTS.md (substrato real; CLAUDE.md e symlink) nem snapshot inteiro.
     - Reporta lista de artefatos cujos `consumers[]` foram tocados.
   - **Modo `auto-fix` (v1.5.0+):**
     - **Pre-flight:** roda `check` interno. Se diff != 0 vs ultimo snapshot, aborta com mensagem instruindo `/brain-map rebuild` antes (auto-fix opera sobre snapshot fresh).
     - Le `_graph/edges.yaml` + `_graph/index.yaml` correntes.
     - Detecta candidatos por categoria (escaneia `brokenness_index.broken[]` + `frontmatter_inconsistency_index[]` + `bidirectional_pair_index[]` parciais):
       1. **`broken_anchor_with_renamed_target`:** para cada edge `broken`, busca alvo plausivel via heuristica combinada — (a) `git log --diff-filter=R --name-status` no Brain (renames recentes que casam com `to.path`), (b) Levenshtein <= 3 entre basenames, (c) prefix-match em path com mesmo `EdgeType`. Se >= 1 candidato com confidence >= 0.8: propor.
       2. **`missing_back_link`:** edge valido com `to` editavel cujo frontmatter nao lista `from` em `consumers[]`. Propor adicao.
       3. **`frontmatter_inconsistency`:** `sources[]` em A apontando B sem `consumers[]` correspondente em B (ou vice-versa). Propor adicao do lado faltante.
       4. **`bidirectional_pair_drift`:** par bidirecional natural (ex.: `derived_from` <-> `derived_into`) com apenas um lado materializado. Propor o reverso.
     - Para cada candidato, gerar payload de correcao com:
       - `category`, `target_file`, `frontmatter_field`, `before` (estado atual do campo), `after` (estado proposto), `evidence` (heuristica que disparou + confidence).
     - **Human-gate por correcao:** apresentar ao usuario lista paginada (5 por vez) com diff antes/depois em formato unificado. Para cada item: aceitar (`y`), rejeitar (`n`), editar manualmente (`e`), ver evidencia detalhada (`v`). Comandos em lote: `aa` (accept all visible), `nn` (reject all visible), `q` (sair sem aplicar restantes).
     - **Aplicacao:** apos coleta de aprovacoes, aplicar correcoes aceitas em batch via `Edit` tool no frontmatter dos artefatos-alvo. NAO toca conteudo body. NAO regenera AGENTS.md (substrato real; CLAUDE.md e symlink) nem snapshot — instrui usuario a rodar `/brain-map rebuild` apos `auto-fix` para consolidar.
     - Reporta resumo: total propostas por categoria, total aceitas, total rejeitadas, total editadas, lista de artefatos tocados, sugestao explicita de proximo passo (`/brain-map rebuild`).
     - **Bloqueios:** se snapshot tem `divergences` canonicas em modo `reopen`, auto-fix NAO opera sobre essas — pula com mensagem "revisao humana via `/wave-review` ou `/spec-review` necessaria". Se artefato-alvo esta sob `branches/{slug}/` mas active_track e trunk (ou vice-versa), pula com explicacao de cross-track.
7. Apos execucao do agente: apresentar ao usuario o resumo (artefatos tocados, contagens, eventuais quebras), e — se houver `broken` edges — listar evidencias e sugerir acoes (corrigir ancora via `/brain-map auto-fix`, recriar destino, ou remover referencia obsoleta).

## Notas

- `rebuild` e idempotente: re-rodar em estado inalterado produz arquivos byte-identicos (modulo `generated_at` e `generator_run_id`). **Diferenca entre runs = sinal de mudanca real.**

  > **v1.97.0 — a frase acima passou a ser verdadeira.** Ate a v1.96.0 ela omitia um terceiro item que o motor sempre declarou (`generated_at` / `run_id` / **`last_verified_at`**), e extraia dele a conclusao oposta: `last_verified_at` recebia o mesmo instante em TODAS as arestas, entao o diff tinha uma linha por aresta a cada rodada. Medido: um rebuild que tocou **tres** artefatos produziu **15.386 linhas de diff**, das quais **12.908 eram esse carimbo** e **74 eram a mudanca real** — sinal de **0,48%**, e o fator de ruido **e** o numero de arestas (pior nos projetos grandes, onde revisar o diff mais importa). O campo saiu da projecao e vive no `.db`, pelo mesmo criterio ja escrito para `target_content_sha`: *insumo de comparacao entre rodadas, nao dado de consulta*.
- `check` e o modo recomendado em CI ou hooks pre-commit — verifica drift sem mutar disco.
- `reverse-link-only` evita custo de varredura completa quando se sabe que so houve adicao incremental.
- `auto-fix` (v1.5.0+) opera apenas no frontmatter dos artefatos-alvo — nunca toca conteudo body, nunca cria artefatos novos, nunca resolve divergencias canonicas em modo `reopen` (essas exigem revisao humana via `/wave-review` ou `/spec-review`). Sempre executa `check` interno antes — recusa operar sobre snapshot defasado. Apos `auto-fix`, rodar `/brain-map rebuild` para consolidar snapshot com correcoes aplicadas.
- Edges manuais (`manual_edges:` no frontmatter) sobrevivem rebuilds — sao re-extraidos a cada run.
- Em `active_track.type=branch`, o snapshot continua sendo unico (nao replicado por branch). Edges descobertos em artefatos sob `branches/{slug}/` carregam `metadata.track=branch` + `metadata.branch_slug`. Edges de branch sombreiam edges de trunk com mesmo `(from, to, type)` no `index.yaml#canonical_divergences_index` — **emitido de fato a partir de v1.71.0**: ate v1.70.0 a chave era declarada no schema, semeada no template e lida por dezenas de consumidores, mas nunca produzida, porque a track dos edges era carimbada pela sessao e nao derivada do caminho (sem tracks confiaveis, nao ha como computar sombreamento). A derivacao por caminho da v1.71.0 e o que a tornou computavel.
- Apos qualquer execucao bem-sucedida: o usuario pode consultar `_graph/index.yaml#reverse_index` para queries do tipo "quem consome X?" sem reabrir todos os artefatos.
- Schemas-fonte: `schemas/_graph/edge-schema.md`, `schemas/_graph/graph-snapshot-schema.md`, `schemas/project/brain-map-schema.md`. Protocolo de ancora: `_core/ANCHOR_RESOLUTION_PROTOCOL.md`. Protocolo de active_track: `_core/ACTIVE_TRACK_RESOLUTION.md`.
