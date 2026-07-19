# Schema: Log Operacional

**Tipo:** Schema de saida estruturada
**Consumidores:** todos os agentes (registro de operacoes)
**Fase:** Transversal
**Localizacao:** {project-slug}-brain/operational/logs/

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) e a identidade. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

> **Protocolo canonico de timestamp (v1.7.0+):** todos os timestamps gravados em logs operacionais (`run_id`, `started_at`, `ended_at`, `entries[].at`) devem ser obtidos via `_core/TIMESTAMP_PROTOCOL.md` (helper `hooks/get_timestamp.py`, uma chamada por invocacao da skill, reutilizar valor para toda a rodada).

---

## Estrutura

```yaml
---
id: operational-log
schema_version: "1.0"
project_slug: "{project-slug}"
---
```

## Entradas do Log

```yaml
entries:
  - timestamp: "{ISO-8601}"       # momento da operacao
    phase: briefing | modeling | sdd | implementing | evolving
    agent: string                 # agente que executou (ex: "briefing-ingest", "impl-executor")
    action: string                # acao executada (ex: "ingest_turn", "model_lens", "execute_task")
    active_track:                 # v0.8.2+ — track ativa no momento da operacao
      type: trunk | branch
      branch_slug: string | null  # preenchido se type=branch
    artifacts_touched:
      - path: string              # path do artefato
        operation: created | updated | read | deleted
    result: success | partial | failed | blocked
    details: string | null        # detalhes adicionais
    gap_detected: string | null   # lacuna detectada (se houver)
    gap_devolved_to: string | null  # onda/fase para onde a lacuna foi devolvida
```

---

## Regras de Validacao

1. Toda operacao significativa deve ser logada — nao apenas erros.
2. `artifacts_touched` deve listar paths reais de artefatos existentes.
3. Gaps detectados devem ter `gap_devolved_to` preenchido — gaps nao resolvidos localmente.
4. Log e append-only e cronologico.
5. **Active track obrigatorio (v0.8.2+).** Toda entrada registra `active_track` resolvido de `metadata.yaml#active_track` no momento da operacao. Permite filtrar operacoes por branch e auditar quando uma operacao ocorreu na pista correta.

---

## Naming, Rotacao e Ownership (v1.5.2+)

### Convencao de naming

Logs operacionais vivem em `{slug}-brain/operational/logs/` e seguem dois padroes canonicos:

1. **Log diario consolidado** — `operational-{YYYY-MM-DD}.md`. Default para a maioria dos agentes. Cada agente faz append na entrada do dia corrente. Exemplo: `operational/logs/operational-2026-05-01.md`.

2. **Log nominado por capacidade** — `{capacidade}-{run_id}.md` quando uma capacidade especifica produz log proprio (ex.: `migrate-project-{run_id}.md` para cada execucao de `/migrate-project`). Capacidades canonicas com log nominado: `migrate-project`, `track-cleanup`, `plugin-coherence-check`, `self-improve`. Demais agentes apendam ao log diario consolidado.

### Politica de rotacao

- **Nao ha rotacao automatica obrigatoria.** Logs sao append-only e versionados em git como qualquer outro substrato do Brain. Crescimento e absorvido por compactacao manual ou `/track-cleanup` quando relevante.
- **Limite operacional de leitura coesa (P17).** Um log diario que cruza ~20k tokens deve ser **dividido em fragmentos por turno do dia** seguindo P19 (eixo `parts`, discriminadores `manha`, `tarde`, `noite`, ou outros emergentes do conteudo). Indice coeso `operational-{YYYY-MM-DD}.md` aponta para fragmentos. Operacao manual ou via skill futura — nao automatica em v1.5.x.
- **Compactacao de longo prazo.** Logs com mais de 90 dias podem ser arquivados em `operational/logs/archive/{YYYY}/{YYYY-MM}/` com human-gate. Operacao manual ou via skill futura — nao automatica em v1.5.x.

### Ownership

- **Quem escreve (v1.58.0+ — escopo real):** as **capacidades transversais com run-artifacts** — `brain-map`, `strategic-mapper`/`strategic-definer`, `migrate-project`, `project-init` e a skill `plugin-coherence-check` (modo write). O contrato ate v1.57.0 afirmava "todas as capacidades write-enabled (modeling/SDD/impl/evolving/transversal)", mas na pratica os agentes de modelagem/SDD/impl/evolving/QA **nao** escrevem log operacional — a rastreabilidade deles vive nos proprios artefatos versionados (lentes, specs, tasks, reviews, bug-log, eval-report). O log operacional cobre operacoes transversais cujo rastro nao cabe num artefato de dominio.
- **Quem nao escreve:** capacidades read-only (gap-radar, wave-reviewer, spec-reviewer, brain-query, brain-graph-export, brain-trend, plugin-coherence-check em modo nao-write) **nao** escrevem em logs operacionais. Sua execucao nao precisa rastro porque nao muta estado do Brain.
- **Fronteira com o registro de impl (v1.61.0+):** os dados de execucao por-task da implementacao — diff, wiring, run/override — vivem em **`task.implementation_record`** + **`reviews/impl/`**, NAO aqui. O log operacional cobre operacoes transversais cujo rastro nao cabe num artefato de dominio; a rastreabilidade de impl vive nos artefatos versionados de impl (tasks, reviews). As referencias antigas a "log de execucao/orquestracao da task" nos agentes de impl foram redirecionadas para `implementation_record.run_context`.
- **Quem audita:** `plugin-coherence-check` e `wave-reviewer` podem ler logs para detectar drift operacional (ex.: agentes que nao logam, gaps detectados sem `gap_devolved_to`), mas nao escrevem nesses arquivos.
- **Resolucao de path:** segue `active_track`. Trunk: `{brain}/operational/logs/...`. Branch: `{brain}/operational/logs/branches/{slug}/...` (esparso — fallback para trunk em ausencia).

### Schema de cada arquivo

Mesmo schema acima (frontmatter + `entries[]`). Nao ha schema separado por tipo de arquivo — distincao e apenas no naming.
