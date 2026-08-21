# Schema: Plano de Implementacao

**Tipo:** Schema de saida estruturada
**Consumidores:** sdd-planner agent, impl-orchestrator, skills /plan, /implement
**Fase:** SDD (secao 7 do Pipeline SDD)
**Referencia canonica:** _core/SDD_PIPELINE.md
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) e a identidade. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Estrutura

```yaml
---
id: "impl-plan-{delivery-id}"
schema_version: "1.0"
project_slug: "{project-slug}"
delivery_ref: "delivery-{id}"
slice_spec_ref: "slice-spec-{delivery-id}"
date: "{ISO-8601}"
status: draft | approved | in_progress | completed

# Active Track (canon: _core/ACTIVE_TRACK_RESOLUTION.md) — herdado do delivery-cut/slice-spec
active_track:
  type: trunk | branch
  branch_slug: string | null      # preenchido quando type=branch

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                          # spec e recorte que originam o plano — alimenta edges derived_from
  - path: string
    type: slice_spec | delivery_cut | adr | other
    description: string
consumers: []                     # back-filled pelo brain-map — tasks geradas a partir deste plano
manual_edges: []                  # edges declaradas explicitamente fora de sources
# Cada manual_edge:
#   - to: string
#     type: <EdgeType do catalogo canonico — schemas/_graph/edge-schema.md, Secao "Catalogo de Tipos">
#     rationale: string
#     target_section: string | null

# v1.112.0 — o que a TOOLCHAIN precisa saber fazer para que este plano seja
# verificavel. Canon: `_core/VERIFICATION_CONTRACT.md`.
#
# O `capability_probe` (v1.75.0) pergunta *"o instrumento existe?"* item a item,
# na hora de rodar. Este campo pergunta antes e no plural: **"a maquina onde
# isto vai rodar sabe fazer as coisas que este plano PRESSUPOE?"** — e a
# diferenca entre as duas perguntas e o achado de maior alcance do conjunto.
#
# Medido: uma fatia inteira — **43 testes, 7 portoes, 1 QA, 1 revisao** —
# entregue com o detector de corrida **DESLIGADO por falta de compilador C**.
# Tudo verde. Ligado na fatia seguinte, a **primeira** coisa que ele achou foi
# uma **corrida real no nucleo**. Nenhum artefato registrava a ausencia: um
# detector que nao roda nao reprova, e **a ausencia nao deixa rastro**.
#
# LEITORES: `/task` e `/implement` confrontam cada capacidade com o que a
# maquina tem ANTES de despachar; `impl-reviewer` emite
# `capability_absent_silently` (`critical`) quando um item foi dado como
# coberto por um instrumento que nao estava disponivel.
toolchain_capabilities:
  - capability: string            # ex: "race detector", "compilador C (cgo)", "mutation runner",
                                  #     "fuzzer", "sanitizer de memoria", "parser de AST da linguagem X"
    required_by: [string]         # os criterios/testes/portoes que DEPENDEM dela
    probe: string                 # o comando que responde se ela existe (nao a suposicao)
    probe_predicate: string       # a condicao decidivel sobre a saida do probe
    status: available | absent | unknown   # `unknown` so antes da primeira execucao
    absent_impact: degraded | blocking | none
                                  # `degraded` = a fatia entrega, e os `required_by` NAO contam
                                  #   como verificados; `blocking` = a fatia nao deve ser despachada.
                                  # NUNCA `none` quando `required_by` e nao-vazio: se nada depende
                                  #   dela, a capacidade nao devia estar declarada.

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id do snapshot do grafo consultado durante a producao deste plano.
# Permite ao impl-reviewer auditar leitura parcial (P19) e detectar producao sobre snapshot stale.
evidence:
  graph_snapshot:
    run_id: string                # run_id de _graph/index.yaml consultado (ULID|UUID)
    consulted_at: string          # ISO-8601 do momento da consulta
    stale_at_read: boolean        # true se /brain-map check reportou diff e usuario optou prosseguir
---
```

> **Nota sobre o grafo.** O `brain-map` deriva edges a partir de `sources`, `local_adrs[].global_adr_ref` (edges `depends_on`) e referencias a contratos. `manual_edges` cobre o que nao e derivavel. `consumers` e back-filled.

## Corpo do Plano

### 1. Visao Geral

```yaml
overview:
  goal: string                    # objetivo da implementacao
  subsystem: string               # subsistema alvo
  flow_policy: contract_first_sequential | contract_first_parallel_mock | expand_contract_coordinated
  flow_policy_rationale: string   # por que esta politica
  estimated_task_count: integer   # numero estimado de tasks
  risks:
    - risk: string                # descricao do risco
      mitigation: string          # mitigacao
      probability: low | medium | high
      impact: low | medium | high
```

### 2. Fatias Internas

```yaml
# v1.125.0 — o plano e PROSA; a fronteira e MECANICA.
#
# A fatia interna declara o caminho de destino, e **nada comparava esse
# caminho com as regras de fronteira do projeto**. Medido: o plano declarou
# uma fatia interna com destino numa camada que a configuracao do linter de
# arquitetura PROIBE — com trinta linhas de comentario explicando por que.
# **A fronteira venceu, corretamente**, e o custo foi descobri-lo na primeira
# compilacao, depois de o plano ter passado por revisao.
#
# *Quando os dois discordam, quem esta errado e sempre o plano* — e e barato
# dizer isso na hora de escreve-lo, nao tres dias depois.
#
# v1.151.0 — TRES CORRECOES no que a v1.125.0 declarou:
#
#   1. **O campo de caminho nao existia.** O comentario dizia "`scope` declara
#      o caminho de destino"; o unico campo declarado era `subsystem_scope`,
#      que carrega um SUBSISTEMA, nao um caminho. `scope_verified_against`
#      apontava um arquivo de regra de fronteira e nao havia o que confrontar
#      com ele. O campo agora existe e se chama `writes_to[]` — o mesmo nome e
#      a mesma forma que o `task-schema` §writes_to ja usa para exatamente
#      isto (Principio 4: nao reinventar nomenclatura). Nomes iguais para a
#      mesma coisa em duas alturas do pipeline sao o que torna a agregacao
#      fatia <- tasks possivel sem tradutor.
#
#   2. **Os dois campos estavam FORA do item de lista.** Indentados a 4
#      espacos antes do `- slice_id:`, eram chaves do mapa `internal_slices`,
#      nao da fatia interna — e `internal_slices` nao pode ser mapa e
#      sequencia ao mesmo tempo. Nenhum plano real poderia te-los preenchido
#      na posicao certa, porque a posicao certa nao estava escrita.
#
#   3. **O passo prometido no `/plan` nao existia.** A doutrina
#      (`_core/CODE_AS_SUBSTRATE_PROTOCOL.md` §"o plano que e prosa contra a
#      fronteira que e mecanica") prometia "um passo no `/plan`"; medido em
#      v1.151.0: ZERO ocorrencias em `skills/plan/SKILL.md` e em
#      `agents/sdd/sdd-planner.md`. E prometia que o conflito viraria "finding
#      no `spec-review`" — que **nao le `impl-plan`** (zero ocorrencias) e roda
#      ANTES do `/plan`. O passo agora vive onde o artefato nasce (`/plan`), e
#      o leitor e o `/task`, que e quem consome o plano.
internal_slices:
  - slice_id: string              # identificador
    name: string                  # nome da fatia interna
    description: string           # o que e implementado
    dependencies: string[]        # slice_ids que devem estar prontas antes
    subsystem_scope: string       # subsistema (fatias internas a subsistema)
    writes_to:                    # [] quando a fatia interna nao escreve arquivo
      - path: string              # relativo ao app; glob permitido
        kind: production | test | config | infra
    scope_verified_against: string | null   # o arquivo de regra de fronteira consultado
    scope_conflict: string | null           # a divergencia, quando houver
    type: delivery | spike        # spike = codigo descartavel -> termina em ADR
    spike_adr_ref: string | null  # se spike, ADR que produz
```

**`writes_to: []` e uma declaracao, nao uma omissao.** Uma fatia interna de
analise ou documentacao legitimamente nao escreve arquivo de codigo; o que nao
pode e o campo ausente, porque ausente e indistinguivel de esquecido — e a
diferenca entre os dois tem curas opostas (`_core/EMPTY_EXTRACTION_INVARIANT.md`).

**`scope_verified_against: null` tambem e declaracao:** significa *"o projeto
nao declara arquivo de regra de fronteira"*, e nesse caso `scope_conflict` e
`null` por construcao. O que o `/task` recusa e o par
`scope_verified_against != null` **com** `scope_conflict != null` — o caso em
que a regra foi consultada e discordou.

### 3. Sequenciamento

```yaml
# (v1.156.0 — o bloco que dois produtores escreviam SEM schema.) O `/plan`
# passo 7 e o `sdd-planner` §3 declaram `slice_coverage` desde a v1.139.0, o
# `task-schema` o cita como LEITOR das cinco familias de id — e este schema
# nunca o declarou: campo com dois escritores, um leitor citado e nenhum
# contrato. A forma abaixo e a que os produtores ja escrevem.
slice_coverage:
  universe_source: string          # de onde vem o universo de ids (a spec da fatia)
  universe_size: integer           # ids declarados pela spec (ac/dod/invariantes/slos/cenarios)
  covered_by_tasks: integer        # ids com aresta de task (#ac-*/#dod-*/...)
  uncovered: [string]              # ids SEM task — NOMEADOS, nunca so contados
  # `slice_coverage_incomplete` (medium, nao bloqueante — /plan): id sem task e
  # sem razao registrada; pode ser coberto por outra fatia, o que nao pode e o silencio.

sequencing:
  phases:
    - phase_name: string          # nome da fase (ex: "Contratos", "Testes", "Implementacao core")
      slices: string[]            # slice_ids nesta fase
      can_parallelize: boolean    # se as slices podem ser feitas em paralelo
      gate_before_next: boolean   # se precisa de aprovacao antes da proxima fase
      stable_order: boolean       # v1.80.0+ — a ordem dentro da fase e DETERMINISTICA?
                                  #   Ordenacao topologica NAO E UNICA: sem criterio de desempate
                                  #   declarado, duas execucoes do mesmo plano produzem ordens
                                  #   diferentes. Quando o tier compartilha substrato (arvore de
                                  #   fixture, banco, porta), a ordem variavel torna o verde um
                                  #   SORTEIO — e qualquer arquivo novo re-embaralha o conjunto.
                                  #   `true` exige desempate declarado (default canonico: caminho
                                  #   relativo, lexicografico).
```

### 4. Decisoes Locais (ADRs locais)

```yaml
local_adrs:
  - adr_id: string                # identificador local (ex: "local-adr-001")
    title: string                 # titulo
    decision: string              # decisao
    scope: slice | subsystem | named_set
    scope_name: string            # nome do escopo
    global_adr_ref: string | null # ADR global que refina (nunca contradiz) — path-ancora
    rationale: string             # racional
    promotable: boolean           # se pode ser promovido a ADR global
    storage_path: string          # path-ancora onde o local-ADR e gravado, derivado da active_track:
                                  #   trunk:  "sdd/plans/local-adrs/{adr-id}-{slug}.md"
                                  #   branch: "sdd/branches/{branch-slug}/plans/local-adrs/{adr-id}-{slug}.md"
                                  # Template: templates/brain/local-adr.md
    # v1.121.0+ — `residual_risks[]` no local-ADR, como no ADR global.
    #
    # O template `templates/brain/local-adr.md` descreve o bloco desde a
    # v1.98.0 e **nenhum schema o declarava**: o `sdd-planner` produz o
    # local-ADR a partir DESTE bloco, entao o que nao esta aqui nao e escrito.
    # Medido: dos 173 artefatos de decisao congelada de um projeto real, **145
    # eram local-ADRs** — a maior populacao, e a de zero declaracoes.
    #
    # DATE-GATE: exigido em local-ADR criado a partir da v1.121.0.
    residual_risks:
      - premise: string           # a premissa sobre o MUNDO que esta decisao pressupoe
        load_bearing_for: string  # o que esta decisao sustenta sobre ela
        if_fails: string          # o que cai junto se ela for falsa
        verification: string | null
        verification_state: verified | refuted | partial | unverified
        verified_at: string | null
        owner: string | null
```

> **Storage de local-ADRs.** Cada local-ADR e materializado em arquivo proprio em `sdd/plans/local-adrs/` (trunk) ou `sdd/branches/{slug}/plans/local-adrs/` (branch), seguindo `templates/brain/local-adr.md`. O bloco `local_adrs[]` no impl-plan registra metadado + ponteiro (`storage_path`); o conteudo completo (contexto, racional, consequencias) vive no arquivo apontado. Permite que o `brain-map` materialize edges `depends_on` para `global_adr_ref` e que o `gap-radar` valide referencias.

### 5. Politica de Fluxo Declarada

```yaml
flow_policy_declaration:
  policy: contract_first_sequential | contract_first_parallel_mock | expand_contract_coordinated
  rationale: string               # por que esta politica para esta entrega
  contract_changes:
    - contract_ref: string        # referencia ao contrato
      change_type: new | breaking | non_breaking | deprecation
      old_version: string | null  # versao anterior (se existente)
      new_version: string         # nova versao
  mock_strategy: string | null    # como mocks serao derivados (se paralelo com mock)
  coexistence_plan: string | null # plano de coexistencia (se expand-contract)
  cleanup_trigger: string | null  # criterio de cleanup da versao antiga (se expand-contract)
```

---

## Regras de Validacao

1. Fatias internas devem estar dentro de um unico subsistema — cross-subsistema exige contrato versionado.
2. Spikes terminam em ADR, nunca em codigo mergeado.
3. ADRs locais nunca contradizem ADRs globais — contradicao e reabertura de Gate.
4. Mudanca coordenada cross-subsistema exige politica de fluxo declarada e testes de contrato.
5. Expand-contract exige `cleanup_trigger` definido (telemetria confirma zero trafego na versao antiga).
6. O plano NAO e Gantt — e sequenciamento logico com dependencias explicitas.
7. Quando executor e agente de IA: task sizing encolhe e contrato fica mais apertado.
8. **Evidence graph_snapshot obrigatorio (P16, v1.2.0+).** Todo plano gravado DEVE declarar `evidence.graph_snapshot.run_id` apontando para o `run_id` de `_graph/index.yaml` consultado pela skill produtora antes do write. `consulted_at` deve refletir o momento da consulta. `stale_at_read: true` quando o usuario optou prosseguir apos `/brain-map check` reportar diff. Plano sem `evidence.graph_snapshot.run_id` e bloqueado pelo impl-reviewer (categoria `graph_evidence_missing`, severidade `critical`); com `stale_at_read: true` recebe finding `produced_against_stale_snapshot` (severidade `high`, nao bloqueante — auditavel).

9. **`local_adrs[].residual_risks[]` obrigatorio no fecho (v1.121.0+, date-gated).** Todo local-ADR declara pelo menos uma premissa sobre o MUNDO com `verification_state`, ou declara explicitamente `residual_risks: []` com a razao ao lado. **O bloco tinha leitor desde a v1.98.0 e nenhum escritor** — o template o descrevia e nenhum schema o declarava, e o `sdd-planner` produz o local-ADR a partir do schema: o que nao esta declarado nao e escrito. Medido: **145 local-ADRs, zero declaracoes**. **Nao cobrado em local-ADR criado antes da v1.121.0.** Ver `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md`.
