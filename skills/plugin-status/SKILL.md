---
description: "Versao e estado do plugin Dimmy Dev. Mostra versao atual, numero de agentes, skills, schemas, e estado geral do plugin."
argument-hint: ""
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Glob
  - Grep
---

# /plugin-status — Versao e Estado do Plugin

## Contexto

O usuario quer ver o estado atual do plugin Dimmy Dev.

## Instrucoes

1. Ler `.claude-plugin/plugin.json` para obter versao e metadata do plugin.
2. Contar componentes:
   - Agentes: varrer `agents/` e contar arquivos `.md`.
   - Skills: varrer `skills/` e contar diretorios com `SKILL.md`.
   - Schemas: varrer `schemas/` e contar arquivos `.md`.
   - Templates: varrer `templates/` e contar arquivos.
   - **Migracoes (v1.3.0+):** contar arquivos `migrations/v*.md`.
3. Ler CHANGELOG.md para ultimas mudancas.
4. **Detectar features canonicas v1.8.0+ e v1.9.0+ (v1.9.1+):**
   - **v1.8.0+ — pasta `core/`:** verificar existencia de `_core/CORE_FOLDER_PROTOCOL.md` + `schemas/core/core-artifact-schema.md` + `templates/core-folder-readme.md`.
   - **v1.9.0+ — single-repo + curator:** verificar existencia de `agents/transversal/project-structure-curator.md` + secao "Resolucao de Committer canonico" em `agents/transversal/git-ops.md` + campo `canonical_description` declarado em `schemas/_graph/graph-snapshot-schema.md`.
5. Apresentar resumo:
   ```
   Dimmy Dev Plugin v{versao}
   
   Componentes:
   - Agentes: {N} ({lista por fase})
   - Skills: {N} (slash commands)
   - Schemas: {N}
   - Templates: {N}
   - Migracoes: {N} (cadeia v1.0.0 -> v{atual})
   
   Features canonicas v1.8.0+ e v1.9.0+:
   - Pasta core/ (v1.8.0+): {presente | ausente}
   - Empirical anchor edges (v1.8.0+): {presente | ausente}
   - Single-repo canonico (v1.9.0+ — repositories.project): {presente | ausente}
   - Committer canonico vivo (v1.9.0+): {presente | ausente}
   - project-structure-curator (v1.9.0+): {presente | ausente}
   - canonical_description em node_index (v1.9.0+): {presente | ausente}
   
   Ultima atualizacao: {data}
   Ultimas mudancas:
   - {changelog entries}
   ```
