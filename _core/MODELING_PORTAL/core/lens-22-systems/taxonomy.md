---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 22
lens_slug: "systems"
lens_name: "Modelagem de Sistemas (Arquitetura de Referencia)"
wave: 3
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 22: Modelagem de Sistemas

**Tipo:** Documento canonico de lente.
**Consumidor primario:** agente `lens-22-systems`.
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-22-systems/axis-cross.md`.

---

## Filosofia

Esta lente modela **sistema integrado como artefato concreto** — fronteiras, subsystems, topologia, fluxos end-to-end, propriedades sistemicas (resiliencia, antifragilidade, elasticidade, degradacao graciosa, observability sistemica), pontos de alavancagem (Donella Meadows), Architecturally Significant Requirements (ASRs).

**Conceitos canonicos do framework adicionados (v1.13.0+) — expansao H+V:**

### Fronteiras do sistema

- **O que esta dentro, o que esta fora, o que atravessa.** System boundary definition canonica.
- **Boundary documentation pattern (C4 Level 1 + System Context):**
  - **Internal subsystems.** Owned by the team.
  - **External actors.** Users, admins, partners.
  - **External systems.** Vendors, third-party APIs, infrastructure.
  - **Boundary crossings.** Each boundary = explicit contract (API, event, file, etc.).
- **Trust boundary distincao.** Trusted vs Untrusted boundary (cross lens-16, lens-28).

### Fluxos criticos end-to-end

- **Cross multiple bounded contexts.** E.g., "Customer signs up → Account provisioned → Billing setup → Welcome email" atravessa 4 contextos.
- **E2E flow documentation pattern.** Sequence diagrams + timeline + SLA per step.
- **Critical Path Analysis.** Identify bottlenecks.
- **End-to-End Tracing.** Cross lens-17. OpenTelemetry traceparent ao longo do flow.
- **E2E Testing.** Cross lens-08. Smoke tests covering critical flows.

### Fluxos de energia do sistema (6 dimensoes canonicas)

- **Dados em nivel sistemico.** Bytes/records flowing.
- **Requisicoes.** HTTP requests / API calls / RPCs.
- **Eventos.** Async events.
- **Dinheiro.** Revenue + cost flows (cross lens-19).
- **Decisoes.** Human + automated decisions made by the system.
- **Atencao humana.** Operator attention, on-call paging, support tickets.
- **Each dimension precisa ser mapeada** para system architecture decisions.
- **Indicators per dimension.**
  - Dados: data throughput + storage growth rate.
  - Requisicoes: RPS + latency distributions.
  - Eventos: events/sec + lag.
  - Dinheiro: $ revenue/transaction + $ cost/transaction (cross lens-19).
  - Decisoes: decisions/min + automation rate.
  - Atencao humana: pages/week + tickets/week + on-call burden.

### Loops de feedback (Meadows + Systems Thinking)

- **Reforçadores (Reinforcing Loops, R).** Self-amplifying. Examples: viral growth, network effects, technical debt accumulation, performance degradation cycle.
- **Balanceadores (Balancing Loops, B).** Self-correcting. Examples: rate limiting, autoscaling, load shedding, circuit breaker.
- **Causal Loop Diagrams (CLDs).** Tool to visualize feedback loops.
- **Healthy systems have explicit balancing loops** for each reinforcing loop. Sem balanceadores, runaway dynamics.
- **Examples sistemicos:**
  - **R (reforçador):** More users → more load → more latency → more user complaints → more support tickets → more support cost → less budget for product → fewer features → fewer users... **Recovery loop missing!**
  - **B (balanceador):** Autoscaling: load increase → scale up → load distributed → load decrease → scale down.

### Efeitos emergentes

- **Definicao.** Propriedades do sistema que **nao existem em nenhuma parte isolada** — emergem da composicao.
- **Examples canonicos:**
  - **Resilience.** No single component "is resilient" — sistema resiliente emerge de patterns (bulkhead + circuit breaker + retry + fallback).
  - **Latency tail.** P99 latency emerge de cumulative latency across services.
  - **Cost.** Total cost emerge de unit costs × volumes per service.
  - **Trust.** User trust emerge de cumulative experience.
- **Implication:** Optimizing components individually nao garante system-level outcomes.
- **Tool:** System Dynamics modeling para simulate emergent behavior.

### Pontos de alavancagem (Meadows hierarchy)

- **12 Leverage Points (de menor para maior impact, contra-intuitive):**
  1. Parameters (constants).
  2. Buffers (sizes).
  3. Stock-flow structures.
  4. Delays.
  5. Balancing loops.
  6. Reinforcing loops.
  7. Information flows.
  8. Rules (incentives + constraints).
  9. Self-organization.
  10. Goals.
  11. Paradigm (mindset).
  12. Transcending paradigms.
- **Aplicacao em software:** Refactoring no nivel 12 (mindset shift) > nivel 1 (config change) em impact.

### Capacidade e limites de escala (4 dimensoes)

- **Vertical (scale up).** Maior CPU/RAM per node. Limites: tech ceiling + cost.
- **Horizontal (scale out).** Mais nodes. Limites: distribution complexity + consensus.
- **Geografico (multi-region).** Multiple regions. Limites: latency + consistency tradeoffs + cost.
- **Organizacional.** Team scale. Limites: cognitive load + coordination overhead. Cross lens-27.

### Dependencias externas estruturais

- **Cloud.** AWS/GCP/Azure provider lock-in considerations.
- **CDN.** Cloudflare/Fastly/Akamai dependency.
- **DNS.** Provider dependency (Route53/Cloudflare DNS/etc).
- **Provedores criticos.** Stripe (payment), Twilio (SMS), SendGrid (email), Auth0 (identity), etc.
- **Dependency analysis pattern.** Map external dependencies + impact analysis per outage + failover strategy per dependency.

### Modos de falha sistemica vs falhas locais

- **Falha local.** Single component down. Sistema continua funcionando (degraded).
- **Falha sistemica.** Sistema todo down OR core functionality lost.
- **Distincao critica.** Resilience patterns (bulkhead + isolation) convertem potential falha sistemica em falha local.
- **Cascading Failures.** Falha local → propaga → falha sistemica. Anti-pattern.
- **Blast Radius Analysis.** Cross lens-14, lens-16. Quantify potential damage per failure mode.
- **Resilience Engineering Hollnagel.** Cross lens-22 deep section.

### Arquitetura de Referencia como Norte Concreto

- **Definicao.** Reference architecture canonical de produto serve como **norte concreto** para as demais modelagens.
- **Function:** Single source of truth para C4 Level 1 + topology + key decisions.
- **Updates:** Versionada com ADRs (cross lens-18).
- **Reference architecture per industry:**
  - **E-commerce:** MACH stack.
  - **Fintech:** Ledger-first + event sourcing.
  - **Healthcare:** FHIR + HL7.
  - **IoT:** Edge + cloud + analytics tiers.
  - **AI-Native:** Model registry + serving + monitoring.

### MACH como conjunto, nao como escolha isolada

- **MACH (Microservices + API-first + Cloud-native + Headless).** 4 elementos.
- **Coerencia transversal mandatoria entre:**
  - **lens-6 (UI Macro headless).** Headless decoupling.
  - **lens-12 (Integracoes API-first).** API-first contracts.
  - **lens-14 (Acoplamento composable).** Composable architecture.
  - **lens-23 (Plataforma cloud-native).** Cloud-native infra.
- **Adopt as set OR not adopt.** Partial MACH = MACH theater.
- **MACH Alliance certified vendors.** Validate set adoption.

**Distincao fundamental:** lens-22 modela **macro topologia + propriedades emergentes**, distinto de lens-01 (conceptos bounded contexts) e lens-14 (dependencies micro). Systems Thinking holistico + ATAM tradeoffs. Fronteiras + tipos de subsystem + topology choice (monolith / modular monolith / service-based / microservices / serverless / MACH).

**Posicao:** Onda 3. **Predecessoras:** Lente 1 (bounded contexts emergentes). **Sucessoras:** Lente 14 (coupling), Lente 23 (platform infra), Lente 25 (release engineering), Lente 31 (multi-surface). **Fase 2 pos-Stack:** Sim (topologia concreta + cloud provider escolhidos pos-Stack).

---

## Metodos e frameworks aplicaveis

### Systems Thinking

- **Systems Thinking (Donella Meadows, "Thinking in Systems", 2008).** Stocks / Flows / Feedback Loops / Delays / Leverage Points.
- **12 Leverage Points (Meadows).** Hierarchy de pontos de intervencao (mindset → goals → rules → information flows → feedback delays → parameters).
- **System Dynamics (Jay Forrester, MIT).** Foundational discipline.
- **The Fifth Discipline (Peter Senge, 1990).** Learning organizations + systems thinking aplicado a business.
- **Causal Loop Diagrams.** Reinforcing (R) + Balancing (B) loops.
- **Stock and Flow Diagrams.** Quantitative system dynamics modeling.
- **Reinforcing vs Balancing Loops.** Self-amplifying vs self-correcting.
- **Limits to Growth Pattern (Meadows).** Growth + balancing factor.
- **Shifting the Burden Pattern.** Symptom relief vs root cause.
- **Tragedy of the Commons.** Shared resource overuse.
- **Cynefin Framework (Dave Snowden).** Simple / Complicated / Complex / Chaotic / Confused/Disorder.
- **Sociotechnical Systems Theory.** Trist & Bamforth, Tavistock Institute.
- **Soft Systems Methodology (Peter Checkland).**
- **Beer's Viable System Model (VSM).** Stafford Beer.

### Systems theory aplicada a software

- **System of Systems (Maier, 1998).** Operational independence + Managerial independence + Evolutionary development + Emergent behavior + Geographic distribution.
- **Reactive Manifesto.** Responsive / Resilient / Elastic / Message-Driven.
- **Antifragility (Nassim Taleb, "Antifragile" 2012).** Systems que melhoram sob stress.
- **Resilience Engineering (Erik Hollnagel).** Beyond reliability — capacity to absorb, adapt, recover.
- **Safety-II vs Safety-I (Hollnagel).** Operational success vs accident avoidance.

### Architecture documentation

- **C4 Model (Simon Brown).** Context / Containers / Components / Code. Documentation hierarquica.
- **C4 Diagram Types.** System Landscape / Container / Component / Code / Dynamic / Deployment.
- **Structurizr DSL (Brown).** C4 as code.
- **arc42 Template (Gernot Starke).** Documentation standard.
- **arc42 12 Standard Sections.** Introduction & Goals / Constraints / Context & Scope / Solution Strategy / Building Block View / Runtime View / Deployment View / Cross-cutting Concepts / Architecture Decisions / Quality Requirements / Risks and Technical Debt / Glossary.
- **4+1 View Model (Philippe Kruchten, 1995).** Logical / Process / Development / Physical / Scenarios.
- **TOGAF (The Open Group Architecture Framework).** Enterprise architecture framework.
- **TOGAF ADM (Architecture Development Method).** 9 phases (Preliminary, A: Architecture Vision, B: Business, C: Information Systems, D: Technology, E: Opportunities & Solutions, F: Migration Planning, G: Implementation Governance, H: Architecture Change Management).
- **Zachman Framework.** Enterprise architecture matrix 6×6.
- **Zachman 6 Perspectives × 6 Aspects.** Scope/Business/System/Technology/Component/Operations × What/How/Where/Who/When/Why.
- **UML (Unified Modeling Language).**
- **SysML (Systems Modeling Language).**
- **Reference Architecture.** Template per industry/domain.
- **IEEE 42010 (Systems and Software Engineering — Architecture Description).** Standard for architecture descriptions.
- **ArchiMate.** Open Group enterprise architecture modeling language.

### Architecture documentation tooling

- **Structurizr.** C4 as code + diagrams.
- **PlantUML.** Text-to-UML diagrams.
- **Mermaid.** Markdown-friendly diagrams.
- **draw.io / diagrams.net.** Visual editor.
- **Lucidchart.** Cloud diagramming.
- **Miro.** Collaborative whiteboard.
- **ArchiMate tools.** Archi, BiZZdesign, Sparx EA.
- **IcePanel.** C4 specialist.
- **Mermaid-CLI.** CI-friendly.

### Architectural decision making

- **Architecture Tradeoff Analysis Method (ATAM — SEI).** Tradeoff analysis canonical.
- **ATAM 9 Steps.** Present ATAM / Present business drivers / Present architecture / Identify architectural approaches / Generate quality attribute utility tree / Analyze architectural approaches / Brainstorm and prioritize scenarios / Reanalyze architectural approaches / Present results.
- **Cost Benefit Analysis Method (CBAM — SEI).** Economic decision analysis.
- **Attribute-Driven Design (ADD — SEI).** Design method driven by quality attributes.
- **Architecture Decision Records (ADRs — Michael Nygard, 2011).** Cross-reference lens-18.
- **Lightweight ADRs (Nygard).** Title + Status + Context + Decision + Consequences.
- **MADR (Markdown Any Decision Records).** Extended ADR template.
- **Y-statement (Olaf Zimmermann).** In context of X facing Y we decided for Z to achieve W accepting downside V.
- **Architecturally Significant Requirements (ASRs — SEI).** Vocabulary canonico.
- **Quality Attribute Scenarios (SEI).** Canonical format: source + stimulus + environment + artifact + response + response measure.
- **Architecture Risk Analysis.**
- **Utility Tree (ATAM).** Quality attributes prioritized hierarchically.

### Topology patterns

- **Monolith.** Single deployable.
- **Modular Monolith.** Single deployable + internal modules.
- **Service-Based Architecture (Mark Richards).** Macro-services 4-12. Entre monolith e microservices.
- **Microservices (Martin Fowler + James Lewis).** Fine-grained services.
- **Serverless / FaaS.** AWS Lambda, GCP Functions, Azure Functions.
- **MACH (Microservices + API-first + Cloud-native + Headless).** Cross-reference lens-14.
- **Composable Architecture.**
- **Event-Driven Architecture.** Cross-reference lens-11.
- **Self-Contained Systems (SCS).** Variant de microservices.
- **Cell-Based Architecture (WSO2, AWS).** Cross-reference lens-14.

### Distributed systems

- **CAP Theorem (Brewer).** Cross-reference lens-03.
- **PACELC Theorem (Abadi).** Cross-reference lens-03.
- **Eight Fallacies of Distributed Computing (Peter Deutsch, Sun, 1994).**
- **FLP Impossibility (Fischer, Lynch, Paterson, 1985).** Impossibility of consensus in async system with one faulty process.
- **Two Generals Problem.** Impossibility of perfect consensus over unreliable channel.
- **Byzantine Fault Tolerance.** Tolerance to arbitrary failures.
- **Paxos Consensus (Lamport).** Foundational consensus algorithm.
- **Raft Consensus (Ongaro & Ousterhout 2014).** Understandable alternative to Paxos.
- **Multi-Paxos / EPaxos / Flexible Paxos.**
- **Gossip Protocols.** Epidemic dissemination.
- **Distributed Systems Textbook Patterns (Tanenbaum).**
- **Reactive Manifesto.**
- **Bulkhead Pattern (Nygard).** Cross-reference lens-14, lens-16.
- **Circuit Breaker (Hystrix, Resilience4j).** Cross-reference lens-14, lens-17.
- **Retry with Exponential Backoff + Jitter.**
- **Timeout Pattern.**
- **Graceful Degradation.** Falha parcial > falha total.
- **Hedged Requests.** Send duplicate requests para reduce latency tail.

### Multi-region + edge

- **Multi-Region Patterns.** Active-Passive / Active-Active / Geo-Replicated.
- **Active-Passive (Cold/Warm/Hot standby).** Different RTOs.
- **Read Replicas + Single Leader.** Reads multi-region, writes single.
- **Edge Architecture.** CDN + edge functions.
- **Edge Compute Providers.** Cloudflare Workers / Lambda@Edge / Fastly Compute@Edge / Vercel Edge Functions / Deno Deploy / AWS CloudFront Functions / Akamai EdgeWorkers / Netlify Edge Functions.
- **Geographic Affinity Routing.**
- **Cell-per-Region.**
- **Active-Active Conflict Resolution (CRDTs, Last-Write-Wins).**
- **RPO/RTO Targets per Region.**
- **Data Sovereignty / Geo-Pinning.**

### Edge architecture deep

- **Edge function constraints.** Memory + CPU + cold-start limits per provider.
- **Edge databases.** Cloudflare D1 (SQLite), Cloudflare Durable Objects, Fastly KV.
- **Edge caching strategies.** Per-PoP cache, regional caching, tiered caching.
- **Origin shield.** CDN feature reducing origin load.
- **Stale-while-revalidate em edge.**
- **Edge ML inference.** ONNX, TensorFlow Lite em edge.

### Chaos engineering

- **Chaos Engineering (Netflix Principles).** Cross-reference lens-16.
- **Principles of Chaos (Netflix).** Build a hypothesis around steady state / vary real-world events / run experiments in production / automate experiments / minimize blast radius.
- **Chaos Monkey / Simian Army (Chaos Kong, Latency Monkey, Conformity Monkey, Doctor Monkey, Janitor Monkey, Security Monkey, 10-18 Monkey, Chaos Gorilla).**
- **Chaos Maturity Model.**
- **Chaos Engineering Tools.** Chaos Toolkit, Litmus (CNCF), Gremlin (commercial), ChaosMesh (CNCF), AWS Fault Injection Service, Azure Chaos Studio, Steadybit.
- **Game Days.** Planned chaos exercise.
- **Continuous Verification (Netflix).** Beyond manual game days.
- **Fault Injection.** Network / CPU / Memory / Disk / DNS / Time / Process.
- **Steady State Hypothesis.** Define before experiment.
- **Blast Radius Minimization (Chaos).** Start small, expand.

### Resilience Engineering deep

- **Hollnagel 4 Abilities** (Resilience Engineering 2006).
  - **Anticipate.** Detectar threats antes de manifestation.
  - **Monitor.** Observar current state.
  - **Respond.** Adaptar a events.
  - **Learn.** Aprender de experience.
- **Safety-I vs Safety-II (Hollnagel).** Reactive avoid-accidents vs proactive ensure-success.
- **Work-as-Imagined vs Work-as-Done.** Plan vs reality.
- **FRAM (Functional Resonance Analysis Method).** Hollnagel method para complex socio-technical systems.
- **Just Culture.** Sidney Dekker — culture sem blame.

### Evolutionary architecture

- **Building Evolutionary Architectures (Neal Ford, Rebecca Parsons, Patrick Kua).**
- **Fitness Functions (Ford).** Cross-reference lens-14.
- **Atomic + Holistic Fitness Functions.**

### Team Topologies (cross lens-27)

- **Team Topologies (Skelton & Pais, 2019).** Stream-aligned / Enabling / Complicated Subsystem / Platform team patterns.
- **Interaction Modes.** Collaboration / X-as-a-Service / Facilitating.
- **Conway's Law (Mel Conway, 1968).** Systems mirror communication structures.
- **Inverse Conway Maneuver.**

### Quality attributes

- **ISO/IEC 25010 (Quality Model).** 8 characteristics: Functional Suitability / Performance Efficiency / Compatibility / Usability / Reliability / Security / Maintainability / Portability.
- **NFRs Catalog (Bass, Clements, Kazman — "Software Architecture in Practice").**
- **Quality Attribute Workshop (QAW — SEI).**

### Modern architecture patterns

- **Backends for Frontends (BFF — Newman).** Cross-reference lens-14.
- **API Gateway.**
- **Sidecar Pattern.**
- **Service Mesh.** Cross-reference lens-14.
- **Saga Pattern.** Cross-reference lens-11, lens-13.
- **CQRS + Event Sourcing.** Cross-reference lens-11.
- **Strangler Fig (Fowler).** Cross-reference lens-14, lens-18.

### AI-Native system architectures

- **LLM Orchestration Topology.** LLM as service vs LLM embedded.
- **Agent-based Systems.** Agent + Tools + Memory + Orchestrator.
- **RAG Systems Architecture.** Indexer + Retriever + Generator + Reranker.
- **Multi-LLM Provider Failover.** Anthropic + OpenAI + open-source backups.
- **LLM Gateway Pattern.** Single endpoint multiple providers.
- **Conversation as State.** Per-conversation state machine.
- **Token Streaming Architecture.** SSE / WebSocket / gRPC streaming.
- **Eval-Driven Architecture.** Evals as production gates.
- **Vector Store + LLM topology.** Closely coupled vs decoupled.

### Reference Architectures per industry

- **E-commerce Reference Architecture.** Headless commerce (MACH) + product catalog + inventory + checkout + order + payment + fulfillment.
- **Fintech Reference Architecture.** Ledger + accounts + transactions + compliance + KYC + AML.
- **Healthcare Reference Architecture.** FHIR + HL7 + EHR + patient registry + clinical decision support.
- **IoT Reference Architecture.** Device + gateway + edge + cloud + analytics.
- **AI-Native Reference Architecture.** Model registry + serving + monitoring + evaluation.
- **SaaS B2B Reference Architecture.** Multi-tenant + RBAC + billing + analytics.
- **EdTech Reference Architecture.** LMS + content + assessment + analytics.

---

## Vocabulario canonico (ubiquitous language da lente)

### System theory

- **System / Subsystem / Boundary / Interface.**
- **Stock / Flow / Feedback Loop / Delay / Leverage Point** (Meadows).
- **Emergent Behavior.**
- **Antifragility (Taleb).**
- **Resilience (Hollnagel).**
- **Elasticity.**
- **Graceful Degradation.**
- **Cynefin Domain** (Simple / Complicated / Complex / Chaotic / Confused).

### Architecture

- **Architecture / Architecture Style / Architecture Pattern.**
- **Reference Architecture.**
- **Architectural Significant Requirement (ASR).**
- **Quality Attribute / Quality Attribute Scenario** (SEI canonical 6-field format).
- **Architecture Decision Record (ADR) / Y-statement / MADR.**
- **Utility Tree (ATAM).**
- **View / Viewpoint** (4+1, arc42).
- **C4 Level 1-4** (Context / Containers / Components / Code) + Dynamic + Deployment.
- **Structurizr DSL.**
- **arc42 12 sections.**
- **TOGAF ADM 9 phases.**
- **Zachman 6×6 matrix.**
- **ArchiMate.**
- **IEEE 42010.**

### Systems Thinking patterns

- **Stock / Flow / Feedback Loop / Delay / Leverage Point** (Meadows).
- **Reinforcing (R) / Balancing (B) Loops.**
- **Limits to Growth / Shifting the Burden / Tragedy of the Commons.**
- **Causal Loop Diagram.**
- **Beer's Viable System Model (VSM).**

### Decision making

- **ATAM 9 Steps.**
- **CBAM.**
- **ADD (Attribute-Driven Design).**
- **ADRs Lightweight (Nygard).**
- **MADR Template.**
- **Y-statement (Zimmermann).**
- **Utility Tree.**

### Distributed systems deep

- **CAP / PACELC.**
- **Eight Fallacies of Distributed Computing.**
- **FLP Impossibility.**
- **Two Generals Problem.**
- **Byzantine Fault Tolerance.**
- **Paxos / Multi-Paxos / EPaxos / Flexible Paxos / Raft.**
- **Gossip Protocols.**
- **Hedged Requests.**
- **Bulkhead / Circuit Breaker / Retry+Backoff / Timeout / Graceful Degradation.**

### Multi-region + edge

- **Multi-Region (Active-Passive Cold/Warm/Hot / Active-Active / Geo-Replicated).**
- **Read Replicas + Single Leader.**
- **Edge Compute Providers** (Cloudflare Workers / Lambda@Edge / Fastly / Vercel / Deno / CloudFront / Akamai / Netlify).
- **Edge Databases** (Cloudflare D1, Durable Objects, Fastly KV).
- **Geographic Affinity Routing.**
- **Cell-per-Region.**
- **Data Sovereignty / Geo-Pinning.**
- **RPO/RTO Targets per Region.**

### Chaos engineering

- **Chaos Experiment / Steady State Hypothesis.**
- **Principles of Chaos (Netflix).**
- **Chaos Maturity Model.**
- **Simian Army (Chaos Monkey + Latency Monkey + Conformity Monkey + Doctor Monkey + Janitor Monkey + Security Monkey + 10-18 Monkey + Chaos Gorilla).**
- **Chaos Tools** (Chaos Toolkit / Litmus / Gremlin / ChaosMesh / AWS FIS / Azure Chaos Studio).
- **Fault Injection** (Network / CPU / Memory / Disk / DNS / Time / Process).
- **Game Day.**
- **Continuous Verification.**

### Resilience Engineering

- **Hollnagel 4 Abilities** (Anticipate / Monitor / Respond / Learn).
- **Safety-I vs Safety-II.**
- **Work-as-Imagined vs Work-as-Done.**
- **FRAM (Functional Resonance Analysis Method).**
- **Just Culture (Dekker).**

### AI-Native systems

- **LLM Orchestration Topology.**
- **Agent-based Systems (Agent + Tools + Memory + Orchestrator).**
- **RAG Systems Architecture (Indexer + Retriever + Generator + Reranker).**
- **Multi-LLM Provider Failover.**
- **LLM Gateway Pattern.**
- **Token Streaming Architecture (SSE / WebSocket / gRPC streaming).**
- **Eval-Driven Architecture.**

### Reference Architectures

- **E-commerce / Fintech / Healthcare / IoT / AI-Native / SaaS B2B / EdTech.**

### Architecture documentation tooling

- **Structurizr / PlantUML / Mermaid / draw.io / Lucidchart / Miro / ArchiMate (Archi/BiZZdesign/Sparx) / IcePanel.**

### Topology

- **Topology** (Monolith / Modular Monolith / Service-Based / Microservices / Serverless / MACH / Composable / Event-Driven / SCS / Cell-Based).
- **Decomposition** (por camada / dominio / capability / team).
- **Logical Boundary / Physical Boundary / Deployable.**
- **Macro-service (Service-Based) / Micro-service.**

### Distributed

- **CAP / PACELC.**
- **Eight Fallacies of Distributed Computing.**
- **Bulkhead / Circuit Breaker / Retry+Backoff / Timeout.**

### Multi-region + edge

- **Multi-Region (Active-Passive / Active-Active).**
- **Edge / CDN / Edge Function.**
- **Geographic Affinity.**
- **Cell-per-Region.**

### Chaos engineering

- **Chaos Experiment / Steady State Hypothesis.**
- **Fault Injection.**
- **Game Day.**

### Evolutionary

- **Fitness Function** (Atomic / Holistic).
- **Inverse Conway Maneuver.**

### Team

- **Team Topology** (Stream-aligned / Enabling / Complicated Subsystem / Platform).
- **Interaction Mode** (Collaboration / X-as-a-Service / Facilitating).
- **Conway's Law.**

---

## Praticas recomendadas

### Documentation

- **C4 Model para documentation hierarquica.** Levels 1-4.
- **arc42 template para projetos new.**
- **4+1 Views para review com stakeholders diversos.**
- **ADRs para decisions criticos (cross lens-18).**

### ASR + Quality attributes

- **ASRs explicitas declaradas.** Sem ASRs, cada arquiteto interpreta.
- **Quality Attribute Scenarios em formato SEI canonical.**
- **Quality Attribute Workshop (QAW) em projetos new.**
- **ISO/IEC 25010 ou NFRs Catalog Bass-Clements-Kazman como referencia.**

### Decision making

- **ATAM em decisions high-stakes.** Tradeoff explicit.
- **ADRs documented per decisao critica.**
- **CBAM em decisions com cost considerations.**

### Topology

- **Topology segue scale + complexity + team size + cognitive load.**
- **Monolito modular > microservices em early stage.**
- **Service-Based (4-12 macro-services) sweet spot entre monolith e microservices.**
- **Microservices apenas com team >20 devs + multi-domain + scale.**
- **Serverless para event-driven + sporadic workloads.**
- **MACH em multi-channel commerce + headless.**

### Distributed systems

- **Eight Fallacies awareness mandatory.**
- **Bulkhead pattern em external deps.**
- **Circuit Breaker em external deps.**
- **Retry com exponential backoff + jitter.**
- **Timeout pattern sempre.**
- **Graceful degradation explicit.**

### Multi-region + edge

- **Multi-region active-passive baseline para DR.**
- **Active-active apenas com strong consistency need.**
- **Edge para latency-sensitive content delivery.**
- **Cell-per-region em multi-tenant scale.**

### Chaos engineering

- **Chaos staging antes de production.**
- **Game Days regular.**
- **Steady State Hypothesis declarada.**
- **Continuous Verification em production maturo.**

### Evolutionary

- **Fitness Functions em CI.**
- **Inverse Conway Maneuver consciente.**

### Cognitive load

- **Team Topologies aligned com architecture.** Cross-reference lens-27.
- **Stream-aligned team per domain typically.**
- **Cognitive load monitored.**

### Resilience Engineering

- **Hollnagel 4 Abilities (Anticipate/Monitor/Respond/Learn) em mission-critical.**
- **Safety-II Hollnagel em production-mature systems.**
- **Just Culture (Dekker) em incident response.**
- **FRAM em complex socio-technical systems.**

### Reference architectures

- **Reference Architecture per industry (e-commerce, fintech, healthcare, IoT, AI-Native, SaaS B2B).**
- **Customizar reference architecture vs reinventar.**

### AI-Native

- **LLM Gateway Pattern em multi-provider.**
- **RAG Systems Architecture explicit.**
- **Multi-LLM Provider Failover.**
- **Eval-Driven Architecture com production gates.**

### Documentation

- **C4 Model + Structurizr DSL em CI.**
- **arc42 12 sections em projetos new.**
- **Mermaid em markdown-friendly contexts.**

---

## Anti-padroes

### Topology mismatch

- **Microservices premature em early stage.** Distributed monolith risk.
- **Monolith em scale + multi-team.** Friction.
- **Serverless em workload sustained.** Cost explosion.
- **Topology escolhida por hype (microservices em produto small).**
- **MACH claimed sem componentes coerentes.**

### Distributed systems

- **Microservices sem disciplina = distributed monolith.**
- **Eight Fallacies ignored.** Latency surprise, packet loss surprise.
- **Bulkhead ausente em external deps.** Cascading failure.
- **Circuit Breaker ausente.** Thundering herd.

### Multi-region

- **Active-active claimed sem conflict resolution.** Data divergence.
- **Multi-region claimed sem testes de failover.** False sense of security.
- **Edge usage em content dynamic.** Cache invalidation hell.

### Chaos engineering

- **Chaos em production sem runbooks testados.** Outage real.
- **Chaos sem steady state hypothesis.** Aprendizado limitado.

### Decision making

- **ASRs implicitas.** Cada arquiteto interpreta.
- **Architecture decisions sem ADRs.** Tribal knowledge.
- **ATAM ausente em high-stakes decisions.** Tradeoffs invisible.

### Conway

- **Conway's Law ignored.** Architecture conflita com team.
- **Inverse Conway aplicado sem team buy-in.** Reorg imposed.

### Documentation

- **Documentation stale.** C4 / arc42 desatualizados.
- **Reference architecture inventada.** Reinvenccao.
- **ADRs ausentes em decisions criticas.** Tribal knowledge.
- **Y-statement format misturado com prose.** Inconsistencia.

### Distributed systems deep

- **FLP Impossibility ignorada.** Consensus em async system claimed sem awareness.
- **Two Generals Problem ignorada.** Perfect coordination claimed.
- **Paxos/Raft implementation custom.** Reinvenccao perigosa.
- **Hedged Requests sem deduplication.** Cost explosion.

### Edge architecture

- **Edge function memory/CPU constraints ignoradas.** OOM em production.
- **Edge databases sem awareness de constraints.** Performance surprise.
- **Origin shield ausente.** Origin overload.

### AI-Native

- **Single LLM provider sem failover.** Production outage risk.
- **LLM Gateway ausente em multi-provider.** Code duplication.
- **Eval-Driven Architecture sem production gates.** Quality drift.
- **Token streaming sem back-pressure.** Memory explosion.

### Resilience Engineering

- **Safety-I-only em complex socio-technical systems.** Accident-focused.
- **Just Culture ausente em incident response.** Blame inhibits learning.

### Reference architectures

- **Reference architecture inventada quando standard exists.** NIH syndrome.
- **Reference architecture aplicada sem customization.** Misfit.

---

## Gatilhos de deteccao

### Explicita

- **Systems Thinking termos:** "Systems Thinking", "Meadows", "stocks and flows", "feedback loops", "leverage points", "Cynefin".
- **Topology termos:** "monolith", "modular monolith", "Service-Based", "microservices", "serverless", "MACH", "Composable", "Cell-Based", "Self-Contained Systems".
- **Architecture documentation termos:** "C4 Model", "arc42", "TOGAF", "Zachman", "4+1 View", "reference architecture".
- **Decision termos:** "ATAM", "CBAM", "ADR", "ASR", "Quality Attribute Scenario", "QAW".
- **Distributed termos:** "Eight Fallacies", "Bulkhead", "Circuit Breaker", "graceful degradation", "antifragility".
- **Multi-region termos:** "multi-region", "active-passive", "active-active", "edge", "CDN", "geographic affinity".
- **Chaos termos:** "Chaos Engineering", "Chaos Monkey", "Game Day", "steady state hypothesis", "fault injection".
- **Evolutionary termos:** "Fitness Functions", "Inverse Conway Maneuver".
- **Resilience termos:** "Resilience Engineering", "Safety-II", "Hollnagel".

### Implicita

- **Briefing menciona "escala" / "scale":** topology decision (microservices? cell-based?).
- **Briefing menciona "multi-region" / "global":** multi-region patterns.
- **Briefing menciona "edge" / "low latency":** edge architecture.
- **Briefing menciona "resilience" / "fault tolerance":** Bulkhead + Circuit Breaker + Chaos.
- **Briefing menciona "cognitive load" / "team size":** Team Topologies + Conway.
- **Briefing menciona "compliance" / "audit":** ADRs + ATAM mandatory.
- **Briefing menciona "real-time":** event-driven + edge.

---

## Heuristicas finais

### Topology

- **Topology segue scale + complexity + team size + cognitive load.**
- **Microservices premature = distributed monolith.**
- **Service-Based (4-12 macro-services) sweet spot.**

### Decision making

- **ATAM em high-stakes decisions.**
- **ADRs per decisao critica.**
- **ASRs explicitas > implicitas.**

### Distributed

- **Eight Fallacies awareness mandatory.**
- **Bulkhead + Circuit Breaker em external deps.**
- **Graceful degradation explicit.**

### Multi-region

- **Active-passive baseline para DR.**
- **Active-active apenas com strong need.**
- **Cell-per-region em multi-tenant scale.**

### Chaos

- **Chaos staging > production cedo.**
- **Game Days regular.**
- **Continuous Verification em production maturo.**

### Conway

- **Conway's Law bidirecional.**
- **Inverse Conway Maneuver consciente.**

### Documentation

- **C4 Model > UML wall-of-text.**
- **arc42 template para projetos new.**
- **Documentation living, nao stale.**

### Cognitive load

- **Cognitive load monitored.**
- **Team Topologies aligned.**

---

## Conexao com lentes irmas

### Upstream

- **Lente 1 — Domain.** Bounded contexts emergentes → subsystems.

### Downstream

- **Lente 14 — Coupling.** Topology decisions inform coupling. **Termos:** Topology, Database-per-Service, Service Mesh.
- **Lente 23 — Platform.** Architecture inform infra. **Termos:** Topology, Multi-Region, Cell-Based.
- **Lente 25 — Release Engineering.** Topology inform deploy strategy. **Termos:** Topology, Deployable, Cell-Based.
- **Lente 31 — Surfaces.** Multi-surface topology. **Termos:** Topology, Edge.
- **Lente 27 — Teams.** Conway alignment. **Termos:** Conway's Law, Inverse Conway, Team Topology.
- **Lente 16 — Risks.** Architectural risks. **Termos:** Bulkhead, Cell-Based, Blast Radius.
- **Lente 17 — Observability.** Sistemic observability. **Termos:** Circuit Breaker metrics.

### Irmas Onda 3

- **Lente 3 — Data** (`lens-03-data`)
- **Lente 14 — Coupling** (`lens-14-coupling`)
- **Lente 27 — Teams** (`lens-27-teams`)

### Vocabulario compartilhado

- **Topology** — lens-22 (canonical), lens-14 (coupling impl), lens-23 (infra impl), lens-25 (release impl). Convencao: canonizado aqui.
- **Bounded Context** — lens-01 (canonical), lens-22 (subsystem). Convencao: canonizado em lens-01.
- **Conway's Law** — lens-22 (architecture impact), lens-27 (team impact). Convencao: pattern aqui; team impl em lens-27.
- **Cell / Bulkhead** — lens-22 (architecture pattern), lens-14 (coupling pattern), lens-16 (risk mitigation). Convencao: pattern aqui.
- **Chaos** — lens-22 (architecture practice), lens-16 (risk mitigation). Convencao: practice aqui.
- **Edge** — lens-22 (architecture), lens-31 (multi-surface impl). Convencao: pattern aqui.
- **Multi-Region** — lens-22 (architecture), lens-23 (platform impl), lens-03 (data replication). Convencao: pattern aqui.
- **ADR / ASR / Quality Attribute** — lens-22 (canonical), lens-18 (ADRs evolution). Convencao: canonizado aqui; evolution em lens-18.
- **C4 Model / arc42 / 4+1 / TOGAF / Zachman** — lens-22 (canonical), lens-18 (evolution). Convencao: standards aqui.
- **Fitness Functions** — lens-22 (evolutionary architecture), lens-14 (coupling impl), lens-25 (release impl). Convencao: pattern aqui.
- **Hollnagel 4 Abilities (Anticipate/Monitor/Respond/Learn)** — lens-22 (canonical), lens-16 (risks), lens-17 (observability), lens-30 (support). Convencao: canonical aqui.
- **Safety-II** — lens-22 (canonical), lens-30 (support practices). Convencao: canonical aqui.
- **Chaos Engineering** — lens-22 (practice), lens-16 (risk mitigation), lens-25 (release engineering). Convencao: practice aqui.
- **CAP / PACELC** — lens-22 (system-level), lens-03 (data-level). Convencao: pattern aqui; data impl em lens-03.
- **Eight Fallacies of Distributed Computing** — lens-22 (canonical), lens-14 (coupling impl), lens-12 (integration impl). Convencao: awareness aqui.
- **Paxos / Raft** — lens-22 (canonical), lens-03 (DB-level impl). Convencao: pattern aqui.
- **LLM Gateway / Multi-LLM Failover** — lens-22 (architecture), lens-21 (Harness AI impl). Convencao: pattern aqui.
- **RAG Systems Architecture** — lens-22 (topology), lens-21 (Harness AI). Convencao: topology aqui; impl em lens-21.
- **Reference Architecture** — lens-22 (canonical), all downstream lenses (instantiation). Convencao: pattern aqui.
- **Cognitive Load Monitoring** — lens-22 (system-level), lens-27 (team-level). Convencao: pattern aqui.

### Anti-padroes de fronteira

- **Modelar coupling impl aqui.** Pertence a lens-14.
- **Modelar platform infra concreto aqui.** Pertence a lens-23.
- **Modelar release strategy aqui.** Pertence a lens-25.
- **Modelar team boundaries aqui.** Pertence a lens-27.
- **Modelar multi-surface impl aqui.** Pertence a lens-31.

---

## Limites

- **Coupling impl** — lens-14.
- **Platform infra concreta** — lens-23.
- **Release engineering** — lens-25.
- **Multi-surface impl** — lens-31.
- **Team structure detalhada** — lens-27.
- **Stack tech concreta** — Stack Gate.
- **Observability impl** — lens-17.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-22-systems/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 22)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-22/`
- **Agente da lente:** `agents/modeling/wave-3/lens-22-systems.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial. |
| 1.1.0 | 2026-05-28 | Re-materializacao com riqueza completa (taxonomy 25kB+). ~80 termos + 50 metodos/frameworks (Systems Thinking Meadows 2008, 12 Leverage Points Meadows, System Dynamics Forrester MIT, Cynefin Snowden, Sociotechnical Trist-Bamforth, Soft Systems Methodology Checkland, System of Systems Maier 1998, Reactive Manifesto, Antifragility Taleb 2012, Resilience Engineering Hollnagel, Safety-II vs Safety-I, C4 Brown, arc42 Starke, 4+1 Kruchten 1995, TOGAF, Zachman, UML, SysML, Reference Architecture, ATAM SEI, CBAM SEI, ADRs Nygard, ASRs SEI, Quality Attribute Scenarios SEI canonical format, Architecture Risk Analysis, Monolith, Modular Monolith, Service-Based Richards macro 4-12, Microservices Fowler-Lewis, Serverless/FaaS, MACH, Composable, Event-Driven, Self-Contained Systems, Cell-Based WSO2+AWS, CAP Brewer, PACELC Abadi, Eight Fallacies Deutsch Sun 1994, Bulkhead Nygard, Circuit Breaker Hystrix/Resilience4j, Retry + Exponential Backoff + Jitter, Timeout, Graceful Degradation, Multi-Region Active-Passive/Active-Active/Geo-Replicated, Edge CDN + edge functions Cloudflare Workers/Fastly/Lambda@Edge, Geographic Affinity Routing, Cell-per-Region, Active-Active Conflict Resolution CRDTs/LWW, Chaos Engineering Netflix Principles, Chaos Monkey/Simian Army, Game Days, Continuous Verification Netflix, Fault Injection, Steady State Hypothesis, Building Evolutionary Architectures Ford-Parsons-Kua, Atomic + Holistic Fitness Functions, Team Topologies Skelton-Pais, Interaction Modes, Conway's Law Conway 1968, Inverse Conway Maneuver, ISO/IEC 25010 8 characteristics, NFRs Catalog Bass-Clements-Kazman, Quality Attribute Workshop QAW SEI, BFF Newman, API Gateway, Sidecar, Service Mesh, Saga, CQRS+Event Sourcing, Strangler Fig Fowler). 18 praticas + 16 anti-padroes + 8 categorias heuristicas + 7 lentes downstream + 8 termos compartilhados + 5 anti-padroes de fronteira + 7 limites. |
