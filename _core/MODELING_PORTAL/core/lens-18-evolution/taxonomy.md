---
type: lens_portal_taxonomy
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

# Portal Taxonomy — Lente 18: Modelagem de Evolucao

**Companheiro:** `_core/MODELING_PORTAL/core/lens-18-evolution/axis-cross.md`.

## Filosofia

**Evolucao como Atributo Arquitetural de Primeira Classe.** Sistemas vivem em mudanca permanente. A capacidade de evoluir sem disrupcao e atributo arquitetural critico. Versionamento, migracoes, compatibilidade backward e forward, refatoracoes — tudo isso deve ser modelado com mesma seriedade que features. Codigo legado e ativo quando ainda serve valor.

**ADRs (Architecture Decision Records) como Memoria Navegavel.** Michael Nygard 2011. Cada decisao arquitetural relevante registrada com contexto, alternativas consideradas, decisao, consequencias aceitas, data. Quando time muda ou decisao precisa ser reavaliada, ADR e fonte navegavel. ADRs do Architecture Decision Gate e Stack Decision Gate sao artefatos de primeira classe desta lente.

**Deprecation Policy como Contrato.** RFC 8594 Sunset header + Deprecation header (RFC 9745). Anuncio com antecedencia definida (30/60/90 dias para APIs publicas). Metricas de uso residual antes de remocao (sunset telemetria-driven). Plano de migracao documentado. Suporte paralelo durante janela. Comunicacao segmentada por tipo de consumidor.

**Strangler Fig (Martin Fowler 2004) como Padrao Default para Sistemas Vivos.** Substituir legacy gradualmente atras de facade. Nunca big-bang em sistemas com usuarios. Expand-Contract (Parallel Change) para mudancas de schema/API: Add novo + dual-write + migrate reads + remove old.

**Evolutionary Architecture (Ford+Parsons+Kua 2017).** Fitness functions automatizadas verificam atributos arquiteturais continuamente. Arquitetura como atividade continua, nao upfront design. Continuous Architecture (Hohpe+Woods 2019).

**Codigo Legado como Ativo (Michael Feathers 2004).** _Working Effectively with Legacy Code_. Seam-based testing + Characterization tests pin down comportamento. Mikado Method para refactoring guiado por meta. Boy Scout Rule (Robert Martin): leave code cleaner than you found it.

## Termos canonicos

### ADRs Architecture Decision Records

- **Origem:** Michael Nygard 2011 blog "Documenting Architecture Decisions".
- **MADR (Markdown Any Decision Records).** Community standard format.
- **Y-Statements (Olaf Zimmermann).** "In the context of X, facing concern Y, we decided for Z to achieve W, accepting downside U."
- **Nygard format.** Title + Status + Context + Decision + Consequences.
- **ADR-tools (Nat Pryce).** Bash CLI for ADR generation.
- **Log4brains.** Interactive ADR explorer + web UI.
- **ADR Manager VS Code.** IDE integration.
- **adr-viewer.** GitHub-Pages-ready viewer.
- **ADR linking:** Stories, code, related ADRs, superseded ADRs.

### ADR Practice Levels

- **Nao.** Decisoes oral history.
- **Informais wiki.** Confluence + ad-hoc.
- **Versionados repo.** Markdown em `/docs/adr/`.
- **Versionados + revisao obrigatoria + linkados a stories e codigo.** Full discipline.

### Versioning Strategies

- **SemVer Semantic Versioning 2.0.0.** MAJOR.MINOR.PATCH. semver.org. Industry standard.
- **CalVer Calendar Versioning.** YYYY.MM.DD or YY.0M.PATCH. Ubuntu, pip, etc. calver.org.
- **ZeroVer 0.x.y.** Pre-1.0 forever (anti-pattern usually). 0ver.org.
- **API versioning approaches:**
  - **URL versioning.** `/v1/users`, `/v2/users`. Most common.
  - **Header versioning.** `API-Version: 2`. Cleaner URLs.
  - **Query string versioning.** `?version=2`. Less common.
  - **Content negotiation.** `Accept: application/vnd.example.v2+json`. RESTful purist.

### Migration Patterns

- **Strangler Fig Pattern (Martin Fowler 2004).** Gradually replace legacy with new system behind facade. Most common modern pattern.
- **Branch by Abstraction (Paul Hammant).** Add abstraction layer + migrate consumers behind it.
- **Expand-Contract Parallel Change (Danilo Sato).** Add new schema/API (Expand) + dual-write + migrate reads + remove old (Contract).
- **Dual-Write.** Write to both old + new during transition.
- **Dual-Read.** Read both + reconcile during transition.
- **Big-Bang Migration.** All-or-nothing cut-over. High risk. Used rarely.
- **Blue-Green Migration.** Two complete envs + switch.
- **Canary Migration.** Gradual rollout with metrics.
- **Shadow Traffic.** Production traffic mirrored to new system, response discarded.
- **Anti-Corruption Layer ACL (Evans DDD 2003).** Encapsulate legacy from new bounded contexts. Translation layer.

### Deprecation Patterns (RFC 8594 + RFC 9745)

- **RFC 8594 Sunset HTTP Header.** `Sunset: Sat, 31 Dec 2025 23:59:59 GMT`. IETF standard.
- **Deprecation HTTP Header (RFC 9745).** `Deprecation: true` OR `Deprecation: @1672531200`. IETF published 2025.
- **Link header rel=successor-version.** Point to new version.
- **Sunset metrics.** Track residual usage before removal.
- **Migration guides.** Documentation for consumers.
- **API deprecation notification.** Email + Slack + dashboard + developer portal banner.

### Lifecycle Stages

- **Alpha.** Internal testing.
- **Beta.** External early access.
- **GA General Availability.** Production-ready.
- **Stable.** Long-term support (LTS).
- **Deprecated.** Sunset announced.
- **Removed.** No longer available.
- **EOL End of Life.** No support, no patches.

### Breaking Change Policies

- **APIs publicas:** Breaking change proibido OR major version only OR > 90 days notice + bug bounty for breakage detection.
- **APIs internas:** Negotiated team-to-team.
- **APIs partners:** SLA-driven.
- **API Evolution (Roy Fielding REST):** Versioning vs evolution-by-extension.
- **Backwards Compatibility:** Postel's Law "be conservative in what you do, be liberal in what you accept".
- **Forward Compatibility.** Old client + new server works.
- **N-1 / N+1 Compatibility.** Operate two versions simultaneously.

### Codigo Legado Treatment

- **Working Effectively with Legacy Code (Michael Feathers 2004).** Foundational text.
- **Seams.** Places where behavior can change without modifying source.
- **Characterization Tests.** Pin down current behavior.
- **Mikado Method (Ola Ellnestam + Daniel Brolund).** Goal-graph refactoring.
- **Boy Scout Rule (Robert Martin _Clean Code_).** Leave the code cleaner than you found it.
- **Refactoring (Martin Fowler 1999, 2nd ed 2018).** Code smells + refactoring catalog.

### Architecture Decision Tools

- **adr-tools (Nat Pryce).** CLI for ADR generation.
- **Log4brains.** Interactive ADR explorer.
- **MADR template.** Markdown standard.
- **ADR Manager VS Code.** IDE integration.
- **adr-viewer.** GitHub-Pages-ready viewer.
- **dadr.** Dynamic ADR generator.

### API Change Detection

- **OpenAPI Diff.** Spec change detection.
- **gRPC Buf breaking-change detection.** Protobuf schema evolution.
- **swagger-diff.** OpenAPI 2.0 diff.
- **openapi-diff Tufin OS.** OS tool.
- **GraphQL Inspector.** Schema change tracking.
- **Apollo Schema Reporting.** GraphQL federation.

### Schema Evolution

- **Avro schema evolution.** Backward + forward compatibility rules.
- **Protobuf evolution.** Field numbering + reserved fields + never reuse field numbers.
- **JSON Schema $ref + composition.**
- **Confluent Schema Registry.** Avro+Protobuf+JSON Schema management.
- **Apicurio Registry Red Hat.** OS schema registry.
- **AWS Glue Schema Registry.** AWS-native.

### Database Migrations

- **Flyway.** Versioned + idempotent migrations.
- **Liquibase.** XML/YAML/JSON migrations.
- **Alembic Python.** SQLAlchemy migrations.
- **Active Record Migrations Rails.**
- **TypeORM migrations.**
- **Prisma Migrate.** Modern JS/TS.
- **Diesel migrations Rust.**
- **Sea ORM migrations.**
- **Atlas (Ariga).** Modern declarative schema management.

### Online Schema Migration Tools (Cross Lens-25)

- **Vitess.** YouTube MySQL sharding + online migration.
- **gh-ost GitHub.** Online schema migration MySQL.
- **pt-online-schema-change Percona.** MySQL online migration.
- **pg_repack.** PostgreSQL online VACUUM FULL.
- **lhm Soundcloud.** Large Hadron Migrator.

### Migration Safety Patterns

- **Reversible migrations.** Always test down() before up().
- **Idempotent migrations.** Safe to re-run.
- **Online migrations.** No downtime.
- **Backward-compatible schema changes.** Add columns NULL first.
- **Expand-Contract for DB.** Add + dual-write + migrate reads + remove.
- **Schema versioning.** Track schema version per row OR per table.

### Feature Lifecycle Management (Cross Lens-9)

- **LaunchDarkly Lifecycle.** Beta → GA → Sunset (Galaxy).
- **GrowthBook Lifecycle.** OS.
- **Optimizely Stages.**
- **Statsig Gates lifecycle.**
- **Feature flag cleanup discipline.** Remove dead flags.

### Documentation Evolution

- **Versioned documentation:** Docusaurus, Mintlify, GitBook, ReadMe.io, Stoplight.
- **Diataxis framework (Daniele Procida) (cross lens-29).** Tutorials + How-to + Reference + Explanation.
- **API documentation evolution.** OpenAPI + Stoplight Studio + Redoc.
- **Changelog discipline.** Keep a Changelog format.

### Tech Debt Management

- **Tech Debt Quadrant (Martin Fowler 2009).** Reckless+Inadvertent / Reckless+Deliberate / Prudent+Inadvertent / Prudent+Deliberate.
- **Tech debt registry.** Centralized tracking.
- **Refactoring sprint allocation.** % time per cycle (10-20% typical).
- **Tech debt as P&L item.** Quantified.

### Continuous Architecture

- **Hohpe + Woods _Continuous Architecture in Practice_.** 2019.
- **Ford + Parsons + Kua _Building Evolutionary Architectures_.** 2017.
- **Fitness Functions.** Automated checks for architectural characteristics (performance, security, modularity, coupling, complexity).
- **ArchUnit.** JVM architectural fitness testing.
- **dependency-cruiser.** JS/TS dependency rules.
- **arch-go.** Go architectural testing.

### Event Sourcing Evolution (Cross Lens-11)

- **Event versioning.** Add version field to events.
- **Event upcasting.** Transform old event versions to new on read.
- **Event schema evolution.** Avro/Protobuf in event stream.

### CQRS Evolution

- **Read model rebuilding.** Rebuild projections from events.
- **Side-by-side read models.** Old + new + switch.

### Microservices Versioning Patterns

- **Per-service versioning.** Each service own SemVer.
- **Platform-wide versioning.** Coordinated release.
- **Service contracts via Pact + OpenAPI cross lens-12.**

### Code Archaeology

- **git blame archaeology.** Tracing decisions.
- **Commit history analysis.**
- **CodeScene tools.** Hot-spot analysis + behavioral patterns.

### Software Entropy

- **Second Law of Software Thermodynamics.** Disorder increases unless work done.
- **Brownfield vs Greenfield context.**
- **Maintenance cost curves.** Cost grows non-linearly with codebase age.

### Codebase Age Health Metrics

- **Lines of legacy.** Lines older than N years.
- **Commit frequency.** Active areas vs frozen.
- **Coupling metrics.** Afferent + Efferent + Instability.
- **Code churn.** Files frequently changed.
- **Hotspot analysis (CodeScene).** Frequently-changed + complex code.

## Heuristicas de modelagem

### Quando ADRs formal

- **Equipe > 5 pessoas** = ADRs versionados mandatory.
- **Multi-team** = ADRs + review obligatorio + linkados.
- **Solo dev** = informais wiki OK.

### Quando Strangler Fig vs Big-Bang

- **Sistema com usuarios em production** = Strangler Fig sempre.
- **Big-Bang** apenas em greenfield interno.

### Quando Sunset headers

- **API publica** = RFC 8594 Sunset mandatory.
- **API interna** = opt-in.
- **Sunset telemetria-driven** sempre (track residual usage).

### Quando Breaking change

- **API publica** = janela > 90 dias + major version + bug bounty for breakage detection.
- **API parceiro** = SLA-driven.

### Quando Expand-Contract

- **Schema changes em production** = Expand-Contract obrigatorio.
- **API changes** = Expand-Contract via versioning.

### Quando Anti-Corruption Layer

- **Legacy integration** com bounded context novo = ACL.
- **Vendor APIs** com pivot frequente = ACL.

### Schema evolution

- **Avro/Protobuf** em event-driven (cross lens-11).
- **Schema registry** em microservices > 5.

### Tech debt

- **10-20% sprint allocation** para refactoring.
- **Tech debt registry** em codebase > 100k LOC.

### Fitness functions

- **ArchUnit/dependency-cruiser** em arquitetura modular.
- **Performance + security gates** em CI cross lens-25.

## Referencias bibliograficas

### ADRs

- **Nygard, Michael. "Documenting Architecture Decisions".** 2011 blog.
- **Zimmermann, Olaf.** Y-Statements format.
- **MADR template.** github.com/adr/madr.

### Migration Patterns

- **Fowler, Martin. "Strangler Fig Application".** 2004 blog.
- **Sato, Danilo. "Parallel Change".** Refactoring catalog.
- **Hammant, Paul. "Branch by Abstraction".** Blog.

### Legacy Code

- **Feathers, Michael. _Working Effectively with Legacy Code_.** Prentice Hall 2004. Foundational.
- **Fowler, Martin. _Refactoring_.** Addison-Wesley 1999 (2nd ed 2018).
- **Ellnestam + Brolund. _The Mikado Method_.** Manning 2014.

### Continuous Architecture

- **Hohpe + Woods. _Continuous Architecture in Practice_.** Addison-Wesley 2019.
- **Ford + Parsons + Kua. _Building Evolutionary Architectures_.** O'Reilly 2017 (2nd ed 2023).

### API Evolution

- **RFC 8594.** Sunset HTTP Header. IETF.
- **RFC 9745.** Deprecation HTTP Header. IETF 2025.
- **Fielding, Roy. REST PhD dissertation.** 2000.

### Tech Debt

- **Fowler, Martin. "Tech Debt Quadrant".** 2009 blog.
- **Cunningham, Ward. Original tech debt metaphor 1992.**

## Ferramentas e plataformas

### ADR Tools
- **adr-tools.** Nat Pryce CLI.
- **Log4brains.** Interactive.
- **MADR template.** Markdown.

### Migration
- **Flyway.** DB migration.
- **Liquibase.** DB migration.
- **Atlas.** Modern declarative.

### Online Schema Migration
- **gh-ost.** GitHub MySQL.
- **Vitess.** YouTube MySQL.

### Schema Registry
- **Confluent Schema Registry.** Avro+Protobuf+JSON.
- **Apicurio.** Red Hat OS.

### API Change Detection
- **OpenAPI Diff.**
- **gRPC Buf.**
- **GraphQL Inspector.**

### Fitness Functions
- **ArchUnit.** JVM.
- **dependency-cruiser.** JS/TS.
- **arch-go.** Go.

### Code Archaeology
- **CodeScene.** Hot-spot analysis.
- **git blame + git log.**

## Anti-padroes

### ADR mismatch

- **Sem ADRs em multi-team.** Decisoes perdidas.
- **ADRs sem context.** Future you confused.
- **ADRs nao linkados a codigo/stories.** Disconnected from work.

### Migration mismatch

- **Big-bang em production.** High risk.
- **Strangler Fig sem facade.** Half-migrated.
- **Expand-Contract sem Contract step.** Legacy lingering forever.

### Deprecation mismatch

- **Breaking change sem aviso.** Customer angry.
- **Sunset cego sem telemetria.** Silent breakages.
- **Sem migration guide.** Customer abandonment.

### Versioning mismatch

- **ZeroVer 0.x.y forever.** No commitment signal.
- **Breaking changes em minor versions.** SemVer violation.
- **API publica sem versioning.** Client breakage.

### Legacy mismatch

- **Rewrite vs Refactor sem analise.** Premature rewrite.
- **Strangler sem characterization tests.** Lost behavior.
- **Big rewrite without strangler.** Years of delay.

### Schema mismatch

- **Schema changes sem reversibility.** Hard rollback.
- **Reusing Protobuf field numbers.** Silent data corruption.
- **Sem schema registry em event-driven.** Schema drift.

### Tech debt mismatch

- **Tech debt as residual.** Accumulates.
- **0% refactoring time.** Velocity erosion.
- **Premature refactoring.** YAGNI violation.

### Per-surface mismatch

- **Same deprecation window for all surfaces.** Mobile abandons users.
- **Mobile API breaking change sem long notice.** App store rejection cascade.

### Fitness function mismatch

- **Fitness functions sem CI integration.** Manual = ignored.
- **Fitness functions too strict.** Velocity blocked.

## Conexoes com outras lentes

- **Lente 1 (Dominio):** Bounded contexts evolution.
- **Lente 9 (Variabilidade):** Feature flags + lifecycle management.
- **Lente 10 (Estrutural):** Schema evolution + MDA.
- **Lente 11 (Eventos):** Event sourcing evolution.
- **Lente 12 (Integracoes):** Contract evolution + API versioning.
- **Lente 14 (Acoplamento):** Loose coupling enables evolution.
- **Lente 15 (Oportunidades):** Optionality preservation.
- **Lente 17 (Observabilidade):** Sunset telemetry.
- **Lente 22 (Sistemas):** Architecture evolution.
- **Lente 25 (Release):** Migration patterns + DB migrations.
- **Lente 27 (Times):** ADR review process + ownership.
- **Lente 31 (Surfaces):** Per-surface lifecycle (mobile slow vs web fast).

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (~48kB). ADRs Architecture Decision Records (Nygard 2011+MADR+Y-Statements Zimmermann+adr-tools Pryce+Log4brains+ADR Manager+adr-viewer), ADR Practice Levels, Versioning Strategies (SemVer+CalVer+ZeroVer+URL+Header+Query+Content negotiation), Migration Patterns (Strangler Fig Fowler 2004+Branch by Abstraction Hammant+Expand-Contract Sato+Dual-Write+Dual-Read+Big-Bang+Blue-Green+Canary+Shadow Traffic+ACL Evans DDD), Deprecation Patterns (RFC 8594 Sunset+RFC 9745 Deprecation+Link successor-version+Sunset metrics+Migration guides), Lifecycle Stages (Alpha+Beta+GA+Stable+Deprecated+Removed+EOL), Breaking Change Policies (Postel's Law+Forward+N-1/N+1), Codigo Legado Treatment (Feathers 2004+Seams+Characterization+Mikado+Boy Scout+Refactoring Fowler), API Change Detection (OpenAPI Diff+gRPC Buf+GraphQL Inspector+Apollo), Schema Evolution (Avro+Protobuf+JSON Schema+Confluent Schema Registry+Apicurio+AWS Glue), Database Migrations (Flyway+Liquibase+Alembic+Active Record+TypeORM+Prisma Migrate+Diesel+Sea ORM+Atlas), Online Schema Migration cross lens-25 (Vitess+gh-ost+pt-online-schema-change+pg_repack), Migration Safety Patterns, Feature Lifecycle Management cross lens-9, Documentation Evolution (Docusaurus+Mintlify+GitBook), Tech Debt Management (Quadrant Fowler+Registry+Sprint allocation), Continuous Architecture (Hohpe+Woods 2019+Ford+Parsons+Kua 2017+Fitness Functions+ArchUnit+dependency-cruiser+arch-go), Event Sourcing Evolution cross lens-11, CQRS Evolution, Microservices Versioning Patterns, Code Archaeology (CodeScene+git blame), Software Entropy, Codebase Age Health Metrics. Bibliografia Nygard/Fowler/Sato/Hammant/Feathers/Fowler+Refactoring/Ellnestam+Brolund/Hohpe+Woods/Ford+Parsons+Kua/RFC 8594+9745/Fielding/Cunningham. |
