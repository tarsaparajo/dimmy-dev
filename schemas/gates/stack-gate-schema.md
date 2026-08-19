# Schema: Stack Decision Gate

**Tipo:** Schema de saida estruturada
**Consumidores:** stack-gate agent, skill /gate-stack
**Fase:** Modeling (entre Onda 7 e Onda 8)
**Fonte canonica:** _core/MODELING_AND_STACK_PIPELINE.md
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) e a identidade. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Estrutura de Apresentacao ao Usuario

```yaml
---
id: stack-gate
schema_version: "1.0"
project_slug: "{project-slug}"
date: "{ISO-8601}"
status: pending | decided | partially_decided
---
```

```yaml
stack_decisions:
  - stack_decision_slot: string     # lacuna identificada (ex: "Framework de frontend", "Banco de dados primario")
    category: cloud_provider | framework | database | broker | ci_cd | llm_provider | testing | monitoring | iac | container | cdn | auth_provider | payment | analytics | other
    pertinent_lenses:
      - lens: string                # lens-NN-nome que motiva a decisao
        what_requires: string       # o que desta lente exige esta decisao
    architecture_adr_ref: string | null  # ADR do Architecture Gate que restringe esta decisao
    recommended_options:
      - option_name: string         # nome da opcao (ex: "React", "Next.js", "PostgreSQL")
        description: string         # descricao
        trade_offs: string[]        # trade-offs
        estimated_cost: string | null  # custo estimado (quando aplicavel)
        maturity: experimental | emerging | established | mature | legacy
        ecosystem: string           # qualidade do ecossistema
        team_fit: string | null     # adequacao ao time (se contexto do time foi informado)
        recommendation: strong | moderate | weak | neutral
    recommendation_rationale: string  # racional baseado nas modelagens Ondas 0-7
    human_decision: null | string   # campo a ser preenchido pelo usuario
    decision_rationale: null | string  # racional da decisao humana
```

## Estrutura de ADR de Stack (apos decisao)

```yaml
---
id: "adr-stack-{sequential-id}"
gate: stack
status: accepted | superseded | deprecated
date: "{ISO-8601}"
project_slug: "{project-slug}"
architecture_adr_ref: string | null  # link ao ADR arquitetural correspondente

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                            # lentes que motivaram a escolha + ADR arquitetural restritor
  - path: string
    type: lens | adr | other
    description: string
consumers: []                       # back-filled pelo brain-map — lentes da Phase 2, deliveries, specs que dependem da stack
manual_edges: []                    # edges declaradas explicitamente — supersedes, depends_on, derived_from. Tipos seguem catalogo canonico (schemas/_graph/edge-schema.md).
# Exemplo (decisao de stack revisada em branch):
#   - to: "gates/stack/adr-stack-007-react-spa.md"
#     type: supersedes
#     rationale: "branch adopta Next.js para SSR exigido pelo SEO"
#     target_section: null

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id do snapshot do grafo consultado durante a producao deste ADR de stack.
# Permite ao wave-reviewer auditar leitura parcial (P19) e detectar producao sobre snapshot stale.
evidence:
  graph_snapshot:
    run_id: string                  # run_id de _graph/index.yaml consultado (ULID|UUID)
    consulted_at: string            # ISO-8601 do momento da consulta
    stale_at_read: boolean          # true se /brain-map check reportou diff e usuario optou prosseguir
---
```

> **Nota sobre o grafo.** ADRs de stack tem `architecture_adr_ref` no frontmatter — **convertido pelo `brain-map` em edge `depends_on` desde a v1.97.0** (ate a v1.96.0 a conversao era prometida aqui e **nao existia**: o campo aparecia UMA vez em todo o plugin, neste paragrafo, e zero vezes no motor; medido, 10 ADRs com o campo preenchido produziram 60 arestas e **zero `depends_on`**). `pertinent_lenses[]` na apresentacao alimenta `sources`.
>
> **`constrains` foi RETIRADO desta nota (v1.97.0).** Ele nao consta do catalogo canonico de EdgeTypes (`schemas/_graph/edge-schema.md`) — entao, ainda que o extrator existisse, o `CHECK` da tabela recusaria a aresta. Prometer uma conversao para um tipo inexistente e pior que nao prometer nada: quem depende dela nao encontra a aresta e conclui que o substrato esta incompleto, quando o incompleto e o catalogo. A necessidade real que `lenses_requiring_phase_2[]` expressa — "estas lentes precisam de remodelagem por causa desta decisao" — ja e coberta pelo bloco no corpo do gate, que o `phase-2-orchestrator` le diretamente; se um dia ela precisar de aresta, o caminho e **entrar no catalogo primeiro**.
>
> **A regra 11 deste schema depende do vinculo.** "Decisao de stack em branch que contradiz Architecture Gate canonico sem reabri-lo e bloqueada" **precisa** da aresta para existir: ela estava escrita sobre algo que o motor nao produzia.

```yaml
stack_adr:
  title: string                   # titulo (ex: "Adocao de PostgreSQL como banco primario")
  category: string                # categoria da decisao
  context: string                 # contexto (baseado em Ondas 0-7)
  decision: string                # tecnologia/ferramenta escolhida
  version_pinned: string | null   # versao fixada (se aplicavel)
  options_considered:
    - option: string
      status: chosen | rejected | deferred
      rationale: string
  rationale: string               # racional completo
  consequences:
    positive: string[]
    negative: string[]
    risks: string[]
  lenses_requiring_phase_2:       # lentes que precisam de fase 2 por causa DESTA decisao
    - lens: string                # lens-NN-nome
      phase_2_scope: string       # o que a fase 2 deve enderezar
  cost_implications: string | null  # implicacoes de custo
  revision_premises:
    - premise: string
      monitoring: string
  # v1.121.0+ — `residual_risks[]`: a premissa sobre o MUNDO que esta escolha
  # de tecnologia pressupoe. Leitor desde a v1.98.0 (dimensao do
  # `/readiness launch` + detector `residual_risk_refuted`), escritor nenhum ate
  # aqui: medido, **0 de 173** decisoes congeladas o declaravam.
  #
  # No Stack Gate a premissa raramente e tecnica — e sobre fornecedor,
  # jurisdicao, precificacao e porte da operacao. `revision_premises[]` (acima)
  # captura o GATILHO de revisao; `residual_risks[]` captura a PREMISSA e o
  # estado da medicao dela. Ver `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md`.
  #
  # DATE-GATE: exigido em ADR criado a partir da v1.121.0 (`date` no
  # frontmatter). ADR anterior sem o bloco e divida legada.
  residual_risks:
    - premise: string
      load_bearing_for: string
      if_fails: string
      verification: string | null
      verification_state: verified | refuted | partial | unverified
      verified_at: string | null
      owner: string | null
```

## Lentes que Requerem Fase 2 pos-Stack Gate

| Lente | O que ganha na Fase 2 |
|-------|----------------------|
| 3 (Data) | Banco concreto, schema real, migracoes, vector store concreto, CDC tool |
| 7 (Components) | Framework (React/Vue/Svelte), design tokens concreto, Storybook, reuso cross-runtime. **(v1.49.0+)** Havendo web client, o ADR de design tooling registra decisao explicita de Storybook (`storybook: adopted \| declined` + racional) — nunca ausencia; contrato lido por `/storybook` e pelo `impl-executor` |
| 8 (Tests) | Frameworks por camada (Jest/Vitest, Playwright/Cypress, k6), SAST, device farm |
| 10 (Structural) | PSMs concretos, OpenAPI generator, Protobuf, ferramentas T2M |
| 11 (Events) | Broker (Kafka/RabbitMQ/SQS), serializacao (Avro/Protobuf), schema registry, outbox impl |
| 12 (Integrations) | API gateway, mock server, contract testing (Pact), HTTP client |
| 13 (Orchestration) | Workflow engine (Temporal/Step Functions), filas, retry policies concretas |
| 17 (Observability) | Stack concreta (Datadog/Grafana/Honeycomb), OTel collector, dashboards |
| 21 (Harness) | Provedor LLM, framework evals, vector store concreto |
| 22 (Systems) | Topologia em servicos concretos com nomes, repos, tecnologias |
| 23 (Platform) | AWS/GCP/Azure, Terraform/Pulumi/CDK, K8s/ECS/Lambda/Cloud Run |
| 25 (Release) | CI provider, registry, feature flags, pipelines por superficie |
| 26 (Analytics) | Ferramenta analytics, warehouse, semantic layer, experimentacao |
| 31 (Surfaces) | Tecnologia por superficie, push, crash reporting, code push, distribuicao |

---

## Regras de Validacao

1. Todo slot deve referenciar ao menos uma lente que motiva a decisao.
2. Toda decisao deve ter ao menos 2 opcoes consideradas com trade-offs.
3. Decisoes que contradizem ADRs do Architecture Gate sao condicao de bloqueio — exigem reabertura do Architecture Gate.
4. Lentes que precisam de fase 2 devem ser listadas explicitamente apos cada decisao.
5. Decisoes parciais (alguns slots decididos, outros pendentes) sao permitidas — `status: partially_decided`.
6. Custo estimado e opcional mas recomendado quando a diferenca entre opcoes e significativa.
7. **`residual_risks[]` obrigatorio no fecho (v1.121.0+, date-gated).** Toda decisao de stack declara pelo menos uma premissa sobre o MUNDO com `verification_state`, ou declara explicitamente `residual_risks: []` com a razao. **Nao cobrado em ADR com `date` anterior a v1.121.0.** Ver `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md`.

---

## Modo de Operacao em Branch (NOVO em v0.4.0)

Quando o gate opera em branch, o ADR de stack e gravado em `gates/branches/{branch-slug}/stack/`. Toda execucao em branch declara explicitamente o modo via `_mode.md`:

```yaml
---
gate: stack
branch_slug: string
mode: extend | reopen
declared_at: "{ISO-8601}"
declared_by: string                  # user or agent that recorded the mode
rationale: string                    # por que extend ou reopen
human_gate_steps: 1 | 2              # extend = 1 etapa; reopen = 2 etapas
canonical_adr_invalidated: string | null  # path do ADR canonico de stack invalidado (so quando mode=reopen)
revision_adr: string | null          # path do adr-stack-NNN-revision-*.md gerado (so quando mode=reopen)
architecture_adr_ref: string | null  # ADR arquitetural que enquadra a decisao de stack (mantido)
---
```

### Modo `extend` (preferencial)

- Branch decide sobre **slot novo** de stack (categoria nao decidida no Stack Gate canonico ou nova categoria introduzida pela branch).
- **Nao invalida ADR canonico** do trunk.
- Filename: `adr-stack-NNN-extend-{assunto}.md` (v1.80.0+ — o slug nomeia o **assunto**; o veredito vive no `title`/`status`, que sao emendaveis).
- Human-gate em **uma etapa**.
- Atualiza `branch-manifest.md#canonical_divergences.adr_extensions[]`.

### Modo `reopen` (excecional)

- Branch **invalida** ADR de stack canonico do trunk (ex.: trocar React SPA por Next.js SSR).
- Filename: `adr-stack-NNN-revision-{assunto}.md` (v1.80.0+ — o slug nomeia o **assunto**; o veredito vive no `title`/`status`, que sao emendaveis).
- ADR contem campo `supersedes: <path-do-adr-canonico>` em `manual_edges[]`.
- Human-gate em **duas etapas**:
  1. **Etapa 1:** apresenta ADR canonico que sera invalidado, justificativa, impacto em phase-2 e custos. Usuario aprova **a invalidacao**.
  2. **Etapa 2:** apresenta opcoes de revisao com trade-offs, custo, impacto em ecossistema. Usuario decide a nova direcao.
- Severidade `critical` em `branch-manifest.md#canonical_divergences.adr_invalidations[]`.
- Bloqueia merge automatico para trunk.
- Reabertura de stack requer revisar `lenses_requiring_phase_2[]` da branch.

### Validacoes adicionais em branch

7. Branch sem `_mode.md` declarado: bloquear gravacao do ADR.
8. `mode=reopen` sem `canonical_adr_invalidated` preenchido: bloquear gravacao.
9. `mode=reopen` sem registro em `branch-manifest.md#canonical_divergences.adr_invalidations[]`: bloquear gravacao.
10. `mode=extend` que tente invalidar ADR canonico: rejeitar e exigir reopen.
11. Decisao de stack em branch que contradiz Architecture Gate canonico **sem reabrir Architecture Gate canonico tambem** e bloqueada — propagacao obrigatoria.
12. **Evidence graph_snapshot obrigatorio (P16, v1.2.0+).** Todo ADR de stack gravado DEVE declarar `evidence.graph_snapshot.run_id`. Sem evidence, bloqueio pelo wave-reviewer (categoria `graph_evidence_missing`, severidade `critical`).
