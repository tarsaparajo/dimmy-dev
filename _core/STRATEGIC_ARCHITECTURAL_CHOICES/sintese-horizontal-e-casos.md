---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: parts
discriminator: sintese-horizontal-e-casos
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-strategic-architectural-choices
must_read_together_with:
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-01-estilo-macro.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-02-composicao-produto.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-03-organizacao-dominio.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-04-backend-aplicacao.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-05-frontend-experiencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-06-dados-persistencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-07-eventos-mensagens.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-08-infra-deploy.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-09-multi-tenant.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-10-seguranca-governanca.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-11-superficies-cliente.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-12-ai-agentic.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-13-organizacao-codigo.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-14-decisoes-transversais.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/sintese-horizontal-e-casos.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `sintese-horizontal-e-casos`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

# Visão Horizontal Consolidada

```md
Escolhas Estratégicas Arquiteturais
├── 1. Estilo Macro                               [Architecture Gate]
│   ├── Monolítico
│   ├── Monolito Modular
│   ├── Service-Based
│   ├── Microservices
│   ├── SOA
│   └── Serverless
│   (anti-pattern: Distributed Monolith)
│   (padrão de evolução: Strangler Fig)
│
├── 2. Composição de Produto                      [Architecture Gate]
│   ├── Headless
│   ├── Composable
│   ├── MACH
│   ├── API-First
│   ├── Plugin-Based
│   ├── Config-Driven
│   ├── Schema-Driven    (forma)
│   └── Metadata-Driven  (comportamento)
│
├── 3. Organização de Domínio                     [Architecture Gate]
│   ├── DDD
│   ├── Bounded Contexts
│   ├── Clean / Hexagonal / Onion  (mesma família)
│   ├── Layered
│   ├── Feature-Based
│   └── Vertical Slice
│
├── 4. Backend                                    [Architecture Gate]
│   ├── BFF
│   ├── API Gateway
│   ├── REST / GraphQL / gRPC / tRPC
│   ├── CQRS
│   ├── Event Sourcing
│   └── Workflow-Oriented Backend
│
├── 5. Frontend                                   [Architecture Gate por superfície]
│   ├── SPA / SSR / SSG / ISR / RSC  (web)
│   ├── JAMstack
│   ├── Microfrontends
│   ├── Component-Driven UI
│   └── Schema-Driven UI
│
├── 6. Dados                                      [Architecture Gate (categoria) + Stack Gate (produto)]
│   ├── Relational / Document / Key-Value
│   ├── Graph / Vector / Time-Series / Search
│   ├── Event Store
│   ├── Data Lake / Warehouse / Lakehouse
│   └── Polyglot Persistence (meta)
│
├── 7. Eventos e Integrações                      [Architecture Gate]
│   ├── Event-Driven
│   ├── Queue / Pub-Sub / Streaming
│   ├── Webhooks (consumo)
│   ├── ETL/ELT / iPaaS
│   ├── Workflow Orchestration
│   └── Padrões: Outbox, Saga, Idempotência, DLQ
│
├── 8. Infraestrutura                             [Architecture Gate (categoria) + Stack Gate (produto)]
│   ├── Cloud-Native / Containers / Kubernetes
│   ├── Serverless / PaaS / IaaS
│   ├── Service Mesh / Sidecar
│   ├── Edge
│   └── Hybrid / Multi-Cloud
│
├── 9. SaaS e Multi-Tenant                        [Architecture Gate]
│   ├── Single-Tenant
│   ├── Shared DB / Separate Schema / Separate DB
│   ├── Feature Flags / Entitlements
│   ├── Plan-Based / Usage-Based
│   └── Tier híbrido
│
├── 10. Segurança e Governança                    [Architecture Gate (categoria) + Stack Gate (produto)]
│   ├── Zero Trust
│   ├── RBAC / ABAC / PBAC / RLS
│   ├── Audit-First
│   ├── Observability-Driven
│   ├── Resilience Engineering
│   └── Compliance-Ready
│
├── 11. Superfícies de Cliente, Distribuição e Ciclo de Vida  [Architecture Gate]
│   ├── Web
│   ├── Mobile Nativo (iOS, Android)
│   ├── Mobile Híbrido (RN, Flutter, Capacitor, KMP, MAUI)
│   ├── Extensão de Browser (MV3, Firefox, Safari, Edge)
│   ├── Desktop (Electron, Tauri, nativo, PWA instalável)
│   ├── Plugin de WordPress
│   ├── Webhook Receivers (saída)
│   └── Template para adicionar novas superfícies
│
├── 12. AI e Agentic Architecture            [Architecture Gate (postura) + Stack Gate (provedor)]
│   ├── Postura de LLM
│   ├── Estratégia de fundamentação (RAG, fine-tuning, tool use)
│   ├── Modelo de agentes (single, multiagent, Master Agent)
│   ├── Postura de provedor
│   ├── Estratégia de evals
│   ├── Postura de MCP (consumer, server, ambos)
│   ├── Estratégia de contexto e memória
│   └── Modelo de orquestração de agentes
│
├── 13. Organização de Código                [Architecture Gate]
│   ├── Granularidade de repositório (mono, poly, mono por domínio)
│   ├── Tooling de monorepo (Nx, Turbo, pnpm)
│   ├── Estrutura de pastas
│   ├── Política de pacotes compartilhados
│   ├── Política de import e fronteiras
│   ├── Política de versionamento interno
│   └── Política de CI por mudança
│
└── 14. Decisões Transversais entre Superfícies  [Architecture Gate]
    ├── Autenticação unificada
    ├── Versionamento de API multi-superfície
    ├── Estratégia de fragmentação aceita
    ├── Estratégia de reuso de código
    ├── Estratégia de offline e sync
    ├── Estratégia de telemetria por superfície
    └── Estratégia de release coordenado
```

---

# Leitura Estratégica

Cada eixo responde a uma pergunta diferente. Misturar os eixos é a fonte mais comum de discussões arquiteturais que não chegam a lugar nenhum.

| Eixo                                              | Pergunta que responde                                                          |
| ------------------------------------------------- | ------------------------------------------------------------------------------ |
| Monolítico vs Microservices                       | Como o sistema é dividido fisicamente e operado?                              |
| Headless vs Composable vs MACH                    | Como o produto é montado, integrado e substituído por partes?                 |
| DDD, Clean, Hexagonal, Vertical Slice             | Como o código representa o domínio?                                            |
| Event-Driven, CQRS, Workflow, Event Sourcing      | Como o sistema reage, processa ações e mantém histórico?                      |
| Multi-Tenant, Feature Flags, Entitlements         | Como o produto vira SaaS escalável e controlável por plano/cliente/uso?       |
| RBAC, ABAC, RLS, Audit                            | Como controlamos quem pode o quê, e como provamos isso depois?                |
| **Mapa de Superfícies**                           | **Quais superfícies de cliente o produto tem e como elas se coordenam?**      |
| **Postura AI/Agentic**                            | **Se há IA, qual o papel dela e como o sistema é estruturado em torno disso?** |
| **Organização de Código**                         | **Como código é dividido em repos e pastas, e como times se coordenam ao redor disso?** |
| **Decisões Transversais**                         | **Como as superfícies são unificadas como um produto coerente?**              |

---

# Combinações Estratégicas Comuns

## SaaS inicial robusto

```md
Monolito Modular
+ DDD leve (apenas onde o domínio justifica)
+ BFF
+ REST ou tRPC
+ Postgres com RLS
+ Multi-Tenant Shared DB
+ Feature Flags
+ Deploy em PaaS (Render, Fly.io, Railway)
+ Observabilidade desde o dia 1

+ Mapa de superfícies: web (primária), mobile como roadmap
+ Monorepo único com pnpm workspaces
+ Sem AI inicialmente (camada 12 não decidida)
+ Decisões transversais ficam simples (uma superfície ativa)
```

## SaaS agentic com média complexidade

```md
Monolito Modular ou Service-Based
+ Schema-Driven Architecture (contratos formais entre agentes)
+ Workflow-Oriented Backend (Temporal ou Inngest)
+ Event-Driven Architecture com Outbox Pattern
+ Postgres + pgvector
+ Queue para jobs assíncronos
+ BFF
+ Observability-Driven (tracing distribuído é obrigatório com agentes)

+ Mapa de superfícies: web + extensão de browser
+ Postura AI: agente único com tool use + RAG
+ Postura de provedor: abstração com adapter (Anthropic primário, OpenAI fallback)
+ Evals automatizados em CI
+ Monorepo com Turborepo
+ Decisões transversais: SSO via OAuth, telemetria unificada via OpenTelemetry
```

## SaaS agentic com domínio sensível e cross-layer sync (caso Bizzidia)

```md
Monolito Modular com Bounded Contexts rígidos
+ Schema-Driven (toda mudança passa por schemas validados)
+ Metadata-Driven (comportamento por tenant/contexto)
+ CQRS no domínio sensível (clínico)
+ Event Sourcing onde audit é não-negociável
+ Master Agent como orchestrator (Saga pattern para ações cross-domain)
+ Outbox Pattern para garantir consistência entre domínio e eventos
+ Idempotência forte em toda ação de agente
+ RLS + ABAC (atributos de contexto clínico vs administrativo)
+ Audit-First (log imutável de toda ação, humana ou de agente)
+ Postgres + pgvector + Event Store dedicado
+ Workflow Orchestration para fluxos longos

+ Mapa de superfícies: web (primária), mobile híbrido (complementar), webhook receivers (integração com EHRs)
+ Postura AI: multiagent hierárquico com Master Agent mediando business/clinical
+ MCP server: capacidades clínicas expostas via MCP para agentes externos autorizados
+ Postura de provedor: abstração com modelo aberto self-hosted para dados ultra-sensíveis (LGPD em saúde) + provedor cloud para tarefas não-sensíveis
+ Evals contínuos em produção com humanos no loop para clínico
+ Schema-driven contracts entre agentes (Master fala via schemas para sub-agentes)
+ Audit-First inclui prompts e outputs de LLM
+ Cost monitoring por tenant (custo de LLM repassado)
+ Monorepo por domínio (apps/web, apps/mobile, services/business, services/clinical, services/master-agent, packages/shared-schemas)
+ Decisões transversais: SSO com claims de papel clínico vs administrativo, versionamento estrito de schemas (clínicos não podem ter breaking change sem migration), correlation ID propagado em toda ação cross-domínio
```

A separação **business/application × clinical** mediada por um Master Agent se beneficia especialmente de:
- **Bounded Contexts** com tradução explícita entre eles (anti-corruption layer).
- **Saga Pattern** para mudanças que tocam ambos os domínios.
- **Event Sourcing no clínico** (audit e time-travel são quase sempre exigências em saúde).
- **Schema-Driven contracts** entre os agentes — o Master Agent fala via schemas, não via chamadas livres.
- Decomposição de superfícies coerente com decomposição de domínio (web admin pode tocar business+clinical com permissões; mobile clínico só toca clinical; webhook receivers expõem eventos de ambos com filtros por consumidor).

## Plataforma enterprise modular

```md
Microservices (apenas com motivo claro por serviço)
+ MACH
+ API-First com versionamento explícito
+ Composable Architecture
+ Event-Driven com Service Mesh
+ Kubernetes
+ Saga + Outbox para consistência distribuída
+ Policy-Based Access Control (OPA ou Cedar)
+ Audit-First
+ Separate DB ou Separate Schema por tenant enterprise

+ Mapa de superfícies: web + mobile nativo + plugin para sistemas enterprise (Salesforce, SAP) + webhook receivers
+ Polyrepo (cada serviço com seu repo)
+ Postura AI: opcional por módulo
+ Decisões transversais: SSO via SAML/OIDC corporativo, versionamento de API estrito com janela longa
```

## Produto com plugins, skills e agentes

```md
Plugin-Based Architecture
+ Schema-Driven (contratos de plugin)
+ Config-Driven Product
+ Metadata-Driven (capacidades por tenant/plano)
+ Event-Driven com sandboxing
+ Workflow Orchestration
+ Observability + Audit Logs por plugin
+ Entitlement System (qual plugin cada tenant pode ativar)

+ Mapa de superfícies: web (primária) + extensão de browser + MCP server (plugins/skills se conectam)
+ Postura AI: agentes que consomem plugins via tool use
+ Decisões transversais: contratos de plugin como API pública versionada
```

## Commerce ou marketplace moderno

```md
MACH Architecture
+ Headless Commerce
+ API-First
+ Composable Services (catalog, cart, payment, order, search separados)
+ Event-Driven Integrations
+ Saga para checkout (pagamento + estoque + entrega)
+ Search Engine dedicado
+ Edge para storefront

+ Mapa de superfícies: web + mobile nativo (iOS, Android) + plugin WordPress (storefront alternativo via WooCommerce-like) + webhook receivers (integração com ERPs)
+ Postura AI: opcional (recomendações, busca semântica)
+ Decisões transversais: SSO de cliente final, versionamento estrito de API (parceiros integram via API pública)
```

## Produto multi-superfície com web + extensão + mobile

Combinação relevante para muitos produtos modernos:

```md
Monolito Modular
+ Headless (compulsório por mapa de superfícies)
+ BFF por superfície (web-bff, mobile-bff, extension-bff)
+ tRPC entre web e seu BFF + REST entre mobile/extensão e seus BFFs
+ Postgres + Redis para cache/sessão
+ Multi-Tenant Shared DB com RLS
+ Feature Flags
+ OAuth com PKCE + tokens em armazenamento seguro por superfície
+ Monorepo com Nx (apps/web, apps/mobile, apps/extension, services/api, packages/shared-schemas, packages/shared-domain)
+ Estratégia de offline: web online-only, mobile offline-first com queue de ações, extensão online-only
+ Telemetria unificada via OpenTelemetry com correlation IDs cross-superfície
+ Versionamento de API: path-based (/v1/, /v2/) com janela de 12 meses para mobile
+ Release coordenado: backend primeiro com retrocompatibilidade
+ Sem AI inicialmente (mas postura preparada)
```

---

# Regra prática

Para a maioria dos produtos SaaS modernos, a escolha mais segura **não** é começar com microservices.

A arquitetura mais estratégica costuma ser:

```md
Monolito Modular
+ DDD leve onde justifica
+ BFF
+ Postgres bem modelado + RLS
+ Feature Flags
+ Config-Driven onde compensa
+ Event-Driven apenas onde há benefício real (com Outbox e Idempotência)
+ Observabilidade desde o início
+ Audit-First se houver qualquer dimensão regulada
```

Depois, quando houver **escala real** ou **fronteira organizacional real** (times independentes, ciclos de deploy diferentes, requisitos regulatórios divergentes), separa-se apenas o que tiver motivo claro para virar serviço independente — preferencialmente via **Strangler Fig**, não via reescrita.

A pior escolha arquitetural é a que foi feita para resolver um problema de escala que ainda não existe.

**Regra prática para produto multi-superfície.** Quando o produto tem múltiplas superfícies desde o início, o Headless e o BFF deixam de ser opções e viram quase compulsórios. A escolha então não é "headless sim/não" mas "qual o nível de abstração do BFF" e "qual a estratégia de reuso entre superfícies". A pior escolha arquitetural em produto multi-superfície é tratar cada superfície como projeto independente que casualmente compartilha backend — isso gera a fragmentação de identidade, telemetria e versionamento que a camada 14 (Decisões Transversais) existe para evitar.

**Regra prática para produto agentic.** Quando o produto usa LLM em caminho crítico, evals, idempotência, cost monitoring e audit-first deixam de ser opções e viram compulsórios. Sem evals, qualidade decai sem ninguém perceber. Sem idempotência, retries causam duplicações invisíveis. Sem cost monitoring, custo escapa. Sem audit-first, compliance não tem prova. Esses quatro são o piso, não o teto, para produto agentic em produção.
