---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 14
lens_slug: "coupling"
lens_name: "Modelagem de Acoplamento"
wave: 3
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 14: Modelagem de Acoplamento

**Tipo:** Documento canonico de lente.
**Consumidor primario:** agente `lens-14-coupling`.
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-14-coupling/axis-cross.md`.

---

## Filosofia

Esta lente modela **dependencias** entre modulos, services, dominios, banco, FE, BE, agentes, integracoes. Decide tipos de acoplamento aceitos, fronteiras criticas, ACL, Composable architecture / MACH, BFF, Service Mesh, project boundaries em monorepo.

**Conceitos canonicos do framework adicionados (v1.13.0+) — expansao H+V:**

### Direcionalidade das dependencias

- **Cada dependency tem direcao explicita.** A → B (A depende de B).
- **Acyclic Dependency Graph (ADG) como goal.** No cycles entre modulos.
- **Stable Dependencies Principle (Martin).** Depender de coisas mais estaveis que voce.
- **Stable Abstractions Principle (Martin).** Modulos estaveis devem ser abstratos.
- **Direction conventions:** Outer layers → Inner layers (Hexagonal). UI → Application → Domain → (Infrastructure adapters implement domain interfaces).
- **Tools:** ArchUnit / ts-arch / dependency-cruiser / NDepend / Madge para verify direction.
- **Anti-pattern:** Circular dependencies. Detect via Tarjan strongly-connected components.

### Dependency Inversion no nivel sistemico (DIP sistemico)

- **DIP Martin canonical:** Modulos de alto nivel (dominio + use cases) NAO devem depender de modulos de baixo nivel (infra + provedores). Ambos dependem de abstracoes.
- **Materializacao:** interfaces / ports / contratos.
- **Patterns que materializam DIP sistemico:**
  - **Ports and Adapters (Hexagonal).** Cockburn.
  - **Clean Architecture (Martin).** Concentric circles.
  - **Onion Architecture (Palermo).** Variant.
- **Effect:** Domain core nao conhece DB / HTTP / Kafka. Adapters implementam ports.
- **Testability beneficio.** Mock adapters facil = unit tests rapidos.
- **Substitutability beneficio.** Trocar Postgres por MongoDB = trocar adapter, dominio intocado.
- **Anti-pattern:** Domain depender de Spring / Hibernate / specific framework.

### Deploy-coupled / Dado-coupled / Release-coupled (3 dimensoes adicionais)

- **Deploy-coupled.** Service A deploy quebra Service B (compatibility issues).
  - **Detection.** Deploy A then B; B fails to start OR fails functionality.
  - **Mitigation.** Backward + Forward compatible APIs + schema evolution rules.
- **Dado-coupled (Data-coupled).** Service A schema change quebra Service B.
  - **Detection.** Schema migration causa downstream failures.
  - **Mitigation.** Database-per-Service + ACL + schema versioning + outbox pattern.
- **Release-coupled.** Service A precisa de Service B release no mesmo ciclo.
  - **Detection.** Release plan menciona "deploy A and B together".
  - **Mitigation.** Backward compatibility for N versions; feature toggles for gradual rollout.
- **Distributed Monolith combina o pior dos tres.** Microservices physically separate mas deploy + dado + release coupled.
- **Detection: Blast Radius Analysis per release.** Identify cross-service dependencies em CI.

### Promessa de Substituibilidade (em MACH/Composable)

- **Claim:** PBC substituivel sem comprometer o resto. "Best-of-breed."
- **Real apenas com:**
  - **ACL em cada fronteira.** Traduz vocabulario do PBC para linguagem ubiqua. Cross lens-01.
  - **Contratos versionados.** Schema explicit + semver + Backward Compatible.
  - **Governanca ativa de integracoes** (cross lens-12).
  - **Observabilidade por fronteira** (cross lens-17).
  - **Politica clara de fallback** quando PBC degrada.
- **Sem isso:** Integration fragil + muitos pontos de falha = **distributed monolith agravado** por multiplos fornecedores com ciclos de release independentes.
- **Substitutability Test (theatrical vs real):**
  - **Theatrical:** Vendor swap = 6+ meses de refactor. Claim falso.
  - **Real:** Vendor swap = days/weeks com ACL pre-existente.

### Politica clara de Fallback quando PBC degrada

- **Patterns canonical:**
  - **Cache stale-while-revalidate.** Serve cached data quando PBC down.
  - **Default response.** Predefined safe default (e.g., empty product list).
  - **Degraded mode.** Reduced functionality (e.g., disable recommendations).
  - **Provider failover.** Switch to backup PBC.
  - **Queue + retry.** Queue requests + retry async.
- **Circuit Breaker integration.** Cross lens-17. CB open → invoke fallback.
- **Per-PBC fallback policy declared.** Document em runbook + tested em chaos engineering.
- **User-facing communication.** Banner "Some features temporarily unavailable" preferred to silent failure.

### Governanca ativa de integracoes (cross lens-12)

- **Sem isso, Composable nao se sustenta.**
- **Componentes:**
  - **Contract testing em CI** (Pact, Spring Cloud Contract).
  - **Schema Registry** (Confluent, Apicurio).
  - **API versioning** (semver per API).
  - **Deprecation policy** com timeline.
  - **PBC vendor SLA monitoring** (cross lens-17).
  - **PBC vendor change tracking** (release notes monitoring).
- **Governance team / Center of Excellence** OR distributed model.

### PBC examples canonicos (do framework)

- **E-commerce:** Checkout / Busca / Catalogo / Pagamento / Recomendacao / Identity / CMS / Personalizacao.
- **Each PBC:**
  - Standalone business capability.
  - Independent deployment lifecycle.
  - Defined APIs + events.
  - Substituivel (via ACL).
  - Best-of-breed vendor selection.
- **MACH Alliance certified vendors per PBC class.** Stack canonical: Commercetools (checkout) + Algolia (search) + Contentful (CMS) + Vercel (delivery) + Auth0 (identity) + Stripe (payment).

**Distincao fundamental:** acoplamento errado = blast radius alto, substituibilidade baixa. lens-14 modela **fronteiras explicitas** + **gradiente de acoplamento** (Stevens/Myers/Constantine 7 levels). Distinto de lens-22 (topologia macro), lens-12 (integration impl), lens-01 (bounded contexts conceptuais).

**Posicao:** Onda 3. **Predecessoras:** Lente 22 (topologia). **Sucessoras:** Lente 12 (integration), Lente 18 (evolution), Lente 14 retro-alimenta lens-22. **Fase 2 pos-Stack:** Sim (service mesh + project boundary tools dependem de stack).

---

## Metodos e frameworks aplicaveis

### Coupling theory (Stevens, Myers, Constantine 1974)

- **Coupling Types (canonical 7 levels, decreasing badness).**
  - **Content Coupling.** Module modifica internals de outro. Worst.
  - **Common Coupling.** Shared global state.
  - **External Coupling.** Shared device or protocol.
  - **Control Coupling.** Pass flag controling behavior.
  - **Stamp Coupling.** Pass composite data, only part used.
  - **Data Coupling.** Pass minimal data needed.
  - **Message Coupling.** Async messaging.
  - **No Coupling.** Independent.
- **Cohesion Types (canonical 7 levels, increasing goodness).**
  - **Coincidental.** Arbitrary grouping.
  - **Logical.** Same category.
  - **Temporal.** Same time.
  - **Procedural.** Same sequence.
  - **Communicational.** Same data.
  - **Sequential.** Output of one is input of next.
  - **Functional.** Single well-defined task. Best.

### Coupling metrics modernas

- **Coupling Metrics Briand-Daly-Wust (1999).** Empirical study + framework.
- **CBO (Coupling Between Objects — Chidamber-Kemerer 1994).** Count of classes coupled to.
- **RFC (Response For Class — Chidamber-Kemerer).** Set of methods that can be invoked.
- **LCOM (Lack of Cohesion of Methods).** Henderson-Sellers variant + Hitz-Montazeri variant.
- **Modularity Index.**
- **Information Flow Coupling (Henry-Kafura 1981).** Fan-in × Fan-out squared.
- **Connectivity.** % of possible coupling realized.
- **Dependency Density.** Dependencies / max possible.
- **Class Connection Density.**
- **Coupling Factor (CF).**
- **Polymorphism Factor (PF).**
- **Method Hiding Factor (MHF).**

### SOLID + clean architecture

- **Single Responsibility Principle (SRP — Martin).** Cohesion. Single reason to change.
- **Open/Closed Principle (OCP — Meyer).** Open for extension, closed for modification.
- **Liskov Substitution Principle (LSP — Liskov).** Subtypes substitutable.
- **Interface Segregation Principle (ISP — Martin).** Many specific interfaces.
- **Dependency Inversion Principle (DIP — Martin).** Foundation of Hexagonal.
- **CUPID Alternative (Dan North).** Composable / Unix Philosophy / Predictable / Idiomatic / Domain-based.
- **GRASP Patterns (Larman).** General Responsibility Assignment Software Patterns.
- **Ports and Adapters / Hexagonal (Alistair Cockburn, 2005).** Pure core + adapters.
- **Onion Architecture (Jeffrey Palermo, 2008).** Concentric layers.
- **Clean Architecture (Robert Martin, 2017).** Variant.
- **Domain-Centric Architecture.** Generalized.
- **Vertical Slice Architecture (Jimmy Bogard).** Feature-oriented vs layer-oriented.
- **Screaming Architecture (Robert Martin).** Architecture screams the domain.

### DDD coupling patterns (cross lens-01)

- **Anti-Corruption Layer (ACL — Evans).** Translation + isolation.
- **Open Host Service (OHS — Evans).** Defined model for downstreams.
- **Published Language (Evans).** Standardized exchange format.
- **Shared Kernel (Evans).** Small shared model.
- **Customer-Supplier (Evans).** Power relationship.
- **Conformist (Evans).** Accept upstream without translation.
- **Partnership (Evans).** Mutual evolution.
- **Separate Ways (Evans).** No integration.

### Microservices coupling patterns

- **Database-per-Service (Chris Richardson).** Mandatory pattern.
- **Shared Database (anti-pattern in microservices).**
- **Saga (cross lens-11, lens-13).**

### Service Mesh deep

- **Service Mesh (Istio, Linkerd, Consul Connect, AWS App Mesh, Open Service Mesh).** Networking abstraction.
- **Istio components.** Envoy (data plane proxy) + istiod (control plane combining Pilot, Citadel, Galley).
- **Linkerd2.** Lightweight alternative. Rust-based proxy.
- **Consul Connect.** HashiCorp.
- **AWS App Mesh.** Managed.
- **Open Service Mesh (OSM).** Microsoft / CNCF.
- **Kuma (Kong).**
- **Cilium Service Mesh.** eBPF-based.
- **Service Mesh use cases.** mTLS / Traffic management / Observability / Policy / Multi-cluster / Multi-tenant.
- **Sidecar Pattern.** Mesh proxy local per pod.
- **Ambient Mesh (Istio).** Sidecar-less alternative.

### API Gateway patterns

- **API Gateway (Newman).** Single entry point.
- **BFF — Backend For Frontend (Sam Newman).** Per-surface backend.
- **GraphQL Gateway.** Unified GraphQL endpoint.
- **REST Gateway.** Traditional gateway.
- **gRPC Gateway.** gRPC-to-REST conversion.
- **Federated Gateways.** Multiple gateways per domain.
- **API Gateway tools.** Kong, Apigee, AWS API Gateway, Azure API Management, NGINX, Tyk, KrakenD, Zuul (legacy).

### BFF patterns deep

- **REST BFF.** Per-surface REST endpoint.
- **GraphQL BFF.** Per-surface GraphQL endpoint.
- **gRPC BFF.** Per-surface gRPC.
- **BFF state management.** Stateless preferred.
- **BFF caching.** Per-surface caching.
- **BFF authentication aggregation.** Token translation.

### Refactoring patterns deep

- **Strangler Fig (Martin Fowler).** Gradual replacement.
- **Branch by Abstraction (Jez Humble).** Refactoring with abstraction layer.
- **Parallel Change (Sue Visser).** Expand + Migrate + Contract.
- **Expand-Contract Pattern.** Add new + migrate + remove old.
- **Feature Toggles (Pete Hodgson + Fowler).** Cross-reference lens-09.
- **Database Refactoring Patterns (Scott Ambler).** Catalog of DB refactorings.
- **Application Refactoring Patterns (Fowler "Refactoring" 1999 + 2018 2nd ed).**

### Resilience patterns

- **Circuit Breaker (Hystrix, Resilience4j, Polly .NET).** Cross-reference lens-17, lens-22.
- **Bulkhead Pattern.** Isolation.
- **Timeout Pattern.**
- **Retry with Exponential Backoff + Jitter.**
- **Rate Limiting.**
- **Throttling.**
- **Failover.**
- **Fallback.**
- **Graceful Degradation.**

### Composable architecture / MACH

- **MACH Alliance (Microservices + API-first + Cloud-native + Headless).**
- **Composable Enterprise (Gartner).** PBC composition.
- **PBC — Packaged Business Capability (MACH Alliance).** Standalone business capability.
- **Composable Architecture.** Compose-first design.

### Anti-patterns

- **Distributed Monolith.** Microservices com tight coupling.
- **Chatty Interfaces.** N+1 calls.
- **God Service.** Single service com 50+ endpoints.
- **Bidirectional Coupling.** A → B and B → A.
- **Implicit Dependency (singleton).** Global state.
- **Snowflake Service.** Each service different stack.

### Project boundary tools

- **Nx (Nrwl).** Monorepo project graph + boundaries.
- **Turborepo (Vercel).** Monorepo caching + tasks.
- **Bazel (Google).** Hermetic builds + dependency graph.
- **Lerna.** JS monorepo.
- **Rush (Microsoft).** Monorepo manager.
- **pnpm workspaces.** Monorepo lite.

### Coupling metrics (Robert Martin)

- **Afferent Coupling (Ca).** Dependencies incoming.
- **Efferent Coupling (Ce).** Dependencies outgoing.
- **Instability (I = Ce / (Ca + Ce)).** 0 = stable, 1 = instable.
- **Abstractness (A).** % de abstract types.
- **Main Sequence (A + I = 1).** Distance from main sequence.
- **Coupling Between Objects (CBO — Chidamber & Kemerer).**
- **Response For Class (RFC).**
- **Lack of Cohesion in Methods (LCOM).**

### Coupling metrics tools

- **NDepend (.NET).** Static analysis with metrics.
- **SonarQube.** Multi-language.
- **ArchUnit (Java/Kotlin).** Tests for architecture.
- **ts-arch (TypeScript).** ArchUnit port.
- **archery (Python).** ArchUnit-style for Python.
- **EmbedDeps (Go).**
- **dependency-cruiser (JS).** JavaScript dependency analysis.
- **Madge (JS).** Module dependency graph.
- **JDepend (Java).** Package metrics.
- **Lattix.** Dependency Structure Matrix.
- **Structure101.** Architectural complexity.

### Architectural fitness functions

- **Building Evolutionary Architectures (Neal Ford, Rebecca Parsons, Patrick Kua).**
- **Atomic Fitness Function.** Single concern.
- **Holistic Fitness Function.** Multiple concerns.
- **ArchUnit (Java/Kotlin).** Fitness function library.
- **NDepend / SonarQube.** Static analysis.

### Cell-Based / Bulkhead patterns

- **Cell-Based Architecture (WSO2, AWS Cell-Based Pattern).** Bulkhead macro.
- **AWS Cell-Based Architecture.** Independent cells routed via thin router. AWS Builders Library.
- **WSO2 Cell-Based Reference.** Open-source approach.
- **Cell Partition Strategies.** Tenant-per-cell, geographic-per-cell, hybrid.
- **Inter-cell vs Intra-cell Coupling.** Intra-cell: tight OK; Inter-cell: minimal.
- **Cell Router (thin).** Minimal logic, just routing.
- **Bulkhead Pattern (Nygard, Release It!).**
- **Blast Radius Minimization.**

### Composable / MACH deep

- **MACH Alliance (Microservices + API-first + Cloud-native + Headless).** Industry consortium.
- **MACH Alliance Certified Vendors.** Commerce + Content (Commercetools, Contentful, Algolia, Vercel...).
- **Composable Maturity Model.** Maturity dimensions (Loosely Coupled / Independent Deployable / API-first / Headless / Cloud-native).
- **PBC Patterns.** Build vs Buy criteria.
- **Composable Architecture (Gartner).** Generalized beyond MACH.

### Project boundary tools deep

- **Nx (Nrwl).** Generators + executors + plugins + project graph + boundary rules + computation caching.
- **Nx Tags + Boundary Rules.** Enforce dependencies via tags em CI.
- **Turborepo (Vercel).** Remote caching + task pipelines. Lighter than Nx.
- **Bazel (Google).** Hermetic builds + dependency graph + multi-language + remote build cache.
- **Rush (Microsoft).** Monorepo manager + change tracking.
- **pnpm workspaces.** Minimal monorepo management.
- **Yarn workspaces.** Minimal alternativa.
- **npm workspaces.** Native minimal.
- **Moonrepo.** Modern monorepo tool.
- **Pants Build (Twitter origin).** Python + multi-language.
- **Lerna (deprecated).** Legacy monorepo tool.

### Fan-out + fan-in

- **Fan-out / Fan-in Pattern.** N producers / N consumers.
- **Scatter-Gather Pattern.**
- **Backpressure (Reactive Streams).**

### Coupling em diferentes paradigmas

- **Coupling em Event-Driven.** Async messaging > sync coupling. Schema evolution critico.
- **Coupling em FaaS / Serverless.** Per-function coupling minimal but cold-start tradeoffs.
- **Coupling em GraphQL Federation.** Federated subgraphs + supergraph composition (Apollo Federation, Open Federation, Hot Chocolate).
- **Coupling em Monorepos.** Compile-time vs runtime coupling. Project boundary tools.
- **Coupling em Microfrontends.** Module Federation (Webpack 5), Single-SPA, Piral.
- **Coupling em Edge.** Edge worker coupling minimal por execucao isolada.

### GraphQL Federation deep

- **Apollo Federation v1 / v2.** Original spec + improvements.
- **Open Federation.** Open standard alternative.
- **Hot Chocolate (.NET).** Federation impl.
- **Federation Subgraphs.** Per-domain GraphQL services.
- **Federation Supergraph.** Composed schema.
- **Federation Reference Resolvers.** Cross-subgraph entity references.

### Microfrontends

- **Module Federation (Webpack 5).** Runtime composition.
- **Single-SPA.** Multi-framework microfrontends.
- **Piral.** Modular microfrontends.
- **qiankun (Ant Design).** Microfrontends framework.
- **Microfrontend tradeoffs.** Independent deploy vs bundle size + runtime coupling.

---

## Vocabulario canonico (ubiquitous language da lente)

### Coupling theory

- **Coupling Types** (Content / Common / Control / Stamp / Data / Message / No).
- **Cohesion Types** (Coincidental / Logical / Temporal / Procedural / Communicational / Sequential / Functional).
- **Coupling Metrics** (Ca / Ce / I / A / CBO / RFC / LCOM).
- **Main Sequence (Martin).**

### Architecture patterns

- **Hexagonal / Ports and Adapters / Clean / Onion Architecture.**
- **Dependency Inversion Principle (DIP).**
- **Anti-Corruption Layer (ACL).**
- **Open Host Service (OHS).**
- **Published Language.**
- **Shared Kernel.**
- **Database-per-Service / Shared Database.**

### Microservices

- **Service Mesh / Sidecar.**
- **API Gateway / BFF.**
- **Strangler Fig / Branch by Abstraction.**
- **Feature Toggle.**
- **Circuit Breaker / Bulkhead / Saga.**
- **Cell-Based Architecture / Blast Radius.**

### Composable / MACH

- **MACH (Microservices / API-first / Cloud-native / Headless).**
- **PBC — Packaged Business Capability.**
- **Composable Architecture.**

### Project boundaries

- **Nx / Turborepo / Bazel / Lerna / Rush / pnpm workspaces.**
- **Project Graph.**
- **Boundary Rules / Tags.**

### Anti-patterns

- **Distributed Monolith.**
- **Chatty Interface.**
- **God Service.**
- **Bidirectional Coupling.**
- **Implicit Dependency / Singleton.**
- **Snowflake Service.**

### Fan-out / Fan-in

- **Fan-out / Fan-in / Scatter-Gather / Backpressure.**

### Coupling metrics expanded

- **Coupling Metrics Briand-Daly-Wust 1999.**
- **CBO / RFC / LCOM / Modularity Index / IFC (Henry-Kafura) / Connectivity / Dependency Density.**
- **Coupling Factor (CF) / Polymorphism Factor (PF) / Method Hiding Factor (MHF).**

### Coupling metrics tools

- **NDepend / SonarQube / ArchUnit / ts-arch / archery / EmbedDeps / dependency-cruiser / Madge / JDepend / Lattix / Structure101.**

### Service Mesh products

- **Istio / Linkerd2 / Consul Connect / AWS App Mesh / OSM / Kuma / Cilium Service Mesh.**
- **Istio components** (Envoy + istiod).
- **Ambient Mesh (Istio sidecar-less).**

### API Gateway tools

- **Kong / Apigee / AWS API Gateway / Azure API Management / NGINX / Tyk / KrakenD / Zuul (legacy).**

### BFF patterns

- **REST BFF / GraphQL BFF / gRPC BFF.**

### Refactoring patterns

- **Strangler Fig / Branch by Abstraction / Parallel Change / Expand-Contract / Database Refactoring Patterns Ambler.**

### Resilience patterns

- **Circuit Breaker / Bulkhead / Timeout / Retry+Backoff+Jitter / Rate Limiting / Throttling / Failover / Fallback / Graceful Degradation.**

### Composable / MACH

- **MACH (Microservices / API-first / Cloud-native / Headless).**
- **MACH Alliance Certified Vendors.**
- **PBC (Packaged Business Capability).**
- **Composable Maturity Model.**
- **Composable Architecture (Gartner).**

### Project boundary tools

- **Nx / Turborepo / Bazel / Rush / pnpm / Yarn / npm workspaces / Moonrepo / Pants Build / Lerna (deprecated).**

### Cell-Based deep

- **AWS Cell-Based / WSO2 Cell-Based / Cell Partition Strategies / Inter-cell vs Intra-cell Coupling / Cell Router.**

### GraphQL Federation

- **Apollo Federation v1/v2 / Open Federation / Hot Chocolate / Federation Subgraphs+Supergraph / Reference Resolvers.**

### Microfrontends

- **Module Federation (Webpack 5) / Single-SPA / Piral / qiankun.**

### Architecture variants

- **Vertical Slice Architecture (Bogard).**
- **Screaming Architecture (Martin).**
- **CUPID (Dan North).**
- **GRASP (Larman).**

### Fitness functions

- **Atomic / Holistic Fitness Function.**
- **ArchUnit / NDepend / SonarQube.**

---

## Praticas recomendadas

### Coupling discipline

- **Functional cohesion target.** Single well-defined responsibility.
- **Data coupling acceptable.** Pass minimal needed.
- **Message coupling preferred.** Async > sync entre services.
- **Content + Common + Control coupling = anti-pattern.** Eliminate.

### Architecture

- **Dependency Inversion sistemica em domain core.** Hexagonal / Clean / Onion.
- **Ports + Adapters em fronteira IO.** Pure core + thin adapters.
- **ACL em fronteira com vendor externo.** Always.
- **ACL em fronteira BC quando upstream evolui frequentemente.**

### Microservices

- **Database-per-Service mandatory.** Shared DB em microservices = distributed monolith.
- **Service Mesh em multi-service production.** Sidecar Istio/Linkerd selectivo OR sistemico.
- **BFF per surface (mobile / web / partner).** Avoid shared general-purpose API.
- **API Gateway para entry point unificado.**
- **Circuit Breaker em external deps.**
- **Bulkhead pattern para isolation.**

### MACH / Composable

- **PBC com contratos versionados.** Always.
- **ACL entre PBCs quando upstream evolui.**
- **OHS para PBC exposed to multiple consumers.**
- **Composable claim requires disciplina sistemica de contratos.**

### Project boundaries

- **Nx boundaries em monorepo (JS/TS).**
- **Bazel para hermetic multi-language.**
- **Tags + boundary rules em CI.**
- **Project graph visualization.**

### Metrics + fitness functions

- **Coupling metrics tracked (Ca / Ce / Instability).**
- **Main Sequence distance monitored.**
- **Fitness functions em CI (ArchUnit, NDepend, SonarQube).**

### Cell-Based

- **Cell-based para blast radius minimization em multi-tenant scale.**
- **Bulkhead em external deps.**

### Refactoring

- **Strangler Fig para legacy.**
- **Branch by Abstraction para gradual replacement.**
- **Parallel Change (Expand + Migrate + Contract) para schema changes.**
- **Feature toggles para gradual rollout (cross lens-09).**
- **Feature toggle sunset dates obrigatorias.**
- **Database Refactoring Patterns (Ambler) per change type.**

### Service Mesh

- **Service Mesh em multi-service production.** mTLS + observability + traffic management.
- **Istio para enterprise.**
- **Linkerd para simplicidade.**
- **Ambient Mesh (sidecar-less) em novos projetos.**
- **Service Mesh use cases identificados antes de adopt.**

### Microservices patterns

- **API Gateway pattern (Kong / Apigee / AWS API GW / etc).**
- **BFF per surface (REST / GraphQL / gRPC).**
- **GraphQL Federation em multi-team graph.**
- **Circuit Breaker + Bulkhead + Timeout sistemicos.**

### Cell-Based

- **AWS Cell-Based em multi-tenant scale.**
- **Cell partition strategy (tenant-per-cell preferida).**
- **Cell Router thin.**

### Coupling em paradigmas

- **Event-driven: schema evolution critico.**
- **FaaS: cold-start tradeoffs.**
- **GraphQL Federation: subgraph autonomy.**
- **Microfrontends: runtime coupling tradeoffs.**

### Coupling metrics

- **Coupling metrics tracked (Ca/Ce/I/A/Main Sequence).**
- **NDepend / SonarQube / ArchUnit em CI.**
- **Main Sequence distance monitored.**

---

## Anti-padroes

### Coupling

- **Content / Common / Control Coupling.** Stevens/Myers/Constantine worst.
- **Coincidental / Logical / Temporal Cohesion.** Stevens worst cohesion.

### Architecture

- **God Service (50+ endpoints).** Single responsibility violated.
- **Bidirectional coupling (A → B AND B → A).** Circular dependency.
- **Implicit dependency (singleton, global state).** Untestable + surprise.
- **Snowflake service (each different stack).** Operational nightmare.

### Microservices

- **Distributed Monolith.** Microservices com tight coupling = pior que monolito modular.
- **Shared Database multi-service write.** Microservices ilusorios.
- **Chatty interfaces (N+1 calls).** Latency + cost.
- **Service Mesh ausente em multi-service production.** mTLS missing.
- **Sync coupling em flows tolerantes a eventual consistency.**

### Composable / MACH

- **MACH claimed sem disciplina sistemica.** Hype.
- **Composable claim sem ACLs.** Distributed monolith dressed.
- **PBC sem contratos versionados.** Breaking changes silent.

### Project boundaries

- **Monorepo sem boundary rules.** Cross-project drift.
- **Tags ausentes.** Boundary enforcement impossivel.

### BFF / API Gateway

- **BFF unico shared entre surfaces.** Lowest common denominator.
- **API Gateway sem rate limiting.**

### Refactoring

- **Big-bang refactoring de legacy.** Risk alto.
- **Feature toggle nunca removido.** Technical debt.

### Metrics

- **Coupling metrics nao tracked.** Drift silencioso.

### Fan-out

- **Fan-out critico sem mitigation (cache / CB / broker buffer).** Cascade failure.
- **Backpressure ausente em high-throughput streams.**

### Service Mesh mismatch

- **Service Mesh adopted sem use case real.** Operational burden sem benefit.
- **Sidecar pattern em low-traffic services.** Overhead alto.
- **mTLS missing em production microservices.**
- **Istio sem reduce ao essential.** Configuration explosion.

### Refactoring mismatch

- **Strangler Fig sem ACL.** New BCs contaminados.
- **Branch by Abstraction sem feature toggle.** Long-lived branches.
- **Feature toggle nunca removido.** Technical debt.
- **Parallel Change sem todas 3 fases.** Migration incomplete.
- **Database Refactoring sem testing.** Production risk.

### Cell-Based mismatch

- **Cell-Based em scale baixa (<100 tenants).** Overkill.
- **Inter-cell coupling alto (cells nao independentes).** Fundamental violation.
- **Cell Router fat (com business logic).** Single point of failure.

### GraphQL Federation mismatch

- **Federation sem subgraph autonomy.** Voltou ao monolito GraphQL.
- **Reference resolvers tight coupled.** Difficult evolution.
- **Supergraph composition manual.** Deve ser automated.

### Microfrontends mismatch

- **Module Federation sem versioning.** Runtime breaking changes.
- **Single-SPA em produto small.** Overkill.
- **Microfrontends sem design system shared.** UI inconsistente.

### Coupling em paradigmas mismatch

- **Event-driven com schema sem registry.** Breaking changes silenciosos.
- **FaaS heavily coupled to specific provider.** Vendor lock-in.
- **GraphQL Federation subgraphs com same DB.** Database-per-Service violated.

---

## Gatilhos de deteccao

### Explicita

- **Coupling termos:** "coupling", "cohesion", "dependency", "tight coupling", "loose coupling", "DIP", "SOLID".
- **Hexagonal termos:** "ports and adapters", "hexagonal", "Clean Architecture", "Onion", "domain-centric".
- **DDD termos:** "ACL", "Anti-Corruption Layer", "OHS", "Open Host Service", "Published Language", "Shared Kernel", "Customer-Supplier".
- **Microservices termos:** "Database-per-Service", "Shared Database", "Service Mesh", "Istio", "Linkerd", "Consul Connect", "Sidecar", "BFF", "API Gateway".
- **Composable termos:** "MACH", "Composable", "PBC", "Packaged Business Capability".
- **Refactoring termos:** "Strangler Fig", "Branch by Abstraction", "Feature Toggle".
- **Boundaries termos:** "Nx", "Turborepo", "Bazel", "monorepo", "project graph", "boundary rules".
- **Metrics termos:** "Afferent", "Efferent", "Instability", "CBO", "RFC", "LCOM", "ArchUnit", "fitness function".
- **Cell termos:** "Cell-Based", "Bulkhead", "Blast Radius".

### Implicita

- **Briefing menciona "modularidade" / "isolacao":** boundary discipline.
- **Briefing menciona "microservices":** Database-per-Service + Service Mesh likely.
- **Briefing menciona "frontend e backend separados":** BFF.
- **Briefing menciona "headless" / "composable":** MACH.
- **Briefing menciona "legacy migration":** Strangler Fig.
- **Briefing menciona "blast radius" / "isolation":** Cell-Based / Bulkhead.
- **Briefing menciona "monorepo":** project boundary tools.

---

## Heuristicas finais

### Coupling

- **Functional cohesion target.**
- **Message > Sync coupling.**
- **Content/Common/Control = anti-pattern.**

### Architecture

- **DIP sistemica em domain core.**
- **ACL em vendor externo.**
- **Hexagonal pays dividends.**

### Microservices

- **Database-per-Service mandatory.**
- **Service Mesh em production.**
- **BFF per surface.**

### Composable

- **MACH requires disciplina sistemica.**
- **PBC com contratos versionados.**
- **Composable sem ACLs = distributed monolith dressed.**

### Boundaries

- **Nx > documentation.**
- **Tags + boundary rules em CI.**

### Metrics

- **Coupling metrics tracked.**
- **Main Sequence distance.**

### Cell-Based

- **Cell-based em multi-tenant scale.**
- **Bulkhead em external deps.**

### Refactoring

- **Strangler Fig > big-bang.**
- **Feature toggle com sunset date.**

---

## Conexao com lentes irmas

### Upstream

- **Lente 22 — Systems.** Topology macro → coupling decisions.
- **Lente 1 — Domain.** Bounded contexts → coupling boundaries. ACL/OHS/Published Language patterns.

### Downstream

- **Lente 12 — Integration.** API contracts + Service Mesh impl. **Termos:** ACL, OHS, Published Language, API Gateway.
- **Lente 18 — Evolution.** Strangler Fig + Branch by Abstraction. **Termos:** Strangler Fig, Branch by Abstraction.
- **Lente 17 — Observability.** Circuit Breaker metrics. **Termos:** Circuit Breaker, Bulkhead.

### Irmas Onda 3

- **Lente 3 — Data** (`lens-03-data`)
- **Lente 22 — Systems** (`lens-22-systems`)
- **Lente 27 — Teams** (`lens-27-teams`)

### Vocabulario compartilhado

- **ACL** — lens-01 (Context Map pattern), lens-14 (coupling impl). Convencao: pattern em lens-01; impl aqui.
- **Bounded Context** — lens-01 (canonical), lens-14 (coupling boundary), lens-22 (subsystem boundary). Convencao: canonizado em lens-01.
- **Database-per-Service** — lens-14 (coupling decision), lens-03 (data impl). Convencao: decision aqui; impl em lens-03.
- **Service Mesh / Sidecar** — lens-14 (coupling decision), lens-23 (platform impl). Convencao: decision aqui; impl em lens-23.
- **API Gateway** — lens-14 (pattern), lens-12 (impl). Convencao: pattern aqui; impl em lens-12.
- **BFF** — lens-14 (architecture pattern), lens-31 (multi-surface impl). Convencao: pattern aqui; impl em lens-31.
- **GraphQL Federation** — lens-14 (architecture), lens-12 (impl). Convencao: pattern aqui.
- **Strangler Fig** — lens-14 (pattern), lens-18 (evolution strategy). Convencao: pattern aqui; strategy em lens-18.
- **Branch by Abstraction** — lens-14 (pattern), lens-18 (evolution). Convencao: pattern aqui.
- **Feature Toggle** — lens-14 (architecture), lens-09 (variability), lens-18 (evolution). Convencao: pattern aqui; impl em lens-09.
- **Circuit Breaker / Bulkhead** — lens-14 (coupling pattern), lens-17 (observability metrics), lens-22 (resilience). Convencao: pattern aqui; metrics em lens-17.
- **Cell / Blast Radius** — lens-14 (canonical), lens-22 (resilience), lens-16 (risk mitigation). Convencao: canonical aqui.
- **Fitness Function** — lens-14 (canonical), lens-22 (evolutionary architecture), lens-25 (release engineering). Convencao: canonical aqui; impl em CI.
- **Hexagonal / Ports and Adapters** — lens-14 (canonical), lens-01 (cross domain). Convencao: pattern aqui.
- **Coupling Metrics (Ca/Ce/I/A)** — lens-14 (canonical), lens-25 (release engineering metrics). Convencao: canonical aqui.
- **MACH / Composable** — lens-14 (architecture style), lens-22 (topology), lens-23 (platform). Convencao: pattern aqui.
- **Microfrontends** — lens-14 (coupling decision), lens-31 (surfaces). Convencao: pattern aqui; impl em lens-31.
- **Cell-Based Architecture** — lens-14 (canonical), lens-22 (topology), lens-16 (risk mitigation). Convencao: pattern aqui.
- **Module Federation** — lens-14 (canonical), lens-31 (surfaces impl). Convencao: pattern aqui.

### Anti-padroes de fronteira

- **Modelar API impl tecnica aqui.** Pertence a lens-12.
- **Modelar topologia macro aqui.** Pertence a lens-22.
- **Modelar team boundaries aqui.** Pertence a lens-27.
- **Modelar evolution strategy aqui.** Pertence a lens-18.
- **Modelar platform infra concreto aqui.** Pertence a lens-23.

---

## Limites

- **API impl tecnica** — lens-12.
- **Topologia macro** — lens-22.
- **Team boundaries** — lens-27.
- **Evolution strategy** — lens-18.
- **Platform infra concreto** — lens-23.
- **Multi-surface BFF impl** — lens-31.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-14-coupling/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 14)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-14/`
- **Agente da lente:** `agents/modeling/wave-3/lens-14-coupling.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial. |
| 1.1.0 | 2026-05-28 | Re-materializacao com riqueza completa (taxonomy 25kB+). ~80 termos + 50 metodos/frameworks (Coupling Theory Stevens/Myers/Constantine 1974 7 levels, Cohesion 7 levels, SOLID, DIP foundation, Hexagonal Cockburn 2005, Onion Palermo 2008, Clean Robert Martin 2017, Domain-Centric, Context Map patterns Evans 7+1, Database-per-Service Richardson, Shared Database anti-pattern, Service Mesh Istio/Linkerd/Consul Connect/AWS App Mesh, Sidecar, API Gateway Newman, BFF Newman, Strangler Fig Fowler, Branch by Abstraction Humble, Feature Toggles Hodgson + Fowler, Circuit Breaker Hystrix/Resilience4j, Bulkhead, Saga, MACH Alliance, Composable Enterprise Gartner, PBC, Distributed Monolith, Chatty Interfaces, God Service, Bidirectional Coupling, Implicit Dependency, Snowflake Service, Nx Nrwl, Turborepo Vercel, Bazel Google, Lerna, Rush Microsoft, pnpm workspaces, Coupling Metrics Robert Martin Ca/Ce/I/A/Main Sequence, CBO/RFC/LCOM Chidamber-Kemerer, Building Evolutionary Architectures Ford-Parsons-Kua, Atomic + Holistic Fitness Functions, ArchUnit + NDepend + SonarQube, Cell-Based Architecture WSO2 + AWS, Bulkhead Pattern Nygard Release It!, Blast Radius, Fan-out/Fan-in, Scatter-Gather, Backpressure Reactive Streams). 18 praticas + 22 anti-padroes + 8 categorias heuristicas + 3 lentes downstream + 8 termos compartilhados + 5 anti-padroes de fronteira + 6 limites. |
