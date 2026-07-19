---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-03-estrutura-pastas-projeto
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-architectural-playbook
must_read_together_with:
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-00-contrato-de-verdade.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-01-identidade.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-02-estrutura-pastas-plugin.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-03-estrutura-pastas-projeto.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-04-fases-do-plugin.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-05-agentes-transversais.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-06-skills-mapeamento.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-07-grafo-orquestracao.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-08-decisoes-estrategicas.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-11-auto-melhoria.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-12-principios-invioloaveis.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-13-referencia-cruzada.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-14-checklist-construcao.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-03-estrutura-pastas-projeto`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 3. Estrutura de Pastas do Projeto (criada pelo plugin)

```
{project-slug}/
├── {project-slug}-app/
│   ├── frontend/
│   │   └── {client}/                   # web, mobile, extension, desktop, etc.
│   │       ├── AGENTS.md               # Instruções globais + específicas + tree (substrato real — v1.29.0+)
│   │       ├── CLAUDE.md               # → symlink relativo p/ AGENTS.md (lido pelo Claude Code; v1.29.0+)
│   │       ├── README.md               # Setup local, scripts, requisitos de ambiente
│   │       ├── {deps-file}             # Dependências conforme stack (package.json, requirements.txt, pyproject.toml, Cargo.toml, etc.)
│   │       ├── {lock-file}             # Lock file conforme stack (package-lock.json, yarn.lock, pnpm-lock.yaml, poetry.lock, etc.)
│   │       ├── .gitignore
│   │       ├── Dockerfile              # Se stack inclui Docker (condicional)
│   │       ├── docker-compose.yml      # Se stack inclui Docker (condicional)
│   │       └── (código do projeto)
│   └── backend/
│       └── {service}/
│           ├── AGENTS.md               # Substrato real (v1.29.0+)
│           ├── CLAUDE.md               # → symlink relativo p/ AGENTS.md (v1.29.0+)
│           ├── README.md
│           ├── {deps-file}             # Dependências conforme stack
│           ├── {lock-file}             # Lock file conforme stack
│           ├── .gitignore
│           ├── Dockerfile              # Se stack inclui Docker (condicional)
│           ├── docker-compose.yml      # Se stack inclui Docker (condicional)
│           └── (código do projeto)
│
└── {project-slug}-brain/
    ├── AGENTS.md                       # Mapa de arquitetura do Brain (árvore + descrições) — substrato real (v1.29.0+)
    ├── CLAUDE.md                       # → symlink relativo p/ AGENTS.md (v1.29.0+)
    ├── metadata.yaml                   # Lastro: slugs, repos, git author, substrate_filename_mode, multiprovider_enabled
    ├── briefing/
    │   ├── briefing.md                       # Briefing estruturado do projeto (trunk). v1.7.0+: briefing-consolidated.md descontinuado.
    │   └── branches/                         # Evolution branches (criadas pelo evolving-router)
    │       └── {NNN}-{branch-slug}/          # v1.7.0+: pasta numerada cronologicamente (NNN = index zero-padded). Ver _core/BRANCH_FOLDER_NAMING.md.
    │           ├── branch-briefing.md        # Briefing escopado da branch
    │           └── branch-manifest.md        # Tracking: impacto, relacionamento com trunk, SDD
    ├── modeling/
    │   ├── wave-0/                     # Enquadramento — tudo vem do briefing + posicionamento
    │   │   ├── lens-24-positioning.md  # Posicionamento e Narrativa de Produto
    │   │   ├── lens-02-requirements.md # Requisitos (funcionais, NFRs, SLOs, trade-offs)
    │   │   └── lens-15-opportunities.md # Oportunidades (feature plays, platform plays, adjacent possibles)
    │   ├── wave-1/                     # Moldura de risco e restrições externas
    │   │   ├── lens-20-governance.md   # Governança e Compliance (LGPD, GDPR, PCI-DSS, SOC2, etc.)
    │   │   ├── lens-28-privacy.md      # Privacy Engineering (Privacy by Design, consent, DPIA)
    │   │   └── lens-16-risks.md        # Riscos e Guardrails (STRIDE, defense in depth, guardrails de IA)
    │   │
    │   │   # ═══ ARCHITECTURE DECISION GATE (entre Onda 1 e Onda 2) ═══
    │   │   # ADRs em gates/architecture/ — congela forma: estilo arquitetural, topologia,
    │   │   # mapa de superfícies, tenancy, AI/agentic, organização de código
    │   │
    │   ├── wave-2/                     # Núcleo semântico do produto
    │   │   ├── lens-01-domain.md       # Domínio (DDD, bounded contexts, Event Storming, linguagem ubíqua)
    │   │   ├── lens-04-behavior.md     # Comportamento (BDD, cenários, máquinas de estado, policies)
    │   │   └── lens-11-events.md       # Eventos e Causalidade (event-driven, sagas, CQRS, outbox)
    │   ├── wave-3/                     # Estrutura do sistema e dos dados
    │   │   ├── lens-22-systems.md      # Sistemas / Arquitetura de Referência (topologia, fronteiras, fluxos críticos)
    │   │   ├── lens-14-coupling.md     # Acoplamento (tipos, blast radius, Composable/MACH, desacoplamento)
    │   │   ├── lens-03-data.md         # Dados (persistência, schemas, CQRS, CDC, lineage, vector stores)
    │   │   └── lens-27-teams.md        # Times e Topologia Organizacional (Team Topologies, ownership, Conway)
    │   ├── wave-4/                     # Abstrações estruturais e fronteiras externas
    │   │   ├── lens-10-structural.md   # Estrutural e Semântica / MDA (CIM/PIM/PSM, M2M/M2T/T2M, DSLs)
    │   │   ├── lens-12-integrations.md # Integrações (contract-first, OpenAPI, AsyncAPI, sandbox parity)
    │   │   └── lens-09-variability.md  # Variabilidade e Configuração (entitlements, feature flags, policies, tiering)
    │   ├── wave-5/                     # Experiência e projeção para o usuário
    │   │   ├── lens-05-experience.md   # Experiência (personas operacionais, jornadas, acessibilidade, i18n)
    │   │   ├── lens-31-surfaces.md     # Superfícies de Cliente, Distribuição e Ciclo de Vida (mapa de superfícies, decisões transversais, catálogo por superfície)
    │   │   ├── lens-06-ui-macro.md     # UI Macro — Fase 1 (wireframes, rotas, renderização, headless, deep linking)
    │   │   ├── lens-07-components.md   # Componentes — Fase 2 / Componentização Extrema (primitivos → páginas, design tokens, Storybook)
    │   │   └── lens-29-content.md      # Knowledge Management e Conteúdo (content modeling, CMS, taxonomia, RAG content)
    │   ├── wave-6/                     # Execução, orquestração e harness
    │   │   ├── lens-13-orchestration.md # Orquestração (workers, workflows duráveis, sagas, human-in-the-loop)
    │   │   ├── lens-21-harness.md      # Harness Engineering / AI+Agentic (system prompts, RAG, evals, tool use, memória, context engineering)
    │   │   └── lens-17-observability.md # Observabilidade (SLIs/SLOs, OpenTelemetry, error budgets, observabilidade de IA)
    │   ├── wave-7/                     # Plataforma, entrega e economia
    │   │   ├── lens-23-platform.md     # Plataforma e Infraestrutura de Execução (cloud, IaC, rede, multi-região, segurança)
    │   │   ├── lens-25-release.md      # Release Engineering e Entrega Contínua (branching, progressive delivery, DORA, pipelines por superfície)
    │   │   └── lens-19-cost.md         # Custo e Unit Economics (FinOps, custo por request/tenant/token, margem)
    │   │
    │   │   # ═══ STACK DECISION GATE (entre Onda 7 e Onda 8) ═══
    │   │   # ADRs em gates/stack/ — congela matéria: provedor de cloud, frameworks,
    │   │   # banco específico, broker, CI/CD, provedor de LLM, ferramentas concretas
    │   │
    │   ├── wave-8/                     # Validação, evolução e operação humana
    │   │   ├── lens-08-tests.md        # Testes e Validação (pirâmide, gates CI, mocks como spec, SAST, device farms)
    │   │   ├── lens-18-evolution.md    # Evolução (ADRs, deprecation policy, strangler fig, expand-contract)
    │   │   ├── lens-26-analytics.md    # Dados de Produto e Experimentação (taxonomia eventos, warehouse, A/B, north star)
    │   │   └── lens-30-support.md      # Suporte, Operação Humana e Success (reactive, proactive, HITL, ferramentas internas)
    │   │
    │   └── phase-2/                    # Fase 2 das 15 lentes pós-Stack Gate — modelo agnóstico ganha linguagem da stack
    │       ├── lens-03-data-p2.md      # Dados P2: Postgres/MySQL/Mongo, schema real, migrações, vector store concreto, CDC tool
    │       ├── lens-07-components-p2.md # Componentes P2: framework (React/Vue/Svelte), design tokens concreto, Storybook, reuso cross-runtime
    │       ├── lens-08-tests-p2.md     # Testes P2: frameworks por camada (Jest/Vitest, Playwright/Cypress, k6), SAST da stack, device farm
    │       ├── lens-10-structural-p2.md # Estrutural P2: PSMs concretos, OpenAPI generator, Protobuf, ferramentas T2M
    │       ├── lens-11-events-p2.md    # Eventos P2: broker (Kafka/RabbitMQ/SQS), serialização (Avro/Protobuf), schema registry, outbox impl
    │       ├── lens-12-integrations-p2.md # Integrações P2: API gateway, mock server, contract testing (Pact), HTTP client
    │       ├── lens-13-orchestration-p2.md # Orquestração P2: workflow engine (Temporal/Step Functions), filas, retry policies concretas
    │       ├── lens-17-observability-p2.md # Observabilidade P2: stack concreta (Datadog/Grafana/Honeycomb), OpenTelemetry collector, dashboards
    │       ├── lens-21-harness-p2.md   # Harness P2: provedor LLM (Anthropic/OpenAI/Bedrock), framework evals (Braintrust/LangSmith), vector store concreto
    │       ├── lens-22-systems-p2.md   # Sistemas P2: topologia em serviços concretos com nomes, repositórios, tecnologias
    │       ├── lens-23-platform-p2.md  # Plataforma P2: AWS/GCP/Azure, Terraform/Pulumi/CDK, Kubernetes/ECS/Lambda/Cloud Run
    │       ├── lens-25-release-p2.md   # Release P2: CI provider (GitHub Actions/GitLab CI), registry, feature flags (LaunchDarkly/Unleash), pipelines por superfície (Fastlane, web-ext, electron-builder)
    │       ├── lens-26-analytics-p2.md # Analytics P2: ferramenta analytics (Amplitude/PostHog), warehouse (BigQuery/Snowflake), semantic layer (dbt/Cube), experimentação (Statsig/GrowthBook)
    │       └── lens-31-surfaces-p2.md  # Superfícies P2: tecnologia por superfície (React Native/Flutter/nativo, Electron/Tauri, MV3/Plasmo, PHP/Gutenberg), push, crash reporting, code push, distribuição
    │
    ├── gates/
    │   ├── architecture/               # ADRs do Architecture Decision Gate (entre Onda 1 e Onda 2)
    │   │   └── adr-{id}.md             # Cada ADR: enunciado, opções, decisão, racional (Ondas 0-1), dependências, premissas de revisão
    │   └── stack/                      # ADRs do Stack Decision Gate (entre Onda 7 e Onda 8)
    │       └── adr-{id}.md             # Cada ADR: tecnologia concreta, racional (Ondas 0-7), link ao ADR arquitetural correspondente
    │
    ├── sdd/                            # Pipeline de Spec-Driven Development — camada de execução
    │   ├── substrate.md                # §1 Consolidação de substrato (5 artefatos: mapa subsistemas, matriz contratos, mapa superfícies, ownership, cardápio políticas de fluxo)
    │   ├── deliveries/                 # Recortes de entrega — ponto de entrada operacional do SDD
    │   │   └── {delivery-id}/
    │   │       ├── delivery-cut.md     # §2 Recorte: referências âncora aos artefatos da pipeline macro (subsistema, BCs, BDD, eventos, NFRs, contratos, ADRs, privacy, threats)
    │   │       ├── slice-spec.md       # §3 Spec de Comportamento da Fatia (4 propriedades: rastreabilidade bidirecional, cobertura mensurável, não-objetivos explícitos, critérios testáveis)
    │   │       ├── local-adrs/         # §4 Decisões Locais da Fatia (refinam ADRs globais, nunca contradizem)
    │   │       │   └── adr-local-{id}.md
    │   │       ├── stochastic-spec.md  # §5 Spec da Fronteira Estocástico/Determinístico (quando aplicável: contrato de saída, golden dataset, evals, guardrails, plano de degradação)
    │   │       ├── impl-plan.md        # §7 Plano de Implementação (fatias internas a subsistema, sequenciamento, spikes separados de fatias, riscos)
    │   │       ├── flow-policy.md      # §6 Política de Fluxo declarada (contract-first sequencial | contract-first paralelo com mock | expand-contract coordenado)
    │   │       └── tasks/
    │   │           └── task-{id}.md    # §8 Tasks (âncora na spec, critério de aceitação local, tamanho para falhar barato, adaptação para agentes IA)
    │   ├── contracts/                  # Contratos versionados — artefatos de spec de primeira classe
    │   │   └── {contract-id}.md        # Produtor, consumidor(es), protocolo (REST/GraphQL/gRPC/evento/webhook), versão semântica, link à spec
    │   # golden-datasets: MOVIDOS para o App em v1.58.0+ — golden e dado executável .jsonl e vive em
    │   # {slug}-app/evals/datasets/{component-id}/ (P15: dado executável no App, não no Brain-Markdown;
    │   # o eval suite e o CI rodam de lá). Ver impl-eval-executor + agent-evaluation-protocol.
    │
    ├── specs/                          # Specs executáveis (referenciadas pelas tasks)
    │   └── {spec-id}.md
    ├── evolution/
    │   ├── adr-revisions/              # ADRs de reabertura de gate (evento sério, impacto retroativo)
    │   │   └── adr-revision-{id}.md
    │   └── bug-log.md                  # Log estruturado de bugs/fixes (id, descrição, causa-raiz, fix, testes, lente afetada, commit/PR)
    ├── roadmap/
    │   └── roadmap.md                  # Localização decidida na modelagem (Brain, App ou ambos) — registrado em ADR
    └── operational/
        └── logs/                       # Logs operacionais estruturados (schema: timestamp, fase, agente, ação, artefatos tocados, resultado)
```

### 3.1. AGENTS.md raiz (+ CLAUDE.md symlink) + pasta `core/` + pasta `_strategic/` (v1.8.0+, ampliado v1.9.0+ e v1.20.0+)

A estrutura acima do projeto **vive na raiz** `{project-slug}/`, que **a partir de v1.8.0** ganha tambem:

- **`{project-slug}/AGENTS.md` (+ `CLAUDE.md` symlink, v1.29.0+)** — Mapa raiz do projeto, gerado por `/init` a partir de `templates/project-root-claude-md.md`. **A partir de v1.29.0**, o arquivo físico real é `AGENTS.md` e `CLAUDE.md` é um symlink relativo para ele (substrato universal multi-provider — Claude lê `CLAUDE.md`, OpenCode/Codex leem `AGENTS.md` nativo; conteúdo idêntico por construção). Esta é uma das 3 locations geradas que seguem a doutrina (repo-root, `{slug}-brain/`, `{slug}-app/{subpasta}/`); ver `_core/SUBSTRATE_FILENAME_PROTOCOL.md` (INV-1..6 + copy-mode fallback via `metadata.yaml#substrate_filename_mode`). **Princípio do Output Único — AGENTS.md (v1.31.0+, §2.5 do protocolo):** todo gerador escreve APENAS `AGENTS.md` real + garante o symlink `CLAUDE.md` (INV-2); nomear `CLAUDE.md` como arquivo de output gerado é anti-padrão (write-hole se executado, doc-drift se prosa), auditado pelos guards `substrate_filename_violation`/`substrate_filename_doc_drift` do `/plugin-coherence-check` (Categoria V). **v1.9.0+:** mantido vivo pelo agente `project-structure-curator` (sub-passo final do `/brain-map rebuild`). Contem: header com versao do plugin + briefing, "Estrutura do Projeto" (refletindo o estado materializado do Brain + App + core/ + `_strategic/` v1.20.0+), "Repositorios" (single-repo v1.9.0+), "Idioma do Produto", "Fontes da Verdade — Brain + core/ + `_strategic/`", "Pasta `core/` — Apontamentos Vivos" (tabela viva), "Pasta `_strategic/` — Mappings Vivos" (v1.20.0+, lazy — materializada apenas quando projeto invocou `/strategic-map`), "Track Ativa", "Fluxo de Trabalho". Operador nao edita estas secoes manualmente — automatizado pelo curator.

- **`{project-slug}/core/`** — Pasta canonica nova v1.8.0+ que vive **fora do Brain**, irma de `{slug}-brain/` e `{slug}-app/`. Materializa **verdade empirica complementar** ao Brain (mockups de codigo, relatorios tecnicos, decision logs, JSONs validados). Estrutura:
  ```
  core/
  ├── README.md                  # Convencao da pasta (gerado por /init a partir de templates/core-folder-readme.md)
  └── {tema}/                    # Subpastas livres por tema, criadas pelo operador conforme demanda
      ├── README.md              # Opcional — qual lentes consultam
      ├── _decisions-log.md      # Opcional — log canonico de decisoes (D1-Dn)
      ├── {sub-topico}/          # Sub-sub-pastas livres
      └── *.md                   # Cada arquivo ganha header canonico v1.8.0+ injetado pelo hook brain_reverse_link_hook
  ```
  Cada arquivo `.md` sob `core/{tema}/` recebe **automaticamente** o header canonico (9 campos minimos — ver `schemas/core/core-artifact-schema.md`): `core_artifact_id`, `type: core_artifact`, `core_kind` (enum), `created_at`, `last_updated_at`, `briefing_version_at_creation`, `briefing_version_at_last_update`, `pointed_from_briefing` (bool), `pointed_from_anchors[]`, `canonical_topic`. Em v1.13.0+ o schema ganha 6 campos opcionais via `_core/EMPIRICAL_PROTOCOL.md` (anteriormente `EMPIRICO_PROTOCOL.md`, renomeado em v1.15.0): `archetype` (A-M dos 13 arquetipos canonicos), `silence_canonization_alert`, `silence_canonization_reason`, `canonization_alert_extended_until`, `canonization_extension_reason`, `previous_artifact_ids[]`. Quando o briefing aponta para `core/` via `/canonize` (v1.13.0+, alias canonico de `/ingest --from-core`), materializa-se edge `empirical_anchor` no grafo (namespace `core:` no node_index). Detalhes em `_core/CORE_FOLDER_PROTOCOL.md` + `_core/EMPIRICAL_PROTOCOL.md`.

**Comandos canonicos do Empirical (v1.13.0+, renomeados em v1.15.0; aliases pt removidos em v1.18.0):** `/empirical {descricao}` cria estrutura sistematizada em `core/{tema}/` baseada em 13 arquetipos canonicos (A=Raspagem, B=Browser/Playwright, C=API/MCP, D=Processamento, E=UX, F=AI/LLM, G=Infra/Cloud, H=Pagamentos, I=Mensageria, J=Auth, K=Realtime, L=Geracao de conteudo, M=Freeform). `/canonize {tema}` aponta no briefing (alias intuitivo de `/ingest --from-core`). Inclui renomeacao on-canonization quando engine canonical declarada diverge do tema atual. Identificador canonico em ingles (Convencao de Idioma Nivel 1) — aliases em portugues `/empirico` e `/canonizar` introduzidos como stubs em v1.15.0 foram removidos definitivamente em v1.18.0. Reduz carga cognitiva sem forcar template rigido.

**Council — topic dedicado datado (v1.32.0+; elevado em v1.62.0+):** `/council {solicitacao}` projeta um conselho de personas-lente sob medida e materializa em `core/council/{assunto-slug}-{run-id}/` — **topic dedicado datado** (deixou de ser folder livre em v1.62.0). O assunto-slug e descritivo (ex.: `hero-copy`, `seat-based-pricing`), **NUNCA com 'council' no nome**. Anatomia canonica: o **indice da rodada** e `_council.md` (file_kind `council_index` — NAO `AGENTS.md`, evitando o guard `substrate_filename_violation`); a **metodologia** vive na subpasta `heuristics/` (nome PADRAO em ingles, **estavel na rodada**) — `_council-archetype.md` (o conselho projetado: personas-lente + frameworks + metodologia), `persona-NN-{nome}.md` e `_panorama.md`; e **cada entrega** vive numa pasta `delivery-{run-id}/` propria (**append-only** — a mesma `heuristics/` pode gerar varias entregas datadas). Rodadas datadas e imutaveis; disciplina append-only (nova entrega ⇒ nova pasta `delivery-{run-id}/`; nova metodologia ⇒ nova rodada). A pasta `council/` == `canonical_topic` (**sem remap**, como `security`) — o hook reconhece o header especializado e canoniza via `/canonize core/council/{assunto-slug}-{run-id}/...` (uma entrega ou a rodada). Council e **ancora empirica generica** — deliberacao sob demanda, sem consumo mandatorio pelas lentes (divergencia deliberada dos tribunais/solution-design). O Good-Idea Council fixo (`/council-idea`) foi **descontinuado em v1.62.0** (redundante depois dos tribunais; o conselho dinamico ja cobre "isso e uma boa ideia?" projetando um roster adversarial). Materializado pelo agente `briefing-council`; taxonomia canonica na skill `council-archetypes`.

**Product Vision — folder de nome fixo `core/product-vision/` (pre-briefing):** `/product-vision {briefing bruto}` materializa um **documento de visao de produto ponta a ponta** em `core/product-vision/` — pasta de **nome FIXO** cujo `.md` e core_artifact generico (header canonico injetado pelo hook — **zero edicao no hook**, sem entrada em `CANONICAL_TOPIC_REMAP`). Modelo **freeform** (como o Council, mas com pasta de nome fixo em vez de slug livre): o documento e **arquivo unico**, fragmentado por P17/P19 (indice + partes) apenas se ultrapassar 20k tokens. NAO usa subpasta de metodologia (`heuristics/`) — a metodologia vive na skill protocolar `product-vision-narrative` do plugin, nao no `core/` do projeto. Capacidade transversal opt-in recomendada como **primeira etapa**, **antes** do `briefing-ingest`: a visao gerada e destilada no briefing via **`/canonize core/product-vision/`** (ou `/ingest --from-core`). Materializado pelo agente `product-vision-writer` (acionado pela casca `/product-vision`).

- **`{project-slug}/_strategic/`** (v1.20.0+) — Pasta canonica nova **sibling de `core/`** no repo root, materializada **lazy** apenas na primeira invocacao de `/strategic-map` ou `/strategic-def`. Materializa **camada estrategica paralela** ao projeto: Strategic Mappings (SM) — modelos conceituais estruturados (positioning landscape, segmentation matrix, stack options, compliance map, acquisition matrix, pricing logic map) como conhecimento estrategico vivo, transversal, **removivel a qualquer momento sem afetar o substrato canonico em `{slug}-brain/`**. Estrutura tripartite obrigatoria por SM:
  ```
  _strategic/
  ├── .gitkeep                  # Reserva pasta agregadora em git (criado no primeiro /strategic-map)
  └── {slug-mapping}/           # Strategic Mapping (canonical_topic: strategic_mapping)
      ├── README.md             # Mapping raiz (sumario executivo + estrutura + cross-refs)
      ├── {tema}/               # Subpastas tematicas (eixos de decomposicao natural do dominio)
      │   └── README.md         # Sumario do tema + analise estruturada
      └── _definitions/         # Pasta reservada (slug `_definitions` bloqueado em /strategic-map)
          ├── .gitkeep
          └── {termo-slug}.md   # Definicoes canonicas crescem sob demanda via /strategic-def
  ```
  Cada arquivo `.md` sob `_strategic/{slug-mapping}/` recebe **automaticamente** header canonico (9 campos minimos) injetado pelo hook PostToolUse v1.20.0+ via `is_strategic_artifact()` paralela a `is_core_artifact()` — com `canonical_topic: strategic_mapping` forcado. Slug `_strategic` reservado (bloqueado em `/strategic-map`).

**Diferenca semantica `core/` vs `_strategic/` (v1.20.0+):**

| Aspecto | `core/` (Empirical Canonical) | `_strategic/` (Strategic Mapping) |
|---|---|---|
| **Captura** | Prova de execucao validada | Modelo conceitual estruturado |
| **Contrato** | Pre-canonical -> canonical obrigatorio | Camada paralela transversal (canonizacao opt-in) |
| **Apontamento no briefing** | Esperado eventualmente via `/canonize` | Opcional — pode permanecer paralelo indefinidamente |
| **Drift radar** | Detectado por `/radar` (`core_drift`) | Sem alerta (SM nao tem contrato canonical obrigatorio) |
| **Removibilidade** | Apos canonizacao, integrado ao substrato canonico | Sempre removivel sem afetar Brain |
| **Hook** | `is_core_artifact()` injeta header com `canonical_topic` auto-inferido | `is_strategic_artifact()` injeta com `canonical_topic: strategic_mapping` forcado |

**Comandos canonicos do Strategic Mapping (v1.17.0+, path realocado em v1.20.0+):** `/strategic-map <slug>` cria SM tripartite em `_strategic/<slug>/` (agente `strategic-mapper` cor `magenta` consulta briefing + 4 invariantes da abstracao + heuristica densidade <8/8-20/>20kB + auditor agnostico). `/strategic-def <slug-mapping> <termo>` cria/atualiza definicao em `_strategic/<slug-mapping>/_definitions/<termo-slug>.md` (agente `strategic-definer` cor `cyan`). Slugs `_definitions` e `_strategic` bloqueados como argumento. Trajetoria historica: v1.17.0-v1.18.0 SM em `core/<slug>/`; v1.19.0 em `core/_strategic/<slug>/`; v1.20.0+ em `_strategic/<slug>/` sibling de `core/`. Detalhes em `_core/STRATEGIC_MAPPING_PROTOCOL.md` v1.2.0+.

### 3.2. Single-repo canonico v1.9.0+ (`{project-slug}/` como repo unico)

Anterior a v1.9.0 o plugin canonizava **dois repositorios git separados** em `{slug}-app/` e `{slug}-brain/` (com `repositories.app` e `repositories.brain` em metadata.yaml). **A partir de v1.9.0** o esquema foi **consolidado**: o `{project-slug}/` (raiz, cobrindo brain + app + core/ + `_strategic/` v1.20.0+) e **um unico repositorio git**, declarado em `metadata.yaml#repositories.project`.

Razao: na pratica, o `{slug}-app/` e projecao da verdade modelada no `{slug}-brain/` — fragmentar em 2 repos separados criava fricao (commits que tocam briefing + spec + codigo precisavam ser dividios artificialmente em 2 PRs, perdendo rastreabilidade). v1.9.0+ permite commits que misturam Brain + App + core/ + `_strategic/` livremente.

**Committer canonico v1.9.0+ (autoria humana exclusiva — P10 reforcado):** antes de cada commit, o agente `git-ops` sincroniza `git config user.name` e `user.email` do `.git/` local do `{repo-root}/` com `metadata.yaml#git_author`. Operacao automatica e nao-destrutiva — anteriormente o committer era heranca de `git config global` do operador, que podia divergir do operador real do projeto.

Migracao de projetos v1.8.x: ver `migrations/v1.8.1-to-v1.9.0.md` (Step 3 — consolidacao de `.git/` separados com human-gate em duas etapas + 3 opcoes de preservacao de historico).

---
