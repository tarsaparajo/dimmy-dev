---
description: "Regenera AGENTS.md de subpasta do app (substrato real; CLAUDE.md e symlink). Aciona claude-md-generator. v1.22.0+: principios de qualidade resolvidos dinamicamente via DAG + apontamentos canonized + TDD/EDD. Suporta modos --check (read-only diff) e --refresh-canonized (apos /canonize)."
argument-hint: "[subpasta | --check [subpasta] | --refresh-canonized [subpasta]]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep]
---

# /claude-md — Regeneracao de AGENTS.md de App (CLAUDE.md symlink)

## Contexto

O usuario quer gerar, regenerar, auditar ou refresh canonized pointers do AGENTS.md (substrato real; CLAUDE.md e symlink) de uma subpasta do app.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Interpretar o argumento:
   - **Caminho da subpasta (sem flag):** Gerar/regenerar AGENTS.md (com CLAUDE.md symlink) desta subpasta com resolucao completa.
   - **Sem argumento:** Listar subpastas do app e perguntar qual regenerar, ou regenerar todas.
   - **`--check [subpasta]` (v1.22.0+):** Modo **read-only** — reporta diff entre AGENTS.md atual (substrato real; CLAUDE.md e symlink) e o que seria gerado com DAG corrente. Nao escreve em disco. Util para auditoria sem disruption.
   - **`--refresh-canonized [subpasta]` (v1.22.0+):** Reexecuta apenas passo 4.6 do agente (canonized pointers). Util apos `/canonize core/{tema}/` para materializar apontamento sem refazer toda a resolucao.
3. Acionar `claude-md-generator` com modo apropriado.

## Modos canonicos

### Modo padrao (regeneracao completa)

```bash
/claude-md frontend/web              # regenera AGENTS.md de uma subpasta (CLAUDE.md symlink)
/claude-md                           # regenera AGENTS.md de TODAS as subpastas (CLAUDE.md symlink)
```

Executa passos 0-7 do `claude-md-generator`:
- Resolucao dinamica de principios via DAG (passo 4.5, v1.22.0+).
- Resolucao de canonized pointers via grafo (passo 4.6, v1.22.0+).
- Resolucao de disciplinas TDD+EDD (passo 4.7, v1.22.0+).
- Materializa AGENTS.md (substrato real; CLAUDE.md e symlink) com frontmatter rastreavel (`claude_md_template_version`, `code_quality_catalog_version`, `dag_snapshot_run_id`, `resolved_principles`, `canonized_pointers`, `validation_disciplines`).

### Modo `--check` (v1.22.0+)

```bash
/claude-md --check frontend/web      # audita uma subpasta
/claude-md --check                   # audita TODAS as subpastas
```

Read-only. Reporta diff por subpasta:
- `template_outdated` — versao do template materializado < versao corrente.
- `catalog_outdated` — versao do catalogo de principios consultado < versao corrente.
- `principles_drift` — principios extras/faltantes vs resolucao corrente do DAG.
- `canonized_pointers_drift` — apontamentos canonizados extras/faltantes vs grafo corrente.
- `validation_drift` — `tdd_applicable`/`edd_applicable`/`tasks_with_evaluation_required` divergem.
- `dag_stale_at_generation` — `dag_snapshot_run_id` muito antigo (delta > 5 runs).

Output estruturado por subpasta + sugestao de acao (`regenerar` | `refresh-canonized` | `aceitar`).

### Modo `--refresh-canonized` (v1.22.0+)

```bash
/claude-md --refresh-canonized frontend/web   # atualiza apenas Secao 6.1
/claude-md --refresh-canonized                # todas as subpastas
```

Reexecuta apenas passo 4.6 do agente. Preserva resolved_principles e validation_disciplines do estado atual. Util quando:
- Acabou de rodar `/canonize core/{tema}/` e quer materializar apontamento em subpastas afetadas.
- Diff de `canonized_pointers_drift` reportado em `/claude-md --check` precisa ser resolvido sem refazer principios.

## Pre-condicoes

- Projeto inicializado (`/init` rodado).
- `{slug}-brain/_graph/` materializado (`/brain-map rebuild` ja rodou pelo menos uma vez).
- `metadata.yaml` com `active_track` resolvivel.
- Para `--refresh-canonized`: ja rodou pelo menos um `/canonize`.

## Pos-condicoes

- AGENTS.md materializado em `{slug}-app/<subpasta>/AGENTS.md` (com CLAUDE.md symlink -> AGENTS.md) com frontmatter rastreavel (modos padrao e `--refresh-canonized`).
- Relatorio estruturado de diff no terminal (modo `--check`, sem escrita em disco).

## Referencias

- Agente acionado: `agents/transversal/claude-md-generator.md`.
- Template materializavel: `templates/app/claude-md-global.md` + `templates/app/claude-md-specific.md`.
- Fonte canonica do template: `_core/APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md`.
- Catalogo de principios: `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md` (v1.22.0+).
- Schema validador: `schemas/plugin/code-quality-principles-catalog-schema.md`.

ARGUMENTS: $ARGUMENTS
