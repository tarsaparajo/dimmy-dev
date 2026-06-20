---
description: "Auto-melhoria do plugin. Analisa o plugin, identifica oportunidades de melhoria, e aplica mudancas com documentacao, atualizacao de _core, e versionamento SemVer."
argument-hint: "[area especifica para melhorar ou vazio para analise geral]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
---

# /self-improve — Auto-Melhoria do Plugin

## Contexto

O usuario quer melhorar o plugin ou identificou uma oportunidade de melhoria.

## Instrucoes

1. Acionar o agente `self-improve`.
2. Interpretar o argumento:
   - **Area especifica:** Analisar e melhorar esta area (ex: agente, skill, schema).
   - **Sem argumento:** Analisar o plugin inteiro e sugerir melhorias.
3. O agente:
   - Analisa o estado atual do plugin.
   - Identifica oportunidades de melhoria (agentes, skills, schemas, templates).
   - Apresenta proposta com: o que mudar, por que, arquivos afetados, breaking changes, bump de versao.
   - **Avalia `materialized_impact`** (v1.3.0+) — se a mudanca afeta projetos materializados, dispara etapa 2.5 do agente para gerar arquivo `migrations/v{from}-to-v{to}.md` antes de prosseguir.
4. Apos aprovacao do usuario:
   - Aplica mudancas.
   - Atualiza `_core/` (PLAYBOOK e outros arquivos fundamentais).
   - Atualiza CHANGELOG.md com SemVer.
   - Atualiza README.md se necessario.
   - **Se `materialized_impact.affects_materialized_projects: true`**: avisa explicitamente que projetos materializados precisarao rodar `/migrate-project` para conformar com novos schemas/layouts; cita o arquivo de migracao gerado.
5. Valida coerencia apos mudancas (incluindo schema da migracao gerada via `schemas/plugin/migration-impact-schema.md`).
