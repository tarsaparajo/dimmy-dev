---
description: "Migracao de projeto materializado entre versoes do plugin. Detecta cadeia pendente entre `metadata.yaml#plugin_version` e versao corrente, aplica migracoes em sequencia com human-gate em duas etapas, suporta dry-run e rollback."
argument-hint: "[--dry-run] [--from-version X.Y.Z] [--rollback v{X}-to-v{Y}]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /migrate-project — Migracao de Projeto Materializado

## Contexto

Quando o plugin Dimmy Dev e atualizado para uma versao mais nova, projetos materializados (com `{slug}-brain/` e `{slug}-app/` ja em uso) podem precisar **migrar** seus artefatos para conformar com mudancas em schemas, layout, contratos de frontmatter, formato do grafo materializado, etc. Esta skill executa a cadeia completa de migracoes pendentes, **uma de cada vez, com human-gate explicito em duas etapas para cada uma**.

A skill **nao auto-aplica** mudancas. Ela:
1. **Detecta** estado atual do projeto (`metadata.yaml#plugin_version`).
2. **Identifica** cadeia pendente lendo `migrations/README.md` do plugin.
3. **Apresenta** o plano completo (todas as migracoes, ordem, complexidade, riscos).
4. **Para cada migracao**, executa:
   - Detection Recipe (read-only) — confirma que projeto realmente precisa daquela migracao.
   - Apresenta steps, riscos, rollback procedure.
   - **Human-gate etapa 1**: usuario confirma plano da migracao.
   - **Human-gate etapa 2**: usuario confirma backup via git commit antes de mutar.
   - Aplica steps em ordem (idempotentes).
   - Verification (read-only) — confirma sucesso.
   - Atualiza `metadata.yaml#last_successful_migration` e `plugin_version`.
5. Continua para proxima migracao da cadeia ate concluir ou usuario abortar.

Toda mutacao e Edit cirurgico — preserva campos customizados que o usuario possa ter adicionado fora do schema canonico. Migracoes sao idempotentes: rodar duas vezes nao quebra nada.

## Argumentos

- **Sem argumento** (modo padrao): detecta cadeia pendente e aplica com human-gate em duas etapas para cada migracao.
- **`--dry-run`**: detecta cadeia, apresenta plano completo, **nao aplica nada**. Read-only. Util para preview antes de comprometer.
- **`--from-version X.Y.Z`**: ignora `metadata.yaml#plugin_version` e usa o argumento como ponto de partida da cadeia. Cenario raro — usar quando metadata esta corrompido ou usuario sabe que projeto e mais antigo do que metadata indica.
- **`--rollback v{X}-to-v{Y}`**: reverte uma migracao especifica ja aplicada. Le `migrations/v{X}-to-v{Y}.md#rollback_supported`. Se `false`, bloqueia. Se `true`, executa procedure de rollback documentada na propria migracao. Atualiza `metadata.yaml#plugin_version` e `last_successful_migration` para refletir a versao revertida.

## Instrucoes

### 1. Resolver contexto do projeto

Localizar `{slug}-brain/metadata.yaml` aplicando o protocolo de **Brain Root Resolution** (`_core/BRAIN_ROOT_RESOLUTION.md`):
1. Caminho rapido: procurar `*-brain/metadata.yaml` na pasta corrente.
2. Fallback: ancestor walk ate 6 niveis acima procurando `metadata.yaml#project_slug`.

Se nao encontrar, parar e informar:
> "Nao ha projeto Dimmy materializado nesta pasta. Esta skill so opera sobre projetos com `{slug}-brain/metadata.yaml`. Para inicializar, rode `/init`."

### 1.5. Casos especiais de layout legado (v1.3.2+, antes de carregar cadeia)

Antes de identificar cadeia versionada, varrer estados de **layout legado pre-0.4.0** que `evolving-router` no longer migra automaticamente. Cada caso tem detection recipe propria, plano de migracao explicito, e e oferecido ao usuario antes da cadeia versionada principal:

#### 1.5.1 — `legacy_gates_layout`

- **Detection:** existe pasta `{brain-root}/briefing/branches/{slug}/gate-adrs/` para qualquer `slug`.
- **Razao:** layout pre-0.4.0 colocava ADRs de gate dentro do briefing da branch. Layout canonico (0.4.0+) e `gates/branches/{slug}/{architecture|stack}/`.
- **Plano:**
  1. Para cada branch detectada com `gate-adrs/`:
     - Inferir tipo de cada ADR (architecture | stack) via leitura do frontmatter (`gate_type`) ou nome de arquivo (`adr-NNN-arch-*` -> architecture; `adr-NNN-stack-*` -> stack; ambiguos -> human-gate por arquivo).
     - Criar `gates/branches/{slug}/architecture/` e/ou `gates/branches/{slug}/stack/` conforme tipos detectados.
     - **Mover** ADRs preservando filename (Bash `git mv` para preservar git history).
     - Atualizar `branch-manifest.md#impact.gates_affected[].adr_refs` para apontar novos paths via Edit cirurgico.
     - Verificar com Read que arquivos chegaram nos novos paths e que `branch-manifest.md` referencia paths corretos.
     - Remover pasta `gate-adrs/` apenas apos verificacao OK.
- **Human-gate etapa 1:** apresentar plano completo com listagem de arquivos a mover e branches afetadas.
- **Human-gate etapa 2:** confirmar backup git commit (Step 1 padrao). Se uncommitted changes em `{slug}-brain/`, bloquear.
- **Idempotencia:** detection recipe reporta `already_migrated` quando nenhuma pasta `gate-adrs/` mais existe. Re-rodar e seguro.
- **Rollback:** revert do commit gerado via `git revert` ou `git checkout HEAD~1 -- {slug}-brain/`.

#### 1.5.2 — Outros casos especiais (extensao futura)

Casos especiais adicionais sao adicionados aqui quando descobertos por auditoria. Cada caso declara: detection recipe, plano de migracao, human-gate em duas etapas, idempotencia, rollback. Casos especiais **executam antes** da cadeia versionada — operador pode optar por aplicar so casos especiais e adiar cadeia versionada (warning sera emitido informando que cadeia versionada permanece pendente).

Apos cobrir 1.5, prosseguir para 2 (cadeia versionada).

### 2. Carregar versao atual e cadeia disponivel

#### 2.1 Versao atual do projeto

Ler `metadata.yaml#plugin_version`. Tres cenarios:
- **Campo presente e valido (`X.Y.Z`):** usar como `current_version`.
- **Campo ausente, vazio, ou apontando para versao pre-1.0.0:** o projeto foi inicializado antes do schema canonico congelar. Tratar como `current_version = "1.0.0"` (ponto de partida formal — ver `migrations/README.md` secao "Ponto de partida formal: v1.0.0") e avisar:
  > "Campo `plugin_version` ausente/pre-1.0.0 em metadata. Assumindo starting point v1.0.0 (canonico). Para forcar outro ponto de partida, use `--from-version X.Y.Z`."
- **Argumento `--from-version X.Y.Z` passado:** sobrescreve a leitura do metadata e e usado como `current_version`.

#### 2.2 Versao do plugin instalado

Ler **`plugin.json#version`** (fonte canonica de versao do plugin — sempre prioritaria). `_core/PLUGIN_BRIEFING.md` pode mencionar versao em texto narrativo, mas e secundario e nao deve ser usado como autoridade. Esta e a `target_version`.

Se `current_version == target_version`: informar
> "Projeto ja esta na versao corrente ({target_version}). Nada a migrar."
e parar.

#### 2.3 Cadeia de migracoes — resolvida pelos ARQUIVOS, conferida pelo indice (v1.120.0+)

**Fonte da cadeia: `glob` de `migrations/v*.md`.** O `migrations/README.md` e o
**contra-cheque**, nunca a fonte.

1. Listar `migrations/v{X}-to-v{Y}.md` por `glob` e derivar `from_version`/
   `to_version` do NOME do arquivo (o frontmatter confirma; divergencia entre
   nome e frontmatter e finding proprio).
2. Filtrar pela invariante **estritamente monotonica**:

   > `from_version >= current_version` **E** `from_version < target_version`

3. Ordenar por `from_version` ascendente. Esta e a `chain[]`.
4. **Contra-cheque obrigatorio** (`_core/EMPTY_EXTRACTION_INVARIANT.md`): contar
   as linhas da tabela do `README.md` na mesma faixa e comparar. Divergencia:
   - **arquivo sem linha no indice** -> reportar `migration_file_orphan` e
     **seguir com o arquivo** (a cadeia manda);
   - **linha no indice sem arquivo** -> reportar `migration_index_orphan` e
     **BLOQUEAR** (cadeia quebrada: falta o documento que descreve o que fazer).
5. **`chain[]` vazia com arquivos na faixa NAO e "nada a migrar"** — e "eu nao
   li". Nesse caso, parar e reportar a divergencia; nunca imprimir o texto de
   nada-a-migrar nem sugerir carimbar `plugin_version` a mao.

> **Por que a fonte mudou.** Ate a v1.119.0 este passo mandava *"ler
> `migrations/README.md` e filtrar"* — a cadeia resolvia por um **artefato
> derivavel mantido a mao**. Medido no proprio plugin: **136 arquivos, 126
> linhas de indice**, ultima entrada em `1.108 -> 1.109`. Um projeto em 1.109.0
> migrando para 1.119.0 recebia `chain[]` **vazia** e o texto de nada-a-migrar;
> o operador que seguisse a instrucao carimbaria a versao nova sobre artefatos
> nunca migrados, **incluindo dois bumps de schema do grafo**. O modo de falha e
> assimetrico por construcao: toda release que acrescenta um arquivo e esquece a
> linha abre uma janela em que qualquer projeto que atravesse aquela faixa e
> pulado em silencio — e o risco **cresce com a distancia** entre a versao do
> projeto e a do plugin, isto e, atinge com mais forca exatamente os projetos
> que ficaram mais tempo sem migrar.
>
> O detector ja existia desde a v1.25.0 (Categoria T do
> `/plugin-coherence-check`, `--migration-index-audit`). O que faltava era o
> **consumidor** usar a fonte confiavel.

Razao da invariante (correcao operacional v1.3.1+): o filtro anterior `to_version <= target_version` admitia falsos negativos quando uma migracao `from=A to=B` tinha `B > target_version` mas `A` ainda estava dentro da janela — perdia migracoes intermediarias necessarias. A nova forma usa apenas `from_version` como criterio de elegibilidade no intervalo semi-aberto `[current_version, target_version)`, garantindo que toda migracao registrada cuja origem cair na janela seja aplicada (e a cadeia naturalmente se encerra quando nenhuma `from` >= `target_version` resta).

Se `chain` esta vazia:
> "Nenhuma migracao registrada entre {current_version} e {target_version}. Pode ser uma cadeia 'pulavel' (versoes patch sem afetar projetos materializados) — atualize `metadata.yaml#plugin_version` manualmente para {target_version} se desejar registrar a transicao sem mutar artefatos."
e parar.

### 2.5 Working tree ANTES de apresentar a cadeia (v1.109.0+)

Rodar **`git status --porcelain -uall`** em `{repo-root}` **antes** de montar o plano da cadeia — nao no gate 2 de cada migracao, que acontece **depois** de o operador ja ter aprovado tudo no gate 0.

**Medido:** **553 arquivos nao commitados** (322 modificados + 231 novos) descobertos **ja dentro da execucao**. E o numero ingenuo estava errado: `git status --porcelain` **colapsa diretorio novo numa linha** — a contagem sem `-uall` devolvia **366**, subestimando em **34%**, e subestimando exatamente onde mais importa: a pasta inteira recem-criada.

Havendo mudancas nao commitadas, **bloquear antes de apresentar a cadeia**, com a contagem real e a lista dos diretorios novos.

### 3. Modo `--rollback`

Se argumento e `--rollback v{X}-to-v{Y}`:
1. Validar que `migrations/v{X}-to-v{Y}.md` existe. Se nao, bloquear.
2. Ler `rollback_supported` **nas duas grafias**, nesta ordem (v1.109.0+): (a) frontmatter YAML; (b) a linha em negrito do corpo (`**Rollback supported:** ...`). **Declarar qual foi encontrada.** Se **nenhuma** responder, **BLOQUEAR** — um campo de seguranca ausente nao e "sim". Medido: **36 dos 123** arquivos perderam o frontmatter, e o gate nao falhava ruidosamente: ele nao encontrava `rollback_supported: false` e **portanto nao bloqueava**. Falha ABERTA. Se `false`, bloquear:
   > "Migracao v{X}-to-v{Y} nao suporta rollback automatizado. Para reverter, restaure de backup git: `git checkout <commit-anterior> -- {slug}-brain/`."
3. Verificar que `metadata.yaml#last_successful_migration.to_version == {Y}`. Se diferente, avisar:
   > "AVISO: ultima migracao registrada e {ultima_to}, nao {Y}. Rollback de migracao nao-mais-recente pode deixar projeto em estado inconsistente. Prosseguir mesmo assim? (s/N)"
4. Apresentar Rollback Procedure documentada na migracao + human-gate em **duas etapas** (1: confirmar plano; 2: confirmar backup git antes de mutar).
5. Executar rollback steps em ordem reversa.
6. Atualizar `metadata.yaml#plugin_version: {X}` e `last_successful_migration` (apontar para migracao anterior na cadeia, ou `null` se {X} e versao inicial).
7. Adicionar entrada em `plugin_version_history[]`: `{ version: {X}, detected_at: <agora>, action: "rollback_from_{Y}" }`.
8. Confirmar ao usuario e parar (rollback opera uma migracao por vez — nao encadeia).

### 4. Modo padrao e `--dry-run`: apresentar plano

Apresentar bloco resumido da cadeia:

```
Cadeia de migracoes pendente:
  Versao atual:  {current_version}  (lida de metadata.yaml#plugin_version)
  Versao alvo:   {target_version}   (plugin instalado)

  {N} migracoes na cadeia:

  1. v{from_1} -> v{to_1}
     Triggers: {triggers}
     Complexidade: {estimated_complexity}  ({estimated_duration})
     Auto-aplicavel: {auto_applicable}
     Rollback: {rollback_supported}
     Doc: migrations/v{from_1}-to-v{to_1}.md

  2. v{from_2} -> v{to_2}
     ...

  ...

Modo: {default | dry-run}
```

Se `--dry-run`: parar aqui (nao aplicar nada).

Se modo padrao: **human-gate etapa 0** — confirmar plano completo:
> "Confirmar execucao da cadeia completa? (s/N)
> Cada migracao individual ainda tera seu proprio human-gate em duas etapas."

Se `N` ou vazio: parar.

### 5. Para cada migracao na cadeia, em ordem

Invocar agente `migrate-project` (definido em `agents/transversal/migrate-project.md`) para cada migracao individualmente. O agente executa:

1. **Carregar** `migrations/v{from}-to-v{to}.md` na integra.
2. **Detection Recipe** (read-only) — confirmar que projeto precisa desta migracao. Se reportar `already_migrated`, pular para proxima da cadeia avisando:
   > "Migracao v{from}-to-v{to} ja aplicada (detection reporta `already_migrated`). Pulando."
3. **Apresentar** steps, riscos, rollback procedure, prerequisites.
4. **Human-gate etapa 1** — usuario confirma plano da migracao especifica.
5. **Human-gate etapa 2** — usuario confirma backup via git commit (Step 1 da migracao). Se `git status` reporta uncommitted changes em `{slug}-brain/`, bloquear e instruir commit/stash antes.
6. **Executar** steps em ordem documentada na migracao. Cada step e idempotente — verifica estado antes de mutar.
7. **Verification** (read-only) — rodar checks documentados em `verifications:`. Se algum falhar:
   - Apresentar finding ao usuario.
   - Oferecer **rollback automatico** se `rollback_supported: true`.
   - Caso contrario, instruir restore manual via git.
   - Parar cadeia (nao prosseguir para proxima migracao).
8. **Atualizar metadata** — `plugin_version: {to}`, `last_successful_migration: {...}`, append em `plugin_version_history[]`.
9. Confirmar conclusao e seguir para proxima migracao da cadeia.

### 6. Apos cadeia completa

6.1. **Invocar `project-structure-curator` em modo `migration` (v1.9.0+, sub-passo final canonico).** Apos toda a cadeia de migracoes concluir, o agente `migrate-project` invoca o curator (Step 5.2 do agent `agents/transversal/migrate-project.md`) que:
- Atualiza linha `**Plugin:** dimmy-dev vX.Y.Z` no `{repo-root}/AGENTS.md` (curator escreve AGENTS.md per INV-2; CLAUDE.md symlink) (sincronizada com `metadata.yaml#plugin_version` final da cadeia)
- Atualiza linha `**Briefing atual:** vX.Y.Z` se briefing foi tocado durante alguma migracao
- Re-popula "Estrutura do Projeto" e "Pasta `core/` — Apontamentos Vivos" a partir do `index.yaml` (que ja foi atualizado pelo `/brain-map rebuild` triggered pela cadeia)

Razao: historicamente migracoes esqueciam de atualizar o `{repo-root}/AGENTS.md` (curator escreve AGENTS.md per INV-2; CLAUDE.md symlink). v1.9.0+ canoniza este passo como **mandatorio** no fluxo. **v1.120.0 — a fronteira do passo, declarada:** ele e do FLUXO ORQUESTRADO, nao do binario. Quem chama `hooks/brain_rebuild.py` diretamente (CI, script, sessao headless, ou o operador seguindo a linha de comando literal desta skill) **nao** executa o curator, e termina com o mapa raiz afirmando a versao anterior — que e o primeiro arquivo que qualquer agente le para se orientar. Dizer "automatizado" ali era uma promessa que o caminho mais comum nao cumpria. O detector `root_agents_md_stale` (v1.85.0) cobre o descumprimento e nomeia a cura; quando ele aparecer depois de um rebuild por binario, rode `/brain-map rebuild` na sessao (que aciona o curator) ou `/claude-md --refresh-canonized`.

6.2. Apresentar bloco final:

```
Cadeia de migracoes concluida.
  De {current_version} para {target_version}: {N} migracoes aplicadas.

Recomendacoes pos-migracao:
  - Rodar `/brain-map rebuild` para reconciliar grafo materializado com novos campos/schemas (e re-invocar curator para sincronizar {repo-root}/AGENTS.md, com CLAUDE.md symlink).
  - Rodar `/status` para verificar coerencia geral do projeto.
  - Se qualquer migracao introduziu novos campos opcionais (ex.: cohesive_set_calculated_id, canonical_description v1.9.0+), rebuild popula valores ausentes.

Backup completo da cadeia: <git log --oneline -{N+1}> em {repo-root}/ (single-repo v1.9.0+)
```

## Cuidados

- **Nao mutar nada antes do human-gate etapa 2 de cada migracao.** Detection Recipe e Verification sao read-only.
- **Edit cirurgico, nao reescrita.** Preservar campos customizados em `metadata.yaml` que o usuario possa ter adicionado fora do schema canonico.
- **Idempotencia**: cada step de cada migracao verifica estado antes de mutar. Re-rodar a skill em projeto ja migrado deve reportar `already_migrated` para todas as migracoes da cadeia e parar sem efeito.
- **Falha na cadeia para na primeira migracao com problema.** `last_successful_migration` registra ultimo estado bem-sucedido — usuario pode retomar rodando a skill novamente.
- **Rollback opera uma migracao por vez.** Nao encadeia rollbacks. Se usuario precisa reverter cadeia inteira, restaure via git checkout do commit anterior a primeira migracao.
- **Branches do Brain nao sao migradas separadamente.** Schema mudancas afetam trunk e branches igualmente — migracao opera sobre `{slug}-brain/` inteiro.
- **MCPs nao sao consultados nesta skill.** Nada externo. Tudo offline.

## Referencias

- Indice de migracoes: `migrations/README.md`
- Schema da migracao: `schemas/plugin/migration-impact-schema.md`
- Agente: `agents/transversal/migrate-project.md`
- Self-improve etapa 2.5 (geracao de migracao): `agents/transversal/self-improve.md`
- Brain Root Resolution: `_core/BRAIN_ROOT_RESOLUTION.md`
- Active Track Resolution: `_core/ACTIVE_TRACK_RESOLUTION.md`
- Schema metadata: `schemas/project/metadata-schema.md` (campos `last_successful_migration`, `plugin_version_history[]`)
