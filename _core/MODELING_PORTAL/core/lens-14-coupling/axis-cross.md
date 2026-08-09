---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 14
lens_slug: "coupling"
lens_name: "Modelagem de Acoplamento"
wave: 3
portal_version: "1.2.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 14: Modelagem de Acoplamento

**Companheiro:** `_core/MODELING_PORTAL/core/lens-14-coupling/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md`. Arquetipos representam combinacoes coerentes. Decisoes sobre **coupling discipline (functional cohesion vs anti-patterns) + Hexagonal adoption + ACL + Database-per-Service + Composable/MACH + Service Mesh + BFF strategy + project boundaries + metrics + Cell-Based + Refactoring patterns** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Tipos monitorados** | estrutural / +temporal / +dado / +deploy / completo |
| **Coupling target** | minimize content/common/control / message-coupled / functional-cohesion sistemica |
| **Shared database posture** | proibida / aceita em monolito modular / aceita com contratos formais |
| **Dependency Inversion** | nao / fronteiras criticas / sistemica (Hexagonal/Clean/Onion) |
| **Hexagonal adoption** | nao / parcial domain core / sistemica |
| **Anti-Corruption Layer** | nao / em integracoes externas / em todas fronteiras BC |
| **OHS adoption** | nao / em PBC exposed / sistemica |
| **Published Language** | nao / em integration boundaries / sistemica em events+APIs |
| **Postura Composable / MACH** | nao / parcial / sistemica MACH |
| **PBC contracts versioning** | nao / ad-hoc / semver sistemico |
| **Sidecar pattern** | nao / mesh proxy / mesh + observability + security |
| **API Gateway** | nao / single gateway / per-domain gateways |
| **Governanca fronteiras** | sem / linter / project boundaries (Nx) / regras formais em CI / linter de imports |
| **Project boundary tools** | nenhum / Nx / Turborepo / Bazel / pnpm workspaces |
| **Fan-out critico** | sem mitigacao / cache+CB / broker buffer / read replicas |
| **Distributed monolith posture** | aceita / evitada / detectada via blast radius |
| **Fitness Functions** | nao / ArchUnit / + NDepend + SonarQube + CI |
| **Cell-Based Architecture** | nao / opt-in / sistemica em multi-tenant scale |
| **Bulkhead pattern** | nao / em external deps / sistemico |
| **Blast Radius minimization** | nao consciente / per-feature / sistemica |
| **Strangler Fig** | nao usa / em legacy migration / sistemico em refactoring |
| **Feature Toggle posture** | nao / opt-in / sistemico com sunset dates |
| **Circuit Breaker usage** | nao / external deps / sistemico |
| **Fitness Functions ci** | nao / opt-in / Atomic / + Holistic |
| **Tipos de acoplamento monitorados** | apenas estrutural / + temporal / + dado / + deploy / completo (todos rastreados) |
| **Postura sobre shared database** | proibida / aceita em monolito modular / aceita com contratos formais |
| **Estrategia de Dependency Inversion** | nao aplicada / em fronteiras criticas / sistemicamente (Hexagonal/Clean) |
| **Estrategia de anti-corruption layer** | nao / em integracoes externas apenas / em todas as fronteiras (liga com Lente 1) |
| **Estrategia para fan-out critico** | sem mitigacao / cache + circuit breaker / broker como buffer / read replicas dedicadas |
| **Postura sobre distributed monolith** | aceita por necessidade / evitada como anti-pattern / detectada por analise de blast radius |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Coupling Metrics (v1.13.0+)** | nao / Ca+Ce / + Instability + Abstractness + Main Sequence |
| **Service Mesh strategy (v1.13.0+)** | nao / sidecar selectivo / sistemico (Istio/Linkerd) |
| **BFF strategy (v1.13.0+)** | nao / BFF unico shared / BFF per surface |
| **SOLID alternatives (v1.13.0+)** | SOLID puro / CUPID (Dan North) / GRASP (Larman) / mix / SOLID / CUPID Dan North / GRASP Larman |
| **Architecture variant (v1.13.0+)** | Hexagonal (Cockburn) / Onion (Palermo) / Clean (Martin) / Vertical Slice (Bogard) / Screaming (Martin) / Screaming Martin |
| **Service Mesh product (v1.13.0+)** | nao / Istio / Linkerd2 / Consul Connect / AWS App Mesh / OSM / Kuma / Cilium Service Mesh / Cilium |
| **Service Mesh mode (v1.13.0+)** | sidecar / Ambient Mesh sidecar-less |
| **Service Mesh use cases (v1.13.0+)** | nao defined / mTLS-only / + observability / + traffic management / + policy / completo |
| **API Gateway type (v1.13.0+)** | nao / REST / GraphQL / gRPC / Federated |
| **API Gateway tool (v1.13.0+)** | nao / Kong / Apigee / AWS API GW / Azure API Mgmt / NGINX / Tyk / KrakenD |
| **BFF type (v1.13.0+)** | nao / REST / GraphQL / gRPC |
| **GraphQL Federation (v1.13.0+)** | nao / Apollo v1 / Open Federation / Hot Chocolate (.NET) |
| **Refactoring patterns (v1.13.0+)** | ad-hoc / Strangler Fig (Fowler) / Branch by Abstraction (Humble) / Parallel Change (Visser) / Expand-Contract |
| **Database Refactoring (v1.13.0+)** | ad-hoc / Ambler patterns / online tools (gh-ost / pt-osc) / online tools (gh-ost) |
| **Feature Toggle sunset enforcement (v1.13.0+)** | nao / opt-in / sistemico com auto-cleanup |
| **Coupling metrics tool (v1.13.0+)** | nenhum / NDepend / SonarQube / ArchUnit / ts-arch / dependency-cruiser / Madge |
| **Cell partition strategy (v1.13.0+)** | nao / tenant-per-cell / geographic-per-cell / hybrid |
| **Cell Router (v1.13.0+)** | nao / thin (minimal logic) / fat (anti) |
| **Microfrontends (v1.13.0+)** | nao / Module Federation Webpack 5 / Single-SPA / Piral / qiankun (Ant Design) |
| **Microfrontend versioning (v1.13.0+)** | N/A / semver runtime / contract-versioned |
| **Resilience patterns (v1.13.0+)** | Circuit Breaker only / + Bulkhead + Timeout + Retry+Backoff / + Rate Limiting + Throttling + Fallback + Graceful Degradation |
| **Project boundary tool (v1.13.0+)** | nenhum / Nx (Nrwl) / Turborepo (Vercel) / Bazel (Google) / Rush (Microsoft) / Moonrepo / pnpm/yarn/npm workspaces |
| **MACH Alliance certification (v1.13.0+)** | nao / partial / certified vendors |
| **Composable Maturity (v1.13.0+)** | nao / parcial / completa (5 dimensions MACH: Loosely Coupled / Independent Deployable / API-first / Headless / Cloud-native) / completa (5 dimensions MACH) |
| **Direcionalidade verification (v1.13.0+)** | manual / ADG enforced via linter (ArchUnit/ts-arch/dependency-cruiser/Madge) / + Stable Dependencies Principle + Stable Abstractions Principle automated |
| **DI sistemico maturity (v1.13.0+)** | local em testability / per fronteira critica / sistemica Hexagonal/Clean (domain core agnostic) |
| **Deploy-coupled detection (v1.13.0+)** | nao testado / opt-in canary / sistemico em CI |
| **Dado-coupled detection (v1.13.0+)** | nao / schema migrations testadas / + Database-per-Service mandatory + ACL |
| **Release-coupled detection (v1.13.0+)** | nao / feature toggles para decouple / Backward Compatibility N versions |
| **Promessa de substituibilidade test (v1.13.0+)** | theatrical (claim only) / real verified (ACL pre-existent + contracts versioned + tested swap path) |
| **Per-PBC Fallback Pattern (v1.13.0+)** | nao / cache stale-while-revalidate / default response / degraded mode / provider failover / queue+retry |
| **Per-PBC SLA monitoring (v1.13.0+)** | nao / opt-in / sistemico (vendor SLA tracked + alerts) |
| **Vendor change tracking (v1.13.0+)** | nao / opt-in (release notes monitoring) / sistemico (vendor change → impact analysis automated) |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Upstream / Downstream

### Upstream

| Fonte | O que esta lente precisa dela | Se faltar |
|-------|-------------------------------|-----------|
| `lens-01-domain` (Onda 2) | os bounded contexts — sao eles que esta lente acopla ou desacopla | **adiar**: sem fronteira de dominio, "acoplamento" nao tem unidade de medida |
| `lens-11-events` (Onda 2) | as relacoes assincronas ja decididas (um evento e uma aresta de acoplamento que nao aparece na chamada) | modelar minimo e revisitar |
| `lens-22-systems` (Onda 3, irma) | a topologia; decidida na mesma onda, ver as conexoes F3 abaixo | modelar em conjunto |
| `gate:architecture` | estilo e topologia congelados (a Onda 3 so roda com o gate fechado) | bloqueado por gate |

### Downstream

| Consumidor | O que consome | Efeito de mudanca aqui |
|------------|---------------|------------------------|
| `lens-12-integrations` (Onda 4) | as fronteiras que viram contrato de API | re-modelar os contratos das fronteiras alteradas |
| `lens-27-teams` (Onda 3, irma) | o mapa de acoplamento; Conway vale nos dois sentidos | revisar ownership |
| `lens-25-release` (Onda 7) | o blast radius que decide se o deploy e independente | revisar estrategia de release |
| `lens-08-tests` (Onda 8) | as fronteiras que viram contract testing | revisar cobertura de contrato |

---

## Arquetipos canonicos (combinacoes coerentes)

### Arquetipo A — Monolito Modular

**Combinacao:**
- Tipos monitorados: estrutural + temporal
- Coupling target: minimize content/common/control
- Shared database: aceita
- Dependency Inversion: fronteiras criticas
- Hexagonal: parcial domain core
- ACL: em integracoes externas
- Postura Composable: nao
- Service Mesh: nao
- BFF: nao OR BFF unico
- Governanca fronteiras: linter
- Project boundary tools: Nx
- Coupling Metrics: nao
- Cell-Based: nao
- Distributed monolith posture: N/A (single deployable)
- Strangler Fig: nao usa
- Feature Toggle: opt-in
- Circuit Breaker: external deps

**Quando aplica:**
- Monolito modular early stage
- B2B SaaS pequeno-medio
- Time 5-15 devs
- Single deployable

**Tradeoffs:**
- Operacao simples (single deployable).
- Refactor caro quando microservices chegar.
- Shared database aceito porque coupling internal.
- Boundaries via Nx mantem modularity.

---

### Arquetipo B — Microservices Disciplined

**Combinacao:**
- Tipos monitorados: completo
- Coupling target: message-coupled + functional cohesion
- Shared database: proibida (Database-per-Service)
- Dependency Inversion: sistemica (Hexagonal)
- Hexagonal: sistemica
- ACL: em todas fronteiras BC
- OHS: em selected services
- Published Language: em integration boundaries
- Postura Composable: parcial
- Service Mesh: sidecar selectivo (mTLS + observability)
- API Gateway: single gateway
- BFF: per surface (web / mobile / partner)
- Governanca fronteiras: regras formais em CI
- Project boundary tools: Nx OR Bazel
- Coupling Metrics: Ca+Ce + Instability
- Fitness Functions: ArchUnit
- Cell-Based: nao
- Distributed monolith posture: evitada
- Strangler Fig: em legacy migration
- Feature Toggle: opt-in com sunset
- Circuit Breaker: sistemico
- Bulkhead: external deps
- Fan-out critico: cache+CB

**Quando aplica:**
- Microservices mainstream
- Time 20+ devs
- Multi-team
- Multi-deployable

**Tradeoffs:**
- Database-per-Service mandatory.
- Service Mesh adds operational burden.
- BFF per surface evita lowest common denominator.
- Fitness functions enforce architecture.

---

### Arquetipo C — MACH / Composable Full

**Combinacao:**
- Tipos monitorados: completo
- Coupling target: functional cohesion sistemica
- Shared database: proibida
- Dependency Inversion: sistemica
- Hexagonal: sistemica
- ACL: em todas fronteiras BC
- OHS: sistemica em PBCs
- Published Language: sistemica em events + APIs
- Postura Composable: sistemica MACH
- PBC contracts versioning: semver sistemico
- Service Mesh: sistemico (Istio com mTLS + observability + traffic management)
- API Gateway: per-domain gateways
- BFF: per surface
- Governanca fronteiras: regras formais em CI + project graph
- Project boundary tools: Bazel
- Coupling Metrics: sistemico (Ca+Ce+I+A+Main Sequence)
- Fitness Functions: ArchUnit + NDepend + SonarQube + CI gates
- Cell-Based: sistemica em multi-tenant
- Bulkhead: sistemico
- Blast Radius: sistemica
- Strangler Fig: sistemico em refactoring
- Feature Toggle: sistemico com sunset
- Circuit Breaker: sistemico
- Fan-out critico: broker buffer + cache + CB + read replicas

**Quando aplica:**
- Enterprise MACH stack
- Time 50+ devs
- Multi-domain / multi-team
- Composable architecture explicit

**Tradeoffs:**
- Disciplina sistemica mandatoria.
- PBCs versionados previne breaking changes.
- Operational complexity alta.
- Onboarding longo.

---

### Arquetipo D — Cell-Based / Multi-Tenant Scale

**Combinacao:**
- Tipos monitorados: completo
- Cell-Based Architecture: sistemica
- Bulkhead: sistemico
- Blast Radius minimization: sistemica
- Database-per-Service + per-cell
- Service Mesh: sistemico
- BFF: per surface
- Coupling Metrics: sistemico
- Fitness Functions: ArchUnit
- Circuit Breaker: sistemico
- Multi-tenancy isolation: cell-based

**Quando aplica:**
- Multi-tenant SaaS at scale (>10k tenants)
- Compliance heavy
- Blast radius mandatory

**Tradeoffs:**
- Operational complexity por cell management.
- Blast radius minimized.
- Vendor cost alto (multi-region cells).

---

### Arquetipo E — Distributed Monolith (Anti)

**Combinacao:**
- Microservices claimed
- Shared database multi-service write
- Sync coupling sistemico
- ACL ausente
- Service Mesh ausente
- Coupling Metrics nao tracked
- Distributed monolith posture: aceita implicitly

**Anti-arquetipo. Pior que monolito modular.**

**Sintomas:**
- Deploy de service A quebra service B.
- Latency alta por sync chains.
- Operational burden de microservices sem benefits.

**Correcao:**
- Voltar a monolito modular (preferivel) OR
- Disciplina rigorosa (Database-per-Service + ACL + Service Mesh + async coupling).

---

### Arquetipo F — Headless / API-First (Without Full MACH)

**Combinacao:**
- API-First sistemica
- Headless adoption
- BFF per surface (com adicao de mobile / partner / extension)
- ACL em fronteira com vendor
- OHS em consumers exposed
- Published Language em integration boundaries
- Coupling Metrics opt-in
- Composable: parcial (sem PBC formal)

**Quando aplica:**
- Multi-surface (web + mobile + extension + partner)
- API-first deliberate
- Without full MACH commitment

**Tradeoffs:**
- BFF per surface evita generic API.
- API-First disciplina contratos.
- Sem full MACH ceremony.

---

### Arquetipo G — Legacy Strangling

**Combinacao:**
- Tipos monitorados: estrutural + deploy
- Strangler Fig: sistemico
- Branch by Abstraction: sistemica
- Feature Toggle: sistemico com sunset dates
- ACL: massivo entre legacy + new BCs
- Service Mesh: opt-in para new services
- Circuit Breaker: external + legacy deps
- Coupling Metrics: tracked para legacy
- Project boundary tools: Nx OR Bazel

**Quando aplica:**
- Legacy modernization
- Gradual refactoring
- Big Ball of Mud sendo strangled

**Tradeoffs:**
- Estado intermediario complexo.
- ACL massivo isolates new BCs.
- Sunset dates explicit em feature toggles.

---

### Arquetipo H — GraphQL Federation / Subgraph Per Domain

**Combinacao:**
- Topology: microservices com GraphQL Federation
- Database-per-Service: mandatory
- API Gateway: GraphQL Gateway federated
- BFF: per surface
- GraphQL Federation: Apollo Federation v2 OR Open Federation
- Federation Subgraphs: per domain
- Federation Reference Resolvers: minimo necessario
- Service Mesh: sistemico (mTLS + observability)
- Coupling Metrics: tracked
- Project boundary tools: Nx OR Bazel
- ACL: em fronteiras subgraph + external

**Quando aplica:**
- Multi-team com domain-per-team
- Single API surface (mobile + web)
- GraphQL stack maturo
- Time 30+ devs

**Tradeoffs:**
- Subgraph autonomy.
- Single API surface para clients.
- Composition complexity.
- Vendor lock-in moderado (Apollo).

**Praticas:**
- Subgraphs autonomos com domain ownership.
- Reference resolvers minimo necessario.
- Supergraph composition automated.
- Schema check em CI.

---

### Arquetipo I — Microfrontends + Module Federation

**Combinacao:**
- Topology: microfrontends + microservices
- BFF: per surface
- Module Federation (Webpack 5): runtime composition
- Design system: shared via npm package
- Coupling Metrics: tracked
- Project boundary tools: Nx
- ACL: em fronteira FE↔BE

**Quando aplica:**
- Independent deploy de FE per domain
- Multi-team com FE ownership
- Multiple FE frameworks (React + Vue + Angular)

**Tradeoffs:**
- Independent FE deploy.
- Runtime composition flexibility.
- Bundle size overhead.
- Cross-microfrontend state sharing complexo.

---

### Arquetipo J — Edge-First / Serverless

**Combinacao:**
- Topology: serverless + edge functions
- Database-per-Service: mandatory
- Service Mesh: cloud-managed
- API Gateway: cloud-native (AWS API Gateway, Cloudflare)
- BFF: opt-in
- Edge functions: sistemica
- Coupling Metrics: tracked para functions
- Cold-start tradeoffs explicitly considered

**Quando aplica:**
- Cloud-native first
- Latency-critical
- Sporadic workloads
- Multi-region native

**Tradeoffs:**
- Operational burden reduced.
- Vendor lock-in alto.
- Cold-start latency.
- Per-function coupling tradeoffs.

---

## Anti-padroes cruzados

### Coupling-Architecture mismatch

- **Content/Common/Control coupling em production.** Stevens worst.
- **Bidirectional coupling (A → B AND B → A).** Circular.
- **Implicit dependency (singleton, global state).** Untestable.

### Microservices mismatch

- **Microservices com shared database multi-write.** Distributed monolith.
- **Microservices sem Service Mesh em production.** mTLS missing.
- **Chatty interfaces (N+1 calls).** Latency.
- **Sync coupling em flows tolerantes a eventual consistency.**

### Composable / MACH mismatch

- **MACH claimed sem ACLs.** Distributed monolith dressed.
- **Composable claim sem PBC versioning.** Breaking changes silent.
- **MACH claim sem Service Mesh.** Operational chaos.
- **PBC sem contratos versionados.** Breaking changes silent.

### Boundaries mismatch

- **Monorepo sem boundary rules.** Cross-project drift.
- **Tags ausentes em Nx.** Boundary enforcement impossivel.
- **Project graph nao visualizado.** Drift silent.

### BFF mismatch

- **BFF unico shared entre surfaces.** Lowest common denominator.
- **API Gateway sem rate limiting.**
- **Tight coupling FE↔BE sem BFF.** Quebra independent evolution.

### Cell-Based mismatch

- **Cell-Based claimed sem isolation real.** Hype.
- **Single cell for multi-tenant SaaS at scale.** Blast radius wide.
- **Cell-Based em scale baixa (<100 tenants).** Overkill.
- **Inter-cell coupling alto.** Fundamental violation.
- **Cell Router fat.** Single point of failure.

### Refactoring mismatch

- **Big-bang refactoring legacy.** Risk alto.
- **Feature toggle nunca removido.** Technical debt.
- **Strangler Fig sem ACL.** New BCs contaminados por legacy — vale igual em migracao pontual e em migracao massiva.
- **Branch by Abstraction sem feature toggle.** Long-lived branches.
- **Parallel Change sem todas 3 fases.** Migration incomplete.
- **Database Refactoring sem testing.** Production risk.

### Metrics mismatch

- **Coupling metrics nao tracked.** Drift silencioso.
- **Main Sequence distance ignorada.** Architectural decay.

### Fitness Functions mismatch

- **Fitness functions ausentes em CI.** Boundary rules nao enforced.
- **ArchUnit ausente em Java/Kotlin codebase.**

### Fan-out mismatch

- **Fan-out critico sem mitigation (cache / CB / broker buffer).** Cascade failure.
- **Backpressure ausente em high-throughput streams.**

### Service Mesh mismatch

- **Service Mesh adopted sem use case real.** Operational burden sem benefit.
- **Sidecar pattern em low-traffic services.** Overhead alto.
- **mTLS missing em production microservices.**
- **Istio sem reduce ao essential.** Configuration explosion.

### GraphQL Federation mismatch

- **Federation sem subgraph autonomy.** Voltou ao monolito GraphQL.
- **Reference resolvers tight coupled.** Difficult evolution.
- **Supergraph composition manual.** Deve ser automated.
- **Federation subgraphs com same DB.** Database-per-Service violated.

### Microfrontends mismatch

- **Module Federation sem versioning.** Runtime breaking changes.
- **Single-SPA em produto small.** Overkill.
- **Microfrontends sem design system shared.** UI inconsistente.

### Coupling em paradigmas mismatch

- **Event-driven com schema sem registry.** Breaking changes silenciosos.
- **FaaS heavily coupled to specific provider.** Vendor lock-in.

### Coupling Metrics mismatch

- **Coupling Metrics nao tracked em >10k LOC.** Drift silencioso.
- **Fitness Functions ausentes em CI.** Boundary rules nao enforced.
- **Main Sequence distance ignorada.** Architectural decay.

---

## Heuristicas de calibracao

### Coupling

- **Functional cohesion target.**
- **Message > Sync coupling.**
- **Content/Common/Control = anti-pattern.**

### Architecture

- **DIP sistemica em domain core.**
- **Hexagonal pays dividends.**
- **ACL em vendor externo sempre.**

### Microservices

- **Database-per-Service mandatory.**
- **Service Mesh em production.**
- **BFF per surface.**

### Composable

- **MACH requires disciplina sistemica.**
- **PBC com semver.**

### Boundaries

- **Nx > documentation.**
- **Tags + boundary rules em CI.**
- **Project graph visualizado.**

### Cell-Based

- **Multi-tenant scale = cell-based.**
- **Bulkhead em external deps.**

### Refactoring

- **Strangler Fig > big-bang.**
- **Feature toggle com sunset date.**

### Metrics

- **Coupling metrics tracked.**
- **Fitness functions em CI.**

### Fan-out

- **Cache + CB + broker buffer em fan-out critico.**
- **Backpressure em streams.**

---

## Regras de combinacao invalida (R1-R20)

> **`guard_scale` e o veredito (v1.82.0+).** Cada regra declara se vale em qualquer porte (`absolute`) ou se o antecedente carrega cardinalidade/limiar/ambiente (`proportional`, com o piso declarado). Regra `proportional` avaliada abaixo do seu piso devolve **`not_evaluable(causa: cardinalidade)`** — **nunca `no_violation`**. A diferenca importa: um guard cujo antecedente pressupoe frota de servicos, aplicado a um operador solo com um servico, nao mede nada e mesmo assim sai verde. Vereditos: `violation | no_violation | not_evaluable(causa: cardinalidade | fase | instrumento)`.

### R1 — MACH claimed sem ACLs em fronteiras BC
- **Padrao:** `posture == "sistemica_mach" AND acl_all_bc == false`
- **`guard_scale`:** `absolute`
- **Acao:** PAUSAR. Distributed monolith dressed.

### R2 — Microservices com shared database multi-write
- **Padrao:** `architecture == "microservices" AND shared_db_multi_write == true`
- **`guard_scale`:** `absolute`
- **Acao:** PAUSAR. Microservices ilusorios.

### R3 — PBC sem contratos versionados
- **Padrao:** `pbc_used == true AND pbc_versioning == "nao"`
- **`guard_scale`:** `absolute`
- **Acao:** PAUSAR. Breaking changes silent.

### R4 — Microservices sem Service Mesh em production
- **Padrao:** `architecture == "microservices" AND environment == "production" AND service_mesh == "nao"`
- **`guard_scale`:** `proportional (piso: small-team — `environment == production` pressupoe ambiente produtivo mantido)`
- **Acao:** AVISAR. mTLS + observability missing.

### R5 — BFF unico shared entre surfaces
- **Padrao:** `bff == "unico_shared" AND surfaces_count >= 2`
- **`guard_scale`:** `proportional (piso: duo — `entre surfaces` pressupoe mais de uma superficie)`
- **Acao:** AVISAR. Lowest common denominator.

### R6 — Monorepo sem boundary rules
- **Padrao:** `monorepo == true AND project_boundary_tools == "nenhum"`
- **`guard_scale`:** `proportional (piso: duo — monorepo com um so autor nao tem fronteira a violar)`
- **Acao:** AVISAR. Cross-project drift.

### R7 — Bidirectional coupling detected
- **Padrao:** `bidirectional_coupling_detected == true`
- **`guard_scale`:** `absolute`
- **Acao:** PAUSAR. Circular dependency.

### R8 — Fan-out critico sem mitigation
- **Padrao:** `fan_out_critical == true AND mitigation == "sem"`
- **`guard_scale`:** `absolute`
- **Acao:** PAUSAR. Cascade failure risk.

### R9 — Feature toggle sem sunset date
- **Padrao:** `feature_toggle_count > 5 AND toggles_without_sunset > 2`
- **`guard_scale`:** `absolute`
- **Acao:** AVISAR. Technical debt accumulating.

### R10 — Strangler Fig sem ACL
- **Padrao:** `strangler_fig == true AND acl_legacy_boundary == false`
- **`guard_scale`:** `absolute`
- **Acao:** PAUSAR. New BCs contaminados.

### R11 — Coupling Metrics nao tracked em microservices
- **Padrao:** `architecture == "microservices" AND coupling_metrics == "nao"`
- **`guard_scale`:** `proportional (piso: small-team — `architecture == microservices`)`
- **Acao:** AVISAR. Drift silencioso.

### R12 — Cell-Based claimed sem isolation real
- **Padrao:** `cell_based == "sistemica" AND isolation_verified == false`
- **`guard_scale`:** `absolute`
- **Acao:** AVISAR. Hype.

### R13 — GraphQL Federation subgraphs com same DB
- **Padrao:** `graphql_federation == true AND database_per_service == false`
- **`guard_scale`:** `absolute`
- **Acao:** PAUSAR. Database-per-Service violated.

### R14 — Microfrontend sem versioning
- **Padrao:** `microfrontends == true AND module_federation_versioning == false`
- **`guard_scale`:** `proportional (piso: small-team — microfrontend pressupoe times distintos publicando)`
- **Acao:** AVISAR. Runtime breaking changes.

### R15 — Inter-cell coupling alto em Cell-Based
- **Padrao:** `cell_based == "sistemica" AND inter_cell_coupling == "alto"`
- **`guard_scale`:** `proportional (piso: scale-up — `inter-cell` pressupoe mais de uma cell)`
- **Acao:** PAUSAR. Fundamental violation.

### R16 — Service Mesh adopted sem use case real
- **Padrao:** `service_mesh == "sistemico" AND use_cases_documented == "nao"`
- **`guard_scale`:** `proportional (piso: small-team — Service Mesh pressupoe frota de servicos)`
- **Acao:** AVISAR. Operational burden.

### R17 — (deduplicada em R10)
- **Padrao identico ao da R10** (`strangler_fig == true AND acl_legacy_boundary == false`) — a "versao massiva" nao muda o antecedente nem a acao, entao eram **duas regras com o mesmo predicado**. Numero preservado: as referencias externas a `R17` continuam resolvendo, e renumerar R18-R20 quebraria as delas.
- **`guard_scale`:** `absolute`
- **Acao:** ver **R10**.

### R18 — Parallel Change sem todas 3 fases
- **Padrao:** `parallel_change == true AND phases_completed < 3`
- **`guard_scale`:** `absolute`
- **Acao:** PAUSAR. Migration incomplete.

### R19 — Coupling Metrics nao tracked em projeto >10k LOC
- **Padrao:** `loc > 10000 AND coupling_metrics == "nao"`
- **`guard_scale`:** `proportional (piso: small-team — o limiar `>10k LOC` E a cardinalidade)`
- **Acao:** AVISAR. Drift silencioso.

### R20 — Fitness Functions ausentes em CI
- **Padrao:** `architecture_critical == true AND fitness_functions_ci == false`
- **`guard_scale`:** `proportional (piso: duo — `em CI` pressupoe pipeline compartilhado)`
- **Acao:** AVISAR. Boundary rules nao enforced.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-14-coupling/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 14)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-14/`
- **Agente da lente:** `agents/modeling/wave-3/lens-14-coupling.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial. |
| 1.1.0 | 2026-05-28 | Re-materializacao com riqueza completa (axis-cross 20kB+). Arquetipos A-J. Anti-padroes cruzados em 17 categorias. 9 categorias heuristicas. Regras invalidas R1-R20. *(A linha original registrava "7 arquetipos / 24 anti-padroes em 10 categorias / 12 regras R1-R12" — a contagem descrevia um estado anterior ao proprio conteudo que ela acompanhava. Corrigida na 1.2.0; o historico do portal descreve o portal, nao a intencao de quem o escreveu.)* |
| 1.2.0 | 2026-08-09 | MINOR (aditivo, escada F5): secao `## Upstream / Downstream` obrigatoria; `guard_scale` (`absolute`/`proportional` com piso) nas 20 regras invalidas + veredito `not_evaluable(causa)`. Quatro defeitos proprios corrigidos: titulo `(R1-R12)` sobre corpo R1-R20; **R17 identica a R10 byte-a-byte** no antecedente e na acao (deduplicada, numero preservado para nao quebrar referencias); dois pares de `###` com o mesmo texto (`Cell-Based mismatch`, `Refactoring mismatch`) **colidindo no slug** — mesclados sem perda de bullet; contagem do historico defasada. |
