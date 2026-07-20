# Schema: Edge do Grafo do Brain

**Tipo:** Schema de saida estruturada (unidade atomica do grafo do Brain)
**Consumidores:** brain-map agent, wave-reviewer, spec-reviewer, gap-radar, impl-executor, skills /brain-map, /wave-review, /spec-review
**Fase:** Transversal
**Localizacao:** entradas dentro de `{project-slug}-brain/_graph/edges.yaml` (projecao read-only, v1.34.0)
**Referencia canonica:** `schemas/_graph/sqlite-schema.md` (**a FONTE do grafo desde v1.34.0 — o `brain.db`**), `schemas/_graph/graph-snapshot-schema.md`
**Protocolo de ancora:** `_core/ANCHOR_RESOLUTION_PROTOCOL.md` (resolucao de path, fallback esparso, status, normalizacao para hash determinista, casos de borda)

> **v1.34.0 — o grafo agora vive no `brain.db` (SQLite).** Este schema descreve a semantica de cada edge (campos, tipos, status, stale_history), que permanece valida. Porem, desde v1.34.0, os edges vivem na tabela `edges` do `{brain}/_graph/brain.db` (fonte derivada dos `.md`); o `edges.yaml` e uma **projecao read-only ENXUTA** gerada dele. Campos marcados abaixo como **[so no .db / fora do YAML enxuto]** existem na semantica do edge mas NAO sao materializados no `edges.yaml` projetado (vivem so no `.db`, consultaveis on-demand). Ver `schemas/_graph/sqlite-schema.md#contrato-de-projecao`.

---

## Proposito

Edge e a unidade atomica do grafo de informacao do Brain. Toda relacao entre artefatos do Brain (forward `sources`, reverse `consumers`, `anchor_refs[]` tipados, `depends_on`, `invalidates`, `supersedes`) materializa-se como uma entrada em `{brain}/_graph/edges.yaml`.

Edges materializadas eliminam navegacao artefato-por-artefato em runtime: agentes leem o snapshot uma vez e respondem a "quem consome lens-04?" em O(grep).

---

## Estrutura do Edge

```yaml
- id: "edge-{stable-hash}"          # hash estavel derivado de (from_node_id + to_node_id + type + source_section)
  from: string                      # path-ancora do artefato origem (formato: "modeling/wave-2/lens-01-domain.md")
  to: string                        # path-ancora do artefato destino (formato igual)
  from_node_id: string | null       # v0.11.0+ — node_id semantico do artefato origem (formato: "<phase>:<frontmatter.id>") quando resolvivel; null para artefatos sem frontmatter `id`
  to_node_id: string | null         # v0.11.0+ — node_id semantico do artefato destino (formato igual a from_node_id) quando resolvivel
  type: source | consumer | domain_ref | behavior_ref | data_ref | contract_ref | adr_ref | component_ref | event_ref | nfr_ref | privacy_ref | threat_ref | invariant_ref | slo_ref | depends_on | invalidates | supersedes | covers | tested_by | derived_from | sibling_of
  source_section: string | null     # secao especifica no artefato origem que cria o edge (formato: "#nome-secao") ou null se aplica ao artefato inteiro
  target_section: string | null     # secao especifica no artefato destino apontada (formato: "#nome-secao") ou null se aplica ao artefato inteiro
  bidirectional_pair: string | null # id do edge reverso emparelhado (ex: source <-> consumer); null para edges sem reverso natural (depends_on, invalidates)
  created_at: "{ISO-8601}"          # quando o edge foi observado pela primeira vez
  last_verified_at: "{ISO-8601}"    # ultimo brain-map run que confirmou o edge
  status: valid | broken | stale    # estado computado pelo brain-map (regras abaixo)
  broken_cause: artifact_not_found | section_not_found | null  # v1.67.0+ — sub-causa preenchida apenas quando status==broken (null caso contrario); ASCII. Ver "Regras de Status"
  evidence:
    discovered_in: string           # path do artefato/template/schema onde o edge foi extraido
    discovery_kind: frontmatter | anchor_refs | inline_link | manual
    raw_snippet: string | null      # [so no .db / fora do YAML enxuto v1.34.0] excerto de auditoria — tabela edge_audit
  metadata:
    track: trunk | branch           # track ativa quando o edge foi criado
    branch_slug: string | null      # branch_slug se track=branch
    notes: string | null            # [so no .db / fora do YAML enxuto v1.34.0] observacoes — tabela edge_audit
    stale_history:                  # [so no .db / fora do YAML enxuto v1.34.0] tabela edge_stale_history; brain-trend le do .db. v0.8.2+ — auditoria longitudinal de status
      first_stale_detected_at: ISO-8601 | null    # primeira run em que o edge ficou stale (nunca decai)
      last_stale_detected_at: ISO-8601 | null     # run mais recente em que o edge esta stale; null se status atual e valid
      first_broken_detected_at: ISO-8601 | null   # primeira run em que o edge ficou broken
      last_broken_detected_at: ISO-8601 | null    # run mais recente em que o edge esta broken
      last_resolved_at: ISO-8601 | null           # ultima run em que o edge voltou a valid apos stale/broken
      consecutive_stale_runs: integer             # quantas runs consecutivas o edge esteve stale (reset ao voltar a valid)
      consecutive_broken_runs: integer            # quantas runs consecutivas o edge esteve broken (reset ao voltar a valid)
      total_stale_episodes: integer               # total acumulado de transicoes valid->stale
      total_broken_episodes: integer              # total acumulado de transicoes (valid|stale)->broken
```

---

## Catalogo de Tipos (EdgeType canonico)

> Vocabulario unico para todas as fases. Mantido neste schema; expansao requer atualizacao explicita.

### Edges estruturais (frontmatter de qualquer artefato)
| type        | semantica                                                                 | reverso natural |
|-------------|---------------------------------------------------------------------------|-----------------|
| `source`    | "este artefato foi alimentado pelo artefato X"                            | `consumer`      |
| `consumer`  | "este artefato alimenta o artefato Y"                                     | `source`        |

### Edges tipados de SDD/spec (anchor_refs)
| type            | semantica                                          | onde aparece                               | reverso natural |
|-----------------|----------------------------------------------------|--------------------------------------------|-----------------|
| `domain_ref`    | "spec referencia conceito de dominio (Lente 1)"    | slice-spec, delivery-cut, task             | `consumer`      |
| `behavior_ref`  | "spec referencia cenario BDD (Lente 4)"            | slice-spec, delivery-cut                   | `consumer`      |
| `data_ref`      | "spec referencia entidade/schema (Lente 3)"        | slice-spec, delivery-cut                   | `consumer`      |
| `contract_ref`  | "spec referencia contrato versionado"              | slice-spec, delivery-cut                   | `consumer`      |
| `adr_ref`       | "spec/lente referencia ADR de gate"                | qualquer artefato                          | `consumer`      |
| `component_ref` | "spec referencia componente (Lente 7)"             | slice-spec, delivery-cut, task             | `consumer`      |
| `event_ref`     | "spec referencia evento de dominio (Lente 11)"     | slice-spec, delivery-cut                   | `consumer`      |
| `nfr_ref`       | "spec referencia requisito nao-funcional (Lente 2)"| slice-spec, delivery-cut                   | `consumer`      |
| `privacy_ref`   | "spec referencia restricao de privacidade (Lente 28)"| delivery-cut, slice-spec                 | `consumer`      |
| `threat_ref`    | "spec referencia ameaca de threat model (Lente 16)"| delivery-cut, slice-spec                   | `consumer`      |
| `invariant_ref` | "spec/task referencia invariante declarada em outra spec (Lente 1)" | slice-spec, task                  | `consumer`      |
| `slo_ref`       | "spec/task referencia SLO declarado em outra spec (Lente 2)"        | slice-spec, task                  | `consumer`      |

### Edges semanticos (relacoes entre artefatos)
| type            | semantica                                                               | reverso natural |
|-----------------|-------------------------------------------------------------------------|-----------------|
| `depends_on`    | "este artefato precisa daquele para ser valido (ordem topologica)"      | nenhum (1-via)  |
| `invalidates`   | "este ADR/spec/lente invalida outro ADR (revision em branch)"           | nenhum (1-via)  |
| `supersedes`    | "este artefato substitui outro (status de versao)"                      | nenhum (1-via)  |
| `covers`        | "esta task/spec cobre cenario BDD, invariante ou SLO de outra spec"     | `tested_by`     |
| `tested_by`     | "este cenario/invariante/SLO e coberto por aquela task/spec"            | `covers`        |
| `derived_from`  | "este artefato deriva de outro (substrate <- lentes; tasks <- spec; parte <- indice de conjunto coeso P19)" | nenhum (1-via)  |
| `sibling_of`    | "duas partes pertencem ao mesmo conjunto coeso P19 (mesmo parent + split_axis)" | `sibling_of` (simetrico) |
| `empirical_anchor` | "artefato do Brain (briefing ou modeling) referencia artefato `core/{tema}/*.md` como verdade empirica complementar (v1.8.0+)" | `empirical_anchor_reverse` |
| `empirical_anchor_reverse` | "artefato `core/` registra que e apontado por artefato do Brain — back-link materializado via `pointed_from_anchors[]` no header canonico do `core/`" | `empirical_anchor` |
| `consults_canonical` | "artefato do Brain (lente de modelagem) declara consulta a taxonomia canonica do plugin como genealogia de decisao de abstracao (v1.10.0+)" | nenhum (1-via, sem reverse — `_core/` do plugin nao guarda back-link) |

---

## Regras de Status

`brain-map` computa `status` em cada rebuild ou execucao de `--check`:

- **`valid`:** o arquivo `to` existe; se `target_section` esta preenchido, a secao existe no arquivo (Grep `^#+\s+` matching o nome); `last_modified(to) <= last_modified(from)` (alvo estavel desde a criacao do edge).
- **`stale`:** o arquivo `to` existe; secao existe (se aplicavel); MAS `last_modified(to) > last_modified(from)`. Sinal de que o destino mudou e o edge precisa ser revisado pela camada que o criou (spec-reviewer detecta como `modeling_drift`).
- **`broken`:** o arquivo `to` nao existe (`broken_cause: artifact_not_found`) OU o arquivo existe mas a `#secao` apontada nao resolve (`broken_cause: section_not_found` — **SECTION-ANCHOR DRIFT**: heading renomeado ou secao migrada por fragmentacao P19). Bloqueante para spec-reviewer/wave-reviewer com severidade `critical`. A distincao de causa (v1.67.0+) habilita a cura deterministica da segunda classe — ver `_core/ANCHOR_RESOLUTION_PROTOCOL.md` §10.4 + a categoria de auto-fix `broken_section_anchor_with_renamed_heading` (`agents/transversal/brain-map.md` §2.1-bis).
- **`core_drift` (v1.8.0+):** aplicavel apenas a edges tipo `empirical_anchor`. Edge e tecnicamente valid (arquivo `to` em `core/` existe, secao existe), mas o `briefing_version_at_last_update` do header canonico do `core/` esta defasado vs `briefing.version` corrente alem do threshold canonico. Severidade depende da magnitude do drift (info / medium / high / critical). NAO bloqueante por default — alimenta finding `core_drift` no radar.

Status e estado computado, nunca editado manualmente. Brain-map persiste o ultimo status conhecido para apoiar diff entre runs.

### Regras especificas de `empirical_anchor` (v1.8.0+)

Edges `empirical_anchor` apontam de artefatos do Brain para artefatos `core/{tema}/*.md` (fora do Brain root). Caracteristicas:

- **`from`** sempre dentro do Brain (formato canonico: `briefing/...`, `modeling/...`)
- **`to`** sempre dentro de `{repo-root}/core/` (formato canonico: `core/{tema}/...`)
- **`to_node_id`** segue convencao `core:cd-{tema}-{slug}` (v1.8.0+ — namespace `core:` novo)

> **Invariante canonica (v1.24.0+) — `_strategic/` NAO e destino valido.** Edges `empirical_anchor.to` NUNCA apontam para `_strategic/{slug-mapping}/`. Strategic Mapping (SM) e camada paralela transversal **agnostica ao projeto** (`_core/STRATEGIC_MAPPING_PROTOCOL.md` v2.0.0+) — NUNCA canonizada, NUNCA mapeada no Brain, NUNCA gera edges. Os 5 invariantes da agnose ao projeto (Secao 10 do protocolo) sao inviolaveis. Tentativa de criar edge `empirical_anchor` com `to` em `_strategic/` viola Invariante 2 (NAO mapeado no Brain) — `brain-map` v1.24.0+ exclui `_strategic/**` da varredura, entao a tentativa nao se materializa naturalmente. `plugin-coherence-check` Categoria Q sub-finding `agnose_violation_brain_mapped` detecta violacao residual em projetos materializados pre-v1.24.0 (severidade `high`).
- **`metadata`** ganha 4 campos novos especificos:
  ```yaml
  metadata:
    track: trunk | branch
    branch_slug: string | null
    notes: string | null
    stale_history: ... (igual aos outros edges)
    # NOVOS v1.8.0+ (apenas em empirical_anchor):
    core_artifact_briefing_version_at_last_update: string  # lido do header do core
    briefing_version_current: string                       # snapshot da versao do briefing no rebuild
    drift_detected: bool                                   # true se drift > threshold low
    drift_magnitude: string | null                         # textual: "2 minor behind, 14 days"
    drift_severity: enum | null                            # info | medium | high | critical
  ```

Materializacao bidirecional:
- Edge forward `empirical_anchor` e criado quando artefato do Brain tem secao referenciando `core/{tema}/...md` (path-anchor literal OU bloco "Apontamento Canonico para `core/...`")
- Edge reverse `empirical_anchor_reverse` e criado **apenas** se o header canonico do `core/` tem `pointed_from_briefing: true` E `pointed_from_anchors[]` contem o path do artefato do Brain origem
- Drift detectado **apenas** quando ambos os lados estao materializados (forward + reverse)

### Namespace de node_id `core:` (v1.8.0+)

Novo namespace canonico no `node_index`:

| Prefixo | Phase | Origem |
|---------|-------|--------|
| `briefing:` | briefing | `frontmatter.id` do briefing-mestre ou parts |
| `modeling:` | modeling | `frontmatter.id` de lente da modelagem |
| `sdd:` | sdd | `frontmatter.id` de delivery-cut / slice-spec / plan / task |
| `gate:` | gates | `frontmatter.id` de ADR |
| **`core:` (v1.8.0+)** | core | `core_artifact_id` do header canonico em `core/{tema}/*.md` |

### Manutencao de `stale_history` (v0.8.2+)

A cada rebuild, brain-map atualiza `metadata.stale_history` deterministicamente:

- **Transicao `valid -> stale`:** `first_stale_detected_at = run.generated_at` (somente se ainda null), `last_stale_detected_at = run.generated_at`, `consecutive_stale_runs = 1`, incrementa `total_stale_episodes`.
- **Edge permanece `stale` em runs consecutivas:** `last_stale_detected_at = run.generated_at`, incrementa `consecutive_stale_runs` em 1.
- **Transicao `stale -> broken`:** `first_broken_detected_at = run.generated_at` (se null), `last_broken_detected_at = run.generated_at`, `consecutive_broken_runs = 1`, incrementa `total_broken_episodes`. **`first_stale_detected_at` e `total_stale_episodes` sao preservados** (auditoria longitudinal).
- **Transicao `(stale|broken) -> valid`:** `last_resolved_at = run.generated_at`, `consecutive_stale_runs = 0`, `consecutive_broken_runs = 0`. Os contadores `total_*_episodes` sao **preservados** (auditoria).
- **Edge nunca foi stale/broken:** todos os campos `first_*`, `last_*` e contadores ficam em `null`/0. `stale_history` so existe a partir do momento em que o edge teve sua primeira transicao adversa.

Esses campos complementam `stale_transitions[]`/`broken_transitions[]`/`resolved_transitions[]` do snapshot (delta entre runs): o delta da snapshot e efemero por run; o `stale_history` por edge e persistente entre runs (Princípio 14 — reverse back-link / stale propagation).

### Regras especificas de `consults_canonical` (v1.10.0+, estendido em v1.11.0+)

Edges `consults_canonical` apontam de artefatos do Brain (lentes de modelagem ou outros write-enabled) para artefatos canonicos do plugin em `_core/` (taxonomias, glossarios, protocolos doutrinarios, portais de lente). Caracteristicas:

- **`from`** sempre dentro do Brain (formato canonico: `modeling/wave-{N}/lens-{NN}-{nome}.md`, `modeling/wave-{N}/abstraction-decisions.md`, ou parte fragmentada). Qualquer artefato escrevivel do Brain pode declarar consulta com human-gate prevista pelo agente origem.
- **`to`** sempre dentro de `{plugin_root}/_core/` — referencia externa estavel ao plugin. Formato: path relativo ao plugin (`_core/ABSTRACTION/core/TAXONOMY.md`, `_core/ABSTRACTION/core/AXES_CATALOG.md`, `_core/PRODUCT_TAXONOMY_GLOSSARY.md`, `_core/ABSTRACTION_FORESIGHT_PROTOCOL.md`, `_core/MODELING_PORTAL/lens-{NN}-{slug}/taxonomy.md`, `_core/MODELING_PORTAL/lens-{NN}-{slug}/axis-cross.md`, ou qualquer outro documento canonico futuro).
- **`to_node_id`** segue convencao `plugin_core:{slug-do-arquivo}` (v1.10.0+ — namespace `plugin_core:` novo). Exemplos:
  - `plugin_core:abstraction-taxonomy`
  - `plugin_core:abstraction-axes-catalog`
  - `plugin_core:abstraction-foresight-protocol` (v1.11.0+)
  - `plugin_core:modeling-portal-lens-02-requirements-taxonomy` (v1.11.0+)
  - `plugin_core:modeling-portal-lens-02-requirements-axis-cross` (v1.11.0+)
- **`metadata`** carrega campos especificos:
  ```yaml
  metadata:
    track: trunk | branch
    branch_slug: string | null
    notes: string | null
    stale_history: ... (estrutura idem outros edges)
    # v1.10.0+ (apenas em consults_canonical):
    consultation_context: string         # legado v1.10.0 — preservado para compatibilidade
    outcome: modeled | deferred | discarded   # decisao explicita do operador
    approved_at: string                  # ISO-8601 do momento da aprovacao
    plugin_version_at_consultation: string  # ex.: "1.11.0" (do plugin que serviu o documento)
    # NOVO v1.11.0+:
    consultation_kind: enum              # sub-tipo da consulta (ver lista abaixo)
    portal_version_at_consultation: string | null   # versao do portal por lente (F5) — null quando alvo nao e portal de lente
    archetype_identified: string | null  # nome do arquetipo identificado em consulta axis-cross
    axis_combination_coherence: enum | null  # coherent | acceptable | antipattern | invalid_override | null
    # NOVO v1.33.0+ (apenas em consults_canonical de refinamento por stack):
    stack: string | null                 # slug da stack que ativou o refinamento (ex.: "langchain-langgraph"); null fora de stack-refinement. Paralelo ao campo `platform:` dos refinamentos por plataforma.
  ```

#### Sub-tipos canonicos de `consultation_kind` (v1.11.0+)

| `consultation_kind` | Quando emerge | Alvo tipico (`to`) |
|---------------------|---------------|---------------------|
| `lens_portal_taxonomy` | Lente consulta seu portal taxonomico no passo 4.6 | `_core/MODELING_PORTAL/lens-NN-{slug}/taxonomy.md` |
| `lens_portal_axis_cross` | Lente consulta seu portal axis-cross no passo 4.6 (validacao de combinacao + arquetipo + premature detection) | `_core/MODELING_PORTAL/lens-NN-{slug}/axis-cross.md` |
| `lens_stack_refinement_taxonomy` | **(v1.33.0+)** Lente consulta a camada de refinamento por stack (condicional — so quando o Stack Gate decidiu a stack correspondente) no passo 4.6.x. Carrega metadata `stack:` | `_core/MODELING_PORTAL/stack-refinements/{stack}/lens-NN-{slug}/taxonomy.md` |
| `lens_stack_refinement_axis_cross` | **(v1.33.0+)** Lente consulta o axis-cross da camada de refinamento por stack no passo 4.6.x (bindings conceituais + regras invalidas stack-specific). Carrega metadata `stack:` | `_core/MODELING_PORTAL/stack-refinements/{stack}/lens-NN-{slug}/axis-cross.md` |
| `protocol_skill` | Lente/agente consulta uma skill protocolar canonica integralmente (ex.: passo 4.7 — `harness-9-dimensions`, `agent-evaluation-protocol`) | `skills/{skill}/SKILL.md` |
| `abstraction_detection` | Passo 4.5 legacy v1.10.0 — deteccao reativa de abstracao quando nao ha gate ondular | `_core/ABSTRACTION/core/TAXONOMY.md` ou `_core/ABSTRACTION/core/AXES_CATALOG.md` |
| `abstraction_decision_gate` | Abstraction Foresight Gate (v1.11.0+) consulta documentos canonicos durante a decisao | `_core/ABSTRACTION/core/TAXONOMY.md`, `_core/ABSTRACTION/core/AXES_CATALOG.md`, `_core/ABSTRACTION_FORESIGHT_PROTOCOL.md` |
| `abstraction_modeling` | Lente materializa decisao do Abstraction Foresight Gate (v1.11.0+) — substitui `abstraction_detection` quando ha `abstraction-decisions.md` na onda | `_core/ABSTRACTION/core/TAXONOMY.md` ou `_core/ABSTRACTION/core/AXES_CATALOG.md` |
| `other` | Extensibilidade — qualquer consulta canonica futura nao listada | varia |

**Compatibilidade com projetos v1.10.0:** edges sem `consultation_kind` (campo ausente) sao tratados como `abstraction_detection` por default — preserva semantica historica.

**Validacao:** brain-map valida `consultation_kind` contra esta lista. Valor fora desta lista emite `unknown_consultation_kind` no relatorio de rebuild.

**Caracteristicas operacionais:**

- **Sem reverse.** Diferente de `empirical_anchor`, `consults_canonical` NAO tem back-link materializado no `_core/` do plugin — o plugin e referencia externa estavel, nao guarda lista de consumidores. Reverse_index do Brain do projeto pode listar `consults_canonical` por to-target via query, mas o `_core/` do plugin nao e editado.
- **Status mais simples.** Edge e `valid` quando o arquivo `to` existe no plugin instalado. **Edge nao computa `stale` baseado em mtime** — `_core/` evolui com o plugin (versionamento SemVer cuida disso). Edge fica `broken` se a versao do plugin tira o artefato (raro — taxonomias canonicas sao append-only por design).
- **Auditavel.** Campo `plugin_version_at_consultation` permite auditar se a decisao foi tomada sob taxonomia que mudou semanticamente em versao posterior. **Bumps menores** (additive) preservam validade; **bumps maiores** podem requerer reavaliacao manual.
- **Soft / additive.** Edge nao bloqueia revisores. Ausencia de `consults_canonical` em lente que tem gatilho NAO e finding bloqueante — apenas info no radar para o operador saber que a oportunidade nao foi explorada.

**Materializacao:**

- Edge `consults_canonical` e criado quando uma lente, em human-gate, declara que consultou `_core/ABSTRACTION/core/TAXONOMY.md` (ou outro documento canonico) E o operador aprovou (modelar / adiar / descartar — todos os 3 outcomes geram edge para rastreabilidade).
- Brain-map detecta o edge pelo campo `provenance.consults_canonical[]` no frontmatter / corpo da lente.

**Compatibilidade:**

- Edge type additive — projetos materializados pre-v1.10.0 continuam validos sem este edge.
- Nenhuma migracao destrutiva e necessaria. Projetos passam a poder declarar `consults_canonical` apos `/migrate-project` v1.9.1 -> v1.10.0 atualizar a versao registrada no `metadata.yaml#plugin_version`.

---

## Regras de Validacao

1. **Path-ancora canonico.** `from` e `to` usam path relativo ao Brain root (sem prefixo `{slug}-brain/`). Conforme convencao `_core/ARCHITECTURAL_PLAYBOOK.md` Rota 1.
2. **Type pertence ao catalogo.** Edges com `type` fora da lista acima sao rejeitados pelo brain-map e logados como `unknown_edge_type` no relatorio.
3. **bidirectional_pair quando aplicavel.** Edges com reverso natural (`source/consumer`, `covers/tested_by`, `domain_ref/consumer`, etc.) devem ter `bidirectional_pair` preenchido apontando para o id do par. Edges 1-via (`depends_on`, `invalidates`, `supersedes`, `derived_from`) tem `bidirectional_pair: null`. **Edges simetricos (`sibling_of`)** tem `bidirectional_pair` apontando para o gemeo simetrico (par-A → par-B + par-B → par-A); cada lado e edge proprio com mesmo type, e brain-map gera ambos atomicamente.
4. **id determinista.** O `id` e derivado por hash estavel (sha256 truncado a 12 chars). **A partir de v0.11.0**, quando ambos `from_node_id` e `to_node_id` sao resolviveis, o hash usa `"{from_node_id}|{to_node_id}|{type}|{source_section}"` (estavel a renomeacoes/movimentacoes). Quando um dos node_ids e null (artefato sem frontmatter `id`), fallback para `"{from}|{to}|{type}|{source_section}"` (formato pre-0.11). Mesmo input semantico -> mesmo id (idempotencia entre rebuilds e resiliencia a renomeacoes).
5. **Track-aware.** Em modo `active_track.type=branch`, edges criados a partir de artefatos de branch carregam `metadata.track=branch` e `metadata.branch_slug=...`. Em leitura comparativa, edges de branch sombreiam edges de trunk com mesmo `(from, to, type)`.
6. **Sem auto-edge.** `from == to` e proibido (loop de auto-referencia).
7. **Idempotente.** Re-rodar brain-map sobre o mesmo estado do Brain produz o mesmo conjunto de edges (mesmo ids, mesmos status). Diferenca entre runs = sinal de mudanca real.

---

## Origens de Discovery (discovery_kind)

| discovery_kind  | onde brain-map procura                                                                   |
|-----------------|------------------------------------------------------------------------------------------|
| `frontmatter`   | blocos YAML `sources:` e `consumers:` no inicio de qualquer .md do Brain                 |
| `anchor_refs`   | blocos YAML `anchor_refs:` em delivery-cut, slice-spec, task, impl-plan                  |
| `revision_adr`  | campo `canonical_adr_invalidated:` em ADR com `branch_mode: reopen` (v0.9.0+) — emite edge tipado `invalidates` automaticamente |
| `inline_link`   | links markdown `[texto]({path}#secao)` dentro do corpo de artefatos do Brain             |
| `manual`        | edges adicionados via skill/agente (ex: `depends_on` declarado em ADR)                   |

Brain-map prioriza nesta ordem (de maior para menor precedencia: `frontmatter` > `anchor_refs` > `revision_adr` > `inline_link` > `manual`); um mesmo edge descoberto por multiplas fontes mantem `discovery_kind` da fonte de maior precedencia. Em particular, edge `invalidates` descoberto via `revision_adr` deduplica eventual entrada manual em `manual_edges[]` apontando para o mesmo ADR canonico.

---

## Compatibilidade com Schemas Existentes

Este schema **nao substitui** os blocos `sources[]`/`consumers[]` em lens-output-schema.md nem `anchor_refs[]` em slice-spec-schema.md/delivery-cut-schema.md. Eles continuam sendo a fonte primaria.

`{brain}/_graph/edges.yaml` e o **indice derivado** desses blocos. Se um schema de artefato muda, o indice e regenerado pelo brain-map; nenhum agente edita edges.yaml manualmente.

Edges adicionados manualmente (caso de `depends_on` declarado em ADR ou `invalidates` em revision-ADR) seguem o padrao `discovery_kind: manual` e sao preservados entre rebuilds.
