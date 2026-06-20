# ABSTRACTION/backend-saas/TAXONOMY — Refinamentos de Abstracao para Backend SaaS

**Tipo:** Documento canonico — taxonomia de abstracao especifica para backend SaaS (web APIs, microservicos, workers, serverless).
**Consumidor primario:** `abstraction-foresight` quando briefing detecta superficie backend / SaaS / API.
**Companheiro:** `_core/ABSTRACTION/backend-saas/AXES_CATALOG.md`.
**Heranca canonica:** este documento **complementa** `_core/ABSTRACTION/core/TAXONOMY.md`. Camadas, padroes e heuristicas universais ja estao no core — este arquivo **refina** sob lente backend SaaS e **adiciona** o que e especifico desta superficie.

---

## Filosofia

Backend SaaS e o **arquetipo dominante** de produto de software hoje. Caracteristicas estruturais:

- **Sempre-on em servidor.** Diferente de mobile (sleep), extension (browser closed), desktop (background limitado), CLI (one-shot): backend roda continuamente. Lifecycle e "processo gerenciado por orquestrador" (Kubernetes, ECS, Cloud Run), nao "lifecycle de UI".
- **Multi-tenant por design.** Mesmo deployment serve N clientes com isolamento via Tenant Context que viaja em toda requisicao.
- **Painel administrativo expoe abstracao em runtime.** Provider Registry, Provider Resolver, Feature Flags, Policies sao **editaveis por humanos** sem deploy. Diferente de mobile (config envelopada no APK) ou extension (manifest assinado no build).
- **Observability como cidadao primeiro.** Metricas, traces, logs por provider, por tenant, por capability. Backend ve tudo; outras superficies veem fragmentos.
- **Custo de execucao continuo.** CPU/memoria 24/7, providers pagos por uso, banda — economia direta de cada decisao de abstracao.

---

## Camadas refinadas (sob lente backend SaaS)

### Provider (Strategy) — backend SaaS

Em backend, **Provider** tipicamente significa **vendor externo administravel via painel**:
- **Payment providers:** Stripe, Adyen, MercadoPago, Braintree.
- **Email providers:** SendGrid, Postmark, Mailgun, SES.
- **SMS providers:** Twilio, MessageBird, Plivo.
- **LLM providers:** OpenAI, Anthropic, Google, Mistral, AWS Bedrock.
- **Search providers:** Algolia, Elasticsearch, Typesense, Meilisearch.
- **Auth providers:** Auth0, Clerk, WorkOS, Keycloak.
- **Storage providers:** S3, R2, GCS, Backblaze B2.
- **Queue providers:** SQS, RabbitMQ, Redis Streams, Kafka.

Vocabulario backend tipico: "swap provider sem deploy", "shadow traffic", "A/B test entre providers", "cohort migration".

### Adapter — backend SaaS

Adapter backend tipicamente vive em modulo dedicado (`adapters/stripe.py`, `adapters/sendgrid.py`) com:
- Funcao de mapping bidirecional Domain ↔ Vendor.
- Tratamento de erros vendor-especificos transformados em erros de dominio.
- Retry / backoff / circuit breaker via Middleware do framework.

### Driver / SDK / HTTP Client — backend SaaS

Camada presente quase sempre — vendor expoe SDK oficial (Stripe SDK, Twilio SDK, AWS SDK) que o Adapter consome. Excecao: vendors menores onde nao ha SDK, Adapter chama HTTP direto.

### External System — backend SaaS

Sistemas externos backend tipicos: APIs REST/GraphQL/gRPC de vendor, webhooks recebidos, message brokers compartilhados, bancos gerenciados (RDS, Cloud SQL), services de cache (Redis Cloud), CDNs.

---

## Padroes de composicao adicionais (especificos de backend SaaS)

Alem dos 15 padroes do core, backend SaaS adiciona:

| # | Padrao | Pergunta que responde | Exemplo |
|---|--------|------------------------|---------|
| 16 | **Tenant Context Propagation** | Como tenant_id viaja em toda requisicao? | Middleware HTTP injeta tenant context; ORM query filter aplica automaticamente |
| 17 | **Outbox Pattern** | Como garantir publicacao confiavel de evento apos commit DB? | Tabela `outbox` + worker que le e publica em broker, com idempotency |
| 18 | **Saga (Orchestrated vs Choreographed)** | Como coordenar transacao distribuida cross-service? | Orchestrator central com state machine OU events com compensation per service |
| 19 | **CQRS (Command Query Responsibility Segregation)** | Como escalar lectura vs escrita independentemente? | Write model + Read models projetados por eventos |
| 20 | **API Gateway / BFF** | Como expor APIs com policies de autenticacao, rate limit, transformacao? | Kong, Envoy, AWS API Gateway, custom BFF |
| 21 | **Service Mesh (Sidecar)** | Como aplicar policies de rede / observability / mTLS sem mudar codigo? | Istio, Linkerd, Consul Connect |
| 22 | **Background Worker / Job Queue** | Como processar async fora do request-response? | Celery, Sidekiq, BullMQ, RabbitMQ workers |

---

## Painel administrativo backend SaaS (granularidade total dos 20 componentes)

> Os 20 componentes do `core/TAXONOMY.md#painel-de-abstracao` foram catalogados com **vies backend SaaS** — backend e a superficie onde TODOS os 20 fazem sentido simultaneamente. Aqui detalhamos a granularidade de cada um:

### Componentes operacionais em runtime

- **Capability Catalog:** lista de capabilities expostas pelo backend (payments, email, search, auth, llm). Tipicamente registrado em config central + API admin `/capabilities`.
- **Module Catalog:** modulos / bounded contexts ativos com owners de time. Vive em wiki / arquitetura viva.
- **Provider Registry:** tabela admin `/admin/providers` listando providers disponiveis por capability + status (active, deprecated, beta).
- **Provider Config:** `provider_configs` table per provider/tenant — parametros sem segredos (timeouts, rate limits, retry policy).
- **Provider Resolver:** rule engine que decide qual provider usar dado contexto (tenant, capability, geo, plano, A/B cohort). Tipicamente SQL query OR motor de regras (OPA, Cedar).
- **Policies:** `policies` table com regras declarativas + motor (OPA, Cedar, Casbin, custom). Versionadas em git OU editaveis via UI admin.
- **Feature Flags:** integracao com LaunchDarkly, Statsig, Unleash, Flipt, Posthog, OR sistema interno. Per tenant, per user, per cohort.
- **Routing Rules:** load balancer config + service mesh routing rules + canary deployment rules.
- **Orchestrations:** Temporal, AWS Step Functions, Camunda, Inngest — workflow engine com state durable.
- **Observability:** Datadog, Honeycomb, Grafana + Tempo + Loki, NewRelic, Sentry. **Per-provider segmentation obrigatoria**.

### Componentes de resiliencia

- **Fallbacks:** declarados em config — quando primario falha, qual secundario. Idempotencia obrigatoria (heuristica do core).
- **Circuit Breakers:** Hystrix-style ou library moderna (resilience4j, gobreaker). Threshold + reset window.
- **Cost Controls:** dashboard de gasto por provider + alertas + hard caps. Critico para providers LLM/SMS/geocoding.
- **Quotas & Rate Limits:** token bucket / leaky bucket per tenant / per user / per endpoint. Tipicamente em API Gateway.
- **Health Checks:** liveness + readiness probes do Kubernetes + synthetic checks (Pingdom, Better Uptime) + Health endpoint per provider.

### Componentes de governanca

- **Audit Logs:** tabela `audit_log` imutavel append-only com correlation IDs + signed (HMAC) em produtos regulados.
- **Secrets:** AWS Secrets Manager, HashiCorp Vault, Doppler. Rotacao agendada. NUNCA em git ou em Provider Config.
- **Versioning:** versao explicita de Port (PaymentGateway v1 / v2), versao de Adapter (StripeAdapter@3.4.1), versao de contrato (OpenAPI 3.x).
- **Sandbox / Test Mode:** test keys de cada provider habilitadas apenas em staging/dev. Resolver escolhe sandbox vs prod conforme env, **nao via if env=='prod'** no dominio.
- **Deprecation & Migration:** janela de transicao formal entre v1 e v2 de Port — dual write/read, cohort migration, sunset headers.

---

## Heuristicas especificas de backend SaaS

Alem das 14 heuristicas do core (todas aplicaveis), backend SaaS reforca:

- **Tenant Context nao e parametro de funcao — e ambiente.** Passar `tenant_id` como argumento explicito em cada funcao do dominio polui assinatura. Tenant Context viaja como **contexto implicito** (AsyncLocal em Node, ContextVar em Python, AsyncLocal/AmbientContext em .NET) injetado por Middleware no request boundary.
- **Outbox antes de publicacao direta.** Publicar evento direto apos commit DB pode falhar entre commit e publish, gerando inconsistencia. Outbox table garante "publish nunca antes do commit, publish eventualmente apos commit".
- **Saga Orchestrada para fluxos cross-service complexos.** Choreographed (events) e elegante mas dificil de debugar quando fluxo cresce. Orquestrada (Temporal, Step Functions) tem state explicito e replay.
- **Idempotency-Key em endpoints de escrita publicos.** Clientes podem retry por timeout / network. Sem idempotency key, retry = cobranca dupla / pedido dupliacado.
- **Read replica para queries pesadas.** Separar write primary de read replicas evita bloqueio em UI quando algum analyst roda query gigante.
- **Worker isolation por tenant em multi-tenant.** Tenant grande nao pode consumir 100% dos workers e bloquear tenants pequenos. Pool isolation OR weighted fair queueing.
- **Migration pre-flight em staging com dado prod-like.** Migrations DB testadas em staging com dump anonimizado de prod, NAO apenas com seed. Migrations destrutivas em staging real antes de prod.

---

## Arquetipos de produto backend SaaS

> **Estes sao os 4 arquetipos universais** declarados no `_core/MODELING_PORTAL/lens-*/axis-cross.md` aplicados especificamente ao **plano backend**. Sao os arquetipos canonicos do plugin para backend.

### Arquetipo A — SaaS B2B Early Stage

**Contexto tipico:** produto novo / startup early-stage, time pequeno (1-10 devs), 0-100 clientes pagantes iniciais.

**Combinacao base backend:**
- Single deployment (monolito modular OU 2-3 services).
- Postgres single + Redis.
- Vendors: 1 provider por capability (Stripe + Resend + Auth0).
- Provider Resolver: ainda nao necessario — escolha em config.
- Feature Flags: simples (LaunchDarkly free tier OR boolean em DB).
- Observability: Sentry + uma plataforma agregada (Datadog free, Logflare).
- Sem multi-region.

**Anti-padrao tipico:** abstrair PaymentGateway com 3 adapters quando ainda nao tem segundo provider real (heuristica 1 do core).

### Arquetipo B — Plataforma B2B Mature

**Contexto tipico:** 100+ clientes pagantes, time medio-grande (10-50 devs), 1+ contrato enterprise.

**Combinacao base backend:**
- Microservicos seletivos para core domains; monolito modular para resto.
- Postgres multi-tenant + warehouse separado (Snowflake, BigQuery) + cache (Redis cluster).
- Vendors: 2+ providers por capability critica (Stripe + Adyen ja em uso real OU planejado).
- Provider Resolver: implementado, com Policy engine alimentando.
- Feature Flags: maduros, com targeting per cohort / per tenant.
- Observability: completa (metricas + traces + logs + RUM) com per-provider segmentation.
- Multi-region inicial (active-passive).

### Arquetipo C — Backend Regulado / Mission-Critical

**Contexto tipico:** dominio regulado (saude, financeiro, governo, infra critica).

**Combinacao base backend:**
- Multi-region active-active OR isolamento fisico por jurisdicao.
- Audit Logs imutaveis + assinados.
- Compliance frameworks (SOC 2, HIPAA, PCI-DSS, ISO 27001) materializados em controles tecnicos.
- Change management formal (dual control para deploys em prod, freeze windows).
- Secrets em Vault enterprise com rotacao auditada.
- Provider Resolver com escolha registrada em audit log.
- Versionamento explicito de TODOS os Ports.

### Arquetipo D — Backend AI-Native

**Contexto tipico:** IA core do produto (LLM, agentes, geracao automatizada).

**Combinacao base backend:**
- LLM Provider trocavel desde dia 1 (mesmo com 1 provider real — exposicao 2 caro para arrependimento).
- Cost Controls **first-class** — caps per tenant / per feature, alertas, hard limits.
- AI Runtime Config externalizado: prompts versionados como artefato, model selection por tenant via Resolver, guardrails por capability.
- Observability per-model + per-prompt + per-tenant: latencia, custo, qualidade (eval scores).
- Outbox + idempotency key em todas as chamadas LLM (retry duplicado caro).
- Sandbox: ambiente com modelos cheap (gpt-4o-mini) para dev/staging.

---

## Gatilhos de deteccao (briefing -> consultar backend-saas)

### Modalidade explicita

- Termos: "backend", "API", "REST", "GraphQL", "microservicos", "monolito", "SaaS", "multi-tenant", "Kubernetes", "containers", "serverless", "Lambda", "Cloud Run", "ECS", "webhook", "rate limit".

### Modalidade implicita

- Briefing menciona "dashboard administrativo", "painel para humanos editarem config", "ligar/desligar feature sem deploy" -> Painel completo.
- Briefing menciona "API para terceiros consumirem" -> API Gateway + Versioning + Sandbox.
- Briefing menciona "processar em background", "agendar", "executar depois" -> Background Worker / Job Queue.
- Briefing menciona "trocar fornecedor", "fallback", "vendor lock-in" -> Provider abstraction completa.
- Briefing menciona "isolamento por cliente", "cada empresa ve so dela", "compliance multi-tenant" -> Tenant Abstraction + Data Partitioning.

---

## Anti-padroes especificos backend SaaS

- **Dual-write sem outbox.** `db.commit(); broker.publish(event)` — dois passos nao-atomicos. Crash entre eles = state inconsistente.
- **Tenant Context como parametro explicito em todas as funcoes.** Polui assinatura. Usar AmbientContext.
- **Provider hardcoded no dominio.** `if vendor == "stripe": ...` espalhado nas regras de negocio = Adapter inexistente, ACL inexistente.
- **Feature Flag com logica embutida.** Flag deveria ser ON/OFF + targeting; quando vira `if flag.payment_v2 and tenant.country == "BR" and ...`, esta substituindo Resolver.
- **Sandbox via `if env=='prod':`.** Heuristica 12 do core.
- **Worker pool unico shared entre tenants.** Tenant grande consome 100% dos workers.
- **Observability agregada sem per-provider/per-tenant breakdown.** Heuristica 7 do core.
- **Migration destrutiva sem dual-write/dual-read.** Drop column antes de migrate clients = downtime garantido.

---

## Conexao com core e com outras plataformas

### Heranca do core (integralmente respeitada)

- 11 camadas (Domain → External System).
- 15 padroes de composicao.
- 20 componentes do painel (sao **a manifestacao backend-saas** dos eixos do AXES_CATALOG).
- 14 heuristicas universais.

### Refinamentos sobre o core

- Adiciona 7 padroes especificos (Outbox, Saga, CQRS, BFF, Service Mesh, Background Worker, Tenant Context Propagation).
- Adiciona 7 heuristicas especificas backend.
- Adiciona vocabulario especifico backend nas 11 camadas (Provider = vendor externo administravel, Driver = SDK).
- Detalha granularidade total dos 20 componentes do painel (backend e a unica superficie onde TODOS fazem sentido simultaneamente).

### Cross-platform consistency

**Quando produto multi-superficie (backend + mobile):**
- Feature Flag em backend exige Remote Config equivalente em mobile (LaunchDarkly Mobile SDK, Firebase Remote Config). Sem sync, drift de feature.
- Tenant Context em backend exige Tenant Selection em mobile (login flow declara tenant, viaja no header de cada request).
- Audit Logs em backend NAO devem expor nada de mobile UI events — esses ficam em Analytics, nao Audit Log.

**Quando produto multi-superficie (backend + extension):**
- Authentication em backend exige Cross-Origin Cookie OR Token-based auth em extension. Sem isso, content script nao consegue chamar API.
- Webhook recebido em backend pode ser disparado por background page da extension via fetch — escopo de permissions importante.

**Quando produto multi-superficie (backend + CLI):**
- Backend autentica via OAuth web flow OR Personal Access Token. CLI usa device authorization flow OR PAT salvo em `~/.config/{app}/credentials`.
- CLI consome MESMA API publica (versionada) que UI web — sem API "CLI-only" escondida.

---

## Limites

O que NAO pertence ao plano backend SaaS:

- UI / UX de cliente — pertence a `client_surfaces` correspondente.
- Decisao sobre **se** abstrair (decisao de produto) — pertence ao Abstraction Foresight Gate.
- Modelagem de **como** abstrair em runtime (orquestracao, scheduling, lifecycle de service) — pertence a `lens-13-orchestration`, `lens-23-platform`.

---

## Referencias cruzadas

- **Core:** `_core/ABSTRACTION/core/TAXONOMY.md` (camadas + padroes + heuristicas universais)
- **Axes backend-saas:** `_core/ABSTRACTION/backend-saas/AXES_CATALOG.md`
- **Outras plataformas:** `_core/ABSTRACTION/{mobile|browser-extension|desktop-native|cli-tool|embedded-iot}/`
- **Protocolo do gate:** `_core/ABSTRACTION_FORESIGHT_PROTOCOL.md`
- **Indice:** `_core/ABSTRACTION/README.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial materializada em v1.12.0. Carrega refinamento backend SaaS sobre core/ — 4 arquetipos backend (A=Early, B=Mature, C=Regulado, D=AI-Native), 7 padroes especificos, 7 heuristicas especificas, granularidade total dos 20 componentes do painel, 8 anti-padroes especificos, regras de cross-platform consistency com mobile/extension/CLI. |
