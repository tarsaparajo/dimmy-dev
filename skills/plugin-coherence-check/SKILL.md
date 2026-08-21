---
description: "Diff entre arquivos canonicos de _core/ e PLUGIN_BRIEFING.md + auditoria estrutural cruzada entre _core/, agentes, skills, schemas, templates e migrations/. Read-only — reporta dissonancias, nao altera arquivos. v1.25.0+ ganha modos: --version-marker-audit (drift entre plugin.json/VERSION/codex plugin.json/CLAUDE.md/PLAYBOOK/README/GUIDE/hero — bump-targets de _core/BUMP_PROTOCOL.md), --orphan-skills (detectar skills mortas sem consumidor), --migration-index-audit (drift README.md migrations vs arquivos fisicos), --materialized-claude-md (drift entre CLAUDE.md de projeto e Brain real). v1.31.0+ ganha --substrate-filename (findings substrate_filename_violation + substrate_filename_doc_drift — Principio do Output Unico AGENTS.md)."
argument-hint: "[--strict | --summary | --section <nome> | --structural | --full | --version-marker-audit | --orphan-skills | --orphan-findings | --orphan-enums | --orphan-fields | --migration-index-audit | --materialized-claude-md | --substrate-filename | --transversal-family-audit]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep]
---

<!-- finding-home: self — as categorias deste arquivo sao DEFINIDAS e EXECUTADAS
     pela propria skill (o auditor e a casa). A marca e reconhecida pelo
     check_promised_definitions (v1.159.0): mencao unica em arquivo marcado conta
     como lar completo, por exclusao DECLARADA — sem a marca, mencao unica em
     skill/agent nao satisfaz promessa nascida em schema. -->

# /plugin-coherence-check — Verificacao de Coerencia do Plugin

## Contexto

Por regra operacional do plugin (CLAUDE.md), toda alteracao em qualquer arquivo de `_core/` deve ser propagada para `_core/PLUGIN_BRIEFING.md` na mesma versao. Alem disso, o plugin opera schema-driven e spec-driven — agentes referenciam schemas existentes, skills invocam agentes existentes, templates seguem schemas. Esta skill detecta dois tipos de dissonancia:

1. **Documental** (modo padrao): conceitos, principios, fluxos ou contratos canonicos definidos em `_core/` mas ausentes (ou divergentes) no `PLUGIN_BRIEFING.md`.
2. **Estrutural** (modo `--structural`, NOVO em v1.3.0): referencias quebradas entre artefatos do plugin — agente referenciando schema inexistente, skill invocando agente inexistente, template orfao, schema sem consumidor, migracao sem entrada no indice, etc.

Read-only. Nao altera arquivos. Apenas reporta.

## Argumento

- `--strict`: falha (exit code != 0) quando ha qualquer lacuna ou divergencia.
- `--summary`: apenas contagem por arquivo de origem em `_core/`.
- `--section <nome>`: limita verificacao a uma secao especifica do `PLUGIN_BRIEFING.md`.
- `--structural`: roda apenas auditoria estrutural (referencias cruzadas), nao a documental.
- `--full`: roda ambas (documental + estrutural). Recomendado antes de release.
- `--version-marker-audit` (v1.25.0+): audita drift entre marcadores de versao em `plugin.json#version`, `.claude-plugin/marketplace.json#plugins[0].version` (v1.51.0+), `CLAUDE.md#Versao`, `_core/ARCHITECTURAL_PLAYBOOK.md#Plugin atual`, `README.md` linhas de contagem com label de versao, `GUIDE.md#Versao do plugin`. Finding novo `plugin_version_marker_drift` quando qualquer um diverge. Suporta `--auto-fix` (v1.26.0+ — nao implementado em v1.25.0).
- `--orphan-skills` (v1.25.0+): detecta skills publicas (`non_user_invocable: false`) sem consumidor em agentes, sem mencao em CLAUDE.md/PLAYBOOK, sem ser invocada por outras skills. Finding novo `orphan_skill_marker`. Exceto skills protocolares (`non_user_invocable: true` + `protocol_skill_role: internal_canonical_reference`) que sao consumo agente-side por construcao.
- `--schema-fixture-audit` (v1.107.0+): varre os campos `| null` dos `schemas/` que o motor le e confronta com os fixtures do self-test. Findings `schema_null_without_fixture` (bloqueia bump) e `schema_form_without_fixture` (high). Incluida em `--structural`/`--full`. Ver Categoria AF.
- `--migration-index-audit` (v1.25.0+): detecta drift entre `migrations/README.md` indice e arquivos fisicos. Findings `migration_file_orphan` (arquivo `v{X}-to-v{Y}.md` sem entry no README), `migration_index_orphan` (entry no README sem arquivo fisico) e — **v1.120.0+** — `migration_rollback_field_absent` (arquivo que nao responde ao gate de rollback em nenhuma das duas grafias). Estende Categoria G existente. **v1.120.0+: incluida em `--structural` e `--full`** — um detector que so roda quando alguem se lembra dele mede a memoria do operador, nao o disco.
- `--materialized-claude-md` (v1.25.0+): finding novo `materialized_claude_md_drift` — audita CLAUDE.md de projeto materializado (mantido pelo `project-structure-curator`) contra estado real do Brain (`metadata.yaml#plugin_version` vs linha "Plugin: dimmy-dev vX.Y.Z"; `briefing/briefing.md#frontmatter.version` vs linha "Briefing atual: vX.Y.Z (iteracao N)"; estrutura de pastas declarada vs real via Glob). Exige projeto materializado disponivel. **(v1.31.0+)** ganha tambem o guard `substrate_filename_violation` por location (ver Categoria V).
- `--substrate-filename` (v1.31.0+): findings `substrate_filename_violation` (write-hole de codigo/procedimento: CLAUDE.md arquivo regular onde se espera symlink, ou agente write-enabled com Write/Edit em path CLAUDE.md) + `substrate_filename_doc_drift` (residuo de prosa: doc/skill/schema que nomeia CLAUDE.md como output gerado sem qualificador "symlink"/"AGENTS.md real"). Enforcement do **Principio do Output Unico — AGENTS.md** (`_core/SUBSTRATE_FILENAME_PROTOCOL.md`). Ver Categoria V.
- `--transversal-family-audit` (v1.48.0+): findings `transversal_family_ordinal` (medium — ordinal/aridade da familia transversal em doc vivo: "triade", "Nth vertice", "N capacidades transversais") + `transversal_family_chain_drift` (high — cadeia `/harness -> ... -> /security` sem `/data-vision` E `/devops` E `/compliance` no meio). Enforcement da **doutrina anti-ordinal** (cadeia canonica ordenada nomeada, nunca ordinal). Incluida em `--structural`/`--full`. Ver Categoria W.
- `--invocation-boundary-audit` (v1.88.0+): findings `agent_declares_human_gate` (high), `agent_invokes_agent` (high), `agent_invokes_slash` (medium). Audita a fronteira do `_core/AGENT_INVOCATION_BOUNDARY.md` — instrucao que um subagente e estruturalmente incapaz de executar, declarada como passo do proprio fluxo. Referencia descritiva e permitida; o proibido e o imperativo. Incluida em `--structural`/`--full`. Ver Categoria AB.
- `--transversal-roster-audit` (v1.70.0+): findings `transversal_wiring_gap` (high; **critical** quando a superficie ausente e o SDD binding ou o enum de fidelidade) + `transversal_roster_drift` (high — matriz x realidade nos dois sentidos). **A causa-raiz da classe "capacidade transversal cabeada pela metade"**: a Categoria W audita a *frase* (cadeia nomeada), esta audita o *encanamento* (SDD binding, spec-review, rota de impl, enum de fidelidade, canal claude-md, gate de launch, enum de branch-manifest, finding do wave-reviewer). Incluida em `--structural`/`--full`. Ver Categoria AA.
- `--orphan-findings` (v1.65.0+; forma executavel `hooks/check_promised_definitions.py` no caminho de release, v1.146.0+): **o guard sistematico da classe "declarado-mas-nao-cabeado"** que o plugin consertava a mao a cada release. Cruza todo identificador de finding pelos 3 papeis (emitido↔definido↔prometido). Findings `finding_promised_not_defined` (high — promessa sem enforcement, arquetipo v1.50.0), `finding_defined_not_emitted` (medium — finding morto), `finding_emitted_not_defined` (medium — nao-documentado), `finding_severity_inconsistent` (high — severidade conflitante entre arquivos). Incluida em `--structural`/`--full`. Ver Categoria X.
- `--orphan-fields` (**v1.121.0+**): a **terceira aresta** do triangulo `--orphan-findings` / `--orphan-enums`. Cruza todo campo estruturado pelos quatro papeis (declarado / lido / escrito / backfilled). Findings `field_read_not_written` (`high` — o caso canonico: consumidor nomeado, produtor nenhum, detector reportando verde sobre conjunto vazio para sempre), `field_written_not_read` (`medium`), `field_declared_no_role` (`medium`) e o sub-finding `detector_on_empty_universe` (`medium`). Incluida em `--structural`/`--full`. Ver Categoria AG e `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md`.
- `--orphan-enums` (v1.65.0+): cruza valores de enum de status pelos papeis writer/reader. Findings `enum_reader_value_undefined` (high — reader gateia num valor fora do enum do schema, ex.: ADR `approved`) + `enum_value_no_writer` (medium — valor do enum que nenhum agente escreve, ex.: `abandoned`). Incluida em `--structural`/`--full`. Ver Categoria Y. A reconciliacao `archived_abandoned_desync` (Categoria Z) roda junto no `--structural`/`--full`.
- (vazio): relatorio documental completo, sem flag de falha.

## Instrucoes

1. Carregar todos os arquivos relevantes de `_core/`. **Quatro deles sao indices de conjuntos coesos fragmentados (P19) e devem ser carregados via consulta canonica ao grafo, nao por leitura direta do indice**:
   - `ARCHITECTURAL_PLAYBOOK.md` — fragmentado (cs-architectural-playbook, 15 secoes); usar `/brain-query cohesive ARCHITECTURAL_PLAYBOOK`.
   - `MODELING_FRAMEWORK.md` — **DEPRECATED em v1.13.0** (fragmentado cs-modeling-framework com 34 fragmentos, preservado para referencia historica). Fonte canonica passou a ser `_core/MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md` (62 arquivos) + `_core/DECISION_AXES_BY_LENS.md` (eixos consolidados). Para coherence-check de lentes, consultar Portal + DAG. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`.
   - `STRATEGIC_ARCHITECTURAL_CHOICES.md` — fragmentado (cs-strategic-architectural-choices, 15 fragmentos); usar `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES`.
   - `DECISION_AXES_BY_LENS.md` — monolitico, ler diretamente.
   - `MODELING_AND_STACK_PIPELINE.md` — monolitico, ler diretamente.
   - `SDD_PIPELINE.md` — monolitico, ler diretamente.
   - `APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md` — monolitico, ler diretamente.
   - `ACTIVE_TRACK_RESOLUTION.md` — monolitico, ler diretamente.
   - `ANCHOR_RESOLUTION_PROTOCOL.md` — monolitico, ler diretamente.
   - `COHESIVE_FRAGMENTATION_PROTOCOL.md` — monolitico, ler diretamente.
   - `BRAIN_ROOT_RESOLUTION.md` — monolitico, ler diretamente.
   - `STRATEGIC_MAPPING_PROTOCOL.md` (v1.17.0+) — monolitico, ler diretamente. Protocolo canonico de Strategic Mapping em `_strategic/{slug-mapping}/` sibling de `core/` (v1.20.0+) — camada paralela transversal, **fora** do contrato pre-canonical -> canonical de `core/`. 14+ secoes (proposito, relacao com `core/`, anatomia tripartite obrigatoria, heuristica de densidade canonica, 4 invariantes da abstracao, fluxo operacional, schemas/templates/agentes/skills associados, relacao com Empirical Canonical, principios operacionais, lazy materialization, quando NAO usar, versionamento, referencias).
2. Carregar `_core/PLUGIN_BRIEFING.md` via **`/brain-query cohesive PLUGIN_BRIEFING`** — fragmentado em v1.2.3 (cs-plugin-briefing, 5 partes). Leitura direta do indice retorna apenas o cabecalho operacional do conjunto coeso, nao o conteudo narrativo. Coherence-check sobre indice vazio gera falsos positivos massivos.
3. Para cada arquivo de origem, extrair:
   - Principios numerados (lista enumerada).
   - Tabelas (ondas, lentes, eixos, cascatas, severidades, thresholds).
   - Secoes nomeadas com contrato canonico (ex: "Active Track Resolution", "Override TTL").
   - Termos especificos versionados (`v0.X.0+`).
4. Para cada item extraido, procurar **referencia ou citacao equivalente** em `PLUGIN_BRIEFING.md`:
   - Ocorrencia textual (literal ou near-literal).
   - Mencao indireta com mesma semantica (validar manualmente, nao so grep).
5. Classificar achados:
   - **missing:** item canonico em `_core/` sem qualquer mencao em `PLUGIN_BRIEFING.md`.
   - **divergent:** item presente em ambos mas com conteudo conflitante (ex: principio renumerado, threshold diferente, nome de fase divergente).
   - **outdated_version_marker:** `PLUGIN_BRIEFING.md` cita versao `v0.X.0+` que nao bate com versao do arquivo `_core/` correspondente.
   - **orphan_in_briefing:** item em `PLUGIN_BRIEFING.md` que nao tem fonte em `_core/` (potencial referencia obsoleta apos remocao em `_core/`).
6. Estruturar relatorio:

```yaml
plugin_coherence_check:
  ran_at: "{ISO-8601}"
  plugin_version: "{semver}"
  core_files_scanned: integer
  briefing_path: "_core/PLUGIN_BRIEFING.md"
  findings:
    missing: []                       # array de { source_file, source_section, summary, suggested_briefing_section }
    divergent: []                     # array de { source_file, source_section, briefing_section, divergence_summary }
    outdated_version_marker: []       # array de { source_file, marker, briefing_marker, briefing_line }
    orphan_in_briefing: []            # array de { briefing_section, summary, potential_source_files }
  totals:
    missing: integer
    divergent: integer
    outdated_version_marker: integer
    orphan_in_briefing: integer
  overall_assessment: "coerente | dissonancia_menor | dissonancia_critica"
  recommended_actions: []
```

7. Saida humana resumida no terminal:
   - Cabecalho com totais.
   - Top 5 findings por categoria com path:section.
   - Comando sugerido (ex: "atualizar PLUGIN_BRIEFING.md secao X com conteudo de _core/ANCHOR_RESOLUTION_PROTOCOL.md secao Y").
8. Se `--strict` e ha findings != 0, retornar exit code 1.

## Heuristicas de comparacao

- **Numeracao de principios:** PLUGIN_BRIEFING deve listar todos os principios de CLAUDE.md (que espelham o playbook) com mesma numeracao. Renumeracao silenciosa = `divergent`.
- **Tabelas de cascata cross-onda** (em `agents/evolving/evolving-router.md` — v1.13.0+ a referencia legada `_core/MODELING_FRAMEWORK.md` foi deprecated; agora a relacao onda-lente vive no Portal via `_core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md` campo `wave`): extrair gatilhos e ondas alvo, comparar.
- **Versoes:** procurar `v0.\d+\.\d+\+` em ambos os lados, mapear por semantica.
- **Hard rules:** linhas com "DEVE", "NUNCA", "SEMPRE", "obrigatorio" em `_core/` sao alta prioridade — ausencia em PLUGIN_BRIEFING e `missing` severidade alta.

## Auditoria estrutural (`--structural` ou `--full`, v1.3.0+)

Verifica integridade de referencias cruzadas entre artefatos do plugin. Cada categoria varre um eixo de relacao canonica.

### A) Skills -> Agentes

1. Para cada `skills/*/SKILL.md`, extrair menções a agentes (padrao `agentes/transversal/<nome>.md`, `agentes/<categoria>/<nome>.md`, ou `agente <nome>` em texto livre).
2. Verificar que `agents/<categoria>/<nome>.md` existe.
3. Finding `skill_references_missing_agent`: skill aponta para agente inexistente.

### B) Agentes -> Schemas

1. Para cada `agents/**/*.md`, extrair menções a schemas (padrao `schemas/<categoria>/<nome>-schema.md`, `schemas/<...>/<nome>.md`).
2. Verificar que arquivo correspondente existe em `schemas/`.
3. Finding `agent_references_missing_schema`: agente aponta para schema inexistente.

### C) Agentes -> `_core/`

1. Para cada agente, extrair menções a `_core/<arquivo>.md`.
2. Verificar existencia.
3. Finding `agent_references_missing_core`: agente aponta para arquivo de `_core/` inexistente. Severidade alta — protocolos canonicos sao verdade fundamental.

### D) Templates orfaos

1. Listar `templates/**/*.md`.
2. Para cada template, grep por seu path/basename em `agents/`, `skills/`, `_core/` **e `schemas/`** — o **artifact-schema e o consumidor canonico de templates de `core/`** (cada `schemas/core/*-artifact-schema.md` lista os seus na linha `**Templates:**` da secao "Referencias cruzadas"; ex.: `architecture-vision-artifact-schema.md`). Omitir `schemas/` gera falso `template_orphan` massivo para todo template `core/`.
3. **Expandir a notacao de chaves antes de comparar.** Os schemas listam templates de forma compacta com brace-expansion: `templates/core/data-vision-{readme,domain,posture-decisions,boundary-map}.md` referencia os quatro arquivos. Um grep de basename literal (`data-vision-domain.md`) NAO casa — expandir `{a,b,c}` para os basenames reais antes de decidir orfandade.
4. Sem hits (apos incluir `schemas/` e expandir chaves) = `template_orphan`. Possivelmente template criado mas nunca consumido — ou artifact-schema sem a linha `**Templates:**` (padronizar adicionando-a, como nas familias `core/` mais novas).

### E) Schemas orfaos

1. Listar `schemas/**/*.md`.
2. Para cada schema, grep em `agents/`, `skills/`.
3. Sem hits = `schema_orphan`. Schema declarado mas sem consumidor.

### F) Agentes orfaos (sem skill que invoca)

1. Listar `agents/**/*.md`.
2. Para cada agente, grep em `skills/**/SKILL.md` e em outros agentes (cadeia de delegacao via `whenToUse`).
3. Sem hits = `agent_orphan`. Agente registrado mas inacessivel via skill.
4. Excecoes esperadas (sub-agentes invocados por orquestradores): `phase-2-orchestrator`, `qa-executor` (se invocado por `qa-orchestrator`), agentes de lente (invocados por `model` skill via wave-orchestration). Excluir conhecidas via lista canonica.

### G) Migracoes (v1.3.0+)

1. Listar `migrations/v*-to-v*.md`.
2. Verificar que cada migracao tem entrada na tabela em `migrations/README.md`.
3. Finding `migration_not_indexed`: arquivo de migracao sem entrada no indice. Severidade critica — `/migrate-project` nao detecta.
4. Verificar inverso: cada linha da tabela em `README.md` aponta para arquivo existente. Finding `index_references_missing_migration`.
5. Verificar que `total_migrations` no frontmatter de `README.md` bate com a contagem real de arquivos.

### H) `_core/` vs CLAUDE.md vs PLUGIN_BRIEFING.md (estrutural)

1. Lista canonica de arquivos `_core/` esperada pelo AGENTS.md/CLAUDE.md (secao "Referencia cruzada _core/ <-> Plugin"):
   - PLUGIN_BRIEFING.md, DECISION_AXES_BY_LENS.md, MODELING_AND_STACK_PIPELINE.md, SDD_PIPELINE.md, STRATEGIC_ARCHITECTURAL_CHOICES.md, APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md, ARCHITECTURAL_PLAYBOOK.md, COHESIVE_FRAGMENTATION_PROTOCOL.md, ACTIVE_TRACK_RESOLUTION.md, ANCHOR_RESOLUTION_PROTOCOL.md, BRAIN_ROOT_RESOLUTION.md, MODELING_PORTAL/README.md (v1.13.0+), PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md (v1.13.0+), EMPIRICAL_PROTOCOL.md (v1.13.0+), STRATEGIC_MAPPING_PROTOCOL.md (v1.17.0+), SESSION_HEARTBEAT_PROTOCOL.md (v1.3.0+), BUMP_PROTOCOL.md (v1.31.0+), CORE_FOLDER_PROTOCOL.md (v1.8.0+), SUBSTRATE_FILENAME_PROTOCOL.md (v1.29.0+), TIMESTAMP_PROTOCOL.md (v1.7.0+), BRANCH_FOLDER_NAMING.md (v1.7.0+), DAG_DERIVATION_CONTRACT.md, ABSTRACTION_FORESIGHT_PROTOCOL.md (v1.11.0+), ABSTRACTION/ (v1.12.0+), DESIGN_PORTAL/ (v1.41.0+), CODE_QUALITY_PRINCIPLES_CATALOG.md (v1.22.0+), PRODUCT_TAXONOMY_GLOSSARY.md (v1.7.0+), NAMESPACING_EXCEPTION_PROTOCOL.md (v1.31.0+).
   - **DEPRECATED (preservado para referencia historica):** MODELING_FRAMEWORK.md + 34 fragmentos em MODELING_FRAMEWORK/. Sunset em v2.0.0. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`.
2. Verificar que cada um existe em `_core/`.
3. Finding `core_file_missing`: arquivo prometido pelo CLAUDE.md ausente.
4. Finding `core_file_unexpected`: arquivo em `_core/` que nao consta na lista canonica do CLAUDE.md (excecoes: pastas de fragmentos `*/{secoes,parts,fragmentos}/`).

### J) Coerencia entre CHANGELOG.md e migrations/ (v1.3.2+)

1. Para cada entrada de versao no `CHANGELOG.md` que mencione `materialized_impact` ou `migration_required: true`:
   - Extrair `from_version` (versao anterior na cadeia) e `to_version` (versao da entrada).
   - Verificar que existe arquivo `migrations/v{from}-to-v{to}.md` correspondente.
2. Finding `materialized_impact_unfulfilled`: changelog declara migracao requerida mas o arquivo nao existe. Severidade `critical` em `--full` (operacional — `/migrate-project` nao detecta cadeia que deveria existir; projetos materializados ficam em estado quebrado silencioso).
3. Verificar tambem: cada arquivo de migracao em `migrations/` tem entrada correspondente no `CHANGELOG.md` (na secao da `to_version`). Finding `migration_without_changelog_entry`: arquivo de migracao sem reflexo no historico publico de versoes. Severidade `high`.
4. Heuristica para detectar `materialized_impact` em entrada: procurar marcadores como "materialized_impact", "migration_required", "afeta projetos materializados", "migrations/v" no corpo da entrada de versao.

Esta categoria fecha a malha entre as duas etapas de geracao do `self-improve` (etapa 2 declara impacto + etapa 2.5 gera arquivo). Sem ela, operador autonomamente declara `migration_required: true` mas esquece de gerar o arquivo, e cadeia silenciosamente quebrada.

### K) Continuidade da cadeia de migracoes (v1.5.0+ — fechamento de chain_continuity_bump)

O `migrate-project` seleciona migracoes pelo filtro semi-aberto `[current_version, target_version)` aplicado sobre `from_version` (ver `agents/transversal/migrate-project.md`), ordena por `from_version` ascendente e aplica a cadeia. **A cadeia de ARQUIVOS pode ter saltos documentados** — um par adjacente de versoes `(v{N}, v{N+1})` sem arquivo `v{N}-to-v{N+1}.md` NAO quebra o filtro **desde que** (a) as versoes puladas sejam bumps plugin-side sem impacto em projeto materializado (`affects_materialized_projects: false` / `scope: provider_install`) e (b) `migrations/README.md` carregue uma **nota formal do salto** (o padrao das notas v1.30.0/v1.31.0) e a migracao seguinte tenha `from_version` dentro da janela, carregando o projeto atraves do gap. O que a cadeia NAO pode ter e um gap **nao-documentado** que deixe um projeto materializado preso numa versao intermediaria sem rota ate a corrente — esse e o `chain_continuity_break` real. Versao do plugin pode pular nodes (v1.3.1 -> v1.3.2 sem schema-change) por construcao; o guard so dispara quando o salto esconde impacto materializado nao-migrado.

1. Listar todas as versoes do plugin presentes em `CHANGELOG.md` (ordem semver crescente).
2. **Identificar limite pre-fundacional (v1.5.2+).** A "primeira versao fundacional" e a primeira versao do plugin que possui arquivo `migrations/v{N-1}-to-v{N}.md` materializado. Versoes anteriores a esse limite formam a **janela pre-fundacional** — sao bumps anteriores a existencia da cadeia de migracoes. Para a janela pre-fundacional, **nao gerar findings de continuidade**: nao havia projeto materializado para migrar.
3. Para cada par adjacente `(v{N}, v{N+1})` **dentro ou apos a janela fundacional**:
   - Verificar que existe `migrations/v{N}-to-v{N+1}.md`.
   - Se ausente E **sem salto sancionado**: finding `chain_continuity_break` (severidade `critical` em `--full`).
   - **Salto sancionado (nao gera finding).** O par sem arquivo e valido quando `migrations/README.md` tem uma **nota formal** declarando o salto (ex.: as notas v1.30.0/v1.31.0: "a cadeia salta de v1.29.0 para v1.29.4" / "de v1.30.0 para v1.30.2") E a migracao que fecha a janela declara `affects_materialized_projects: false` (ou `scope: provider_install`) — sao bumps plugin-side (fixes de projecao/dotfolder) que nao mutam o Brain do projeto, e o filtro semi-aberto `[current, target)` sobre `from_version` atravessa o gap sozinho. So gera `chain_continuity_break` o gap **sem nota no README** ou cujo intervalo pulado carrega impacto materializado (schema/layout/frontmatter) nao coberto por migracao.
   - Se presente mas frontmatter `triggers[]` nao inclui nenhum impact category: aceitar somente se inclui `chain_continuity_bump` (categoria canonica de v1.5.0+ para bumps sem impacto operacional). Caso contrario: finding `migration_without_trigger` (severidade `high`).
   - **Tolerancia de formato legado (v1.65.1+, estendida v1.66.1+).** As migracoes anteriores ao campo flat `triggers[]` declaram impacto por uma de **duas formas alternativas**, ambas validas — nenhuma gera `migration_without_trigger`:
     - **(a) Prosa** `**Affects materialized projects:** SIM/NAO` (janela ~v1.7.0–v1.13.0, pre-schema).
     - **(b) Bloco YAML `materialized_impact:`** (a forma canonica de `schemas/plugin/migration-impact-schema.md` — janela ~v1.20.0–v1.23.0): declara `affects_materialized_projects: <bool>` + `migration_required` + `breaking_changes[]`/`additive_changes[]`. O impacto esta **totalmente** declarado, so pela estrutura do schema em vez do campo flat `triggers[]` (que deriva de `impact_categories[]`, ver o schema). Reconhecer `materialized_impact.affects_materialized_projects` como declaracao valida.
   - So gera `migration_without_trigger` o arquivo que ja usa o campo flat `triggers[]` E o deixa `[]` vazio SEM bloco `materialized_impact:` nem prosa (regressao real, nao residuo historico).
4. Heuristica de identificacao de bump-only: se `CHANGELOG.md` da versao tem entrada laconica (sem secao "Affects materialized projects" ou similar) e a migracao usa `triggers: [chain_continuity_bump]`, marcar como **bump esperado** (nao gera finding).
5. Validar que `migrations/README.md#total_migrations` bate com a contagem real de arquivos de migracao (excluindo `README.md` em si e qualquer `_template.md`).
6. Finding `migration_count_mismatch`: contagem declarada divergente da real. Severidade `high`.

Esta categoria garante que projetos materializados em qualquer versao **dentro da janela fundacional** podem alcancar a versao corrente via cadeia continua aplicada por `/migrate-project`. Sem ela, projetos travam silenciosamente em versoes intermediarias.

**Excecao pre-fundacional formalizada (v1.5.2+).** Quando `metadata.yaml#plugin_version` aponta para versao na janela pre-fundacional E o `migrate-project` precisa atravessa-la, o agente registra `kind: pre_foundation_skip` em `plugin_version_history[]` e atualiza `plugin_version` direto para a primeira versao fundacional (ou alem). `plugin-coherence-check --full` reconhece essas entradas como validas — finding so aparece se `kind: pre_foundation_skip` cobrir versoes que **possuem** migracao publicada (skip indevido).

### I) Conjuntos coesos (P19) — frontmatter + indice + edges

1. Para cada conjunto coeso conhecido (`cs-plugin-briefing`, `cs-architectural-playbook`, `cs-modeling-framework`, `cs-strategic-architectural-choices`):
   - Verificar que arquivo-indice existe.
   - Verificar que pasta de partes existe e contem N arquivos esperados.
   - Para cada parte, verificar frontmatter `parent`, `split_axis`, `discriminator`, `must_read_together_with[]`, `reading_contract: fragment_of_cohesive_set`.
   - Verificar que `must_read_together_with[]` lista os irmaos corretos (se `cs` tem 5 partes, cada parte deve listar as outras 4).
2. Finding `cohesive_set_frontmatter_violation`: parte com frontmatter incompleto ou inconsistente.
3. Finding `cohesive_set_missing_sibling`: parte sem listar irmao em `must_read_together_with[]`. Severidade critica — quebra detectabilidade de leitura parcial.

### L) Single Source of Truth `_core/` ↔ CLAUDE.md (v1.5.3+ — M1 + M3)

`CLAUDE.md` do plugin e **espelho operacional** do `_core/`. Conteudo conceitual canonico (principios invioloaveis, arquitetura, convencoes, fases, gates) tem fonte canonica em `_core/` (Playbook + PLUGIN_BRIEFING). `--full` audita divergencias substantivas entre os dois para evitar drift acumulado.

1. **Comparar secoes equivalentes:**
   - `CLAUDE.md` "Principios Inviolaveis" ↔ `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-12-principios-invioloaveis.md`.
   - `CLAUDE.md` "Estrutura de pastas" ↔ `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-02-estrutura-pastas-plugin.md` + `secao-03-estrutura-pastas-projeto.md`.
   - `CLAUDE.md` "Convencao de cores nos agentes" ↔ `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-05-agentes-transversais.md` (§5.8).
   - `CLAUDE.md` "MCPs e Fallbacks" ↔ `_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md` ("MCPs e Fallbacks").
   - `CLAUDE.md` "Fases e fluxo macro" ↔ `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-04-fases-do-plugin.md`.

2. **Detectar drift substantivo (nao reformulacao narrativa):**
   - Numero de principios divergente (ex.: `CLAUDE.md` lista 19 principios, Playbook lista 18).
   - Numero de fases/ondas/gates divergente.
   - Tabela de cores com mapeamento divergente entre CLAUDE.md e Playbook §5.8.
   - Lista de MCPs com prioridade/fallback divergente.
   - Estrutura de pastas com paths divergentes.

3. **Finding `core_claude_md_drift`:** divergencia substantiva detectada. Severidade `medium`. Mensagem orienta operador a sincronizar — fonte canonica e `_core/`, salvo justificativa explicita em changelog.

4. **Heuristica de tolerancia.** Reformulacao narrativa (paragrafos com mesma intencao mas frases diferentes) NAO gera finding — drift e sobre **fatos canonicos**, nao sobre estilo de redacao.

Esta categoria fecha o gap M1+M3: antes era convencao informal ("CLAUDE.md replica `_core/`"); agora e regra estrutural auditavel.

### M) Artefatos descontinuados em projetos materializados (v1.7.0+)

Detecta artefatos canonicos do Brain que foram **descontinuados em versao do plugin posterior** mas ainda estao presentes em projeto materializado. Indica que `/migrate-project` nao foi rodado, ou que a migracao foi parcial.

1. **Catalogo de artefatos descontinuados:**

   | Artefato                                             | Descontinuado em | Esperado em projeto v1.7.0+                       |
   |------------------------------------------------------|------------------|----------------------------------------------------|
   | `{slug}-brain/briefing/briefing-consolidated.md`     | v1.7.0           | ausente (consultar trunk diretamente via `/brain-query cohesive`) |
   | `{slug}-brain/briefing/briefing-consolidated/`       | v1.7.0           | ausente (sub-pasta de fragmentacao se existia)     |

2. **Deteccao:**
   - Ler `metadata.yaml#plugin_version`. Se `>= 1.7.0`: aplicar regras de v1.7.0.
   - Para cada artefato descontinuado na versao corrente do projeto: verificar existencia no filesystem.
   - Se presente: emitir finding `deprecated_artifact_present`.

3. **Finding `deprecated_artifact_present`:** artefato canonico foi descontinuado mas ainda esta presente. Severidade `warning` (nao bloqueante — o artefato em si nao quebra operacao, mas indica migracao nao rodada). Mensagem orienta operador a rodar `/migrate-project` para conformar ao layout canonico atual.

4. **Para `briefing-consolidated.md` especificamente:** se presente em projeto v1.7.0+, finding adicional `deprecated_consolidated_present` com mensagem:
   > "`briefing-consolidated.md` foi descontinuado em v1.7.0 (a fonte viva canonica e o trunk via `/brain-query cohesive cs-briefing-{slug}` quando fragmentado). Arquivo presente em projeto v1.7.0+ indica que `/migrate-project` nao rodou. Acao: rodar `/migrate-project` para deletar com backup em `.archive/`."

5. **Idempotencia:** se `metadata.yaml#last_successful_migration.to_version == "1.7.0"` mas artefato ainda presente, escalar severidade para `medium` — migracao foi parcial ou rollback foi aplicado.

### N) Timestamp drift em artefatos write-enabled (v1.7.0+)

Detecta timestamps gravados com hora fake `00:00:00Z` ou com data muito anterior ao `metadata.yaml#last_activity_at` da track — sinal de que agente nao aplicou o `_core/TIMESTAMP_PROTOCOL.md` (helper `hooks/get_timestamp.py`).

1. **Escopo:** apenas artefatos gravados **depois** de `metadata.yaml#plugin_version >= 1.7.0`. Timestamps legados pre-v1.7.0 sao tolerados (auditoria preserva historia).

2. **Heuristica de deteccao:**
   - Varrer frontmatter de artefatos em `briefing/`, `modeling/`, `gates/`, `sdd/`, `specs/`, `reviews/` buscando campos `last_updated`, `ran_at`, `last_modified_at`, `set_at`.
   - Para cada timestamp, verificar:
     - **Sufixo `T00:00:00Z`** em iteracao apos v1.7.0 = sinal forte de hora fake.
     - **Drift > 24h** entre timestamp do artefato e `metadata.yaml#tracks.{trunk|branches[<slug>]}.last_activity_at` da mesma rodada operacional.

3. **Finding `timestamp_protocol_drift`:** suspeita de violacao do protocolo de timestamp. Severidade `warning`. Mensagem orienta operador a rodar `python3 hooks/get_timestamp.py` para checar relogio da maquina e confirmar que helper esta acessivel.

4. **Tolerancia:** este finding e probabilistico (timestamps validos podem ocasionalmente cair em `00:00:00`). Severidade fica `warning` ate evidencia stronger — operador pode acknowledgear sem alterar.

### O) Derivacao Portal → DAG (v1.35.0 — de deteccao de drift para verificacao de derivacao)

A partir de v1.35.0 o `_core/DECISION_AXES_BY_LENS.md` (DAG plano) e um **artefato 100% DERIVADO** dos 32 `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md` (principio "no reverse writes"). Nao ha mais duas copias mantidas a mao para divergir. A categoria O deixa de detectar drift bidirecional multi-sub-categoria e passa a ser uma **verificacao unica de igualdade**.

1. **Escopo:** afirmar que o DAG committed e identico a `generate(Portal)`.

2. **Como rodar:**
   ```bash
   python3 hooks/derive_dag.py check
   ```
   Exit 0 = DAG sincronizado (`DECISION_AXES_BY_LENS.md == generate(Portal)`, ignorando linhas em branco). Exit 2 = divergente.

3. **Finding `dag_not_derived`** (severidade `high`): o DAG committed nao e a derivacao atual do Portal. Resolve-se rodando `/derive-dag rebuild` (human-gate no `dag_corrected_from_portal` se houver correcao de conteudo do Portal). **Nao ha override** — a resolucao e sempre regenerar do Portal, nunca editar o DAG a mao.

4. **Sub-categorias retiradas:** as antigas `portal_only_axis`, `dag_only_axis`, `name_mismatch`, `options_mismatch`, `missing_v113_marker`, `portal_sync_pending`, `version_drift` foram removidas — pressupunham duas copias mantidas a mao, que nao existem mais. O contrato de derivacao (`_core/DAG_DERIVATION_CONTRACT.md`) garante que eixos/opcoes/notas do Portal viram bullets do DAG mecanicamente.

5. **Gate no bump:** este check DEVE rodar como parte da validacao de bump (`/self-improve` etapa de validacao + `_core/BUMP_PROTOCOL.md`). Um `dag_not_derived` **bloqueia** o bump ate `/derive-dag rebuild`. Isto fecha a 5a superficie de desync do plugin (Portal↔DAG) na raiz — nao ha o que reconciliar porque so existe uma fonte.

6. **Anti-padrao detectado:** `_core/DECISION_AXES_BY_LENS.md` editado a mao (qualquer edicao manual do DAG). O `check` pega isso automaticamente (a edicao manual faz o DAG divergir de `generate(Portal)`). A doutrina esta em `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (reescrito em v1.35.0 para protocolo de derivacao) + `_core/DAG_DERIVATION_CONTRACT.md`.

### P) Empirical Canonical — coerencia EMPIRICAL_PROTOCOL (v1.13.0+, renomeado em v1.15.0)

Detecta inconsistencias entre `_core/EMPIRICAL_PROTOCOL.md`, `schemas/core/empirical-archetype-schema.md`, `agents/transversal/empirical-bootstrap.md` e skills `/empirical` + `/canonize`.

1. **Escopo:** verifica:
   - Catalogo dos 13 arquetipos A-M presente em ambos `EMPIRICAL_PROTOCOL.md` e `empirical-archetype-schema.md`
   - Skills `/empirical` e `/canonize` existem em `skills/`
   - Agente `empirical-bootstrap` existe em `agents/transversal/`
   - 6 campos opcionais novos (`archetype`, `silence_canonization_alert`, `silence_canonization_reason`, `canonization_alert_extended_until`, `canonization_extension_reason`, `previous_artifact_ids`) declarados em `schemas/core/core-artifact-schema.md`
   - `metadata-schema.md` declara `empirical_custom_archetypes` (alias preservado para leitura: `empirico_custom_archetypes` campo legado v1.13.0–v1.14.0) e `canonization_alert_thresholds` como campos opcionais
   - **(v1.18.0+):** aliases de slash command em portugues (`skills/empirico/`, `skills/canonizar/`) **NAO devem existir** — foram removidos definitivamente

2. **Findings:**
   - **`empirical_archetype_drift`:** catalogo no schema diverge do protocolo (severidade `high`)
   - **`empirical_archetype_missing_code`:** codigo de arquetipo no header de um `core/{tema}/` nao existe no catalogo (severidade `medium`)
   - **`empirical_schema_field_missing`:** campo opcional v1.13.0+ ausente em `core-artifact-schema.md` (severidade `high`)
   - **`empirical_metadata_field_missing`:** campo `empirical_custom_archetypes` ou `canonization_alert_thresholds` ausente em `metadata-schema.md` (severidade `medium`)
   - **`empirical_agent_orphan`:** agente `empirical-bootstrap` existe mas nao referenciado em nenhuma skill (severidade `high`)
   - **`empirical_legacy_alias_present`:** diretorio `skills/empirico/` ou `skills/canonizar/` reapareceu (severidade `high`) — v1.18.0+ removeu esses aliases definitivamente, qualquer reaparicao e bug
   - **`empirical_legacy_identifier_present`:** identificador legado (`empirico-bootstrap`, `EMPIRICO_PROTOCOL.md`, `empirico_custom_archetypes`) detectado em arquivo canonico do plugin que deveria ter migrado para forma inglesa (severidade `medium`) — v1.15.0+

3. **Em projetos materializados (escopo --structural ou --full):**
   - Para cada artefato sob `{repo-root}/core/{tema}/*.md` com campo `archetype`, validar que codigo bate com catalogo (A-M ou customizado em `metadata.yaml#empirical_custom_archetypes` ou legado `empirico_custom_archetypes`)
   - Artefatos em estado `pre-canonical` ha mais de 30 dias sem `silence_canonization_alert: true` nem `canonization_alert_extended_until` viram finding `empirical_canonization_overdue` severidade `low`
   - Em projetos materializados v1.13.0–v1.14.0, deteccao do campo legado `empirico_custom_archetypes` em `metadata.yaml` emite `empirical_legacy_metadata_field` severidade `info` orientando a rodar `/migrate-project`
   - **`core_refresh_pending_merge_desync` (NOVO em v1.66.0 — Evolving 360, severidade `high`):** artefato `core/{tema}/` com `refresh_pending_merge: true` cujo `refreshed_by_branch` aponta para branch com `status: merged` ou `abandoned` sem reconciliacao (o merge deveria ter limpado o carimbo; o abandono deveria ter revertido o refresh). Analogo a `archived_abandoned_desync`. Acao: reconciliar via `/track` (confirmar no trunk) ou reverter (git restore do `core/{tema}/`). Contrato em `_core/ACTIVE_TRACK_RESOLUTION.md#48-core`.
   - **`branch_canonization_desync` (NOVO em v1.69.0 — Canonize 360, severidade `high`):** branch com `status: merged` ou `abandoned` (por `metadata.yaml#tracks.branches[<slug>]` — `merged: true` / `archived: true` — ou pelo `branch-manifest.md#status`) que ainda apresenta **ao menos uma** das duas pontas soltas: (a) algum artefato `core/{tema}/` cujos `pointed_from_anchors[]` ainda carregam entradas com prefixo `briefing/branches/{NNN}-{slug}/` daquela branch; ou (b) alguma entrada de `branch-manifest.md#impact.transversal_reruns[]` daquela branch com `canonization_promotion: pending`. Significa que a reconciliacao do fecho da branch nunca rodou — no merge, a promocao human-gated do apontamento ao trunk (`evolving-router` §8.1bis); no abandono, a reversao dos anchors de branch (§8.3). Irmao de `core_refresh_pending_merge_desync`: la o **artefato** ficou carimbado sem reconciliar, aqui o **apontamento** ficou. **Mecanica de deteccao da ponta (a) — as duas fontes validas (v1.71.0+):** (i) as linhas de `_graph/edges.yaml` com `type: empirical_anchor` (ou `empirical_anchor_reverse`) cujo `metadata.branch_slug` casa o slug da branch fechada — cada anchor de `pointed_from_anchors[]` emite seu proprio par de edges, e desde v1.69.0 `metadata.track`/`metadata.branch_slug` sao derivados **por-anchor**, de modo que a presenca da linha ja e a prova do anchor residual; e (ii) `_graph/index.yaml#node_index["core:*"].pointed_from_anchors[]` — a lista literal dos anchors, **emitida na projecao a partir de v1.71.0** (antes vivia so nas tabelas `node_core_meta`/`node_pointed_from_anchors` do `.db`). Qualquer uma basta; conferir as duas e o mais robusto (a lista nomeia o anchor exato para a mensagem; os edges sobrevivem a um header temporariamente ilegivel). **O que NAO serve como fonte:** `core_index[]` carrega apenas `pointed_from_anchors_count` — uma **contagem**, nao os anchors — e o seu `track`/`branch_slug` vem de um **rollup trunk-dominante** (anchors de slugs mistos, ou qualquer anchor de trunk presente, resolvem para `trunk`/`null`). Como o estado ruim que este finding persegue e exatamente **anchors de trunk e de branch coexistindo depois de um merge**, o rollup o colapsa para `trunk` e o torna invisivel. Ler o `core_index[]` aqui produz falso-negativo silencioso. Mensagem orientadora: "Branch `<slug>` esta `<merged|abandoned>` mas a canonizacao nao foi reconciliada. Se foi merge: rode o fluxo de merge do `evolving-router` (§8.1bis) para promover o bloco 'Apontamento Canonico' da branch ao `briefing/parts/<part>.md` do trunk sob human-gate, trocando os anchors de branch por anchors de trunk nos headers de `core/` e marcando `canonization_promotion: promoted`. Se foi abandono: remova os anchors `briefing/branches/{NNN}-{slug}/` dos `pointed_from_anchors[]` dos `core/` afetados, marque `canonization_promotion: reverted` e rode `/brain-map rebuild`." Contrato em `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1 (itens 4, 5 e 8).

4. **Conformidade estrutural de rodadas Council/Tribunal materializadas (NOVO em v1.65.1 — fecha `finding_defined_not_emitted` da Categoria X).** As `schemas/core/council-artifact-schema.md`, `architecture-tribunal-artifact-schema.md` e `product-tribunal-artifact-schema.md` DEFINEM findings de estrutura de rodada datada que ate v1.65.0 nenhum agente EMITIA. Ao auditar cada rodada sob `{repo-root}/core/{council|product-tribunal|architecture-tribunal}/{run}/`, esta categoria passa a emiti-los:
   - **`council_index_missing`** (`high`): rodada de council sem `_council.md` (indice da rodada); **`council_archetype_missing`** (`critical`): sem `heuristics/_council-archetype.md`; **`council_panorama_missing`** (`medium`): sem `heuristics/_panorama.md`.
   - **`tribunal_target_missing`** (`high`): rodada de tribunal sem `critique_target` (path + kind + version) no indice; **`tribunal_roster_missing`** (`high`): sem `_roster.md` como primeiro artefato; **`tribunal_verdict_missing`** (`medium`): sem `_verdict.md` (com `readiness_verdict`) como ultimo artefato.

5. **Conformidade estrutural de `core/compliance/` materializado (NOVO em v1.70.0 — mesmo fecho de `finding_defined_not_emitted` aplicado ao item 4).** A `schemas/core/compliance-artifact-schema.md` DEFINE tres findings de estrutura (regras de validacao 3, 9 e 10) que ate v1.69.0 nenhum agente EMITIA. Ao auditar `{repo-root}/core/compliance/`, esta categoria passa a emiti-los:
   - **`compliance_obligation_untagged`** (`medium`): obrigacao num `{domain}.md` sem a marca obrigatoria `[declarado|foresight, P0/P1/P2]`.
   - **`compliance_global_missing`** (`medium`): quando algum dominio esta `enrichment_status: fully_enriched`, falta um dos globais obrigatorios em enrich (`_regime-map.md`, `_obligation-register.md`, `_posture-decisions.md`).
   - **`compliance_obligation_register_missing`** (`high`): `_obligation-register.md` ausente em enrich. E o **contrato anti-duplicacao** da capacidade — sem ele nenhuma obrigacao tem dono downstream rastreavel e o `/compliance` regride a uma camada de medidas duplicadas (exatamente o que a doutrina de folding revertida em v1.68.0 temia).
   O mesmo self-check roda no passo de verificacao do `briefing-compliance` ao materializar — aqui e a rede de seguranca reflexiva, la e a prevencao.

### Q) Strategic Mapping — path canonico v1.20.0+ (v1.19.0+, reescrita em v1.20.0)

Detecta inconsistencias de layout de Strategic Mapping (SM) em projetos materializados em qualquer esquema legado. Path canonico v1.20.0+: `{repo-root}/_strategic/<slug>/` (sibling de `core/`). Esquemas detectados como drift:

- **Esquema pre-v1.19.0:** SM em `{repo-root}/core/<slug>/` direto (lado a lado com Empirical Canonical).
- **Esquema v1.19.0:** SM em `{repo-root}/core/_strategic/<slug>/` (subpasta agregadora dentro de `core/`).
- **Esquema canonico v1.20.0+:** SM em `{repo-root}/_strategic/<slug>/` sibling de `core/`.

Categoria reflexiva ao plugin (audita projetos materializados) + estrutural (audita arquivos do plugin).

1. **Escopo (projetos materializados):**
   - Listar SMs em todos os esquemas possiveis:
     - `{repo-root}/core/*/README.md` com `canonical_topic: strategic_mapping` (esquema pre-v1.19.0).
     - `{repo-root}/core/_strategic/*/README.md` com `canonical_topic: strategic_mapping` (esquema v1.19.0).
     - `{repo-root}/_strategic/*/README.md` com `canonical_topic: strategic_mapping` (esquema v1.20.0+, canonico).
   - Para cada SM detectado, classificar segundo o esquema do path raiz.

2. **Finding `strategic_mapping_in_legacy_path`:** SM detectado em `core/<slug>/README.md` (raiz, esquema pre-v1.19.0).
   - **Severidade:** `high` (drift de layout canonico v1.19.0+).
   - **Mensagem orientativa:** "Strategic Mapping `<slug>` esta em path pre-v1.19.0 `core/<slug>/`. Path canonico atual: `_strategic/<slug>/` sibling de `core/`. Acao: rodar `/migrate-project` aplicando cadeia `v1.18.0->v1.19.0->v1.20.0`."
   - **Idempotencia:** se `metadata.yaml#last_successful_migration.to_version >= "1.20.0"` mas SM ainda em path legado, escalar severidade para `critical` (migracao foi parcial ou rollback aplicado).

3. **Finding `strategic_mapping_in_core_aggregator_path` (NOVO em v1.20.0):** SM detectado em `core/_strategic/<slug>/README.md` (esquema v1.19.0).
   - **Severidade:** `high` (drift de layout canonico v1.20.0+).
   - **Mensagem orientativa:** "Strategic Mapping `<slug>` esta em path v1.19.0 legado `core/_strategic/<slug>/`. Path canonico atual: `_strategic/<slug>/` sibling de `core/` no repo root (v1.20.0+ separa SM semanticamente de Empirical Canonical). Acao: rodar `/migrate-project` para aplicar `migrations/v1.19.0-to-v1.20.0.md`."
   - **Idempotencia:** se `metadata.yaml#last_successful_migration.to_version >= "1.20.0"` mas SM ainda em `core/_strategic/`, escalar severidade para `critical`.

4. **Escopo (arquivos do plugin — reflexivo):**
   - Validar que `schemas/strategic-mapping/strategic-mapping-schema.md` declara `_strategic/<slug-mapping>/` (path canonico v1.20.0+) como Camada 1.
   - Validar que `skills/strategic-map/SKILL.md` + `skills/strategic-def/SKILL.md` referenciam `_strategic/<slug-mapping>/` no path canonico atual (mencoes historicas a `core/_strategic/` ou `core/<slug>/` aceitas apenas em secao de versionamento/contexto historico).
   - Validar que `_strategic` esta na lista de slugs reservados.
   - Finding `strategic_mapping_schema_drift_v200` se algum desses estiver em path legado v1.19.0 (`core/_strategic/<slug-mapping>/`) ou pre-v1.19.0 (`core/<slug-mapping>/`) fora de secao historica (severidade `medium`).

5. **Finding `strategic_mapping_agnose_violation` (NOVO em v1.24.0):** detectar violacoes dos 5 invariantes da agnose ao projeto (`_core/STRATEGIC_MAPPING_PROTOCOL.md` Secao 10) em projetos materializados:
   - **Sub-finding `agnose_violation_brain_mapped`:** edges em `_graph/edges.yaml` com `from` ou `to` apontando para `_strategic/{slug}/` (esperado: zero). Severidade `high`.
   - **Sub-finding `agnose_violation_briefing_anchored`:** apontamentos em `briefing/parts/*.md` com path `_strategic/{slug}/` em bloco "Apontamento Canonico" (esperado: zero — mencoes em prosa explicativa permitidas). Severidade `high`.
   - **Sub-finding `agnose_violation_lens_consultation`:** modelagens em `modeling/wave-*/lens-*.md` com `sources[]` apontando para `_strategic/` (esperado: zero). Severidade `high`.
   - **Sub-finding `agnose_violation_radar_finding`:** logs de `/radar` em `operational/logs/` contendo finding sobre `_strategic/` (esperado: zero — radar deve excluir explicitamente). Severidade `medium` (indicio de bug em agente radar).
   - **Mensagem orientativa global:** "Strategic Mapping em `_strategic/{slug}/` violou Invariante {N} da agnose ao projeto. SM e camada paralela transversal agnostica — NUNCA mapeada/canonizada/consultada por lente/radar. Verificar agente responsavel (brain-map, briefing-radar, gap-radar, modeling agents) para correcao."

6. **Finding `strategic_mapping_canonization_attempted` (NOVO em v1.24.0):** detectar tentativa de canonizar SM via `/canonize` ou `/ingest --from-core` (logs em `operational/logs/` ou apontamentos em briefing). Severidade `critical` — viola Invariante 1 da agnose. Mensagem: "Comando /canonize foi invocado contra `_strategic/{slug}/`. SM NUNCA e canonizavel — operacao deveria ter sido bloqueada no agente. Verificar `agents/transversal/empirical-bootstrap.md` Passo de validacao."

7. **Conformidade estrutural de SM materializado (NOVO em v1.65.1 — fecha `finding_defined_not_emitted` da Categoria X).** A `schemas/strategic-mapping/strategic-mapping-schema.md` (secao "Categoria proposta — `strategic_mapping_*`") e a `strategic-definition-schema.md` DEFINEM findings de conformidade estrutural que ate v1.65.0 nenhum agente EMITIA. Esta categoria passa a emiti-los ao auditar cada `_strategic/<slug>/` materializado:
   - **`strategic_mapping_frontmatter_drift`** (severidade `medium`): campos `sm_*` do frontmatter do README raiz divergentes da estrutura real (ex.: `sm_themes[]` lista tema que nao existe como subpasta).
   - **`strategic_mapping_canonical_topic_missing`** (severidade `high`): README raiz de um SM sem `canonical_topic: strategic_mapping`.
   - **`strategic_mapping_definitions_count_mismatch`** (severidade `low`): `sm_definitions_count` do frontmatter divergente da contagem real em `_definitions/`.
   - **`strategic_definition_title_mismatch`** / **`strategic_definition_slug_mismatch`** (severidade `medium`): `_definitions/{termo}.md` cujo `title`/slug do frontmatter diverge do nome de arquivo/heading. Fonte da definicao: `strategic-definition-schema.md`.

### R) Version-marker drift (v1.25.0+) — `--version-marker-audit`

Detecta drift entre marcadores de versao do plugin em arquivos canonicos vivos. Origem do gap: `_core/ARCHITECTURAL_PLAYBOOK.md` declarava versao defasada enquanto `plugin.json` ja bumpou (gap C1-G1/G2/C4-G6 da auditoria E2E v1.24.1). **(v1.31.0+)** O conjunto auditado e o catalogo canonico de bump-targets A-E declarado em `_core/BUMP_PROTOCOL.md` — esta categoria e o enforcement desse protocolo (estendida em v1.31.0 com `VERSION`, `providers/codex/plugin.json` e a chip do hero).

1. **Fontes a comparar (bump-targets canonicos — ver `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md`):**
   - `.claude-plugin/plugin.json#version` (canonico — fonte da verdade)
   - `VERSION` (arquivo de uma linha; fonte do `schemaVersion` do provenance stamp) — **(v1.31.0+)**
   - `providers/codex/plugin.json#version` (metadata do bundle Codex) — **(v1.31.0+)**
   - `.claude-plugin/marketplace.json#plugins[0].version` (versao voltada ao marketplace; `engine/semver.js#checkSync` JA compara) — **(v1.51.0+ — bump-target A6; ficou preso em `1.35.1` por 15 releases ate ser incluido aqui)**
   - `CLAUDE.md`/`AGENTS.md` raiz linha `**Versao:** X.Y.Z` (espelho operacional; `CLAUDE.md` e symlink)
   - `_core/ARCHITECTURAL_PLAYBOOK.md` linha `**Plugin atual:** X.Y.Z` (verdade tecnica)
   - `README.md` badge `versão-X.Y.Z-green` + tabela de contagem (label `(vX.Y.Z+)`)
   - `GUIDE.md` linha `**Versao do plugin:** vX.Y.Z`
   - `assets/hero.svg` chip/pill `vX.Y.Z` (superficie visual) — **(v1.31.0+)**; equivalente a `node scripts/render-hero.mjs --check`

2. **Finding `plugin_version_marker_drift`:** qualquer arquivo da lista tem versao diferente de `plugin.json#version`. Severidade `high` (drift de contrato canonico — qualquer agente/usuario que consome marker fora de plugin.json opera sobre realidade fictícia).

3. **Sub-categorias:**
   - `version_drift_version_file`: `VERSION` vs plugin.json — **(v1.31.0+)**.
   - `version_drift_codex_plugin_json`: `providers/codex/plugin.json` vs plugin.json — **(v1.31.0+)**.
   - `version_drift_marketplace_json`: `.claude-plugin/marketplace.json#plugins[0].version` vs plugin.json — **(v1.51.0+)**.
   - `version_drift_claude_md`: CLAUDE.md/AGENTS.md raiz vs plugin.json.
   - `version_drift_playbook`: ARCHITECTURAL_PLAYBOOK.md vs plugin.json.
   - `version_drift_readme`: README.md (badge, tabela componentes, cabecalho de fases) vs plugin.json.
   - `version_drift_guide`: GUIDE.md vs plugin.json.
   - `version_drift_hero`: `assets/hero.svg` chip vs plugin.json — **(v1.31.0+)**; rode `node scripts/render-hero.mjs` para sincronizar.

4. **Heuristica:** ignorar mencoes historicas em texto livre (ex: "introduzido em v1.21.0+"). Auditar apenas marcadores de versao **vigente** (CABECALHO, frontmatter, tabela de label de versao).

5. **Severidade `critical` se ALL diferem entre si (plugin.json sozinho contra todos os outros)** — sinal de release nao completo.

6. **Finding `evolution_ledger_gap` (severidade `high`, v1.110.0+) — o bump-target C9, que era CONDICIONAL e nao-auditado.**

   `EVOLUTION.md` e **isento da varredura de marcador de versao** (§4 do `BUMP_PROTOCOL` — e ledger historico, e uma entrada antiga deve mesmo citar a versao antiga). Essa isencao e correta e foi lida, na pratica, como *"isento"* — sem qualificativo. **C9 era o unico bump-target do grupo C com gatilho CONDICIONAL e nenhuma auditoria de nenhum tipo.**

   Medido: das releases entre a v1.85.0 e a v1.109.0, **exatamente duas** disparavam C9 — a v1.95.0 (schema do grafo 1.10 → 1.11) e a v1.98.0 (1.11 → 1.12) — e **as duas foram esquecidas**. Taxa de cumprimento: **0 de 2**. *Um gatilho condicional sem verificador nao e uma regra frouxa: e uma regra cumprida so quando alguem se lembra dela — e a memoria falha exatamente nas releases em que o gatilho e raro.*

   **A verificacao (dois lados estruturados, nunca prosa — `_core/DETECTOR_COMPARISON_INVARIANT.md`):**

   - **Lado A — o gatilho:** o valor de `SCHEMA_VERSION` em `hooks/brain_rebuild.py` na versao corrente, comparado com o valor da release anterior (`git show HEAD~1:hooks/brain_rebuild.py`). Diferiu = C9 disparou.
   - **Lado B — o cumprimento:** existe entrada `## [<versao-corrente>]` em `EVOLUTION.md`.
   - **Finding quando A dispara e B nao existe.** Nunca o contrario: uma entrada de conformidade multi-provider **sem** bump de schema e legitima (namespacing, paridade entre providers), e cobra-la produziria falso positivo em toda release desse tipo.

   ```bash
   # o gatilho, dos dois lados — nenhum deles e prosa
   corrente=$(grep -oE 'SCHEMA_VERSION = "([0-9.]+)"' hooks/brain_rebuild.py | grep -oE '[0-9.]+')
   anterior=$(git show HEAD~1:hooks/brain_rebuild.py 2>/dev/null \
              | grep -oE 'SCHEMA_VERSION = "([0-9.]+)"' | grep -oE '[0-9.]+')
   versao=$(cat VERSION)
   if [ -n "$anterior" ] && [ "$corrente" != "$anterior" ]; then
     grep -q "^## \[$versao\]" EVOLUTION.md \
       || echo "evolution_ledger_gap: schema do grafo $anterior -> $corrente sem entrada [$versao]"
   fi
   ```

   **Total esperado declarado (`_core/EMPTY_EXTRACTION_INVARIANT.md`):** a varredura compara **exatamente 2** valores de `SCHEMA_VERSION` (corrente e anterior). Extrair menos de 2 e falha do instrumento — `HEAD~1` inacessivel, arquivo renomeado, literal reescrito —, **nunca** "nao houve bump". Sem essa distincao, um repositorio sem historico responderia *"nada a reportar"* com a mesma cara de um que esta em dia.

   Incluida em `--version-marker-audit`, `--structural` e `--full`.

### R2) Campo condicional sem escritor (v1.115.0+) — `--conditional-field-audit`

**A regra que o plugin escreveu para si e violou em cinco pontas.** A regra 29 do `task-schema` diz que **campo sem leitor nao entra no schema**; a face inversa — **campo sem ESCRITOR** — nunca teve verificador, e e a que mais dói: um campo que o motor **le** e que ninguem **preenche** produz um caminho de codigo que roda sobre `null` para sempre, e nenhum teste o distingue de um caminho correto.

**Medido:** 27 campos declarados `obrigatorio quando ...` nos schemas; **8 sem nenhum escritor** em `agents/` nem `skills/`. O caso exemplar e `supersedes_scope`: o motor **le**, e as **6 capacidades** que produzem rodada datada tinham **0 mencoes** a ele e a `supersedes_run`. *A linhagem inteira da v1.103.0 nao tinha produtor, e a v1.108.0 ainda refinou a resolucao de run-id para um campo que ninguem escrevia.*

1. **Coleta (dois lados estruturados — `_core/DETECTOR_COMPARISON_INVARIANT.md`):**
   - **Lado A — o universo DECLARADO:** campos com marcador de obrigatoriedade condicional nos schemas (`obrigatorio quando`, `OBRIGATORIO quando`, `required when`). Le-se; nao se adivinha.
   - **Lado B — os ESCRITORES:** ocorrencias do nome do campo em `agents/**` e `skills/**`. Um schema que se cita nao conta.
2. **Finding `conditional_field_without_writer`** (`high`) — campo do lado A com **zero** ocorrencias no lado B.
3. **Sub-classe `conditional_field_reader_only`** (`high`) — o campo aparece em `hooks/` (o motor **le**) e em nenhum agente/skill. **E a mais grave das duas**, e a menos visivel: o campo tem consumidor, tem codigo dedicado, tem teste que passa — e o valor nunca chega. Um campo sem leitor nem escritor e uma linha morta; **um campo com leitor e sem escritor e uma linha morta que PARECE cobertura**.
4. **Total esperado declarado** (`_core/EMPTY_EXTRACTION_INVARIANT.md`): a varredura declara quantos campos condicionais espera encontrar antes de varrer. Zero campos extraidos e falha do instrumento — o marcador mudou de grafia —, **nunca** "todo campo tem escritor".

```bash
# lado A — o universo declarado (nao se adivinha, le-se)
grep -rhoE '^\s*([a-z_]+):.*(obrigatorio quando|OBRIGATORIO quando|required when)' schemas/ \
  | grep -oE '^\s*[a-z_]+' | tr -d ' ' | sort -u > /tmp/campos-condicionais.txt
wc -l < /tmp/campos-condicionais.txt          # o total esperado, declarado ANTES

# lado B — quem escreve
while read -r campo; do
  n=$(grep -rl "$campo" agents/ skills/ 2>/dev/null | wc -l)
  [ "$n" -eq 0 ] && echo "conditional_field_without_writer: $campo"
done < /tmp/campos-condicionais.txt
```

Incluida em `--structural` e `--full`.

### R3) Enum meio-propagado (v1.118.0+) — `--enum-half-propagation`

**Quando um valor entra num enum, ele entra em TODOS os enums do mesmo ciclo de vida — planejar, executar, falhar, somar — ou nao entra em nenhum.** *Meio ciclo e pior que nenhum: produz um artefato que **parece completo** e perde exatamente a informacao que o valor novo existia para carregar.*

**Medido: 8 instancias independentes no plugin**, e uma delas — `gate_test`/`sweep` — reincidiu por **tres rodadas consecutivas**, com volume de **53 gate tests / 988 assercoes** contra 46 cenarios: *a maior massa de verificacao da fatia nao tinha como ser reportada na propria categoria.*

1. **Ciclos de vida canonicos** (a lista literal desta categoria — atualizar aqui na mesma release que criar um ciclo novo):
   - **origem -> falha:** `sources[].kind` / `test_plan.derived_from` -> `failures[].type` / `failures[].derived_from`
   - **desfecho:** `qa-report.results` -> `eval-report.verdict` -> `dod_item_status`
   - **estado de achado:** `finding_state` -> `action_state` -> `spec-review.findings[].status`
   - **severidade:** `brain_staleness.severity` -> `findings[].severity`
2. **Finding `enum_value_half_propagated`** (`high`) — valor presente num enum do ciclo e ausente nos irmaos.
3. **Total esperado declarado** (`_core/EMPTY_EXTRACTION_INVARIANT.md`): a varredura declara quantos ciclos vai conferir (**4**, a lista acima) antes de conferir. Zero divergencias encontradas so e credivel se os 4 foram lidos.
4. **Fronteira.** Nao e todo enum que tem irmao. A categoria so vale para os ciclos **declarados** acima — inferir parentesco por semelhanca de nome produziria falso positivo em toda enumeracao do plugin.

Incluida em `--structural` e `--full`.

### S) Orphan skills (v1.25.0+) — `--orphan-skills`

Detecta skills declaradas mas inacessiveis ou inconsumiveis. Extensao da Categoria F (`agent_orphan`) inversa.

1. **Para cada `skills/*/SKILL.md` com `non_user_invocable: false`:**
   - Grep por nome da skill (`/<nome>`) em CLAUDE.md, _core/, README.md, GUIDE.md.
   - Grep por nome da skill em outros SKILL.md (skill que invoca skill).
   - Grep por nome do agente que a skill aciona — se agente nao existe, skill esta morta.

2. **Finding `orphan_skill_marker`:** skill publica sem consumidor detectado. Severidade `medium`.

3. **Sub-categorias:**
   - `skill_unreferenced_in_docs`: skill sem mencao em qualquer arquivo de documentacao do plugin.
   - `skill_invokes_missing_agent`: skill aciona agente em `agents/<categoria>/<nome>.md` que nao existe.
   - `skill_missing_marker`: skill sem campo `non_user_invocable` no frontmatter. Severidade `low` — assumida como `false` por convencao.

4. **Excecoes:** skills protocolares (`non_user_invocable: true` + `protocol_skill_role: internal_canonical_reference`) sao consumo agente-side por construcao e NUNCA aparecem como orfas (sao referenciadas em agentes via "Skill protocolar canonica").

### T) Migration index drift (v1.25.0+) — `--migration-index-audit`

Estensao da Categoria G existente — formaliza drift bidirecional entre `migrations/README.md` e arquivos fisicos.

1. **Listar arquivos fisicos:** `migrations/v*-to-v*.md` (excluindo `README.md`).
2. **Extrair entries da tabela em `migrations/README.md`:** linhas `| {from} | {to} | ... |`.
3. **Findings:**
   - `migration_file_orphan`: arquivo fisico existe sem entry correspondente no README. Severidade `high` — `/migrate-project` nao detecta.
   - `migration_index_orphan`: entry no README aponta para arquivo que nao existe. Severidade `critical` — cadeia quebrada silenciosamente.
   - `migration_count_mismatch` (ja existente em K): `total_migrations` frontmatter vs contagem real.
   - `migration_rollback_field_absent` (**v1.120.0+**, `high`): arquivo de migracao que nao responde `rollback_supported` em **nenhuma** das duas grafias (frontmatter YAML ou linha em negrito no corpo). O gate do `/migrate-project` **bloqueia** na ausencia desde a v1.109.0 — corretamente, porque um campo de seguranca ausente nao e "sim". Mas endurecer o gate sem migrar o corpus trocou uma falha ABERTA por uma FECHADA: medido, **10 arquivos** nao respondiam, e um rollback legitimo dessas versoes ficou inacessivel pelo caminho documentado, sem que nada explicasse ao operador que a causa era metadado ausente e nao uma decisao de seguranca. Esta linha e o detector que impede a reincidencia.

4. **A Categoria T entra no gate de RELEASE (v1.120.0+).** Ela passa a rodar em `--structural` e `--full`, e nao apenas sob a flag dedicada. Razao: o detector existia desde a v1.25.0 e o drift chegou a **136 arquivos contra 126 linhas de indice** — dez migracoes fora do indice, incluindo duas com bump de schema do grafo. **Um detector que so roda quando alguem se lembra dele mede a memoria do operador, nao o disco.** Ver `_core/SELF_VERIFICATION_INVARIANT.md` regra 1: indice derivavel nao se mantem a mao — a fonte e o arquivo, o indice e contra-cheque.

### U) Materialized CLAUDE.md drift (v1.25.0+) — `--materialized-claude-md`

Audita CLAUDE.md de projeto materializado contra estado real do Brain. Pre-requisito: rodar em projeto materializado (com `metadata.yaml`).

1. **Comparacoes canonicas:**
   - Linha `**Plugin:** dimmy-dev vX.Y.Z` vs `metadata.yaml#plugin_version`.
   - Linha `**Briefing atual:** vX.Y.Z (iteracao N)` vs frontmatter de `briefing/briefing.md`.
   - Secao "Estrutura do Projeto" vs Glob real (existencia das pastas `{slug}-app/`, `{slug}-brain/`, `core/`, `_strategic/`).
   - Tabela "Pasta `core/`" — para cada linha listar artefato declarado e validar existencia + status no grafo.

2. **Finding `materialized_claude_md_drift`:** divergencia detectada. Sub-categorias:
   - `claude_md_plugin_version_lag`: CLAUDE.md declara versao do plugin diferente de metadata.yaml. Severidade `high`.
   - `claude_md_briefing_version_lag`: briefing version drift. Severidade `medium`.
   - `claude_md_structure_drift`: pasta declarada nao existe ou pasta existe e nao esta declarada. Severidade `medium`.
   - `claude_md_core_table_drift`: artefato declarado na tabela nao existe ou status no grafo divergente do declarado. Severidade `medium`.

3. **Mensagem orientativa:** "CLAUDE.md raiz do projeto e auto-curado pelo `project-structure-curator` (sub-passo do `/brain-map rebuild`). Drift indica que rebuild nao rodou apos ultima mudanca, OU agente curator tem bug. Acao: rodar `/brain-map rebuild` e revalidar."

### V) Substrate filename — Principio do Output Unico AGENTS.md (v1.31.0+) — `--substrate-filename`

Enforcement do **Principio do Output Unico — AGENTS.md** (`_core/SUBSTRATE_FILENAME_PROTOCOL.md`): todo arquivo de instrucao gerado e `AGENTS.md` (real) + `CLAUDE.md` (symlink); nomear `CLAUDE.md` como output e anti-padrao (write-hole se executado, doc-drift se so prosa). Dois findings:

1. **Finding `substrate_filename_violation`** (severidade `critical`) — write-hole de codigo/procedimento:
   - **Plugin self (`--structural` tambem dispara):** varre o repo do plugin por qualquer `CLAUDE.md` que seja **arquivo regular** (nao symlink). Excecoes (allowlist): o `CLAUDE.md` raiz do plugin e `_core/CLAUDE.md` quando forem symlink (sao); copy-mode marcado.
   - **Corpos de agente write-enabled:** qualquer passo que faca `Write`/`Edit` num path literal terminando em `CLAUDE.md` no substrato gerado — EXCETO o padrao guard INV-3 ("Se D/CLAUDE.md e arquivo REAL ... NAO sobrescrever"). Flagra regressoes estilo brain-map Step 15 e prosa-que-define-agente (ex.: "Escreve apenas em {repo-root}/CLAUDE.md").
   - **Projeto materializado (sob `--materialized-claude-md`):** para cada location esperada (`{repo-root}`, `{slug}-brain/`, cada `{slug}-app/<sub>/`), assertar `readlink CLAUDE.md == AGENTS.md` OU (`metadata.yaml#substrate_filename_mode == copy` E 1a linha de `CLAUDE.md` == marker canonico de copy-mode — ver INV-6). Senao, violacao. Distingue o copy-mode sancionado de uma regressao.

2. **Finding `substrate_filename_doc_drift`** (severidade `medium`) — residuo de prosa/doc: varre `_core/`, `templates/`, `schemas/` e descricoes/corpos de `SKILL.md` por frases-padrao onde `CLAUDE.md` e nomeado como **output gerado** sem o qualificador adjacente "symlink" / "AGENTS.md real" / "(real)". Padroes: `CLAUDE.md de cada subpasta`, `CLAUDE.md de app`, `gera/regenera CLAUDE.md`, `cria {repo-root}/CLAUDE.md`, `{slug}-brain/CLAUDE.md`, `CLAUDE.md raiz do projeto`. **Allowlist (nao flagrar):** arquivos do proprio plugin (`CLAUDE.md` raiz, `_core/CLAUDE.md`), nomes de template/componente (`claude-md-generator`, `skills/claude-md/`, `claude-md-schema.md`, `templates/*claude-md*.md`), guards INV-3 pre-migracao, e mencoes a Principios Inviolaveis 17-19 / indice do plugin.

3. **Mensagem orientativa:** "O Principio do Output Unico (`_core/SUBSTRATE_FILENAME_PROTOCOL.md`) exige AGENTS.md real + CLAUDE.md symlink. Violacao de codigo (`substrate_filename_violation`) = corrigir o agente/passo para escrever AGENTS.md + ensure-symlink. Drift de prosa (`substrate_filename_doc_drift`) = reescrever o wording para 'AGENTS.md (com CLAUDE.md symlink)'."

### W) Familia transversal — arity/ordinal/chain drift (v1.48.0+) — `--transversal-family-audit`

Enforcement da **doutrina anti-ordinal** da familia transversal: prosa VIVA nunca carrega aridade literal ("triade", "trinca transversal", "quatro capacidades transversais") nem ordinais posicionais ("terceiro/quarto/quinto/sexto vertice", "Nth vertice") para a familia — porque cada insercao de um membro novo (o padrao historico: security -> devops -> data-vision -> compliance) faz esses literais driftarem em cascata. A referencia canonica e a **cadeia ordenada nomeada**, nao um ordinal.

**Cadeia canonica (literal unico de comparacao desta categoria — atualizar aqui na mesma release que inserir membro novo):**

```
/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security
```

Dois findings, varrendo docs VIVOS (`skills/`, `agents/`, `templates/` (v1.70.0+ — ver nota de escopo na Categoria AA), `_core/` EXCETO `ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md` e `PLUGIN_BRIEFING/parts/05-operacao-e-meta.md`; `AGENTS.md`, `README.md`, `GUIDE.md`). **ISENTOS** (historicos, congelados por `_core/BUMP_PROTOCOL.md` §4): secao-10, parts/05, `CHANGELOG.md`, `EVOLUTION.md`, `migrations/`:

1. **Finding `transversal_family_ordinal`** (severidade `medium`) — grep por: (a) `(triade|trinca)` a <= 40 chars de "transversal"; (b) `(terceiro|quarto|quinto|sexto)\s+vertice` e `\do?\s+vertice` referindo a familia; (c) `(quatro|cinco|seis|N)\s+capacidades transversais` (numeral + "capacidades transversais"). Correcao: substituir por "membro da familia transversal (apos /X, antes de /Y)" (forma de pertencimento) ou pela cadeia canonica literal (forma de enumeracao).

2. **Finding `transversal_family_chain_drift`** (severidade `high`) — grep por uma cadeia `/harness ->` que alcance `/security` **sem** conter `/data-vision` E `/devops` E `/compliance` no meio (regex: `harness` seguido de `system-planes` seguido de `security` na mesma frase/linha, sem `data-vision`, `devops` e `compliance` — os tres — entre eles). Isto pega cadeias-stale escritas antes das insercoes de devops (v1.44.0), data-vision (v1.46.0) e compliance (v1.68.0). Correcao: reescrever a cadeia para a canonica completa.

3. **Mensagem orientativa:** "A familia transversal usa **cadeia ordenada nomeada**, nunca ordinal/aridade — ordinais driftam quando um membro novo entra. Substituir por 'membro da familia transversal (apos /X, antes de /Y)' ou pela cadeia canonica `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`. Ver Categoria W + `_core/EMPIRICAL_PROTOCOL.md`."

Incluida em `--structural` e `--full`. Ao inserir um membro novo na familia (release futura), a cadeia canonica literal desta categoria e atualizada na MESMA release — a categoria e auto-mantida.

### X) Findings orfaos/fantasma — coerencia emissor↔definicao↔promessa (v1.65.0+) — `--orphan-findings`

**Generaliza a classe que o plugin consertava a mao a cada release** (o finding fantasma `architecture_vision_canonical_not_consulted` da v1.50.0; `brand_canonical_not_consulted`/`canonization_premature`/`gate_consolidation_unsynced` da v1.65.0): todo identificador de finding deve estar cabeado nas tres pontas — **EMITIDO** por um agente, **DEFINIDO** num schema, e (quando **PROMETIDO** em prosa) coerente. Ate v1.64.0 nao havia detector sistematico; cada release achava o proximo lote na mao. Esta categoria coleta o universo de findings e cruza os papeis.

**Coleta (o universo) — em DUAS direcoes, porque cada uma tem uma fonte confiavel diferente (v1.76.1+).**

**(A) O universo DECLARADO nao precisa de regex.** Ele e a uniao dos valores dos enums `category`/`findings` de `schemas/quality/*.md` + os enums de finding dos demais schemas. Le-se a lista; nao se adivinha. Esta direcao alimenta `finding_defined_not_emitted`.

**(B) O universo EMITIDO precisa de heuristica** — findings vivem em prosa de agente. O grep abaixo e a rede; **ela e deliberadamente larga, porque sufixo e a parte que drifta**:
```
grep -rhoE '\b[a-z][a-z0-9_]{4,}(_gap|_not_consulted|_unconsulted|_drift|_missing|_violation|_untriaged|_leakage|_leak|_mismatch|_unsynced|_unfulfilled|_suspect|_unabsorbed|_unaddressed|_desync|_bypass|_registration|_extraction|_failing|_unverifiable|_instrument|_as_pass|_key|_reason)\b' agents/ schemas/ skills/ | sort -u
```
> **Por que a lista cresceu (v1.76.1).** A rede anterior cobria 10 sufixos e era **cega** aos findings introduzidos depois — `additive_remediation_suspect`, `finding_unabsorbed`, `skip_counted_as_pass`, `red_never_seen_failing` nao casavam com nenhum deles. Um guard que nao ve o identificador nao o cruza, e a ausencia de finding vira sinal de saude. **A rede sera insuficiente de novo:** por isso a direcao (A) nao depende dela, e todo finding novo com sufixo inedito deve acrescentar o sufixo aqui na mesma release que o cria.

Para cada identificador, classificar a fonte por papel: EMITIDO (agente com prosa de deteccao / `finding \`X\``), DEFINIDO (enumerado num `schemas/**/*.md` — lista `category`/`findings`), PROMETIDO (nomeado em `skills/canonize/SKILL.md` ou prosa de doc/agente sem ser o emissor).

Quatro findings:

1. **`finding_promised_not_defined`** (severidade `high`) — identificador nomeado em skill/agente/doc, DEFINIDO em nenhum schema E EMITIDO por nenhum agente com regra real. Arquetipo da v1.50.0 (promessa sem enforcement). Correcao: implementar (definir + emitir) OU remover a promessa.

> **(v1.146.0+) A forma EXECUTAVEL desta categoria: `hooks/check_promised_definitions.py`.** Esta categoria e **instrucao de skill** — roda quando o operador lembra de invocar `/plugin-coherence-check`. O hook e a mesma pergunta, no **caminho de release** (`_core/BUMP_PROTOCOL.md` §6, `self-improve` principio 4), e sem depender de ninguem lembrar.
>
> **Ele nao substitui esta categoria — cobre um recorte dela.** O hook varre so os findings nomeados em **`_core/`**, com discriminador apertado (as tres formas com que o corpus nomeia um finding), e trata `hooks/` como produtor de primeira classe. A categoria continua sendo a rota **semantica**, mais larga e capaz de julgar contexto — inclusive as tres sub-categorias que o hook nao cobre (`finding_defined_not_emitted`, `finding_emitted_not_defined`, `finding_severity_inconsistent`).
>
> **Duas decisoes do hook que valem para quem ler esta categoria a mao.** *(a)* **Isencao historica:** catalogo de releases e tabela de Historico descrevem o **passado** — `empirical_alias_stub_missing` e `portal_dag_sync_drift` vivem so ali, e descrevem classes que o plugin removeu de proposito (v1.18.0 e v1.35.0); implementa-los seria **detector sobre universo vazio**. O conjunto isento e o que o `BUMP_PROTOCOL` §4 ja declara. *(b)* **O detector nao conta como produtor de si mesmo** — a docstring dele cita os dois isentos para explicar a isencao, e sem a exclusao esse texto os satisfazia: *um detector que se auto-satisfaz reporta verde sobre o proprio ponto cego*.
>
> **Contraprova historica:** rodado contra a v1.143.0 acusa **sete** (os cinco nascidos naquela release + dois anteriores); contra a v1.142.0, **dois**; contra a versao corrente, sai **calado**.
2. **`finding_defined_not_emitted`** (severidade `medium`) — enumerado num schema mas EMITIDO por nenhum agente/hook. Finding morto. Correcao: cabear o emissor OU amputar do schema.
3. **`finding_emitted_not_defined`** (severidade `medium`) — EMITIDO por agente mas ausente de todo schema. Nao-documentado. Correcao: registrar no schema de registro (ex.: `wave-review-schema` para os `*_canonical_not_consulted`).
   - **Precisao do teste de DEFINIDO (v1.76.1+): definido em ALGUM schema NAO basta.** Para finding emitido por um agente de relatorio (`wave-reviewer`, `spec-reviewer`, `impl-reviewer`, `portal-reviewer`, `qa-*`), a definicao tem de estar no **enum do schema que governa aquele relatorio**. Caso real que escapou por anos: `transversal_layer_gap` e emitido pelo `wave-reviewer` e estava definido em `schemas/modeling/per-lens/lens-21-schema.md` — um schema legitimo, mas **nao** o contrato que o consumidor do relatorio le. Quem lesse `wave-review-schema.md` inteiro nao saberia que o finding existe. Sub-finding: **`finding_defined_in_wrong_contract`** (severidade `medium`) — definido em schema que nao governa o emissor.
   - **Emissor sem schema de relatorio** (hoje: `portal-reviewer`, unico dos 7 relatorios de qualidade sem `schemas/quality/*-schema.md` proprio) e reportado como `finding_emitted_not_defined` com nota — a correcao e criar o schema, nao silenciar o finding.
4. **`finding_severity_inconsistent`** (severidade `high`) — o MESMO identificador declarado com severidades conflitantes (`critical`/`high`/`medium`/`low`) entre arquivos. Correcao: unificar pela regra de papel (consumo: primaria `critical` / secundaria `high` — ver Categoria W + `/canonize` §severidade por papel). Isenta comparacoes "analogo a `X`" que citam o finding vizinho sem redeclarar severidade.

**Isentos** (casam o regex mas nao sao diagnosticos): verificar contexto (`finding`/`severidade`/enumeracao de `category` por perto). Incluida em `--structural`/`--full`.

**Tres classes de isencao EXPLICITA (v1.76.1+).** A rede larga da direcao (B) so e util se o ruido for nomeado — um guard com mais falso positivo que achado e um guard que ninguem le. Medido ao ampliar a rede: 7 candidatos novos, **5 isentos pelas regras abaixo**.

1. **Nome de campo, nao de finding.** Identificador que aparece como chave YAML (`^\s*{nome}:`) e nao como finding em prosa. Ex.: `fallback_reason` (campo de `provenance`), casado pelo sufixo `_reason`. Teste: existe ocorrencia como chave de bloco YAML e nenhuma precedida de `finding`/`severidade`.
2. **Sub-finding sob categoria-pai.** Sub-diagnostico numerado que vive DENTRO de uma categoria enumerada, e por isso nao aparece no enum. Ex.: `antipattern_combination_unaddressed` e `premature_lens_unaddressed` sao 5.11.4/5.11.5 sob `lens_portal_compliance`. Teste: o `categories_explained` do schema governante descreve o pai e o agente numera o filho (`#### 5.x.y`). **Nao e isencao gratuita** — o pai tem de estar no enum.
3. **Referencia cruzada a finding de OUTRO relatorio.** Emissor cita, para orientar, um finding cujo dono e outro schema. Ex.: `wave-reviewer` mencionando `modeling_drift` (dono: `spec-review-schema`) e `stack_fidelity_gap` (dono: `impl-review-report-schema`). Teste: o identificador esta no enum de **algum** `schemas/quality/*.md` e o texto do emissor nao contem regra de deteccao propria para ele. Distingue-se de `finding_defined_in_wrong_contract` (onde o emissor **e** o dono e a definicao esta no schema errado).

### Y) Enums orfaos — coerencia valor↔writer↔reader (v1.65.0+) — `--orphan-enums`

**Generaliza a classe do `status: abandoned` que nenhum agente escrevia** (v1.51.0 G5) e do gate que cobrava `status: approved` fora do enum ADR `accepted | superseded | deprecated` (v1.65.0): todo valor de enum de status num schema vivo deve ser escrito por algum agente, e todo reader deve gateiar num valor DENTRO do enum. Alvos de alto valor: `schemas/gates/*` (ADR status), `schemas/sdd/task-schema` (status), `schemas/project/branch-manifest-schema` (status), `schemas/project/bug-log-schema` (root_cause).

Para cada enum-alvo, extrair os valores declarados (`status: a | b | c`) e cruzar contra writers (`grep "status: <valor>"` em `agents/`/`skills/`/`templates/` que ESCREVEM) e readers (prosa que gateia em `status: <valor>`).

Dois findings:

1. **`enum_reader_value_undefined`** (severidade `high`) — um reader (skill/agente) gateia numa condicao `status: <valor>` cujo `<valor>` NAO esta no enum declarado do schema. Caso ADR `approved` (fora de `accepted|superseded|deprecated`). Correcao: trocar o reader para o valor canonico do enum.
2. **`enum_value_no_writer`** (severidade `medium`) — valor declarado no enum que nenhum agente/template ESCREVE. Casos `abandoned` (v1.51.0), `implementing`/`propagating` do branch-manifest. Correcao: cabear o writer OU documentar/amputar. **Isenta** valores marcados no schema como "rotulos intermediarios opcionais".

Incluida em `--structural`/`--full`.

### Z) Reconciliacao archived ↔ abandoned (v1.65.0+) — incluida em `--structural`/`--full`

`agents/evolving/evolving-router.md` e `skills/track/SKILL.md` declaram o invariante: `branch-manifest.status: abandoned` ↔ `metadata.archived: true` sao dois representantes do MESMO fato; escrever um sem o outro e drift "detectavel por /plugin-coherence-check". A prosa prometia o guard — esta categoria o implementa (fecha o guard delegado, classe da Categoria X aplicada a si mesma).

**Finding `archived_abandoned_desync`** (severidade `high`, escopo projeto materializado) — em `metadata.yaml`, uma branch com `archived: true` cujo `branch-manifest.md#status != abandoned` (ou vice-versa). Correcao: reconciliar os dois representantes (`/track --mark-archived` os escreve atomicamente).

### AA) Roster transversal — fiacao briefing→SDD→impl (v1.70.0+) — `--transversal-roster-audit`

**A categoria que fecha a causa-raiz da classe "capacidade transversal cabeada pela metade".** A Categoria W audita a **frase** (a cadeia canonica nomeada); esta audita o **encanamento**. A evidencia que a motivou: a v1.68.0 inseriu `/compliance` na familia, atualizou corretamente o literal da W, cabeou briefing → modelagem → impl — e **pulou silenciosamente quatro superficies** (o binding de SDD, a categoria do spec-review, o enum de fidelidade do impl-review, o canal claude-md, o gate de launch e o enum do branch-manifest). Nada detectou, porque nenhuma categoria mede se um membro da familia esta cabeado ponta a ponta. Enquanto a fiacao for mantida a mao, arquivo por arquivo, a proxima insercao repete o padrao.

**A matriz-roster canonica (literal unico de comparacao desta categoria — atualizar aqui na MESMA release que inserir membro novo, exatamente como a cadeia da Categoria W):**

| capability | SDD binding | linha §4.3 do `sdd-slice` | topico no `spec-review-schema` | rota no `impl-orchestrator` | finding no enum do `impl-review-report-schema` | canal claude-md (filtro + template §6.1) | gate de `/readiness launch` | enum do `branch-manifest-schema` | finding §5.12 do `wave-reviewer` |
|---|---|---|---|---|---|---|---|---|---|
| security | `transversal_bindings.security` | sim | sim | rota de seguranca | `security_fidelity_gap` | sim | `launch_security_p0_open` | sim | `security_canonical_not_consulted` |
| system-planes | `transversal_bindings.system_planes` | sim | sim | rota de sistema | `system_planes_fidelity_gap` | sim | — (n/a) | sim | `system_planes_canonical_not_consulted` |
| data-vision | `transversal_bindings.data_vision` | sim | sim | rota de dados | `data_vision_fidelity_gap` | sim | — (n/a) | sim | `data_vision_canonical_not_consulted` |
| harness | `transversal_bindings.harness` | sim | sim | rota agentica | `harness_fidelity_gap` | sim | eval thresholds | sim | `harness_canonical_not_consulted` |
| devops | `devops_outline` + flag `devops_required` | sim | sim | rota de entrega | `devops_fidelity_gap` + `deployment_gate_fidelity_gap` | sim | `launch_devops_ladder_pending` | sim | `devops_canonical_not_consulted` |
| compliance | `transversal_bindings.compliance` | sim | sim | rota regulatoria | `compliance_fidelity_gap` | sim | `launch_compliance_p0_open` + `launch_compliance_obligation_unowned` | sim | `compliance_canonical_not_consulted` |

Colunas = as superficies de fiacao obrigatorias de um posture designer. Celula `sim`/nome = a fiacao deve existir no arquivo dono daquela coluna; `—` = deliberadamente n/a (o motivo vive na linha da capability na doutrina, nao aqui). A matriz cobre apenas os **posture designers da cadeia** — capacidades `non_binding_upstream` (architecture-vision, solution-design, component-orchestration), derivadas (design-system), de rodada datada (tribunais, council, completeness-audit) e o product-vision tem contratos proprios e **nao entram**, por desenho.

> **Exclusao declarada — `ontology` (v1.127.0+).** O registro de ontologia **nao entra na matriz**, e a razao e a natureza dele: ele nao e um *posture designer* (nao decide postura sobre o produto) e nao e rodada datada — e um **registro MULTI-ESCRITOR e INCREMENTAL** de vocabulario, escrito pelo `product-vision-writer` e pelo `briefing-ingest` no ato de nomear. As colunas da matriz pressupoem uma capacidade com **um** escritor e um momento de materializacao; aplica-las aqui cobraria fiacao que nao faz sentido (nao ha `ontology_fidelity_gap` porque a implementacao nao *materializa* vocabulario — ela **usa**). A fiacao dele e outra e vive nos seus proprios donos: registro B do `/canonize`, `ontology_canonical_not_consulted` no `wave-reviewer` §5.12, `bare_ambiguous_term` no `spec-reviewer` §5.6 e `ontology_absent_with_surface` no `/readiness briefing`. *A exclusao esta declarada aqui porque o finding 2 audita nos dois sentidos — uma capability sem linha e sem exclusao registrada dispara `transversal_roster_drift`, e com razao.*

> **Exclusao declarada — `benchmark` (v1.129.0+).** O Competitive Benchmarking **nao entra na matriz** pela mesma fronteira que ja exclui os tribunais e o `completeness-audit`: ele nao e um *posture designer* — nao decide postura **sobre o produto**, ele **investiga terceiros** e materializa **rodadas datadas imutaveis** com `non_binding_upstream: true`. As colunas da matriz (pre-gate proprio, `{topic}_fidelity_gap` no impl-side, dominio applicability-gated, `refresh` que reconcilia in-place) pressupoem uma capacidade que **projeta postura e e implementada**; nenhuma se aplica a um dossie de mercado — nao ha `benchmark_fidelity_gap` porque a implementacao nao **materializa** concorrente, e nao ha `refresh` porque uma observacao datada nao se reconcilia: ela se **re-observa** numa rodada nova. A fiacao dele vive nos seus proprios donos: registro B do `/canonize`, `benchmark_canonical_not_consulted` no `wave-reviewer` §5.12, as regras de fonte no `schemas/core/benchmark-artifact-schema.md` e `benchmark_absent_with_surface` no `/readiness briefing`.

> **Exclusao declarada — `stack_strategy` (v1.130.0+).** O Stack Decision Dossier **nao entra na matriz** pela mesma fronteira: ele nao e um *posture designer* — nao projeta postura sobre o produto, ele **instrui uma decisao que e de outro** (os gates). Nao ha `stack_strategy_fidelity_gap` no impl-side porque **o que a implementacao obedece e o ADR do Stack Gate**, nao o dossie; cobrar fidelidade ao dossie inverteria a autoridade e faria a implementacao responder a uma camada explicitamente `non_binding_upstream`. Nao ha `refresh` in-place porque os dossies sao rodadas datadas com afirmacoes que **envelhecem** — reconciliar seria reescrever a data. A fiacao dele vive nos donos proprios: registro B do `/canonize`, `stack_strategy_canonical_not_consulted` (`high`) **nos dois gates** — o unico finding de consumo do plugin que mora num gate e nao num revisor, porque e la que a materia congela —, as regras de premissa e seam no `schemas/core/stack-strategy-artifact-schema.md`, e `stack_strategy_absent_before_gate` no `/readiness`.

> **Exclusao declarada — `launch_strategy` (v1.131.0+).** O Launch & Evolution Map **nao entra na matriz**, e aqui a razao e a mais interessante das tres: ele **nao projeta postura nem investiga** — ele **recorta**, e o recorte e uma decisao do operador que a capacidade so instrui (por isso a sintese entrega **2-3 propostas e para**, nunca uma: *apresentar um recorte unico transforma uma decisao de produto em fato consumado*). Nao ha `launch_strategy_fidelity_gap` no impl-side porque o que a implementacao obedece e o **delivery cut do SDD**, que vem depois dos gates e **herda** o incremento — cobrar fidelidade ao mapa duplicaria uma cobranca que ja existe uma camada abaixo, e sobre um artefato explicitamente `non_binding_upstream`. Nao ha `refresh` in-place porque o `_launch-map.md` e **versionado por `map_revision`** com `supersedes` e human-gate, nao reconciliado. A fiacao dele e, das tres, a **mais forte**, e vive nos donos proprios: registro B do `/canonize`, `deferred_capability_without_seam` (`high`) e `seam_unbuilt_in_launch` (`high`) nas **lentes e nos revisores**, as regras de seam no `schemas/core/launch-strategy-artifact-schema.md`, e `launch_map_absent_with_deferral` no `/readiness`. *E o unico dos tres que governa o downstream — e governa cobrando coerencia, nunca congelando escopo.*

> **Exclusao declarada — `readiness` (v1.134.0+).** O `core/readiness/` **nao entra na matriz** por uma razao de categoria, nao de grau: ele **nao e uma capacidade de postura sobre o produto** — e o registro de uma **avaliacao do processo**. Nao ha `readiness_fidelity_gap` no impl-side porque nao existe nada a implementar com fidelidade: o artefato mede se o projeto pode avancar, e a implementacao nao materializa prontidao. Nao ha `{topic}_canonical_not_consulted` porque ele e o **unico tema de `core/` com `pointed_from_briefing: false` permanente ao lado do `design-system`** — ele nunca e canonizado, logo nao ha canonizacao a consultar. E nao ha `refresh` porque as rodadas sao medicoes datadas: uma medicao nao se reconcilia, se **refaz**. A fiacao dele vive na propria skill (o registro de dimensoes por escopo, que **e** o denominador), no `schemas/core/readiness-artifact-schema.md` (a regra do divisor) e no `readiness_distillation_absent` que ela emite sobre si mesma. *Ele entra na tabela do `/canonize` com destino NENHUM justamente para que a excecao seja declarada — porque a Categoria AC audita nos dois sentidos.*

> **Exclusao declarada — o canal de decisao transversal de lente (v1.140.0+).** A setima linha do §4.3 **nao ganha linha nesta matriz**, e a razao e que ela nao e uma *capability*: e uma **fonte nova dentro de um canal que ja existe**. As seis linhas da matriz sao **posture designers** — cada uma tem pasta `core/`, `canonical_topic`, skill propria, agente proprio e as nove colunas de fiacao. A decisao transversal de lente nao tem nenhum desses: ela nasce dentro das 32 lentes, que ja tem a fiacao delas, e desce pelo `transversal_bindings` que ja existe.
>
> A fiacao propria dela sao quatro pontos: o bloco §2.6 do `lens-output-schema`, a familia `decision_refs` + EdgeType `decision_ref`, o sub-bloco `lens_decisions` no `slice-spec-schema` §13, e o setimo bullet do §5.12 do `spec-reviewer`. *Ela entra aqui como exclusao declarada porque a coluna 2 desta matriz se chama literalmente "linha §4.3 do sdd-slice" — uma linha nova naquela tabela sem contraparte aqui dispararia `transversal_roster_drift`, com razao.*

> **Exclusao declarada — o gate estrutural de superficie (v1.144.0+).** A flag `frontend_required` e o finding `surface_lens_unanchored` **nao ganham linha nesta matriz**, e a razao e a mesma que exclui o canal de decisao transversal de lente, um degrau adiante: isto **nao e uma capability** — nao ha `core/frontend/`, nao ha `canonical_topic`, nao ha posture designer. E um **gate sobre a fatia**, ancorado num booleano que a propria spec declara.
>
> A fiacao propria dele sao seis pontos, e cada um tem dono nomeado: a flag na regra 11 do `slice-spec-schema` **e no `task_flag_matrix` do `delivery-cut-schema`** (paridade entre irmaos); a terceira rota do `frontend_profile` na regra 15; a exigencia de ancora de superficie na regra 22; a rota 2 de deteccao no `sdd-slice` §4.2; os findings `frontend_required_undeclared` e `surface_lens_unanchored` no `spec-reviewer` §5.11.1/§5.11.2 + enum do `spec-review-schema`; e o `surface_coverage_index` na projecao (`graph-snapshot-schema`), alimentado pela aresta que o `frontend_profile.anchor_to[]` passou a produzir no motor.
>
> *Uma linha nova na matriz sem contraparte de `core/` produziria `transversal_wiring_gap` em oito das dez colunas — um `high` permanente cuja cura nao existe, que e a forma mais barata de treinar o operador a ignorar a categoria.* A exclusao esta escrita, e nao inferida do silencio, porque o defeito que esta release fecha nasceu exatamente de um descarte que ninguem declarou.

> **Exclusao declarada — `delivery-decompose` (v1.138.0+).** A Decomposicao de Entrega **nao entra na matriz** porque ela nao e uma capacidade transversal de briefing: e um **passo da pipeline SDD**, como o `sdd-substrate` e o `sdd-slice`, e nenhum deles esta na matriz. Ela nao materializa em `core/` (o artefato vive em `{brain}/sdd/_decomposition/`, dentro do Brain e track-scoped), logo nao tem `canonical_topic`, nao tem linha na tabela do `/canonize` e nao pode ter `{topic}_canonical_not_consulted`. **A fiacao dela e de pipeline, nao de canonizacao**, e vive nos donos proprios: o gate no `/spec` (que bloqueia fatia fora do mapa), o consumo em `sdd-slice` §0.5, a Rota A do `coverage_gaps` no `spec-reviewer` §5.1, `deliveries_expected` derivado pelo `brain-map`, a condicao de go-live no `/status`, e `delivery_decomposition_absent` no `/readiness sdd`.

Dois findings, varrendo os arquivos donos de cada coluna:

1. **Finding `transversal_wiring_gap`** (severidade `high`; **`critical`** quando a superficie ausente e o **SDD binding** ou o **enum de fidelidade** — as duas que produziram o defeito da v1.68.0, porque sao as que fazem a obrigacao chegar *antes* do codigo em vez de depois) — uma celula da matriz cuja fiacao nao existe no arquivo dono. Deteccao: para cada linha, grep do identificador da celula no arquivo da coluna (ex.: `compliance` no bloco `transversal_bindings` de `schemas/sdd/slice-spec-schema.md`; `compliance_fidelity_gap` no enum de `schemas/quality/impl-review-report-schema.md`; `compliance` no filtro de `canonical_topic` de `agents/transversal/claude-md-generator.md`). Correcao: cabear a superficie ausente.

2. **Finding `transversal_roster_drift`** (severidade `high`) — divergencia entre a matriz e a realidade, nos **dois sentidos**: (a) uma capability que existe como posture designer da cadeia (presente no literal da Categoria W, nas pastas de nome fixo de `_core/CORE_FOLDER_PROTOCOL.md` e no enum de `branch-manifest-schema`) mas **nao tem linha** aqui; (b) uma linha aqui cuja capability nao existe mais ou cuja celula nomeia um identificador que o arquivo dono nao reconhece. Correcao: atualizar a matriz (a) ou a fiacao (b) — a categoria nao decide qual lado esta certo, ela expõe a divergencia.

3. **Mensagem orientativa:** "Inserir um membro na familia transversal exige **duas** atualizacoes auto-mantidas na mesma release: a cadeia literal da Categoria W (a frase) e a matriz-roster da Categoria AA (o encanamento). A W sozinha aprova uma capacidade cabeada pela metade — foi o que aconteceu na v1.68.0. Percorrer a matriz coluna a coluna antes de fechar a release."

Incluida em `--structural` e `--full`. **Auto-mantida**: a release que insere um membro atualiza a matriz na MESMA release; como o finding 2 audita nos dois sentidos, esquecer qualquer um dos lados dispara.

> **Nota de escopo (v1.70.0+):** a Categoria W passa a varrer tambem `templates/` — a violacao de cadeia que escapou ate v1.69.0 (`templates/core/architecture-vision-root.md`, cadeia de tres membros) sobreviveu porque `templates/` estava fora do escopo de varredura, nao porque a regra faltava.

### Categoria AC — Registro unico de canonical topic (v1.90.0+)

Audita a derivacao dos **tres registros** de topico canonizavel, que ate a v1.89.0 nao se derivavam uns dos outros e divergiam em cinco pontos — com **apenas um dos cinco declarado**:

- **A (schemas):** cada `canonical_topic` declarado em `schemas/core/*-artifact-schema.md`.
- **B (a FONTE):** a tabela "Canonical topics suportados" de `skills/canonize/SKILL.md`.
- **C (findings):** as constantes `*_canonical_not_consulted` em `agents/` e `skills/` — o que efetivamente **cobra** uma lente que ignorou o substrato.

| Verificacao | Finding |
|---|---|
| todo `canonical_topic` de schema esta em B, **ou** tem exclusao declarada com razao | `canonical_topic_unregistered` (`high`) |
| todo topico de B tem finding em C, **ou** declara que nao tem (com a razao) | `canonical_topic_without_finding` (`medium`) |
| todo finding de C corresponde a um topico de B | `orphan_consumption_finding` (`medium`) |
| o nome do finding deriva de `{topic}_canonical_not_consulted`, **ou** a tabela o declara explicitamente | `finding_name_underivable` (`medium`) |

**O quarto e o que estava mudo.** Tres topicos tem nome de finding que **nao deriva**: `brand_identity` → `brand_*`, `devops_architecture` → `devops_*`, `harness_design` → `harness_*` — porque o finding foi batizado a partir do nome da **capacidade** e o topico, do nome do **conteudo**. Qualquer codigo ou agente que construa o nome pela regra erra nesses tres, e errava **sem sinal**.

**O contraexemplo prova que o problema e de disciplina, nao de dificuldade.** `design_system` esta fora da tabela **de proposito**, com a razao escrita e ate a mensagem de bloqueio redigida. E exatamente o tratamento que os outros quatro pontos de divergencia nao receberam.

Incluida em `--structural` e `--full`.

### Categoria AB — Fronteira de invocacao (v1.88.0+)

Audita `_core/AGENT_INVOCATION_BOUNDARY.md`: **nenhum documento de `agents/` pode conter, como passo do proprio fluxo, uma instrucao que um subagente e estruturalmente incapaz de executar.**

As tres formas, todas com o mesmo modo de falha — o agente termina com sucesso, reporta sucesso, e o passo nao aconteceu:

| Forma | Deteccao (em `agents/**/*.md`) | Finding |
|---|---|---|
| suspender para humano | `human-gate bloqueante` **no imperativo do fluxo** (numerado, "Apresentar ao operador...") | `agent_declares_human_gate` (`high`) |
| invocar outro subagente | "invocar o agente `X`" / "aciona o agente `X`" | `agent_invokes_agent` (`high`) |
| resolver slash command | invocacao de `/comando` como passo do fluxo | `agent_invokes_slash` (`medium`) |
| **mencionar portao sem dono** (v1.101.0+) | `human-gate` / `aprovacao do operador` / `decisao do usuario` no **descritivo**, **sem** o bloco `> **Fronteira de invocacao...**` nem referencia a `_core/AGENT_INVOCATION_BOUNDARY.md` | `agent_human_stop_without_contract` (`medium`) |

> **O simetrico do `agent_declares_human_gate`, e o que sobrou depois da limpeza da v1.88.0.** A mencao descritiva e **permitida e desejavel** — o proibido e o imperativo. Mas *"human-gate obrigatorio"* numa lista de principios, sem uma frase dizendo **de quem** e o portao, e indistinguivel de uma ordem para quem executa. Cura: uma frase.
>
> **A medida que o motivou:** a v1.88.0 alcancou **48 de 88** agentes, e os 40 restantes nao eram resto aleatorio — entre eles, **os quatro portoes, o `git-ops`, o `migrate-project` e o `self-improve`**: exatamente os que existem para decidir. *Uma correcao aplicada onde e barata e omitida onde e cara nao e cobertura parcial — e a parte que menos importa.* A v1.101.0 fecha os sete; o lint impede que a lacuna volte.

**O que NAO e finding.** Referencia **descritiva** e permitida e desejavel: *"a skill apresenta o preview ao operador"*, *"o orquestrador roda `/brain-map rebuild` apos o retorno"*, *"este portao vive no passo 1 da skill"*. O proibido e o **imperativo endereçado ao agente**. A distincao e a mesma que separa documentar uma fronteira de atravessa-la.

**Severidade do primeiro e a mais alta das tres por uma razao de modo de falha:** invocar outro agente falha de modo **detectavel** por quem procure o efeito; suspender para um humano falha de modo **invisivel**, porque o agente **segue e grava** — o artefato e materializado sem que o operador tenha visto o que seria gravado, e a gravacao bem-sucedida nao sinaliza nada.

**Escopo:** `agents/**/*.md`. Skills sao o lugar CERTO dessas instrucoes e nao entram na varredura.

Incluida em `--structural` e `--full`.

### Estrutura do relatorio estrutural

```yaml
plugin_structural_audit:
  ran_at: "{ISO-8601}"
  plugin_version: "{semver}"
  artifacts_scanned:
    skills: integer
    agents: integer
    schemas: integer
    templates: integer
    migrations: integer
    core_files: integer
  findings:
    skill_references_missing_agent: []
    agent_references_missing_schema: []
    agent_references_missing_core: []
    template_orphan: []
    schema_orphan: []
    agent_orphan: []
    migration_not_indexed: []
    index_references_missing_migration: []
    core_file_missing: []
    core_file_unexpected: []
    cohesive_set_frontmatter_violation: []
    cohesive_set_missing_sibling: []
    materialized_impact_unfulfilled: []          # NOVO em v1.3.2
    migration_without_changelog_entry: []        # NOVO em v1.3.2
    chain_continuity_break: []                   # NOVO em v1.5.0
    migration_without_trigger: []                # NOVO em v1.5.0
    migration_count_mismatch: []                 # NOVO em v1.5.0
    strategic_mapping_in_legacy_path: []         # NOVO em v1.19.0 (Categoria Q — esquema pre-v1.19.0)
    strategic_mapping_in_core_aggregator_path: []  # NOVO em v1.20.0 (Categoria Q — esquema v1.19.0)
    strategic_mapping_schema_drift_v200: []      # NOVO em v1.20.0 (Categoria Q reflexivo)
    strategic_mapping_agnose_violation: []       # NOVO em v1.24.0 (Categoria Q — 5 invariantes da agnose)
    strategic_mapping_canonization_attempted: []  # NOVO em v1.24.0 (Categoria Q — viola Invariante 1)
    protocol_skill_contract_drift: []            # NOVO em v1.24.0 — skills com non_user_invocable: true que ganharam argument-hint ou tools de escrita
    lens_21_missing_protocol_skills_consultation: []  # NOVO em v1.24.0 — lens-21 que nao declara consulta a harness-9-dimensions/agent-evaluation-protocol
    plugin_version_marker_drift: []              # NOVO em v1.25.0 (Categoria R — version-marker-audit)
    orphan_skill_marker: []                      # NOVO em v1.25.0 (Categoria S — orphan-skills)
    migration_file_orphan: []                    # NOVO em v1.25.0 (Categoria T — migration-index-audit)
    migration_index_orphan: []                   # NOVO em v1.25.0 (Categoria T — migration-index-audit)
    materialized_claude_md_drift: []             # NOVO em v1.25.0 (Categoria U — materialized-claude-md)
    substrate_filename_violation: []             # NOVO em v1.31.0 (Categoria V — substrate-filename; write-hole, severidade critical)
    substrate_filename_doc_drift: []             # NOVO em v1.31.0 (Categoria V — substrate-filename; residuo de prosa, severidade medium)
    tdd_edd_duplication: []                      # NOVO em v1.25.0 (Categoria B — wave-reviewer cross-lens Lens 8/Lens 21)
    transversal_family_ordinal: []               # NOVO em v1.48.0 (Categoria W — transversal-family-audit; ordinal/aridade, severidade medium)
    transversal_family_chain_drift: []           # NOVO em v1.48.0 (Categoria W — transversal-family-audit; cadeia sem data-vision+devops, severidade high)
    finding_promised_not_defined: []             # NOVO em v1.65.0 (Categoria X — orphan-findings; promessa sem enforcement, high)
    finding_defined_not_emitted: []              # NOVO em v1.65.0 (Categoria X — orphan-findings; finding morto, medium)
    finding_emitted_not_defined: []              # NOVO em v1.65.0 (Categoria X — orphan-findings; nao-documentado, medium)
    finding_severity_inconsistent: []            # NOVO em v1.65.0 (Categoria X — orphan-findings; severidade conflitante, high)
    enum_reader_value_undefined: []              # NOVO em v1.65.0 (Categoria Y — orphan-enums; reader fora do enum, high)
    enum_value_no_writer: []                     # NOVO em v1.65.0 (Categoria Y — orphan-enums; valor sem writer, medium)
    archived_abandoned_desync: []                # NOVO em v1.65.0 (Categoria Z — reconciliacao archived<->abandoned, high)
    strategic_mapping_frontmatter_drift: []      # NOVO em v1.65.1 (Categoria Q.7 — conformidade estrutural SM, medium)
    strategic_mapping_canonical_topic_missing: []  # NOVO em v1.65.1 (Categoria Q.7, high)
    strategic_mapping_definitions_count_mismatch: []  # NOVO em v1.65.1 (Categoria Q.7, low)
    strategic_definition_title_mismatch: []      # NOVO em v1.65.1 (Categoria Q.7, medium)
    strategic_definition_slug_mismatch: []       # NOVO em v1.65.1 (Categoria Q.7, medium)
    council_index_missing: []                    # NOVO em v1.65.1 (Categoria P.4 — estrutura de rodada council, high)
    council_archetype_missing: []                # NOVO em v1.65.1 (Categoria P.4, critical)
    council_panorama_missing: []                 # NOVO em v1.65.1 (Categoria P.4, medium)
    tribunal_target_missing: []                  # NOVO em v1.65.1 (Categoria P.4 — estrutura de rodada tribunal, high)
    tribunal_roster_missing: []                  # NOVO em v1.65.1 (Categoria P.4, high)
    tribunal_verdict_missing: []                 # NOVO em v1.65.1 (Categoria P.4, medium)
    core_refresh_pending_merge_desync: []        # NOVO em v1.66.0 (Categoria P — Evolving 360, refresh de branch nao-reconciliado, high)
    branch_canonization_desync: []               # NOVO em v1.69.0 (Categoria P — Canonize 360, apontamento de branch nao-reconciliado no fecho, high)
    transversal_wiring_gap: []                   # NOVO em v1.70.0 (Categoria AA — superficie de fiacao ausente para um membro da familia; high, critical no SDD binding / enum de fidelidade)
    transversal_roster_drift: []                 # NOVO em v1.70.0 (Categoria AA — matriz-roster x realidade divergem, nos dois sentidos; high)
    compliance_obligation_untagged: []           # NOVO em v1.70.0 (Categoria P.5 — obrigacao sem [declarado|foresight, P0/P1/P2] em core/compliance/, medium)
    compliance_global_missing: []                # NOVO em v1.70.0 (Categoria P.5 — global obrigatorio ausente em enrich, medium)
    compliance_obligation_register_missing: []   # NOVO em v1.70.0 (Categoria P.5 — _obligation-register.md ausente em enrich, high)
    agent_declares_human_gate: []                # NOVO em v1.88.0 (Categoria AB — portao humano no fluxo de um subagente; high — falha INVISIVEL: o agente segue e grava)
    agent_invokes_agent: []                      # NOVO em v1.88.0 (Categoria AB — subagente instruido a acionar subagente; high)
    agent_invokes_slash: []                      # NOVO em v1.88.0 (Categoria AB — subagente instruido a resolver slash command; medium)
    agent_human_stop_without_contract: []        # NOVO em v1.101.0 (Categoria AB — portao humano mencionado no descritivo sem declarar de quem ele e; medium)
    schema_null_without_fixture: []              # NOVO em v1.107.0 (Categoria AF — campo `| null` lido pelo motor sem fixture com literal nulo; BLOQUEIA o bump)
    migration_form_uncanonical: []               # NOVO em v1.109.0 (Categoria G — migracao NOVA fora da forma canonica; BLOQUEIA o bump)
    migration_form_legacy: []                    # NOVO em v1.109.0 (Categoria G — migracao historica fora da forma; info, com contagem por forma)
    migration_steps_unreadable: []               # NOVO em v1.109.0 (Categoria G — nenhuma das 9 rubricas casa; high — zero passos e indistinguivel de 'nao requer acao')
    migration_type_undeclared: []                # NOVO em v1.109.0 (Categoria G — sem `migration_type`; medium)
    schema_form_without_fixture: []              # NOVO em v1.107.0 (Categoria AF — o schema descreve uma forma e o motor resolve outra, sem fixture das duas; high)
    canonical_topic_unregistered: []             # NOVO em v1.90.0 (Categoria AC — topico de schema fora da tabela-fonte; high)
    canonical_topic_without_finding: []          # NOVO em v1.90.0 (Categoria AC — topico registrado sem finding de consumo; medium)
    orphan_consumption_finding: []               # NOVO em v1.90.0 (Categoria AC — finding sem topico correspondente; medium)
    finding_name_underivable: []                 # NOVO em v1.90.0 (Categoria AC — nome que nao deriva e nao e declarado; medium)
  totals:
    by_category: { ... }
    critical: integer
    high: integer
    medium: integer
  overall_assessment: "estrutura_integra | divergencias_menores | divergencias_criticas"
  recommended_actions: []
```



### Categoria AD — `related_lenses[]` vs a matriz de consumo (v1.94.0+)

Cada catalogo applicability-gated (`security-domains`, `data-vision-domains`, `compliance-domains`, `devops-delivery-domains`) publica uma **Matriz Domain x Lente consumidora**, e os schemas correspondentes declaram um **minimo** de `related_lenses[]`. **O minimo virou o valor**: preenche-se as duas lentes exigidas e para-se ali.

**Cumprir o minimo afirma um consumo que a propria taxonomia nega** — o artefato diz que duas lentes o consomem enquanto a matriz, no mesmo repositorio, lista sete. E a consequencia e exatamente o que o campo existia para evitar: o `briefing-ingest` le `related_lenses[]` para anunciar **quais lentes sao afetadas** por uma canonizacao, e anuncia duas onde deveria anunciar sete. **As cinco restantes nao sabem que ha substrato novo, e nenhuma delas sabe que perdeu alguma coisa.**

**Finding `related_lenses_below_matrix`** (severidade `medium`): lente marcada na linha do dominio (`●` ou `◐`) e ausente de `related_lenses[]` **sem** entrada correspondente em `related_lenses_exceptions[]`.

**Contraprova obrigatoria da categoria:** um doc cujo `related_lenses[]` **cobre** a linha inteira nao acusa nada. Sem ela, a verificacao passaria com um detector que acusasse todo doc.



### Categoria G estendida — a forma do documento de migracao (v1.109.0+)

Tres findings novos, com severidades deliberadamente diferentes:

| Finding | Severidade | Regra |
|---|---|---|
| `migration_form_uncanonical` | **BLOQUEIA o bump** | migracao **NOVA** (a que esta sendo criada nesta release) sem `## Passos` e sem frontmatter YAML |
| `migration_form_legacy` | `info` | migracao **historica** fora da forma canonica — reportada com a contagem por forma, nunca bloqueante |
| `migration_steps_unreadable` | `high` | migracao cuja rubrica de passos **nenhuma** das 9 formas reconhecidas casa |

**Por que so a NOVA bloqueia.** O corpus tem **9 formas distintas em 123 arquivos**, e a forma **oscilou 26 vezes** ao longo da historia — inclusive com dois retornos completos ao ingles depois de blocos em portugues. **Nao e "antigo contra novo"**: e deriva acumulada. Bloquear retroativamente exigiria reescrever ~106 documentos historicos que ninguem vai reler, trocando risco real por conformidade cosmetica. Bloquear a **proxima** custa uma linha e impede que a deriva volte a crescer.

**Por que `migration_steps_unreadable` e `high` e nao `info`.** Um leitor mecanico que nao encontra rubrica le **zero passos** — que e **indistinguivel de "esta migracao nao requer acao"**. E a assinatura exata do `_core/EMPTY_EXTRACTION_INVARIANT.md`, aplicada ao proprio corpus de migracoes do plugin: a forma mais perigosa de vazio e a que se parece com conformidade.

**Medido antes da correcao:** `## Migration Steps` — a unica rubrica que a capacidade lia por nome — existia em **29 de 123 (23,5%)**; e **36 arquivos** (v1.71.0 a v1.105.0) haviam **perdido o frontmatter**, com **zero** deles contendo `rollback_supported` em lugar nenhum. O gate de rollback nao falhava ruidosamente: ele **nao encontrava `false` e portanto nao bloqueava**. Falha **aberta**.

**Sub-finding `migration_type_undeclared`** (`medium`): migracao sem `migration_type: regenerative | transformational`. Sem ele, o colapso de cadeias contiguas regenerativas nao pode ser derivado por maquina — hoje **110 dos 123** nao declaram natureza alguma, e os 13 que declaram usam **tres grafias diferentes** dentro de parenteses num campo de texto livre.

### Categoria AG — o campo com leitor e sem escritor (v1.121.0+) — `--orphan-fields`

Audita `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md`. **E a terceira aresta do mesmo triangulo**: a Categoria X (`--orphan-findings`) cruza identificadores de finding pelos tres papeis, a Categoria Y (`--orphan-enums`) cruza valores de enum por writer/reader, e esta cruza **campos**.

**A regra.** Todo campo estruturado tem quatro papeis rastreaveis: **declarado** (`schemas/`), **lido** (detector, dimensao de gate, revisor, motor), **escrito** (agente, skill, motor), **backfilled** (migracao, quando o corpus anterior precisa dele). O detector cruza os quatro.

| Finding | Severidade | O que pega |
|---|---|---|
| `field_read_not_written` | `high` | **o caso canonico** — o campo tem consumidor nomeado e nenhum produtor. O detector roda sobre conjunto vazio e reporta verde, em qualquer projeto, para sempre. |
| `field_written_not_read` | `medium` | o inverso: o produtor gasta trabalho que ninguem consome. |
| `field_declared_no_role` | `medium` | declarado no schema e sem nenhum dos dois — candidato a remocao ou a cabeamento. |

**O recorte que torna o lint executavel** (mesma disciplina do "que o motor le" da Categoria AF): so entram campos que **algum artefato do plugin NOMEIA** fora do schema que os declara — isto e, campos com pelo menos um papel alem de "declarado". Cobrar produtor de todo campo de todo schema seria ruido; cobrar dos que ja tem leitor e uma lista finita e verificavel.

**Cinco instancias medidas**, todas com a mesma assinatura, e o plugin **ja tinha nomeado a classe** antes de cada uma delas:

| Campo | Leitores | Escritores | No corpus |
|---|---|---|---|
| `residual_risks[].verification_state` | 1 dimensao de gate + 1 detector `high` | **0** | **0 de 173** decisoes congeladas |
| `absence_checked_against` | `absence_claim_contradicted` (`high`) | **0** | — |
| `suggested_actions[].owner_phase` | 3 skills, 2 schemas | **0** no motor | **0** num projeto 21 versoes depois |
| `supersedes` / `invalidates` | catalogo de EdgeTypes do motor | **0** capacidades | so via `manual_edges[]` a mao |
| `reviews/impl/{task-id}.md` | dimensao 7 do `/readiness launch` | contrato existe; **ausencia nunca penalizada** | 0 relatorios / 255 tasks |

**Sub-finding `detector_on_empty_universe`** (`medium`): detector cujo campo-alvo tem **zero ocorrencias no corpus do plugin** (fixtures do self-test incluidas). Nao e prova de que o campo esta orfao num projeto — e prova de que **o proprio plugin nunca exercitou o caminho**, e um detector que nunca disparou em teste nenhum e um detector cuja severidade e uma hipotese.

Incluida em `--structural` e `--full`.

### Categoria AF — o fixture deriva do CODIGO, nao do SCHEMA (v1.107.0+)

Audita `_core/SCHEMA_FIXTURE_INVARIANT.md`. Finding **`schema_null_without_fixture`** (**bloqueia o bump**).

**A regra:** para todo campo declarado `| null` nos `schemas/` **que o motor le** — isto e, presente no vocabulario fechado de `parse_frontmatter`, de `parse_core_header`, ou nas sub-chaves conhecidas de `_list_of_maps` —, existe ao menos um fixture de self-test que lhe atribui um literal nulo (`null`, `~`, `none`, em qualquer caixa).

**O recorte "que o motor le" e o que torna o lint executavel em vez de aspiracional.** O corpus declara **274 nomes de campo distintos** como `| null` (375 declaracoes em 51 arquivos); apenas **~28** cruzam com o vocabulario do motor. Cobrar fixture dos 274 seria ruido; cobrar dos ~28 e uma lista finita e verificavel.

**Por que bloqueia.** Medido: o valor documentado quebrando o grafo produziu **8 de 8 arestas quebradas** num EdgeType recem-criado, e o defeito atravessou o self-test inteiro sem um unico vermelho — porque nenhum fixture usava o valor que o schema promete. Um campo cujo `null` quebra o motor **nao tem tipo `string | null`**: tem tipo `string`, e o schema esta mentindo. Deixar isso passar como aviso e deixar o schema mentir ate alguem medir em campo.

**Sub-finding `schema_form_without_fixture`** (`high`, nao bloqueante): campo cujo schema descreve uma forma (*"a rodada"*, *"o identificador"*) que o motor resolve como outra (caminho de arquivo), sem fixture para as duas. Nao bloqueia porque a resolucao pode ser legitimamente de uma forma so — mas exige que o **nome do campo** concorde com o que o motor faz. *O nome do campo e a documentacao que o operador le primeiro.*

### Categoria AE — `_core/` legisla e `schemas/` nao sabe (v1.99.0+)

`_core/` carrega doutrina, e a doutrina **exige campos**: *"deve declarar X"*, *"sem Y = invalido"*, *"e finding Z"*. Nada conferia que **o nome citado existe em algum schema**.

Tres instancias medidas, todas com a mesma forma e nenhuma detectavel antes:

| Exigencia em prosa | Ocorrencias como CAMPO |
|---|---|
| `evidence.cohesive_set_consumed` no ADR de gate | **1** — a propria frase que o exige |
| `append_log[]` em cinco `axis-cross.md` | **0** (5 ocorrencias, todas a mesma frase) |
| "as 14 camadas" | **duas listas**, com 13 das 14 linhas divergentes |

**A terceira e a mais instrutiva: a colisao era invisivel porque as duas listas tem exatamente 14 itens** — qualquer verificacao de *"cobriu as 14?"* confirma por qualquer dos dois caminhos.

**A varredura:** para cada exigencia em prosa em `_core/**` (`deve declarar`, `= invalido`, `e finding`, `sob pena de`), extrair o nome citado e confirmar que ele existe em `schemas/**` como campo. Finding `doctrine_field_without_schema` (`medium`).

**Contraprova obrigatoria:** um campo que existe nos dois lados **nao** acusa. Sem ela, a categoria passaria com um detector que acusasse toda exigencia.

## Validacoes canonicas v1.9.0+ (cravado v1.9.1+)

Apos v1.9.0 introduzir mudancas estruturais (single-repo + committer canonico + curator), a skill ganhou validacoes adicionais especificas para contratos novos. Quando rodada em modo `--full`, valida tambem:

1. **`metadata.yaml#repositories` no schema canonico v1.9.0+:**
   - Validar que `schemas/project/metadata-schema.md` declara `repositories.project` (campo unico).
   - Validar que NAO declara mais `repositories.app` ou `repositories.brain` como campos canonicos (apenas como referencia historica em comentarios).
   - Finding `repositories_schema_drift_v190` se encontrar declaracao residual de `.app`/`.brain` como ativos.

2. **Agente `project-structure-curator` presente:**
   - Validar existencia de `agents/transversal/project-structure-curator.md`.
   - Validar referencia no `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-05-agentes-transversais.md` (secao 5.7.5).
   - Finding `curator_agent_missing_v190` se ausente.

3. **Campo `canonical_description` em `graph-snapshot-schema.md`:**
   - Validar que o schema declara `node_index[].canonical_description` como campo opcional v1.9.0+.
   - Validar que o agente `brain-map.md` tem Step 4.6 ("Popular `canonical_description` no node_index").
   - Validar que o agente tem Step 15.5 ("Invocar `project-structure-curator`").
   - Finding `canonical_description_schema_drift_v190` se algum desses estiver ausente.

4. **Templates v1.9.0+:**
   - Validar `templates/project-root-claude-md.md` contem nota anti-esquecimento de migration (header "Manutencao canonica v1.9.0+").
   - Validar tabela "Repositorios" com 1 linha (nao 2).
   - Validar secao "Pasta `core/` — Apontamentos Vivos" presente.
   - Finding `project_root_template_drift_v190` se algum ausente.

5. **`git-ops` declara "Resolucao de Committer canonico":**
   - Validar `agents/transversal/git-ops.md` tem secao com esse nome.
   - Validar que skills `/commit`, `/push`, `/pr` tem Step 0 que invoca esse protocolo.
   - Finding `committer_canonico_drift_v190` se algum ausente.

6. **Skills que invocam `/brain-map rebuild` mencionam curator:**
   - Para cada skill em `skills/*/SKILL.md`: se invoca `/brain-map rebuild` no fluxo, validar que menciona `project-structure-curator` ou `canonical_description` ou doutrina equivalente.
   - Finding `skill_curator_unaware_v190` por skill nao-conformante.

7. **Migracoes v1.7.x -> v1.8.x -> v1.9.x presentes:**
   - Validar arquivos `migrations/v1.7.0-to-v1.8.0.md`, `v1.8.0-to-v1.8.1.md`, `v1.8.1-to-v1.9.0.md`.
   - Validar entries correspondentes em `migrations/README.md`.
   - Finding `migration_chain_broken_v190` se faltar elo.

Severidade: todas estas sao `high` por default (drift de contrato canonico). Override do operador via `--severity` flag se necessario rebaixar para `medium` em hipotese de pre-release.

## Quando invocar

- Antes de release (parte de checklist de version-bump).
- Apos qualquer mudanca em `_core/` que afete contratos.
- Em CI hipotetica de coerencia documental do plugin.
- Quando `/self-improve` propor alteracao em `_core/` (rodar antes para baseline e depois para validar propagacao).
- **v1.9.1+:** apos qualquer auditoria E2E pos-release minor (validacoes canonicas v1.9.0+ pegam drifts em arquivos perifericos).

## Fora de escopo

- Nao verifica coerencia entre `_core/` e agentes/skills/schemas (esse e papel de auditoria estrutural maior).
- Nao reescreve PLUGIN_BRIEFING.md — apenas aponta lacunas. Atualizacao e responsabilidade humana ou de `/self-improve`.
- Nao valida CHANGELOG.md.

### Categoria AH — lint do catalogo de principios de code quality (v1.159.0+)

> O censo estendido do `check_promised_definitions` (v1.159.0) mediu: os 10 findings de
> lint do `code-quality-principles-catalog-schema` estavam definidos no schema e emitidos por
> ninguem. O auditor do catalogo e ESTA skill — a categoria entra no `--structural`.

- `conditional_without_triggers` — `schemas/plugin/code-quality-principles-catalog-schema.md:118`
- `directive_too_long` — `schemas/plugin/code-quality-principles-catalog-schema.md:116`
- `dynamic_without_params` — `schemas/plugin/code-quality-principles-catalog-schema.md:121`
- `exclusion_without_rationale` — `schemas/plugin/code-quality-principles-catalog-schema.md:119`
- `invalid_axis_reference` — `schemas/plugin/code-quality-principles-catalog-schema.md:120`
- `invalid_version_format` — `schemas/plugin/code-quality-principles-catalog-schema.md:123`
- `parameter_axis_not_found` — `schemas/plugin/code-quality-principles-catalog-schema.md:122`
- `principle_id_conflict` — `schemas/plugin/code-quality-principles-catalog-schema.md:115`
- `principle_semantic_duplicate` — `schemas/plugin/code-quality-principles-catalog-schema.md:124`
- `universal_with_inclusion_triggers` — `schemas/plugin/code-quality-principles-catalog-schema.md:117`
