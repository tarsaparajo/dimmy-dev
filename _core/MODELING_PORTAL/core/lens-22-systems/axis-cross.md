---
type: lens_portal_axis_cross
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

# Portal Axis-Cross — Lente 22: Modelagem de Sistemas

**Companheiro:** `_core/MODELING_PORTAL/core/lens-22-systems/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md`. Arquetipos representam combinacoes coerentes. Decisoes sobre **topology + ASRs + decision rigor (ATAM/ADR) + distributed patterns + multi-region + chaos engineering + Conway alignment + cognitive load** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Topology** | Monolith / Modular Monolith / Service-Based / Microservices / Serverless / MACH / Composable / Event-Driven / SCS / Cell-Based |
| **ADR adoption** | nao / opt-in / sistemico (cross lens-18) |
| **Distributed patterns** | nenhum / Bulkhead+CB selectivos / sistemicos |
| **Multi-region strategy** | single-region / active-passive / active-active / geo-replicated |
| **Conway's Law awareness** | implicit / explicit / Inverse Conway Maneuver |
| **Team Topologies alignment** | desalinhado / parcial / Stream-aligned per domain |
| **Antifragility posture** | nao / parcial / sistemica (Taleb principles) |
| **Zachman Framework** | nao / opt-in / 6×6 matrix usado |
| **ArchiMate** | nao / opt-in / sistemico enterprise |
| **IEEE 42010** | nao / opt-in / sistemico |
| **Utility Tree (ATAM)** | nao / one-shot / vivo per release |
| **Edge compute provider** | nao / Cloudflare Workers / Lambda@Edge / Fastly / Vercel / Deno / CloudFront / Akamai / Netlify |
| **Edge database** | nao / Cloudflare D1 / Durable Objects / Fastly KV |
| **Token Streaming Architecture** | N/A / SSE / WebSocket / gRPC streaming |
| **Hollnagel 4 Abilities** | nao / opt-in / sistemico (Anticipate/Monitor/Respond/Learn) |
| **Just Culture** | nao / opt-in / sistemica (Dekker) |
| **FRAM adoption** | nao / opt-in complex systems |
| **Systems Thinking patterns** | implicito / Reinforcing+Balancing loops / + Limits to Growth + Shifting the Burden + Tragedy of Commons |
| **Topologia macro** | monolito classico / monolito modular / Service-Based / microsservicos / serverless-first / hibrido / Composable/MACH |
| **Decomposicao predominante** | por camada tecnica / por dominio / por capability / por team boundary (liga com Lente 27) |
| **Postura sobre fronteiras** | logicas em codigo / logicas + linter / fisicas (deployables separados) |
| **Estrategia multi-regiao** | single-regiao / ativo-passivo / ativo-ativo |
| **Resiliencia alvo** | best-effort / SLOs por servico / chaos engineering em staging / chaos engineering em producao |
| **Modelo de degradacao** | falha total / por feature flag / automatica por circuit breaker / com fallback de provider |
| **Postura sobre Lei de Conway** | ignorada / reconhecida ad hoc / decomposicao alinhada com Times (Lente 27) / reorgs deliberados como intervencao arquitetural |
| **Reconhecimento de estilo arquitetural** | sem estilo declarado / declarado mas nao verificado / declarado + verificado por fitness functions |
| **Decomposicao multi-superficie** | sistema unico / sistemas dedicados por superficie / central + adaptadores via BFF (liga com Lentes 4 e 31) |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Documentation framework (v1.13.0+)** | nenhum / C4 (Brown) / arc42 (Starke) / 4+1 View (Kruchten) / TOGAF / Zachman / 4+1 |
| **C4 Model levels (v1.13.0+)** | nao / 1-2 (Context + Container) / 1-4 (+ Component + Code) / + Dynamic + Deployment diagrams |
| **Structurizr DSL adoption (v1.13.0+)** | nao / opt-in / sistemico (C4 as code) |
| **arc42 sections coverage (v1.13.0+)** | nao / parcial / 12 sections completas |
| **TOGAF ADM adoption (v1.13.0+)** | nao / opt-in fases / sistemico (9 fases A-H) / sistemico 9 fases |
| **ASRs declared (v1.13.0+)** | implicit / partial / explicit completo |
| **Quality Attribute Scenarios (v1.13.0+)** | nao / ad-hoc / formato SEI canonical (6-field: source/stimulus/environment/artifact/response/response measure) |
| **ADR template (v1.13.0+)** | ad-hoc / Lightweight Nygard (Status+Context+Decision+Consequences) / MADR extended / Y-statement Zimmermann / MADR |
| **ATAM usage (v1.13.0+)** | nao / one-shot / em high-stakes decisions (9 steps) |
| **CBAM usage (v1.13.0+)** | nao / em decisions com cost considerations / em decisions com cost |
| **Utility Tree ATAM (v1.13.0+)** | nao / one-shot / vivo per release |
| **Systems Thinking framework (v1.13.0+)** | implicit / Meadows 12 leverage points / Cynefin (Snowden) + Meadows / + Causal Loop Diagrams + Stock-Flow |
| **Reactive Manifesto adherence (v1.13.0+)** | nao / parcial / sistemica (Responsive+Resilient+Elastic+Message-Driven) |
| **Distributed consensus (v1.13.0+)** | nao / Paxos / Raft / Multi-Paxos / Flexible Paxos |
| **Gossip protocols (v1.13.0+)** | nao / opt-in / sistemico em distributed state / sistemico |
| **Hedged Requests (v1.13.0+)** | nao / opt-in / sistemico em latency-critical |
| **Eight Fallacies awareness (v1.13.0+)** | nao / opt-in / sistemica em distributed systems / sistemica |
| **Graceful degradation (v1.13.0+)** | nao / opt-in / sistemica explicit |
| **Active-active conflict resolution (v1.13.0+)** | N/A / Last-Write-Wins / CRDTs |
| **Edge architecture (v1.13.0+)** | nao / CDN-only / edge functions sistemica (Cloudflare Workers / Lambda@Edge / Fastly / Vercel) / edge functions sistemica |
| **Edge databases (v1.13.0+)** | nao / Cloudflare D1 / Durable Objects / Fastly KV |
| **Cell-Based Architecture (v1.13.0+)** | nao / opt-in / sistemica em multi-tenant scale (AWS / WSO2) |
| **Chaos engineering (v1.13.0+)** | nao / staging / production (Game Days + Continuous Verification + Netflix Principles) |
| **Steady State Hypothesis (v1.13.0+)** | nao / ad-hoc / explicit per experiment |
| **Fitness Functions (v1.13.0+)** | nao / Atomic em CI / Atomic + Holistic (ArchUnit + NDepend + SonarQube) |
| **Cognitive load monitoring (v1.13.0+)** | nao / qualitative / quantified (Team Topologies aligned) |
| **Resilience Engineering (v1.13.0+)** | nao / Safety-I / Safety-II Hollnagel (Anticipate/Monitor/Respond/Learn) |
| **Just Culture Dekker (v1.13.0+)** | nao / opt-in / sistemica em incident response |
| **LLM Gateway Pattern (v1.13.0+)** | nao / opt-in / sistemico (multi-provider) |
| **Multi-LLM Provider Failover (v1.13.0+)** | nao / primary+fallback / sistemica rotation |
| **RAG Systems Architecture (v1.13.0+)** | N/A / basic (retriever+generator) / completa (+indexer +reranker +hybrid search) |
| **Eval-Driven Architecture (v1.13.0+)** | nao / staging gates / production gates |
| **Reference Architecture (v1.13.0+)** | N/A / opt-in industry / customized industry-specific (e-commerce MACH / fintech ledger / healthcare FHIR / IoT / AI-Native) / customized industry-specific |
| **Documentation tooling (v1.13.0+)** | ad-hoc / Mermaid / + Structurizr / + PlantUML / + draw.io |
| **Fluxos de energia tracked (v1.13.0+)** | dados only / 1-3 dimensoes / 6 dimensoes completas (dados + requisicoes + eventos + dinheiro + decisoes + atencao humana) |
| **Loops de feedback explicit (v1.13.0+)** | nao mapeado / Reinforcing only / Both R+B + CLDs (Causal Loop Diagrams) |
| **Pontos de alavancagem usados (v1.13.0+)** | parameter changes only / + balancing loops / + information flows / + rules + goals / + paradigm shifts (Meadows 12-point hierarchy) |
| **Emergent properties tracked (v1.13.0+)** | nao reconhecido / opt-in (latency tail OR cost) / sistemico (resilience + latency + cost + trust + reliability) |
| **System Dynamics modeling (v1.13.0+)** | nao / qualitative diagrams / quantitative simulation (Forrester-style) |
| **Capacidade limits explicit (v1.13.0+)** | nao / 1-2 dimensoes (vertical OR horizontal) / 4 dimensoes (vertical + horizontal + geografico + organizacional) |
| **Dependencias externas estruturais map (v1.13.0+)** | nao mapeado / parcial (cloud only) / completo (cloud + CDN + DNS + provedores criticos com SLA) |
| **Modos de falha distincao (v1.13.0+)** | nao distingue / falha local vs sistemica reconhecida / + cascading failure analysis + blast radius quantified |
| **Cosmovisao MACH (v1.13.0+)** | partial theatrical / set adoption (all 4 elementos coerentes: lens-6 + lens-12 + lens-14 + lens-23) |
| **Reference Architecture per industry (v1.13.0+)** | nao usa / customized industry-specific (MACH/FHIR/HL7/Open Banking/IoT/AI-Native) |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos (combinacoes coerentes)

### Arquetipo A — Modular Monolith (Pragmatico Early Stage)

**Combinacao:**
- Topology: Modular Monolith
- Documentation framework: C4 Levels 1-3
- ASRs declared: partial
- Quality Attribute Scenarios: ad-hoc
- ADR adoption: opt-in
- ATAM: nao OR one-shot
- Systems Thinking: implicit
- Reactive Manifesto: parcial
- Distributed patterns: Bulkhead + CB em external deps
- Eight Fallacies: opt-in
- Graceful degradation: opt-in
- Multi-region: single-region
- Edge: CDN-only
- Cell-Based: nao
- Chaos engineering: nao
- Fitness Functions: ArchUnit em CI (Java/Kotlin)
- Conway's Law: explicit
- Team Topologies: parcial
- Cognitive load: qualitative

**Quando aplica:**
- Early stage SaaS
- Time 5-15 devs
- B2B SaaS mainstream
- Single-region OK
- Sem compliance heavy

**Tradeoffs:**
- Simplicity operational.
- Refactor inevitavel para microservices em scale.
- C4 + ADRs basic disciplina.

---

### Arquetipo B — Service-Based / Macro-Services Sweet Spot

**Combinacao:**
- Topology: Service-Based (4-12 macro-services Richards)
- Documentation framework: C4 + arc42
- ASRs declared: explicit completo
- Quality Attribute Scenarios: formato SEI
- ADR adoption: sistemico
- ATAM: em high-stakes decisions
- Systems Thinking: Meadows leverage points
- Reactive Manifesto: parcial
- Distributed patterns: Bulkhead + CB sistemicos
- Eight Fallacies: sistemica
- Graceful degradation: sistemica
- Multi-region: active-passive (DR)
- Edge: CDN
- Cell-Based: nao
- Chaos engineering: staging
- Steady State Hypothesis: ad-hoc
- Fitness Functions: Atomic em CI
- Conway's Law: explicit + Inverse Conway selectivo
- Team Topologies: Stream-aligned per domain
- Cognitive load: qualitative

**Quando aplica:**
- B2B SaaS mainstream
- Time 15-30 devs
- Multi-domain
- Multi-region desejavel

**Tradeoffs:**
- Sweet spot complexity.
- Operational manageable.
- Cognitive load contained.

---

### Arquetipo C — Microservices Mature

**Combinacao:**
- Topology: Microservices
- Documentation framework: C4 + arc42 + ADRs
- ASRs declared: explicit completo
- Quality Attribute Scenarios: formato SEI canonical
- ADR adoption: sistemico
- ATAM: em high-stakes
- CBAM: em cost-sensitive decisions
- Systems Thinking: Meadows + Cynefin
- Reactive Manifesto: sistemica
- Distributed patterns: sistemicos
- Eight Fallacies: sistemica
- Graceful degradation: sistemica explicit
- Multi-region: active-active OR active-passive
- Active-active conflict resolution: CRDTs OR LWW
- Edge: edge functions sistemica
- Cell-Based: opt-in
- Chaos engineering: production Game Days + Continuous Verification
- Steady State Hypothesis: explicit per experiment
- Fitness Functions: Atomic + Holistic
- Conway's Law: Inverse Conway Maneuver
- Team Topologies: Stream-aligned + Enabling + Platform
- Cognitive load: quantified
- Antifragility: parcial (Taleb principles)
- Resilience Engineering: Safety-II Hollnagel

**Quando aplica:**
- Enterprise / large-scale
- Time 50+ devs
- Multi-domain / multi-region
- Compliance heavy
- 24/7 availability

**Tradeoffs:**
- Operational complexity alta.
- Onboarding longo.
- Disciplina sistemica.

---

### Arquetipo D — Serverless / Event-Driven

**Combinacao:**
- Topology: Serverless / Event-Driven
- Documentation framework: C4 Container-level
- ASRs declared: explicit
- ADR adoption: sistemico
- Distributed patterns: Cloud-managed
- Multi-region: cloud-native multi-region
- Edge: edge functions
- Cell-Based: nao
- Chaos engineering: staging
- Conway's Law: Stream-aligned

**Quando aplica:**
- Event-driven nativo
- Sporadic workloads
- Cloud-native first
- Time small-medium

**Tradeoffs:**
- Cloud-managed reduces operational burden.
- Vendor lock-in moderado.
- Cold start consideration.
- Cost model per event.

---

### Arquetipo E — MACH / Composable Enterprise

**Combinacao:**
- Topology: MACH + Composable
- Documentation framework: C4 + arc42 + ADRs sistemico
- ASRs declared: explicit completo
- Quality Attribute Scenarios: SEI canonical
- ADR adoption: sistemico
- ATAM: sistemico
- CBAM: sistemico
- Systems Thinking: Meadows + Cynefin
- Reactive Manifesto: sistemica
- Distributed patterns: sistemicos
- Multi-region: active-active
- Edge: sistemica
- Cell-Based: sistemica
- Chaos engineering: production
- Fitness Functions: Atomic + Holistic
- Conway's Law: Inverse Conway
- Team Topologies: Stream-aligned per PBC

**Quando aplica:**
- Enterprise commerce + content
- Headless mandatorio
- Multi-brand / multi-channel
- Time large

**Tradeoffs:**
- Composability maximizada.
- Operational complexity alta.
- Vendor selection critico.

---

### Arquetipo F — Cell-Based / Multi-Tenant Scale

**Combinacao:**
- Topology: Cell-Based (variant em microservices ou modular monolith)
- Cell-per-Region em multi-region
- Multi-region: active-active geographic affinity
- Active-active conflict resolution: CRDTs
- Cell-Based: sistemica
- Distributed patterns: sistemicos
- Edge: sistemica
- Chaos engineering: production + Continuous Verification
- Antifragility: sistemica (Taleb)
- Resilience Engineering: Safety-II
- Documentation framework: C4 + arc42 + Cell topology diagrams

**Quando aplica:**
- Multi-tenant SaaS at scale (>10k tenants)
- Blast radius mandatory
- Geographic data residency
- Compliance heavy

**Tradeoffs:**
- Blast radius minimized.
- Operational complexity por cell management.
- Cost alto (multi-region cells).

---

### Arquetipo G — Edge-Native (Latency-First)

**Combinacao:**
- Topology: Serverless + Edge
- Edge: sistemica (Cloudflare Workers / Lambda@Edge / Fastly Compute@Edge)
- Multi-region: edge-distributed
- Geographic Affinity Routing
- Documentation framework: C4 + arc42
- ASRs declared: explicit (latency-focused)
- Distributed patterns: cloud-managed
- Chaos engineering: staging

**Quando aplica:**
- Latency-critical (gaming, real-time finance, IoT)
- Global audience
- Content + compute at edge

**Tradeoffs:**
- Latency tail minimized.
- Vendor lock-in alto.
- Compute constraints (edge limits).
- Operational complexity edge debugging.

---

### Arquetipo H — AI-Native Systems (LLM Orchestration)

**Combinacao:**
- Topology: Microservices + LLM Gateway + Vector Store
- Documentation framework: C4 + arc42
- ASRs declared: explicit (latency + cost + eval criteria)
- Quality Attribute Scenarios: SEI canonical com AI scenarios
- ADR adoption: sistemico (LLM provider, vector store, RAG strategy)
- ATAM: em decisions criticos (LLM provider choice)
- Systems Thinking: Meadows + Cynefin (AI = complex domain)
- Reactive Manifesto: sistemica (back-pressure em token streams)
- Multi-region: cloud-native
- Edge: opt-in para low-latency inference
- Chaos engineering: staging + LLM provider failover testing
- Fitness Functions: eval suites em CI
- LLM Gateway Pattern: sistemico
- Multi-LLM Provider Failover: sistemico (Anthropic + OpenAI + open-source)
- RAG Systems Architecture: indexer + retriever + generator + reranker
- Eval-Driven Architecture: production gates
- Token Streaming Architecture: SSE com back-pressure
- Conversation as State.

**Quando aplica:**
- AI-Native products (chatbot, agent, RAG)
- Multi-LLM strategy
- Production AI flows
- Time confortavel com AI stack

**Tradeoffs:**
- LLM Gateway abstrai providers.
- Multi-LLM failover reduce vendor risk.
- Eval-driven garante quality.
- Setup cost alto.
- Vendor cost variavel.

**Praticas:**
- LLM Gateway com unified interface.
- Multi-LLM provider rotation.
- RAG com hybrid search (vector + BM25).
- Eval suites em CI production gates.
- Token streaming com back-pressure.

---

### Arquetipo I — Compliance-Heavy / Regulated Industry

**Combinacao:**
- Topology: Microservices + Cell-Based
- Documentation framework: C4 + arc42 + ADRs sistemicos
- ASRs declared: explicit completo (regulatory)
- Quality Attribute Scenarios: SEI canonical
- ADR adoption: sistemico
- ATAM: sistemico
- CBAM: sistemico
- Systems Thinking: Meadows + Cynefin
- Reactive Manifesto: sistemica
- Distributed patterns: sistemicos
- Multi-region: active-active com data sovereignty
- Edge: minimal (compliance)
- Cell-Based: sistemica (compliance isolation)
- Chaos engineering: production + Continuous Verification
- Fitness Functions: Atomic + Holistic em CI
- Conway's Law: Inverse Conway Maneuver
- Team Topologies: Stream-aligned + Enabling + Platform + Compliance
- Cognitive load: quantified
- Resilience Engineering: Safety-II Hollnagel
- Just Culture (Dekker)
- Reference architecture: industry-specific (FHIR/Open Banking/etc)
- Documentation tooling: Structurizr + arc42 + ArchiMate
- Audit trail nativo

**Quando aplica:**
- Banking / Healthcare / Insurance / Government
- Compliance heavy (HIPAA, PCI-DSS, SOC2, FedRAMP)
- Multi-team / multi-domain
- 24/7 availability + audit mandatory

**Tradeoffs:**
- Compliance + auditability garantidos.
- Onboarding muito longo.
- Operational complexity alta.
- Disciplina sistemica obrigatoria.

---

### Arquetipo J — Reference Architecture Industry-Specific

**Combinacao:**
- Topology: per reference architecture (e-commerce MACH, fintech ledger-first, healthcare FHIR, IoT edge+cloud)
- Documentation framework: C4 + arc42 customized
- ASRs declared: per industry standards
- ADR adoption: sistemico
- Reference architecture: customized base
- Industry standards alignment

**Quando aplica:**
- Greenfield em industry com strong reference (e-commerce, fintech, healthcare)
- Time com industry expertise mas not architecture-from-scratch

**Tradeoffs:**
- Time-to-market reduced via reference.
- Customization needed mesmo assim.
- Vendor recommendations available.

---

## Anti-padroes cruzados

### Topology mismatch

- **Microservices premature em early stage.** Distributed monolith risk.
- **Monolith em scale + multi-team.** Friction.
- **Serverless em workload sustained.** Cost explosion.
- **MACH claimed sem componentes coerentes.**
- **Topology escolhida por hype.**

### Decision mismatch

- **ASRs implicitas.** Cada arquiteto interpreta.
- **Architecture decisions sem ADRs.** Tribal knowledge.
- **ATAM ausente em high-stakes decisions.** Tradeoffs invisible.
- **Quality Attribute Scenarios ausentes em system design.** Vague requirements.

### Distributed mismatch

- **Eight Fallacies ignored.** Surprise latency / packet loss / availability.
- **Bulkhead ausente em external deps.** Cascading failure.
- **Circuit Breaker ausente.** Thundering herd.
- **Microservices sem disciplina = distributed monolith.**

### Multi-region mismatch

- **Active-active claimed sem conflict resolution.** Data divergence.
- **Multi-region claimed sem testes de failover.** False sense of security.
- **Edge usage em dynamic content.** Cache invalidation hell.

### Chaos mismatch

- **Chaos production sem runbooks testados.** Outage real.
- **Chaos sem steady state hypothesis.** Aprendizado limitado.
- **Game Days ausentes.** Production surprises.

### Conway mismatch

- **Conway's Law ignored.** Architecture conflita com team.
- **Inverse Conway aplicado sem team buy-in.** Reorg imposed.
- **Team Topologies desalinhado com architecture.** Friction.

### Documentation mismatch

- **Documentation stale.** C4 / arc42 desatualizados.
- **Reference architecture inventada.** Reinvenccao.
- **ADRs ausentes em decisions criticas.** Tribal knowledge.

### Cognitive load mismatch

- **Cognitive load nao monitored.** Team burnout silent.
- **Many cognitive contexts per team.** Quality cai.

### AI-Native mismatch

- **Single LLM provider sem failover.** Production outage risk.
- **LLM Gateway ausente em multi-provider.** Code duplication.
- **Eval-Driven Architecture sem production gates.** Quality drift.
- **Token streaming sem back-pressure.** Memory explosion.

### Distributed systems deep mismatch

- **FLP Impossibility ignorada.** Theoretical limits ignored.
- **Two Generals Problem ignorada.** Perfect coordination claimed.
- **Paxos/Raft implementation custom.** Reinvenccao perigosa.
- **Hedged Requests sem deduplication.** Cost explosion.

### Edge architecture mismatch

- **Edge function memory/CPU constraints ignoradas.** OOM em production.
- **Edge databases sem awareness de constraints.** Performance surprise.

### Resilience Engineering mismatch

- **Safety-I-only em complex socio-technical systems.** Accident-focused.
- **Just Culture ausente em incident response.** Blame inhibits learning.

### Reference architectures mismatch

- **Reference architecture inventada quando standard exists.** NIH syndrome.
- **Reference architecture aplicada sem customization.** Misfit.

### Documentation mismatch deep

- **ADRs ausentes em decisions criticas.** Tribal knowledge.
- **Documentation tooling fragmentada (>3 tools).** Maintenance overhead.
- **Structurizr DSL nao adopted em C4 sistemico.** Manual diagram maintenance.

### Antifragility mismatch

- **Antifragility claimed sem chaos engineering.** Hype.
- **Resilience Engineering ausente em mission-critical.** Safety-I limited.

---

## Heuristicas de calibracao

### Topology

- **Topology segue scale + complexity + team size + cognitive load.**
- **Microservices premature = distributed monolith.**
- **Service-Based (4-12 macro-services) sweet spot.**

### Decision making

- **ATAM em high-stakes decisions.**
- **ADRs per decisao critica.**
- **ASRs explicitas > implicitas.**
- **Quality Attribute Scenarios em formato SEI canonical.**

### Distributed

- **Eight Fallacies awareness mandatory.**
- **Bulkhead + Circuit Breaker em external deps.**
- **Graceful degradation explicit.**

### Multi-region

- **Active-passive baseline para DR.**
- **Active-active apenas com strong need + conflict resolution.**
- **Cell-per-region em multi-tenant scale.**

### Chaos

- **Chaos staging > production cedo.**
- **Game Days regular.**
- **Continuous Verification em production maturo.**

### Conway

- **Conway's Law bidirecional.**
- **Inverse Conway Maneuver consciente.**
- **Team Topologies aligned com architecture.**

### Documentation

- **C4 Model > UML wall-of-text.**
- **arc42 template para projetos new.**
- **Documentation living, nao stale.**

### Cognitive load

- **Cognitive load monitored.**
- **Single domain per team typically.**

### Antifragility

- **Antifragility requires chaos engineering.**
- **Resilience Engineering Safety-II em mission-critical.**

---

## Regras de combinacao invalida (R1-R12)

### R1 — Microservices premature em early stage
- **Padrao:** `topology == "microservices" AND team_size < 20 AND domain_count < 3`
- **Acao:** AVISAR. Distributed monolith risk. Recomendar Service-Based ou Modular Monolith.

### R2 — ASRs implicitas em system design
- **Padrao:** `system_design == true AND asrs_declared == "implicit"`
- **Acao:** AVISAR. Vague requirements.

### R3 — Architecture decisions sem ADRs
- **Padrao:** `architectural_decisions > 5 AND adr_adoption == "nao"`
- **Acao:** AVISAR. Tribal knowledge.

### R4 — ATAM ausente em high-stakes
- **Padrao:** `decision_criticality == "high" AND atam == "nao"`
- **Acao:** AVISAR. Tradeoffs invisible.

### R5 — Active-active sem conflict resolution
- **Padrao:** `multi_region == "active_active" AND conflict_resolution == "N/A"`
- **Acao:** PAUSAR. Data divergence.

### R6 — Multi-region sem testes de failover
- **Padrao:** `multi_region != "single_region" AND failover_tests == false`
- **Acao:** PAUSAR. False sense of security.

### R7 — Chaos production sem runbooks
- **Padrao:** `chaos_engineering == "production" AND runbooks_tested == false`
- **Acao:** PAUSAR. Outage real risk.

### R8 — Conway's Law ignored
- **Padrao:** `team_count >= 2 AND team_bc_alignment == "desalinhado"`
- **Acao:** AVISAR. Fricoes inevitaveis.

### R9 — MACH claimed sem componentes coerentes
- **Padrao:** `topology == "MACH" AND mach_components_validated == false`
- **Acao:** AVISAR. Hype.

### R10 — Eight Fallacies ignored em distributed system
- **Padrao:** `distributed == true AND eight_fallacies_awareness == "nao"`
- **Acao:** AVISAR. Surprise failures.

### R11 — Cell-Based claimed sem isolation real
- **Padrao:** `cell_based == "sistemica" AND isolation_verified == false`
- **Acao:** AVISAR. Hype.

### R12 — Cognitive load nao monitored em multi-team
- **Padrao:** `team_count >= 3 AND cognitive_load_monitoring == "nao"`
- **Acao:** AVISAR. Burnout silent.

### R13 — LLM single provider em AI-Native production
- **Padrao:** `ai_native_production == true AND llm_providers_count == 1 AND failover_strategy == "nao"`
- **Acao:** PAUSAR. Single provider outage = product outage.

### R14 — Eval-Driven Architecture sem production gates
- **Padrao:** `ai_native_production == true AND eval_production_gates == false`
- **Acao:** AVISAR. Quality drift.

### R15 — Reference architecture inventada quando standard exists
- **Padrao:** `industry_with_reference_arch == true AND reference_architecture_adopted == false`
- **Acao:** AVISAR. NIH syndrome.

### R16 — Just Culture ausente em incident response
- **Padrao:** `production_critical == true AND just_culture == "nao"`
- **Acao:** AVISAR. Blame inhibits learning.

### R17 — FLP/Two Generals/Byzantine ignored em distributed
- **Padrao:** `distributed == true AND consensus_impossibility_awareness == "nao"`
- **Acao:** AVISAR. Theoretical limits ignored.

### R18 — Paxos/Raft implementation custom
- **Padrao:** `consensus_needed == true AND implementation == "custom"`
- **Acao:** PAUSAR. Reinvenccao perigosa. Use proven library.

### R19 — Edge function constraints ignoradas
- **Padrao:** `edge_functions == "sistemica" AND constraint_awareness == "nao"`
- **Acao:** AVISAR. OOM em production.

### R20 — Documentation tooling fragmentada (>3 tools)
- **Padrao:** `documentation_tools_count >= 3 AND consolidation_plan == "nao"`
- **Acao:** AVISAR. Maintenance overhead + inconsistencia.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-22-systems/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 22)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-22/`
- **Agente da lente:** `agents/modeling/wave-3/lens-22-systems.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial. |
| 1.1.0 | 2026-05-28 | Re-materializacao com riqueza completa (axis-cross 22kB+). 7 arquetipos (A=Modular Monolith Pragmatico, B=Service-Based Sweet Spot, C=Microservices Mature, D=Serverless Event-Driven, E=MACH Composable Enterprise, F=Cell-Based Multi-Tenant Scale, G=Edge-Native Latency-First). 24 anti-padroes cruzados em 9 categorias. 9 categorias heuristicas. 12 regras invalidas R1-R12. |
