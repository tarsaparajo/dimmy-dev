# Schema: Spec de Comportamento da Fatia

**Tipo:** Schema de saida estruturada
**Consumidores:** sdd-slice agent, impl-executor, impl-reviewer, skills /spec, /implement, /review
**Fase:** SDD (secao 3 do Pipeline SDD)
**Referencia canonica:** _core/SDD_PIPELINE.md
**Resolucao de ancoras:** `_core/ANCHOR_RESOLUTION_PROTOCOL.md` (formato de path-ancora, fallback esparso branch->trunk, status valid/stale/broken, EdgeType derivado de cada familia `*_refs[]`)
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

---

## Estrutura

```yaml
---
id: "slice-spec-{delivery-id}"
schema_version: "1.0"
project_slug: "{project-slug}"
delivery_ref: "delivery-{id}"    # referencia ao recorte de entrega
date: "{ISO-8601}"
status: draft | approved | implemented | verified

# Active Track (canon: _core/ACTIVE_TRACK_RESOLUTION.md) — herdado do delivery-cut
active_track:
  type: trunk | branch
  branch_slug: string | null      # preenchido quando type=branch

branch_ref: null | string         # DEPRECATED em favor de active_track; mantido para retrocompat. Espelha active_track.branch_slug quando type=branch.

# Particao P18 (v1.2.0+) — escopo de aplicacao da fatia
applications_in_scope:              # OBRIGATORIO em v1.2.0+. Em modo trunk: herda de metadata.applications. Em modo branch: herda estritamente de branch-manifest.intent.applications_in_scope.
  backend: []                       # service-ids que esta fatia toca em backend (ex.: ["api-core"])
  frontend: []                      # client-ids que esta fatia toca em frontend (ex.: ["web", "mobile"])
  services: []                      # worker-ids que esta fatia toca em services (ex.: ["event-processor"])
# Validacao em escrita (regras 9 e 10 abaixo, formalizadas em v1.3.2+): todos os ids devem existir em metadata.yaml#applications. Em modo branch, devem ser SUBCONJUNTO ESTRITO de branch-manifest.intent.applications_in_scope. Validacao opera no gerador (sdd-slice agent), nao apenas no spec-reviewer.

# 4 propriedades obrigatorias da spec (canon: _core/SDD_PIPELINE.md secao 3)
mandatory_properties:
  executable: true                # spec executavel (cenarios BDD + invariantes + SLOs ativos no CI)
  complete: true                  # cobertura mensuravel de criterios e nao-objetivos explicitos
  decoupled: true                 # rastreabilidade bidirecional via anchor_refs tipados; sem acoplamento direto a implementacao
  stable: true                    # ancoras estaveis (paths + ids) — quebrar ancora exige bump de versao
# Nota: cada propriedade e ENFORCED por regra de validacao (ver Regras de Validacao no fim do schema).

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                          # de onde a spec deriva — alimenta edges do tipo `source`
  - path: string                  # path relativo ao Brain root
    type: delivery_cut | spec | adr | other
    kind: code | source_code | doc | null   # v1.151.0+: `code`/`source_code` -> aresta `implements`
                                  #   (a ligacao spec -> CODIGO). Produtor canonico: o
                                  #   `impl-executor` passo 7, POS-implementacao (v1.154.0+) —
                                  #   antes dela o alvo nao existe e a aresta nasceria quebrada.
                                  #   Alvo de codigo nao e `.md`: cai em `exists_unindexed`
                                  #   (valido, nunca stale; codigo e ALVO, nunca node).
    description: string
consumers: []                     # back-filled pelo brain-map — quem consome esta spec (impl-plan, tasks, contratos)
manual_edges: []                  # edges declaradas explicitamente que nao saem de sources/anchor_refs
# Cada manual_edge:
#   - to: string                  # path relativo ao Brain root (com #section opcional)
#     type: <EdgeType do catalogo canonico — schemas/_graph/edge-schema.md, Secao "Catalogo de Tipos">
#     rationale: string
#     target_section: string | null

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id do snapshot do grafo consultado durante a producao desta spec.
# Permite ao spec-reviewer auditar leitura parcial (P19) e detectar producao sobre snapshot stale.
evidence:
  graph_snapshot:
    run_id: string                # run_id de _graph/index.yaml consultado (ULID|UUID)
    consulted_at: string          # ISO-8601 do momento da consulta
    stale_at_read: boolean        # true se /brain-map check reportou diff e usuario optou prosseguir
---
```

> **Nota sobre o grafo.** As entradas de `anchor_refs` (Secao 2 abaixo) sao convertidas pelo `brain-map` em edges tipados (`domain_ref`, `behavior_ref`, `data_ref`, `contract_ref`, `adr_ref`, `component_ref`, `event_ref`, `nfr_ref`, `privacy_ref`, `threat_ref`). `sources` alimentam `source` (e `implements` quando `kind: code|source_code`, v1.151.0+ — ate v1.153.0 esta nota dizia `derived_from`, que o motor nunca emitiu para esta familia). `manual_edges` permitem declarar relacoes que nao saem das duas fontes anteriores. `consumers` e back-filled — nao preenchido manualmente.

## Corpo da Spec

### 1. Rastreabilidade Bidirecional

```yaml
traceability_map:
  spec_to_pipeline:               # cada elemento da spec aponta para a pipeline macro
    - spec_element: string        # elemento desta spec
      pipeline_ref: string        # path ancora para artefato do Brain
      type: domain | behavior | data | contract | adr | component | event | nfr | privacy | threat
  # (v1.156.0 — A UNIFICACAO.) A v1.139.0 criou o MESMO bloco com DOIS nomes na
  # MESMA release: aqui `pipeline_coverage` (uncovered_elements/uncovered_reasons);
  # no `sdd-slice` passo 5 e no `/spec`, `slice_unit_coverage` (addressed/
  # unaddressed) — duas prosas irmas divergindo no ato de nascer, a classe que o
  # (bt) agora censura nas familias de ancora. O canonico e o nome PRODUZIDO:
  # `slice_unit_coverage`, com a forma que os dois produtores ja escrevem.
  # `pipeline_coverage` permanece documentado como sinonimo legado (leitores
  # tratam igual; produtores a partir da v1.156.0 escrevem slice_unit_coverage).
  slice_unit_coverage:            # (v1.139.0+ como slice_unit_coverage; canonizado aqui em v1.156.0)
    universe_source: string       # "sdd/_decomposition/_map.md#F{n}.units" | "declarado ausente"
    universe_size: integer | null # unidades que o mapa atribuiu a esta fatia; `null` = sem mapa
    addressed: [string]           # unit_id endereçados por anchor_refs/non_goals — o NUMERADOR
    unaddressed: []               # [{unit_id, reason}] — razao OBRIGATORIA (unidade `core` sem
                                  #   razao -> `slice_unit_unaddressed`, high: ela foi decidida no
                                  #   gate como desta fatia; ignora-la em silencio desfaz decisao humana)
    # O universo vem do MAPA, que e independente da spec — um numerador sozinho
    # conta o proprio conjunto (uma spec que referenciou 6 declara 6 de 6).
    # Leitor (v1.156.0+): spec-reviewer §5.1 confere a declaracao contra o mapa.
```

### 2. Anchor Refs Tipados

> Todas as 14 familias <!-- derived:from=os blocos `*_refs:` deste arquivo --> canonicas de `*_refs[]` sao declaraveis. Cada familia mapeia 1:1 a um EdgeType do catalogo (`schemas/_graph/edge-schema.md` — Secao "Catalogo de Tipos"). Familias nao usadas pela fatia ficam vazias, nao omitidas. Paths sao **relativos ao Brain root** (sem prefixo `{slug}-brain/`).

```yaml
# v1.115.0 — `sources[].kind: code` e o EdgeType `implements`.
#
# A relacao spec -> CODIGO e a unica de primeira ordem do SDD que o grafo NAO
# via. Todo o resto — lente, ADR, contrato, substrato — tem familia e aresta; o
# artefato que a spec de fato produz nao tinha. O efeito e assimetrico e
# silencioso: pergunte "o que consome esta lente?" e o grafo responde; pergunte
# "que codigo materializa esta fatia?" e nao ha rota — a resposta so existe na
# memoria de quem implementou.
#
#   sources:
#     - path: "{slug}-app/backend/api/auth/session.go"
#       kind: code            # -> EdgeType `implements`
#       description: "o modulo que materializa os invariantes I1-I3"
#
# `kind: code` e o unico valor que produz `implements`; os demais continuam
# alimentando `derived_from`, como antes.

anchor_refs:
  domain_refs:                    # -> EdgeType domain_ref
    - path: string                # ex: modeling/wave-2/lens-01-domain.md#secao
      what: string
  behavior_refs:                  # -> EdgeType behavior_ref
    - path: string                # ex: modeling/wave-2/lens-04-behavior.md#cenario
      what: string
  data_refs:                      # -> EdgeType data_ref
    - path: string                # ex: modeling/wave-3/lens-03-data.md#entidade
      what: string
  event_refs:                     # -> EdgeType event_ref
    - path: string                # ex: modeling/wave-2/lens-11-events.md#evento
      what: string
  harness_refs:                   # -> EdgeType harness_ref (v1.115.0+)
    - path: string                # ex: modeling/wave-6/lens-21-harness.md#agente-{id}
      what: string                # A Lente 21 e PRIMARIA de toda fatia estocastica e nao
                                  #   tinha familia: as fatias a ancoravam em `nfr_refs`
                                  #   POR APROXIMACAO. Uma consulta por "o que consome a
                                  #   modelagem de harness?" devolvia arestas de requisito
                                  #   nao-funcional misturadas as de harness, e a pergunta
                                  #   inversa nao tinha resposta.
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
    - path: string                # ex: gates/architecture/adr-{id}.md, gates/stack/adr-{id}.md ou sdd/deliveries/{id}/local-adrs/
                                  # (v1.54.0+) incluir os ADRs de gates/stack/ das categorias tecnologicas que a fatia toca —
                                  # e por aqui que a stack congelada chega ao executor pela rota primaria da spec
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
      what: string                # invariante consumida desta spec (cross-spec ou de modelagem)
  slo_refs:                       # -> EdgeType slo_ref (v0.10.0+)
    - path: string                # ex: sdd/specs/{outra-spec}.md#slo-{id} ou modeling/wave-0/lens-02-requirements.md#slo-{id}
      what: string                # SLO consumido desta spec (cross-spec ou de modelagem)
```

> **Nota sobre `invariant_refs[]`/`slo_refs[]`.** Estas duas familias declaram referencias **a invariantes/SLOs ja existentes** (em outra slice-spec ou em modelagem) que esta fatia consome ou estende. As invariantes/SLOs **declaradas** internamente pela propria fatia continuam em Secoes 4 e 5 do corpo (`invariants[]` e `slos[]`); cada item dessas secoes e endereçavel por tasks via `task.spec_anchors.invariants[]`/`slos[]` (que se materializam como edges `covers` da task para a spec, com reverso `tested_by`).

### 3. Cenarios BDD

```yaml
bdd_scenarios:
  - scenario_id: string           # identificador
    name: string                  # nome do cenario
    given: string                 # pre-condicao
    when: string                  # acao
    then: string                  # resultado esperado
    behavior_ref: string          # ancora para lens-04-behavior
    test_type: deterministic | stochastic
    priority: must | should | could
```

### 4. Invariantes

```yaml
invariants:
  - invariant_id: string          # identificador
    # v1.80.0+ — a ASSERCAO e o MECANISMO sao coisas diferentes, e ate aqui viviam
    # colados numa descricao unica. A razao publicada viajava com a autoridade da
    # conclusao, e o teste acabava ancorado na razao errada: verde sobre a barreira
    # que nao existe. O teste ancora na `assertion`; `mechanism` e HIPOTESE sobre
    # como ela e garantida — falsificavel, e nao objeto do teste.
    assertion: string             # a proposicao que DEVE valer, em si
    mechanism: string | null      # como se acredita que ela e garantida (hipotese)
    description: string           # descricao livre (legado; assertion prevalece)
    domain_ref: string            # ancora para lens-01-domain
    enforcement: compile_time | runtime | test | manual   # a CLASSE do mecanismo
```

### 5. SLOs da Fatia

```yaml
slos:
  - slo_id: string               # identificador
    metric: string                # metrica (latency_p99, availability, error_rate, etc.)
    target: string                # alvo (ex: "< 200ms", "> 99.9%")
    nfr_ref: string               # ancora para lens-02-requirements
    measurement: string           # como medir
    # v1.117.0+ — UMA MEDICAO NAO E UM ALVO.
    #
    # Medido: um alvo de **641 ns** derivado de **amostra unica com cache
    # quente**. Reexecutado em 6 amostras: **1.280-1.481 ns** — o alvo era o
    # melhor caso observado uma vez, promovido a contrato. Nenhum campo
    # registrava quantas amostras existiam, nem em que condicoes.
    #
    # `target` sozinho e indistinguivel de uma media, de um p99 e de um
    # recorde. Os tres viajam com a mesma autoridade e pedem decisoes opostas.
    samples: integer | null       # quantas execucoes sustentam este numero
    measured_range: string | null # a FAIXA observada (ex: "1.280-1.481 ns")
    conditions: string | null     # cache quente/frio, carga, concorrencia, dados
    volatility: string | null     # a dispersao observada (desvio, p95-p50, coef. variacao)
    target_derivation: string | null
                                  # COMO o alvo foi derivado da faixa (p99 de N amostras,
                                  #   pior caso observado, requisito de negocio). Um alvo
                                  #   sem derivacao e um numero com aparencia de decisao.
    range_is_indicative: boolean  # true = a faixa orienta e NAO fecha DoD. Sem isto,
                                  #   uma faixa estreita medida em poucas amostras vira
                                  #   contrato por acidente de formato.
    # v1.117.0+ — o INSTRUMENTO do SLO.
    #
    # O `brain_staleness` (v1.92.0) varre `measured_claims` da TASK e **nao os
    # SLOs da spec** — e o SLO e exatamente onde o numero velho **fecha DoD**.
    # Sem `instrument`, nao ha o que reexecutar, e o numero envelhece no lugar
    # de maior consequencia do artefato.
    instrument: string | null     # o comando que remede este SLO
    # v1.114.0+ — o SLO que nao vai ser medido nesta fatia, com DESTINO.
    #
    # Um SLO adiado sem destino desaparece: ele nao esta coberto (nao foi
    # medido) e nao esta descoberto (esta na spec), entao nenhuma varredura de
    # cobertura o encontra em nenhum dos dois lados. `slos_deferred_with_destination`
    # cobra o par — adiar e legitimo; adiar **sem dono e sem gatilho** e perder.
    deferred: boolean             # default false
    deferred_until: string | null # o GATILHO que reabre (fatia, marco, condicao), nunca uma data solta
    deferred_owner: string | null # quem retoma. Sem dono, o gatilho dispara para ninguem.
    # =====================================================================
    # v1.126.0 — O ALVO TEM REGIME, TEM FUNDO E TEM FOLGA.
    # =====================================================================
    #
    # --- REGIME: onde se MEDE nao e onde se OPERA ---
    #
    # `conditions` e texto livre e o autor descreve o ambiente ali. O que
    # faltava era a distincao ESTRUTURAL entre o regime em que se mede e o
    # regime em que se opera — e ela nao e detalhe. Medido, a MESMA funcao em
    # duas condicoes da mesma suite: **271 ns** isolada e sem instrumentacao;
    # **3,7 a 11,5 us** sob detector de corrida com pacotes em paralelo.
    # **Fator de trinta.** E o detector de corrida **nao existe em producao** —
    # ele e instrumentacao de teste.
    #
    # As tres saidas erradas, e todas sao tentadoras: afrouxar o alvo para o
    # numero da suite (passa, e perde a regressao de ordem de grandeza no
    # caminho que importa); manter o alvo de producao (reprova a suite inteira
    # por causa da instrumentacao, e alguem acaba desligando o teste); ou pular
    # a assercao sob instrumentacao — **e este e o pior dos tres, porque parece
    # o mais limpo**: *um teste que se cala e indistinguivel de um teste que
    # passa*.
    #
    # A saida certa e DOIS alvos declarados, porque os dois medem coisas
    # verdadeiras: o de producao diz se a cadencia prometida e sustentavel; o
    # de suite pega regressao de ordem de grandeza sem exigir maquina ociosa.
    targets:                      # quando presente, SUBSTITUI o `target` escalar
      - regime: production | instrumented | ci_shared | load
        value: string
        rationale: string
    measured_range_by_regime:     # a faixa observada, por regime
      production: string | null
      instrumented: string | null
    #
    # --- FUNDO: o extremo da metrica e o extremo da falha ---
    #
    # `never_green_when` conhece **a indisponibilidade** — "este criterio nunca
    # fica verde quando o substrato esta ausente" —, o que e correto e
    # insuficiente. A ausencia de substrato e UM modo de verde invalido; **o
    # resultado DEGENERADO e outro, e e o mais dificil de ver, porque produz
    # numero.**
    #
    # Medido numa sequencia de tres tentativas: instantes coincidentes deram
    # **1,000**; janela de 42.059 eventos deu **0,000**; janela de 500 eventos
    # deu **0,732**. **Os dois extremos exatos sao degeneracoes, e nenhum dos
    # dois e um resultado**: o primeiro diz "a medida nao mediu nada", o
    # segundo diz "a medida mediu o fenomeno errado".
    #
    # E o agravante: **um SLO que mede reducao aprova o congelamento.** Um alvo
    # de ">= 60% de reducao" foi satisfeito com **100%** — e 100% significava
    # que o mecanismo tinha **parado de funcionar**. *O extremo da metrica e o
    # extremo da falha, e o alvo unidirecional o aprova com nota maxima.*
    #
    # REGRA: sob `target_direction: min | max`, o `/spec` EXIGE `degenerate_at`
    # preenchido ou declaracao explicita de que a metrica nao degenera. *Uma
    # metrica monotonica sem limite oposto e uma metrica que aprova o proprio
    # colapso.*
    target_direction: min | max | band | null
    degenerate_at: string | null  # o valor em que "otimo" vira "quebrado"
    why_degenerate: string | null
    #
    # --- FOLGA: um alvo batido por duas ordens de grandeza nao e um alvo ---
    #
    # A disciplina "DECLARADO APOS A MEDICAO" e boa e os projetos a seguem. O
    # que ninguem verificava e **a folga resultante**. Medido em quatro SLOs de
    # duas fatias: 30 us contra 271 ns (**110x**), 25 us contra 338 ns (**74x**),
    # 3 ms contra 22 us (**136x**). **Tres dos quatro alvos foram batidos por
    # mais de setenta vezes, e os tres passaram como sucesso.**
    #
    # Um alvo com folga de 110x **nao detecta uma regressao de cinquenta
    # vezes** — ele reporta verde enquanto o sistema fica uma ordem de grandeza
    # mais lento. *Um alvo que a implementacao bate por duas ordens de grandeza
    # nao e um alvo: e um comentario.*
    #
    # `range_is_indicative: true` NAO resolve: ele diz que a FAIXA MEDIDA e
    # indicativa, nao que o ALVO deixou de guardar.
    #
    # `headroom_factor` e DERIVADO de dois campos ja obrigatorios (alvo / pior
    # amostra) — nao custa nada computa-lo, e ele torna visivel uma classe
    # inteira de portao que nao guarda. `headroom_factor > 10` emite
    # `slo_target_vacuous` no `/qa` e no `impl-review`: **nao bloqueia** (a
    # folga pode ser deliberada quando a variacao de ambiente e grande), mas
    # **exige que a deliberacao exista**.
    headroom_factor: number | null          # derivado: alvo / pior amostra
    headroom_verdict: guards | loose | vacuous | null
    tightened_from: string | null           # o alvo anterior, quando apertado
    #
    # --- DERIVACAO: um alvo derivado de alvos obsoletos ---
    #
    # A boa pratica recomenda declarar um SLO acumulado como soma de SLOs de
    # partes, registrando a conta em `target_derivation` — que e **prosa, num
    # campo de texto livre**. Medido na mesma entrega: **tres das cinco
    # parcelas foram apertadas apos medicao** (uma de 25 us para 1,5 us, outra
    # de 30 us para 2 us) e **ninguem reapertou a soma** — e nada podia avisar,
    # porque **a dependencia nao era um campo**.
    #
    # O resultado: a soma dos alvos dava **130 us**; a soma medida deu **1,8 us**.
    # O acumulado de 150 us **nao detectaria uma regressao de cinquenta vezes**
    # em nenhuma das cinco pecas.
    #
    # *Um alvo derivado de alvos obsoletos herda a obsolescencia de todos eles —
    # e a heranca e invisivel porque a dependencia nao e um campo.*
    derived_from:                 # SUBSTITUI a prosa de `target_derivation`
      - slo_id: string
        contribution: string
    derivation_stale_when: string | null    # derivado: alguma parcela mudou desde
                                            #   a ultima medicao do acumulado.
                                            #   `/qa` emite `slo_derivation_stale` —
                                            #   comparacao de CAMPOS, nao de prosa.
    #
    # --- SUBSUNCAO: a propriedade que impede a medicao isolada ---
    #
    # Medido: uma fatia declarava dois SLOs — o custo de tres estagios e o
    # custo da cadeia que os contem. **Os tres estagios nao sao invocaveis fora
    # da cadeia**, por decisao de desenho registrada em ADR: o tipo publicado so
    # e construivel pela saida do ultimo estagio. Medir a parte isoladamente
    # exigiria **furar o proprio ADR** — expor um construtor que a arquitetura
    # existe para nao ter. E nao medir deixa o SLO em aberto, indistinguivel de
    # esquecimento.
    #
    # *A propriedade que impede a medicao isolada e exatamente a que a spec
    # pediu.* `subsumed` e diferente de `deferred`: **o deferido SERA medido; o
    # subsumido NAO DEVE ser**, e a razao e uma propriedade do desenho. Hoje os
    # dois se parecem, e o segundo acaba registrado como o primeiro — o que
    # produz uma pendencia eterna que ninguem pode fechar.
    status: measured | deferred | subsumed_by | null
    subsumed_by: string | null    # o `slo_id` que o CONTEM
    why_not_isolable: string | null
```

### 5.5. Limiares (`thresholds`) — irmaos dos SLOs, e nao a mesma coisa (v1.117.0+)

> ***Errar um alvo de desempenho produz um sistema mais lento; errar um limiar de recusa produz DADO DESCARTADO QUE NAO VOLTA.*** Os dois sao numeros com unidade e alvo, viviam no mesmo bloco, e **os desfechos corretos de errar cada um sao diferentes**.

Medido: **3 limiares numa spec, 0 com derivacao declarada** — e os **3 desfechos corretos eram diferentes entre si**.

```yaml
thresholds:
  - threshold_id: string
    metric: string
    value: string
    governs: rejection | discard | degradation | alarm
      # rejection: abaixo/acima disto o sistema RECUSA a entrada
      # discard:   abaixo/acima disto o sistema DESCARTA o dado (irreversivel)
      # degradation: aciona modo degradado (reversivel)
      # alarm:     apenas notifica (nenhum efeito sobre o dado)
    derivation: string
      # OBRIGATORIO. De onde o numero veio: medicao (com `samples`), requisito
      # regulatorio, limite de fornecedor, ou **escolha** — e "escolha" e uma
      # resposta legitima, desde que declarada. O que nao e legitimo e o numero
      # sem procedencia, porque ele e indistinguivel de um valor medido.
    reversible: boolean
      # false para `discard`: o dado descartado NAO volta. Um limiar
      # irreversivel exige portao humano para alterar (P1).
    deferred_until: string | null
```

### 6. Nao-Objetivos

```yaml
non_goals:
  - description: string           # o que esta spec NAO faz
    covered_by: string | null     # referencia a outra fatia que cobre (se existir)
    rationale: string             # por que nao esta nesta fatia
```

### 6.5. Definition of Done ESTRUTURADO (v1.93.0+)

O DoD era **prosa derivada das lentes** — e ao mesmo tempo o `qa-report-schema` contava `dod_items_covered`/`dod_items_total` (desde a v1.57.0) e citava ancoras `#dod-{id}`. **Nada produzia nem os ids nem a estrutura que esses contadores pressupunham.** O contador existia sobre uma populacao que o schema nao definia, e a ancora era promessa nao resolvivel — a forma mais silenciosa de rastreabilidade quebrada, porque o autor que a tenta descobre que nao funciona e **desiste de escreve-la**: a aresta nunca chega ao grafo, e nada acusa a ausencia.

```yaml
definition_of_done:
  - id: "DOD-{n}"               # id de bloco — indexado pelo motor como ancora `#dod-{id}`
    statement: string           # o item, literal
    source_lens: string | null  # a lente que o exige (ex.: "lens-08-tests"); null = universal
    qa_verifiable: true | false # o `/qa` consegue decidi-lo?
      # `false` NAO e desculpa: e roteamento. Um item que o QA nao decide precisa
      # de outro dono, e `verifiable_at` diz qual.
    # v1.114.0+ — o CICLO DE VIDA do item, que so existia no revisor.
    #
    # `dod_item_status` vivia no `impl-review-report` (v1.104.0) e tinha **0
    # ocorrencias** na task e na slice-spec — os dois artefatos onde o item de
    # fato nasce e fecha. E o `/readiness launch` (dimensao 7) le *"sem
    # `critical` ABERTO"*: **sem `status`, "aberto" nao e computavel** — o
    # portao decidia sobre uma propriedade que nenhum campo carregava.
    # v1.118.0+ — a CONTAGEM esperada, como campo.
    #
    # Um item de DoD que diz *"cobrir os 12 endpoints"* carrega um numero **na
    # prosa**, e a prosa nao e conferivel: e exatamente a classe que o
    # `theme_count_mismatch` (v1.103.0) ja detecta para temas do `core/` — e
    # que **nunca foi generalizada** para o resto do plugin.
    #
    # `asserts_count_of` extrai o numero para um campo com FONTE, e o
    # `DETECTOR_COMPARISON_INVARIANT` passa a poder compara-lo com o inventario
    # em vez de com a frase.
    asserts_count_of:
      expected: integer | null
      universe_source: string | null   # de onde o total vem — nunca a propria varredura
    status: open | closed | waived
    closed_at: string | null    # obrigatorio quando status: closed
    evidence_ref: string | null # obrigatorio quando status: closed — a ancora da evidencia
    waived_rationale: string | null  # obrigatorio quando status: waived
    verifiable_at: implementation | merge | release | attestation
    merge_gate_ref: string | null  # v1.125.0+ — O COMANDO que verifica este item.
                                  #
                                  # `implementation` tem executor: o ciclo de QA da
                                  # fatia. **`merge` nao tinha nenhum.** Medido em duas
                                  # fatias: seis itens de DoD por fatia, TRES com
                                  # `verifiable_at: merge` em cada — mutacao, conferencia
                                  # de decupagem, derivacao de parametro. Eles foram
                                  # executados porque **o operador pediu explicitamente
                                  # "ponta a ponta"**; sem esse pedido, o `/qa` teria
                                  # fechado a fatia reportando os de `implementation`, e
                                  # os de `merge` ficariam abertos com ninguem sendo
                                  # cobrado. **Nao e hipotese:** os itens de `merge` da
                                  # fatia anterior da mesma entrega ficaram abertos por
                                  # tres dias, e so fecharam porque a fatia seguinte os
                                  # arrastou.
                                  #
                                  # *Um item que so e verificado quando alguem lembra e um
                                  # item cujo estado real e DESCONHECIDO.*
      # implementation: decidivel na task (teste/comando)
      # merge:          decidivel no PR (gate de CI, revisao)
      # release:        so decidivel no ambiente de release
      # attestation:    julgamento humano registrado — ver `dod_evidence[].seals_obligation`
      #                 no task-schema (v1.92.0): se o item SERIA mecanizavel, a
      #                 atestacao e substituto TEMPORARIO e sela uma obrigacao.
    owner: string               # quem decide o item — nunca "a equipe" (regra 28 do task-schema:
                                #   endereco vazio e divida sem dono com aparencia de atribuida)
```

**Por que `verifiable_at` e o campo que muda o comportamento.** Sem ele, todo item de DoD e implicitamente cobrado **na implementacao**, e os que so podem ser decididos no merge ou no release se tornam **impossiveis de fechar honestamente**. O desfecho previsivel e o item ser marcado como atendido de um jeito que tecnicamente passa e nao significa nada — o mesmo verde vazio que o veredito `premise_refuted` (v1.92.0) existe para evitar. Declarar o momento **move** o item para quem consegue decidi-lo, em vez de forca-lo num portao que nao o alcanca.

**Consumidores (os quatro, na mesma release — item sem leitor nao entra):**

| Consumidor | O que faz com o bloco |
|---|---|
| `/implement` (passo 8) | so cobra na task os itens com `verifiable_at: implementation`; os demais viram registro, nao portao |
| `spec-reviewer` | `dod_completeness_gap` passa a ter **populacao definida**: item sem `owner`, sem `verifiable_at`, ou `qa_verifiable: true` sem ancora resolvivel |
| `qa-orchestrator` | planeja test case por item `qa_verifiable: true` — a origem `kind: dod` deixa de ser aproximacao |
| `qa-report` | `dod_items_covered`/`_total` passam a contar **uma populacao real**, e nao uma inferida da prosa |

### 7. Criterios de Aceitacao

```yaml
acceptance_criteria:
  - criterion_id: string          # identificador
    description: string           # descricao
    type: deterministic | stochastic
    test_mapping: string          # para deterministic: nome do teste. Para stochastic: nome do eval
    bdd_scenario_ref: string | null  # cenario BDD associado
    # v1.76.1+ — espelho do campo exigido pela regra 23 do task-schema (v1.75.0),
    # que ate aqui nao existia em nenhum dos dois blocos. Regra sem campo e regra morta.
    assertion_kind: presence | absence | non_vacuity
    absence_guard: string | null    # obrigatorio quando assertion_kind: absence —
                                    # o que garante que HAVIA algo a procurar
    # v1.80.0+ — ONDE e POR ONDE o criterio e avaliavel.
    evaluated_at: build | runtime | review
      # Sem este campo, um criterio cujo dado so existe em RUNTIME pode ser escrito
      # para rodar num gate de BUILD, e o autor nao ve campo vazio porque nao havia
      # campo. A assercao passa a declarar o tempo em que ela e sequer avaliavel.
    observable_via: string          # o caminho concreto pelo qual o criterio e observavel
      # (endpoint, log, metrica, artefato, comando). Nada perguntava por qual caminho
      # o criterio se observa, logo ninguem detectava quando NENHUM caminho existia.
    not_observable_via: string | null
      # A medida PROXIMA e ERRADA — a que coincide hoje e diverge em silencio amanha.
      # Nomear o contador errado e o que impede o teste de medir uma grandeza
      # enquanto a proposicao fala de outra.
    # v1.113.0+ — O FALSIFICADOR, POR CRITERIO.
    #
    # O `falsifier` existia desde a v1.92.0 — em `constitutive_properties`, que
    # e a altitude da FATIA. Nenhum criterio individual respondia a pergunta.
    #
    # Medido: **1 criterio com 2 assercoes verdes durante 4 fatias**, gravando
    # o byte errado o tempo todo. As duas assercoes verificavam que a escrita
    # ACONTECEU; nenhuma verificava o QUE foi escrito. O falsificador existia
    # — na altitude errada, onde nao alcancava este criterio.
    #
    # A pergunta e literal e tem de ser respondida ANTES de escrever o teste:
    #   *"Existe um estado defeituoso em que este criterio ainda passa?"*
    # Quando a resposta e sim e nao ha como fecha-la, o criterio nao esta
    # pronto — e isso e informacao de planejamento, nao defeito.
    falsifier: string               # a observacao que, se ocorresse, PROVARIA que o
                                    #   criterio esta satisfeito por acidente
    # v1.113.0+ — a PREDICAO da falha, escrita antes de rodar.
    #
    # `failure_output` (task-schema) guarda a MEDICAO: a saida literal do teste
    # falhando. Nao havia campo para a PREDICAO — e sem os dois nao existe
    # confronto, so registro.
    #
    # Medido: **3 instrumentos previstos vermelhos nasceram verdes**, os tres
    # por razao estrutural (o alvo nao existia ainda, o filtro nao casava, o
    # gate rodava noutra fase). Com predicao escrita, a divergencia entre o
    # esperado e o observado e visivel na hora; sem ela, um verde inesperado
    # e indistinguivel de um verde merecido.
    expected_failure_shape: string | null
                                    # COMO se espera que ele falhe quando o defeito existe
                                    #   ("assercao de igualdade no campo X"; "o gate reprova
                                    #    com codigo 2"; "o parser lanca no byte 0")
    # v1.92.0+ — O CRITERIO FIXA A PROPRIEDADE; A CONTAGEM E DO RUNNER.
    property_asserted: string       # a propriedade INVARIANTE que o criterio afirma
                                    #   ("nenhum endpoint publico sem rate-limit";
                                    #    "toda rota autenticada rejeita token expirado")
    # v1.114.0+ — os tres estados entre "passa" e "falha".
    #
    # Um criterio binario obriga quem executa a escolher uma das duas caixas
    # mesmo quando nenhuma serve — e a caixa escolhida na pratica e `passa`,
    # porque e a unica que nao pede explicacao.
    # v1.126.0 — O FALSIFICADOR DESCREVE O PRODUTO, E QUEM SATISFAZ O CRITERIO
    # E O TESTE.
    #
    # O campo `falsifier` (v1.113.0) e excelente: ele obriga o autor a escrever
    # *"a observacao que, se ocorresse, PROVARIA que o criterio esta satisfeito
    # por acidente"*, e isso muda a qualidade da spec de forma mensuravel.
    # **Mas ele nomeia o modo de falha do PRODUTO — e quem satisfaz o criterio
    # e o TESTE.**
    #
    # Medido, o caso mais claro de quatro fatias: um criterio declarou o
    # falsificador com todas as letras — *"a medida usa a quantidade no
    # instante A em vez da que sobreviveu ate o instante B"* — e **o teste
    # escrito para verificar esse criterio leu o instante A duas vezes**. Ele
    # cometeu, literalmente, o modo de falha que o campo nomeia, e ficou
    # **verde**, com o resultado `1,000` em todas as observacoes. O
    # `test_mapping` estava correto. O criterio estava correto. O `falsifier`
    # estava correto **e era preciso**. E o conjunto passou medindo o instante
    # A contra ele mesmo.
    #
    # **O que salvou foi o numero redondo, e isso e sorte e nao mecanismo.**
    # Se a medida tivesse dado `0,87` por acaso da aritmetica, o defeito teria
    # atravessado o QA, a revisao e o merge.
    #
    # E o `absence_guard` NAO alcanca: ele cobre a extracao vazia, e este
    # defeito nao e extracao vazia — a extracao devolveu 20 observacoes, o
    # conjunto era nao-vazio, o tamanho foi registrado. **Tudo o que os guardas
    # existentes cobravam estava satisfeito.** Faltava a pergunta seguinte: *o
    # valor obtido e distinguivel do valor que o falsificador produziria?*
    #
    # REGRA no `/task`: **todo criterio com `falsifier` declarado exige, na
    # task, uma assercao que RECUSE a assinatura do falsificador.** Nao basta
    # afirmar o esperado — e preciso **negar explicitamente** o valor que o
    # falsificador produziria. O custo e **uma linha por criterio**; o beneficio
    # e que o falsificador deixa de ser prosa e vira portao.
    falsifier_signature:
      value_pattern: string | null    # como o falsificador se PARECE na saida
                                      #   ("exatamente 1,0 em todas as observacoes")
      why_indistinguishable: string | null   # por que ele passaria despercebido
    degenerate_results:               # resultados que NAO sao resultados
      - value: string
        means: string                 # "a medida nao mediu nada" / "mediu o fenomeno errado"
    external_dependency: string | null
      # o servico/recurso de terceiro de que este criterio depende. Quando ele
      # esta fora, o criterio e `inconclusive`, NUNCA `failed`: reportar falha
      # de terceiro como falha do produto manda a investigacao para o lugar errado.
    # v1.126.0 — o campo dizia O QUE, e nunca QUANTO.
    #
    # Medido: um criterio declarou `external_dependency` e `never_green_when: o
    # substrato estiver ausente`. **O substrato estava presente** — e continha
    # **2 registros**, porque a suite sobe um banco efemero. O criterio exigia
    # uma janela de **500** registros. Ele reprovou com uma mensagem
    # perfeitamente clara, **e reprovou por um motivo que nao e o defeito que
    # ele procura**.
    #
    # O autor da spec sabia que precisava de substrato. **Ele nao tinha campo
    # onde escrever que precisava de substrato POVOADO**, e o revisor nao tinha
    # o que conferir. Com `seeding` preenchido, o `/task` sabe que precisa gerar
    # o passo de semeadura — que hoje e descoberto na primeira execucao
    # vermelha, sempre.
    external_dependency_scale:
      minimum: string | null          # "500 registros contiguos do mesmo agregado"
      seeding: fixture | live_capture | prior_task | none | null
      why_this_minimum: string | null
    inconclusive_when: string | null
      # a condicao, escrita, em que o resultado NAO decide
    never_green_when: string | null
      # a condicao em que este criterio NAO PODE passar, por construcao. Escrever
      # isto revela o criterio que foi redigido para um estado do sistema que nao
      # existe mais — e ele fica vermelho para sempre sem que nada diga por que.
    expected_delta: string | null   # o numero, quando houver — e ele e SEMPRE derivado,
                                    #   nunca a afirmacao em si (ver a regra abaixo)
```

> **Delta numerico e numero TRANSCRITO — a propriedade e o criterio (v1.92.0+).**
>
> Um criterio escrito como *"a suite passa de 508 para 512 testes"* parece preciso e **e o oposto**: ele nao afirma propriedade nenhuma do produto. Ele afirma um numero **transcrito de uma execucao passada** — e quatro testes novos que nao verificam nada o satisfazem tao bem quanto quatro que verificam tudo. Pior: ele **quebra por motivo certo**. Uma fatia irma que acrescenta um teste faz o criterio falhar sem que nada de errado tenha acontecido, e o desfecho e sempre o mesmo: alguem **atualiza o numero** — e o ato de manter o criterio vivo e exatamente o ato de esvazia-lo.
>
> A regra: **o criterio fixa a PROPRIEDADE; a contagem fica com o runner.** *"Nenhum endpoint publico sem rate-limit"* e verificavel, sobrevive a fatias irmas e falha **so** quando algo esta de fato errado. Quando o numero for genuinamente informativo, ele entra em `expected_delta` como **derivado** — nunca como a afirmacao.
>
> `expected_delta` **nao** e criterio de aceitacao: e contexto. Um criterio cuja unica afirmacao e um delta numerico = finding `acceptance_criterion_is_transcribed_number` (severidade `high`) no `spec-reviewer`.

### 8. Flags TDD + EDD + Superficie (v1.21.0+; superficie v1.144.0+)

```yaml
# Flags canonicos para sequencia TDD -> EDD -> DevOps do impl-orchestrator
tests_required: true | false       # default: true se ha codigo deterministico
evaluation_required: true | false  # default: true se fatia toca componente estocastico
devops_required: true | false      # (v1.44.0+) default: false; true se a fatia materializa artefato de entrega
                                   # (IaC, pipeline, config de ambiente, runbook) — deriva devops_outline

# (v1.144.0+) A flag de SUPERFICIE. Nao entra na disjuncao de estrategia de
# validacao (os tres acima continuam sendo os tres) — declara se a fatia
# constroi TELA. `false` e obrigatoriamente EXPLICITO, como o devops_required.
frontend_required: true | false    # true quando a fatia materializa superficie de usuario
                                   # — deriva frontend_profile (§12) e exige ancora de
                                   # superficie (lens-05/06/07/29/31, regra 22)

# (v1.153.0+) O TERRITORIO da fatia: que CLASSES de artefato ela toca.
#
# Generaliza `frontend_required` de UM territorio para os quinze. Enum fechado,
# de `_core/LENS_TERRITORY_MAP.md`; derivado do `sdd/substrate.md#territory_map`
# quando ele existe e esta aprovado, declarado a mao quando nao.
touches:                           # [] e declaracao valida (fatia que so escreve doc);
  - class: string                  #    AUSENTE nao e — ver regra 23
    evidence: derived_from_territory_map | declared_by_author
    paths: string[]                # os caminhos que casaram (vazio quando declarado a mao)
```

> **Por que a quarta flag.** As tres primeiras eram tres booleanos que toda fatia declarava; a superficie de tela tinha, no lugar disso, um perfil **condicional** cujo gatilho era a fatia ja ter ancorado lente de superficie. Detectar assim e circular: a deteccao E a ancora. Medido num corpus de 26 fatias, o resultado da circularidade foi **80% dos arquivos de tela de producao nascendo de fatias que nunca abriram a lente de superficie**. A flag existe para que a ausencia de tela seja uma **afirmacao** (contraditavel) em vez de um campo vazio (invisivel).

### 8-bis. Stochastic Boundary (v1.155.0+ — o bloco que o `/plan` cobrava sem schema)

> **A fronteira estocastica morava em tres lugares e nao morava em nenhum.** O gate 5.1 do `/plan`
> **bloqueia** desde a v1.5.0 sobre `slice-spec.stochastic_boundary.has_stochastic_component` e valida
> cinco artefatos pelo nome — e **nenhum schema de spec declarava o bloco** (medido: 0 ocorrencias
> neste arquivo, 2 no task-schema). O `sdd-stochastic` gravava "dentro da spec da fatia" enquanto o
> `stochastic-spec-schema` declarava um artefato AUTONOMO com id proprio. E o `impl-eval-executor`
> nunca lia nada disso: re-decidia a estrutura de eval do zero, a partir do `evaluation_outline`.
> As duas metades do artefato mais caro do plugin estavam desconectadas. Este bloco e o contrato que
> o gate ja lia; o CONTEUDO da secao correspondente do corpo segue o
> `schemas/sdd/stochastic-spec-schema.md`, re-declarado como **contrato-de-secao** na mesma release.

```yaml
stochastic_boundary:                       # SEMPRE presente — o /plan 5.1 bloqueia na AUSENCIA
  has_stochastic_component: boolean        # explicito (true | false), nunca ausente
  # quando true — os 5 artefatos que o /plan 5.1 valida pelo nome:
  output_contract: string | null           # ancora p/ secao do corpo OU path do schema formal
  golden_dataset_ref: string | null        # path no App ({slug}-app/evals/datasets/..., P15)
  eval_suite_ref: string | null            # suite no CI
  guardrails: [string]                     # ids dos guardrails (detalhe no corpo)
  degradation_plan: string | null          # ancora p/ secao do corpo (os 4 cenarios)
  # refs de GRAFO (v1.155.0+) — o motor emite arestas daqui (frontmatter, como
  # todo emissor), nunca dos blocos do corpo:
  risk_refs: [string]                      # -> `depends_on` (lente 16 e afins)
  harness_refs: [string]                   # -> `empirical_anchor` quando `core/...`
                                           #    (contrato empirico canonizado);
                                           #    `depends_on` nos demais (lente 21)
  components: [string]                     # ids dos componentes estocasticos
  stochastic_section_ref: string | null    # ancora da secao "Fronteira Estocastica" do corpo
```

**Quando `false`:** os demais campos ficam `null`/`[]` e nao ha secao no corpo. **Quando `true`:**
a secao do corpo carrega o conteudo integral (componentes, contrato, golden, evals, guardrails,
degradacao, `flow_policy_coordination`) na forma do contrato-de-secao. `golden_dataset_ref` aponta
arquivo do App: o alvo nao e `.md`, cai em `exists_unindexed` (valido, nunca stale) e vira aresta
`source` — a resposta tipada de *"que specs usam este dataset?"* via reverso natural.

### 9. Evaluation Outline (v1.21.0+, obrigatorio quando evaluation_required: true)

```yaml
evaluation_outline:
  eval_dimensions:                   # quais das 4 dimensoes canonicas (skill agent-evaluation-protocol)
    - trajectory                     # opcional
    - tool_call                      # opcional
    - final_output                   # quase sempre
    - operational                    # quase sempre
  golden_categories:                 # quais das 5 categorias canonicas
    - happy_path                     # quase sempre
    - edge_cases                     # quase sempre
    - adversarial                    # quando lens-16 marca risco
    - regression                     # cresce com a vida do projeto
    - multi_turn                     # quando conversacional
  judge_strategy: single_judge | multi_judge_majority | calibrated_against_humans
  online_evaluation_posture: none | sampling_only | shadow | canary | shadow_plus_canary
  enrichment_loop: none | manual_promotion | semi_automatic | fully_automated_with_human_gate
  expected_trajectory_outline: string   # linhas gerais do caminho esperado — NAO trajectory completa
  expected_tool_calls_outline:
    - tool_name: string
      what: string                      # linha geral do que espera invocar
  pass_thresholds:
    regression_rate_max: float           # tipicamente 0.05
    cost_per_eval_max_usd: float
    p95_latency_max_ms: integer
    adversarial_pass_rate_min: float     # tipicamente 0.95
  anchor_to:                              # ancoras canonicas EDD
    - lens-21-harness                     # diretrizes EDD modeladas
    - core/harness/agents/{agent-id}/_harness.md  # quando canonizado
```

### 10. Mock Outline (v1.21.0+, obrigatorio quando tests_required: true E fatia chama componente estocastico)

```yaml
mock_outline:
  strategy: none | record_replay | deterministic_seed | mock_models | hybrid
  components_to_mock:
    - component_id: string
      what: string                      # linha geral do que mockar
  pass_thresholds:
    coverage_min: float                 # tipicamente 0.80
  anchor_to:                            # ancoras canonicas
    - lens-08-tests                     # eixo mocks_strategy_for_stochastic
```

### 11. DevOps Outline (v1.44.0+, obrigatorio quando devops_required: true)

```yaml
devops_outline:
  target_domains:                       # subset dos 12 DevOps Delivery Domains (domain_id canonicos)
    - string                            # ex: iac-provisioning-drift, ci-quality-gates, cd-gitops-progressive-delivery
  artifact_kinds:                       # subset de [iac_module, ci_workflow, cd_config, environment_config, container_build, runbook, dev_tooling, falsification_harness]
    - string
  # `falsification_harness` (v1.93.0+) — o arnes que PROVA que a verificacao
  #   detecta: canarios, mutacoes plantadas, casos-sentinela. Ele era citado
  #   como autoridade — "o canario garante que isto seria pego" — **quatro
  #   vezes** num unico ciclo, e **nao tinha runner nenhum**: nada o executava,
  #   nada verificava se ele proprio continuava valido. Um canario que ninguem
  #   roda e um canario morto na gaiola, e ele e citado exatamente quando se
  #   quer confianca. Sendo `artifact_kind`, ele passa a exigir do `impl-devops`
  #   o mesmo que qualquer artefato de entrega: **runner declarado**.
  platform_archetype: cloud_primitives | managed_paas | hybrid | container_platform
  environments_in_scope:                # subset de [dev, staging, prod, ephemeral]
    - string
  verification_gates:                   # o ladder nao-destrutivo — subset de [fmt, lint, validate, plan, dry_run, policy_check]
    - string
  rollback_note: string                 # como reverter (obrigatorio)
  anchor_to:                            # ancoras canonicas de entrega
    - lens-23-platform                  # IaC/runtime
    - lens-25-release                   # CI/CD/progressive delivery
    - core/devops/{domain}.md           # quando canonizado
```

### 12. Frontend Profile (v1.51.0+, opcional; derivado quando a fatia cobre superficie frontend)

> Perfil derivado pelo `sdd-slice` quando a fatia ancora lens-05/06/07/31, OU quando ha `core/art-direction/` canonizado cobrindo a superficie tocada, **OU (v1.144.0+) quando `frontend_required: true`** — a rota estrutural, que nao depende de ancora previa nem de canonizacao (regra 15, rota iii). Classifica a exigencia de motion/graphics e os tiers responsivos para que o `impl-orchestrator` roteie os protocolos certos (`animation-implementation-protocol`, `shader-implementation-protocol`) e o `impl-reviewer` verifique a fidelidade responsiva/de motion. Cego a stack — a lib concreta e resolvida via ADR de Stack Gate (eixos v1.51.0+ da lens-07) + Context7. Ausente quando a fatia nao toca frontend — caso em que `frontend_required: false` e gravado **explicito** (v1.144.0+).

```yaml
frontend_profile:                       # null quando a fatia nao cobre superficie frontend (frontend_required: false)
  motion_class: none | micro | narrative | immersive
                                        # micro=hover/press/feedback; narrative=reveals+pinned+scroll-driven;
                                        # immersive=webgl/shader/3D scene
  graphics_class: dom_css | canvas_2d | webgl_shader | scene_3d
                                        # deriva da Rendering technology (lens-07 axis v1.51.0+)
  smooth_scroll: true | false | null    # deriva do Smooth-scroll engine (lens-07 axis v1.51.0+)
  responsive_tiers:                     # deriva da art-direction L4 + Breakpoint strategy (lens-06 axis v1.51.0+)
    - tier: wide | medium | compact
      adaptive_grammar:                 # subset de [colapsar, reordenar, substituir, escalar, ocultar-e-revelar, transformar-navegacao]
        - string
  navigation_transformation: string | null  # ex: "persistente -> hamburger no compact" (lens-06 axis v1.51.0+)
  structural_skeleton:                  # (v1.57.0+) derivado de core/wireframes/{page}.md quando canonizado; null sem wireframe
    wireframe_ref: string | null        # core/wireframes/{page}.md consumido (o esqueleto estrutural cego a estetica)
    sections: [string]                  # inventario de secoes do wireframe em escopo da fatia (cada "## secao" do page doc semeia element key)
  anchor_to:                            # ancoras canonicas do perfil frontend
    - lens-06-ui-macro                  # postura responsiva macro
    - lens-07-components                # rendering-tech + container adaptivity
    - core/art-direction/pages/{page}.md  # quando canonizado (o resultado inegociavel por secao)
```

### 13. Transversal Bindings (v1.52.0+, opcional; derivado nao-decisorio quando a fatia toca superficie transversal com substrato canonizado)

> Bloco derivado pelo `sdd-slice` §4.3 quando a fatia toca uma superficie sensivel/de-fronteira/de-dados/agentica/**regulada** (v1.70.0+) **E** o substrato transversal correspondente foi canonizado (graph-first: `node_index` + `pointed_from_briefing: true`). Ate v1.51.0 as medidas P0 de seguranca, os failure modes de planes, os contratos de sinal de dados e os limites de harness so entravam na pipeline no `impl-reviewer` (fidelity gaps) — DEPOIS do codigo. Este bloco os traz para o tempo de spec: a fatia **lifta** essas medidas empiricas ja decididas para dentro de `acceptance_criteria[]`/`invariants[]`/DoD. As **obrigacoes regulatorias** de `core/compliance/` (v1.70.0+) repetiam exatamente esse padrao: ate v1.69.0 so chegavam ao `impl-reviewer` §3.8.1 (`compliance_fidelity_gap`) — DEPOIS do codigo —, o defeito que este bloco existe para eliminar. Como o perfil frontend, e **derivado (nao decisorio)** — nao reabre a modelagem, formaliza a exigencia que o substrato canonizado ja decidiu ("formaliza, nao re-decide"; em divergencia o `core/` prevalece). `core/architecture-vision/` NAO entra aqui — e `non_binding_upstream` (precedencia invertida). Ausente quando a fatia nao toca essas superficies ou o substrato nao foi canonizado.
>
> **(v1.70.0+) Regra de propriedade do sub-bloco `compliance`.** A fatia lifta SOMENTE as obrigacoes do `_obligation-register.md` cujo **dono downstream** e o territorio dela; obrigacao cujo dono e outro protocolo (`security` dominio N, `devops`, `data-vision`, Lente N, familia F4 do `content-writing-protocol`, processo humano) entra como **cross-reference, nunca duplicada** — a mesma fronteira que o `impl-reviewer` §3.8.1 aplica no impl-time.
>
> **(v1.70.0+) Consumo downstream.** Ate v1.69.0 este bloco era write-only downstream fora de `empirical[]`; agora e consumido como **seletor primario** pela rota empirica do `impl-orchestrator`/`impl-executor` — `anchor_to[]` + as listas liftadas selecionam quais docs `core/` viajam ao executor; a deteccao heuristica de superficie permanece como fallback para specs anteriores a v1.52.0.

```yaml
transversal_bindings:                   # null quando nao aplicavel
  security:                             # quando a fatia toca superficie sensivel E core/security/ canonizado
    domains: [string]                   # ids dos Security Domains tocados (ex: identity-auth-session, secrets-key-management)
    p0_measures_lifted: [string]        # as medidas P0/P1 do dominio que viraram acceptance_criteria/DoD desta fatia
    anchor_to: [string]                 # ex: core/security/{domain}.md, core/security/_transversal-invariants.md
  compliance:                           # (v1.70.0+) quando a fatia toca superficie regulada E core/compliance/ canonizado
    domains: [string]                   # ids dos Compliance Domains tocados (ex: privacy-data-protection-regimes, records-evidence-audit-trail)
    obligations_lifted: [string]        # obrigacoes P0/P1 do _obligation-register.md (com regime + prioridade) cujo dono downstream e o territorio desta fatia e que viraram acceptance_criteria/invariants/DoD
    evidence_required: [string]         # a evidencia exigida por obrigacao liftada — vira item de DoD/verification quando aplicavel
    anchor_to: [string]                 # ex: core/compliance/{domain}.md, core/compliance/_obligation-register.md
  system_planes:                        # quando a fatia cruza fronteira de subsistema E core/system-planes/ canonizado
    planes: [string]                    # ids dos planes atravessados
    failure_modes_covered: [string]     # os failure modes do plane que viraram invariantes/AC (dedup, DLQ, tenant isolation, timeout)
    anchor_to: [string]                 # ex: core/system-planes/planes/{id}/
  data_vision:                          # quando a fatia toca superficie de dados E core/data-vision/ canonizado
    domains: [string]                   # ids dos Data Domains tocados (ex: product-signal-strategy, data-contract-posture)
    signal_contracts: [string]          # os contratos de sinal/schema de evento que viraram acceptance_criteria
    anchor_to: [string]                 # ex: core/data-vision/{domain}.md, core/data-vision/_boundary-map.md
  harness:                              # quando a fatia e agentica E core/harness/ canonizado (complementa evaluation_outline)
    agent_ids: [string]                 # ids dos agentes de core/harness/agents/{id}/ tocados
    contracts_lifted: [string]          # guardrails, recursion/cost limits, HITL points, reasoning posture que viraram invariantes/AC
    anchor_to: [string]                 # ex: core/harness/agents/{agent-id}/_harness.md
  lens_decisions:                # v1.140.0+ — MAPA NOMEADO, nao lista. Ver a nota abaixo.
    axis_ids: [string]           # lens-{NN}.{axis-slug} — a IDENTIDADE que viaja
    obligations_lifted: [string] # a `obligation` de cada decisao, ja na forma verificavel
    waived: []                   # [{axis_id, reason}] — dispensa com razao OBRIGATORIA
    anchor_to: [string]          # paths de LENTE -> EdgeType `decision_ref`
    # POR QUE MAPA NOMEADO: o motor materializa aresta a partir de um conjunto
    # FIXO de chaves nomeadas (`TRANSVERSAL_BINDING_KEYS`). A unica sub-estrutura
    # em forma de LISTA deste bloco — `empirical[]`, abaixo — nao estava nesse
    # conjunto, e a docstring do emissor afirmava que ela "e tratada
    # separadamente" quando NAO havia tratamento separado: as ancoras dela nunca
    # viraram aresta, apesar de o `sdd-slice` prometer que virariam. Uma lista
    # aqui herdaria o mesmo zero silencioso.
  empirical:                            # (v1.57.0+) verdade empirica GENERICA canonizada (canonical_topic empirical_proof|freeform) — LISTA
    - topic: string                     # {tema} do core/ generico canonizado
      resolved_via: lens_provenance | briefing_anchor
                                        # lens_provenance = a lente ancorada ja roteou a verdade (rota primaria, respeita a modelagem);
                                        # briefing_anchor = edge empirical_anchor de secao de briefing em escopo (rota complementar)
      lens_refs: [string]               # quando resolved_via=lens_provenance: as lentes ancoradas que apontam o topic
      briefing_sections: [string]       # quando resolved_via=briefing_anchor: secoes de briefing com empirical_anchor ao topic
      constraints_lifted: [string]      # restricoes empiricas OBJETIVAS (endpoints/formatos/limites/seletores/fluxos validados) que viraram acceptance_criteria/invariants/DoD
      anchor_to: [string]               # core/{tema}/{doc}.md efetivamente consumidos
```

### 14. Content Profile (v1.54.0+, opcional; derivado nao-decisorio quando a fatia toca superficie de conteudo escrito)

> Bloco derivado pelo `sdd-slice` §4.4 quando a fatia materializa **conteudo escrito** — qualquer artefato cujo valor primario e o TEXTO, lido por um humano ou por um modelo (familias F1-F6 do `skills/content-writing-protocol/SKILL.md`). Ate v1.53.0 a rota de conteudo era acionada so por deteccao de superficie DENTRO do executor — a fatia chegava a implementacao sem saber que pecas de texto ela demandava. Este bloco traz a **decupagem** para o tempo de spec: lifta as pecas do `content_surface_inventory` da Lente 29 quando existe e foi aprovado (`inventory_ref`), e cai na deteccao por superficie quando nao existe. Como o `frontend_profile` e os `transversal_bindings`, e **derivado (nao decisorio)** — nao reabre a modelagem nem escolhe o que o produto diz; formaliza a exigencia de autoria que a modelagem ja decidiu ("formaliza, nao re-decide"). O profile **nao escreve o texto** — materializacao e da implementacao (mesma doutrina de `evaluation_outline`/`mock_outline`). Ausente quando a fatia nao toca superficie de conteudo escrito.

```yaml
content_profile:                        # null quando a fatia nao toca superficie de conteudo escrito
  pieces:
    - piece_id: string                  # slug ubiquo (herda o surface_id do inventario quando liftado)
      family: transactional_ux | model_facing | schema_as_content | legal_institutional | support_help | project_specific
      surface: string                   # ex: e-mail de confirmacao, prompt do guardrail classifier, descricao de campo do
                                        #     structured output, pagina de termos, macro de suporte
      substance_source: [string]        # graph-first: core/product-defense/..., core/brand/..., core/harness/agents/{id}/_harness.md,
                                        #              lens-20-governance, lens-28-privacy, lens-30-support
      authoring_owner: impl-executor | impl-backend | impl-frontend | impl-eval-executor
      sensitivity: normal | legal_requires_human_gate
      locales: [string]                 # de metadata.yaml#product_locales (o texto nasce no locale primario; chaves conforme §9 do AGENTS.md)
  inventory_ref: string | null          # ancora ao content_surface_inventory da Lente 29 quando existe E aprovado; null = decupagem por superficie
  anchor_to: [string]                   # ex: lens-29-content + as fontes de substancia efetivamente consumidas por familia
```

---

### 15. Limites Operacionais Declarados (v1.80.0+)

> A doutrina do plugin manda declarar o custo **no ponto de uso** — e nunca disse ONDE. O resultado: a mesma regra de limite foi re-derivada do zero a cada fatia, em formas diferentes (por teste, por config, por app), e o criterio de qual forma usar era redescoberto por medicao a cada vez. Este bloco e o lugar; a task **nunca reinventa**.

```yaml
operational_limits:               # null quando a fatia nao declara limite proprio
  - limit_id: string
    what: string                  # o que e limitado (timeout de request, retry de job, janela de replay)
    value: number | string
    unit: string                  # OBRIGATORIO — numero sem unidade e ambiguidade silenciosa.
                                  #   Quando uma tabela mistura colunas de unidades diferentes, ISSO e o achado.
    declared_where: per_test | per_config | per_app
                                  # criterio de densidade: `per_test` quando poucos casos carregam o custo;
                                  # `per_config` quando a suite e dominada pela classe. A regra existia pela
                                  # metade — dizia que o custo se declara no ponto de uso e nao dizia onde.
    direction: floor | ceiling | window
                                  # A DIRECAO do controle, nao so o numero. Um limite registrado como "piso"
                                  # cujo validador so recusa valores baixos aceita 10^9 — e o que desliga o
                                  # controle e ELEVAR. Para limites em forma de janela, a direcao inverte de
                                  # novo. Metade das chaves recebendo o guard invertido e pior que nenhum
                                  # guard, porque parece um controle.
    expires_when: string | null   # a condicao que invalida o valor (null = nao expira)
```

### 16. Divergencias de Lente Declaradas (v1.80.0+)

> A regra 18 manda **registrar warning de possivel gap de modelagem** e `nunca resolver localmente` — e nao dizia **onde** registrar. Sem campo, o registro virava prosa inventada por quem escrevia a spec, ou nao acontecia. Este bloco e o destino; a devolucao a lente competente sai daqui via `findings_returned[]` do relatorio de revisao (P3/P8: o dono e a fase de modelagem, nunca a spec).

```yaml
lens_divergences:                 # [] quando a spec nao diverge de nenhuma lente
  - lens_ref: string              # a lente da qual esta spec diverge
    what_diverges: string         # o que a spec afirma e a lente nao (ou o contrario)
    why: string                   # por que a divergencia existe (o que a spec descobriu)
    kind: widening | contradiction | gap_detected
                                  # widening: a spec ALARGA a definicao da lente (caso comum e legitimo)
                                  # contradiction: a spec contradiz a lente (exige devolucao)
                                  # gap_detected: a lente nao cobre o territorio (exige devolucao)
    returned_via: string | null   # ancora do `findings_returned[]` que devolveu o item a lente.
                                  #   OBRIGATORIO quando kind != widening — sem a devolucao, a divergencia
                                  #   morre na spec e a modelagem nunca sabe.
```

### 17. Postura de CI Declarada (v1.80.0+)

> `executable: true` (§1) e afirmacao **sem lastro**: nada registra qual CI, se o gate bloqueia, ou se ele esta ativo. E a distincao que mais escapa: todo instrumento de revisao le **configuracao** e nenhum pergunta pelo **registro de execucao** — um aparato voluntario e indistinguivel de um imposto.

```yaml
ci_posture:                       # null quando a fatia nao declara postura propria
  commands:
    - name: string                # o comando canonico (o que um humano digita)
      proves: string              # o que ele prova
      does_not_cover: string      # o que ele NAO cobre (o ponto cego do instrumento)
      blocking: boolean           # e required check, ou informativo?
      resolves_from: source | build
                                  # `build` mede o artefato COMPILADO: um teste sobre o que foi escrito
                                  # deve ler a FONTE, ou duas ferramentas dao vereditos opostos sobre o
                                  # mesmo defeito — uma reconstruindo antes, a outra nao.
      detection_proven_at: string | null
                                  # ISO-8601 de quando este comando provou UMA VEZ que detecta o que
                                  # promete detectar. Comando nomeado e nunca falseado e prosa.
```

## `constitutive_property` — a pergunta obrigatoria por fatia que produz artefato (v1.105.0+)

**Todo o aparato de qualidade do plugin e ADITIVO: ele mede o que a spec DECLAROU.** Criterios de aceite, invariantes, SLOs, DoD — cada um verifica uma propriedade que alguem se lembrou de escrever. Nao havia campo para a propriedade **constitutiva**: *o que este entregavel tem de fazer para pertencer a categoria que ele diz ser?*

**A medicao e o exemplo perfeito, e ele e desconfortavel:** um renderizador entregou **o codigo-fonte do documento** em vez do documento renderizado, **com dezesseis testes verdes**. Cada teste media uma propriedade declarada, e todas estavam corretas. Nenhum media a unica coisa que faz um renderizador ser um renderizador.

```yaml
constitutive_property:            # obrigatorio quando a fatia produz artefato
  statement: string               # "um renderizador produz o documento, nao o fonte"
  falsifier: string               # o que, se observado, prova que o entregavel NAO pertence a categoria
  verified_by: string             # o teste/comando que exerce o falsificador
```

**A pergunta e feita UMA vez por fatia, e ela e barata.** O custo e uma frase; o retorno e cobrir a classe de falha que todo o resto do aparato **estruturalmente nao alcanca** — porque o resto verifica o declarado, e a propriedade constitutiva e exatamente a que **ninguem declara, por ser obvia demais para ser dita**.

**O `falsifier` e o que separa isto de uma frase de efeito.** *"O sistema deve funcionar"* nao e propriedade constitutiva; *"se a saida contiver marcacao nao processada, nao e um documento renderizado"* e — porque ela nomeia **uma observacao que decide**.

**Finding correspondente no `impl-reviewer`:** `constitutive_property_untested` (`high`) — a fatia declara a propriedade e nenhum teste exerce o falsificador. E `high` porque o modo de falha e o pior possivel: **entregar a coisa errada com o painel inteiro verde**.

## Regras de Validacao

1. **As 4 propriedades obrigatorias canon** (`_core/SDD_PIPELINE.md` secao 3) devem estar `true` no frontmatter `mandatory_properties`:
   - `executable`: cenarios BDD + invariantes + SLOs declarados e ligaveis a teste/eval no CI.
   - `complete`: `acceptance_criteria` cobre todos os comportamentos da fatia E `non_goals` lista o que esta fora do escopo.
   - `decoupled`: `anchor_refs` tipados apontam para o Brain — spec nao referencia diretamente implementacao.
   - `stable`: paths em `anchor_refs` resolvem (`status: valid`) e ids de cenario/invariante/SLO sao versionados.
   Qualquer propriedade `false` ou ausente e condicao de bloqueio.
2. Todo `anchor_refs` deve apontar para artefato existente — referencia inexistente e condicao de bloqueio.
3. Todo cenario BDD deve ter `behavior_ref` preenchido.
4. Todo SLO deve ter `nfr_ref` preenchido.
5. `non_goals` nunca pode estar vazio (decorrencia da propriedade `complete`).
6. Criterios de aceitacao do tipo `stochastic` mapeiam para evals, NAO para testes deterministicos.
7. Cenarios BDD nao cobertos por nenhuma fatia sao sinal acionavel (campo `uncovered_elements`).
8. **Evidence graph_snapshot obrigatorio (P16, v1.2.0+).** Toda spec gravada DEVE declarar `evidence.graph_snapshot.run_id` apontando para o `run_id` de `_graph/index.yaml` consultado pela skill produtora antes do write. `consulted_at` deve refletir o momento da consulta. `stale_at_read: true` quando o usuario optou prosseguir apos `/brain-map check` reportar diff. Spec sem `evidence.graph_snapshot.run_id` e bloqueada pelo spec-reviewer (categoria `graph_evidence_missing`, severidade `critical`); spec com `stale_at_read: true` recebe finding `produced_against_stale_snapshot` (severidade `high`, nao bloqueante — auditavel).
9. **Subset constraint de `applications_in_scope[]` (P18, v1.3.2+ — formalizada).** Todo subcampo (`backend[]`, `frontend[]`, `services[]`) de `applications_in_scope` deve ser **subconjunto estrito** do `metadata.yaml#applications` correspondente. Quando `active_track.type=branch`, deve ser **subconjunto adicional** de `branch-manifest.md#intent.applications_in_scope` correspondente. Severidade `critical` em quebra. Validacao opera no **gerador da spec (`sdd-slice` agent)** antes de gravar — nao depende de spec-reviewer detectar a posteriori. Finding `applications_in_scope_subset_violation` em quebra, citando: id violador, conjunto pai esperado (metadata ou branch-manifest), e a fonte de verdade aplicavel. Sub-categoria `application_scope_drift` continua sendo emitida pelo spec-reviewer apenas para casos em que a spec foi gerada contornando o gerador (edicao manual posterior).
10. **Validacao de existencia em `metadata.yaml#applications`.** Cada id em `applications_in_scope.backend[]`, `.frontend[]`, `.services[]` deve estar declarado no bloco correspondente em `metadata.yaml#applications` (regra 21 do metadata-schema). Id ausente = `application_not_declared` (severidade `critical`). Validacao tambem opera no gerador.
11. **Flags de estrategia de validacao obrigatorios (v1.21.0+, estendido v1.44.0+, v1.51.0+ e v1.144.0+).** Toda spec declara `tests_required`, `evaluation_required` e (v1.44.0+) `devops_required` (bool). Os tres `false` simultaneamente e bloqueio (`spec_without_validation_strategy`, severidade `critical`) — **excecao (v1.51.0+): uma fatia puramente de frontend cuja validacao E a fidelidade de art-direction/responsividade conta como estrategia de validacao valida quando `frontend_profile` esta presente E os `acceptance_criteria` mapeiam para os findings de fidelidade (`art_direction_fidelity_gap`, `responsive_fidelity_gap`, `frontend_nfr_fidelity_gap`)** — mesma logica da excecao ja concedida ao `devops_outline` (o ladder de verificacao substitui os testes deterministicos). Quando `evaluation_required: true`, `evaluation_outline` obrigatorio. Quando `devops_required: true`, `devops_outline` obrigatorio. Quando `tests_required: true` E spec contem ancoras Lente 21, `mock_outline` recomendado (warning `mock_outline_missing_for_hybrid`).
    **(v1.144.0+) A quarta flag, que e de SUPERFICIE e nao de validacao:** toda spec declara tambem `frontend_required` (bool). Ela **nao** entra na disjuncao de estrategia de validacao — os tres flags acima continuam sendo os tres, e a regra de bloqueio nao muda. O papel dela e outro e e o que faltava: **afirmar, de forma falseavel, se a fatia constroi superficie de usuario.** Sem superficie de tela: gravar `frontend_required: false` **explicito** — mesma exigencia que a v1.57.0 ja faz ao `devops_required` ("sem material de entrega: gravar `devops_required: false` explicito"). O efeito e transformar *"nao detectei"* em *"declarei que nao"*: campo vazio nao e afirmacao, e so o que e afirmado pode ser contraditado (`ABSENCE_CLAIM_PROTOCOL`). E ela **torna mecanica a excecao de v1.51.0 acima**, que ate aqui dependia de `frontend_profile` — cuja propria obrigatoriedade dependia da fatia ja ter ancorado lente de superficie (circular). Derivacao pelo `sdd-slice` §4.1/§4.2; ausencia do campo = finding `frontend_required_undeclared` (severidade `medium`, `spec-reviewer` §5.11.1).
12. **Coerencia `evaluation_outline` (v1.21.0+).** Quando declarado: `eval_dimensions[]` minimo `[final_output]`; `golden_categories[]` minimo `[happy_path]`; `pass_thresholds` obrigatorio; `anchor_to` deve incluir `lens-21-harness` (e tambem `core/harness/agents/{id}/_harness.md` quando canonizado). Quebra = finding `evaluation_outline_incomplete` (severidade `high`).
13. **Coerencia `mock_outline` (v1.21.0+).** Quando declarado: `strategy` obrigatorio (nao `none` — se nao mocka, omitir `mock_outline` inteiro); `anchor_to` deve incluir `lens-08-tests`. Quebra = finding `mock_outline_incomplete` (severidade `medium`).
14. **Coerencia `devops_outline` (v1.44.0+).** Quando declarado: `target_domains[]` minimo um dos 12 domain_id canonicos; `artifact_kinds[]` nao-vazio; `platform_archetype` obrigatorio; `verification_gates[]` nao-vazio (o ladder de validacao); `rollback_note` nao-vazio; `anchor_to` deve incluir `lens-23-platform` e `lens-25-release` (e `core/devops/{domain}.md` quando canonizado). Quebra = finding `devops_outline_incomplete` (severidade `high`).
15. **Coerencia `frontend_profile` (v1.51.0+; terceira rota v1.144.0+).** `frontend_profile` e obrigatorio (nao-null) quando **qualquer uma** das tres rotas se aplica: **(i)** a spec ancora lens-05/06/07/31; **(ii)** ha `core/art-direction/` canonizado cobrindo a superficie tocada; **(iii) (v1.144.0+) `frontend_required: true`** — a **rota estrutural**, que nao depende de ancora previa nem de substrato canonizado. Ausencia em qualquer dos tres casos = finding `frontend_profile_missing` (severidade `high`). **Por que a terceira rota existe:** ate v1.143.0 as duas primeiras eram, respectivamente, **circular** (a deteccao de que a fatia e de UI era a fatia ja ter ancorado lente de UI) e **opt-in** (no-op sem `/canonize`) — de modo que a fatia que construia tela sem ancorar nada nao satisfazia antecedente nenhum e atravessava em silencio. A terceira rota copia a mecanica que a **regra 17** (`content_profile`, v1.54.0) ja aplica a conteudo escrito: *deteccao por superficie tocada E/OU por inventario aprovado* — para conteudo, o plugin ja aceitava detectar por superficie sem substrato canonizado; para tela, nao aceitava. Quando declarado: `motion_class` e `graphics_class` obrigatorios; `responsive_tiers[]` nao-vazio (minimo `[wide]`); quando `motion_class` in `[narrative, immersive]` OU `graphics_class` in `[canvas_2d, webgl_shader, scene_3d]`, `anchor_to` deve incluir `lens-07-components` (o eixo de rendering-tech/motion). Quebra = finding `frontend_profile_incomplete` (severidade `high`). O perfil e derivado (nao decisorio) — nao reabre a direcao de arte, formaliza a exigencia tecnica dela. **(v1.57.0+) Esqueleto estrutural:** quando ha `core/wireframes/{page}.md` canonizado cobrindo a(s) pagina(s) da fatia (graph-first), `frontend_profile.structural_skeleton` e preenchido com `wireframe_ref` + o inventario de `sections[]` do page doc — cada secao do wireframe deve aparecer nos `acceptance_criteria` da fatia OU em `non_goals`; secao fora de ambos alimenta o `design_canonical_divergence` (spec-reviewer §5.11). Fecha a assimetria em que o review cobrava fidelidade de wireframe que a spec nunca formalizava.
16. **Coerencia `transversal_bindings` (v1.52.0+).** Um sub-bloco de `transversal_bindings` e obrigatorio (nao-null) quando a fatia toca a superficie correspondente **E** o substrato foi canonizado (graph: `node_index` + `pointed_from_briefing: true`): superficie sensivel (auth, secrets, input externo, pagamentos, multi-tenant, upload) + `core/security/` → sub-bloco `security`; fatia que cruza fronteira de subsistema/plane + `core/system-planes/` → `system_planes`; superficie de dados (instrumentacao, contrato de dados, dataset, corpus) + `core/data-vision/` → `data_vision`; fatia agentica + `core/harness/` → `harness`; **(v1.70.0+)** superficie regulada (consent, DSR/RTBF, retencao legal, transferencia internacional, texto legal, decisao automatizada, documento fiscal, acessibilidade de fluxo critico) + `core/compliance/` → `compliance`. Ausencia nesse caso = finding `transversal_binding_gap` (severidade `high`). Quando declarado: `anchor_to` deve incluir os paths `core/{tema}/...` efetivamente consumidos; as medidas liftadas (`p0_measures_lifted`/`failure_modes_covered`/`signal_contracts`/`contracts_lifted`/`obligations_lifted`) devem mapear para itens de `acceptance_criteria[]`/`invariants[]`/DoD desta fatia — o lift e o que traz a verdade empirica ja decidida para o tempo de spec. Derivado nao-decisorio: **formaliza, nao re-decide** (em divergencia o `core/` prevalece); `core/architecture-vision/` NAO tem sub-bloco (non_binding_upstream). O sub-bloco `harness` complementa `evaluation_outline.anchor_to` (nao o duplica): o outline ancora a intencao de eval, o binding lifta os contratos concretos do agente canonizado. O sub-bloco `compliance` (v1.70.0+) lifta somente obrigacao cujo **dono downstream** e o territorio da fatia — obrigacao de outro dono e cross-reference, nunca duplicada; a `evidence_required[]` de cada obrigacao liftada vira item de DoD/verificacao quando aplicavel; texto legal permanece autoria da familia F4 do `content-writing-protocol` com human-gate.
17. **Coerencia `content_profile` (v1.54.0+).** `content_profile` e obrigatorio (nao-null) quando a fatia toca superficie de **conteudo escrito** — qualquer artefato cujo valor primario e o texto lido por humano ou por modelo (familias F1-F6 do `content-writing-protocol`): e-mails/notificacoes/mensagens de erro/onboarding (F1); system prompts, tool descriptions, prompts de guardrail estocastico, rubricas de judge, itens de golden, prompts de simulador (F2); descricoes de campo de structured output/JSON Schema/OpenAPI e textos de codigo de erro de API (F3); termos/privacidade/consent (F4); macros de suporte, help center, release notes (F5); conteudo especifico do projeto (F6). A deteccao e por **superficie tocada E/OU pelo `content_surface_inventory` aprovado da Lente 29** cobrindo a superficie. Ausencia nesse caso = finding `content_profile_gap` (severidade `high`, `spec-reviewer` §5.13). Quando declarado: `pieces[]` nao-vazio; cada peca com `family`, `substance_source[]` e `authoring_owner`; peca `legal_institutional` exige `sensitivity: legal_requires_human_gate` **e** item de DoD com human-gate explicito + disclaimer de que o rascunho nao e aconselhamento juridico (ausencia = `content_profile_gap` severidade `critical` — P1); `inventory_ref` preenchido quando o inventario existe e foi aprovado (`approved_by_operator: true` — inventario nao-aprovado nunca e liftado); `anchor_to` inclui `lens-29-content` + as fontes de substancia consumidas. Peca de familia `model_facing` **nao re-decide a estrutura EDD** — `evaluation_outline` continua mandando na estrutura de goldens/rubricas/simuladores; o profile governa a **autoria do texto** dessas pecas. Derivado nao-decisorio: **formaliza, nao re-decide**. O profile NAO escreve o texto — a materializacao e da implementacao (`impl-executor` §1.7).
18. **Coerencia `transversal_bindings.empirical[]` (v1.57.0+).** Um item de `empirical[]` e obrigatorio quando um node `core:*` com `canonical_topic in {empirical_proof, freeform}` e `pointed_from_briefing: true` esta conectado ao escopo da fatia — por rota `lens_provenance` (edge `references`/`consults_canonical` de uma lente ancorada) OU `briefing_anchor` (edge `empirical_anchor` de secao de briefing em escopo) — **E** o artefato restringe o territorio da fatia (endpoints, formatos, limites, seletores, fluxos validados). Cada item: `topic`, `resolved_via`, `constraints_lifted[]` mapeando para `acceptance_criteria[]`/`invariants[]`/DoD, `anchor_to[]` com os `core/{tema}/*` consumidos. Ausencia nesse caso = finding `empirical_binding_gap` (spec-reviewer §5.14). **Exclusoes por design (nunca liftadas por esta via):** `architecture_vision` (non_binding_upstream — precedencia invertida), `design_system` (derivado), tribunais (`product_tribunal`/`architecture_tribunal`/`completeness_audit`, materializacao imutavel), `product_vision` (destilado no briefing e semeia a Lente 1, dona da linguagem ubiqua), `_strategic/` (fora do grafo). Derivado nao-decisorio: **formaliza, nao re-decide** (em divergencia o `core/` prevalece); quando SO a rota `briefing_anchor` encontra o node — a lente competente nao roteou a verdade empirica — registrar warning de possivel gap de modelagem, **nunca resolver localmente** (P3/P8).
19. **Criterio de aceite declara ONDE e avaliavel (v1.80.0+).** Todo item de `acceptance_criteria[]` preenche `evaluated_at` e `observable_via`. Sem `evaluated_at`, um criterio cujo dado so existe em runtime pode ser escrito para rodar num gate de build — e o autor **nao ve campo vazio porque nao havia campo**. Sem `observable_via`, ninguem pergunta por qual caminho o criterio e observavel, logo ninguem detecta quando **nenhum caminho existe**. `not_observable_via` nomeia a medida **proxima e errada** — a que coincide hoje e diverge em silencio amanha. E quando `assertion_kind: absence`, `absence_guard` e **obrigatorio**: a forma degenerada da assercao de ausencia (varrer conjunto vazio) e verde por construcao. Findings no `spec-reviewer` §5.2.
20. **Invariante separa a ASSERCAO do MECANISMO (v1.80.0+).** `assertion` e a proposicao que deve valer; `mechanism` e a **hipotese** sobre como ela e garantida; `enforcement` continua sendo a CLASSE do mecanismo. O teste ancora na `assertion` — ancorar no `mechanism` produz verde sobre a barreira que nao existe, porque a razao publicada viaja com a autoridade da conclusao.
21. **Limites, divergencias e postura de CI tem lugar declarado (v1.80.0+).** §15 `operational_limits[]` (com `unit` e `direction` obrigatorios — numero sem unidade e ambiguidade silenciosa, e limite sem direcao produz **guard invertido**, que e pior que nenhum guard porque parece um controle); §16 `lens_divergences[]` (com `returned_via` obrigatorio quando `kind != widening` — contradicao sem devolucao morre na spec e a modelagem nunca sabe; o dono e a fase de modelagem, P3/P8); §17 `ci_posture` (todo comando nomeado prova **uma vez** que detecta, via `detection_proven_at` — comando nomeado e nunca falseado e prosa).
22. **A fatia que constroi tela ancora a lente que modela tela (v1.144.0+).** Quando `frontend_required: true`, a spec declara **ao menos uma** ancora de superficie em `anchor_refs[]` — `lens-05-experience`, `lens-06-ui-macro`, `lens-07-components`, `lens-29-content` ou `lens-31-surfaces`. Zero ancoras de superficie = finding `surface_lens_unanchored` (severidade `high`, `spec-reviewer` §5.11.2). **O defeito que esta regra fecha e de canal, nao de disciplina.** Os eixos que atravessam a pipeline tem um dos dois: ou nao se compila sem eles (dominio, comportamento, eventos), ou o §4.3 do `sdd-slice` os **lifta automaticamente** de `core/` (seguranca, compliance, planes, dados, harness, entrega). O eixo de **superficie** nao tinha nenhum dos dois: nao era obrigatorio para compilar, e nao tinha linha de lift — dependia inteiramente de alguem lembrar. Medido num corpus de 26 fatias: **16 de 19 fatias que construiram tela nao ancoraram lente de superficie nenhuma**, e **80% dos arquivos de tela de producao** vieram dessas fatias; a lente de experiencia foi ancorada por **uma** fatia — a unica que nao constroi tela. A inversao completa. **Date-gate (doutrina v1.121.0):** cobrada em spec produzida a partir da v1.144.0; spec anterior entra como **divida registrada, nao cobrada** — endurecer um gate sem migrar o corpus troca uma falha **aberta** por uma **fechada**, e a fechada e pior de diagnosticar. **Fronteira com o §5.12:** o `transversal_binding_gap` cobra *"uma lente declarou obrigacao transversal e voce nao liftou"* — tem dependencia de bootstrap e fica calado enquanto ninguem declarou nada. Este cobra *"voce construiu tela e nunca abriu a lente"*, **independente de qualquer declaracao previa**. Sao complementares: um fecha o caso povoado, o outro fecha o caso zero. Causa distinta, conserto distinto, nome distinto (`ONTOLOGY_PROTOCOL`).
23. **A fatia que toca um artefato ancora a lente que o governa (v1.153.0+).** Para cada `class` em `touches[]`, a spec declara **ao menos uma** ancora, em `anchor_refs[]`, de lente que governa aquela classe como **`primary`** em `_core/LENS_TERRITORY_MAP.md`. Zero ancoras primarias para uma classe tocada = finding `lens_territory_gap` (`spec-reviewer` §5.11.3). **Esta e a generalizacao da regra 22 de UM territorio para os quinze**, e a regra 22 **permanece** — ela e o caso particular de `user_surface`, com um antecedente proprio (`frontend_required`) que toda spec ja declara e que continua exigindo `frontend_profile`. As duas nunca se contradizem: quando `frontend_required: true` e `user_surface` esta em `touches[]`, o conjunto de lentes aceitas e o mesmo.

    **O que foi medido, e por que a regra 22 nao bastava.** O corpus da v1.144.0 media **um** eixo. Medido de novo com os 32, pelas arestas tipadas do grafo — 26 fatias, **165 pares (fatia, lente) distintos** —, o padrao nao e do eixo de UI: e de uma **classe** de lente. Sete lentes foram ancoradas por **uma fatia cada (3%)** — custo, plataforma, release, conteudo, estrutural, times e experiencia —, com **a onda 7 inteira** nesse patamar, e **sem padrao de quem lembrou**: uma fatia olhou custo porque mexia em dinheiro, outra olhou plataforma porque mexia em chave. *Nenhuma olhou porque o processo mandou.* A cura da v1.144.0 resolvia **um setimo** do problema.

    **`transversal_bindings` preenchido NAO satisfaz este finding, e essa e a regra que o desenho depende.** O canal `core/` **nao substitui a lente — ele a CONTORNA**: fatias que liftaram `core/devops` (a postura de entrega, canonizada e lida) seguem sem ancorar `lens-25` nem `lens-23`. O substrato empirico responde *o que foi decidido em campo*; a lente responde *como isso e governado no produto*. Tratar um como substituto do outro e a razao de sete lentes estarem em 3% **num corpus onde o `core/` foi usado**.

    **Escada de severidade por classe.** `high` para `delivery_pipeline`, `persistence_schema`, `security_surface` e `user_surface` — as quatro cujo esquecimento ja custou em producao no corpus medido. `medium` para as onze restantes: consultivo, com a classe e as lentes **nomeadas**, nunca so contadas.

    **`secondary` nao satisfaz.** Uma fatia que toca `user_surface` e ancora so a lente de privacidade nao olhou para a superficie — olhou para o consentimento que aparece nela. As duas coisas sao legitimas e diferentes.

    **Date-gate (doutrina v1.121.0):** cobrada em spec produzida a partir da v1.153.0; spec anterior entra como **divida registrada, nao cobrada**. E a cobranca so vale onde `territory_map.gate_approved_at != null` — *um mapa proposto por agente e nunca conferido cobraria fatias contra globs que ninguem validou, e o primeiro falso-positivo de um gate novo e o que faz o operador desliga-lo.*

    **`touches: []` e afirmacao; `touches` ausente e omissao.** Vazio significa *"esta fatia nao toca artefato governado"* — legitimo para uma fatia que so escreve documentacao. Ausente significa *"ninguem olhou"*, e vira `slice_territory_undeclared` (`low`), nunca bloqueante: e a divida das specs anteriores a esta release, e *endurecer um gate sem migrar o corpus troca uma falha aberta por uma fechada*.


24. **Stochastic boundary declarado (v1.155.0+ — codifica o que o `/plan` 5.1 ja bloqueava).** `stochastic_boundary.has_stochastic_component` e obrigatorio e explicito (`true`/`false` — ausente e bloqueio do gate, nao desta regra: o gate existe desde a v1.5.0 e esta regra e o schema chegando onde o enforcement ja estava). Quando `true`, os 5 artefatos (`output_contract`, `golden_dataset_ref`, `eval_suite_ref`, `guardrails[]`, `degradation_plan`) preenchidos + a secao do corpo na forma do contrato-de-secao (`stochastic-spec-schema`). Quando `false`, fatia com componente estocastico detectavel (gatilho do `sdd-stochastic`) e finding `stochastic_spec_orphan` invertido — ver spec-reviewer §5.17. Date-gate: a cobranca da FORMA nova (refs de grafo no frontmatter) vale para spec produzida a partir da v1.155.0; spec anterior com a fronteira so no corpo e divida listada, nunca bloqueio retroativo.
