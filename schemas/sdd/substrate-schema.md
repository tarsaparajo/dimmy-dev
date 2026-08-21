# Schema: Consolidacao de Substrato SDD

**Tipo:** Schema de saida estruturada
**Consumidores:** sdd-substrate agent, skill /spec
**Fase:** SDD (secao 1 do Pipeline SDD)
**Referencia canonica:** _core/SDD_PIPELINE.md
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

---

## Estrutura

```yaml
---
id: substrate
schema_version: "1.0"
project_slug: "{project-slug}"
last_updated: "{ISO-8601}"
status: valid | stale | incomplete
prerequisite_check:
  all_12_present: boolean         # todos os 12 artefatos pre-requisito existem?
  missing_artifacts: string[]     # lista de artefatos faltantes (condicao de bloqueio)

# Fragmentacao coesa (P17 + P19, v1.2.0+)
substrate_status: full | cohesive_index | cohesive_fragment
# - full: substrato em arquivo unico (cabe em <20k tokens)
# - cohesive_index: arquivo-indice (declara split_axis + parts[])
# - cohesive_fragment: parte de conjunto coeso (declara parent + must_read_together_with[])

# Quando substrate_status: cohesive_index — eixos canonicos para SDD: clients, applications, parts
split_axis: clients | applications | parts | null
parts:
  - discriminator: string         # ex.: backend, frontend, services, web, mobile
    path: string
total_parts: integer

# Quando substrate_status: cohesive_fragment
parent: string
discriminator: string
must_read_together_with:
  - string
reading_contract: fragment_of_cohesive_set
cohesive_set_id: string

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                          # 12 lentes + 2 gates pre-requisito (alimenta derived_from)
                                  # OBRIGATORIO em v0.10.0+: sdd-substrate emite uma entrada para CADA item de prerequisites[]
                                  # com path resolvido via active_track. brain-map materializa edges derived_from a partir daqui;
                                  # ausencia de sources[] mesmo com prerequisites[] preenchido = condicao de bloqueio.
  - path: string                  # path relativo ao Brain root (mesmo path declarado em prerequisites[].path)
    type: lens | gate_adr | other
    description: string           # qual lente/gate consolidada (ex: "Lens 24 Positioning", "Architecture Gate ADRs")
consumers: []                     # back-filled pelo brain-map — deliveries derivadas do substrato
manual_edges: []                  # edges declaradas explicitamente
---
```

> **Nota sobre o grafo (v0.10.0+).** `sources[]` e a projecao 1:1 de `prerequisites[]` em formato consumivel pelo `brain-map`. Toda entrada de `prerequisites` com `exists: true` DEVE ter entrada correspondente em `sources` apontando o mesmo `path`. O `sdd-substrate` agent grava ambos atomicamente — nao gravar `prerequisites` sem espelhar em `sources`. brain-map materializa edges `derived_from` (substrate -> lente/gate) a partir de `sources`, e `consumer` reverso (lente/gate -> substrate). Substrato e o no central do SDD: toda delivery declara substrato como source -> consumers do substrato sao todas as deliveries do projeto.

## 6 Artefatos do Substrato

### 1. Mapa de Subsistemas

```yaml
subsystem_map:
  subsystems:
    - subsystem_id: string          # identificador unico
      name: string                  # nome do subsistema
      bounded_contexts: string[]    # BCs contidos
      responsibilities: string[]   # responsabilidades
      owner_team: string | null    # time responsavel (se modelado)
      technology_stack: string[]   # stack concreta (pos-Stack Gate)
      interfaces:
        - interface_id: string     # identificador da interface
          type: api | event | shared_db | file | webhook
          direction: provides | consumes
          contract_ref: string | null  # referencia ao contrato
          plane_ref: string | null  # (v1.52.0+) id do plane em core/system-planes/planes/{id} quando canonizado — cruza a interface do subsystem-map com o contrato de fronteira + failure modes do plane empirico
  empirical_substrates_present: string[]   # (v1.52.0+, informativo nao-bloqueante) substratos transversais canonizados detectados via grafo (security, system-planes, data-vision, harness, devops) — sinaliza ao sdd-slice quais transversal_bindings sao aplicaveis
  notes: string | null
```

### 2. Matriz de Contratos

```yaml
contract_matrix:
  contracts:
    - contract_id: string           # identificador unico
      producer: string              # subsistema produtor
      consumers: string[]           # subsistemas consumidores
      protocol: rest | graphql | grpc | event | webhook | file
      version: string               # versao semantica do contrato
      spec_ref: string | null       # referencia a spec do contrato
      status: draft | active | deprecated
      breaking_change_policy: string  # como breaking changes sao tratadas
  empty_rationale: string | null    # se vazia, por que (ex: subsistema unico)
```

### 3. Mapa de Superficies Operacional

```yaml
operational_surface_map:
  surfaces:
    - surface_id: string            # identificador
      surface_type: string          # web_spa, mobile_native, etc.
      subsystems_touched: string[]  # subsistemas que esta superficie acessa
      release_strategy: string      # como releases sao feitos nesta superficie
      coexistence_window: string | null  # janela de coexistencia (se release nao-instantaneo)
  notes: string | null
```

### 4. Modelo de Ownership

```yaml
ownership_model:
  assignments:
    - subsystem_id: string          # subsistema
      owner: string                 # time/pessoa responsavel
      escalation: string | null     # caminho de escalacao
      decision_authority: string    # quem decide sobre este subsistema
  notes: string | null
```

### 5. Cardapio de Politicas de Fluxo

```yaml
flow_policies:
  available_policies:
    - policy_id: contract_first_sequential | contract_first_parallel_mock | expand_contract_coordinated
      name: string                  # nome legivel
      description: string           # descricao
      when_to_use: string           # criterio de uso
      risks: string[]               # riscos
  default_policy: string            # politica padrao para o projeto
  rationale: string                 # por que este padrao
```

### 6. Mapa de Territorio (v1.153.0+)

**A traducao classe -> caminho DESTE projeto.** A camada universal — *que classe
de artefato cada lente governa* — vive no plugin
(`_core/LENS_TERRITORY_MAP.md`, derivado dos blocos `governs:` dos 32 schemas).
Este bloco e a outra metade: **que caminho, neste repositorio, realiza cada
classe.**

> **Por que a metade de baixo e do projeto.** Um Next+Drizzle realiza
> `persistence_schema` em `drizzle/**` e `**/*.sql`; um Django+Postgres o
> realiza em `*/migrations/*.py`. Cravar caminhos no plugin seria cravar a
> stack de um projeto na doutrina de todos — o erro que o Stack Gate existe
> para nao cometer. E cravar so o glob, sem a classe, deixaria cada projeto
> reinventando o vocabulario, que e o mesmo que nao ter vocabulario.

```yaml
territory_map:
  gate_approved_at: ISO-8601 | null   # OBRIGATORIO antes de o gate cobrar
  gate_approved_by: string | null     # quem aprovou (o agente PROPOE; a decisao e humana)
  classes:
    - class: string                   # do enum FECHADO de `_core/LENS_TERRITORY_MAP.md`
      patterns: string[]              # globs DESTE projeto, relativos ao repo root
      derived_from: metadata_applications | stack_adr | core_substrate | operator
      rationale: string               # por que ESTES caminhos realizam ESTA classe
  classes_absent:                     # as classes que este projeto NAO realiza
    - class: string
      reason: string                  # OBRIGATORIA
  notes: string | null
```

**`classes_absent[]` nao e opcional, e e a metade que costuma sumir.** Um
projeto sem front-end nao realiza `user_surface`; um sem componente estocastico
nao realiza `model_invocation`. Sem a declaracao, "a classe nao aparece no mapa"
significa **ao mesmo tempo** *"este projeto nao tem isso"* e *"ninguem preencheu
ainda"* — e as duas tem curas opostas
(`_core/EMPTY_EXTRACTION_INVARIANT.md`). A soma
`len(classes) + len(classes_absent)` **tem de fechar em 15**; nao fechar e
`territory_map_incomplete`.

**`gate_approved_at: null` desliga a cobranca, e isso e desenho.** O
`sdd-substrate` **propoe** o mapa a partir de `metadata.yaml#applications`, dos
ADRs de Stack Gate (`subsystem_map.technology_stack[]`, ja pos-gate) e do
`core/devops/` quando existe; **a decisao e do operador**. Um mapa proposto por
agente e nunca conferido cobraria fatias contra globs que ninguem validou — e o
primeiro falso-positivo de um gate novo e o que faz o operador desliga-lo.

**Precedencia entre padroes:** o mais especifico vence. Quando dois padroes de
classes diferentes casam o mesmo caminho, **os dois valem** — um arquivo pode
pertencer a duas classes ao mesmo tempo (uma migracao que tambem e infra de
entrega), e a fatia que o toca deve ancorar lente de ambas.

## 12 Pre-requisitos (condicao de bloqueio)

```yaml
prerequisites:
  lens_24_positioning: { exists: boolean, path: string | null }
  lens_02_requirements: { exists: boolean, path: string | null }
  lens_01_domain: { exists: boolean, path: string | null }
  lens_04_behavior: { exists: boolean, path: string | null }
  lens_11_events: { exists: boolean, path: string | null }
  lens_22_systems: { exists: boolean, path: string | null }
  lens_12_integrations: { exists: boolean, path: string | null }
  lens_31_surfaces: { exists: boolean, path: string | null }
  lens_27_teams: { exists: boolean, path: string | null }
  lens_08_tests: { exists: boolean, path: string | null }
  lens_25_release: { exists: boolean, path: string | null }
  lens_17_observability: { exists: boolean, path: string | null }
  architecture_gate_adrs: { exists: boolean, path: string | null }
  stack_gate_adrs: { exists: boolean, path: string | null }
```

---

## Regras de Validacao

1. `prerequisite_check.all_12_present` deve ser `true` para o substrato ser valido.
2. Em projetos com subsistema unico, `subsystem_map` tem uma entrada e `contract_matrix` pode estar vazia com `empty_rationale`.
3. Toda superficie deve mapear ao menos um subsistema.
4. As 3 politicas de fluxo sao fixas — nao inventar novas.
5. Criterios de politica: consumidor pode esperar -> sequencial; paralelismo de times -> paralelo com mock; breaking change com consumidores em producao -> expand-contract sem excecao.
