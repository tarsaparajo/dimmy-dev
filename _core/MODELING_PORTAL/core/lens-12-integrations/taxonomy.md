---
type: lens_portal_taxonomy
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

# Portal Taxonomico — Lente 12: Modelagem de Integracoes

**Tipo:** Documento canonico de lente — vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente.
**Consumidor primario:** agente `lens-12-integrations` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-12-integrations/axis-cross.md`.

---

## Filosofia

Esta lente modela **APIs externas, webhooks, conectores, autenticacao, sincronizacao, retries com backoff, circuit breakers, fallbacks, timeouts, idempotency keys, rate limits, contratos entre sistemas, separacao sandbox vs producao, SLAs do parceiro vs SLAs proprios, custos por chamada e comunicacao com ferramentas terceiras**.

**Base teorica:** **Contract-First Design** como disciplina canonical. **OpenAPI** para REST, **AsyncAPI** para integracoes assincronas e eventos, **GraphQL schema** para APIs GraphQL, **gRPC/Protobuf IDL** para RPC binario, **JSON Schema** para payloads.

**5 estilos de integracao canonicos (por direcao e iniciativa):**

1. **Sincrono Request/Response.** HTTP REST, gRPC, GraphQL queries.
2. **Webhooks Recebidos.** Parceiro empurra eventos. Com signature verification + idempotency por event ID + DLQ proprio + replay do parceiro.
3. **Polling.** Quando parceiro nao oferece push. Cliente puxa periodicamente.
4. **Streaming.** SSE, WebSocket, gRPC streaming. Conexao persistente bidirecional ou server-push.
5. **Event-Driven via broker compartilhado.** Cross lens-11.

**Contract como artefato:**
- Artefato versionado que **precede** a implementacao.
- Consumido por: geracao de clients, validadores, mocks, testes de contrato (consumer-driven), documentacao.
- Cross lens-10 (Structural/MDA).

**Versionamento de contratos externos:**
- Path versioning (/v1, /v2).
- Header versioning (Accept-Version, API-Version).
- Content negotiation.
- Deprecation policy + Sunset headers (RFC 8594).
- Estrategia para parceiros que **quebram compatibilidade sem aviso**.

**Sandbox Parity como requisito explicito:**
- Quanto o sandbox reproduz producao em: **latencia, casos de erro, rate limits, formatos de resposta**.
- Estrategias para cobrir lacunas: mocks proprios, contract tests contra especificacao do parceiro.

**Observabilidade de Parceiro** (extensao do lens-17):
- Taxa de erro por endpoint externo.
- Latencia p95/p99 do parceiro.
- Mudancas de comportamento nao anunciadas.
- Custo acumulado por chamada.
- Budget de chamadas por feature.

**Cost per Integration Call** — input direto do lens-19 (Unit Economics).

**Webhook Receivers como Superficie de Saida** (cross lens-31). **Produto produzindo webhooks para terceiros** e classe propria de integracao — nao apenas receber webhooks, mas tambem PRODUZIR.

**Posicao na Pipeline:**
- **Onda:** 4 (Estrutura + Composicao)
- **Predecessoras:** Lente 10 (Structural — fornece contratos), Lente 14 (Coupling — fronteiras), Lente 11 (Events — broker compartilhado)
- **Sucessoras:** Lente 17 (Observability — observabilidade de parceiro), Lente 19 (Cost — custo por call), Lente 31 (Surfaces — webhooks como superficie de saida), Lente 25 (Release — deprecation policy)
- **Fase 2 pos-Stack Gate:** Sim — API Gateway product + iPaaS choice + streaming protocol product sao stack-specific.

---

## Metodos e frameworks aplicaveis

### Contract-First standards

- **OpenAPI 3.0 / 3.1 (OpenAPI Initiative — Linux Foundation).** REST API spec standard.
- **Swagger 2.0.** Predecessor.
- **AsyncAPI 2.x / 3.x.** Async messaging spec.
- **GraphQL SDL (Schema Definition Language).** GraphQL.
- **gRPC + Protocol Buffers IDL.** Google.
- **JSON Schema (draft 2019-09 / 2020-12).** Payload validation.
- **JSON-LD.** JSON with linked data context.
- **HAL (Hypertext Application Language).** Hypermedia REST.
- **JSON:API.** REST API spec.
- **OData.** Microsoft REST + query language.

### OpenAPI ecosystem deep

- **Swagger UI.** Interactive API documentation.
- **Redoc.** Alternative documentation generator.
- **Spectral.** OpenAPI linter (Stoplight).
- **Prism.** Mock server from OpenAPI.
- **openapi-typescript-codegen.** TS client generation.
- **openapi-generator.** Multi-language client/server generation.
- **OpenAPI Codegen.** Alternative.
- **SwaggerHub.** Enterprise OpenAPI management (Smartbear).

### AsyncAPI ecosystem

- **AsyncAPI Generator.** Multi-language code gen.
- **AsyncAPI Studio.** Interactive editor.
- **AsyncAPI Modelina.** Generator framework.

### GraphQL ecosystem

- **Apollo Federation v1 / v2.** Subgraph composition.
- **Open Federation.** Open standard alternative.
- **Hot Chocolate (.NET).** GraphQL server.
- **GraphQL Yoga.** Spec-compliant server.
- **Mercurius (Fastify).** Node.js GraphQL.
- **gqlgen (Go).** Type-safe Go GraphQL.
- **graphql-codegen.** Code generation.
- **The Guild ecosystem.** Tooling.

### gRPC ecosystem

- **gRPC (Google).** Original.
- **protoc + grpc-tools.** Code generation.
- **buf.** Modern Protobuf tooling.
- **ConnectRPC (Buf).** Better web support + Protobuf + JSON support.
- **grpc-web.** Browser support.
- **grpc-gateway.** REST → gRPC bridge.
- **Twirp (Twitch).** Alternative RPC framework.

### tRPC / Modern type-safe RPC

- **tRPC v10 / v11.** TypeScript-only RPC.
- **tRPC Next.js integration.**
- **React Query integration.**
- **ts-rest.** REST-style TypeScript-first.
- **Encore.dev.** Type-safe APIs framework.
- **Wasp.** Full-stack with type-safe APIs.

### Webhooks infrastructure

- **Webhook delivery services.** Svix, Hookdeck, Convoy, Inngest (event-first), Webhook.site (testing).
- **ngrok / Cloudflare Tunnel.** Local development webhook exposure.
- **Stripe-style signature verification (HMAC-SHA256).**
- **Standard Webhooks spec (proposed).**
- **Webhook security:** signature verification + replay protection + idempotency keys + IP allowlist + mTLS.
- **Webhook reliability patterns:** retry with exponential backoff + DLQ + manual replay.

### Authentication standards

- **OAuth 2.0 (RFC 6749).** Foundational.
- **OAuth 2.1 (draft).** Modern consolidation.
- **OAuth flows:**
  - **Authorization Code + PKCE (RFC 7636).** Modern default.
  - **Client Credentials.** Service-to-service.
  - **Device Authorization Flow (RFC 8628).** Devices without browser.
  - **Refresh Token rotation.** Security improvement.
- **OpenID Connect (OIDC).** Identity layer on OAuth 2.0.
- **DPoP (Demonstrating Proof-of-Possession, RFC 9449).** Replay protection.
- **JWT (RFC 7519).** JSON Web Token.
- **JWS / JWE.** JWT Signing / Encryption.
- **PASETO (Platform-Agnostic Security Tokens).** Modern JWT alternative.
- **JWK / JWKS.** Key sets.
- **mTLS (Mutual TLS / X.509).** Cert-based auth.
- **HMAC signature.** Webhook verification.
- **SAML 2.0.** Enterprise SSO.
- **API keys with rotation policies.**

### API Gateway products

- **Kong.** Open source + enterprise.
- **Apigee (Google).** Enterprise.
- **AWS API Gateway.** Managed.
- **Azure API Management.** Managed.
- **NGINX.** Generic gateway.
- **Tyk.** Open source.
- **KrakenD.** Stateless gateway.
- **Traefik.** Cloud-native.
- **HAProxy.** Load balancer + gateway.
- **Envoy.** Service proxy + gateway.

### API Lifecycle Management

- **Postman Enterprise.**
- **SwaggerHub (Smartbear).**
- **Apiary (Oracle).**
- **Stoplight.**
- **ReadMe.** Developer hub.
- **Mintlify.** Modern docs.

### API Mocking

- **Mockoon.** Open source mock server.
- **WireMock.** HTTP mock + contract verification.
- **MSW (Mock Service Worker).** Browser + Node intercept.
- **Mirage JS.** Frontend mock.
- **Prism (Stoplight).** OpenAPI-based mock.
- **Postman Mock Server.**
- **JSON Server.** Quick REST mock.

### API Testing

- **REST Assured (Java).** API testing DSL.
- **Karate Framework.** BDD + API testing.
- **Postman Newman.** CLI test runner.
- **Bruno.** Open source API client.
- **Insomnia.** API client.
- **Hurl.** Plain-text HTTP test runner.

### Contract Testing

- **Pact (Consumer-Driven Contracts — Ian Robinson 2006).** Multi-language CDC tool.
- **Pactflow / Pact Broker.** Hosted CDC + can-i-deploy gate.
- **Spring Cloud Contract.** Spring ecosystem.
- **Pactflow Bi-Directional.** Combines schema + CDC.
- **Hoverfly.** Service virtualization.
- **mountebank.** Multi-protocol stub server.

### Resilience patterns

- **Circuit Breaker.** Hystrix (deprecated), Resilience4j, Polly (.NET), Failsafe, Sentinel (Alibaba).
- **Retry with Exponential Backoff + Jitter (AWS Builders Library).**
- **Retry strategies:** Capped exponential, Decorrelated jitter, Equal jitter.
- **Retry Budget.** Token bucket for retries.
- **Timeout pattern.** Per-request timeout.
- **Bulkhead Pattern.** Isolation.
- **Fallback patterns.** Cache stale, default value, degraded mode.
- **Hedged Requests.** Send duplicate to reduce tail latency.

### Rate Limiting algorithms

- **Token Bucket.** Steady rate + bursts.
- **Leaky Bucket.** Smoothed output.
- **Fixed Window.** Simple, burst at boundary.
- **Sliding Window Log.** Precise but memory-heavy.
- **Sliding Window Counter.** Balanced.
- **Distributed rate limiting:** Redis-based (with Lua scripts), Envoy global rate limit service, Kong rate-limiting plugin.

### Streaming protocols

- **Server-Sent Events (SSE).** Server → client push.
- **WebSocket (RFC 6455).** Full-duplex.
- **gRPC streaming.** Server / Client / Bidirectional streaming.
- **MQTT.** IoT messaging.
- **CoAP.** Constrained devices.
- **Long Polling.** HTTP fallback.
- **HTTP/2 Server Push.** Deprecated.
- **WebTransport.** Modern alternative.

### Real-time backend services

- **Ably.** Managed real-time.
- **Pusher.** Managed real-time.
- **PubNub.** Managed real-time.
- **Soketi.** Open source Pusher alternative.
- **Centrifugo.** Open source.
- **Phoenix Channels (Elixir).** Self-hosted.
- **Hasura subscriptions.** GraphQL subscriptions.

### Backend-as-a-Service (BaaS)

- **Hasura.** GraphQL + REST auto-gen.
- **Supabase.** Open source Firebase alternative.
- **Firebase (Google).** Managed.
- **PocketBase.** Single-file backend.
- **AppWrite.** Open source.
- **Nhost.** Managed Hasura + Auth.

### iPaaS (Integration Platform as a Service)

- **Workato.** Enterprise iPaaS.
- **Zapier.** SMB automation.
- **Make.com (Integromat).** Visual workflows.
- **n8n.** Open source.
- **Pipedream.** Developer-focused.
- **Tray.io.** Enterprise.
- **MuleSoft (Salesforce).** Enterprise iPaaS + Anypoint Platform.
- **Boomi (Dell Technologies).** Enterprise iPaaS.

### EDI / B2B integration

- **AS2 (Applicability Statement 2).** RFC 4130.
- **EDIFACT.** UN/ISO standard.
- **X12.** ANSI standard.
- **SAP IDoc.** SAP integration.
- **TRADACOMS.** UK standard.

### API Versioning approaches

- **Path versioning (/v1, /v2).** Most common.
- **Header versioning (Accept-Version, API-Version).** Cleaner URLs.
- **Content negotiation (Accept).** REST purist.
- **Query parameter versioning (?version=).**
- **Date-based versioning (Stripe-style: 2023-10-16).** Stable continuous.
- **Sunset Header (RFC 8594).** Standard deprecation signal.
- **Deprecation Header.** RFC 8594 + RFC 9745 draft.

### AI API integration patterns

- **OpenAI API.** Function Calling, Tool Use, JSON mode, Streaming.
- **Anthropic API.** Tool Use, prompt caching, streaming.
- **Google AI Studio / Vertex AI.** Gemini.
- **Cohere / Together AI / Replicate / Hugging Face Inference.**
- **OpenAI-compatible APIs.** Many vendors implement OpenAI spec.
- **LiteLLM.** Unified API for multiple LLM providers.
- **Streaming token responses.** SSE-based.
- **Function Calling structured outputs.**

### MCP (Model Context Protocol) — v1.13.0+

- **MCP (Anthropic, 2024).** Open standard para LLM tool integration.
- **MCP Server.** Exposes tools/resources to LLM.
- **MCP Client.** LLM agent that uses MCP servers.
- **MCP Resources / Tools / Prompts.** 3 primary primitives.
- **MCP SDKs.** Python, TypeScript, etc.
- **Comparable to:** Function Calling, Tool Use, LangChain tools.

### Federation + Composition

- **GraphQL Federation v1 / v2 (Apollo).** Subgraph composition.
- **Open Federation.** Open standard alternative.
- **REST API composition.** BFF pattern (Newman).
- **gRPC composition.** Service mesh.

### Standards bodies

- **IETF (Internet Engineering Task Force).** HTTP, OAuth, RFCs.
- **W3C.** Web standards.
- **OASIS.** SAML, AS4.
- **OpenAPI Initiative (Linux Foundation).** OpenAPI spec.
- **AsyncAPI Initiative.** AsyncAPI spec.
- **GraphQL Foundation (Linux Foundation).** GraphQL spec.

---

## Vocabulario canonico

### Contract-First

- **Contract-First / Code-First.**
- **OpenAPI 3.0/3.1 / AsyncAPI 2.x/3.x / GraphQL SDL / gRPC Protobuf IDL / JSON Schema.**
- **Spectral / Prism / openapi-typescript-codegen.**
- **OpenAPI Generator.**
- **Consumer-Driven Contracts (CDC) / Provider-Driven.**
- **Bi-Directional Contract Testing.**

### Integration styles (5)

- **Sincrono Request/Response.**
- **Webhooks (received).**
- **Polling.**
- **Streaming (SSE / WebSocket / gRPC streaming / MQTT / CoAP).**
- **Event-Driven via broker compartilhado.**

### Authentication

- **OAuth 2.0 / 2.1 / OIDC / PKCE / DPoP.**
- **JWT / JWS / JWE / JWK / JWKS.**
- **PASETO.**
- **mTLS / X.509.**
- **HMAC signature.**
- **SAML 2.0.**
- **API keys + rotation.**

### Versionamento

- **Path versioning / Header versioning / Content negotiation / Date-based.**
- **Deprecation header / Sunset header (RFC 8594).**
- **Idempotency-Key header (IETF draft).**

### Resilience

- **Circuit Breaker / Bulkhead / Timeout / Retry+Backoff+Jitter / Hedged Requests.**
- **Retry Budget.**
- **Fallback (cache stale / default / degraded mode).**

### Rate Limiting

- **Token Bucket / Leaky Bucket / Fixed Window / Sliding Window Log / Counter.**
- **Distributed rate limiting** (Redis / Envoy / Kong plugin).

### Webhooks

- **Webhook delivery service** (Svix / Hookdeck / Convoy / Inngest).
- **Signature verification (HMAC).**
- **Replay protection.**
- **Webhook producer + receiver split.**

### Sandbox

- **Sandbox parity (errors / latency / rate limits / formats).**
- **Mock server** (Mockoon / WireMock / MSW / Prism).
- **Contract tests against partner spec.**

### Observability

- **Partner observability** (error rate per endpoint / latency p95/p99 / behavior change / cost / budget).
- **Cost per integration call** (cross lens-19).

### Modern stacks

- **tRPC / ts-rest / Encore / Wasp** (type-safe).
- **ConnectRPC (Buf).**
- **GraphQL Federation v1/v2.**
- **Hasura / Supabase / Firebase / AppWrite** (BaaS).

### AI integration

- **OpenAI / Anthropic / Google AI APIs.**
- **Function Calling / Tool Use / JSON mode / Streaming tokens.**
- **MCP (Model Context Protocol).**
- **LiteLLM (unified API).**

### iPaaS

- **Workato / Zapier / Make / n8n / Pipedream / Tray.io / MuleSoft / Boomi.**

### EDI/B2B

- **AS2 / EDIFACT / X12 / SAP IDoc / TRADACOMS.**

### API Gateway

- **Kong / Apigee / AWS API GW / Azure API Mgmt / NGINX / Tyk / KrakenD / Traefik / HAProxy / Envoy.**

### Anti-padroes nomeados

- **Code-First API em integration boundary.**
- **Sem signature verification em webhook receivers.**
- **Sandbox sem parity.**
- **Sem versionamento de contratos.**
- **Sem deprecation period.**
- **Idempotency claimed sem dedup verification.**
- **Cost por call sem tracking.**
- **API gateway sem rate limiting.**

---

## Praticas recomendadas

### Contract-First

- **Contract-First disciplina sistemica em integration boundaries.**
- **OpenAPI 3.1 (JSON Schema 2020-12 alignment).**
- **Spectral linter em CI.**
- **Generated clients via openapi-generator OR openapi-typescript-codegen.**
- **AsyncAPI para event-driven boundaries.**
- **Consumer-Driven Contracts (Pact) em integration boundaries criticos.**
- **Bi-Directional Contract Testing (Pactflow) para coverage maxima.**

### Authentication

- **OAuth 2.0 Authorization Code + PKCE como default.**
- **OIDC quando identity layer necessario.**
- **mTLS em B2B + machine-to-machine.**
- **PASETO > JWT em new projects (security improvements).**
- **API key rotation policy automated.**
- **Webhook HMAC signature verification mandatory.**

### Webhooks

- **Webhook delivery service (Svix/Hookdeck) em production.**
- **Signature verification mandatory.**
- **Idempotency por event ID.**
- **DLQ + replay mechanism.**
- **Webhook producer + receiver split em product que produz webhooks.**

### Resilience

- **Circuit Breaker em external deps.**
- **Retry com Exponential Backoff + Jitter (AWS Builders Library pattern).**
- **Retry Budget para prevenir thundering herd.**
- **Timeout sempre.**
- **Bulkhead em multi-vendor.**
- **Hedged Requests em latency-critical.**

### Rate Limiting

- **Token Bucket default.**
- **Distributed rate limiting via Redis OR Envoy em multi-instance.**
- **Per-customer rate limits + per-API rate limits.**

### Sandbox

- **Sandbox parity explicito (errors + latency + rate limits + formats).**
- **Contract tests against partner spec quando sandbox limitado.**
- **Local mocks para development sem dependencia de sandbox.**

### Versionamento

- **SemVer per API.**
- **Sunset Header RFC 8594 em deprecation.**
- **Deprecation period >= 90 dias para enterprise.**
- **Date-based versioning (Stripe-style) para APIs com mudanca frequente.**
- **Backward compatibility N versions.**

### Observabilidade de Parceiro

- **Error rate per endpoint tracked.**
- **Latency p95/p99 tracked.**
- **Behavior change detection automated.**
- **Cost tracking + budget alerts (cross lens-19).**

### Modern stacks

- **tRPC em TS monorepos (server + client compartilham types).**
- **ConnectRPC > gRPC para web support.**
- **GraphQL Federation em multi-team graph.**
- **MCP para LLM tool integration emergente.**

### iPaaS

- **iPaaS adoption para 5+ integrations B2B.**
- **n8n self-hosted em compliance environments.**
- **Workato/MuleSoft enterprise para SAP-heavy.**

---

## Anti-padroes

### Contract-First mismatch

- **Code-First em integration boundary critico.** Vaza implementation details.
- **OpenAPI gerado retroativamente.** Schema drift.
- **Sem Spectral linter.** Inconsistent specs.
- **Manual API clients em vez de generated.**

### Authentication mismatch

- **JWT em sessao de longo prazo sem refresh rotation.** Token expiration issues.
- **API key sem rotation policy.** Security risk.
- **Webhook receiver sem signature verification.** Forgery risk.
- **OAuth Implicit Flow (deprecated).** Security risk.
- **SAML 2.0 em new projects.** OIDC preferred.

### Webhook mismatch

- **Custom webhook infra em scale.** Use Svix/Hookdeck.
- **Sem replay protection.** Replay attacks.
- **Sem idempotency.** Duplicate processing.

### Versionamento mismatch

- **Sem versionamento.** Sempre breaking.
- **Breaking change sem deprecation period.** Consumers quebram.
- **Sunset Header ausente em deprecation.** Silent.

### Resilience mismatch

- **Retry sem backoff.** Thundering herd.
- **Sem Circuit Breaker em external deps.** Cascade failure.
- **Timeout muito alto.** Resource exhaustion.

### Rate Limiting mismatch

- **Sem rate limiting em public APIs.** Abuse risk.
- **Rate limiting in-memory em multi-instance.** Inconsistent.
- **Fixed window sem awareness do boundary burst.**

### Sandbox mismatch

- **Sandbox sem parity.** Production surprises.
- **Tests contra sandbox sem contract tests.** Drift invisible.

### Cost mismatch

- **Sem cost tracking per integration call.** Budget surprises.
- **Sem budget alerts.** Cost runaway.

### iPaaS mismatch

- **iPaaS para 1-2 integrations.** Overkill.
- **iPaaS sem governance.** Workflow sprawl.

---

## Gatilhos de deteccao

### Explicita

- **Contract-first termos:** "OpenAPI", "Swagger", "AsyncAPI", "GraphQL schema", "gRPC", "Protobuf", "JSON Schema", "Spectral", "Prism", "Pact", "Pactflow", "Spring Cloud Contract".
- **Auth termos:** "OAuth 2.0/2.1", "OIDC", "PKCE", "DPoP", "JWT", "PASETO", "mTLS", "X.509", "HMAC", "SAML 2.0", "API keys".
- **Webhook termos:** "webhook", "Svix", "Hookdeck", "Convoy", "Inngest", "HMAC signature", "Stripe-style".
- **API Gateway termos:** "Kong", "Apigee", "AWS API Gateway", "Azure API Management", "NGINX", "Tyk", "KrakenD", "Traefik".
- **Streaming termos:** "Server-Sent Events", "SSE", "WebSocket", "gRPC streaming", "MQTT", "CoAP", "long polling", "WebTransport".
- **Real-time termos:** "Ably", "Pusher", "PubNub", "Soketi", "Centrifugo", "Phoenix Channels".
- **BaaS termos:** "Hasura", "Supabase", "Firebase", "PocketBase", "AppWrite", "Nhost".
- **iPaaS termos:** "Workato", "Zapier", "Make", "n8n", "Pipedream", "Tray.io", "MuleSoft", "Boomi".
- **Modern RPC:** "tRPC", "ts-rest", "Encore.dev", "Wasp", "ConnectRPC", "Buf".
- **GraphQL Federation:** "Apollo Federation", "Open Federation", "Hot Chocolate", "subgraph", "supergraph".
- **EDI:** "AS2", "EDIFACT", "X12", "SAP IDoc", "TRADACOMS".
- **AI integration:** "OpenAI API", "Anthropic API", "Function Calling", "Tool Use", "MCP", "Model Context Protocol", "LiteLLM".
- **Resilience:** "Circuit Breaker", "Hystrix", "Resilience4j", "Polly", "exponential backoff", "jitter", "Retry Budget", "Hedged Requests".
- **Rate Limiting:** "Token Bucket", "Leaky Bucket", "Sliding Window", "Fixed Window".

### Implicita

- **Briefing menciona "integracao com terceiros":** contract-first + auth + resilience.
- **Briefing menciona "webhooks":** webhook receivers + signature verification + idempotency.
- **Briefing menciona "rate limiting":** algorithm choice + distributed.
- **Briefing menciona "tempo real":** streaming protocols + real-time backend.
- **Briefing menciona "AI agent":** MCP + tool use + function calling.
- **Briefing menciona "B2B":** EDI + canonical model (cross lens-10).
- **Briefing menciona "multi-vendor":** API Gateway + iPaaS + ACL.
- **Briefing menciona "sandbox":** sandbox parity + contract tests.
- **Briefing menciona "deprecation":** Sunset Header RFC 8594.

---

## Heuristicas finais

### Contract-First

- **Contract-First sistemico em integration boundaries.**
- **OpenAPI 3.1 default moderno.**
- **Spectral em CI.**
- **CDC (Pact) em integration critico.**

### Authentication

- **OAuth 2.0 + PKCE default.**
- **OIDC para identity.**
- **mTLS em B2B.**
- **API key rotation automated.**

### Webhooks

- **Svix/Hookdeck em production.**
- **HMAC signature mandatory.**
- **Idempotency + DLQ + replay.**
- **Webhook producer/receiver split em product.**

### Resilience

- **CB + Retry+Backoff+Jitter + Timeout + Bulkhead canonical.**
- **Retry Budget para prevenir thundering herd.**

### Versionamento

- **Sunset Header RFC 8594.**
- **Deprecation >= 90 dias enterprise.**
- **Date-based versioning (Stripe-style) em APIs com mudanca frequente.**

### Sandbox

- **Sandbox parity explicito.**
- **Contract tests against partner spec.**

### Cost

- **Cost tracking per call + budget alerts (cross lens-19).**

### Modern

- **tRPC em TS monorepos.**
- **ConnectRPC > gRPC para web.**
- **GraphQL Federation em multi-team.**
- **MCP emergente para LLM tools.**

---

## Conexao com lentes irmas

### Upstream

- **Lente 10 — Structural.** Fornece contratos (CIM/PIM/PSM). **Termos:** OpenAPI, AsyncAPI, GraphQL SDL, gRPC IDL, JSON Schema.
- **Lente 14 — Coupling.** Fronteiras + ACL. **Termos:** ACL, Service Mesh, BFF, GraphQL Federation.
- **Lente 11 — Events.** Broker compartilhado + integration events. **Termos:** Event Schema, Integration Event.

### Downstream

- **Lente 17 — Observability.** Observabilidade de parceiro. **Termos:** Error rate per endpoint, Latency p95/p99, Behavior change detection.
- **Lente 19 — Cost.** Cost per integration call. **Termos:** Cost per call, Budget per feature.
- **Lente 31 — Surfaces.** Webhook producer como superficie de saida. **Termos:** Webhook Producer.
- **Lente 25 — Release Engineering.** Deprecation policy + Sunset Header. **Termos:** Sunset Header, Deprecation Period.
- **Lente 28 — Privacy.** Cross-border transfer compliance + sub-processor tracking. **Termos:** SCC, Data Flow Mapping.

### Irmas Onda 4

- **Lente 9 — Variability** (`lens-09-variability`)
- **Lente 10 — Structural** (`lens-10-structural`)

### Vocabulario compartilhado

- **OpenAPI / AsyncAPI / GraphQL SDL / gRPC IDL / JSON Schema** — lens-10 (PSM canonical), lens-12 (integration contracts). Convencao: canonical em lens-10; impl integration aqui.
- **Contract Testing (Pact / Spring Cloud Contract)** — lens-04 (behavior), lens-12 (integration impl), lens-08 (test impl). Convencao: declared em lens-04; impl integration aqui.
- **Schema Registry** — lens-11 (events), lens-12 (API schemas). Convencao: pattern em lens-11.
- **Circuit Breaker / Bulkhead / Timeout / Retry** — lens-14 (coupling pattern), lens-12 (integration impl), lens-17 (observability metrics). Convencao: pattern em lens-14.
- **OAuth / JWT / mTLS** — lens-12 (canonical), lens-16 (security review). Convencao: canonical aqui.
- **Webhook signature / Idempotency-Key** — lens-12 (canonical), lens-04 (idempotency pattern). Convencao: canonical aqui.
- **Rate Limiting** — lens-12 (canonical), lens-17 (metrics). Convencao: canonical aqui.
- **MCP / Function Calling / Tool Use** — lens-12 (integration pattern), lens-21 (AI harness). Convencao: pattern aqui.
- **GraphQL Federation** — lens-14 (architecture), lens-12 (impl). Convencao: architecture em lens-14.
- **API Gateway / BFF** — lens-14 (pattern), lens-12 (impl). Convencao: pattern em lens-14.

### Anti-padroes de fronteira

- **Modelar event broker impl aqui.** Pertence a lens-11.
- **Modelar coupling architecture aqui.** Pertence a lens-14.
- **Modelar contract structural aqui.** Pertence a lens-10.
- **Modelar test impl aqui.** Pertence a lens-08.

---

## Limites

- **Event broker impl** — lens-11.
- **Coupling architecture** — lens-14.
- **Contract structural (CIM/PIM/PSM)** — lens-10.
- **Test impl** — lens-08.
- **Observability metrics impl** — lens-17.
- **Cost tracking** — lens-19.
- **Stack API Gateway product** — Stack Gate.
- **Stack iPaaS product** — Stack Gate.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-12-integrations/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 12)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-12/`
- **Agente da lente:** `agents/modeling/wave-4/lens-12-integrations.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa partindo do framework canonical (taxonomy 30kB+). ~120 termos + 80 metodos/frameworks (OpenAPI 3.0/3.1, Swagger, AsyncAPI 2.x/3.x, GraphQL SDL, gRPC Protobuf IDL, JSON Schema 2020-12, JSON-LD, HAL, JSON:API, OData, Swagger UI + Redoc + Spectral + Prism + openapi-typescript-codegen + openapi-generator + SwaggerHub, AsyncAPI Generator + Studio + Modelina, Apollo Federation v1/v2 + Open Federation + Hot Chocolate + GraphQL Yoga + Mercurius + gqlgen + graphql-codegen + The Guild, gRPC + protoc + buf + ConnectRPC + grpc-web + grpc-gateway + Twirp, tRPC v10/v11 + ts-rest + Encore.dev + Wasp, Svix + Hookdeck + Convoy + Inngest + Webhook.site + ngrok + Cloudflare Tunnel + Stripe-style HMAC + Standard Webhooks spec, OAuth 2.0 RFC 6749 + 2.1 + OIDC + Authorization Code+PKCE RFC 7636 + Client Credentials + Device Auth Flow RFC 8628 + Refresh Token rotation + DPoP RFC 9449 + JWT RFC 7519 + JWS/JWE + PASETO + JWK/JWKS + mTLS X.509 + HMAC + SAML 2.0 + API keys rotation, Kong + Apigee + AWS API GW + Azure API Mgmt + NGINX + Tyk + KrakenD + Traefik + HAProxy + Envoy, Postman Enterprise + SwaggerHub + Apiary + Stoplight + ReadMe + Mintlify, Mockoon + WireMock + MSW + Mirage + Prism + Postman Mock + JSON Server, REST Assured + Karate + Postman Newman + Bruno + Insomnia + Hurl, Pact CDC Robinson 2006 + Pactflow + Spring Cloud Contract + Pactflow Bi-Directional + Hoverfly + mountebank, Hystrix + Resilience4j + Polly + Failsafe + Sentinel Alibaba, AWS Builders Library Exponential Backoff + Jitter + Decorrelated Jitter, Retry Budget, Token Bucket + Leaky Bucket + Fixed Window + Sliding Window Log/Counter, Redis distributed + Envoy global + Kong plugin, SSE + WebSocket RFC 6455 + gRPC streaming + MQTT + CoAP + Long Polling + HTTP/2 Server Push deprecated + WebTransport, Ably + Pusher + PubNub + Soketi + Centrifugo + Phoenix Channels + Hasura subscriptions, Hasura + Supabase + Firebase + PocketBase + AppWrite + Nhost, Workato + Zapier + Make + n8n + Pipedream + Tray.io + MuleSoft + Boomi, AS2 RFC 4130 + EDIFACT + X12 + SAP IDoc + TRADACOMS, Path/Header/Content/Query/Date-based versioning + Sunset Header RFC 8594 + Deprecation Header RFC 9745 draft, OpenAI API + Anthropic API + Google AI + Cohere + Together AI + Replicate + Hugging Face + LiteLLM + Function Calling + Tool Use + JSON mode + Streaming tokens, MCP Anthropic 2024 + MCP Servers + Clients + Resources + Tools + Prompts, IETF + W3C + OASIS + OpenAPI Initiative + AsyncAPI Initiative + GraphQL Foundation). 17 praticas + 16 anti-padroes + 8 categorias heuristicas + 5 lentes downstream + 10 termos compartilhados + 4 anti-padroes de fronteira + 8 limites. |
