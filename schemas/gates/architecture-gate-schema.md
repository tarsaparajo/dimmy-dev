# Schema: Architecture Decision Gate

**Tipo:** Schema de saida estruturada
**Consumidores:** architecture-gate agent, skill /gate-arch
**Fase:** Modeling (entre Onda 1 e Onda 2)
**Fonte canonica:** _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) e a identidade. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Estrutura de Apresentacao ao Usuario (antes da decisao)

Para cada slot de decisao nao resolvido:

```yaml
pending_decisions:
  - decision_slot: string         # camada de decisao (ex: "Estilo Macro de Arquitetura")
    layer_number: integer         # 1 a 14 (conforme STRATEGIC_ARCHITECTURAL_CHOICES.md)
    pertinent_context: string     # o que das Ondas 0-1 informa esta decisao
    options:
      - option_name: string       # nome da opcao
        description: string       # descricao
        recommendation: strong | moderate | weak | neutral | discouraged
        risks: string[]           # riscos
        trade_offs: string[]      # trade-offs
        attention_points: string[]  # pontos de atencao
        when_recommended: string  # quando esta opcao e recomendada
    dependencies: string[]        # quais outras decisoes do Gate esta afeta
    recommendation: string        # opcao recomendada com racional
    recommendation_rationale: string  # por que esta recomendacao
    human_decision: null          # campo a ser preenchido pelo usuario
```

## Combinacoes Estrategicas (acelerador)

```yaml
strategic_combinations:
  detected_pattern: string | null   # padrao identificado (SaaS simples, saude/clinical, enterprise, etc.)
  suggested_combination:
    name: string                    # nome da combinacao
    description: string             # descricao
    layers_covered:
      - layer: integer              # camada coberta
        suggested_option: string    # opcao sugerida pela combinacao
        can_override: boolean       # se o usuario pode trocar
    rationale: string               # por que esta combinacao
    adjustments_needed: string[]    # ajustes sugeridos para o projeto especifico
  user_accepted: null | boolean     # se o usuario aceitou a combinacao como base
```

## Estrutura de ADR (apos decisao humana)

```yaml
---
id: "adr-{sequential-id}"
gate: architecture
status: accepted | superseded | deprecated
date: "{ISO-8601}"
project_slug: "{project-slug}"

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                            # lentes/ondas que informaram a decisao
  - path: string
    type: lens | wave | briefing | other
    description: string
consumers: []                       # back-filled pelo brain-map — deliveries, specs, ADRs locais que dependem deste ADR
manual_edges: []                    # edges declaradas explicitamente — supersedes (quando este ADR substitui outro), depends_on, derived_from. Tipos seguem catalogo canonico (schemas/_graph/edge-schema.md).
# Exemplo (ADR que substitui outro):
#   - to: "gates/architecture/adr-003-monolito-modular.md"
#     type: supersedes
#     rationale: "decisao revisada apos requisitos de escala isolada"
#     target_section: null

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id do snapshot do grafo consultado durante a producao deste ADR.
# Permite ao wave-reviewer auditar leitura parcial (P19) e detectar producao sobre snapshot stale.
evidence:
  cohesive_set_consumed: string[]   # v1.99.0+ — quais CONJUNTOS COESOS foram lidos na
                                    #   integra. Plural por construcao: um artefato pode
                                    #   consumir mais de um, e o singular forcaria escolher.
                                    #   O indice do `cs-strategic-architectural-choices`
                                    #   EXIGE este campo em prosa desde sempre, sob pena de
                                    #   `partial_substrate_read` critical — e ate a v1.98.0
                                    #   ele tinha UMA ocorrencia no plugin: a propria frase
                                    #   que o exige. O detector existia; o campo, nao.
  graph_snapshot:
    run_id: string                  # run_id de _graph/index.yaml consultado (ULID|UUID)
    consulted_at: string            # ISO-8601 do momento da consulta
    stale_at_read: boolean          # true se /brain-map check reportou diff e usuario optou prosseguir
---
```

> **Nota sobre o grafo.** ADRs sao nos centrais. `modeling_sources[]` (corpo) e equivalente semantico de `sources` mas tipado por "o que informou". `dependencies[]` no corpo gera edges `depends_on` no grafo. ADRs revisados em branch declaram `supersedes` via `manual_edges` (sincronizado com `branch-manifest.md#canonical_divergences.adr_invalidations`).

```yaml
adr:
  title: string                   # titulo da decisao
  layer: integer                  # camada de decisao (1-14)
  layer_name: string              # nome da camada
  context: string                 # contexto que motivou a decisao (baseado em Ondas 0-1)
  decision: string                # a decisao tomada
  options_considered:
    - option: string              # opcao considerada
      status: chosen | rejected | deferred
      rationale: string           # por que escolhida/rejeitada
  rationale: string               # racional completo da decisao
  consequences:
    positive: string[]            # consequencias positivas
    negative: string[]            # consequencias negativas (trade-offs aceitos)
    risks: string[]               # riscos residuais
  dependencies:
    - adr_id: string              # ADR que esta decisao depende ou afeta
      relationship: depends_on | constrains | enables
      description: string         # como se relacionam
  modeling_sources:
    - path: string                # path relativo ao Brain root
      what_informed: string       # o que deste artefato informou a decisao
  revision_premises:
    - premise: string             # premissa que, se invalidada, justifica revisao
      monitoring: string          # como monitorar
  # v1.121.0+ — `residual_risks[]`: a PREMISSA sobre o mundo que esta decisao
  # pressupoe, e o que cai junto se ela for falsa.
  #
  # **Este bloco tinha leitor e nao tinha escritor.** A dimensao de riscos
  # residuais do `/readiness launch` e o detector `residual_risk_refuted`
  # (`high`) leem `verification_state` desde a v1.98.0; o campo vivia SO em
  # `templates/brain/adr.md` e `local-adr.md`, e nenhum agente o exigia no
  # fecho. Medido num projeto real, com universo declarado de fonte
  # independente: **0 de 173** artefatos de decisao congelada (2 ADRs de gate +
  # 145 local-ADRs + 26 slice-specs) declaravam a chave canonica. Os dois
  # verificadores operavam sobre conjunto vazio e reportavam verde.
  #
  # `consequences.risks[]` (acima) e PROSA — descreve o trade-off aceito.
  # `residual_risks[]` e ESTRUTURA — carrega o estado da medicao, e e por isso
  # que so ele responde "alguem leu isto de volta?".
  #
  # DATE-GATE: exigido em ADR criado a partir da v1.121.0 (`date` no
  # frontmatter). ADR anterior sem o bloco e divida LEGADA, nao omissao nova —
  # a comparacao e trivial e a distincao evita trocar uma falha aberta por uma
  # fechada.
  residual_risks:
    - premise: string             # a premissa sobre o MUNDO (nao sobre o codigo)
      load_bearing_for: string    # o que esta decisao sustenta sobre ela
      if_fails: string            # o que cai junto quando ela for falsa
      verification: string | null # como medi-la; `null` exige dizer POR QUE nao e
                                  #   mecanicamente conferivel — juizo de design e
                                  #   trade-off aceito sao razoes legitimas,
                                  #   "ninguem pensou em como" nao e
      verification_state: verified | refuted | partial | unverified   # default: unverified
      verified_at: string | null  # ISO-8601 da ultima medicao
      owner: string | null        # quem mede (nome/papel; a CLASSE do dono e da v1.126.0)
  rules_applied: string[]        # regras praticas aplicadas (ex: "multi-superficie torna Headless+BFF quase compulsorio")
```

---

## As 14 Camadas de Decisao

> **v1.99.0 — esta enumeracao e DERIVADA de `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`, nao uma segunda lista.**
>
> Existiam **duas** enumeracoes canonicas de "as 14 camadas", e **13 das 14 linhas divergiam** — so a camada 1 coincidia. A skill `/gate-arch` manda aplicar *"as 14 camadas de `STRATEGIC_ARCHITECTURAL_CHOICES.md` na integra"*, e este schema enumerava **outras catorze** sob o mesmo titulo.
>
> **A colisao era invisivel porque as duas listas tem exatamente 14 itens:** qualquer verificacao de *"cobriu as 14?"* confirma por qualquer dos dois caminhos.
>
> **Tres camadas do substrato nao tinham contrapartida nenhuma** — Composicao de Produto (2), **Organizacao de Dominio (3)**, onde se decide se o produto tem Bounded Contexts (*a decisao que ordena a Onda 2 inteira*), e Decisoes Transversais (14).
>
> E o ADR gravava `layer: integer  # camada de decisao (1-14)` com `layer_name: string` **sem enum**: **dois projetos gravavam `layer: 3` significando coisas diferentes**, e nada os distinguia.
>
> `layer` passa a ser **enum derivado** de `STRATEGIC_ARCHITECTURAL_CHOICES.md#parts[]` — o mesmo padrao que `_core/DAG_DERIVATION_CONTRACT.md` ja usa para o DAG —, e `layer_name` deixa de ser string livre. Enquanto a derivacao mecanica nao existir, o `plugin-coherence-check` compara as duas listas e falha na divergencia.


| # | Camada | Exemplos de opcoes |
|---|--------|--------------------|
| 1 | Estilo Macro de Arquitetura | Monolito, Modular Monolith, Microservicos, Serverless, Event-Driven |
| 2 | Topologia de Deploy | Single-region, Multi-region, Edge, Hybrid |
| 3 | Mapa de Superficies | Web SPA, SSR, Mobile Native, Hybrid, Desktop, Extension, CLI, API |
| 4 | Estrategia de Rendering | CSR, SSR, SSG, ISR, Streaming SSR, Hybrid |
| 5 | Tenancy | Single-tenant, Multi-tenant (shared DB, schema-per-tenant, DB-per-tenant) |
| 6 | AI/Agentic Posture | None, Assisted, Copilot, Autonomous, Multi-agent |
| 7 | Organizacao de Codigo | Monorepo, Polyrepo, Monorepo parcial |
| 8 | Estrategia de API | REST, GraphQL, gRPC, Hybrid, BFF |
| 9 | Estrategia de Estado | Stateless, Stateful, Event-Sourced, CQRS |
| 10 | Estrategia de Autenticacao | Session-based, Token-based (JWT), OAuth2/OIDC, API Keys, mTLS |
| 11 | Estrategia de Autorizacao | RBAC, ABAC, ReBAC, Policy-based, ACL |
| 12 | Estrategia de Dados | SQL, NoSQL, NewSQL, Multi-model, Polyglot persistence |
| 13 | Estrategia de Messaging | Sync-only, Async (queues), Event streaming, Hybrid |
| 14 | Estrategia de Observabilidade | Logs, Metrics, Traces, Full OpenTelemetry, AIOps |

---

## Regras de Validacao

1. Toda decisao deve ter ao menos 2 opcoes consideradas.
2. Toda decisao deve ter `rationale` nao vazio.
3. Toda decisao deve referenciar ao menos uma fonte de modelagem das Ondas 0-1.
4. Decisoes com `dependencies` devem ser resolvidas na ordem correta — ou em lote quando circulares.
5. Premissas de revisao sao obrigatorias — toda decisao tem condicoes que a invalidariam.
6. Regras praticas obrigatorias: produto multi-superficie torna Headless + BFF quase compulsorio; produto agentic torna evals + idempotencia + cost monitoring + audit-first compulsorios.
7. **`residual_risks[]` obrigatorio no fecho (v1.121.0+, date-gated).** Toda decisao congelada declara pelo menos uma premissa sobre o MUNDO com `verification_state`, ou declara explicitamente `residual_risks: []` com a razao ao lado. O campo tinha leitor desde a v1.98.0 (dimensao do `/readiness launch` + detector `residual_risk_refuted`) e **nenhum escritor** — medido, **0 de 173** decisoes congeladas o declaravam, e os dois verificadores operavam sobre conjunto vazio reportando verde. Ver `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md`. **Nao cobrado em ADR com `date` anterior a v1.121.0** — divida legada nao e omissao nova.

---

## `evidence.cohesive_set_consumed[]` — a promessa que nao tinha campo (v1.99.0+)

O indice do conjunto coeso `cs-strategic-architectural-choices` institui, em prosa: *"o `architecture-gate` deve declarar `evidence.cohesive_set_consumed` [...] produzir ADR de gate sem ter lido as 14 camadas e finding `partial_substrate_read` severidade **critical**"*.

O detector `partial_substrate_read` **existe e esta implantado em ~50 arquivos**. O campo que ele checaria **nao estava no contrato do ADR**: uma ocorrencia de `cohesive_set_consumed` em todo o plugin — **a frase que o exige** —, e zero no schema, zero no template, zero no agente. O bloco `evidence` tinha tres chaves (`run_id`, `consulted_at`, `stale_at_read`) e nenhuma dizia nada sobre ter lido as 113 kB / 15 fragmentos.

**E plural por construcao:** um artefato pode consumir mais de um conjunto coeso, e um campo singular forcaria a escolher qual declarar.

> **A classe, generalizada:** `_core/` **legisla** e `schemas/` **nao sabe**. Uma varredura de `_core/**` procurando exigencias em prosa (`deve declarar`, `= invalido`, `e finding`) que confira que **cada nome citado existe em algum schema** pega esta familia inteira — e ela tem pelo menos tres instancias medidas: este campo, o `append_log[]` (cinco exigencias em prosa, zero schemas) e as duas listas de 14 camadas (13 de 14 linhas divergentes).

## Modo de Operacao em Branch (NOVO em v0.4.0)

Quando o gate opera em branch, o ADR e gravado em `gates/branches/{branch-slug}/architecture/`. Toda execucao em branch declara explicitamente o modo via `_mode.md`:

```yaml
---
gate: architecture
branch_slug: string
mode: extend | reopen
declared_at: "{ISO-8601}"
declared_by: string                  # user or agent that recorded the mode
rationale: string                    # por que extend ou reopen
human_gate_steps: 1 | 2              # extend = 1 etapa; reopen = 2 etapas
canonical_adr_invalidated: string | null  # path do ADR canonico invalidado (so quando mode=reopen)
revision_adr: string | null          # path do adr-NNN-revision-*.md gerado (so quando mode=reopen)
---
```

### Modo `extend` (preferencial)

- Branch decide sobre **slot novo** (camada nao decidida no ADR canonico ou nova camada introduzida pela branch).
- **Nao invalida ADR canonico** do trunk.
- Filename: `adr-NNN-extend-{assunto}.md` (v1.80.0+ — o slug nomeia o **assunto**; o veredito vive no `title`/`status`, que sao emendaveis).
- Human-gate em **uma etapa** (apresenta opcoes -> usuario decide).
- Atualiza `branch-manifest.md#canonical_divergences.adr_extensions[]`.

### Modo `reopen` (excecional)

- Branch **invalida** ADR canonico do trunk.
- Filename: `adr-NNN-revision-{assunto}.md` (v1.80.0+ — o slug nomeia o **assunto**; o veredito vive no `title`/`status`, que sao emendaveis).
- ADR contem campo `supersedes: <path-do-adr-canonico>` em `manual_edges[]`.
- Human-gate em **duas etapas**:
  1. **Etapa 1:** apresenta o ADR canonico que sera invalidado, justificativa e impacto. Usuario aprova **a invalidacao**.
  2. **Etapa 2:** apresenta as opcoes de revisao com racional. Usuario decide a nova direcao.
- Severidade `critical` em `branch-manifest.md#canonical_divergences.adr_invalidations[]`.
- Bloqueia merge automatico para trunk.

### Validacoes adicionais em branch

7. Branch sem `_mode.md` declarado: bloquear gravacao do ADR.
8. `mode=reopen` sem `canonical_adr_invalidated` preenchido: bloquear gravacao.
9. `mode=reopen` sem registro em `branch-manifest.md#canonical_divergences.adr_invalidations[]`: bloquear gravacao.
10. `mode=extend` que tente invalidar ADR canonico: rejeitar e exigir reopen.
11. **Evidence graph_snapshot obrigatorio (P16, v1.2.0+).** Todo ADR gravado DEVE declarar `evidence.graph_snapshot.run_id` apontando para o `run_id` de `_graph/index.yaml` consultado pela skill produtora antes do write. `consulted_at` reflete o momento da consulta; `stale_at_read: true` quando o usuario optou prosseguir apos `/brain-map check` reportar diff. ADR sem `evidence.graph_snapshot.run_id` e bloqueado pelo wave-reviewer (categoria `graph_evidence_missing`, severidade `critical`).
