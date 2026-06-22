---
description: "Regenera o mapa textual do Brain (AGENTS.md; substrato real, CLAUDE.md e symlink) e o snapshot do grafo materializado (_graph/edges.yaml + index.yaml). Modos: rebuild (default), check (dry-run), reverse-link-only (back-fill de consumers[]), auto-fix (v1.5.0+ — corrige automaticamente quebras detectaveis com diff antes/depois e human-gate). v1.9.0+: rebuild invoca project-structure-curator no passo final para manter {repo-root}/AGENTS.md vivo (com CLAUDE.md symlink) (estrutura + apontamentos core/ + versoes plugin/briefing)."
argument-hint: "[rebuild|check|reverse-link-only|auto-fix]"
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
- `rebuild`: varre Brain inteiro, regenera AGENTS.md (com CLAUDE.md symlink), edges.yaml, index.yaml. Move snapshot anterior para `_graph/history/` (mantem ate 10 historicos).
- `check`: dry-run. Computa o que seria o snapshot novo, **nao grava**, reporta diff vs ultimo snapshot. Usar antes de wave-review/spec-review para garantir snapshot atualizado sem mutacao.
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
   - Com argumento: validar que o valor e um dos modos suportados (`rebuild`, `check`, `reverse-link-only`, `auto-fix`); caso contrario, listar opcoes e pedir esclarecimento.
5. Acionar agente `brain-map` passando `mode: <rebuild|check|reverse-link-only|auto-fix>`.
6. O agente:
   - Resolve `active_track`.
   - **Modo `rebuild`:**
     - Carrega snapshot anterior (se existe) para preservar `created_at` por edge e calcular diff.
     - Glob de todos os .md em `{brain}/` exceto `_graph/` e `operational/logs/`.
     - Para cada artefato: parsear frontmatter (`sources`, `consumers`, `anchor_refs`, `manual_edges`); extrair edges candidatos; computar `id` por hash determinista; classificar `status` (`valid`/`stale`/`broken`) conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 4.
     - De-duplicar (mesmo `id` = mesmo edge); preservar `created_at` do snapshot anterior; atualizar `last_verified_at`.
     - Computar `bidirectional_pair` para edges com reverso natural.
     - Materializar `_graph/edges.yaml` + `_graph/index.yaml`.
     - Mover snapshot anterior para `_graph/history/edges-{run_id}.yaml`.
     - Regenerar `{slug}-brain/AGENTS.md` (mapa textual; substrato real, CLAUDE.md e symlink) com a secao "Status do Grafo" apontando para o novo snapshot.
     - **Computa transicoes de status (v0.7.0+):** edges cujo `id` existia no snapshot anterior recebem classificacao de transicao (`valid -> stale`, `valid -> broken`, `stale -> broken`, `stale -> valid`, `broken -> valid`, `broken -> stale`). Materializa em `index.yaml#stale_transitions[]`, `broken_transitions[]`, `resolved_transitions[]` (delta — nao acumula entre runs). Conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 14.
     - **Detecta sub-status `stale_by_phase2_reprocessing` (v1.1.0+):** para cada edge classificado `stale`, verificar 4 condicoes (Secao 4.1 de `_core/ANCHOR_RESOLUTION_PROTOCOL.md`): `to` esta nas 14 lentes elegiveis a Phase 2; `to` tem secao `phase_2_delta`; `last_modified(phase_2_delta)` > `last_modified(from)`; `last_modified(phase_1_block)` <= `last_modified(from)`. Se todas valem: gravar `stale_reason: phase2_reprocessing` no edge e contabilizar separadamente em `index.yaml#stale_by_phase2_reprocessing_transitions[]`.
     - Reportar resumo: artefatos varridos, edges totais, edges novos, edges removidos, edges quebrados (`broken`), edges defasados (`stale`), artefatos orfaos detectados, divergencias canonicas (se branch), **transicoes de status desde ultimo run** (drift novo, drift resolvido, escalacoes).
     - **Popula `canonical_description` no node_index (v1.9.0+, Step 4.6 do agent):** cada entry do node_index recebe descricao enxuta de uma linha extraida via cascata canonica (frontmatter `description:` → `discriminator:` → primeiro H1 → `core_artifact_id` traduzido → fallback canonico por path). Consumido pelo curator no passo final.
     - **Invoca `project-structure-curator` (v1.9.0+, Step 15.5 do agent):** apos `{brain}/AGENTS.md` (substrato real; CLAUDE.md e symlink) regenerado, curator e invocado em modo `default` para atualizar `{repo-root}/AGENTS.md` (com CLAUDE.md symlink): linha `**Plugin:** vX.Y.Z` sincronizada com `metadata.yaml#plugin_version`, linha `**Briefing atual:** vX.Y.Z` sincronizada com `briefing.md#version`, secao "Estrutura do Projeto" refletindo Brain + App + core/ apontado, secao "Pasta `core/` — Apontamentos Vivos" com artefatos apontados pelo briefing. Curator opera **read-from-snapshot-only** (consome apenas `index.yaml` + `{slug}-brain/AGENTS.md` + `{repo-root}/AGENTS.md` — token-efficient). Trunk-only (modo branch nao invoca curator).
   - **Modo `check`:**
     - Roda exatamente o mesmo pipeline do `rebuild`, mas grava nada.
     - Reporta diff completo: o que seria adicionado, removido, alterado de status. Se diff vazio, declara snapshot atual como fresh.
     - **Lista transicoes que seriam materializadas (v0.7.0+)** sem grava-las.
     - **Lista transicoes para `stale_by_phase2_reprocessing` (v1.1.0+)** separadamente das transicoes `stale` regulares — severidade `medium`, sugere `/spec-review` nas fatias afetadas mas nao bloqueia.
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

- `rebuild` e idempotente: re-rodar em estado inalterado produz arquivos byte-identicos (modulo `generated_at` e `generator_run_id`). Diferenca entre runs = sinal de mudanca real.
- `check` e o modo recomendado em CI ou hooks pre-commit — verifica drift sem mutar disco.
- `reverse-link-only` evita custo de varredura completa quando se sabe que so houve adicao incremental.
- `auto-fix` (v1.5.0+) opera apenas no frontmatter dos artefatos-alvo — nunca toca conteudo body, nunca cria artefatos novos, nunca resolve divergencias canonicas em modo `reopen` (essas exigem revisao humana via `/wave-review` ou `/spec-review`). Sempre executa `check` interno antes — recusa operar sobre snapshot defasado. Apos `auto-fix`, rodar `/brain-map rebuild` para consolidar snapshot com correcoes aplicadas.
- Edges manuais (`manual_edges:` no frontmatter) sobrevivem rebuilds — sao re-extraidos a cada run.
- Em `active_track.type=branch`, o snapshot continua sendo unico (nao replicado por branch). Edges descobertos em artefatos sob `branches/{slug}/` carregam `metadata.track=branch` + `metadata.branch_slug`. Edges de branch sombreiam edges de trunk com mesmo `(from, to, type)` no `index.yaml#canonical_divergences_index`.
- Apos qualquer execucao bem-sucedida: o usuario pode consultar `_graph/index.yaml#reverse_index` para queries do tipo "quem consome X?" sem reabrir todos os artefatos.
- Schemas-fonte: `schemas/_graph/edge-schema.md`, `schemas/_graph/graph-snapshot-schema.md`, `schemas/project/brain-map-schema.md`. Protocolo de ancora: `_core/ANCHOR_RESOLUTION_PROTOCOL.md`. Protocolo de active_track: `_core/ACTIVE_TRACK_RESOLUTION.md`.
