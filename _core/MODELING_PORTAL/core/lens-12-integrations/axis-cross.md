---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 12
lens_slug: "integrations"
lens_name: "Modelagem de Integracoes"
wave: 4
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 12: Modelagem de Integracoes

**Companheiro:** `_core/MODELING_PORTAL/core/lens-12-integrations/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 12). Arquetipos representam combinacoes coerentes. Decisoes sobre **Contract-first + Estilo API + Estilo integracao + Auth + Versionamento + Sandbox parity + BFF + Resilience + Webhook strategy + AI integration** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Disciplina contract-first** | nao / parcial / sistemico / parcial em integracoes publicas |
| **Estilo predominante de API** | REST / GraphQL / gRPC / tRPC / multiplos / multiplos por consumidor |
| **Estilo de integracao externa** | sincrono / webhooks / polling / streaming / event-driven / mistura / event-driven via broker / mistura por parceiro |
| **Modelo de versionamento** | path / header / content negotiation / sem / sem versionamento |
| **Politica de deprecation** | sem janela / 30 dias / 90+ Sunset / negociado por contrato / 90+ dias com Sunset headers |
| **Sandbox parity** | sem / simples / + erros / + latencia + rate limits / sem sandbox / com paridade de erros |
| **Postura BFF** | sem / unico / por superficie / sem BFF / unico compartilhado |
| **Resilience patterns** | sem / retries+backoff / + CB / + bulkheads + fallbacks / sem disciplina / + circuit breakers |
| **Webhook signature verification** | none / HMAC / Stripe-style / custom / HMAC-SHA256 / Stripe-style timestamp + signature / Standard Webhooks spec |
| **Webhook producer split** | apenas receive / + produce para terceiros |
| **API Versioning approach** | path / header / content-type / date-based Stripe-style |
| **Idempotency-Key header IETF** | no / opt-in / sistemico / none |
| **Cost tracking per API** | none / per-vendor / + per-endpoint + budget alerts |
| **MCP (Model Context Protocol)** | none / opt-in / sistemico |
| **Provider failover** | none / retry+backoff / + circuit breaker / + multi-vendor failover |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **OAuth flow type (v1.13.0+)** | none / Authorization Code + PKCE (RFC 7636 — default moderno) / Client Credentials (service-to-service) / Device Authorization Flow (RFC 8628) / Refresh Token rotation / Device Auth |
| **Token format (v1.13.0+)** | JWT (RFC 7519) / PASETO (Platform-Agnostic Security Tokens) / opaque + introspection / none |
| **JWT signing/encryption (v1.13.0+)** | JWS only / JWS + JWE / + JWK + JWKS rotation |
| **DPoP (Demonstrating Proof-of-Possession) RFC 9449 (v1.13.0+)** | none / opt-in / sistemico (replay protection) |
| **mTLS adoption (v1.13.0+)** | none / opt-in para B2B / sistemic (X.509 cert-based machine-to-machine) / opt-in |
| **SAML 2.0 adoption (v1.13.0+)** | none / enterprise SSO opt-in / sistemic (legacy enterprise) |
| **OIDC adoption (v1.13.0+)** | none / opt-in / sistemic (identity layer on OAuth 2.0) |
| **API key rotation policy (v1.13.0+)** | none / manual quarterly / automated rotation policies |
| **Webhook receiver infra (v1.13.0+)** | custom / Svix / Hookdeck / Convoy / Inngest (event-first) |
| **Webhook signature verification standard (v1.13.0+)** | none / HMAC-SHA256 / Stripe-style timestamp + signature / Standard Webhooks spec |
| **Webhook producer/receiver split (v1.13.0+)** | apenas receive / + produce para terceiros (superficie de saida — liga lens-31) |
| **Webhook replay protection (v1.13.0+)** | none / signature replay / + timestamp window |
| **Webhook DLQ + replay mechanism (v1.13.0+)** | none / DLQ basica / + automated replay |
| **OpenAPI version (v1.13.0+)** | 2.x Swagger / 3.0 / 3.1 (JSON Schema 2020-12 alignment) |
| **AsyncAPI version (v1.13.0+)** | 2.x / 3.x |
| **GraphQL Federation (v1.13.0+)** | none / Apollo Federation v1 / Open Federation / Hot Chocolate (.NET) / Apollo v1 |
| **gRPC variant (v1.13.0+)** | gRPC original / ConnectRPC (Buf — better web support + Protobuf + JSON) / grpc-web / grpc-gateway (REST bridge) / Twirp (Twitch) / gRPC |
| **tRPC adoption (v1.13.0+)** | none / v10 / v11 |
| **Type-safe RPC stack (v1.13.0+)** | none / tRPC / ts-rest / Encore.dev / Wasp |
| **OpenAPI tooling (v1.13.0+)** | none / Swagger UI / Redoc / Spectral linter / Prism mock / openapi-typescript-codegen / openapi-generator / SwaggerHub |
| **AsyncAPI tooling (v1.13.0+)** | none / AsyncAPI Generator / AsyncAPI Studio / Modelina |
| **API Gateway product (v1.13.0+)** | none / Kong / Apigee (Google) / AWS API Gateway / Azure API Management / NGINX / Tyk / KrakenD / Traefik / HAProxy / Envoy |
| **API Lifecycle Management (v1.13.0+)** | none / Postman Enterprise / SwaggerHub / Apiary / Stoplight / ReadMe / Mintlify |
| **API Mocking (v1.13.0+)** | none / Mockoon / WireMock / MSW (Mock Service Worker) / Mirage JS / Prism (Stoplight) / Postman Mock / JSON Server |
| **API Testing (v1.13.0+)** | Postman / REST Assured (Java) / Karate Framework / Postman Newman CLI / Bruno (open source) / Insomnia / Hurl |
| **Contract Testing (v1.13.0+)** | none / Pact (CDC) / Spring Cloud Contract / Pactflow Bi-Directional / Hoverfly (service virtualization) / mountebank / Pact CDC |
| **Backend-as-a-Service (v1.13.0+)** | none / Hasura / Supabase / Firebase (Google) / PocketBase / AppWrite / Nhost |
| **iPaaS adoption (v1.13.0+)** | none / Workato (enterprise) / Zapier (SMB) / Make.com / n8n (open source) / Pipedream / Tray.io / MuleSoft (Salesforce) / Boomi (Dell) |
| **EDI/B2B standards (v1.13.0+)** | none / AS2 (RFC 4130) / EDIFACT (UN/ISO) / X12 (ANSI) / SAP IDoc / TRADACOMS (UK) |
| **Streaming protocol (v1.13.0+)** | none / Server-Sent Events (SSE) / WebSocket (RFC 6455) / gRPC streaming / MQTT (IoT) / CoAP / Long polling / WebTransport (modern) / SSE |
| **Real-time backend (v1.13.0+)** | none / Ably / Pusher / PubNub / Soketi (open source Pusher alt) / Centrifugo / Phoenix Channels (Elixir) / Hasura subscriptions |
| **Rate limiting algorithm (v1.13.0+)** | none / Token Bucket / Leaky Bucket / Fixed Window / Sliding Window Log / Sliding Window Counter / Counter |
| **Distributed rate limiting (v1.13.0+)** | none / Redis-based (Lua scripts) / Envoy global rate limit service / Kong rate-limiting plugin / Envoy global / Kong plugin |
| **API Versioning approach detailed (v1.13.0+)** | path versioning (/v1, /v2) / header versioning (Accept-Version) / content negotiation / query parameter / date-based (Stripe-style: 2023-10-16) |
| **Sunset Header RFC 8594 (v1.13.0+)** | none / opt-in / sistemico (standard HTTP API deprecation) |
| **Deprecation Header RFC 9745 draft (v1.13.0+)** | none / opt-in / sistemic |
| **Idempotency-Key header IETF draft (v1.13.0+)** | none / opt-in / sistemico |
| **Cost tracking per integration (v1.13.0+)** | none / per-vendor / per-endpoint / + budget alerts / + ML anomaly detection |
| **Observabilidade de parceiro (v1.13.0+)** | none / error rate per endpoint / + latency p95/p99 / + behavior change detection / + cost accumulated / error rate |
| **AI API integration (v1.13.0+)** | none / OpenAI / Anthropic / Google AI / Cohere / Together AI / Replicate / Hugging Face Inference / OpenAI-compatible vendors / OpenAI/Anthropic/Google / streaming tokens / Function Calling |
| **LiteLLM unified API (v1.13.0+)** | none / opt-in / sistemic para multi-LLM rotation / sistemico para multi-LLM |
| **MCP (Model Context Protocol — Anthropic 2024) (v1.13.0+)** | none / opt-in / sistemic (servers + clients + resources + tools + prompts) |
| **LLM Streaming response (v1.13.0+)** | none / SSE-based / WebSocket-based / gRPC streaming |
| **LLM Function Calling / Tool Use / JSON mode (v1.13.0+)** | none / one provider / multi-provider via LiteLLM |
| **Provider failover strategy (v1.13.0+)** | none / retry + backoff / + circuit breaker / + multi-vendor failover / + Hedged Requests |
| **OWASP API Security Top 10 awareness (v1.13.0+)** | none / opt-in / sistemic compliance |
| **Standards bodies adherence (v1.13.0+)** | ad-hoc / IETF RFCs / + W3C / + OASIS / + OpenAPI Initiative + AsyncAPI Initiative + GraphQL Foundation |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Simple REST CRUD

**Combinacao:**
- Disciplina contract-first: parcial em integracoes publicas
- Estilo API: REST
- Estilo integracao externa: sincrono request/response
- Versionamento: path versioning (/v1)
- Deprecation: 30 dias
- Sandbox parity: simples
- BFF: sem
- Resilience: retries + backoff
- OAuth flow: Authorization Code + PKCE
- Token: JWT
- Webhook: nenhum
- OpenAPI: 3.0
- API Gateway: nao OR NGINX simples
- Contract Testing: nao
- Rate limiting: Token Bucket
- Streaming: nao

**Quando aplica:**
- B2B mainstream com 1-2 integracoes externas
- API publica simples
- MVP/early stage

**Tradeoffs:**
- Simplicidade.
- Limita scale futuro.

---

### Arquetipo B — Multi-API Pragmatic Mainstream

**Combinacao:**
- Disciplina contract-first: sistemico em integration boundaries
- Estilo API: REST + tRPC fullstack
- Estilo integracao externa: sincrono + webhooks + event-driven via broker
- Versionamento: path + Sunset Header
- Deprecation: 90+ com Sunset
- Sandbox parity: + erros + latencia
- BFF: BFF por superficie
- Resilience: retries + CB + bulkheads
- OAuth flow: Authorization Code + PKCE + Refresh Token rotation
- Token: JWT OR PASETO
- mTLS: opt-in para B2B
- Webhook receiver infra: Svix OR Hookdeck
- Webhook signature: HMAC Stripe-style
- OpenAPI: 3.1
- AsyncAPI: 2.x para event-driven
- gRPC variant: gRPC (interno) + REST publico
- tRPC: v11 (TS monorepo)
- API Gateway: Kong OR AWS API Gateway
- API Lifecycle: Postman Enterprise OR SwaggerHub
- API Mocking: Prism OR WireMock
- Contract Testing: Pact CDC
- Rate limiting: Token Bucket + Sliding Window Counter
- Distributed rate limiting: Redis-based
- Streaming protocol: SSE OR WebSocket
- Real-time backend: Pusher OR Soketi
- Cost tracking per API: per-vendor + budget alerts
- Observabilidade de parceiro: error rate + latency p95/p99
- AI API integration: OpenAI + Anthropic
- Provider failover: retry+backoff + CB

**Quando aplica:**
- B2B SaaS mainstream com 3-10 integracoes
- Multi-surface (web + mobile)
- AI-augmented features

**Tradeoffs:**
- Investment proporcional.
- Stack canonico moderno.
- Operational complexity moderada.

---

### Arquetipo C — Enterprise Multi-Vendor Federation

**Combinacao:**
- Disciplina contract-first: sistemico
- Estilo API: REST publico + gRPC interno + GraphQL Federation
- Estilo integracao externa: mistura (sincrono + webhooks + polling + streaming + event-driven)
- Versionamento: header versioning + date-based em alguns + Sunset Header RFC 8594
- Deprecation: negociado por contrato
- Sandbox parity: + latencia + rate limits + paridade total
- BFF: per superficie
- Resilience: retries + CB + bulkheads + fallbacks + Hedged Requests + Retry Budget
- OAuth flow: completo (todos 4 flows)
- Token: PASETO OR JWT + DPoP
- mTLS: sistemico em B2B
- SAML 2.0: para enterprise SSO
- Webhook receiver infra: Svix enterprise
- Webhook producer split: produce + receive
- OpenAPI: 3.1 + Spectral em CI
- AsyncAPI: 3.x
- GraphQL Federation: Apollo v2
- gRPC variant: ConnectRPC
- API Gateway: Kong Enterprise OR Apigee
- API Lifecycle: SwaggerHub Enterprise
- Contract Testing: Pactflow Bi-Directional sistemica
- Backend-as-a-Service: nao (custom backend)
- iPaaS: Workato OR MuleSoft
- EDI/B2B: AS2 + EDIFACT + X12 + SAP IDoc per partner
- Streaming protocol: multiple (SSE + WebSocket + gRPC streaming)
- Rate limiting: Sliding Window Log
- Distributed rate limiting: Envoy global
- API Versioning: hybrid (date-based + Sunset)
- Cost tracking per API: per-endpoint + budget alerts + ML anomaly detection
- Observabilidade de parceiro: + behavior change detection
- AI API integration: completa (OpenAI + Anthropic + Google + LiteLLM)
- MCP: sistemico
- Provider failover: multi-vendor failover

**Quando aplica:**
- Enterprise SaaS large-scale
- Multi-team multi-domain
- Multi-vendor integration (10+ vendors)
- Compliance heavy + audit mandatory
- B2B com EDI legacy

**Tradeoffs:**
- Capability maxima.
- Operational complexity alta.
- Onboarding longo.

---

### Arquetipo D — Real-Time Streaming Heavy

**Combinacao:**
- Estilo API: REST + WebSocket + gRPC streaming
- Estilo integracao externa: streaming + sincrono
- Streaming protocol: SSE + WebSocket + gRPC streaming + MQTT (IoT)
- Real-time backend: Ably OR PubNub
- BFF: gRPC BFF per surface
- Resilience: completo (CB + Bulkhead + Hedged Requests)
- Rate limiting: Token Bucket + per-connection limits
- AI API integration: streaming tokens (OpenAI SSE)
- Observabilidade de parceiro: + latency p95/p99 + jitter
- Contract Testing: Pact + async patterns

**Quando aplica:**
- Real-time products (chat, gaming, financial trading)
- IoT platforms
- AI-Native com streaming token responses
- Multi-user collaborative

**Tradeoffs:**
- Real-time UX.
- Operational complexity (WebSocket scaling).
- Cost per concurrent connection.

---

### Arquetipo E — AI-Native LLM Integration

**Combinacao:**
- Estilo API: REST + tRPC + streaming
- AI API integration: completa (OpenAI + Anthropic + Google + open source)
- LiteLLM unified API: sistemico para multi-LLM rotation
- MCP (Model Context Protocol): sistemico para tool integration
- Function Calling / Tool Use / JSON mode: sistemico
- Streaming protocol: SSE para token streaming
- Resilience: CB sistemico (LLM provider unreliable) + Hedged Requests
- Rate limiting: Token Bucket per provider
- Cost tracking per API: per-endpoint + per-token + budget alerts
- Provider failover: multi-vendor failover (OpenAI → Anthropic → fallback)
- Observabilidade de parceiro: latency + cost + quality (eval suites)
- Webhook receiver: para LLM async jobs (OpenAI Batch API)
- Backend-as-a-Service: nao (custom)
- Contract Testing: schema validation em LLM outputs

**Quando aplica:**
- AI-Native products
- Multi-LLM strategy
- Agent platforms

**Tradeoffs:**
- Flexibility maxima.
- Cost runaway risk (mitigated via tracking + budgets).
- LLM provider lock-in evitado via MCP + LiteLLM.

---

### Arquetipo F — B2B EDI Compliance

**Combinacao:**
- Estilo API: REST + EDI
- EDI/B2B standards: AS2 + EDIFACT + X12 + SAP IDoc per partner
- iPaaS adoption: MuleSoft OR Boomi
- Versionamento: negociado por contrato per partner
- Deprecation: negociado por contrato
- Sandbox parity: completa (testing partner-by-partner)
- OAuth flow: Client Credentials + mTLS
- mTLS: sistemico
- Contract Testing: contract per partner
- Observabilidade de parceiro: + audit trail compliance

**Quando aplica:**
- Supply chain / logistica
- Financial services com legacy banks
- Healthcare EDI (HL7, FHIR + X12)
- Government integrations

**Tradeoffs:**
- Compliance + audit garantidos.
- Operational complexity per partner alta.
- iPaaS overhead.

---

### Arquetipo G — Webhook-First Platform

**Combinacao:**
- Estilo API: REST + Webhooks
- Estilo integracao externa: webhooks (produce + receive sistematico)
- Webhook producer split: produce + receive (canonical)
- Webhook receiver infra: Svix
- Webhook signature: HMAC Stripe-style
- Webhook reliability: DLQ + automated replay
- API Lifecycle: ReadMe OR Mintlify (developer docs heavy)
- Contract Testing: Pact CDC
- iPaaS adoption: opt-in (Zapier integration listing)
- Real-time backend: nao (event-driven via webhooks)

**Quando aplica:**
- Platform products que servem developers/integrators
- Stripe-like, SendGrid-like, Twilio-like
- Marketplace products
- Developer-first

**Tradeoffs:**
- Webhook ergonomics first.
- Webhook infrastructure mandatory.
- Developer experience investment alto.

---

## Anti-padroes cruzados

### Contract-First mismatch

- **Code-first em integration boundary critico.** Vaza implementation.
- **OpenAPI gerado retroativamente.** Schema drift.
- **Sem Spectral linter.** Inconsistent.
- **Manual API clients.** Use generated.

### Authentication mismatch

- **JWT sessao longa sem refresh rotation.** Token expiration.
- **API key sem rotation.** Security risk.
- **Webhook receiver sem signature verification.** Forgery.
- **OAuth Implicit Flow (deprecated).** Security.
- **SAML 2.0 em new projects.** OIDC preferred.

### Webhook mismatch

- **Custom webhook infra em scale.** Use Svix/Hookdeck.
- **Sem replay protection.** Replay attacks.
- **Sem idempotency.** Duplicate processing.
- **Webhook producer sem documentation.** Bad developer experience.

### Versionamento mismatch

- **Sem versionamento.** Sempre breaking.
- **Breaking change sem deprecation.** Consumers quebram.
- **Sunset Header ausente.** Silent.
- **Deprecation < 30 dias enterprise.** Insufficient.

### Resilience mismatch

- **Retry sem backoff.** Thundering herd.
- **Sem CB em external deps.** Cascade failure.
- **Timeout muito alto.** Resource exhaustion.
- **Hedged Requests sem deduplication.** Cost explosion.

### Rate Limiting mismatch

- **Sem rate limiting em public APIs.** Abuse risk.
- **Rate limiting in-memory em multi-instance.** Inconsistent.
- **Fixed window sem boundary burst awareness.**

### Sandbox mismatch

- **Sandbox sem parity.** Production surprises.
- **Tests contra sandbox sem contract tests against spec.** Drift invisible.

### Cost mismatch

- **Sem cost tracking per call.** Budget surprises.
- **Sem budget alerts.** Cost runaway.
- **Sem provider failover em AI APIs caros.**

### iPaaS mismatch

- **iPaaS para 1-2 integrations.** Overkill.
- **iPaaS sem governance.** Workflow sprawl.

### AI integration mismatch

- **Single LLM provider sem failover.** Outage = product down.
- **LLM API sem MCP em multi-tool scenario.** Lock-in.
- **Streaming tokens sem back-pressure.** Memory.
- **Cost tracking ausente em LLM calls.** Runaway.

---

## Heuristicas de calibracao

### Contract-First

- **Sistemico em integration boundaries.**
- **OpenAPI 3.1 default.**
- **Spectral em CI.**
- **CDC em integration critico.**

### Authentication

- **OAuth 2.0 + PKCE default.**
- **OIDC para identity.**
- **mTLS em B2B.**
- **API key rotation automated.**

### Webhooks

- **Svix/Hookdeck em production.**
- **HMAC mandatory.**
- **Idempotency + DLQ + replay.**

### Resilience

- **CB + Retry+Backoff+Jitter + Timeout + Bulkhead canonical.**
- **Retry Budget para thundering herd.**

### Versionamento

- **Sunset Header RFC 8594.**
- **Deprecation >= 90 dias enterprise.**
- **Date-based versioning (Stripe) em APIs com mudanca frequente.**

### Sandbox

- **Parity explicito.**
- **Contract tests against partner spec.**

### Cost

- **Tracking per call + budget alerts.**

### Modern

- **tRPC em TS monorepos.**
- **ConnectRPC > gRPC para web.**
- **GraphQL Federation em multi-team.**
- **MCP emergente para LLM tools.**

---

## Regras de combinacao invalida (R1-R20)

### R1 — Code-first em integration boundary critico
- **Padrao:** `integration_critical == true AND disciplina_contract_first == "code_first"`
- **Acao:** AVISAR. Schema drift inevitavel.

### R2 — Webhook receiver sem signature verification
- **Padrao:** `webhook_receiver == true AND signature_verification == "none"`
- **Acao:** PAUSAR. Forgery risk.

### R3 — JWT sem refresh rotation em sessao longa
- **Padrao:** `token_format == "jwt" AND session_duration == "long" AND refresh_rotation == false`
- **Acao:** AVISAR. Token expiration issues.

### R4 — API key sem rotation policy
- **Padrao:** `auth_method == "api_key" AND rotation_policy == "none"`
- **Acao:** AVISAR. Security risk.

### R5 — Breaking change sem deprecation
- **Padrao:** `schema_change == "breaking" AND deprecation_period == "none"`
- **Acao:** PAUSAR. Consumers quebram.

### R6 — Sem rate limiting em public API
- **Padrao:** `api_visibility == "public" AND rate_limiting == "none"`
- **Acao:** PAUSAR. Abuse risk.

### R7 — Sandbox sem parity em integration critica
- **Padrao:** `integration_critical == true AND sandbox_parity == "simples"`
- **Acao:** AVISAR. Production surprises.

### R8 — Manual API clients em scale
- **Padrao:** `api_consumers >= 3 AND api_clients == "manual"`
- **Acao:** AVISAR. Use OpenAPI/gRPC Generator.

### R9 — Retry sem backoff
- **Padrao:** `retry_strategy == true AND backoff == "none"`
- **Acao:** PAUSAR. Thundering herd.

### R10 — Sem CB em external deps
- **Padrao:** `external_dependencies >= 3 AND circuit_breaker == "none"`
- **Acao:** AVISAR. Cascade failure.

### R11 — iPaaS para 1-2 integrations
- **Padrao:** `integration_count <= 2 AND ipaas_adoption == "sistemic"`
- **Acao:** AVISAR. Overkill.

### R12 — Single LLM provider sem failover
- **Padrao:** `ai_integration == true AND llm_providers == 1 AND provider_failover == "none"`
- **Acao:** PAUSAR. Outage = product down.

### R13 — Cost tracking ausente em AI APIs
- **Padrao:** `ai_integration == true AND cost_tracking == "none"`
- **Acao:** PAUSAR. Budget surprises.

### R14 — Webhook producer sem documentation
- **Padrao:** `webhook_producer == true AND developer_docs == "none"`
- **Acao:** AVISAR. Bad DX.

### R15 — SAML 2.0 em new projects
- **Padrao:** `new_project == true AND auth_protocol == "saml_2"`
- **Acao:** AVISAR. OIDC preferred.

### R16 — OpenAPI gerado retroativamente
- **Padrao:** `openapi_source == "retroactive_codegen"`
- **Acao:** AVISAR. Schema drift.

### R17 — Streaming tokens sem back-pressure
- **Padrao:** `streaming_tokens == true AND backpressure == "none"`
- **Acao:** PAUSAR. Memory explosion.

### R18 — Webhook receiver sem replay protection
- **Padrao:** `webhook_receiver == true AND replay_protection == false`
- **Acao:** PAUSAR. Replay attacks.

### R19 — Sandbox sem contract tests against spec
- **Padrao:** `sandbox_limitations == "yes" AND contract_tests_against_spec == "none"`
- **Acao:** AVISAR. Drift invisible.

### R20 — Sem provider failover em LLM com alto custo
- **Padrao:** `llm_high_cost == true AND provider_failover == "none"`
- **Acao:** AVISAR. Vendor risk.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-12-integrations/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 12)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-12/`
- **Agente da lente:** `agents/modeling/wave-4/lens-12-integrations.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross 22kB+). 7 arquetipos (A=Simple REST CRUD, B=Multi-API Pragmatic Mainstream, C=Enterprise Multi-Vendor Federation, D=Real-Time Streaming Heavy, E=AI-Native LLM Integration, F=B2B EDI Compliance, G=Webhook-First Platform). 9 categorias anti-padroes cruzados. 8 categorias heuristicas. 20 regras invalidas R1-R20. |
