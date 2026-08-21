# Schema: Recorte de Entrega

**Tipo:** Schema de saida estruturada
**Consumidores:** sdd-slice agent, skill /spec
**Fase:** SDD (secao 2 do Pipeline SDD)
**Referencia canonica:** _core/SDD_PIPELINE.md
**Resolucao de ancoras:** `_core/ANCHOR_RESOLUTION_PROTOCOL.md` (formato de path-ancora, fallback esparso branch->trunk, status valid/stale/broken, EdgeType derivado de cada familia `*_refs[]`)
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

---

## Estrutura

```yaml
---
id: "delivery-{sequential-id}"
schema_version: "1.0"
project_slug: "{project-slug}"
subsystem: [string]               # v1.119.0+ — LISTA. Medido: 1 entrega real cobre
                                  #   **3 subsistemas**, e o campo era `string` singular:
                                  #   o valor gravado era o primeiro que o autor pensou, e
                                  #   **toda consulta por subsistema perdia os outros dois**.
date: "{ISO-8601}"
status: draft | approved | in_progress | delivered

# Active Track (canon: _core/ACTIVE_TRACK_RESOLUTION.md)
active_track:
  type: trunk | branch
  branch_slug: string | null      # preenchido quando type=branch

branch_ref: null | string         # DEPRECATED em favor de active_track acima; mantido para retrocompat.
                                  # Quando active_track.type=branch, branch_ref espelha active_track.branch_slug.

# Particao P18 (v1.2.0+) — escopo de aplicacao do recorte
applications_in_scope:              # OBRIGATORIO em v1.2.0+. Em modo trunk: herda de metadata.applications. Em modo branch: herda estritamente de branch-manifest.intent.applications_in_scope. Slice-specs derivadas devem ser SUBCONJUNTO deste escopo.
  backend: []                       # service-ids que este recorte toca em backend
  frontend: []                      # client-ids que este recorte toca em frontend
  services: []                      # worker-ids que este recorte toca em services

# 4 propriedades obrigatorias do recorte (canon: _core/SDD_PIPELINE.md secao 2)
mandatory_properties:
  executable: true                # recorte gera fatias verificaveis (cada slice-spec descendente e executavel)
  complete: true                  # subsystem_ref + bounded_contexts + non_goals cobrem o recorte sem ambiguidade
  decoupled: true                 # anchor_refs tipados — recorte nao depende de detalhes de implementacao
  stable: true                    # quality_metrics.anchor_stability >= 0.9 e quality_metrics.anchor_completeness >= 0.8

quality_metrics:
  anchor_completeness: float      # 0.0 a 1.0 — existe referencia para cada decisao?
  anchor_stability: float         # 0.0 a 1.0 — IDs de ancora ainda validos?

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                          # artefatos do Brain consultados para definir o recorte (alimenta edges derived_from)
  - path: string                  # path relativo ao Brain root
    type: substrate | lens | adr | briefing | other
    description: string
consumers: []                     # back-filled pelo brain-map — quem consome este recorte (slice-spec, impl-plan, tasks)
manual_edges: []                  # edges declaradas explicitamente fora de sources/anchor_refs
# Cada manual_edge:
#   - to: string
#     type: <EdgeType do catalogo canonico — schemas/_graph/edge-schema.md, Secao "Catalogo de Tipos">
#     rationale: string
#     target_section: string | null

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id do snapshot do grafo consultado durante a producao deste recorte.
# Permite ao spec-reviewer auditar leitura parcial (P19) e detectar producao sobre snapshot stale.
evidence:
  graph_snapshot:
    run_id: string                # run_id de _graph/index.yaml consultado (ULID|UUID)
    consulted_at: string          # ISO-8601 do momento da consulta
    stale_at_read: boolean        # true se /brain-map check reportou diff e usuario optou prosseguir
---
```

> **Nota sobre o grafo.** Entradas de `anchor_refs` (Secao "Corpo do Recorte" abaixo) sao convertidas pelo `brain-map` em edges tipados. `sources` alimenta `derived_from`. `manual_edges` cobre relacoes nao derivaveis. `consumers` e back-filled — nao preencher manualmente.

## Corpo do Recorte

```yaml
delivery_cut:
  name: string                    # nome da entrega
  description: string             # descricao do que e entregue
  scope_statement: string         # o que esta dentro do escopo
  non_goals: string[]             # o que NAO esta no escopo (explicito)
  subsystem_ref: string           # referencia ao subsistema no substrato
  bounded_contexts_involved: string[]  # BCs envolvidos

  dependencies:
    upstream_deliveries: string[]  # delivery-{id} que devem estar entregues antes
    external_dependencies: string[]  # dependencias externas
```

### A Direcao Lateral — a fatia IRMA (v1.116.0+)

> **Todas as checagens do plugin olham para tras e para cima** — a spec contra a modelagem, a task contra a spec, o codigo contra a task. **A fatia irma esta para o LADO**, e e la que mora o artefato executavel que a proxima fatia vai precisar consumir.

```yaml
# O que esta entrega faz com os contratos das irmas.
#
# Medido DOIS ciclos seguidos: specs integras em toda checagem e
# **materialmente impossiveis** — o contrato de que dependiam ja estava
# congelado numa fatia anterior, numa forma que nao comporta o que esta
# fatia precisa. A razao e GEOMETRICA, nao descuido: a verificacao correta
# e *"cabe no que ja foi materializado?"*, e a resposta negativa e
# **informacao de planejamento, nao defeito**.
# PRODUTOR (v1.156.0+): `delivery-distiller` modo G, item 8 — os campos da
# Direcao Lateral nasceram na v1.116.0 com QUATRO leitores obrigatorios no
# `/plan` e ZERO escritores: os dois findings `critical` da familia eram
# estruturalmente indispraveis, porque a populacao que eles medem era vazia
# para sempre. Excecao: `canonical_tensions[]` nasce no fluxo do `/spec-review`
# (quando a divergencia canonica e detectada), nao no recorte — ver nota la.
contract_impact:
  - contract_ref: string
    relation: consumes | produces | expands | breaks
    frozen_by: string | null      # a entrega que congelou o contrato (quando ja congelado)
    invisible_to_origin: boolean  # true quando a fatia que CONGELOU nao tem como
                                  #   saber desta demanda. E o caso comum, e o que
                                  #   torna `frozen_contract_insufficient` (`critical`)
                                  #   um achado de PLANEJAMENTO e nao de qualidade.

# Quem CONSOME o que esta entrega produz, e quando.
#
# Medido: **4 fatias produziram um contrato, 0 o consumiram.** Um contrato
# produzido e nunca consumido nao falha em lugar nenhum — ele passa em toda
# verificacao, porque verificar o produtor nao verifica que alguem o usa.
first_consumer_delivery: string | null   # `null` = ninguem consome ainda, e isso
                                         #   e o achado `contract_produced_never_consumed`
                                         #   (`high`), nao um estado neutro.

# O contrato entrou no CAMINHO QUENTE, ou so existe?
#
# Medido: **5 mecanismos verdes** com o contrato **nunca no caminho de
# gravacao**, e 2 de 3 instrumentos de tempo morrendo em memoria — perda
# **irreversivel**. *Estar implementado e estar no caminho sao fatos
# diferentes, e ate aqui so o primeiro tinha verificador.*
hot_path_probe:
  - contract_ref: string
    probe: string                 # o comando/observacao que prova que o caminho quente passa por ele
    probe_predicate: string       # a condicao decidivel sobre a saida
    verified_at: string | null

# A JUNTA entre fatias — obrigatorio quando a entrega tem mais de uma fatia.
#
# *A junta nao e a assinatura entre duas fatias: e o ARTEFATO que a travessia
# produz.* Verificar as duas pontas separadamente e verificar dois lados de
# uma ponte sem nunca atravessa-la.
junction_verification:            # obrigatorio quando slices > 1
  - between: [string, string]     # as duas fatias
    artifact_produced: string     # o que a travessia PRODUZ (nao o que ela chama)
    verification: string          # como se prova que o artefato saiu correto

# O que esta entrega AMARRA nas irmas.
#
# O projeto medido **inventou este campo** por conta propria — e nada o lia.
# O `/plan` passa a ler os `binds_siblings` das irmas como ENTRADA obrigatoria.
binds_siblings:
  - sibling_ref: string
    binding_statement: string     # a obrigacao concreta que esta entrega impoe a irma

# Recursos EXTERNOS ao repositorio, com dono e permissao de destruicao.
#
# Medido: **dois adapters que nao se conhecem** escrevendo no mesmo schema, um
# deles com `DROP SCHEMA ... CASCADE`. Nenhum dos dois estava errado sozinho.
external_resources:
  - resource: string              # o recurso (schema, bucket, fila, indice)
    owner: string                 # quem responde por ele
    writers: [string]             # TODAS as entregas/servicos que escrevem nele
    destructive_ops_allowed_by: [string]
                                  # quem pode destruir. Vazio = NINGUEM pode, e uma
                                  #   operacao destrutiva declarada por quem nao esta
                                  #   aqui e `destructive_op_unauthorized` (`critical`).

# A tensao entre fontes canonicas, quando ela existe.
#
# Medido: briefing e recorte **se contradizem** sobre estado, e sem estado **2
# das 5 etapas nao existem**. A contradicao foi resolvida em prosa, na fatia —
# e **a fonte canonica continua dizendo a coisa incompleta**, entao a proxima
# fatia a le de novo e o custo se repete.
canonical_tensions:               # PRODUTOR (v1.156.0+): o fluxo do /spec-review —
                                  #   a tensao nasce quando a revisao DETECTA a
                                  #   divergencia canonica (categoria canonical_divergences),
                                  #   e o registro aqui e a decisao de como a fatia
                                  #   opera enquanto a fonte nao corrige; o
                                  #   delivery-distiller nao a preenche (nao ha tensao
                                  #   conhecida no tempo do recorte)
  - between: [string, string]     # as duas fontes canonicas em conflito
    tension: string               # o que exatamente diverge
    resolved_as: string           # como esta fatia decidiu operar
    upstream_correction_needed: boolean
                                  # true = a fonte canonica PRECISA ser corrigida.
                                  #   Resolver so na fatia e pagar o mesmo custo em
                                  #   todas as fatias seguintes, uma por uma.
    upstream_correction_ref: string | null

slice_kind: feature | composition | migration | hardening | null

# ---------------------------------------------------------------------------
# Delivery Decomposition Gate (v1.119.0+) — a FORMA da fase seguinte
# ---------------------------------------------------------------------------
#
# A entrada no SDD e **a unica transicao do pipeline sem um passo que decida a
# FORMA da fase seguinte**. Modelagem tem o DAG; arquitetura tem o Architecture
# Gate; stack tem o Stack Gate. A decomposicao em fatias acontecia **dentro do
# `sdd-slice`**, sem portao — e as quatro decisoes abaixo eram tomadas como
# efeito colateral de escrever a primeira spec.

delivery_map:                     # quantas fatias, com que fronteira, em que ordem
  - slice_id: string              # ver `slice_id_convention` abaixo
    boundary: string              # o que esta dentro desta fatia e o que fica de fora
    order: integer
    rationale: string             # por que ESTA fronteira, e nao a vizinha

task_flag_matrix:                 # as flags por unidade, UMA A UMA
  - unit: string
    tests_required: boolean
    evaluation_required: boolean
    devops_required: boolean
    frontend_required: boolean    # (v1.144.0+) a flag de SUPERFICIE — a unidade constroi TELA?
  # Medido: `evaluation_required` era verdadeiro para **1 de 13** unidades — e
  # estava sendo decidido por **um escalar global**. Um flag global que vale
  # para 1/13 nao e um default: e uma afirmacao errada sobre 12 unidades.
  #
  # (v1.144.0+) `frontend_required` entra AQUI, e nao so no `slice-spec`, por
  # duas razoes. **Paridade entre schemas irmaos:** a divergencia entre este
  # schema e o `slice-spec-schema` foi nomeada como classe propria na v1.143.0
  # (`harness_refs` existia num e nao no outro), e repeti-la agora seria criar a
  # divida na mesma release em que a doutrina dela foi escrita. **E porque a
  # decisao de superficie e do RECORTE:** e no delivery cut que se sabe quais
  # unidades tocam cliente de frontend (`applications_in_scope.frontend[]`
  # acima), e uma flag decidida no recorte chega a spec como herdada, nao como
  # lembranca.

slice_id_convention: "F{n}"       # OBRIGATORIO — ver a secao abaixo
```

### `slice_id_convention` — o prefixo dos identificadores (v1.119.0+)

**`F{n}` e a convencao canonica.** `scenario_id`, `invariant_id`, `criterion_id` e os ids de DoD de uma fatia derivam dela: `F23-BDD-3`, `F23-INV-1`, `F23-AC-7`.

**A medicao.** Uma spec com **24 identificadores** foi escrita com prefixo `S` em vez de `F`. Ela passou por tudo:

| Verificacao | Resultado |
|---|---|
| fecho de slugs (`declarados − emitidos`) | **24/24** |
| `/spec-review` | **`approved`** |
| varredura de `ubiquitous_language_drift` | **limpa** |

**Atravessou os tres portoes e foi apanhada por leitura humana.**

**Por que nada pegou.** `scenario_id: string` e `invariant_id: string` sao **livres**, e a unica indicacao de forma em todo o plugin esta numa **frase de exemplo**, dentro de um paragrafo sobre outro assunto (`skills/spec/SKILL.md` §*"Antes de encerrar"*, que trata de resolucao de ancora). O portao de fecho da v1.104.0 confere **coerencia interna** — `declarados` contra `emitidos` — e **os dois lados usam o mesmo prefixo errado**, entao fecham perfeitamente.

**O argumento decisivo, e ele nao e hipotetico: `S1`–`S3` ja e o vocabulario de pre-gate do `/security`.** `/devops` usa `D1`–`D5`; `/data-vision` usa `V1`–`V3`. Num projeto com as duas superficies materializadas, **buscar `S1` devolve as duas coisas misturadas** — medido.

**O agravante e universal, e nao depende de descuido.** O schema e escrito em ingles (`slice`) e o substrato de projetos nao-anglofonos usa outra palavra para a mesma coisa. **O autor escolhe o prefixo pela lingua do documento que esta lendo**, e as duas escolhas sao defensaveis — e por isso a convencao precisa ser **declarada**, nao inferida.

**A imposicao custa uma linha.** O portao de fecho que ja existe (v1.104.0) passa a conferir, alem de `declarados == emitidos`, que o prefixo casa `slice_id_convention` **e nao colide** com a tabela de prefixos ocupados:

| Prefixo | Dono |
|---|---|
| `F{n}` | **fatia de entrega** (esta convencao) |
| `S1`–`S3` | pre-gate do `/security` |
| `D1`–`D5` | pre-gate do `/devops` |
| `V1`–`V3` | pre-gate do `/data-vision` |
| `C1`–`C3` | pre-gate do `/compliance` |

Finding `slice_id_prefix_collision` (`high`) quando o prefixo declarado esta nesta tabela sob outro dono; `slice_id_convention_undeclared` (`medium`) quando o campo falta.

```yaml
# (continuacao do bloco anterior)
                                  # `composition` = a fatia existe para ATRAVESSAR outras.
                                  #   Ela exige `junction_verification[]` nao-vazio.
```

### Anchor Refs Tipados

> **`anchor_refs` e chave de PRIMEIRO NIVEL, nunca aninhada sob `delivery_cut:`.** Identica, na forma e na indentacao, a `schemas/sdd/slice-spec-schema.md` (Secao 2) — os dois schemas irmaos escrevem a mesma estrutura no mesmo lugar. Todas as 14 familias <!-- derived:from=os blocos `*_refs:` deste arquivo --> canonicas mapeiam 1:1 a um EdgeType do catalogo (`schemas/_graph/edge-schema.md` — Secao "Catalogo de Tipos"). Familias nao usadas ficam vazias, nao omitidas. Paths sao **relativos ao Brain root** (sem prefixo `{slug}-brain/`).

```yaml
anchor_refs:
  domain_refs:                    # -> EdgeType domain_ref
    - path: string                # ex: modeling/wave-2/lens-01-domain.md#secao
      what: string                # o que e referenciado
  behavior_refs:                  # -> EdgeType behavior_ref
    - path: string                # ex: modeling/wave-2/lens-04-behavior.md#cenario
      what: string
  event_refs:                     # -> EdgeType event_ref
    - path: string                # ex: modeling/wave-2/lens-11-events.md#evento
      what: string
  data_refs:                      # -> EdgeType data_ref
    - path: string                # ex: modeling/wave-3/lens-03-data.md#entidade
      what: string
  harness_refs:                   # -> EdgeType harness_ref (v1.115.0+ no slice-spec;
    - path: string                #    ausente DAQUI ate a v1.140.0 — a divergencia entre
      what: string                #    schemas irmaos que o proprio comentario deste arquivo
                                  #    denuncia: "nenhum verificador compara dois schemas
                                  #    irmaos entre si".
  decision_refs:                  # -> EdgeType decision_ref (v1.140.0+)
    - path: string                # ex: modeling/wave-5/lens-05-experience.md#estados-de-ui
      what: string                # A DECISAO TRANSVERSAL de lente — a que vale para TODO
                                  #   artefato de um tipo. O plugin tinha dois canais e so
                                  #   um funcionava: o ADR carrega id em todo hop; o eixo de
                                  #   DAG parava na lente, porque a spec ancora uma SECAO e
                                  #   a secao nao carrega o `axis_id`. Medido em v1.139.0:
                                  #   `axis_id` com ZERO ocorrencias em toda a camada SDD.
  nfr_refs:                       # -> EdgeType nfr_ref
    - path: string                # ex: modeling/wave-0/lens-02-requirements.md#nfr
      what: string
  contract_refs:                  # -> EdgeType contract_ref
    - path: string                # ex: sdd/contracts/{id}.md
      what: string
  adr_refs:                       # -> EdgeType adr_ref
    - path: string                # ex: gates/architecture/adr-{id}.md
      what: string
  component_refs:                 # -> EdgeType component_ref
    - path: string                # ex: modeling/wave-5/lens-07-components.md#componente
      what: string
  privacy_refs:                   # -> EdgeType privacy_ref
    - path: string | null         # ex: modeling/wave-1/lens-28-privacy.md#secao
      what: string | null
  threat_refs:                    # -> EdgeType threat_ref
    - path: string | null         # ex: modeling/wave-1/lens-16-risks.md#threat
      what: string | null
  invariant_refs:                 # -> EdgeType invariant_ref (v0.10.0+)
    - path: string                # ex: sdd/specs/{outra-spec}.md#invariant-{id} ou modeling/wave-2/lens-01-domain.md#invariante-{id}
      what: string                # invariante consumida por este recorte (cross-delivery ou de modelagem)
  slo_refs:                       # -> EdgeType slo_ref (v0.10.0+)
    - path: string                # ex: sdd/specs/{outra-spec}.md#slo-{id} ou modeling/wave-0/lens-02-requirements.md#slo-{id}
      what: string                # SLO consumido por este recorte (cross-delivery ou de modelagem)
```

> **Por que esta secao existe separada (v1.110.0).** Ate a v1.109.0 este bloco vivia **dentro** de `delivery_cut:`, com dois niveis de indentacao a mais. O motor le `anchor_refs` na indentacao ZERO (`_nested_list_of_maps(fm_text, "anchor_refs", familia)` em `hooks/brain_rebuild.py`): aninhado sob `delivery_cut:`, ele **nao existe**. Medido em fixture identica variando so a indentacao: **topo -> 2 arestas; aninhado -> 0 arestas.** Num recorte real de 18 ancoras, eram **18 de 18 perdidas, sem um unico aviso** — o recorte passava em toda validacao, declarava `decoupled: true` porque os `anchor_refs` estavam la, e o grafo nunca via nenhum. O schema irmao (`slice-spec`) sempre esteve certo; a divergencia entre os dois nunca foi conferida por nada, porque **nenhum verificador compara dois schemas irmaos entre si**.

---

## Regras de Validacao

1. **As 4 propriedades obrigatorias canon** (`_core/SDD_PIPELINE.md` secao 2) devem estar `true` em `mandatory_properties`. Qualquer `false` ou ausente bloqueia aprovacao do recorte.
2. Toda referencia em `anchor_refs` deve apontar para artefato existente — referencia a artefato inexistente e condicao de bloqueio.
3. `quality_metrics.anchor_completeness` >= 0.8 para aprovacao (decorrencia de `complete`).
4. `quality_metrics.anchor_stability` >= 0.9 para aprovacao (decorrencia de `stable` — IDs nao quebraram).
5. `non_goals` nunca pode estar vazio — toda entrega tem limites explicitos (decorrencia de `complete`).
6. O `subsystem_ref` deve existir no `substrate.subsystem_map`.
7. Fatias que tocam PII devem ter `privacy_refs` preenchido.
8. Fatias que tocam seguranca devem ter `threat_refs` preenchido.
9. **Evidence graph_snapshot obrigatorio (P16, v1.2.0+).** Todo recorte gravado DEVE declarar `evidence.graph_snapshot.run_id` apontando para o `run_id` de `_graph/index.yaml` consultado pela skill produtora antes do write. `consulted_at` deve refletir o momento da consulta. `stale_at_read: true` quando o usuario optou prosseguir apos `/brain-map check` reportar diff. Recorte sem `evidence.graph_snapshot.run_id` e bloqueado pelo spec-reviewer (categoria `graph_evidence_missing`, severidade `critical`); com `stale_at_read: true` recebe finding `produced_against_stale_snapshot` (severidade `high`, nao bloqueante — auditavel).
