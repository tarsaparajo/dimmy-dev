# Schema: Core Artifact (`core/{tema}/*.md`)

**Tipo:** Schema de cabecalho canonico de artefato empirico
**Consumidores:** brain-map agent, briefing-radar, gap-radar, briefing-ingest (modo --from-core), hook brain_reverse_link_hook
**Fase:** Transversal (pre-modelagem)
**Localizacao:** `{repo-root}/core/{tema}/*.md` (fora do Brain)
**Versao:** 1.0.0 (introduzido em v1.8.0 do plugin)

---

## Proposito

Artefatos sob `{repo-root}/core/` sao **verdade empirica complementar** ao Brain — mockups de codigo, relatorios tecnicos, JSONs validados, decision logs com rastreabilidade. Criados pelo operador de forma livre (sem agente dedicado), conversando com o chat e pedindo arquivos no `core/{tema}/`.

Quando o operador pede para "apontar" um artefato `core/` no briefing, a anchor bidirecional briefing-->core e core-->briefing fica registrada no grafo do Brain via edge tipo `empirical_anchor` (v1.8.0+).

Para que o radar detecte drift entre briefing e core (briefing atualizou mas core nao acompanhou, ou vice-versa), cada artefato `core/` carrega **cabecalho canonico** com timestamps e versao do briefing alinhada.

---

## Estrutura do Cabecalho Canonico (frontmatter YAML minimo — 9 campos)

```yaml
---
core_artifact_id: string                       # canonical: cd-{tema}-{slug}; ex: cd-partner-discovery-engine-decisions-log
type: core_artifact                            # discriminador fixo
core_kind: enum                                # mockup | empirical_report | decisions_log | data_sample | freeform
created_at: "{ISO-8601}"                       # timestamp da criacao (preenchido via hooks/get_timestamp.py)
last_updated_at: "{ISO-8601}"                  # timestamp do ultimo Edit/Write (atualizado pelo hook PostToolUse)
briefing_version_at_creation: string           # versao do briefing no momento da criacao (ex: "0.11.0")
briefing_version_at_last_update: string        # versao do briefing no ultimo update (ex: "0.12.0")
pointed_from_briefing: bool                    # true apos /ingest --from-core registrar a ancora bidirecional
pointed_from_anchors: array[string]            # paths das secoes do briefing que apontam para este artefato; preenchido por /ingest --from-core
canonical_topic: string                        # tema da subpasta (auto-derivado de core/{tema}/); ex: "partner-discovery". Valores ESPECIALIZADOS (v1.21.0+, ver secao abaixo): harness_design, system_planes, strategic_mapping, security (v1.27.0+), architecture_vision (v1.43.0+), solution_design (v1.60.0+), component_orchestration (v1.62.0+), council (v1.62.0+)
---
```

### Campos opcionais (estendiveis pelo operador)

```yaml
---
... campos canonicos acima ...
notes: string | null                           # observacoes livres do operador
related_lenses: array[integer] | null          # lentes da modelagem alvo (ex: [1, 2, 3, 11, 17])
canonical_decisions: array[string] | null      # IDs de decisoes canonicas catalogadas no proprio artefato (ex: ["D1", "D2", ..., "D37"])
empirical_rounds: integer | null               # quantas rodadas de validacao empirica produziram o artefato
external_references: array[string] | null      # URLs ou paths externos referenciados

# Campos novos v1.13.0+ (introduzidos por EMPIRICAL_PROTOCOL — anteriormente EMPIRICO_PROTOCOL em v1.13.0–v1.14.0):
archetype: enum | null                         # A | B | C | D | E | F | G | H | I | J | K | L | M (auto-detectado por /empirical). Catalogo canonico em _core/EMPIRICAL_PROTOCOL.md#catalogo-de-arquetipos-canonicos-a-m
silence_canonization_alert: bool | null        # default false; true silencia aviso de pre-canonical > 14 dias
silence_canonization_reason: string | null     # justificativa textual para silenciamento permanente
canonization_alert_extended_until: "{ISO-8601}" | null   # data ate quando aviso fica silenciado (extensao temporal)
canonization_extension_reason: string | null   # justificativa textual da extensao temporal
previous_artifact_ids: array[string] | null    # IDs antigos preservados em renomeacao on-canonization (genealogia rastreavel)

# Campos novos v1.66.0+ (Evolving 360 — re-run de capacidade transversal em contexto de branch):
# Aplicaveis tambem aos substratos de header especializado (harness/security/devops/... e rodadas datadas).
refreshed_by_branch: string | null             # branch_slug que re-rodou este core/{tema}/ em contexto de branch (mode: overwrite_refresh)
refresh_pending_merge: bool | null             # true = refresh de branch aguardando reconciliacao no merge; revertido no abandono. Ver _core/ACTIVE_TRACK_RESOLUTION.md#48-core
track_origin: string | null                    # branch_slug de origem de uma rodada datada produzida em branch (mode: dated_round, append-only)
---
```

---

## Canonical topics especializados (v1.21.0+, estendido em v1.27.0+)

Alem de `empirical_proof` / `freeform` (governados por este schema base), `core/` tem **canonical_topics dedicados** com pastas de nome fixo, agentes materializadores proprios e schemas-filho que ESPECIALIZAM este schema:

| canonical_topic | Pasta | Schema-filho | Agente | Nota de hook |
|-----------------|-------|--------------|--------|--------------|
| `harness_design` | `core/harness/` | `schemas/core/harness-agent-schema.md` | `briefing-harness` | folder `harness/` remapeado -> `harness_design` (v1.28.0+) |
| `system_planes` | `core/system-planes/` | `schemas/core/system-plane-schema.md` | `briefing-system-planes` | folder `system-planes/` remapeado -> `system_planes` (v1.28.0+) |
| `security` | `core/security/` | `schemas/core/security-artifact-schema.md` | `briefing-security` | folder `security/` == canonico (sem remap) |
| `architecture_vision` | `core/architecture-vision/` | `schemas/core/architecture-vision-artifact-schema.md` | `architecture-vision-writer` | folder `architecture-vision/` remapeado -> `architecture_vision` (v1.43.0+) |
| `product_tribunal` | `core/product-tribunal/` | `schemas/core/product-tribunal-artifact-schema.md` | `product-tribunal` | folder `product-tribunal/` remapeado -> `product_tribunal` (v1.55.0+); rodadas datadas imutaveis `product-tribunal-{run-id}/`; capacidade critica (nao postura) |
| `architecture_tribunal` | `core/architecture-tribunal/` | `schemas/core/architecture-tribunal-artifact-schema.md` | `architecture-tribunal` | folder remapeado -> `architecture_tribunal` (v1.56.0+); par tecnico do Product Tribunal; rodadas datadas imutaveis; motor `tribunal-protocol` |
| `completeness_audit` | `core/completeness-audit/` | `schemas/core/completeness-audit-artifact-schema.md` | `completeness-audit` | folder remapeado -> `completeness_audit` (v1.56.0+); auditor single-agent (essencial-mas-ausente + elicitacao); rodadas datadas |
| `solution_design` | `core/solution-design/{capability}/` | `schemas/core/solution-design-artifact-schema.md` | `solution-design` | folder remapeado -> `solution_design` (v1.60.0+); decupador tecnico construtivo per-feature (viabilidade->arquitetura->algoritmo->spec); rodadas datadas; non_binding_upstream |
| `component_orchestration` | `core/component-orchestration/{process}/` | `schemas/core/component-orchestration-artifact-schema.md` | `component-orchestration-writer` | folder remapeado -> `component_orchestration` (v1.62.0+); mapeador da saga cross-componente per-processo; rodadas datadas; non_binding_upstream; Lente 13 primaria whole-substrate |
| `council` | `core/council/{assunto-slug}-{run-id}/` | `schemas/core/council-artifact-schema.md` | `briefing-council` | folder `council/` == canonico (sem remap, como security, v1.62.0+); rodadas datadas; `heuristics/` estavel + `delivery-{run-id}/` append-only; deliberacao (nao postura; ancora empirica generica, sem consumo mandatorio pelas lentes) |
| `strategic_mapping` | `_strategic/{slug}/` | — (sibling de core/) | `strategic-mapper` | injetado por `is_strategic_artifact()` |

O hook `brain_reverse_link_hook.py` (v1.28.0+) reconhece headers especializados (que declaram `canonical_topic`/`core_artifact_id` sem `type: core_artifact`) e **nao injeta header duplicado** acima deles. Detalhes em `_core/EMPIRICAL_PROTOCOL.md` (secao "Canonical Topics dedicados").

## Catalogo de `core_kind` (vocabulario fixo)

| Valor | Semantica | Exemplo |
|-------|-----------|---------|
| `mockup` | Mockup de codigo nao executavel (snippets Python, schemas YAML, JSON exemplo) | `core/partner-discovery/01-blog/pipeline.md` |
| `empirical_report` | Relatorio tecnico de validacao empirica de uma capability | `core/partner-discovery/shared/relatorio-captcha-startpage.md` |
| `decisions_log` | Log canonico de decisoes acumuladas durante validacao (D1, D2, ..., Dn) | `core/partner-discovery/_engine-decisions-log.md` |
| `data_sample` | JSON/YAML/CSV de saida real produzida pela validacao empirica | `core/partner-discovery/07-linkedin/prospects.json` |
| `freeform` | Documento livre que nao se encaixa nos outros 4 (fallback) | qualquer outro |

> **Politica:** quando o operador nao declara `core_kind` explicitamente, o hook PostToolUse infere via heuristica (extensao + path + conteudo) e marca o campo. Operador pode override a qualquer momento.

---

## Convencao de `core_artifact_id`

Formato canonico: `cd-{tema}-{slug}`

- `cd-` = prefixo fixo (core document)
- `{tema}` = nome da subpasta sob `core/` (ex: `partner-discovery`, `auth-flows`, `pricing-experiments`)
- `{slug}` = derivado do filename sem extensao + dedup numerico se necessario

Exemplos:
- `core/partner-discovery/_engine-decisions-log.md` -> `cd-partner-discovery-engine-decisions-log`
- `core/partner-discovery/01-blog/pipeline.md` -> `cd-partner-discovery-01-blog-pipeline`
- `core/partner-discovery/shared/relatorio-captcha-startpage.md` -> `cd-partner-discovery-shared-relatorio-captcha-startpage`

> **Garantia:** `core_artifact_id` e unico dentro de `{repo-root}/core/`. Renames de arquivo geram novo `core_artifact_id` + entry em `previous_artifact_ids[]` (opcional, preservado via brain-map quando detectado).

---

## Drift Detection — Comparacao briefing.version vs briefing_version_at_last_update

`briefing-radar` e `gap-radar` (v1.8.0+) computam drift por edge `empirical_anchor`:

| Drift detectado | Severidade | Condicao |
|-----------------|------------|----------|
| `low` | info | 1 patch atras (ex: briefing v0.12.1 vs core v0.12.0) |
| `medium` | medium | 1 minor atras OU 7+ dias sem update |
| `high` | high | 2+ minor atras OU 30+ dias sem update |
| `critical` | critical | 1 major atras |

Thresholds sao **defaults canonicos** — operador pode override em `{slug}-brain/metadata.yaml#core_drift_thresholds` (opcional).

Quando drift detectado, radar emite finding `core_drift` com:
- `edge_id` (do `_graph/edges.yaml`)
- `briefing_section` (qual secao do briefing aponta)
- `core_artifact_id` (qual artefato `core/` esta defasado)
- `drift_magnitude` (textual: "2 minor versions behind, 14 days")
- `severity`
- `suggested_action` ("revisar se briefing absorveu mudancas do core" ou vice-versa)

---

## Validacao do cabecalho

`brain-map` (modo `rebuild` ou `check`) valida cabecalho de cada artefato `core/` referenciado por anchor do Brain. Falhas:

| Falha | Severidade | Acao |
|-------|------------|------|
| Header ausente | critical | brain-map auto-injeta via hook (passo idempotente) |
| Campo obrigatorio faltando | high | flag em `validation_errors[]` do node `core:{id}` |
| `created_at > last_updated_at` | critical | timestamp invalido — operador corrige manualmente |
| `briefing_version_at_*` nao casa regex `^\d+\.\d+\.\d+$` | medium | flag em `validation_warnings[]` |
| `core_kind` fora do enum | medium | flag em `validation_warnings[]` |

---

## Politica de geracao automatica do header

`hooks/brain_reverse_link_hook.py` (v1.8.0+) opera assim:

1. **Detecta** Edit/Write em `{repo-root}/core/**/*.md`
2. **Se header ausente** (arquivo novo ou pre-v1.8.0): injeta header completo com:
   - `created_at` = `last_updated_at` = timestamp via `hooks/get_timestamp.py`
   - `briefing_version_at_creation` = `briefing_version_at_last_update` = `briefing.version` lido de `{slug}-brain/briefing/briefing.md`
   - `core_kind` = inferido via heuristica
   - `pointed_from_briefing: false` (default ate `/ingest --from-core` rodar)
   - `pointed_from_anchors: []`
3. **Se header presente** (edicao subsequente): atualiza apenas:
   - `last_updated_at` = novo timestamp
   - `briefing_version_at_last_update` = briefing.version corrente
   - **Preserva** `created_at`, `briefing_version_at_creation`, `core_artifact_id`, `core_kind`, `pointed_from_*`

---

## Hook com `/ingest --from-core` (v1.8.0+)

Quando operador roda `/ingest --from-core core/partner-discovery/_engine-decisions-log.md`:
1. `briefing-ingest` le artefato `core/`, valida header
2. Apresenta sistematizacao preview (v1.7.0 fluxo)
3. Operador aprova -> grava narrativa no briefing
4. Hook atualiza header do `core/` com:
   - `pointed_from_briefing: true`
   - `pointed_from_anchors: [array de paths das secoes do briefing onde anchor foi gravada]`
5. `brain-map rebuild` proximo run materializa edges `empirical_anchor` bidirecionais

---

## Schema de Node Semantico no Grafo (v1.8.0+)

Cada artefato `core/` com header canonico vira node no grafo:

```yaml
# index.yaml#node_index
core:cd-partner-discovery-engine-decisions-log:
  phase: core
  path: "core/partner-discovery/_engine-decisions-log.md"
  core_artifact_id: "cd-partner-discovery-engine-decisions-log"
  core_kind: "decisions_log"
  canonical_topic: "partner-discovery"
  created_at: "2026-05-26T19:34:00+00:00"
  last_updated_at: "2026-05-27T02:28:47+00:00"
  briefing_version_at_creation: "0.11.0"
  briefing_version_at_last_update: "0.12.0"
  pointed_from_briefing: true
  pointed_from_anchors:
    - "briefing/parts/04-monetization.md#partner-discovery-engine"
  incoming_anchors_count: 5    # via reverse_index
  outgoing_anchors_count: 0    # core nao aponta para Brain explicitamente
```

---

## Referencias

- `_core/CORE_FOLDER_PROTOCOL.md` — doutrina canonica completa
- `_core/ANCHOR_RESOLUTION_PROTOCOL.md` — resolucao de path
- `_core/TIMESTAMP_PROTOCOL.md` — geracao de timestamps canonicos
- `schemas/_graph/edge-schema.md` — tipo `empirical_anchor` (v1.8.0+)
- `agents/briefing/briefing-ingest.md` — modo `--from-core`
- `agents/transversal/brain-map.md` — varredura de `core/` + materializacao de edges
- `agents/briefing/briefing-radar.md` + `agents/transversal/gap-radar.md` — deteccao de drift
