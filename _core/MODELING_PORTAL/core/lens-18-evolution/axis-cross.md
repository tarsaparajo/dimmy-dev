---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 18
lens_slug: "evolution"
lens_name: "Modelagem de Evolucao"
wave: 8
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 18: Modelagem de Evolucao

**Companheiro:** `_core/MODELING_PORTAL/core/lens-18-evolution/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 18). Arquetipos representam combinacoes coerentes. Decisoes sobre **ADRs + Deprecation + Migration Pattern + Sunset + Breaking Change + Legacy + Versioning + Schema Evolution + Tech Debt + Fitness Functions + Per-Superficie** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **ADRs como pratica** | nao / informais wiki / versionados repo / + revisao obrigatoria + linkados / + revisao obrigatoria + linkados a stories e codigo |
| **Politica deprecation** | sem / 30 dias / 90 dias com Sunset+Deprecation / negociada por consumidor / sem janela formal |
| **Estrategia padrao mudanca** | big-bang / strangler fig / expand-contract / canary com shadow traffic / mistura / big-bang com janela de manutencao |
| **Sunset telemetria-driven** | nao / + confirmacao uso residual via observabilidade / sim (so remove com confirmacao de uso residual) |
| **Politica breaking change** | proibida APIs publicas / janela longa / apenas major version / permitida com janela longa |
| **Tratamento codigo legado** | refatoracao continua / strangler fig / ACL / reescrita com flag / encapsulamento via anti-corruption |
| **Evolucao por superficie** | cross lens-31 |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **ADR format (v1.13.0+)** | nao / MADR Markdown Any Decision Records community standard / Y-Statements Zimmermann context+concern+decision+consequences / Nygard format Title+Status+Context+Decision+Consequences original 2011 |
| **ADR tool (v1.13.0+)** | nao / adr-tools Nat Pryce Bash CLI / Log4brains interactive ADR explorer / ADR Manager VS Code IDE / adr-viewer GitHub-Pages-ready / dadr dynamic generator |
| **Versioning strategy (v1.13.0+)** | nao / SemVer Semantic Versioning 2.0.0 MAJOR+MINOR+PATCH industry standard / CalVer Calendar Versioning YYYY.MM.DD Ubuntu+pip / ZeroVer 0.x.y forever pre-1.0 ANTI / SemVer + CalVer hybrid |
| **API versioning approach (v1.13.0+)** | nao / URL versioning /v1+/v2 most common / Header versioning API-Version cleaner URLs / Query string ?version=2 / Content negotiation Accept application+vnd.example.v2+json RESTful purist |
| **Migration pattern primary (v1.13.0+)** | nao / Strangler Fig Fowler 2004 gradually replace legacy behind facade most common modern / Branch by Abstraction Hammant add abstraction layer / Expand-Contract Parallel Change Sato add+dual-write+migrate reads+remove old / Dual-Write transition / Big-Bang all-or-nothing high risk ANTI / Blue-Green two envs + switch / Canary gradual + metrics / Shadow Traffic production mirrored response discarded / Anti-Corruption Layer ACL Evans DDD 2003 |
| **Deprecation HTTP standard (v1.13.0+)** | nao / RFC 8594 Sunset header IETF standard / RFC 9745 Deprecation header IETF 2025 published / Link header rel=successor-version / Sunset + Deprecation combined |
| **Sunset metrics tracking (v1.13.0+)** | nao / opt-in / sistemic (residual usage tracked via observability cross lens-17 before removal) |
| **Lifecycle stages (v1.13.0+)** | nenhum / Alpha internal / + Beta external early access / + GA General Availability production-ready / + Stable LTS Long-Term Support / + Deprecated sunset announced / + Removed no longer available / + EOL End of Life no support+no patches |
| **Breaking change policy per API tier (v1.13.0+)** | nao / APIs publicas proibido OR major version only OR > 90 days notice + bug bounty for breakage detection / APIs internas negotiated team-to-team / APIs partners SLA-driven / Postel's Law be conservative+be liberal / Forward Compatibility old client+new server / N-1+N+1 Compatibility two versions simultaneously |
| **Legacy code treatment (v1.13.0+)** | nao / Working Effectively with Legacy Code Feathers 2004 foundational / Seams behavior change without modifying source / Characterization Tests pin down current behavior / Mikado Method Ellnestam+Brolund goal-graph refactoring / Boy Scout Rule Martin Clean Code leave cleaner / Refactoring Fowler 1999+2018 code smells+catalog |
| **API change detection tool (v1.13.0+)** | nao / OpenAPI Diff spec change detection / gRPC Buf breaking-change detection Protobuf schema evolution / swagger-diff OpenAPI 2.0 / openapi-diff Tufin OS / GraphQL Inspector schema change tracking / Apollo Schema Reporting GraphQL federation |
| **Schema evolution strategy (v1.13.0+)** | nao / Avro schema evolution backward+forward compatibility rules / Protobuf evolution field numbering+reserved fields+never reuse / JSON Schema $ref+composition |
| **Schema registry (v1.13.0+)** | nao / Confluent Schema Registry Avro+Protobuf+JSON Schema management / Apicurio Registry Red Hat OS / AWS Glue Schema Registry AWS-native |
| **Database migration tool (v1.13.0+)** | nao / Flyway versioned+idempotent / Liquibase XML+YAML+JSON / Alembic Python SQLAlchemy / Active Record Migrations Rails / TypeORM migrations / Prisma Migrate modern JS+TS / Diesel migrations Rust / Sea ORM / Atlas Ariga modern declarative schema management |
| **Online schema migration tool (cross lens-25) (v1.13.0+)** | nao / Vitess YouTube MySQL sharding+online / gh-ost GitHub MySQL online / pt-online-schema-change Percona MySQL / pg_repack PostgreSQL online VACUUM FULL / lhm Soundcloud Large Hadron Migrator |
| **Migration safety patterns (v1.13.0+)** | nao / Reversible migrations test down before up / Idempotent migrations safe to re-run / Online migrations no downtime / Backward-compatible schema changes add columns NULL first / Expand-Contract for DB add+dual-write+migrate reads+remove / Schema versioning per row OR per table |
| **Feature lifecycle management (cross lens-9) (v1.13.0+)** | nao / LaunchDarkly Lifecycle Beta+GA+Sunset Galaxy / GrowthBook Lifecycle OS / Optimizely Stages / Statsig Gates lifecycle / Feature flag cleanup discipline remove dead flags |
| **Documentation versioning (v1.13.0+)** | nao / Docusaurus Meta / Mintlify modern / GitBook collaborative / ReadMe.io commercial / Stoplight API design+docs / Changelog discipline Keep a Changelog format |
| **Tech debt management (v1.13.0+)** | nao / Tech Debt Quadrant Fowler 2009 Reckless+Inadvertent+Reckless+Deliberate+Prudent+Inadvertent+Prudent+Deliberate / Tech debt registry centralized tracking / Refactoring sprint allocation 10-20% per cycle / Tech debt as P&L item quantified |
| **Continuous Architecture (v1.13.0+)** | nao / Hohpe+Woods Continuous Architecture in Practice 2019 / Ford+Parsons+Kua Building Evolutionary Architectures 2017+2023 / Fitness Functions automated checks for architectural characteristics / ArchUnit JVM / dependency-cruiser JS+TS / arch-go Go |
| **Fitness functions automated (v1.13.0+)** | nao / opt-in / sistemic (performance + security + modularity + coupling + complexity tested em CI) |
| **Event sourcing evolution (cross lens-11) (v1.13.0+)** | nao / Event versioning add version field to events / Event upcasting transform old event versions to new on read / Event schema evolution Avro+Protobuf in event stream |
| **CQRS evolution (v1.13.0+)** | nao / Read model rebuilding rebuild projections from events / Side-by-side read models old+new+switch |
| **Microservices versioning patterns (v1.13.0+)** | nao / Per-service versioning each service own SemVer / Platform-wide versioning coordinated release / Service contracts via Pact + OpenAPI cross lens-12 |
| **Backwards Compatible API discipline (v1.13.0+)** | nao / Postel's Law be conservative in what you do+be liberal in what you accept / Forward compatibility old client+new server works / N-1+N+1 compatibility operate two versions simultaneously |
| **Brownfield vs Greenfield context (v1.13.0+)** | nao / Greenfield new build / Brownfield legacy / Hybrid greenfield modules + brownfield core |
| **Code archaeology practice (v1.13.0+)** | nao / git blame archaeology / Commit history analysis / CodeScene hot-spot analysis+behavioral patterns |
| **Codebase age health metrics (v1.13.0+)** | nao / Lines of legacy older than N years / Commit frequency active areas vs frozen / Coupling metrics Afferent+Efferent+Instability / Code churn files frequently changed / Hotspot analysis CodeScene frequently-changed+complex code |
| **Per-surface evolution policy (cross lens-31) (v1.13.0+)** | nao / web fast deprecation 30-90 days / mobile slow deprecation 6-12 months store update cycle / browser extension slow deprecation review cycles / desktop slow deprecation auto-update opt-in / WordPress plugin slowest deprecation admins don't update / webhooks moderate deprecation signature versioning |
| **Architecture Gate + Stack Gate ADRs first-class (v1.13.0+)** | nao / opt-in / sistemic (Architecture Decision Gate ADRs + Stack Decision Gate ADRs versioned as first-class artifacts) |
| **Continuous Delivery + Evolution discipline (v1.13.0+)** | nao / opt-in / sistemic (trunk-based + small changes + feature flags + canary + sunset telemetry) |
| **Code rewrite vs refactor decision (v1.13.0+)** | nao / refactor-first default / rewrite with feature flag if structural / ACL encapsulation if vendor / strangler fig + characterization tests if scale |
| **Schema versioning per row (v1.13.0+)** | nao / opt-in (schema_version column) / sistemic in event-sourced |
| **Reusable Protobuf field numbers (v1.13.0+)** | sempre reusar ANTI / nunca reusar + reserved fields (Google Protobuf guidelines) / nunca reusar + reserved fields Google Protobuf guidelines |
| **Refactoring sprint allocation (v1.13.0+)** | 0% ANTI / 5% minimal / 10% baseline / 15-20% mature healthy / 30%+ excessive |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Solo Dev Informal Evolution

**Combinacao:**
- ADRs como pratica: nao OR informais wiki
- Politica deprecation: sem janela formal
- Estrategia padrao mudanca: big-bang OR canary basico
- Sunset telemetria-driven: nao
- Politica breaking change: permitida (pre-monetization)
- Tratamento codigo legado: refatoracao continua + Boy Scout Rule
- ADR format: nao OR Nygard light
- ADR tool: markdown manual
- Versioning strategy: SemVer baseline
- API versioning approach: URL /v1 simple
- Migration pattern primary: Big-Bang OR Canary
- Deprecation HTTP standard: nao
- Sunset metrics tracking: nao
- Lifecycle stages: GA only (no Alpha/Beta differentiation)
- Schema evolution: nao
- Database migration tool: Prisma Migrate OR Alembic baseline
- Tech debt management: nao
- Fitness functions automated: nao
- Refactoring sprint allocation: ad-hoc

**Quando aplica:**
- Solo dev / hobby projects
- MVP early stage
- Pre-monetization

**Tradeoffs:**
- Velocity maxima.
- Debt accumulation prevista.
- Breaking changes OK (no users yet).

---

### Arquetipo B — Startup Lightweight ADRs + SemVer + Canary

**Combinacao:**
- ADRs como pratica: versionados repo (MADR markdown em /docs/adr/)
- Politica deprecation: 30 dias com Sunset header opt-in
- Estrategia padrao mudanca: strangler fig + canary com shadow traffic
- Sunset telemetria-driven: opt-in
- Politica breaking change: permitida com janela curta + major version
- Tratamento codigo legado: refatoracao continua + characterization tests
- ADR format: MADR Markdown Any Decision Records community standard
- ADR tool: adr-tools Pryce Bash CLI OR markdown manual
- Versioning strategy: SemVer 2.0.0
- API versioning approach: URL /v1 + Header API-Version opt-in
- Migration pattern primary: Strangler Fig Fowler 2004 default
- Deprecation HTTP standard: RFC 8594 Sunset opt-in
- Sunset metrics tracking: opt-in
- Lifecycle stages: Beta + GA + Deprecated baseline
- Breaking change policy per API tier: APIs internas negotiated
- Legacy code treatment: Refactoring Fowler + Boy Scout Rule
- API change detection tool: OpenAPI Diff opt-in
- Schema evolution strategy: opt-in (se event-driven)
- Database migration tool: Flyway OR Prisma Migrate OR Alembic
- Migration safety patterns: Reversible + Idempotent + Backward-compatible
- Feature lifecycle management: GrowthBook OS feature flags + lifecycle
- Documentation versioning: Docusaurus + Changelog discipline
- Tech debt management: Tech debt registry baseline
- Refactoring sprint allocation: 10% baseline

**Quando aplica:**
- Startup Series A-B (5-30 engineers)
- B2B SaaS web
- Modest API consumers

**Tradeoffs:**
- Discipline + velocity balance.
- Investment moderado.
- ADRs uteis em year+ retrospective.

---

### Arquetipo C — Mature SaaS Strangler Fig + Expand-Contract + Sunset Headers

**Combinacao:**
- ADRs como pratica: versionados + revisao obrigatoria + linkados a stories e codigo
- Politica deprecation: 90 dias com Sunset/Deprecation + migration guide + dashboard
- Estrategia padrao mudanca: strangler fig + expand-contract mandatory
- Sunset telemetria-driven: sistemic + observability cross lens-17
- Politica breaking change: apenas major version + > 90 days notice
- Tratamento codigo legado: strangler fig + ACL + characterization tests
- ADR format: MADR + Y-Statements para decisoes complexas
- ADR tool: Log4brains interactive + adr-tools CLI
- Versioning strategy: SemVer 2.0.0 mandatory
- API versioning approach: URL /v1+/v2 + Header API-Version dual
- Migration pattern primary: Strangler Fig + Expand-Contract default
- Deprecation HTTP standard: RFC 8594 Sunset + RFC 9745 Deprecation + Link successor-version
- Sunset metrics tracking: sistemic
- Lifecycle stages: completo Alpha+Beta+GA+Stable+Deprecated+Removed+EOL
- Breaking change policy per API tier: APIs publicas major only + > 90 days + bug bounty
- Legacy code treatment: Feathers Seams + Characterization Tests + Mikado + Refactoring Fowler
- API change detection tool: OpenAPI Diff + gRPC Buf + GraphQL Inspector
- Schema evolution strategy: Avro + Protobuf em event-driven
- Schema registry: Confluent Schema Registry OR Apicurio
- Database migration tool: Flyway + Liquibase
- Online schema migration tool: gh-ost MySQL OR pg_repack PostgreSQL
- Migration safety patterns: completo (Reversible + Idempotent + Online + Backward-compatible + Expand-Contract)
- Feature lifecycle management: LaunchDarkly Lifecycle Beta+GA+Sunset
- Documentation versioning: Docusaurus + Mintlify + Changelog discipline
- Tech debt management: Tech Debt Quadrant Fowler + registry + 15% sprint allocation
- Continuous Architecture: Ford+Parsons+Kua Building Evolutionary Architectures + Hohpe+Woods Continuous Architecture
- Fitness functions automated: opt-in (performance + coupling)
- Event sourcing evolution: Event versioning + Upcasting (se event-sourced)
- CQRS evolution: Side-by-side read models (se CQRS)
- Microservices versioning patterns: Per-service SemVer
- Backwards Compatible API discipline: Postel's Law + Forward + N-1/N+1
- Code archaeology practice: git blame + CodeScene hot-spot analysis
- Codebase age health metrics: Hotspot analysis CodeScene
- Per-surface evolution policy: web 30-90 days + mobile 6-12 months
- Architecture Gate + Stack Gate ADRs first-class: sistemic
- Continuous Delivery + Evolution discipline: sistemic
- Refactoring sprint allocation: 15% mature healthy

**Quando aplica:**
- Mature SaaS ($10M-$50M ARR)
- 30-100 engineers
- Customer API + multi-tenant

**Tradeoffs:**
- Discipline maxima.
- Investment significativo em ADR + migration discipline.
- Velocity sustentavel sem regressoes.

---

### Arquetipo D — API-First Public Strict Versioning + Deprecation Policy 90+days

**Combinacao:**
- ADRs como pratica: versionados + revisao + linkados + governance
- Politica deprecation: > 90 dias + RFC 8594 Sunset + RFC 9745 Deprecation + bug bounty
- Estrategia padrao mudanca: expand-contract + canary + shadow traffic
- Sunset telemetria-driven: sistemic + per-tenant residual usage tracking
- Politica breaking change: APIs publicas proibido OR major version + > 90 days + bug bounty for breakage detection
- ADR format: MADR + Y-Statements + Nygard
- ADR tool: Log4brains + adr-tools
- Versioning strategy: SemVer strict
- API versioning approach: URL /v1+/v2 dual maintained + Header API-Version + Content negotiation Accept
- Migration pattern primary: Expand-Contract + dual-write + dual-read
- Deprecation HTTP standard: RFC 8594 + RFC 9745 + Link successor-version mandatory
- Sunset metrics tracking: sistemic
- Lifecycle stages: completo + multi-version concurrent (v1 GA + v2 Beta + v3 Alpha)
- Breaking change policy per API tier: APIs publicas proibido + bug bounty
- Backwards Compatible API discipline: Postel's Law + Forward + N-1/N+1 N+2 compatibility
- API change detection tool: OpenAPI Diff + gRPC Buf + GraphQL Inspector + Apollo Schema Reporting
- Schema evolution strategy: Avro + Protobuf strict
- Schema registry: Confluent Schema Registry centralized
- Tech debt management: Tech debt registry + 20% sprint allocation
- Continuous Architecture: Fitness functions for API compat
- Fitness functions automated: API compatibility + breaking change detection in CI
- Microservices versioning patterns: Per-service SemVer + coordinated platform releases
- Documentation versioning: Mintlify + ReadMe.io developer portal
- Per-surface evolution policy: API publica > 90 days deprecation strict

**Quando aplica:**
- API-first companies (Stripe / Twilio / Plaid model)
- Public API consumers
- Developer ecosystem mandatory backward compatibility

**Tradeoffs:**
- Developer trust maintained.
- Investment massive em version maintenance.
- Velocity moderada (backward compatibility costs).

---

### Arquetipo E — Multi-Surface Asymmetric Evolution

**Combinacao:**
- ADRs como pratica: versionados + revisao + per-surface ownership
- Politica deprecation: per-surface (web 30 days / mobile 12 months / extension 90 days / WordPress 18 months)
- Estrategia padrao mudanca: strangler fig per-surface + cross-surface contracts
- Sunset telemetria-driven: sistemic per-surface
- Politica breaking change: per-surface tier (web negotiable + mobile slowest)
- ADR format: MADR
- Versioning strategy: SemVer per-surface + platform-wide major releases
- API versioning approach: URL + Header per-surface
- Migration pattern primary: Strangler Fig per-surface + Expand-Contract cross-surface APIs
- Deprecation HTTP standard: RFC 8594 + Link rel=successor-version
- Sunset metrics tracking: sistemic per-surface
- Lifecycle stages: per-surface lifecycle (mobile Beta longer + WordPress LTS critical)
- Breaking change policy per API tier: mobile > 12 months + WordPress > 18 months + web negotiable
- Microservices versioning patterns: Platform-wide coordinated + per-surface releases
- Per-surface evolution policy: web fast + mobile slow (store update cycle) + browser extension slow (review cycles) + desktop slow (auto-update opt-in) + WordPress slowest (admins don't update) + webhooks moderate

**Quando aplica:**
- Multi-surface product (web + mobile + extension + desktop + WordPress)
- Cross-surface UX consistency
- Asymmetric release cycles

**Tradeoffs:**
- Cross-surface coordination complexa.
- Per-surface windows distintas.
- Investment release coordination significativo.

---

### Arquetipo F — Legacy Brownfield ACL + Feathers + Mikado

**Combinacao:**
- ADRs como pratica: versionados + retroativos (document existing decisions)
- Politica deprecation: 90 dias + negociada (cliente legacy heavy)
- Estrategia padrao mudanca: strangler fig + ACL mandatory
- Sunset telemetria-driven: sistemic
- Politica breaking change: > 6 months notice
- Tratamento codigo legado: Feathers Seams + Characterization + Mikado + ACL
- ADR format: MADR retroativo + Y-Statements
- ADR tool: Log4brains
- Migration pattern primary: Strangler Fig + ACL Anti-Corruption Layer Evans DDD 2003 mandatory + Branch by Abstraction Hammant
- Legacy code treatment: Working Effectively with Legacy Code Feathers 2004 + Seams + Characterization Tests pin down + Mikado Method goal-graph + Refactoring Fowler + Boy Scout Rule
- Brownfield vs Greenfield context: Brownfield legacy + hybrid greenfield modules
- Code archaeology practice: git blame archaeology + CodeScene hot-spot analysis sistemic + commit history analysis
- Codebase age health metrics: completo (Lines of legacy + Commit frequency + Coupling + Code churn + Hotspot CodeScene)
- Tech debt management: Tech Debt Quadrant Fowler + registry + 20% sprint allocation (legacy heavy)
- Code rewrite vs refactor decision: strangler fig + characterization tests sistemic + rewrite with flag if structural
- Continuous Architecture: Fitness functions for legacy boundaries (ACL)
- Fitness functions automated: coupling + modularity + ACL boundary
- Refactoring sprint allocation: 20% legacy-heavy

**Quando aplica:**
- Legacy modernization context
- Acquired company integration
- Aging codebase needs restructure
- Brownfield migration

**Tradeoffs:**
- Risk mitigation maxima.
- Velocity Low durante transition.
- Investment legacy understanding significativo.

---

### Arquetipo G — Evolutionary Architecture Fitness Functions Continuous

**Combinacao:**
- ADRs como pratica: versionados + revisao + linkados + governance
- Politica deprecation: per-API tier
- Estrategia padrao mudanca: continuous evolution + small changes + trunk-based
- Sunset telemetria-driven: sistemic
- Politica breaking change: fitness functions detect breaking + CI gate
- ADR format: MADR + Y-Statements
- ADR tool: Log4brains
- Versioning strategy: SemVer + CalVer hybrid
- Migration pattern primary: Expand-Contract + Canary + Shadow Traffic
- Continuous Architecture: Hohpe+Woods + Ford+Parsons+Kua Building Evolutionary Architectures 2017+2023
- Fitness functions automated: sistemic (performance + security + modularity + coupling + complexity em CI)
- Fitness functions tools: ArchUnit JVM + dependency-cruiser JS+TS + arch-go Go
- Schema evolution strategy: Avro + Protobuf strict
- Schema registry: Confluent Schema Registry centralized
- API change detection tool: OpenAPI Diff + gRPC Buf + GraphQL Inspector + Apollo Schema Reporting in CI
- Event sourcing evolution: Event versioning + Upcasting sistemic
- CQRS evolution: Side-by-side read models + rebuild projections
- Microservices versioning patterns: Per-service SemVer + Schema registry centralized
- Code archaeology practice: CodeScene continuous + hot-spot analysis sistemic
- Codebase age health metrics: completo + Continuous monitoring
- Tech debt management: Tech debt registry + quantified P&L + 15% sprint allocation
- Continuous Delivery + Evolution discipline: sistemic
- Per-surface evolution policy: per-surface lifecycle automated

**Quando aplica:**
- Mature engineering org with continuous architecture culture
- Trunk-based + continuous deployment
- DORA Elite tier

**Tradeoffs:**
- Architecture quality assured.
- Investment fitness functions infrastructure.
- Culture maturity required.

---

## Anti-padroes cruzados

### ADR mismatch

- **Sem ADRs em multi-team.** Decisoes perdidas.
- **ADRs sem context.** Future you confused.
- **ADRs nao linkados a codigo/stories.** Disconnected from work.

### Migration mismatch

- **Big-bang em production com usuarios.** High risk.
- **Strangler Fig sem facade.** Half-migrated.
- **Expand-Contract sem Contract step.** Legacy lingering forever.

### Deprecation mismatch

- **Breaking change em API publica sem aviso.** Customer churn.
- **Sunset cego sem telemetria.** Silent breakages.
- **Sem migration guide.** Customer abandonment.
- **Sunset header sem residual usage tracking.** Premature removal.

### Versioning mismatch

- **ZeroVer 0.x.y forever.** No commitment signal.
- **Breaking changes em minor versions.** SemVer violation.
- **API publica sem versioning.** Client breakage.

### Legacy mismatch

- **Rewrite vs Refactor sem analise.** Premature rewrite.
- **Strangler sem characterization tests.** Lost behavior.
- **Big rewrite without strangler.** Years of delay.
- **Vendor integration sem ACL.** Vendor pivots break system.

### Schema mismatch

- **Schema changes sem reversibility.** Hard rollback.
- **Reusing Protobuf field numbers.** Silent data corruption.
- **Sem schema registry em event-driven.** Schema drift.
- **Avro/Protobuf sem compatibility rules.** Producer+consumer break.

### Tech debt mismatch

- **Tech debt as residual.** Accumulates.
- **0% refactoring time.** Velocity erosion.
- **Premature refactoring.** YAGNI violation.

### Per-surface mismatch

- **Same deprecation window for all surfaces.** Mobile abandons users.
- **Mobile API breaking change sem long notice.** App store rejection cascade.
- **WordPress sem LTS.** Admin abandonment.

### Fitness function mismatch

- **Fitness functions sem CI integration.** Manual = ignored.
- **Fitness functions too strict.** Velocity blocked.

### Continuous Architecture mismatch

- **Upfront big design.** Anti-evolutionary.
- **No architectural review cycle.** Drift.

---

## Heuristicas de calibracao

### ADRs

- **Team > 5 = ADRs versionados.**
- **Multi-team = ADRs + review obligatorio.**

### Strangler vs Big-Bang

- **Production users = Strangler.**

### Sunset

- **API publica = RFC 8594 mandatory.**

### Breaking Change

- **API publica > 90 days notice.**

### Expand-Contract

- **Schema mudanca em production.**

### ACL

- **Vendor integration with pivots.**

### Tech Debt

- **15% sprint allocation healthy.**

### Per-Surface

- **Mobile/WordPress > 6 months notice.**

---

## Regras de combinacao invalida (R1-R22)

### R1 — Sem ADRs em multi-team
- **Padrao:** `team_count > 1 AND adrs_practice == "nao"`
- **Acao:** AVISAR. Decisoes perdidas.

### R2 — Breaking change em API publica sem janela
- **Padrao:** `public_api == true AND breaking_change_notice_days < 90`
- **Acao:** PAUSAR. Customer churn.

### R3 — Big-bang migration em production com usuarios
- **Padrao:** `migration_pattern == "big_bang" AND production_users > 0`
- **Acao:** PAUSAR. High risk.

### R4 — Strangler Fig sem facade
- **Padrao:** `migration_pattern == "strangler_fig" AND facade_implemented == false`
- **Acao:** AVISAR. Half-migrated.

### R5 — Expand-Contract sem Contract step
- **Padrao:** `migration_pattern == "expand_contract" AND contract_step_scheduled == false`
- **Acao:** AVISAR. Legacy lingering forever.

### R6 — Sunset header sem residual usage tracking
- **Padrao:** `sunset_header == true AND residual_usage_tracking == "nao"`
- **Acao:** AVISAR. Premature removal risk.

### R7 — ZeroVer 0.x.y forever
- **Padrao:** `versioning == "ZeroVer" AND age > 12_months AND production == true`
- **Acao:** AVISAR. No commitment signal.

### R8 — Breaking changes em minor versions
- **Padrao:** `versioning == "SemVer" AND breaking_in_minor == true`
- **Acao:** PAUSAR. SemVer violation.

### R9 — API publica sem versioning
- **Padrao:** `public_api == true AND api_versioning == "nao"`
- **Acao:** PAUSAR. Client breakage.

### R10 — Strangler sem characterization tests
- **Padrao:** `migration_pattern == "strangler_fig" AND characterization_tests == "nao"`
- **Acao:** AVISAR. Lost behavior.

### R11 — Big rewrite sem strangler
- **Padrao:** `legacy_treatment == "big_rewrite" AND strangler_fig == "nao"`
- **Acao:** PAUSAR. Years of delay.

### R12 — Vendor integration sem ACL
- **Padrao:** `vendor_integration == true AND vendor_pivots_frequent == true AND acl == "nao"`
- **Acao:** AVISAR. Vendor pivots break system.

### R13 — Reusing Protobuf field numbers
- **Padrao:** `protobuf_used == true AND field_numbers_reused == true`
- **Acao:** PAUSAR. Silent data corruption.

### R14 — Sem schema registry em event-driven
- **Padrao:** `event_driven == true AND services_count > 5 AND schema_registry == "nao"`
- **Acao:** AVISAR. Schema drift.

### R15 — 0% refactoring time
- **Padrao:** `refactoring_sprint_allocation == 0%`
- **Acao:** AVISAR. Velocity erosion.

### R16 — Mobile API breaking change sem long notice
- **Padrao:** `mobile_native == true AND api_breaking_notice < 180_days`
- **Acao:** PAUSAR. App store rejection cascade.

### R17 — WordPress sem LTS
- **Padrao:** `wordpress_plugin == true AND lts_policy == "nao"`
- **Acao:** AVISAR. Admin abandonment.

### R18 — Fitness functions sem CI integration
- **Padrao:** `fitness_functions == true AND ci_integrated == false`
- **Acao:** AVISAR. Manual = ignored.

### R19 — Sem migration guide em deprecation
- **Padrao:** `deprecation_announced == true AND migration_guide == "nao"`
- **Acao:** PAUSAR. Customer abandonment.

### R20 — Avro/Protobuf sem compatibility rules
- **Padrao:** `avro_or_protobuf == true AND compatibility_rules == "nao"`
- **Acao:** AVISAR. Producer+consumer break.

### R21 — Upfront big design sem continuous architecture
- **Padrao:** `architecture == "upfront_big_design" AND continuous_review == "nao"`
- **Acao:** AVISAR. Anti-evolutionary.

### R22 — ADRs nao linkados a stories/codigo
- **Padrao:** `adrs_versioned == true AND adrs_linked_to_work == false`
- **Acao:** AVISAR. Disconnected from work.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-18-evolution/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 18)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-18/`
- **Agente da lente:** `agents/modeling/wave-8/lens-18-evolution.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross ~25kB). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=Solo Dev Informal Evolution, B=Startup Lightweight ADRs + SemVer + Canary, C=Mature SaaS Strangler Fig + Expand-Contract + Sunset Headers, D=API-First Public Strict Versioning + Deprecation Policy 90+days, E=Multi-Surface Asymmetric Evolution, F=Legacy Brownfield ACL + Feathers + Mikado, G=Evolutionary Architecture Fitness Functions Continuous). 10 categorias anti-padroes cruzados. 8 categorias heuristicas. 22 regras invalidas R1-R22. |
