# ABSTRACTION/backend-saas/AXES_CATALOG — Eixos de Abstracao Especificos para Backend SaaS

**Tipo:** Documento canonico — catalogo de eixos transversais de abstracao especificos para backend SaaS.
**Consumidor primario:** `abstraction-foresight` quando briefing detecta superficie backend / SaaS / API.
**Companheiro:** `_core/ABSTRACTION/backend-saas/TAXONOMY.md`.
**Heranca canonica:** este catalogo **complementa** `_core/ABSTRACTION/core/AXES_CATALOG.md` (18 eixos genericos). NAO duplica — refina manifestacao backend dos eixos genericos + adiciona eixos especificos.

---

## Filosofia

Backend SaaS e onde **a maioria** dos 18 eixos do core se materializa com painel administrativo completo. Adicionalmente, backend tem eixos proprios que nao fazem sentido em mobile/extension/desktop/CLI:

- **Multi-Region Abstraction** (backend pode ser deployed em multiplas regioes simultaneas; mobile e instalado em UM device por vez).
- **Database Abstraction** (backend escolhe SQL vs NoSQL vs Vector vs Graph; mobile usa SQLite local).
- **Background Execution Abstraction** (backend tem worker queues continuos; mobile tem WorkManager/BGTask com limitacoes).
- **Inter-Service Communication Abstraction** (backend tem service mesh, broker, gRPC; mobile chama APIs publicas e nada mais).

---

## Refinamentos dos 18 eixos genericos sob lente backend SaaS

### Refinamento do Eixo 1 — Provider Abstraction em backend

**Manifestacao backend:** providers sao **vendors externos administraveis em runtime via Provider Registry**. Trocar provider = mudar config + invalidar cache do Resolver, sem deploy.

**Vocabulario tipico:**
- Stripe vs Adyen vs MercadoPago (payments).
- Twilio vs MessageBird vs Plivo (SMS).
- OpenAI vs Anthropic vs Google (LLM).

**Heuristicas backend especificas:** "nao abstrair antes do segundo provider real" (core), "Resolver decide; Flag liga/desliga" (core), "Observability per-provider obrigatoria" (core).

### Refinamento do Eixo 2 — Environment Abstraction em backend

**Manifestacao backend:** dev / staging / canary / prod tipicamente como clusters separados em Kubernetes OR conta separada em cloud (AWS account per env). Ambientes efemeros per-PR (Vercel Preview, Render Preview, Cloud Run Preview).

**Diferenca em relacao a outras plataformas:** backend tem **operadores humanos** que conectam diretamente em cada env (kubectl, ssh, console). Em mobile, "ambiente" e config interna do build (debug/release).

### Refinamento do Eixo 3 — Tenant Abstraction em backend

**Manifestacao backend:** Tenant Context viaja em **toda** requisicao. Database isolation pode ser silo (DB per tenant), pool (schema per tenant), OR bridge (linha per tenant em tabelas shared com `tenant_id` em quase todas).

**Padroes tipicos:**
- AsyncLocal / ContextVar para Tenant Context.
- Row-Level Security (RLS) em Postgres com policy `tenant_id = current_setting('app.tenant_id')`.
- Middleware HTTP que extrai tenant_id de subdomain / JWT / header e injeta no contexto.

### Refinamento do Eixo 4 — Feature Abstraction em backend

**Manifestacao backend:** Feature Flags ligadas via servico SaaS (LaunchDarkly, Statsig, Unleash, Posthog) OU sistema interno (`feature_flags` table + Redis cache + SDK customizado).

**Targeting tipico:**
- Per tenant ID.
- Per user ID.
- Per cohort (e.g., "tenants criados apos 2026-01").
- Per percentual de rollout (canary).
- Per A/B variant.

### Refinamento do Eixo 5 — Workflow Abstraction em backend

**Manifestacao backend:** workflow durable engine (Temporal, AWS Step Functions, Inngest, Camunda) — workflow declarado como codigo OR DAG visual, executado por engine que persiste state.

**Anti-padrao backend:** workflow distribuido manualmente via filas + chained events sem state explicito ("manual saga"). Vira pesadelo de debug.

### Refinamento do Eixo 6 — Policy Abstraction em backend

**Manifestacao backend:** Policy Engine externo (OPA, Cedar, Casbin) chamado em request handlers. Policies versionadas em git OR editaveis em UI admin (Vault dynamic policies, custom admin).

**Casos tipicos:**
- AuthZ (RBAC, ReBAC, ABAC).
- Compliance rules (data residency, retention, who can export).
- Business rules (max transaction value per role, approval workflows).

### Refinamento do Eixo 7 — Role / Permission Abstraction em backend

**Manifestacao backend:** Role-based access control implementado em IAM proprio OR em Auth provider (Auth0 Roles, WorkOS, Clerk). Permissions granulares em Policy Engine.

### Refinamento do Eixo 10 — Resource Abstraction em backend

**Manifestacao backend:** Kubernetes pods / ECS tasks / Cloud Run instances / Lambda functions. Limites declarados em manifest. Autoscaling baseado em CPU / memory / request rate / queue depth.

### Refinamento do Eixo 11 — Pricing Abstraction em backend

**Manifestacao backend:** **Critica** — backend e onde billing acontece. Pricing model materializado em Billing Engine (Stripe Billing, Lago, Orb, custom).

**Modelos tipicos:**
- Flat per tier.
- Per seat (CTAs per active user).
- Usage-based (per API call, per LLM token, per SMS).
- Hybrid (base + usage overage).

### Refinamento do Eixo 12 — Identity Abstraction em backend

**Manifestacao backend:** Identity provider externo OR proprio. Tokens (JWT, opaque) viajam em headers. Session storage em Redis/database.

### Refinamento do Eixo 13 — Schema / Data Abstraction em backend

**Manifestacao backend:** ORM (Prisma, SQLAlchemy, Django ORM, ActiveRecord, Entity Framework) abstrai SQL. Migrations versionadas (Alembic, Prisma Migrate, Flyway). Read replicas para queries pesadas.

### Refinamento do Eixo 14 — Execution Abstraction em backend

**Manifestacao backend:** **Riqueza maxima** — sync request handlers, async via queues, batch jobs, stream processing (Kafka), serverless, long-running workers, scheduled (cron). Decisao de qual modo varia per capability.

### Refinamento do Eixo 17 — Event Abstraction em backend

**Manifestacao backend:** Event broker compartilhado (Kafka, RabbitMQ, Redis Streams, SNS/SQS). Domain events publicados via Outbox. Subscribers idempotentes.

### Refinamento do Eixo 18 — State Abstraction em backend

**Manifestacao backend:** State persistido em DB. State machines explicitas via engine (XState, Temporal). Materialized views para read.

---

## Eixos novos especificos de backend SaaS

### Eixo backend-1 — Multi-Region Abstraction — "em quantas regioes geograficas executa"

**Pergunta que responde:** "como o sistema lida com presenca geografica multipla — single-region, active-passive em multiplas, active-active, edge?".

Backend pode estar deployed em 1 regiao apenas (single, com risco regional), em multiplas regioes ativo-passivo (failover), em ativo-ativo (load distribuido + sync de dados), OR em edge (CDN + edge functions + regional databases).

**Decisao impacta:**
- Latency percebida por usuario por geografia.
- Disponibilidade durante incident regional.
- Custo (multi-region multiplica infraestrutura).
- Compliance (data residency exige isolamento regional).

**Padroes tipicos:** Aurora Global, DynamoDB Global Tables, Spanner, CockroachDB, multi-region Redis Enterprise.

### Eixo backend-2 — Database Abstraction — "qual paradigma de persistencia"

**Pergunta que responde:** "que tipo de banco para qual tipo de dado — relational, document, key-value, columnar, vector, graph, time-series?".

Backend tipicamente combina **multiplos** databases conforme caracteristica do dado. Decisao de polyglot persistence vs all-in-one.

**Padroes tipicos:**
- Postgres / MySQL para dados transacionais.
- Redis / Memcached para cache.
- ElasticSearch / Algolia / Typesense / Meilisearch para busca.
- Pinecone / Weaviate / pgvector para embeddings.
- Snowflake / BigQuery / Clickhouse para analytics.
- DynamoDB / Cassandra para escala horizontal.

### Eixo backend-3 — Background Execution Abstraction — "como processar fora do request"

**Pergunta que responde:** "como executar trabalho assincrono — broker compartilhado, queue dedicada, scheduled job, stream processor, durable workflow?".

Backend tem **arsenal completo** de execucao async. Decisao varia per capability.

**Padroes tipicos:**
- Celery + Redis / SQS + workers (Python).
- Sidekiq + Redis (Ruby).
- BullMQ + Redis (Node).
- Temporal / Inngest / Trigger.dev para workflows durable.
- Kafka Streams / Flink para stream processing.
- Cron / EventBridge / Cloud Scheduler para scheduled.

### Eixo backend-4 — Inter-Service Communication Abstraction — "como services se comunicam"

**Pergunta que responde:** "comunicacao inter-service sync (HTTP, gRPC) OR async (events, queues) OR mesh (sidecar com policies)?".

**Padroes tipicos:**
- HTTP/REST com OpenAPI contracts.
- gRPC com Protobuf para low-latency inter-service.
- Service Mesh (Istio, Linkerd) para policy uniform sem mudar codigo.
- Async via broker compartilhado (Kafka, RabbitMQ).
- BFF (Backend For Frontend) per superficie de cliente.

### Eixo backend-5 — API Surface Abstraction — "que tipo de API expor"

**Pergunta que responde:** "API publica e REST? GraphQL? gRPC? tRPC? Webhook? Multiplas simultaneas per tipo de consumidor?".

**Padroes tipicos:**
- REST publico + gRPC interno + tRPC para fullstack TypeScript.
- GraphQL como BFF unificador.
- Webhooks de saida (produto produz webhook que terceiros consomem).
- SDKs gerados a partir de contract (OpenAPI -> client em N linguagens).

### Eixo backend-6 — Compute Model Abstraction — "que primitiva de execucao"

**Pergunta que responde:** "containers em Kubernetes? Serverless functions? PaaS gerenciado (Render, Fly.io, Vercel)? VMs? Hybrid?".

**Padroes tipicos:**
- Kubernetes para escala / orquestracao complexa.
- Serverless (Lambda, Cloud Run, Cloudflare Workers) para spiky workloads.
- PaaS para startup early-stage (Render, Fly.io, Railway).
- Mistura: API leve em serverless + workers pesados em containers.

---

## Visao geral — composicao multi-superficie

Quando produto **alem do backend** tem mobile / extension / desktop / CLI, eixos backend se conectam com eixos das outras superficies:

- **Provider Abstraction backend** ↔ **Remote Config mobile** (mobile precisa saber qual provider o backend escolheu para um tenant).
- **Tenant Abstraction backend** ↔ **Tenant Selection mobile / Authentication extension** (clients precisam declarar tenant em cada request).
- **Feature Flag backend** ↔ **Feature Flag mobile / extension** (Mesma flag tem que ligar nas duas pontas; LaunchDarkly Mobile SDK + Backend SDK).
- **Pricing Abstraction backend** ↔ **In-App Purchase mobile** (Apple/Google IAP exigem que pricing model seja COMPATIVEL com tiers que backend reconhece).
- **Audit Logs backend** ↔ **Analytics mobile / extension** (audit em backend para acoes que mutam state; analytics em clients para eventos de UX. Nao misturar.).

---

## Contrato de uso pelo `abstraction-foresight`

Quando briefing detecta superficie backend / SaaS / API:

1. `abstraction-foresight` carrega `_core/ABSTRACTION/core/AXES_CATALOG.md` (18 eixos genericos).
2. Carrega tambem este documento (`backend-saas/AXES_CATALOG.md`).
3. Para cada eixo do core, considera o **refinamento backend** acima.
4. Adicionalmente, considera os **6 eixos especificos** desta plataforma (Multi-Region, Database, Background Execution, Inter-Service Communication, API Surface, Compute Model).
5. Saida do gate marca cada decisao com `affected_platforms` incluindo `backend-saas`.

---

## Cross-platform consistency

Para produtos multi-superficie, cada eixo backend tem regra de consistencia:

| Eixo backend | Regra com outras superficies |
|--------------|-------------------------------|
| Provider Abstraction | Mobile/extension precisam sincronizar escolha de provider (Remote Config) — sem sync, cliente chama API com provider antigo. |
| Tenant Abstraction | Cliente precisa declarar tenant em login + propagar em headers — sem isso, requests ambiguas. |
| Feature Flag | Mesma flag em backend + cliente. Sem sync, feature aparece em cliente mas API rejeita. |
| Pricing Abstraction | Apple/Google IAP exigem pricing compativel — backend nao pode ter tier que IAP nao reconhece. |
| Schema / Data | Cliente local (SQLite mobile, IndexedDB extension) deve refletir schema backend OR ter migration policy. |
| Event | Cliente precisa subscribe a eventos relevantes (WebSocket, SSE, Push Notification) — sem isso, UI fica stale. |
| State | State machine backend pode estar em estado X; cliente precisa saber. Sync via API ou push. |

---

## Referencias cruzadas

- **Core:** `_core/ABSTRACTION/core/AXES_CATALOG.md`
- **Taxonomy backend-saas:** `_core/ABSTRACTION/backend-saas/TAXONOMY.md`
- **Outras plataformas:** `_core/ABSTRACTION/{mobile|browser-extension|desktop-native|cli-tool|embedded-iot}/`
- **Protocolo do gate:** `_core/ABSTRACTION_FORESIGHT_PROTOCOL.md`
- **Indice:** `_core/ABSTRACTION/README.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial materializada em v1.12.0. Carrega refinamento de 14 dos 18 eixos genericos sob lente backend + 6 eixos novos especificos (Multi-Region, Database, Background Execution, Inter-Service Communication, API Surface, Compute Model) + regras de cross-platform consistency com mobile/extension/desktop/CLI. |
