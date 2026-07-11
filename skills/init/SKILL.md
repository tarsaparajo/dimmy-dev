---
description: "Inicializa projeto novo. Cria estrutura de pastas {slug}-app e {slug}-brain, metadata.yaml com active_track + tracks.trunk + product_locales populados, AGENTS.md raiz (+ CLAUDE.md symlink), briefing vazio, pastas esparsas branches/ por fase prontas para evolving-router, e snapshot inicial do grafo."
argument-hint: "[nome do projeto]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /init — Inicializacao de Projeto

## Contexto

O usuario quer iniciar um novo projeto com a estrutura do Dimmy Dev. Esta skill aciona o agente `project-init` que cria toda a estrutura mais o lastro de track ativa em `metadata.yaml` (Princípio 11 — Active Track Gating) e o idioma do produto entregue ao usuario final em `product_locales` (v1.0.0+).

## Instrucoes

1. Acionar o agente `project-init`.
2. Coletar informacoes interativamente (delegado ao agente):
   - Nome do projeto.
   - Slug (derivado do nome, confirmado pelo usuario).
   - Descricao curta.
   - Autor (nome e email para commits Git).
   - Repositorio remoto (pode ser null).
   - **Idioma do produto entregue ao usuario final (v1.0.0+):** `primary` (codigo BCP-47, ex.: `pt-BR`, `en-US`), `supported[]` (locales adicionais alem do principal — vazio se monolocale; o principal e adicionado automaticamente), `expansion_strategy` (`i18n_via_branches` recomendado vs `i18n_in_trunk`). Adiamento e tolerado mas dispara aviso de bloqueio downstream do `briefing-radar` para Onda 0.
3. Materializar a estrutura via **render deterministico** (v1.40.0+ — delegado ao agente, que monta o payload JSON e invoca `hooks/render_init.py render --apply` + `check`; NENHUM arquivo de init e escrito a mao pelo LLM; contrato em `schemas/project/init-payload-schema.md`). Arquivos materializados:
   - `metadata.yaml`
   - `{slug}-app/`
   - `{slug}-brain/` com subpastas (briefing, modeling, gates, sdd, specs, reviews, evolution, roadmap, operational, _graph).
   - **Pistas paralelas esparsas (v0.12.4+):** dentro de cada fase com pista paralela criar `branches/.gitkeep` desde a init — `briefing/branches/`, `modeling/branches/`, `gates/branches/`, `reviews/branches/`, `sdd/branches/`, `specs/branches/`. As pastas nascem vazias e sao preenchidas dinamicamente quando o `evolving-router` cria branch ou quando o usuario roda `/track <slug>`. Antes de v0.12.4 essas pastas so nasciam ao criar a primeira branch, o que rompia a promessa do Princípio 11 entre `/init` e `/feature` inicial.
   - `{slug}-brain/AGENTS.md` (mapa inicial; CLAUDE.md symlink -> AGENTS.md).
   - `{slug}-brain/briefing/briefing.md` (vazio). (v1.7.0+ — `briefing-consolidated.md` descontinuado.)
   - `{slug}-brain/evolution/bug-log.md` (log vazio).
   - `{slug}-brain/_graph/` com `brain.db` (v1.34.0 — indice SQLite derivado, criado vazio via DDL de `schemas/_graph/sqlite-schema.md`; populado pelo `/brain-map rebuild`), as projecoes read-only `edges.yaml` + `index.yaml` (cabecalho minimo) e `history/.gitkeep` — contrato estavel para agentes graph-first mesmo antes do primeiro rebuild.
   - **`.gitignore` + `.gitattributes` do Brain (v1.3.1+ / v1.34.0):** copiar `templates/brain/.gitignore` e `templates/brain/.gitattributes` para o root do Brain. O `.gitignore` ignora o heartbeat + os sidecars WAL (`brain.db-wal`/`brain.db-shm`) e versiona `brain.db`/`edges.yaml`/`index.yaml`; o `.gitattributes` marca `brain.db` como `binary linguist-generated` (conflito de merge = `/brain-map rebuild`, nunca resolucao manual do binario).
   - **AGENTS.md raiz (v1.8.0+):** `{repo-root}/AGENTS.md` (substrato real; + CLAUDE.md symlink -> AGENTS.md) gerado a partir de `templates/project-root-claude-md.md` — declara a estrutura `{slug}-app/` + `{slug}-brain/` + `core/` e cita a doutrina canonica das duas fontes da verdade (Brain narrativo + core/ empirico).
   - **Pasta core/ (v1.8.0+):** `{repo-root}/core/` criada com `.gitkeep` + `README.md` a partir de `templates/core-folder-readme.md`. Nasce vazia — operador adiciona subpastas (`core/{tema}/`) conforme demanda via conversa com chat. Convencao detalhada em `_core/CORE_FOLDER_PROTOCOL.md`.
4. **Track ativa + progresso inicial (v0.12.0+, reforcado v0.12.4+; renderizado deterministicamente em v1.40.0+):** o `render_init.py` popula `metadata.yaml` a partir do template `templates/brain/metadata.yaml` (blocos `product_locales`/`applications` emitidos quando capturados ou removidos quando adiados), garantindo:
   - `active_track: { type: trunk, set_at: <agora>, set_by: project-init, prior_track: null }`.
   - `tracks.trunk: { current_phase: briefing, current_wave: null, waves_completed: [], dag_completed: [], gates_completed: { architecture: null, stack: null }, phase_2_completed: false, sdd_progress: { deliveries_spec: 0, deliveries_planned: 0, deliveries_implemented: 0 }, last_activity_at: <agora> }`.
   - `tracks.branches: {}` (esparso).

   Antes de v0.12.4, esses campos podiam nascer ausentes em projetos criados por fluxos manuais — o que disparava auto-migracao falso-positiva no primeiro `/status` ou `/track`. A partir de v0.12.4, o `/init` garante a populacao integral via template e os agentes leem o estado canonico imediatamente, sem warning espurio.
5. **Verificacao byte-stable do render (v1.40.0+):** o agente roda `render_init.py check` (exit 0 obrigatorio) e apaga o payload efemero `.dimmy-init-payload.json`.
6. **Snapshot inicial idempotente:** apos criar estrutura, o agente invoca `/brain-map check` (dry-run) para validar que `_graph/edges.yaml` e `_graph/index.yaml` foram inicializados com cabecalho conformante (sem mutacao). Em seguida, invoca `/brain-map rebuild` para popular o `_graph/brain.db` (v1.34.0 — a partir do frontmatter dos `.md`; cria-o via DDL se ainda ausente), projetar `edges.yaml`/`index.yaml` do `.db`, substituir o `run_id` literal `"init-{ISO}"` por valor concreto e popular indices vazios.
7. Confirmar estrutura criada (incluindo o modo de substrato resolvido: symlink | copy) e sugerir proximo passo: `/ingest` para comecar a descrever o produto.

## Cuidados

- **Idempotente.** Se a estrutura ja existe parcialmente, o agente complementa o que falta — nao sobrescreve.
- **Deterministico (v1.40.0+).** Os arquivos de init saem de `hooks/render_init.py` (templates + payload) — byte-identicos independente do modelo LLM. Escrever a mao arquivo coberto pelo manifest do render e anti-padrao operacional.
- **Slug kebab-case.** Validar que slug e `^[a-z][a-z0-9-]*$` e nao colide com pasta existente fora do projeto.
- **Repos podem ser null.** Operacoes Git locais funcionam mesmo sem remoto configurado; remoto pode ser preenchido depois via Edit em `metadata.yaml#repositories.{app|brain}`.
- **Princípio 11 ativo desde a init.** A track ativa ja e `trunk` quando a primeira escrita no Brain acontece — nao depende de `/track` rodar antes.
