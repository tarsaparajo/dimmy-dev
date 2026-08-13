# Schema: Migration Impact (Plugin → Projetos Materializados)

**Tipo:** Schema de saida estruturada
**Consumidores:** self-improve agent (escreve `materialized_impact` em `improvement_analysis` e gera `migrations/{from}-to-{to}.md`), migrate-project agent (le `migrations/{from}-to-{to}.md` para executar migracao), agentes write-enabled (leem `migrations/README.md` para detectar `plugin_version` < atual e emitir warning)
**Fase:** Plugin (auto-melhoria + migracao de projetos materializados)
**Versao do schema:** 1.0 (introduzido em v1.3.0)

---

## Proposito

Quando o `self-improve` muda contrato canonico do plugin (schema de `metadata.yaml`, layout de pastas, frontmatter de fragmento coeso, formato de ancora, schema do grafo, etc.), projetos ja materializados em versao anterior ficam **silenciosamente quebrados** — auto-migracoes dispersas em agentes write-enabled cobrem alguns campos mas falham em mudancas estruturais novas.

Este schema declara **dois artefatos**:

1. **Bloco `materialized_impact`** dentro de `improvement_analysis` (schema do `self-improve`) — declara, **antes da implementacao**, se a mudanca afeta projetos materializados e em que categoria.
2. **Arquivo `migrations/{from-version}-to-{to-version}.md`** — registro canonico do **delta de migracao** entre duas versoes consecutivas do plugin. Consumido pela skill `/migrate-project`.

Princípio P1 (aprovacao humana como autoridade final) e honrado: nenhuma migracao roda sem human-gate em duas etapas; `--dry-run` permite inspecao sem efeitos.

---

## Bloco `materialized_impact` (em `improvement_analysis`)

```yaml
improvement_analysis:
  description: string
  rationale: string
  files_affected: [...]
  core_files_affected: [...]
  semver_bump: major | minor | patch
  breaking_changes: boolean
  risks: [...]

  # NOVO em v1.3.0 — bloco obrigatorio quando self-improve avalia mudanca estrutural.
  materialized_impact:
    affects_materialized_projects: boolean
    impact_categories:                    # checklist canonico — selecionar 0+ categorias
      - metadata_yaml_schema              # mudanca em campo/regra de metadata.yaml
      - branch_manifest_schema            # mudanca em branch-manifest.md schema/frontmatter
      - graph_schema                      # mudanca em edges.yaml/index.yaml schema_version
      - folder_layout                     # mudanca em estrutura de pastas do {slug}-brain
      - cohesive_set_grammar              # mudanca em P19 (frontmatter de fragmentos, banner, eixos)
      - frontmatter_contract              # mudanca em frontmatter de qualquer artefato (lente, ADR, spec, task)
      - active_track_protocol             # mudanca em ACTIVE_TRACK_RESOLUTION
      - anchor_format                     # mudanca em ANCHOR_RESOLUTION_PROTOCOL (formato path-ancora, EdgeType)
      - brain_root_resolution             # mudanca em BRAIN_ROOT_RESOLUTION (caminho rapido, ancestor walk)
      - hook_contract                     # mudanca em hooks.json ou brain_reverse_link_hook.py
      - app_layout                        # mudanca em estrutura de {slug}-app/ ou em AGENTS.md de aplicacao
      - chain_continuity_bump             # release plugin-interna sem mutacao obrigatoria, migracao bump-only para preservar cadeia continua de /migrate-project
      - other                             # categoria fora do checklist — exige campo `other_category_description`
    other_category_description: string | null   # obrigatorio quando "other" presente
    migration_required: boolean           # true se algum projeto materializado precisa migrar para usar a nova versao
    migration_complexity: trivial | moderate | complex
    migration_doc_ref: string | null      # path do migrations/{from}-to-{to}.md gerado (null antes da geracao)
    auto_migration_possible: boolean      # se true, pode rodar sem human-gate explicito (idempotente, reversivel, baixo risco)
    detection_recipe_summary: string      # 1-2 linhas: como agente write-enabled detecta projeto nao-migrado
    rollback_possible: boolean            # se a migracao e reversivel (backup + restore)
    risk_factors: string[]                # lista de riscos (ex.: "perda de campo legado", "renomeacao de path quebra git history")
```

### Regras de validacao do bloco

1. Se `affects_materialized_projects: true`, **`impact_categories[]` nao pode ser vazio**.
2. Se `migration_required: true`, **`migration_doc_ref` deve apontar para `migrations/{from}-to-{to}.md` valido** apos a etapa 2.5 do `self-improve`.
3. Se `migration_complexity: complex`, **`auto_migration_possible` deve ser false** (complexidade alta exige human-gate explicito).
4. `breaking_changes: true` no nivel acima implica `migration_required: true` (breaking change sem migracao e gap operacional grave).
5. `migration_complexity` correlaciona com `semver_bump`:
   - `trivial` -> compativel com `patch` ou `minor`.
   - `moderate` -> exige `minor` no minimo.
   - `complex` -> exige `major`.
   Quebra dessa correlacao bloqueia a proposta com mensagem canonica do `self-improve`.

---

## Arquivo `migrations/{from-version}-to-{to-version}.md`

Registro canonico, consumido por `/migrate-project`. Localizacao: `migrations/v{X}.{Y}.{Z}-to-v{X'}.{Y'}.{Z'}.md`. Exemplo: `migrations/v1.2.3-to-v1.3.0.md`.

### Frontmatter obrigatorio

```yaml
---
from_version: "1.2.3"
to_version: "1.3.0"
created_at: "{ISO-8601}"
created_by: self-improve
semver_bump: minor
migration_type: regenerative | transformational   # v1.109.0+ — OBRIGATORIO
                                         #   regenerative:    o efeito e RECOMPUTADO pelo alvo
                                         #                    (a projecao do grafo e 100% derivada
                                         #                    dos `.md`), entao rodar a migracao
                                         #                    "na versao N" executa, de fato, o
                                         #                    codigo da versao ALVO — sao a mesma
                                         #                    operacao.
                                         #   transformational: o efeito PRECISA daquela versao
                                         #                    (transformacao de dados versionada).
#
# Por que o campo, e nao a prosa: hoje **110 dos 123** arquivos nao declaram
# natureza alguma, e os 13 que declaram usam **tres grafias diferentes** dentro
# de parenteses num campo de texto livre (`**Tipo:** minor (REGENERATIVA — ...)`).
# Nenhuma maquina deriva dai a classificacao que o colapso de cadeia precisa.
#
# LEITOR: `/migrate-project` — cadeias CONTIGUAS de `regenerative` colapsam em
#   UM gate e UM rebuild, listando nominalmente as colapsadas. Medido: 11 de 12
#   migracoes de uma cadeia real prescreviam rebuild e nenhuma mutava um `.md`;
#   24 confirmacoes para uma cadeia inteiramente regenerativa treinam o operador
#   a pular gates por habito — e o habito nao distingue a cadeia segura da
#   perigosa. Toda `transformational` mantem o gate duplo.
auto_applicable: false                   # se true, /migrate-project executa sem human-gate (raro)
rollback_supported: true
estimated_complexity: moderate           # trivial | moderate | complex
estimated_duration: "5-10 minutos"
prerequisites:
  - plugin_version: ">=1.2.3"            # versao minima do projeto para migrar
  - active_track_required: trunk         # algumas migracoes exigem trunk ativa
triggers:                                # de quais impact_categories esta migracao deriva
  - metadata_yaml_schema
  - cohesive_set_grammar
backup_strategy: git_commit              # git_commit | snapshot | none
---
```

### Secoes obrigatorias do corpo

1. **`## Contexto`** — porque a migracao existe, qual mudanca do plugin a originou.
2. **`## Detection Recipe`** — pseudo-codigo para detectar se um projeto materializado precisa desta migracao. Exemplo:
   ```yaml
   detection:
     - check: "metadata.yaml contem bloco X?"
       if_absent: needs_migration
     - check: "edges.yaml schema_version >= 1.1?"
       if_absent: needs_migration
   ```
   Detection recipe deve ser idempotente (rodar duas vezes nao quebra) e read-only.
3. **`## Passos`** (forma CANONICA a partir da v1.109.0; `## Migration Steps` e as demais 8 formas historicas continuam LEGIVEIS pelo leitor tolerante) — passos ordenados, cada um com:
   - `step: N`
   - `action: <descricao curta>`
   - `target: <path ou padrao>`
   - `idempotent: true|false` (idealmente true)
   - `human_gate: required|optional|none`
   - `rollback: <como reverter>`
4. **`## Rollback Procedure`** — como reverter integralmente a migracao. Se `rollback_supported: false`, declarar explicitamente porque (ex: perda de informacao inevitavel).
5. **`## Verification`** — passos para validar que a migracao foi bem-sucedida (queries no grafo, leitura de metadata, etc).
6. **`## Known Risks`** — riscos especificos desta migracao (ex: "se o usuario customizou X, este passo destroi customizacao").
7. **`## References`** — links para `_core/` afetados, schemas atualizados, CHANGELOG entry.

### Idempotencia

Toda migracao **deve ser idempotente**. Rodar `/migrate-project` duas vezes deve produzir o mesmo estado final. Detection recipe e responsavel por reportar "ja migrado" e abortar steps mutadores.

### Granularidade e continuidade da cadeia

Uma migracao **um-para-um** entre versoes consecutivas. Nao existe migracao "v1.0.0 -> v1.3.0" diretamente — `/migrate-project` aplica em cadeia: 1.0.0 -> 1.1.0 -> 1.2.0 -> 1.2.3 -> 1.3.0, executando cada `migrations/v{X}-to-v{Y}.md` sequencialmente.

**Continuidade obrigatoria (v1.5.0+):** o filtro de `/migrate-project` exige `from_version >= current && from_version < target_version`. Para que projetos materializados em qualquer versao alcancem a versao corrente, a cadeia precisa ser **continua** — toda transicao entre versoes adjacentes que existem no CHANGELOG deve ter entrada em `migrations/`. Quando uma release e plugin-interna (sem mutacao em projetos materializados), a entrada e gerada como **bump-only**:

- `triggers: [chain_continuity_bump]`
- `estimated_complexity: trivial`
- `estimated_duration: "0 minutos — bump-only"`
- `auto_applicable: true`
- Steps: apenas atualiza `metadata.yaml#plugin_version` e history. Nenhum substrato e mutado.

Razao: ate v1.4.2 a politica era "salto", mas o filtro estritamente monotonico nao acomoda saltos — projetos em 1.3.1 ou 1.4.0 ficavam orfaos quando a release seguinte era declarada plugin-interna sem migracao bump. v1.5.0+ formaliza migracao bump-only como obrigatoria para toda transicao adjacente sem outro trigger.

---

## Arquivo `migrations/README.md` (indice canonico)

```yaml
---
schema_version: "1.0"
last_updated: "{ISO-8601}"
total_migrations: integer
---

# Migrations Index

| From | To | Triggers | Complexity | Auto |
|------|----|----------|------------|------|
| 1.2.3 | 1.3.0 | metadata_yaml_schema, cohesive_set_grammar | moderate | false |
| ... | ... | ... | ... | ... |
```

Atualizado pelo `self-improve` na etapa 2.5 quando gera nova migracao. Consumido pela skill `/migrate-project` para listar versoes pendentes a partir de `metadata.yaml#plugin_version` do projeto.

---

## Fluxo de geracao (resumido)

1. `self-improve` recebe pedido de melhoria.
2. Etapa 2 — analisa impacto, popula `improvement_analysis`.
3. **Etapa 2.5 (NOVO em v1.3.0)** — avalia `materialized_impact`. Se `migration_required: true`:
   3.1. Gera arquivo `migrations/v{from}-to-v{to}.md` conforme estrutura acima.
   3.2. Atualiza `migrations/README.md` adicionando linha nova.
   3.3. Bloqueia avanco ate human-gate aprovar a migracao gerada.
4. Etapa 3 — apresenta proposta com bloco explicito sobre migracao.
5. Etapa 4 — apos aprovacao, executa mudancas no plugin (sem rodar a migracao em projetos — `/migrate-project` e que faz isso).

---

## Fluxo de aplicacao (resumido — skill `/migrate-project`)

1. Usuario invoca `/migrate-project` no diretorio de um projeto materializado.
2. Skill le `metadata.yaml#plugin_version` (ex: `1.2.3`) e versao corrente do plugin (ex: `1.3.0`).
3. Le `migrations/README.md` e identifica cadeia: `1.2.3 -> 1.3.0` (1 migracao).
4. Para cada migracao da cadeia, em ordem:
   4.1. Roda `Detection Recipe` — se "ja migrado", pula.
   4.2. Apresenta plano (steps, rollback, riscos) ao usuario.
   4.3. Human-gate em duas etapas (analise + confirmacao).
   4.4. Backup conforme `backup_strategy` (commit no git ou snapshot).
   4.5. Executa steps em ordem, parando no primeiro erro.
   4.6. Roda `Verification` — se falha, propoe rollback automatico.
   4.7. Atualiza `metadata.yaml#plugin_version` para a `to_version` da migracao.
5. Apos cadeia completa, confirma com `/status` para mostrar projeto na nova versao.

`--dry-run`: pula etapas 4.4-4.7, apenas reporta o que seria feito.

---

## Quem escreve cada artefato

| Artefato | Quem escreve |
|---|---|
| Bloco `materialized_impact` em `improvement_analysis` | `self-improve` agent (etapa 2.5) |
| `migrations/v{X}-to-v{Y}.md` | `self-improve` agent (etapa 2.5) |
| `migrations/README.md` | `self-improve` agent (atualiza tabela ao gerar nova migracao) |
| `metadata.yaml#plugin_version` (no projeto) | `migrate-project` agent ao concluir migracao |
| Warning de `plugin_version` desatualizado | Todo agente write-enabled, ao iniciar (compara `metadata.yaml#plugin_version` do projeto com `.claude-plugin/plugin.json#version` do plugin — fonte canonica de versao) |

---

## Compatibilidade com versoes anteriores

- **Pre-1.3.0:** projetos materializados nao tem `migrations/` no plugin nem registro em `metadata.yaml#plugin_version` reconhecido como "precisa migrar". Detection recipe da migracao `v1.2.3-to-v1.3.0` reconhece projetos legados (qualquer plugin_version < 1.3.0) e os trata como ponto de entrada.
- **1.3.0+:** todo projeto materializado nasce com `plugin_version` registrado em `metadata.yaml`, e cada release que afeta projetos gera entrada em `migrations/`.

## Limites operacionais

- **Migracoes complexas exigem human-gate sempre** — `auto_applicable: true` e raro e exige justificativa em `Known Risks`.
- **Rollback nem sempre e perfeito** — perda de informacao em renomeacoes pode ser parcial. Detection recipe deve sinalizar.
- **Cadeia longa de migracoes pode falhar no meio** — usuario fica em estado intermediario (ex: 1.2.3 -> 1.2.5 ok, 1.2.5 -> 1.3.0 falha). Skill registra ultimo estado bem-sucedido em `metadata.yaml#last_successful_migration` para retomada.
