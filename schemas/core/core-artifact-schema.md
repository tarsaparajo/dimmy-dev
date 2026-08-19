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
pointed_from_anchors: array[string]            # paths das secoes do briefing que apontam para este artefato; preenchido por /canonize (alias historico /ingest --from-core). v1.69.0+: as entradas PODEM carregar paths de BRANCH — `briefing/branches/{NNN}-{slug}/branch-briefing.md#secao` (ou suas `parts/`). Lista PLANA: a dimensao de track e DERIVADA do path, nunca armazenada. Anchors de trunk e de branch COEXISTEM no mesmo artefato. Ver secao "Canonizacao track-aware" abaixo.
canonical_topic: string                        # tema da subpasta (auto-derivado de core/{tema}/); ex: "partner-discovery". Valores ESPECIALIZADOS (v1.21.0+, ver secao abaixo): harness_design, system_planes, strategic_mapping, security (v1.27.0+), architecture_vision (v1.43.0+), solution_design (v1.60.0+), component_orchestration (v1.62.0+), council (v1.62.0+), **foresight (v1.102.0+ — rodada DATADA e IMUTAVEL; ver `_core/NEGATIVE_SCOPE_PROTOCOL.md`)**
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
declared_artifact_count: integer | null         # v1.108.0+ — quantos artefatos o tema
                                               #   DECLARA ter. OPCIONAL, e o silencio e
                                               #   resposta valida: sem o campo, o detector
                                               #   nao emite nada.
# LEITOR: `hooks/brain_rebuild.py` -> `theme_count_mismatch` (medium), que compara
#   este campo com o `len()` do roster do tema no `core_index`.
#
# Ele existe porque a v1.103.0 implementou a recomendacao certa da forma errada:
# comparou a PROSA do README com o inventario, e mediu **87% de falso positivo**.
# `"O tema reune cinco artefatos"` (afirmacao de inventario) e
# `"expand-then-contract em quatro artefatos"` (contratos de schema) sao
# **gramaticalmente identicas** — nenhum refinamento de regex as separa.
# Ver `_core/DETECTOR_COMPARISON_INVARIANT.md`.
archetype: enum | null                         # A | B | C | D | E | F | G | H | I | J | K | L | M (auto-detectado por /empirical). Catalogo canonico em _core/EMPIRICAL_PROTOCOL.md#catalogo-de-arquetipos-canonicos-a-m
silence_canonization_alert: bool | null        # default false; true silencia aviso de pre-canonical
                                              # v1.94.0+ — DERIVAVEL, e a combinacao com P0 aberta e PROIBIDA
                                              #   (ver `foresight_measures[]` abaixo)

# --- Estado por medida de foresight (v1.94.0+) -----------------------------
# Toda medida do artefato carrega o par `[declarado|foresight, P0/P1/P2]` desde
# a introducao dos catalogos. O par diz de ONDE a medida veio e QUANTO ela
# importa — e nao diz **o que aconteceu com ela**. Uma medida `foresight, P0`
# permanece identica no artefato depois de ter sido modelada por uma lente e
# depois de ter sido propagada a uma spec: os tres estados sao **indistinguiveis
# no registro**, e a leitura natural do leitor a jusante e a mais pessimista
# (todas em aberto) ou a mais otimista (todas resolvidas) — nunca a verdadeira.
foresight_measures:              # so quando o artefato carrega medidas de foresight
  - measure: string              # a medida, como o corpo a enuncia
    priority: P0 | P1 | P2
    state: open | modeled | propagated | materialized | extinct
                                 # open:         ninguem absorveu ainda
                                 # modeled:      uma lente a MODELOU (com a ancora)
                                 # propagated:   virou criterio/DoD/contrato numa spec
                                 # materialized: v1.123.0+ — alguem CONSTRUIU a resolucao
                                 # extinct:      v1.123.0+ — a pergunta deixou de existir
    absorbed_by: string | null   # a ancora que SUSTENTA `modeled`/`propagated`
                                 #   Estado sem ancora e afirmacao sem lastro: proibido.
    # v1.123.0+ — DECIDIDO nao e CONSTRUIDO, e o vocabulario era um so.
    #
    # O plugin modela fases: uma lente DECIDE, uma fatia CONSTROI. Isso e
    # correto e e a espinha do metodo. Mas ate aqui um item ficava `modeled` e
    # nada distinguia *"a lente decidiu como resolver"* de *"alguem construiu a
    # resolucao"*.
    #
    # Medido: um P0 de infraestrutura declarado "fechado como decisao de
    # modelagem" — honesto no genero da lente, que decide e nao constroi. NADA
    # downstream construiu, e o estado corrente era: decisao tomada,
    # materializacao ZERO, **nenhum gate acusando**. Um leitor razoavel conclui
    # que o assunto esta resolvido.
    closed_as_decision: string | null  # a ancora do artefato que DECIDIU
    materialized_by: string | null     # a ancora do artefato que CONSTRUIU
    # v1.123.0+ — o TERCEIRO desfecho, que era o unico normal sem nome.
    #
    # Uma mudanca de premissa esvazia pendencias sem que ninguem as responda.
    # Medido: 6 pendencias abertas + 1 deferral esvaziados por uma mudanca de
    # premissa externa; os itens de checklist NUNCA foram executados. O
    # vocabulario disponivel era `[RESOLVIDO]` e nada mais — um espaco de DOIS
    # estados. Marcar como resolvido AFIRMA que alguem decidiu; deixar aberto
    # afirma que ha trabalho. **As duas sao falsas, e a primeira engana para
    # cima**: um gate de go-live que conte "resolvidos" contaria 7 a mais.
    #
    # A extincao por mudanca de premissa e um DESFECHO NORMAL de pendencia, nao
    # uma excecao — e era o unico desfecho normal que o plugin nao sabia nomear.
    extinct_at: string | null          # ISO-8601 (obrigatorio quando `extinct`)
    extinct_reason: string | null      # POR QUE a pergunta deixou de existir
                                       #   O checklist original fica PRESERVADO no corpo,
                                       #   comentado: ele frequentemente documenta um
                                       #   achado real, e a premissa pode voltar.
                                       #   Os contadores `launch_*` NAO somam `extinct`
                                       #   aos resolvidos.
# LEITOR: `/status`, `gap-radar` (P0 `open` entra no `outstanding_obligations`),
#   `briefing-ingest` (ao canonizar, so as `open` viram trabalho novo),
#   `hooks/brain_rebuild.py` (a combinacao proibida abaixo).
#
# v1.102.0 — O CAMPO TINHA DETECTOR E NAO TINHA PRODUTOR.
#
# A v1.94.0 criou `foresight_measures[]` e o finding `silenced_with_open_p0`.
# Medido depois: **zero produtores**. Os quatro schemas especializados
# (`security`, `devops`, `compliance`, `data-vision`) nao herdavam o bloco;
# nenhum agente o escrevia. A consequencia e aritmetica e total:
# `open_p0_count` e **sempre 0**, entao `silenced_with_open_p0` e
# **inalcancavel para sempre** — um detector que nao pode disparar nao e um
# detector fraco, e uma linha morta que **parece** cobertura.
#
# E o modo de falha e o pior tipo: quem audita o plugin encontra o finding
# declarado, encontra o campo declarado, e conclui que o caso esta coberto.
#
# Correcao em tres partes, e nenhuma sozinha resolve:
#   (1) os 4 schemas especializados HERDAM o bloco (declarado neste arquivo);
#   (2) os 4 agentes escritores o preenchem ao materializar (o espelho — uma
#       mudanca de schema so esta completa quando entra no agente que escreve);
#   (3) `foresight_measures_missing` (`medium`): artefato cujo corpo carrega o
#       par `[foresight, P0/P1/P2]` e cujo frontmatter nao tem o bloco. E o
#       detector RECIPROCO — sem ele, a ausencia do bloco continua sendo
#       indistinguivel de "este artefato nao tem medidas de foresight".

# > **Combinacao PROIBIDA (v1.94.0+): P0 em `open` + `silence_canonization_alert: true`.**
# >
# > O silenciador existe para um caso legitimo — o tema e pre-canonical **por
# > decisao**, e o aviso de idade e ruido. Mas ele silencia o aviso **inteiro**,
# > inclusive quando o artefato carrega uma medida **critica em aberto**: e ai o
# > silenciador deixa de suprimir ruido e passa a **suprimir sinal**.
# >
# > As duas afirmacoes sao contraditorias: *"nao ha urgencia em canonizar isto"*
# > e *"ha uma medida P0 que ninguem absorveu"*. O motor emite
# > `silenced_with_open_p0` (severidade `high`) — e a cura nao e apagar o
# > silenciador, e resolver a P0 ou rebaixa-la com razao registrada.
 > 14 dias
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
   - `briefing_version_at_last_update` = briefing.version corrente **da track do PROPRIO artefato** (v1.71.0+), derivada dos seus `pointed_from_anchors[]` — ver "Track do stamp de versao" abaixo. (Historico v1.69.0–v1.70.0: era a versao da track **ativa** no momento da edicao.)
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

## Canonizacao track-aware (v1.69.0+, Canonize 360; lado de escrita fechado em v1.71.0+, Graph Integrity 360)

> **Fonte normativa:** `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1. Esta secao e o reflexo do contrato no cabecalho do artefato — em divergencia, o §4.8.1 governa.

A distincao que sustenta tudo: **o ARTEFATO permanece global; o APONTAMENTO passa a ser track-aware.**

1. **O artefato nao muda de natureza.** `{repo-root}/core/` continua **GLOBAL e nao track-scoped** — uma unica copia por tema, comum a trunk e a todas as branches, sem overlay esparso de branch. Tudo em §4.8 (e nas demais secoes deste schema) permanece valido.
2. **O apontamento resolve pela track ativa.** `/canonize` grava o bloco "Apontamento Canonico" no briefing da track ativa: `type=trunk` -> `briefing/parts/<part>.md` (comportamento historico); `type=branch` -> `briefing/branches/{NNN}-{slug}/branch-briefing.md` (ou suas `parts/` quando fragmentado por P19). O bump de versao acompanha o alvo — canonizar em branch bumpa a versao do proprio `branch-briefing.md`, **nunca** a do trunk. O hook (`update_core_header_timestamp`) carimba `briefing_version_at_last_update` com a versao da track **do proprio artefato** — ver o item 2-bis abaixo.

2-bis. **Track do stamp de versao — o lado de ESCRITA da costura (v1.71.0+).** `briefing_version_at_last_update` e carimbado contra a track **do proprio artefato**, derivada dos seus `pointed_from_anchors[]` pela mesma regra do item 3 (prefixo `briefing/branches/{NNN}-{slug}/` ⇒ branch; sem prefixo ⇒ trunk; anchors mistos ⇒ **trunk**, pelo rollup trunk-dominante do item 4). **Nao** contra a track que por acaso estava ativa quando o arquivo foi editado.

   **Por que:** a v1.69.0 tornou o lado de **leitura** track-aware (o `core_drift_index[]` compara cada anchor contra a versao do briefing **daquele** anchor), mas deixou o lado de **escrita** carimbando pela track ativa. A costura ficava aberta no caso mais banal: um artefato ancorado **so no trunk**, editado enquanto uma branch estava ativa, era carimbado com a versao do `branch-briefing.md` — e depois comparado, na leitura, contra a versao do **trunk**. Duas escalas de versao diferentes no mesmo par, produzindo drift fantasma (ou, no sentido oposto, mascarando drift real quando a versao da branch estava a frente). Derivar o stamp dos anchors coloca escrita e leitura na mesma regua. O `/canonize` em branch continua funcionando exatamente como o item 2 descreve — a diferenca e que a branch so governa o stamp de artefatos que **ela de fato ancorou**.

   **Fallback do pre-canonical.** Um artefato com `pointed_from_anchors: []` — o caso de todo artefato **pre-canonical**, e tambem o do passo 2 da politica de geracao (header injetado no primeiro Write, antes de qualquer `/canonize`) — nao tem de onde derivar track: resolve para **trunk**, e o stamp usa a versao de `briefing/briefing.md`. E o mesmo default do rollup `derive_track_from_anchors` no grafo, entao header e snapshot nunca discordam. Fallback secundario preservado de v1.69.0: quando o anchor resolve para uma branch mas o `branch-briefing.md` daquela branch nao e legivel, cai para a versao do trunk — degradacao graciosa, nunca aborto de escrita nem drift falso.
3. **`pointed_from_anchors[]` admite anchors de branch.** Entrada com prefixo `briefing/branches/{NNN}-{slug}/` = anchor de **branch**; sem esse prefixo = anchor de **trunk**. O campo continua uma **lista plana de paths**: a dimensao de track e **derivada do path**, nunca um campo novo. Um mesmo `core/{tema}/` pode carregar anchors de trunk **e** de branch simultaneamente — o caso normal de um substrato ja canonizado no trunk que uma branch reaponta.
4. **`branch_slug` canonico sem prefixo numerico.** A pasta no filesystem e `{NNN}-{slug}` (indice cronologico zero-padded), mas o `branch_slug` canonico usado em manifestos, no grafo e nas mensagens **nao carrega o prefixo** (`_core/BRANCH_FOLDER_NAMING.md`). No grafo, `track`/`branch_slug` do node `core:` e das entradas de `core_index[]`/`core_drift_index[]` sao derivados desses anchors; anchors mistos (slugs diferentes) resolvem para `trunk` no rollup do node — **trunk-dominante**, pois o artefato e compartilhado.
5. **Deteccao de drift acompanha a track.** Um artefato ancorado em branch compara sua `briefing_version_at_last_update` contra a versao do **branch-briefing**, nao contra a do trunk (`schemas/_graph/graph-snapshot-schema.md#core_drift_index`).
6. **Registro no manifesto da branch.** Canonizar em branch registra o efeito em `branch-manifest.md#impact.transversal_reruns[]`: `canonized_in_branch: true`, `canonical_anchors[]` (os paths gravados) e `canonization_promotion: pending`.
7. **Ciclo de vida — promocao no merge, reversao no abandono.** No **merge**, cada rerun com `canonized_in_branch: true` tem seu bloco "Apontamento Canonico" apresentado lado a lado com a secao correspondente do trunk e, sob **aprovacao humana explicita**, promovido cirurgicamente ao `briefing/parts/<part>.md` do trunk — os anchors de branch nos headers de `core/` sao trocados por anchors de trunk e `canonization_promotion` vira `promoted` (em recusa: `reverted` + remocao dos anchors de branch). No **abandono**, os anchors `briefing/branches/{NNN}-{slug}/` sao removidos dos `pointed_from_anchors[]` dos `core/` afetados, `canonization_promotion` vira `reverted`, e roda `/brain-map rebuild` ao final.
8. **Guard.** Branch `merged`/`abandoned` cujos `core/` ainda carregam anchors daquela branch, ou cujo `transversal_reruns[].canonization_promotion` permanece `pending`, e drift — finding `branch_canonization_desync` do `/plugin-coherence-check` (irmao de `core_refresh_pending_merge_desync`).

**Sem campo novo no header.** O contrato completo e: o trio de v1.66.0 (`refreshed_by_branch`, `refresh_pending_merge`, `track_origin`) + a track **derivada do path** dos `pointed_from_anchors[]`. Adicionar um campo de track ao frontmatter e anti-padrao — duplicaria uma informacao ja derivavel e abriria espaco para dessincronia.

**Fora de escopo — permanecem trunk-only:** o bootstrap de artefato empirico (`/empirical`) e o Strategic Mapping (`/strategic-map`, `/strategic-def`). O que se tornou track-aware e a **canonizacao** de substratos `core/`, nao a criacao deles.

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
    - "briefing/parts/04-monetization.md#partner-discovery-engine"      # anchor de TRUNK
    - "briefing/branches/007-add-pix/branch-briefing.md#partner-discovery-engine"   # v1.69.0+ — anchor de BRANCH (coexiste)
  incoming_anchors_count: 5    # via reverse_index
  outgoing_anchors_count: 0    # core nao aponta para Brain explicitamente
  # v1.69.0+ — track/branch_slug do node NAO vem do header: sao DERIVADOS destes
  # anchors (trunk-dominante quando ha anchors de trunk ou slugs mistos, como acima).
  # Ver schemas/_graph/graph-snapshot-schema.md#node_index.
  track: trunk
  branch_slug: null
```

---

## Referencias

- `_core/CORE_FOLDER_PROTOCOL.md` — doutrina canonica completa
- `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8 + §4.8.1 — **normativo** da natureza global do `core/` e da canonizacao track-aware (v1.69.0+)
- `_core/BRANCH_FOLDER_NAMING.md` — pasta `{NNN}-{slug}` no filesystem vs `branch_slug` canonico sem prefixo numerico
- `_core/ANCHOR_RESOLUTION_PROTOCOL.md` — resolucao de path
- `_core/TIMESTAMP_PROTOCOL.md` — geracao de timestamps canonicos
- `schemas/_graph/edge-schema.md` — tipo `empirical_anchor` (v1.8.0+)
- `agents/briefing/briefing-ingest.md` — modo `--from-core`
- `agents/transversal/brain-map.md` — varredura de `core/` + materializacao de edges
- `agents/briefing/briefing-radar.md` + `agents/transversal/gap-radar.md` — deteccao de drift

## `primary_input` — contra o QUE este tema se compara (v1.126.0+)

```yaml
primary_input: briefing | core/{outro-tema}/     # OBRIGATORIO
primary_input_rationale: string
derived_from_version: string | null              # a versao/commit do insumo primario
                                                 #   contra a qual este tema foi reconciliado
```

**O `{topic} refresh` computa o diff contra `primary_input`, nao contra o briefing por convencao.**

Medido, com o commit na mao: um tema de **segunda ordem** — cujo conteudo **deriva de outro tema de `core/`**, nao do briefing — passou por uma reconciliacao. O relatorio dela, escrito no proprio artefato, diz: *"o diff do **briefing** entre X e Y mostra…"*. **O insumo primario daquele tema nao e o briefing.** No mesmo commit, o tema-fonte ganhou **cinco secoes novas**; o tema derivado recebeu **42 linhas em 17 arquivos** — quatro por arquivo, ou seja, **so cabecalho**. **Sete unidades de conteudo ficaram sem contrapartida**, e o indice de drift ficou em **zero** para elas, porque o carimbo tinha sido atualizado.

**A dependencia era declarada em PROSA e nao em CAMPO.** A skill do tema derivado diz que o tema-fonte e *"pre-condicao HARD"* — o que governa a **ordem de criacao** e **nao e lido por nada no momento do refresh**, de modo que o diff unidirecional aponta, por default, para o briefing.

> **Sem isto, um tema derivado e estruturalmente incapaz de detectar o proprio atraso** — ele carimba a versao do briefing, que pode estar corretissima, enquanto **a fonte de que ele depende mudou sem que nada compare os dois**.

Quando o insumo e outro tema de `core/`, o drift e a distancia ate o **ultimo commit dele**, e nao ate a versao do briefing.

## `content_divergence_index` — o indice mede VERSAO e se chama DIVERGENCIA (v1.126.0+)

O `core_drift_index` compara `briefing_version_at_last_update` com a versao corrente do briefing, e a escada de severidade deriva da distancia entre as duas. **Um tema carimbado na versao corrente tem zero linhas no indice — por construcao, e independentemente do que ele diga.**

O caso medido, e ele e um par:

> O briefing acrescentou uma **sexta origem** a um orcamento, levando o total de `4,2` para `4,5`.
>
> **Tema A** carimbava a versao corrente, tinha **zero linhas** no indice — e declarava `4,2`, somando **cinco** origens. *Carimbo certo, conteudo errado.*
>
> **Tema B** declarava `4,5` corretamente — e carimbava a versao anterior, aparecendo com **20 linhas**. *Conteudo certo, carimbo errado.*
>
> **O indice enxergou B e foi cego a A.** E B nao precisava de nada alem de um carimbo.

**O agravante mede a superficie real:** a divergencia de A tinha **cinco irmas** noutro tema — tambem carimbado como em-dia, tambem com zero linhas —, e **uma delas era uma constante de codigo**. **Seis arquivos, dois temas, zero sinal** — encontrados por uma varredura textual rodada **por outra razao**, nao por nenhum mecanismo do plugin.

**E o `--restamp` nao alcanca.** Ele e bem desenhado e resolve o problema **oposto** — separa *"o briefing mudou onde o tema ancora"* de *"o briefing mudou em outro lugar"*, cruzando o diff com `empirical_anchor_reverse`. **Mas ele so roda sobre temas que estao NO INDICE.** Um tema carimbado na versao corrente nunca entra na lista, e portanto **nunca e triado**.

```yaml
core_drift_index:
  - # ... campos atuais ...
    drift_kind: version_distance | content_divergence   # v1.126.0+

content_divergence_index:            # v1.126.0+ — INDEPENDENTE da versao
  - claim: string                    # a afirmacao, como o TEMA a escreve
    theme: string
    file: string
    briefing_anchor: string          # onde o briefing afirma o mesmo
    briefing_value: string
    theme_value: string
    detected_by: derived_quantity | enumerated_list | named_constant
```

**A alimentacao nao precisa de NLP, e e isso que torna a proposta viavel.** Tres detectores mecanicos cobrem o caso medido:

1. **grandeza derivada** — uma soma declarada (`total 4,5`) confrontada com as parcelas enumeradas ao lado dela;
2. **lista enumerada** — *"as cinco origens"* / *"as seis"* contra a contagem de itens que a seguem;
3. **constante nomeada** — um literal em bloco de codigo com o mesmo nome canonico de um valor do briefing.

**E a regra que da dentes:** **um tema nao pode ser carimbado na versao corrente enquanto tiver linha aberta no indice de divergencia.** Hoje o carimbo e a unica afirmacao que o sistema faz sobre um tema, e ele afirma **QUANDO** o tema foi lido — nunca **SE** o que ele diz ainda e verdade.
