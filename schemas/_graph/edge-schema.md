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
- id: "edge-{stable-hash}"          # hash estavel derivado de (from_node_id + to_node_id + type + source_section + target_section) — v1.77.0+
  from: string                      # path-ancora do artefato origem (formato: "modeling/wave-2/lens-01-domain.md")
  to: string                        # path-ancora do artefato destino (formato igual)
  from_node_id: string | null       # v0.11.0+ — node_id semantico do artefato origem (formato: "<phase>:<frontmatter.id>") quando resolvivel; null para artefatos sem frontmatter `id`
  to_node_id: string | null         # v0.11.0+ — node_id semantico do artefato destino (formato igual a from_node_id) quando resolvivel
  type: source | consumer | domain_ref | behavior_ref | data_ref | contract_ref | adr_ref | component_ref | event_ref | nfr_ref | privacy_ref | threat_ref | invariant_ref | slo_ref | depends_on | invalidates | supersedes | covers | tested_by | derived_from | sibling_of | empirical_anchor | empirical_anchor_reverse | consults_canonical | finding_returned_to
                                    # v1.71.0+ — os tres ultimos (empirical_anchor v1.8.0+, empirical_anchor_reverse v1.8.0+,
                                    # consults_canonical v1.10.0+) ja eram emitidos pelo engine, aceitos pelo `CHECK` do DDL
                                    # (schemas/_graph/sqlite-schema.md#edges) e documentados no Catalogo de Tipos abaixo, mas
                                    # faltavam nesta linha desde que nasceram. Correcao de omissao — nenhum type novo.
  source_section: string | null     # secao especifica no artefato origem que cria o edge (formato: "#nome-secao") ou null se aplica ao artefato inteiro
  target_section: string | null     # secao especifica no artefato destino apontada (formato: "#nome-secao") ou null se aplica ao artefato inteiro
  bidirectional_pair: string | null # id do edge reverso emparelhado (ex: source <-> consumer); null para edges sem reverso natural (depends_on, invalidates)
  created_at: "{ISO-8601}"          # quando o edge foi observado pela primeira vez
  last_verified_at: "{ISO-8601}"    # ultimo brain-map run que confirmou o edge
  status: valid | broken | stale    # estado computado pelo brain-map (regras abaixo)
  broken_cause: artifact_not_found | section_not_found | target_block_undeclared | target_is_directory | null  # v1.67.0+ (target_is_directory: v1.95.0+; target_block_undeclared: v1.120.0+) — sub-causa preenchida apenas quando status==broken (null caso contrario); ASCII. Ver "Regras de Status"
  stale_reason: content_changed | semantic_drift | phase2_reprocessing | no_baseline | null
                                    # v1.84.0 — sub-causa preenchida apenas quando status==stale. Ate a 1.7 o campo
                                    # existia no `.db` com um unico valor possivel (`phase2_reprocessing`), NAO era
                                    # projetado e NAO estava declarado neste schema. Agora e projetado no edges.yaml
                                    # e carrega a distincao que os consumidores precisavam: `semantic_drift` = a FATIA
                                    # da secao ancorada mudou; `content_changed` = o arquivo mudou fora dela (ou nao ha
                                    # secao, ou nao ha linha de base). Ver "Regras de Status".
  target_class: exists_unindexed | external | unverifiable | null
                                    # v1.84.0 — classe do alvo que NAO esta no indice de arquivos. "Fora do indice"
                                    # deixa de ser sinonimo de "nao existe": `exists_unindexed` (existe, so nao e
                                    # `.md` — `metadata.yaml`), `external` (deliberadamente fora do Brain —
                                    # `consults_canonical`), `unverifiable` (o stat nao foi possivel). Edge com classe
                                    # e sempre `valid`; alvo que realmente nao existe continua `broken`.
                                    # `target_content_sha` (a linha de base do conteudo) e `.db`-only — NAO projetado.
  evidence:
    discovered_in: string           # path do artefato/template/schema onde o edge foi extraido
    discovery_kind: frontmatter | anchor_refs | revision_adr | inline_link | empirical_anchor | manual
                                    # v1.71.0+ — `revision_adr` (v0.9.0+) e `empirical_anchor` (v1.8.0+) ja eram emitidos
                                    # pelo engine e o `revision_adr` ja constava na tabela "Origens de Discovery" abaixo;
                                    # faltavam nesta linha. Correcao de omissao — nenhum discovery_kind novo.
    raw_snippet: string | null      # [so no .db / fora do YAML enxuto v1.34.0] excerto de auditoria — tabela edge_audit
  metadata:
    track: trunk | branch           # DERIVADO do PATH do artefato, nao da track ativa do rebuild. Ver "Semantica de
                                    # `metadata.track`" abaixo. Historico: ate v1.68.0 era a track ATIVA quando o edge foi
                                    # criado; v1.69.0+ per-anchor em empirical_anchor/_reverse; v1.71.0+ path-derivado em
                                    # TODOS os edges de artefato nao-`core:`.
    branch_slug: string | null      # branch_slug canonico (sem o prefixo `NNN-`) se track=branch; null se track=trunk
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

## Semantica de `metadata.track` / `metadata.branch_slug` (DERIVADA — v1.71.0+)

`metadata.track` **nunca** significa "a track que estava ativa quando o rebuild rodou". Significa **a qual pista o artefato de origem do edge pertence**, e e sempre **derivada de um path**. A evolucao dessa semantica aconteceu em tres degraus, e nenhum deles e removido daqui (auditoria historica):

| Versao | O que carimbava | Efeito |
|--------|-----------------|--------|
| ate v1.68.0 | A **track ativa** do rebuild era carimbada em todo edge criado naquele run. | Um rebuild rodado em branch marcava `track: branch` ate em edges entre dois artefatos do trunk; um rebuild rodado no trunk apagava a marca de branch dos edges da branch. A dimensao nao era estavel entre runs. |
| v1.69.0+ (Canonize 360) | `empirical_anchor` / `empirical_anchor_reverse` passam a derivar **por-anchor**: o prefixo `briefing/branches/{NNN}-{slug}/` no anchor de origem define `(branch, slug)`; sem prefixo, `(trunk, null)`. | Um mesmo `core/{tema}/` emite edges de trunk **e** de branch simultaneamente, um par por anchor. Normativo: `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1. |
| **v1.71.0+ (Graph Integrity 360)** | **Todos os demais edges** (os de artefato do Brain, namespaces `briefing:`/`modeling:`/`gate:`/`sdd:`/...) passam a derivar `track`/`branch_slug` do **path do artefato de origem**: um `from` sob `branches/{NNN}-{slug}/` produz `(branch, slug)`; qualquer outro produz `(trunk, null)`. | A track de um edge deixa de depender de **quando** o rebuild rodou e passa a depender apenas de **onde o artefato vive** — estavel, idempotente, e finalmente igual ao que este schema e o `graph-snapshot-schema.md` sempre prometeram. |

**Regra unica resultante:** `metadata.track` e funcao pura do path (do anchor, em `empirical_anchor`/`_reverse`; do `from`, nos demais). O `branch_slug` gravado e sempre o **canonico, sem o prefixo numerico** `NNN-` da pasta (`_core/BRANCH_FOLDER_NAMING.md`). Nodes `core:` seguem a mesma doutrina desde v1.69.0, derivando do rollup de `pointed_from_anchors[]` — o artefato `core/` em si permanece **GLOBAL**, nunca track-scoped.

**Por que a mudanca e no engine e nao no schema:** a promessa de derivacao por path ja estava escrita aqui e no `graph-snapshot-schema.md`; o carimbo da track ativa era o desvio. A v1.71.0 fecha o drift **a favor do engine documentado**, nao do engine implementado.

---

## O dono da pergunta reversa — `reverse_question_owner` (v1.159.0)

> O guarda `(bp)` fechou o lado do EMISSOR (29/29 com emissor ou isencao estrutural); este catalogo
> fecha o lado do CONSUMIDOR. A auditoria mediu **8 tipos write-only por nome** — o pior deles,
> `finding_closed_by`, prometendo tornar *"o que fechou isto?"* respondivel sem que query, passo ou
> check nenhum perguntasse. Write-only deixa de ser silencio e vira ESTADO DECLARADO: cada tipo
> nomeia o dono da sua pergunta reversa, e o grupo **(bw)** do self-test censa esta tabela contra
> `EDGE_TYPES` (catalogo x catalogo, molde do (bj)). Enum de dono: `projection_block` (um bloco do
> index.yaml responde), `skill_query` (uma query de skill responde), `agent_step` (um passo de
> agente consome), `reverse_index_traversal` (a travessia generica do `reverse_index` e a rota),
> `declared_latent` (SEM consumidor, DE PROPOSITO — a razao e obrigatoria e censada).

| EdgeType | reverse_question_owner | Dono / razao |
|---|---|---|
| `source` | `projection_block` | `forward_index`/`reverse_index` |
| `consumer` | `reverse_index_traversal` | `v_reverse_index` (back-fill natural) |
| `domain_ref` | `agent_step` | spec-reviewer §5.1 + impl-executor (leitura de fonte) |
| `behavior_ref` | `agent_step` | spec-reviewer §5.1 + impl-executor |
| `data_ref` | `agent_step` | spec-reviewer §5.1 |
| `contract_ref` | `agent_step` | impl-backend §60 + impl-reviewer |
| `adr_ref` | `agent_step` | spec-reviewer/impl-reviewer (fidelidade de gate) + `/brain-query` |
| `component_ref` | `reverse_index_traversal` | impl-frontend §57 (quem reivindica o componente) |
| `event_ref` | `agent_step` | impl-backend §61 |
| `nfr_ref` | `agent_step` | spec-reviewer §5.1 |
| `privacy_ref` | `agent_step` | spec-reviewer — contagem mecanica via `edges_by_type` antes do julgamento (v1.159.0) |
| `threat_ref` | `agent_step` | spec-reviewer — idem (v1.159.0) |
| `invariant_ref` | `declared_latent` | a verificacao de invariante vive no fluxo de CAMPO do impl-reviewer (§3.23/§3.24); consumidor de aresta seria fiacao cerimonial — razao declarada, censada |
| `slo_ref` | `declared_latent` | idem — o SLO e verificado por medicao (measured_claims), nao por travessia |
| `harness_ref` | `reverse_index_traversal` | sdd-stochastic/impl-eval-executor: "fatias com IA" via `reverse_index[lens-21]` (evita duplicar evals) |
| `decision_ref` | `projection_block` | `transversal_decision_index` |
| `implements` | `skill_query` | `/status` — "que codigo materializa cada fatia" (v1.159.0) |
| `depends_on` | `projection_block` | `dependency_cycles` |
| `invalidates` | `skill_query` | `/brain-query invalidations` |
| `supersedes` | `skill_query` | `/brain-query`/`/brain-trend` (linhagem) |
| `covers` | `skill_query` | `/brain-query covers` |
| `tested_by` | `skill_query` | `/brain-query tested-by` |
| `derived_from` | `skill_query` | `/brain-query derived-from` |
| `sibling_of` | `projection_block` | `cohesive_sets` |
| `empirical_anchor` | `projection_block` | `core_drift_index` (+ `--restamp` do /canonize) |
| `empirical_anchor_reverse` | `projection_block` | `core_index`/`pointed_from_anchors` |
| `consults_canonical` | `projection_block` | `lens_portal_consultation_index` |
| `finding_returned_to` | `agent_step` | wave-reviewer §5.15/§5.16 + `/readiness` |
| `finding_closed_by` | `skill_query` | `/brain-query finding-closed-by` + `/readiness` (v1.159.0 — o pior write-only: prometia responder "o que fechou isto?" e ninguem perguntava) |

## Alias declarado de `manual_edges[].type` (v1.159.0)

| Alias | Normaliza para | Por que existe |
|---|---|---|
| `references` | `source` | ~97 pontos da prosa canonica (§5.12 do wave-reviewer, `/canonize`, os passos de leitura das lentes) instruem "declarar edges `references`" — e o tipo NUNCA esteve no catalogo: a aresta era descartada com warning `high` e o §5.12 encontrava zero e acusava a lente que consumiu (o fallback `empirical_anchor` segurava o canal). A semantica real e a de `source` (a lente que referencia `core/` e consumidora); o alias honra as instrucoes escritas com uma linha de motor, declarado aqui e em `edges_from_manual` — nunca silencioso. |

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
| `harness_ref`   | "spec referencia modelagem de harness (Lente 21)"  | slice-spec, delivery-cut                   | `consumer`      |
| `decision_ref`  | "spec referencia DECISAO TRANSVERSAL de lente"     | slice-spec, delivery-cut                   | `consumer`      |
| `implements`    | "spec -> CODIGO (`sources[].kind: code`)"          | slice-spec, task                           | `consumer`      |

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
| `finding_returned_to` | "relatorio de revisao devolve um achado ao artefato COMPETENTE para absorve-lo (lente, spec, ADR) — o canal de ENTRADA que faltava (v1.76.0+). Ate aqui o reviewer emitia para `reviews/**` e nenhuma lente consumia `reviews/**`: o pipeline detectava os proprios defeitos e o achado so voltava a modelagem por ato humano. Metadata: `finding_ref` + `finding_state: aberto \| absorvido \| recusado` + `owner_phase` (v1.121.0+ — `briefing\|modeling\|gate\|dag\|sdd\|impl\|operator\|external`; a FASE que deve absorver, trazida do bloco `suggested_actions[]`, que nao vira aresta, para o bloco que vira)" | nenhum (1-via; quem cobra e o `wave-reviewer` da onda seguinte, via 5.16) |
| `finding_closed_by` | "o artefato produtor declara QUAL achado fechou" | ADR, lente, spec | — |

---

## Regras de Status

`brain-map` computa `status` em cada rebuild ou execucao de `--check`:

- **`valid`:** o arquivo `to` existe; se `target_section` esta preenchido, a secao existe no arquivo (Grep `^#+\s+` matching o nome); `last_modified(to) <= last_modified(from)` (alvo estavel desde a criacao do edge).
- **`stale`:** o arquivo `to` existe; secao existe (se aplicavel); `last_modified(to) > last_modified(from)` **E o conteudo relevante mudou** (v1.84.0 — o mtime e a condicao de ENTRADA na decisao, nao o veredito). Sinal de que o destino mudou e o edge precisa ser revisado pela camada que o criou (spec-reviewer detecta como `modeling_drift`). A **causa** governa a severidade (`ANCHOR_RESOLUTION_PROTOCOL` §14.4):
  - **`semantic_drift`** — a fatia da **secao ancorada** mudou. `high`: e o unico caso em que o trecho de que alguem dependeu literalmente mudou debaixo dele.
  - **`content_changed`** — o arquivo mudou **fora** da secao ancorada, nao ha secao, ou nao ha linha de base. `medium`.
  - **`phase2_reprocessing`** (§4.1, benigno) — precede as duas causas acima, mas **nao** o touch.
  - **`touch` NAO e stale (v1.84.0).** mtime novo com conteudo relevante identico devolve `valid`. E a supressao de mudanca cosmetica que a §14.6 do protocolo de ancoras carregava como promessa **nao-implementada** desde a v1.34.0.
- **`broken`:** o arquivo `to` nao existe (`broken_cause: artifact_not_found`) OU o arquivo existe mas a `#secao` apontada nao resolve (`broken_cause: section_not_found` — **SECTION-ANCHOR DRIFT**: heading renomeado ou secao migrada por fragmentacao P19). OU o arquivo existe e nao declara bloco nenhum do tipo (`target_block_undeclared` (**v1.120.0+**) — o arquivo existe e **nao declara bloco nenhum** do tipo que a ancora endereca. Estas arestas nao foram escritas por autor nenhum: o motor as SINTETIZA de `task.spec_anchors.*` (`edges_from_spec_anchors`) e depois reportava a propria sintese como `section_not_found`, prescrevendo `auto-fix` de um heading renomeado que nunca existiu. Medido: de 108 quebras num projeto, **105 nunca foram escritas por ninguem**; prova por controle, as unicas 4 specs com `criterion_id` no frontmatter eram as unicas 4 com zero quebras. A cura e outra e a prescricao errada custa mais que a ausencia dela — declarar o BLOCO no alvo, nao reapontar o slug.). Bloqueante para spec-reviewer/wave-reviewer com severidade `critical`. A distincao de causa (v1.67.0+) habilita a cura deterministica da segunda classe — ver `_core/ANCHOR_RESOLUTION_PROTOCOL.md` §10.4 + a categoria de auto-fix `broken_section_anchor_with_renamed_heading` (`agents/transversal/brain-map.md` §2.1-bis).

> **`target_is_directory` (v1.95.0+).** O enum tinha dois valores e um **diretorio existente nao e nenhum dos dois**: o operador recebia `artifact_not_found` para um caminho que o `ls` encontra.
>
> **O erro e induzido pelo proprio substrato** — os temas de `core/` sao apresentados como pastas em toda a documentacao (`core/solution-design/{capability}/`, `core/system-planes/planes/{id}/`), entao apontar para a pasta e a leitura natural de quem seguiu o schema. Medido: quatro ocorrencias numa unica sessao, todas a mesma confusao.
>
> **Quando nao ha ambiguidade, nao ha o que decidir.** Diretorio com **um unico `.md`** — ou com um `README.md` — resolve para ele e emite `anchor_target_is_directory` (severidade `low`): a ancora e resolvida na rodada e o operador e avisado para que ela pare de depender da resolucao. So a ambiguidade real quebra, e com a causa certa — o que transforma a correcao em copiar-e-colar em vez de investigacao.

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
    track: trunk | branch                                  # v1.69.0+ — DERIVADO POR-ANCHOR (prefixo `briefing/branches/{NNN}-{slug}/`)
    branch_slug: string | null                             # v1.69.0+ — slug canonico do anchor, sem o prefixo `NNN-`
    notes: string | null
    stale_history: ... (igual aos outros edges)
    # NOVOS v1.8.0+ (apenas em empirical_anchor):
    core_artifact_briefing_version_at_last_update: string  # lido do header do core
    briefing_version_current: string                       # versao de referencia do anchor: do branch-briefing num anchor de
                                                           # branch (v1.69.0+), do trunk num anchor de trunk (ou fallback)
    drift_detected: bool                                   # true se drift > threshold low
    drift_magnitude: string | null                         # textual, PURAMENTE version-based: "1 minor + 2 patches behind"
                                                           # v1.71.0+ — o eixo de DIAS foi removido deste exemplo: ele nunca
                                                           # foi materializado. A view `v_core_drift` o exclui explicitamente e
                                                           # a doutrina v1.64.0 trata wall-clock como overlay de LEITURA do
                                                           # consumidor. Quem quiser escalar por tempo deriva de
                                                           # `node_core_meta.last_updated_at` (no `.db`) na leitura.
    drift_severity: enum | null                            # info | medium | high | critical (version-based)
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
   - **v1.77.0+ — `target_section` COMPOE a identidade.** Quando preenchido, e concatenado ao final do basis. Ate a v1.76.1 ele ficava de fora ("herdado do formato pre-0.11, preservado por idempotencia"), e isso **contradizia o `_core/ANCHOR_RESOLUTION_PROTOCOL.md` §6**, que declara literalmente que apontar `lens-01` e `lens-01#bc-pedidos` produz **DOIS** edges — *"sao informacoes diferentes (artefato inteiro vs secao especifica)"*. O motor produzia **um**: o segundo colidia na chave de `dedup_edges` e era descartado **em silencio**, de modo que **quanto mais preciso o autor da ancora, mais ele perdia**. A chave de dedup acompanha a mudanca.
   - **Migracao one-shot.** O re-chaveamento muda o `id` de todo edge com `target_section`. O rebuild da migracao computa TAMBEM o id no formato anterior e herda: `created_at` **sempre** (N ids novos nascidos do mesmo id antigo sao o mesmo edge semantico, reindexado com mais precisao) e `status`/`stale_history` **apenas quando o mapeamento e 1:1** — copiar historia para um leque de ids **fabricaria** transicoes que nenhum deles viveu. O report registra `edge_identity_migrated: N`.
   - **Re-hash unico em v1.71.0+ (edges de artefato de BRANCH).** Como o `node_id` de artefato de branch ganha o sufixo `@{branch_slug}` (ver `graph-snapshot-schema.md#node_index`), o input do hash muda para esses edges e **os ids deles sao recalculados na primeira rebuild pos-upgrade**. E deterministico e nao-recorrente: **um** `/brain-map rebuild` resolve, e a partir dai o id volta a ser estavel. Edges de trunk sao **inalterados** (o `node_id` de trunk nao ganha sufixo). O que muda de verdade nao e o id — e o fato de que, antes de v1.71.0, o edge de branch frequentemente **nem tinha** `from_node_id`/`to_node_id` resolvivel (colisao de node_id fazia o trunk sobrescrever a branch no `node_index`, deixando `None` nos ids do lado da branch) e caia no fallback path-based. O `created_at` do edge antigo nao e recuperado para o id novo — trata-se do mesmo edge semantico reindexado, e o diff de uma rebuild e o registro auditavel disso.
5. **Track-aware — derivacao por PATH (v1.71.0+), nao carimbo da track ativa.** `metadata.track`/`metadata.branch_slug` de um edge sao **derivados do path** do artefato que o originou: `from` (ou o anchor, nos `empirical_anchor`/`_reverse` desde v1.69.0) sob `branches/{NNN}-{slug}/` produz `(branch, slug-canonico)`; qualquer outro path produz `(trunk, null)`. Ate v1.68.0 o engine carimbava a track **ativa do rebuild** em todo edge — o que fazia a mesma aresta oscilar entre `trunk` e `branch` conforme a track em que a rebuild rodasse. A v1.71.0 fecha esse drift **a favor da derivacao ja prometida por este schema**. Ver a tabela em "Semantica de `metadata.track`" acima. Em leitura comparativa, edges de branch continuam sombreando edges de trunk com mesmo `(from, to, type)` — e a diferenca agora e que esse sombreamento e **estavel entre runs**, condicao para o skip rule de `agents/transversal/brain-map.md` e para o `canonical_divergences_index` funcionarem.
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
| `empirical_anchor` | **(v1.8.0+, documentado aqui em v1.71.0+)** header canonico de `core/{tema}/*.md` com `pointed_from_briefing: true` — cada entrada de `pointed_from_anchors[]` emite o par `empirical_anchor` (forward) + `empirical_anchor_reverse`. Nao vem do frontmatter do artefato do Brain, e sim do header do `core/`, por isso e origem propria. |
| `manual`        | edges adicionados via skill/agente (ex: `depends_on` declarado em ADR)                   |

Brain-map prioriza nesta ordem (de maior para menor precedencia: `frontmatter` > `anchor_refs` > `revision_adr` > `inline_link` > `manual`); um mesmo edge descoberto por multiplas fontes mantem `discovery_kind` da fonte de maior precedencia. Em particular, edge `invalidates` descoberto via `revision_adr` deduplica eventual entrada manual em `manual_edges[]` apontando para o mesmo ADR canonico.

**Nota v1.71.0+ sobre `empirical_anchor` na escada de precedencia:** `empirical_anchor` **nao participa** dessa escada — o engine o resolve com precedencia mais baixa que `manual` (default do lookup). Na pratica isso e inocuo: os tipos `empirical_anchor`/`empirical_anchor_reverse` so sao produzidos por essa origem, entao nao ha colisao de origem a desempatar. Documentado por honestidade de schema, nao como comportamento a mudar.

---

## Metadata declarada por tipo E PROJETADA (v1.97.0+)

Quando um EdgeType declara metadata propria — hoje `finding_returned_to`, com `finding_ref` + `finding_state` + `refusal_rationale` + **`owner_phase`** (v1.121.0+) —, ela passa a viajar **na projecao** (`edges.yaml`), e nao apenas na tabela do `.db`.

**Por que isso era um defeito, e nao uma omissao cosmetica.** O consumidor le a projecao: "graph-first" e o que o plugin manda, e o passo 5.16 do `wave-reviewer` filtra por `metadata.finding_state`. Com o campo ausente, ele resolvia os ids, lia `None` em todos, e concluia — **corretamente, dado o que enxergava** — que nenhum achado estava aberto. Medido: **11/11 arestas com o estado no `.db` e 0/11 na projecao**, enquanto o frontmatter das revisoes carregava **47 ocorrencias** de `finding_state: aberto`.

**A clausula de degradacao do agente nao protegia:** ela cobre a **chave ausente** no indice, e a chave estava la, com 11 entradas. A ausencia estava um nivel **abaixo** do que ela inspeciona.

**A lacuna era do MOTOR, nao do tipo.** A projecao era uniforme (`{track, branch_slug}`) para todos os EdgeTypes, entao **qualquer tipo futuro que declarasse metadata propria nasceria com o mesmo defeito**.

> **Regra derivada, que vale para todo consumidor:** quando um filtro por `metadata.X` encontra as entradas presentes e **nenhuma** com `X`, isso e **erro de projecao** e deve ser reportado — nunca um filtro que devolve zero. Zero e o sinal do sucesso, e e por isso que essa confusao e cara.

## `finding_ref` COMPOE a identidade (v1.97.0+)

A identidade da aresta era `(from, to, type[, target_section])`. Duas devolucoes distintas do **mesmo relatorio** para o **mesmo artefato** colapsavam numa aresta so, e a metadata — chaveada por `edge_id` — guardava **uma** das duas.

Medido: **14 devolucoes declaradas, 11 materializadas, 3 perdidas** — exatamente as tres em que dois findings distintos foram devolvidos ao mesmo alvo. E **a perda nao e o pior: a mistura de estados e.** Numa onda, um finding estava `absorvido` e o outro `aberto`; se a sobrevivente for a primeira, o revisor le "fechado" para um achado aberto, e o **detector de reincidencia** — que escala `medium` para `high` porque o achado voltou — **nunca ve a segunda volta**.

A justificativa e a mesma que a v1.77.0 escreveu para a secao: *"devolver ao artefato e devolver a uma secao dele sao DUAS devolucoes distintas"*. O caso mais frequente — **dois findings, um alvo** — nao tinha sido resolvido, e um relatorio tipico emite 3-5 findings com a lente competente sendo frequentemente a mesma. Aconteceu em **3 de 6 revisoes**.


## `closes_findings[]` — o artefato declara o que ele fechou (v1.98.0+)

**Nenhum artefato do plugin podia dizer "eu fechei aquilo".** A relacao existia numa direcao so: `revisao --finding_returned_to--> artefato competente` (v1.76.0). O caminho de volta — *quem resolveu isto?* — nao tinha campo, nao tinha aresta, e nao tinha como ser respondido sem ler prosa.

Medido: as **tres unicas provas de fechamento** de um projeto inteiro eram **linhas em prosa escritas a mao**, por habito, no meio do texto de tres ADRs. *Essas tres linhas eram o mecanismo inteiro — nada no plugin as exigia, validava ou sabia ler.* O custo de nao ter: **19% de falso-aberto** no inventario e uma sessao de auditoria manual para seis itens.

```yaml
closes_findings:                 # em QUALQUER artefato produtor (ADR, lente, spec)
  - review: "reviews/wave-5/_review.md"   # o relatorio que emitiu o achado
    finding_ref: "finding-001"            # qual achado
    action_ref: "action-2 | null"         # qual ACAO daquele achado (v1.98.0 — o
                                          #   estado vive na acao; um achado com
                                          #   tres acoes pode fechar em tres atos)
    rationale: string                     # POR QUE este artefato o fecha
```

**Tres coisas passam a ser mecanicas, e as tres eram impossiveis:**

1. **A reconciliacao vira uma JUNCAO** em vez de uma busca textual. Isso importa porque a busca textual **nao funciona**: um gap **reafirmado** usa as mesmas palavras de um gap **fechado** — os dois falam da mesma coisa. Medido, a heuristica por vocabulario devolveu **6 fechamentos** e a verificacao nominal devolveu **3**: **33% de falso positivo, na direcao OTIMISTA**. O caso limpo: a busca acertou uma linha que era **a tabela de gaps da propria lente reafirmando o problema**, e o classificador leu como resolucao. *Um detector que sub-reporta divida e pior que nenhum, porque produz confianca.*
2. **`finding_unabsorbed` ganha a evidencia** que hoje nao tem.
3. **O grafo ganha a aresta reversa `finding_closed_by`**, tornando *"o que fechou isto?"* respondivel sem ler prosa.

> **Enquanto o campo nao for universal, um detector construido antes dele DEVE exigir a citacao NOMINAL** (`finding-001`) e **nunca** a coincidencia de vocabulario — e reportar *"candidato, verificar a mao"* em vez de *"fechado"*.

**E a assimetria que isto corrige e a mesma que a v1.76.0 corrigiu um nivel antes**, reaparecendo um degrau adiante: la, o achado nao tinha como chegar ao artefato competente; aqui, o artefato competente nao tinha como responder.

## Compatibilidade com Schemas Existentes

Este schema **nao substitui** os blocos `sources[]`/`consumers[]` em lens-output-schema.md nem `anchor_refs[]` em slice-spec-schema.md/delivery-cut-schema.md. Eles continuam sendo a fonte primaria.

`{brain}/_graph/edges.yaml` e o **indice derivado** desses blocos. Se um schema de artefato muda, o indice e regenerado pelo brain-map; nenhum agente edita edges.yaml manualmente.

Edges adicionados manualmente (caso de `depends_on` declarado em ADR ou `invalidates` em revision-ADR) seguem o padrao `discovery_kind: manual` e sao preservados entre rebuilds.
