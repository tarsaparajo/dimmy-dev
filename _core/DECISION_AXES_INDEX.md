# DECISION_AXES_INDEX — indice plano de eixos (DERIVADO)

> **Artefato 100% derivado.** Gerado por `/derive-dag` a partir dos
> `axis-cross.md` do MODELING_PORTAL, junto com o proprio
> `DECISION_AXES_BY_LENS.md`. **Nunca editado a mao** (principio
> "no reverse writes" — `_core/DAG_DERIVATION_CONTRACT.md`).

**Para que serve.** `axis_id` e canonico desde a v1.78.0 e vivia
**apenas dentro da prosa** do DAG e dos axis-cross: nao havia lugar de
onde resolve-lo mecanicamente. `deferred_axes[]` aponta eixos, e nada
podia conferir se o eixo apontado **existe** — um deferral para eixo
inexistente era indistinguivel de um deferral legitimo.

**`source` e o que torna a reescrita de rotulo legivel.** O `axis_id`
deriva do par (lente, rotulo); reescrever o rotulo muda o id. Com a
fonte ao lado, o diff deste indice mostra o par `id_velho -> id_novo`
**na mesma fonte** — e a reescrita deixa de parecer um eixo que sumiu
somado a outro que nasceu.

**Total de eixos:** 1546

| axis_id | Lente | Rotulo | Fonte |
|---|---:|---|---|
| `lens-01.adocao-de-ddd` | 1 | Adocao de DDD | `core/lens-01-domain/axis-cross.md` |
| `lens-01.aggregate-composition-v1-13-0` | 1 | Aggregate Composition (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.aggregate-identifier-strategy-v1-13-0` | 1 | Aggregate Identifier Strategy (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.aggregate-root-rule` | 1 | Aggregate Root rule | `core/lens-01-domain/axis-cross.md` |
| `lens-01.aggregate-size` | 1 | Aggregate size | `core/lens-01-domain/axis-cross.md` |
| `lens-01.aggregate-sizing-strategy-v1-13-0` | 1 | Aggregate sizing strategy (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.context-integration-patterns` | 1 | Context integration patterns | `core/lens-01-domain/axis-cross.md` |
| `lens-01.context-map-maturity` | 1 | Context Map maturity | `core/lens-01-domain/axis-cross.md` |
| `lens-01.conway-s-law-posture-v1-13-0` | 1 | Conway's Law posture (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.ddd-em-ai-native-v1-13-0` | 1 | DDD em AI-Native (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.ddd-em-es-cqrs-v1-13-0` | 1 | DDD em ES + CQRS (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.ddd-em-multi-tenant-v1-13-0` | 1 | DDD em Multi-Tenant (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.discovery-cadence` | 1 | Discovery cadence | `core/lens-01-domain/axis-cross.md` |
| `lens-01.discovery-technique` | 1 | Discovery technique | `core/lens-01-domain/axis-cross.md` |
| `lens-01.domain-event-style-v1-13-0` | 1 | Domain Event style (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.domain-event-versioning-v1-13-0` | 1 | Domain Event versioning (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.domain-service-vs-application-service` | 1 | Domain Service vs Application Service | `core/lens-01-domain/axis-cross.md` |
| `lens-01.dsl-usage` | 1 | DSL usage | `core/lens-01-domain/axis-cross.md` |
| `lens-01.estrategia-de-evolucao-do-modelo` | 1 | Estrategia de evolucao do modelo | `core/lens-01-domain/axis-cross.md` |
| `lens-01.event-storming-variant-primaria-v1-13-0` | 1 | Event Storming Variant primaria (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.event-storming-workshop-steps-v1-13-0` | 1 | Event Storming workshop steps (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.eventstorming-variant-v1-13-0` | 1 | EventStorming variant (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.evolution-strategy` | 1 | Evolution strategy | `core/lens-01-domain/axis-cross.md` |
| `lens-01.factory-pattern` | 1 | Factory Pattern | `core/lens-01-domain/axis-cross.md` |
| `lens-01.factory-pattern-variant-v1-13-0` | 1 | Factory Pattern variant (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.granularidade-de-bounded-contexts` | 1 | Granularidade de bounded contexts | `core/lens-01-domain/axis-cross.md` |
| `lens-01.hotspot-resolution-protocol-v1-13-0` | 1 | Hotspot Resolution Protocol (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.inverse-conway-maneuver` | 1 | Inverse Conway Maneuver | `core/lens-01-domain/axis-cross.md` |
| `lens-01.legacy-refactoring-approach-v1-13-0` | 1 | Legacy Refactoring approach (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.materializacao-da-linguagem-ubiqua` | 1 | Materializacao da linguagem ubiqua | `core/lens-01-domain/axis-cross.md` |
| `lens-01.modeling-collaboration` | 1 | Modeling collaboration | `core/lens-01-domain/axis-cross.md` |
| `lens-01.object-calisthenics-v1-13-0` | 1 | Object Calisthenics (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.padrao-de-relacionamento-entre-contextos` | 1 | Padrao de relacionamento entre contextos | `core/lens-01-domain/axis-cross.md` |
| `lens-01.process-manager-adoption-v1-13-0` | 1 | Process Manager adoption (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.profundidade-ddd` | 1 | Profundidade DDD | `core/lens-01-domain/axis-cross.md` |
| `lens-01.reactive-ddd-v1-13-0` | 1 | Reactive DDD (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.repository-pattern` | 1 | Repository Pattern | `core/lens-01-domain/axis-cross.md` |
| `lens-01.repository-pattern-variant-v1-13-0` | 1 | Repository Pattern variant (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.specification-usage-style-v1-13-0` | 1 | Specification usage style (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.specifications-usage` | 1 | Specifications usage | `core/lens-01-domain/axis-cross.md` |
| `lens-01.subdomain-classification` | 1 | Subdomain classification | `core/lens-01-domain/axis-cross.md` |
| `lens-01.subdomain-investment-strategy-v1-13-0` | 1 | Subdomain investment strategy (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.t2m-pattern-v1-13-0` | 1 | T2M Pattern (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.t2m-tool-v1-13-0` | 1 | T2M Tool (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-01.team-topology-alignment` | 1 | Team Topology alignment | `core/lens-01-domain/axis-cross.md` |
| `lens-01.tecnica-de-descoberta-predominante` | 1 | Tecnica de descoberta predominante | `core/lens-01-domain/axis-cross.md` |
| `lens-01.ubiquitous-language-enforcement` | 1 | Ubiquitous language enforcement | `core/lens-01-domain/axis-cross.md` |
| `lens-01.value-object-usage` | 1 | Value Object usage | `core/lens-01-domain/axis-cross.md` |
| `lens-01.workflow-engine-ddd-v1-13-0` | 1 | Workflow Engine + DDD (v1.13.0+) | `core/lens-01-domain/axis-cross.md` |
| `lens-02.formato-predominante-de-requisito` | 2 | Formato predominante de requisito | `core/lens-02-requirements/axis-cross.md` |
| `lens-02.granularidade-de-agrupamento-v1-13-0` | 2 | Granularidade de agrupamento (v1.13.0+) | `core/lens-02-requirements/axis-cross.md` |
| `lens-02.origem-dos-requisitos` | 2 | Origem dos requisitos | `core/lens-02-requirements/axis-cross.md` |
| `lens-02.profundidade-de-rastreabilidade` | 2 | Profundidade de rastreabilidade | `core/lens-02-requirements/axis-cross.md` |
| `lens-02.tecnica-de-descoberta-predominante-v1-13-0` | 2 | Tecnica de descoberta predominante (v1.13.0+) | `core/lens-02-requirements/axis-cross.md` |
| `lens-02.tecnica-de-priorizacao-principal` | 2 | Tecnica de priorizacao principal | `core/lens-02-requirements/axis-cross.md` |
| `lens-02.tratamento-de-hipoteses-v1-13-0` | 2 | Tratamento de hipoteses (v1.13.0+) | `core/lens-02-requirements/axis-cross.md` |
| `lens-02.tratamento-de-negative-scope` | 2 | Tratamento de negative scope | `core/lens-02-requirements/axis-cross.md` |
| `lens-02.tratamento-de-nfrs` | 2 | Tratamento de NFRs | `core/lens-02-requirements/axis-cross.md` |
| `lens-03.acid-vs-base` | 3 | ACID vs BASE | `core/lens-03-data/axis-cross.md` |
| `lens-03.ann-algorithm-v1-13-0` | 3 | ANN algorithm (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.audit-tables` | 3 | Audit tables | `core/lens-03-data/axis-cross.md` |
| `lens-03.backup-dr` | 3 | Backup + DR | `core/lens-03-data/axis-cross.md` |
| `lens-03.backup-dr-strategy-v1-13-0` | 3 | Backup + DR strategy (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.cache-eviction-policy-v1-13-0` | 3 | Cache eviction policy (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.cache-stampede-mitigation-v1-13-0` | 3 | Cache stampede mitigation (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.caching-strategy-v1-13-0` | 3 | Caching strategy (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.catalog-service-v1-13-0` | 3 | Catalog service (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.categorias-de-banco` | 3 | Categorias de banco | `core/lens-03-data/axis-cross.md` |
| `lens-03.cdc-adoption` | 3 | CDC adoption | `core/lens-03-data/axis-cross.md` |
| `lens-03.cdn-caching-v1-13-0` | 3 | CDN caching (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.chunking-strategy-rag-v1-13-0` | 3 | Chunking strategy RAG (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.compute-engine-warehouse` | 3 | Compute engine (warehouse) | `core/lens-03-data/axis-cross.md` |
| `lens-03.compute-engine-warehouse-v1-13-0` | 3 | Compute engine warehouse (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.confidential-computing-v1-13-0` | 3 | Confidential Computing (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.crdt-adoption-v1-13-0` | 3 | CRDT adoption (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.crdt-type-usage-v1-13-0` | 3 | CRDT type usage (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.cross-tier-query-strategy-v1-13-0` | 3 | Cross-tier query strategy (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.data-catalog` | 3 | Data Catalog | `core/lens-03-data/axis-cross.md` |
| `lens-03.data-contract-specification-v1-13-0` | 3 | Data Contract Specification (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.data-contracts` | 3 | Data Contracts | `core/lens-03-data/axis-cross.md` |
| `lens-03.data-mesh-adoption` | 3 | Data Mesh adoption | `core/lens-03-data/axis-cross.md` |
| `lens-03.data-quality` | 3 | Data Quality | `core/lens-03-data/axis-cross.md` |
| `lens-03.data-quality-dimensions-tracked-v1-13-0` | 3 | Data Quality Dimensions tracked (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.dbt-adoption-v1-13-0` | 3 | dbt adoption (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.differential-privacy-v1-13-0` | 3 | Differential Privacy (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.distributed-consistency` | 3 | Distributed consistency | `core/lens-03-data/axis-cross.md` |
| `lens-03.embedding-model-versioning-detailed-v1-13-0` | 3 | Embedding model versioning detailed (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.embedding-model-versioning-v1-13-0` | 3 | Embedding model versioning (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.encryption` | 3 | Encryption | `core/lens-03-data/axis-cross.md` |
| `lens-03.estrategia-de-id` | 3 | Estrategia de ID | `core/lens-03-data/axis-cross.md` |
| `lens-03.estrategia-de-schema-evolution` | 3 | Estrategia de schema evolution | `core/lens-03-data/axis-cross.md` |
| `lens-03.federated-learning-v1-13-0` | 3 | Federated Learning (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.graph-db-query-language-v1-13-0` | 3 | Graph DB query language (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.hot-key-mitigation-v1-13-0` | 3 | Hot Key Mitigation (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.hot-warm-cold-tiering-automation-v1-13-0` | 3 | Hot/Warm/Cold tiering automation (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.hybrid-search` | 3 | Hybrid search | `core/lens-03-data/axis-cross.md` |
| `lens-03.id-strategy-detailed-v1-13-0` | 3 | ID strategy detailed (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.id-style-v1-13-0` | 3 | ID style (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.indexing-posture` | 3 | Indexing posture | `core/lens-03-data/axis-cross.md` |
| `lens-03.indexing-review-cadence-v1-13-0` | 3 | Indexing review cadence (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.isolation-level` | 3 | Isolation level | `core/lens-03-data/axis-cross.md` |
| `lens-03.k-anonymity-l-diversity-t-closeness-v1-13-0` | 3 | k-Anonymity / l-Diversity / t-Closeness (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.lakehouse-format` | 3 | Lakehouse format | `core/lens-03-data/axis-cross.md` |
| `lens-03.lambda-vs-kappa-v1-13-0` | 3 | Lambda vs Kappa (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.lazy-vs-eager-loading-v1-13-0` | 3 | Lazy vs Eager Loading (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.lineage` | 3 | Lineage | `core/lens-03-data/axis-cross.md` |
| `lens-03.medallion-layers` | 3 | Medallion layers | `core/lens-03-data/axis-cross.md` |
| `lens-03.migration-strategy` | 3 | Migration strategy | `core/lens-03-data/axis-cross.md` |
| `lens-03.migration-tool-v1-13-0` | 3 | Migration tool (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.modelo-de-consistencia-por-bounded-context` | 3 | Modelo de consistencia por bounded context | `core/lens-03-data/axis-cross.md` |
| `lens-03.multi-tenancy-isolation` | 3 | Multi-tenancy isolation | `core/lens-03-data/axis-cross.md` |
| `lens-03.multi-tenant-data-strategy-v1-13-0` | 3 | Multi-tenant data strategy (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.normalizacao` | 3 | Normalizacao | `core/lens-03-data/axis-cross.md` |
| `lens-03.online-migration-tools` | 3 | Online migration tools | `core/lens-03-data/axis-cross.md` |
| `lens-03.open-table-format-v1-13-0` | 3 | Open Table Format (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.openlineage-adoption-v1-13-0` | 3 | OpenLineage adoption (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.orm-framework-v1-13-0` | 3 | ORM framework (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.orm-pattern-v1-13-0` | 3 | ORM pattern (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.paradigma-primario` | 3 | Paradigma primario | `core/lens-03-data/axis-cross.md` |
| `lens-03.politica-de-retencao` | 3 | Politica de retencao | `core/lens-03-data/axis-cross.md` |
| `lens-03.posicao-cqrs` | 3 | Posicao CQRS | `core/lens-03-data/axis-cross.md` |
| `lens-03.privacy-enforcement` | 3 | Privacy enforcement | `core/lens-03-data/axis-cross.md` |
| `lens-03.re-embed-strategy-v1-13-0` | 3 | Re-embed strategy (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.replication-mode` | 3 | Replication mode | `core/lens-03-data/axis-cross.md` |
| `lens-03.replication-strategy` | 3 | Replication strategy | `core/lens-03-data/axis-cross.md` |
| `lens-03.resharding-strategy-v1-13-0` | 3 | Resharding strategy (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.right-to-erasure` | 3 | Right to Erasure | `core/lens-03-data/axis-cross.md` |
| `lens-03.sharding-strategy` | 3 | Sharding strategy | `core/lens-03-data/axis-cross.md` |
| `lens-03.soft-delete-vs-hard-delete` | 3 | Soft delete vs hard delete | `core/lens-03-data/axis-cross.md` |
| `lens-03.tier-de-armazenamento` | 3 | Tier de armazenamento | `core/lens-03-data/axis-cross.md` |
| `lens-03.unit-of-work-identity-map-v1-13-0` | 3 | Unit of Work + Identity Map (v1.13.0+) | `core/lens-03-data/axis-cross.md` |
| `lens-03.vector-store` | 3 | Vector store | `core/lens-03-data/axis-cross.md` |
| `lens-03.warehouse-adoption` | 3 | Warehouse adoption | `core/lens-03-data/axis-cross.md` |
| `lens-04.actor-model-adoption-v1-13-0` | 4 | Actor Model adoption (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.agent-autonomy-level-v1-13-0` | 4 | Agent Autonomy Level (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.agent-decision-matrix-v1-13-0` | 4 | Agent Decision Matrix (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.agent-memory-pattern-v1-13-0` | 4 | Agent Memory pattern (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.at-least-once-vs-exactly-once` | 4 | At-least-once vs exactly-once | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.bdd-coverage` | 4 | BDD coverage | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.bdd-framework-per-language-v1-13-0` | 4 | BDD framework per language (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.bdd-mobile-cross-platform-v1-13-0` | 4 | BDD mobile/cross-platform (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.behavior-baseline-tests-v1-13-0` | 4 | Behavior Baseline Tests (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.behavior-trees-game-ai` | 4 | Behavior Trees (Game AI) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.behavior-trees-game-ai-v1-13-0` | 4 | Behavior Trees Game AI (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.causal-ordering` | 4 | Causal ordering | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.cenario-format` | 4 | Cenario format | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.circuit-breaker-usage` | 4 | Circuit breaker usage | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.cobertura-de-cenarios` | 4 | Cobertura de cenarios | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.compensation-pattern` | 4 | Compensation pattern | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.compensation-strategy-v1-13-0` | 4 | Compensation strategy (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.consumer-driven-contracts-adoption-v1-13-0` | 4 | Consumer-Driven Contracts adoption (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.contract-testing-tool-v1-13-0` | 4 | Contract Testing tool (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.coverage-matrix-per-criticality-v1-13-0` | 4 | Coverage matrix per criticality (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.distributed-locks-v1-13-0` | 4 | Distributed locks (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.dlq-retention` | 4 | DLQ + retention | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.documentacao-viva` | 4 | Documentacao viva | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.exception-handling` | 4 | Exception handling | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.formato-dos-cenarios` | 4 | Formato dos cenarios | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.functional-purity` | 4 | Functional purity | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.granularidade-de-maquina-de-estado` | 4 | Granularidade de maquina de estado | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.guardrails-framework-v1-13-0` | 4 | Guardrails Framework (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.hot-warm-cold-classification` | 4 | Hot/Warm/Cold classification | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.idempotency-key-provenance` | 4 | Idempotency key provenance | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.idempotency-strategy` | 4 | Idempotency strategy | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.living-documentation-publication-v1-13-0` | 4 | Living Documentation publication (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.living-documentation-tool-v1-13-0` | 4 | Living Documentation tool (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.llm-eval-framework-v1-13-0` | 4 | LLM Eval Framework (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.petri-nets-v1-13-0` | 4 | Petri Nets (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.posicao-em-idempotencia` | 4 | Posicao em idempotencia | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.postura-sobre-comportamento-de-agentes-ia` | 4 | Postura sobre comportamento de agentes IA | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.process-calculi-v1-13-0` | 4 | Process Calculi (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.property-based-testing` | 4 | Property-based testing | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.property-based-testing-posture-v1-13-0` | 4 | Property-based testing posture (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.react-reflection-tool-use-v1-13-0` | 4 | ReAct + Reflection + Tool Use (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.reactive-operators-discipline-v1-13-0` | 4 | Reactive operators discipline (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.reactive-state-management-v1-13-0` | 4 | Reactive State Management (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.regressao-semantica-detection-strategy-v1-13-0` | 4 | Regressao Semantica detection strategy (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.result-type-variant-per-language-v1-13-0` | 4 | Result Type variant per language (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.retry-budget-v1-13-0` | 4 | Retry Budget (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.rule-expressiveness-v1-13-0` | 4 | Rule expressiveness (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.saga-orchestration` | 4 | Saga orchestration | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.side-effect-isolation` | 4 | Side effect isolation | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.state-machine-formality` | 4 | State machine formality | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.state-management-pattern` | 4 | State management pattern | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.state-modeling-tool-v1-13-0` | 4 | State modeling tool (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.statechart-concurrency-v1-13-0` | 4 | Statechart concurrency (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.statechart-visualization` | 4 | Statechart visualization | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.three-amigos-cadence-v1-13-0` | 4 | Three Amigos cadence (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.tratamento-de-policies` | 4 | Tratamento de policies | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.uml-2-5-pseudostates-v1-13-0` | 4 | UML 2.5 pseudostates (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.workflow-engine` | 4 | Workflow engine | `core/lens-04-behavior/axis-cross.md` |
| `lens-04.workflow-patterns-coverage-v1-13-0` | 4 | Workflow Patterns coverage (v1.13.0+) | `core/lens-04-behavior/axis-cross.md` |
| `lens-05.aarrr-pirate-metrics-v1-13-0` | 5 | AARRR Pirate Metrics (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.accessibility-tooling-v1-13-0` | 5 | Accessibility tooling (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.activation-funnel-platform-v1-13-0` | 5 | Activation funnel platform (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.adaptive-ui-progressive-disclosure-v1-13-0` | 5 | Adaptive UI / Progressive Disclosure (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.aha-moment-definition-v1-13-0` | 5 | Aha Moment definition (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.atag-uaag-awareness-v1-13-0` | 5 | ATAG / UAAG awareness (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.behavioral-design-framework-v1-13-0` | 5 | Behavioral Design framework (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.conversational-ux-ai-v1-13-0` | 5 | Conversational UX (AI) (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.conversational-ux-framework-ai-v1-13-0` | 5 | Conversational UX framework (AI) (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.core-web-vitals-tracking-v1-13-0` | 5 | Core Web Vitals tracking (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.cross-device-sync-pattern-v1-13-0` | 5 | Cross-device sync pattern (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.cross-superficie` | 5 | Cross-superficie | `core/lens-05-experience/axis-cross.md` |
| `lens-05.dark-patterns` | 5 | Dark Patterns | `core/lens-05-experience/axis-cross.md` |
| `lens-05.dark-patterns-awareness-v1-13-0` | 5 | Dark Patterns awareness (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.deceptive-design-audit-v1-13-0` | 5 | Deceptive Design audit (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.design-sprint-adoption-v1-13-0` | 5 | Design Sprint adoption (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.design-system-docs-v1-13-0` | 5 | Design System docs (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.design-system-v1-13-0` | 5 | Design System (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.eaa-2025-compliance-eu-v1-13-0` | 5 | EAA 2025 compliance EU (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.estados-de-ui` | 5 | Estados de UI | `core/lens-05-experience/axis-cross.md` |
| `lens-05.estrategia-cross-superficie` | 5 | Estrategia cross-superficie | `core/lens-05-experience/axis-cross.md` |
| `lens-05.estrategia-de-internacionalizacao` | 5 | Estrategia de internacionalizacao | `core/lens-05-experience/axis-cross.md` |
| `lens-05.estrategia-i18n` | 5 | Estrategia i18n | `core/lens-05-experience/axis-cross.md` |
| `lens-05.flow-friction-awareness-v1-13-0` | 5 | Flow + Friction awareness (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.granularidade-de-personas` | 5 | Granularidade de personas | `core/lens-05-experience/axis-cross.md` |
| `lens-05.heart-framework-v1-13-0` | 5 | HEART Framework (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.heuristic-evaluation-v1-13-0` | 5 | Heuristic Evaluation (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.inclusive-design-v1-13-0` | 5 | Inclusive Design (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.information-architecture-framework-v1-13-0` | 5 | Information Architecture framework (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.jtbd-framework-v1-13-0` | 5 | JTBD framework (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.latencia-percebida-nfr` | 5 | Latencia percebida NFR | `core/lens-05-experience/axis-cross.md` |
| `lens-05.lean-ux-adoption-v1-13-0` | 5 | Lean UX adoption (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.microcopy-framework-v1-13-0` | 5 | Microcopy framework (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.offline-first-pattern-v1-13-0` | 5 | Offline-First Pattern (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.onboarding` | 5 | Onboarding | `core/lens-05-experience/axis-cross.md` |
| `lens-05.onboarding-tool-v1-13-0` | 5 | Onboarding tool (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.optimistic-ui-pattern-v1-13-0` | 5 | Optimistic UI pattern (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.performance-budgets-v1-13-0` | 5 | Performance Budgets (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.persona-spectrum-awareness-v1-13-0` | 5 | Persona Spectrum awareness (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.persona-type-v1-13-0` | 5 | Persona type (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.postura-em-acessibilidade` | 5 | Postura em acessibilidade | `core/lens-05-experience/axis-cross.md` |
| `lens-05.postura-em-dark-patterns` | 5 | Postura em dark patterns | `core/lens-05-experience/axis-cross.md` |
| `lens-05.profundidade-de-pesquisa` | 5 | Profundidade de pesquisa | `core/lens-05-experience/axis-cross.md` |
| `lens-05.progressive-loading-v1-13-0` | 5 | Progressive Loading (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.prototyping-tool-v1-13-0` | 5 | Prototyping tool (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.researchops-as-discipline-v1-13-0` | 5 | ResearchOps as discipline (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.responsive-design-strategy-v1-13-0` | 5 | Responsive Design strategy (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.rum-product-v1-13-0` | 5 | RUM product (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.satisfaction-metric-v1-13-0` | 5 | Satisfaction metric (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.screen-reader-testing-v1-13-0` | 5 | Screen reader testing (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.section-508-en-301-549-ada-aoda-v1-13-0` | 5 | Section 508 / EN 301 549 / ADA / AODA (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.service-design-adoption-v1-13-0` | 5 | Service Design adoption (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.skeleton-screens-adoption-v1-13-0` | 5 | Skeleton screens adoption (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.synthetic-monitoring-v1-13-0` | 5 | Synthetic monitoring (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.tone-of-voice-framework-v1-13-0` | 5 | Tone of Voice framework (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.tratamento-de-estados-de-ui` | 5 | Tratamento de estados de UI | `core/lens-05-experience/axis-cross.md` |
| `lens-05.ttv-time-to-value-tracking-v1-13-0` | 5 | TTV (Time to Value) tracking (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.ucd-framework-v1-13-0` | 5 | UCD framework (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.universal-design-v1-13-0` | 5 | Universal Design (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.usability-metric-v1-13-0` | 5 | Usability metric (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.user-testing-methodology-v1-13-0` | 5 | User Testing methodology (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.ux-research-repository-tool-v1-13-0` | 5 | UX Research Repository tool (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.wai-aria-usage-v1-13-0` | 5 | WAI-ARIA usage (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.wcag-principles-pour-v1-13-0` | 5 | WCAG Principles POUR (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.wcag-version-target-v1-13-0` | 5 | WCAG version target (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.web-vitals-js-library-v1-13-0` | 5 | Web Vitals JS library (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-05.wireframing-tool-v1-13-0` | 5 | Wireframing tool (v1.13.0+) | `core/lens-05-experience/axis-cross.md` |
| `lens-06.app-shell-pattern-adoption-v1-13-0` | 6 | App Shell Pattern adoption (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.atomic-design-adoption-v1-13-0` | 6 | Atomic Design adoption (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.breakpoint-strategy-v1-51-0` | 6 | Breakpoint strategy (v1.51.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.bundle-analyzer-adoption-v1-13-0` | 6 | Bundle Analyzer adoption (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.cache-cliente` | 6 | Cache cliente | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.cache-strategy-workbox-v1-13-0` | 6 | Cache strategy Workbox (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.client-state-library-v1-13-0` | 6 | Client State library (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.composition-hierarchy-macro-v1-13-0` | 6 | Composition Hierarchy macro (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.critical-css-extraction-v1-13-0` | 6 | Critical CSS extraction (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.edge-kv-edge-databases-v1-13-0` | 6 | Edge KV / Edge Databases (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.edge-rendering-platform-v1-13-0` | 6 | Edge Rendering platform (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.estrategia-de-bundling` | 6 | Estrategia de bundling | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.estrategia-de-cache-cliente` | 6 | Estrategia de cache cliente | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.fluid-vs-adaptive-layout-v1-51-0` | 6 | Fluid vs adaptive layout (v1.51.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.form-state-library-v1-13-0` | 6 | Form State library (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.headless-cms-product-v1-13-0` | 6 | Headless CMS product (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.headless-commerce-product-v1-13-0` | 6 | Headless Commerce product (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.html-over-the-wire-adoption-v1-13-0` | 6 | HTML-over-the-wire adoption (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.hydration-strategy-v1-13-0` | 6 | Hydration strategy (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.indexeddb-library-v1-13-0` | 6 | IndexedDB library (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.islands-architecture-adoption-v1-13-0` | 6 | Islands Architecture adoption (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.layout-reflow-per-tier-v1-51-0` | 6 | Layout reflow per tier (v1.51.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.layout-shell-library-v1-13-0` | 6 | Layout Shell library (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.mach-adoption-v1-13-0` | 6 | MACH adoption (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.meta-framework-choice-v1-13-0` | 6 | Meta-framework choice (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.modelo-de-deep-linking` | 6 | Modelo de deep linking | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.modelo-de-estado` | 6 | Modelo de estado | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.modelo-de-estado-da-aplicacao` | 6 | Modelo de estado da aplicacao | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.modelo-de-renderizacao` | 6 | Modelo de renderizacao | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.modelo-de-roteamento` | 6 | Modelo de roteamento | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.module-federation-webpack-5-v1-13-0` | 6 | Module Federation (Webpack 5) (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.mpa-revival-approach-v1-13-0` | 6 | MPA Revival approach (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.navigation-transformation-v1-51-0` | 6 | Navigation transformation (v1.51.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.performance-budget-per-route-v1-13-0` | 6 | Performance budget per route (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.postura-headless` | 6 | Postura headless | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.postura-microfrontends` | 6 | Postura microfrontends | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.postura-pwa` | 6 | Postura PWA | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.protected-routes-pattern-v1-13-0` | 6 | Protected routes pattern (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.react-server-components-adoption-v1-13-0` | 6 | React Server Components adoption (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.resource-hints-adoption-v1-13-0` | 6 | Resource Hints adoption (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.routing-approach-v1-13-0` | 6 | Routing approach (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.routing-features-advanced-v1-13-0` | 6 | Routing features advanced (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.routing-features-v1-13-0` | 6 | Routing features (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.server-actions-adoption-v1-13-0` | 6 | Server Actions adoption (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.server-state-library-v1-13-0` | 6 | Server State library (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.service-worker-pattern-v1-13-0` | 6 | Service Worker pattern (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.streaming-ssr-adoption-v1-13-0` | 6 | Streaming SSR adoption (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.sub-design-systems-por-client-v0-14-0` | 6 | Sub-design-systems por client (v0.14.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.ui-macro-por-superficie` | 6 | UI Macro por superficie | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-06.url-state-library-v1-13-0` | 6 | URL State library (v1.13.0+) | `core/lens-06-ui-macro/axis-cross.md` |
| `lens-07.animation-library-v1-13-0` | 7 | Animation library (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.animation-patterns-canonical-v1-13-0` | 7 | Animation patterns canonical (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.aria-per-component-v1-13-0` | 7 | ARIA per component (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.aria-per-component-verified-v1-13-0` | 7 | ARIA per component verified (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.capacitor-cordova-web-mobile-bridge-v1-13-0` | 7 | Capacitor/Cordova Web→Mobile bridge (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.charting-library-v1-52-0` | 7 | Charting library (v1.52.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.command-palette-v1-52-0` | 7 | Command palette (v1.52.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.component-documentation-platform-v1-13-0` | 7 | Component documentation platform (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.component-generators-v1-13-0` | 7 | Component generators (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.component-library-choice-v1-13-0` | 7 | Component library choice (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.component-packaging-v1-13-0` | 7 | Component packaging (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.component-states-canonical-v1-13-0` | 7 | Component states canonical (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.component-story-format-v1-13-0` | 7 | Component Story Format (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.component-testing-approach-v1-13-0` | 7 | Component testing approach (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.component-variants-strategy-v1-13-0` | 7 | Component variants strategy (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.compound-components-pattern-v1-13-0` | 7 | Compound Components pattern (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.container-level-adaptivity-v1-51-0` | 7 | Container-level adaptivity (v1.51.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.controlled-vs-uncontrolled-discipline-v1-13-0` | 7 | Controlled vs Uncontrolled discipline (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.data-grid-library-v1-52-0` | 7 | Data grid library (v1.52.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.date-calendar-library-v1-52-0` | 7 | Date-calendar library (v1.52.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.design-tokens-spec-adoption-v1-13-0` | 7 | Design Tokens spec adoption (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.drag-and-drop-toolkit-v1-52-0` | 7 | Drag-and-drop toolkit (v1.52.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.estrategia-cross-runtime` | 7 | Estrategia cross-runtime | `core/lens-07-components/axis-cross.md` |
| `lens-07.estrategia-de-variantes` | 7 | Estrategia de variantes | `core/lens-07-components/axis-cross.md` |
| `lens-07.file-upload-pipeline-v1-52-0` | 7 | File upload pipeline (v1.52.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.form-library-v1-13-0` | 7 | Form library (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.headless-components-pattern-v1-13-0` | 7 | Headless Components pattern (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.headless-ui-library-v1-13-0` | 7 | Headless UI library (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.hierarquia-de-composicao` | 7 | Hierarquia de composicao | `core/lens-07-components/axis-cross.md` |
| `lens-07.kmp-maui-flutter-cross-platform-v1-13-0` | 7 | KMP/MAUI/Flutter cross-platform (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.modelo-de-tema` | 7 | Modelo de tema | `core/lens-07-components/axis-cross.md` |
| `lens-07.node-based-canvas-library-v1-52-0` | 7 | Node-based canvas library (v1.52.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.padroes-de-composicao-privilegiados` | 7 | Padroes de composicao privilegiados | `core/lens-07-components/axis-cross.md` |
| `lens-07.politica-de-acessibilidade-per-componente` | 7 | Politica de acessibilidade per componente | `core/lens-07-components/axis-cross.md` |
| `lens-07.politica-de-design-tokens` | 7 | Politica de design tokens | `core/lens-07-components/axis-cross.md` |
| `lens-07.react-aria-react-spectrum-adobe-v1-13-0` | 7 | react-aria/react-spectrum Adobe (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.rendering-technology-v1-51-0` | 7 | Rendering technology (v1.51.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.rich-text-editor-framework-v1-52-0` | 7 | Rich text editor framework (v1.52.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.shader-authoring-approach-v1-51-0` | 7 | Shader authoring approach (v1.51.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.smooth-scroll-engine-v1-51-0` | 7 | Smooth-scroll engine (v1.51.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.storybook-alternative-v1-13-0` | 7 | Storybook alternative (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.storybook-ou-equivalente` | 7 | Storybook ou equivalente | `core/lens-07-components/axis-cross.md` |
| `lens-07.storybook-testing-v1-13-0` | 7 | Storybook testing (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.storybook-version-v1-13-0` | 7 | Storybook version (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.styling-library-v1-13-0` | 7 | Styling library (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.theme-switcher-library-v1-13-0` | 7 | Theme switcher library (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.toast-notification-sourcing-v1-52-0` | 7 | Toast-notification sourcing (v1.52.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.token-architecture-layers-v1-13-0` | 7 | Token architecture layers (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.token-categories-canonical-v1-13-0` | 7 | Token categories canonical (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.token-transformation-tool-v1-13-0` | 7 | Token transformation tool (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.universal-cross-platform-stack-v1-13-0` | 7 | Universal cross-platform stack (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.validation-schema-v1-13-0` | 7 | Validation schema (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.versionamento-da-biblioteca` | 7 | Versionamento da biblioteca | `core/lens-07-components/axis-cross.md` |
| `lens-07.virtualization-library-v1-52-0` | 7 | Virtualization library (v1.52.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.visual-regression-tool-v1-13-0` | 7 | Visual Regression tool (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-07.wai-aria-apg-adoption-v1-13-0` | 7 | WAI-ARIA APG adoption (v1.13.0+) | `core/lens-07-components/axis-cross.md` |
| `lens-08.a-b-test-infrastructure-cross-lens-26-v1-13-0` | 8 | A/B test infrastructure (cross lens-26) (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.a11y-testing-tool-v1-13-0` | 8 | a11y testing tool (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.ai-evals-tool-cross-lens-21-v1-13-0` | 8 | AI evals tool (cross lens-21) (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.ai-testing-maturity-cross-lens-21-v1-13-0` | 8 | AI testing maturity (cross lens-21) (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.atdd-adoption-v1-13-0` | 8 | ATDD adoption (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.bdd-framework-v1-13-0` | 8 | BDD framework (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.camadas-obrigatorias` | 8 | Camadas obrigatorias | `core/lens-08-tests/axis-cross.md` |
| `lens-08.chaos-engineering-tool-v1-13-0` | 8 | Chaos engineering tool (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.cobertura-minima` | 8 | Cobertura minima | `core/lens-08-tests/axis-cross.md` |
| `lens-08.continuous-testing-in-production-v1-13-0` | 8 | Continuous testing in production (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.contract-testing-maturity-cross-lens-12-v1-13-0` | 8 | Contract testing maturity (cross lens-12) (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.contract-testing-tool-v1-13-0` | 8 | Contract testing tool (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.coverage-threshold-target-v1-13-0` | 8 | Coverage threshold target (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.coverage-tool-v1-13-0` | 8 | Coverage tool (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.dast-tool-cross-lens-25-v1-13-0` | 8 | DAST tool (cross lens-25) (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.dependency-audit-tool-v1-13-0` | 8 | Dependency audit tool (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.device-farm-provider-v1-13-0` | 8 | Device farm provider (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.e2e-framework-v1-13-0` | 8 | E2E framework (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.estrategia-de-fixtures` | 8 | Estrategia de fixtures | `core/lens-08-tests/axis-cross.md` |
| `lens-08.estrategia-por-superficie` | 8 | Estrategia por superficie | `core/lens-08-tests/axis-cross.md` |
| `lens-08.eval-gates-in-ci-cross-lens-21-25-v1-13-0` | 8 | Eval gates in CI (cross lens-21+25) (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.fixtures` | 8 | Fixtures | `core/lens-08-tests/axis-cross.md` |
| `lens-08.flaky-test-management-tool-v1-13-0` | 8 | Flaky test management tool (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.mobile-testing-framework-v1-13-0` | 8 | Mobile testing framework (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.mocking-philosophy-v1-13-0` | 8 | Mocking philosophy (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.mocks-para-componentes-estocasticos-v1-21-0-ex-testes-de-ia-movido-para-lente-21` | 8 | Mocks para componentes estocasticos (v1.21.0+, ex-Testes de IA — movido para Lente 21) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.mutation-testing-tool-v1-13-0` | 8 | Mutation testing tool (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.outside-in-tdd-adoption-v1-13-0` | 8 | Outside-In TDD adoption (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.penetration-testing-v1-13-0` | 8 | Penetration testing (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.per-surface-test-strategy-cross-lens-31-v1-13-0` | 8 | Per-surface test strategy (cross lens-31) (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.performance-testing-tool-v1-13-0` | 8 | Performance testing tool (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.piramide-de-testes` | 8 | Piramide de testes | `core/lens-08-tests/axis-cross.md` |
| `lens-08.posicao-contract-testing` | 8 | Posicao contract testing | `core/lens-08-tests/axis-cross.md` |
| `lens-08.postura-sast-dast` | 8 | Postura SAST/DAST | `core/lens-08-tests/axis-cross.md` |
| `lens-08.property-based-testing-tool-v1-13-0` | 8 | Property-based testing tool (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.sast-tool-cross-lens-25-v1-13-0` | 8 | SAST tool (cross lens-25) (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.snapshot-testing-usage-v1-13-0` | 8 | Snapshot testing usage (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.tdd-discipline-v1-13-0` | 8 | TDD discipline (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.test-category-coverage-v1-13-0` | 8 | Test category coverage (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.test-data-management-v1-13-0` | 8 | Test data management (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.test-environments-strategy-v1-13-0` | 8 | Test environments strategy (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.test-framework-per-language-v1-13-0` | 8 | Test framework per language (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.test-impact-analysis-v1-13-0` | 8 | Test impact analysis (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.test-parallelization-strategy-v1-13-0` | 8 | Test parallelization strategy (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.test-pyramid-model-v1-13-0` | 8 | Test pyramid model (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.test-reporting-platform-v1-13-0` | 8 | Test reporting platform (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.test-smells-review-meszaros-2007-v1-13-0` | 8 | Test smells review (Meszaros 2007) (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-08.testes-de-caos` | 8 | Testes de caos | `core/lens-08-tests/axis-cross.md` |
| `lens-08.visual-regression-tool-v1-13-0` | 8 | Visual regression tool (v1.13.0+) | `core/lens-08-tests/axis-cross.md` |
| `lens-09.a-b-testing-methodology-v1-13-0` | 9 | A/B testing methodology (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.ai-rollout-gradual-v1-13-0` | 9 | AI rollout gradual (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.ai-runtime-config` | 9 | AI runtime config | `core/lens-09-variability/axis-cross.md` |
| `lens-09.aop-usage-v1-13-0` | 9 | AOP usage (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.authorization-model-v1-13-0` | 9 | Authorization model (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.billing-integration-v1-13-0` | 9 | Billing integration (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.config-delivery-v1-13-0` | 9 | Config delivery (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.config-hierarchy-v1-13-0` | 9 | Config hierarchy (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.config-service-product-v1-13-0` | 9 | Config service product (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.config-validation-v1-13-0` | 9 | Config validation (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.dark-mode-custom-themes-v1-13-0` | 9 | Dark mode + custom themes (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.entitlement-decisioning-v1-13-0` | 9 | Entitlement decisioning (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.experimentation-platform-v1-13-0` | 9 | Experimentation platform (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.feature-flag-platform-v1-13-0` | 9 | Feature flag platform (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.feature-toggle-categories-v1-13-0` | 9 | Feature Toggle categories (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.feature-toggle-lifecycle-v1-13-0` | 9 | Feature Toggle lifecycle (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.grace-periods-v1-13-0` | 9 | Grace periods (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.guardrail-metrics-v1-13-0` | 9 | Guardrail metrics (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.guardrails-as-config-v1-13-0` | 9 | Guardrails as config (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.hierarquia-de-precedencia` | 9 | Hierarquia de precedencia | `core/lens-09-variability/axis-cross.md` |
| `lens-09.holdout-groups-v1-13-0` | 9 | Holdout groups (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.hot-reload-v1-13-0` | 9 | Hot reload (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.i18n-posture-v1-13-0` | 9 | i18n posture (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.metering-posture-v1-13-0` | 9 | Metering posture (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.model-selection-as-config-v1-13-0` | 9 | Model selection as config (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.modelo-de-policy-engine` | 9 | Modelo de policy engine | `core/lens-09-variability/axis-cross.md` |
| `lens-09.oec-overall-evaluation-criterion-v1-13-0` | 9 | OEC (Overall Evaluation Criterion) (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.openfeature-abstraction-v1-13-0` | 9 | OpenFeature abstraction (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.policy-as-data-vs-policy-as-code` | 9 | Policy-as-Data vs Policy-as-Code | `core/lens-09-variability/axis-cross.md` |
| `lens-09.policy-engine` | 9 | Policy engine | `core/lens-09-variability/axis-cross.md` |
| `lens-09.policy-engine-product-v1-13-0` | 9 | Policy engine product (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.politica-de-propagacao` | 9 | Politica de propagacao | `core/lens-09-variability/axis-cross.md` |
| `lens-09.postura-schema-driven` | 9 | Postura schema-driven | `core/lens-09-variability/axis-cross.md` |
| `lens-09.power-analysis-v1-13-0` | 9 | Power Analysis (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.pricing-model-v1-13-0` | 9 | Pricing model (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.prompt-a-b-testing-v1-13-0` | 9 | Prompt A/B testing (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.prompt-management-platform-v1-13-0` | 9 | Prompt management platform (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.prompt-versioning-v1-13-0` | 9 | Prompt versioning (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.pseudo-localization-em-ci-v1-13-0` | 9 | Pseudo-localization em CI (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.rebac-implementation-v1-13-0` | 9 | ReBAC implementation (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.rtl-support-v1-13-0` | 9 | RTL support (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.secrets-management-v1-13-0` | 9 | Secrets management (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.separacao-entitlements-flags-policies` | 9 | Separacao entitlements/flags/policies | `core/lens-09-variability/axis-cross.md` |
| `lens-09.separacao-entre-entitlements-feature-flags-policies` | 9 | Separacao entre entitlements / feature flags / policies | `core/lens-09-variability/axis-cross.md` |
| `lens-09.soft-vs-hard-limits-v1-13-0` | 9 | Soft vs Hard limits (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.spl-adoption-v1-13-0` | 9 | SPL adoption (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.srm-detection-v1-13-0` | 9 | SRM detection (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.theming-approach-v1-13-0` | 9 | Theming approach (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.tier-features-dimensions-v1-13-0` | 9 | Tier features dimensions (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.tiering-de-tenants` | 9 | Tiering de tenants | `core/lens-09-variability/axis-cross.md` |
| `lens-09.tms-product-v1-13-0` | 9 | TMS product (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.translation-format-v1-13-0` | 9 | Translation format (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.validacao-de-mudanca` | 9 | Validacao de mudanca | `core/lens-09-variability/axis-cross.md` |
| `lens-09.validacao-de-mudanca-de-configuracao` | 9 | Validacao de mudanca de configuracao | `core/lens-09-variability/axis-cross.md` |
| `lens-09.variance-reduction-v1-13-0` | 9 | Variance reduction (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-09.white-label-maturity-v1-13-0` | 9 | White-label maturity (v1.13.0+) | `core/lens-09-variability/axis-cross.md` |
| `lens-10.adocao-de-mda` | 10 | Adocao de MDA | `core/lens-10-structural/axis-cross.md` |
| `lens-10.adocao-de-mda-explicita` | 10 | Adocao de MDA explicita | `core/lens-10-structural/axis-cross.md` |
| `lens-10.aspect-oriented-programming-aspectj-v1-13-0` | 10 | Aspect-Oriented Programming (AspectJ) (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.cim-technique` | 10 | CIM technique | `core/lens-10-structural/axis-cross.md` |
| `lens-10.cim-technique-primaria-v1-13-0` | 10 | CIM technique primaria (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.dsl-external-tool-v1-13-0` | 10 | DSL external tool (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.dsl-internal-variant-v1-13-0` | 10 | DSL internal variant (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.dsl-tooling` | 10 | DSL tooling | `core/lens-10-structural/axis-cross.md` |
| `lens-10.dsl-tooling-maturity-v1-13-0` | 10 | DSL tooling maturity (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.ecore-adoption-v1-13-0` | 10 | Ecore adoption (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.escape-detection` | 10 | Escape detection | `core/lens-10-structural/axis-cross.md` |
| `lens-10.escape-detection-em-pim-v1-13-0` | 10 | Escape detection em PIM (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.eval-suite-para-t2m-llm-v1-13-0` | 10 | Eval suite para T2M LLM (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.feature-oriented-programming-fop-v1-13-0` | 10 | Feature-Oriented Programming (FOP) (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.fonte-da-verdade-do-modelo` | 10 | Fonte da verdade do modelo | `core/lens-10-structural/axis-cross.md` |
| `lens-10.fronteira-estocastico-deterministico-em-ia` | 10 | Fronteira estocastico/deterministico em IA | `core/lens-10-structural/axis-cross.md` |
| `lens-10.fronteira-gerado-vs-manual` | 10 | Fronteira gerado vs manual | `core/lens-10-structural/axis-cross.md` |
| `lens-10.generative-programming-adoption-v1-13-0` | 10 | Generative Programming adoption (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.llm-structured-output-strategy-v1-13-0` | 10 | LLM Structured Output strategy (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.m2m-tool-v1-13-0` | 10 | M2M tool (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.m2t-tool-primary-v1-13-0` | 10 | M2T tool primary (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.mda-tooling-product-v1-13-0` | 10 | MDA tooling product (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.mof-compliance-level-v1-13-0` | 10 | MOF compliance level (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.multi-psm-strategy-v1-13-0` | 10 | Multi-PSM strategy (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.pim-notation-v1-13-0` | 10 | PIM notation (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.posicao-em-dsl` | 10 | Posicao em DSL | `core/lens-10-structural/axis-cross.md` |
| `lens-10.postura-t2m` | 10 | Postura T2M | `core/lens-10-structural/axis-cross.md` |
| `lens-10.psm-coverage-v1-13-0` | 10 | PSM coverage (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.rules-dsl-v1-13-0` | 10 | Rules DSL (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.schema-dsl-v1-13-0` | 10 | Schema DSL (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.schema-first-stack-v1-13-0` | 10 | Schema-first stack (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.schema-registry-product-v1-13-0` | 10 | Schema Registry product (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.schema-validation-as-gate-v1-13-0` | 10 | Schema Validation as Gate (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.software-factories-adoption-v1-13-0` | 10 | Software Factories adoption (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.stochastic-deterministic-layer-canonical-v1-13-0` | 10 | Stochastic/Deterministic Layer canonical (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.t2m-llm-based` | 10 | T2M LLM-based | `core/lens-10-structural/axis-cross.md` |
| `lens-10.t2m-llm-based-modern-v1-13-0` | 10 | T2M LLM-based modern (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.t2m-tool-legacy-v1-13-0` | 10 | T2M tool legacy (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.type-safe-sql-stack-v1-13-0` | 10 | Type-safe SQL stack (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.typescript-first-stack-v1-13-0` | 10 | TypeScript-first stack (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-10.versionamento-de-contratos` | 10 | Versionamento de contratos | `core/lens-10-structural/axis-cross.md` |
| `lens-10.versionamento-de-contratos-estruturais` | 10 | Versionamento de contratos estruturais | `core/lens-10-structural/axis-cross.md` |
| `lens-10.workflows-dsl-v1-13-0` | 10 | Workflows DSL (v1.13.0+) | `core/lens-10-structural/axis-cross.md` |
| `lens-11.2pc-posture-v1-13-0` | 11 | 2PC posture (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.broker-choice` | 11 | Broker choice | `core/lens-11-events/axis-cross.md` |
| `lens-11.causation-id-propagation-v1-13-0` | 11 | Causation ID propagation (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.cdc-strategy-v1-13-0` | 11 | CDC strategy (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.compensacao-progression-v1-13-0` | 11 | Compensacao progression (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.correlation-id-propagation` | 11 | Correlation ID propagation | `core/lens-11-events/axis-cross.md` |
| `lens-11.cqrs-adoption` | 11 | CQRS adoption | `core/lens-11-events/axis-cross.md` |
| `lens-11.cqrs-read-model-types-deployed-v1-13-0` | 11 | CQRS read model types deployed (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.cqrs-via-projecoes` | 11 | CQRS via projecoes | `core/lens-11-events/axis-cross.md` |
| `lens-11.crypto-shredding-strategy-v1-13-0` | 11 | Crypto-shredding strategy (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.delivery-semantics` | 11 | Delivery semantics | `core/lens-11-events/axis-cross.md` |
| `lens-11.dlq-recovery-policy-v1-13-0` | 11 | DLQ + recovery policy (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.dlq-replay` | 11 | DLQ + replay | `core/lens-11-events/axis-cross.md` |
| `lens-11.eda-adoption` | 11 | EDA adoption | `core/lens-11-events/axis-cross.md` |
| `lens-11.eip-message-routing-coverage-v1-13-0` | 11 | EIP Message Routing coverage (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.eip-message-transformation-v1-13-0` | 11 | EIP Message Transformation (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.event-envelope-standard-v1-13-0` | 11 | Event envelope standard (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.event-lineage-tracking-v1-13-0` | 11 | Event Lineage tracking (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.event-payload-style` | 11 | Event payload style | `core/lens-11-events/axis-cross.md` |
| `lens-11.event-sourcing-depth` | 11 | Event Sourcing depth | `core/lens-11-events/axis-cross.md` |
| `lens-11.event-upcasting-strategy-v1-13-0` | 11 | Event Upcasting strategy (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.event-versioning` | 11 | Event versioning | `core/lens-11-events/axis-cross.md` |
| `lens-11.eventual-consistency-ui-indicators-v1-13-0` | 11 | Eventual Consistency UI Indicators (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.garantia-de-entrega` | 11 | Garantia de entrega | `core/lens-11-events/axis-cross.md` |
| `lens-11.gdpr-right-to-erasure-em-es-v1-13-0` | 11 | GDPR Right to Erasure em ES (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.idempotency-consumer` | 11 | Idempotency consumer | `core/lens-11-events/axis-cross.md` |
| `lens-11.inbox-pattern` | 11 | Inbox pattern | `core/lens-11-events/axis-cross.md` |
| `lens-11.interactive-queries-v1-13-0` | 11 | Interactive Queries (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.kafka-connect-v1-13-0` | 11 | Kafka Connect (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.kafka-transactional-producer-v1-13-0` | 11 | Kafka Transactional Producer (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.long-running-action-lra-microprofile-v1-13-0` | 11 | Long-Running Action (LRA) MicroProfile (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.no-reativo-em-ecossistema-v1-13-0` | 11 | No Reativo em Ecossistema (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.opentelemetry-traceparent-v1-13-0` | 11 | OpenTelemetry traceparent (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.ordenacao` | 11 | Ordenacao | `core/lens-11-events/axis-cross.md` |
| `lens-11.ordering-guarantee` | 11 | Ordering guarantee | `core/lens-11-events/axis-cross.md` |
| `lens-11.outbox-impl` | 11 | Outbox impl | `core/lens-11-events/axis-cross.md` |
| `lens-11.outbox-pattern` | 11 | Outbox pattern | `core/lens-11-events/axis-cross.md` |
| `lens-11.padrao-de-publicacao-confiavel` | 11 | Padrao de publicacao confiavel | `core/lens-11-events/axis-cross.md` |
| `lens-11.postura-event-driven` | 11 | Postura event-driven | `core/lens-11-events/axis-cross.md` |
| `lens-11.postura-sobre-sagas` | 11 | Postura sobre Sagas | `core/lens-11-events/axis-cross.md` |
| `lens-11.read-model-projection-v1-13-0` | 11 | Read Model Projection (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.read-model-versioning-v1-13-0` | 11 | Read Model Versioning (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.replay` | 11 | Replay | `core/lens-11-events/axis-cross.md` |
| `lens-11.replay-strategy` | 11 | Replay strategy | `core/lens-11-events/axis-cross.md` |
| `lens-11.retention-policy` | 11 | Retention policy | `core/lens-11-events/axis-cross.md` |
| `lens-11.saga-compensation` | 11 | Saga compensation | `core/lens-11-events/axis-cross.md` |
| `lens-11.saga-concrete-use-case-coverage-v1-13-0` | 11 | Saga concrete use case coverage (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.saga-pivot-step-v1-13-0` | 11 | Saga Pivot Step (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.saga-recovery-from-crash-v1-13-0` | 11 | Saga Recovery from Crash (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.saga-style` | 11 | Saga style | `core/lens-11-events/axis-cross.md` |
| `lens-11.saga-timeout-handling-v1-13-0` | 11 | Saga Timeout Handling (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.saga-versioning-v1-13-0` | 11 | Saga Versioning (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.schema-compatibility` | 11 | Schema compatibility | `core/lens-11-events/axis-cross.md` |
| `lens-11.schema-format` | 11 | Schema format | `core/lens-11-events/axis-cross.md` |
| `lens-11.schema-management` | 11 | Schema management | `core/lens-11-events/axis-cross.md` |
| `lens-11.schema-registry` | 11 | Schema registry | `core/lens-11-events/axis-cross.md` |
| `lens-11.state-stores-stream-processor` | 11 | State Stores (stream processor) | `core/lens-11-events/axis-cross.md` |
| `lens-11.state-stores-stream-processor-v1-13-0` | 11 | State Stores stream processor (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.stream-processing` | 11 | Stream processing | `core/lens-11-events/axis-cross.md` |
| `lens-11.stream-processor-windowing-v1-13-0` | 11 | Stream processor windowing (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.streaming-token-events-v1-13-0` | 11 | Streaming Token Events (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.tipos-de-evento-distinguidos` | 11 | Tipos de evento distinguidos | `core/lens-11-events/axis-cross.md` |
| `lens-11.tombstones-em-compacted-v1-13-0` | 11 | Tombstones em compacted (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.transactional-outbox-completeness-v1-13-0` | 11 | Transactional Outbox completeness (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-11.versionamento-de-evento` | 11 | Versionamento de evento | `core/lens-11-events/axis-cross.md` |
| `lens-11.watermarks-allowed-lateness-v1-13-0` | 11 | Watermarks + Allowed Lateness (v1.13.0+) | `core/lens-11-events/axis-cross.md` |
| `lens-12.ai-api-integration-v1-13-0` | 12 | AI API integration (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.api-gateway-product-v1-13-0` | 12 | API Gateway product (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.api-key-rotation-policy-v1-13-0` | 12 | API key rotation policy (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.api-lifecycle-management-v1-13-0` | 12 | API Lifecycle Management (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.api-mocking-v1-13-0` | 12 | API Mocking (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.api-testing-v1-13-0` | 12 | API Testing (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.api-versioning-approach` | 12 | API Versioning approach | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.api-versioning-approach-detailed-v1-13-0` | 12 | API Versioning approach detailed (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.asyncapi-tooling-v1-13-0` | 12 | AsyncAPI tooling (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.asyncapi-version-v1-13-0` | 12 | AsyncAPI version (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.backend-as-a-service-v1-13-0` | 12 | Backend-as-a-Service (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.contract-testing-v1-13-0` | 12 | Contract Testing (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.cost-tracking-per-api` | 12 | Cost tracking per API | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.cost-tracking-per-integration-v1-13-0` | 12 | Cost tracking per integration (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.deprecation-header-rfc-9745-draft-v1-13-0` | 12 | Deprecation Header RFC 9745 draft (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.disciplina-contract-first` | 12 | Disciplina contract-first | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.distributed-rate-limiting-v1-13-0` | 12 | Distributed rate limiting (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.dpop-demonstrating-proof-of-possession-rfc-9449-v1-13-0` | 12 | DPoP (Demonstrating Proof-of-Possession) RFC 9449 (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.edi-b2b-standards-v1-13-0` | 12 | EDI/B2B standards (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.estilo-de-integracao-externa` | 12 | Estilo de integracao externa | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.estilo-predominante-de-api` | 12 | Estilo predominante de API | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.graphql-federation-v1-13-0` | 12 | GraphQL Federation (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.grpc-variant-v1-13-0` | 12 | gRPC variant (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.idempotency-key-header-ietf` | 12 | Idempotency-Key header IETF | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.idempotency-key-header-ietf-draft-v1-13-0` | 12 | Idempotency-Key header IETF draft (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.ipaas-adoption-v1-13-0` | 12 | iPaaS adoption (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.jwt-signing-encryption-v1-13-0` | 12 | JWT signing/encryption (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.litellm-unified-api-v1-13-0` | 12 | LiteLLM unified API (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.llm-function-calling-tool-use-json-mode-v1-13-0` | 12 | LLM Function Calling / Tool Use / JSON mode (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.llm-streaming-response-v1-13-0` | 12 | LLM Streaming response (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.mcp-model-context-protocol` | 12 | MCP (Model Context Protocol) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.mcp-model-context-protocol-anthropic-2024-v1-13-0` | 12 | MCP (Model Context Protocol — Anthropic 2024) (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.modelo-de-versionamento` | 12 | Modelo de versionamento | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.mtls-adoption-v1-13-0` | 12 | mTLS adoption (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.oauth-flow-type-v1-13-0` | 12 | OAuth flow type (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.observabilidade-de-parceiro-v1-13-0` | 12 | Observabilidade de parceiro (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.oidc-adoption-v1-13-0` | 12 | OIDC adoption (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.openapi-tooling-v1-13-0` | 12 | OpenAPI tooling (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.openapi-version-v1-13-0` | 12 | OpenAPI version (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.owasp-api-security-top-10-awareness-v1-13-0` | 12 | OWASP API Security Top 10 awareness (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.politica-de-deprecation` | 12 | Politica de deprecation | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.postura-bff` | 12 | Postura BFF | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.provider-failover` | 12 | Provider failover | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.provider-failover-strategy-v1-13-0` | 12 | Provider failover strategy (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.rate-limiting-algorithm-v1-13-0` | 12 | Rate limiting algorithm (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.real-time-backend-v1-13-0` | 12 | Real-time backend (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.resilience-patterns` | 12 | Resilience patterns | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.saml-2-0-adoption-v1-13-0` | 12 | SAML 2.0 adoption (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.sandbox-parity` | 12 | Sandbox parity | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.standards-bodies-adherence-v1-13-0` | 12 | Standards bodies adherence (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.streaming-protocol-v1-13-0` | 12 | Streaming protocol (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.sunset-header-rfc-8594-v1-13-0` | 12 | Sunset Header RFC 8594 (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.token-format-v1-13-0` | 12 | Token format (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.trpc-adoption-v1-13-0` | 12 | tRPC adoption (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.type-safe-rpc-stack-v1-13-0` | 12 | Type-safe RPC stack (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.webhook-dlq-replay-mechanism-v1-13-0` | 12 | Webhook DLQ + replay mechanism (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.webhook-producer-receiver-split-v1-13-0` | 12 | Webhook producer/receiver split (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.webhook-producer-split` | 12 | Webhook producer split | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.webhook-receiver-infra-v1-13-0` | 12 | Webhook receiver infra (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.webhook-replay-protection-v1-13-0` | 12 | Webhook replay protection (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.webhook-signature-verification` | 12 | Webhook signature verification | `core/lens-12-integrations/axis-cross.md` |
| `lens-12.webhook-signature-verification-standard-v1-13-0` | 12 | Webhook signature verification standard (v1.13.0+) | `core/lens-12-integrations/axis-cross.md` |
| `lens-13.activity-heartbeat-strategy-v1-13-0` | 13 | Activity heartbeat strategy (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.agent-caps-v1-13-0` | 13 | Agent caps (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.agent-guardrails-v1-13-0` | 13 | Agent guardrails (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.agent-pattern-v1-13-0` | 13 | Agent pattern (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.agent-sandbox-de-execucao-v1-13-0` | 13 | Agent sandbox de execucao (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.agentes-ia-orquestrados` | 13 | Agentes IA orquestrados | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.ai-agent-orchestration-framework-v1-13-0` | 13 | AI Agent orchestration framework (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.airflow-ecosystem-v1-13-0` | 13 | Airflow ecosystem (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.backoff-strategy-v1-13-0` | 13 | Backoff strategy (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.cancelation` | 13 | Cancelation | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.categoria-execucao` | 13 | Categoria execucao | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.child-workflows-pattern-v1-13-0` | 13 | Child workflows pattern (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.circuit-breaker-at-step-level-v1-13-0` | 13 | Circuit Breaker at step level (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.compensating-transactions-adoption-v1-13-0` | 13 | Compensating Transactions adoption (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.compensating-transactions-v1-13-0` | 13 | Compensating Transactions (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.continue-as-new-pattern-v1-13-0` | 13 | Continue-as-new pattern (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.dag-patterns-v1-13-0` | 13 | DAG patterns (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.dead-letter-queue-dlq-handling-v1-13-0` | 13 | Dead Letter Queue (DLQ) handling (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.durable-execution-mode-v1-13-0` | 13 | Durable execution mode (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.engine-workflow` | 13 | Engine workflow | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.event-sourcing-engine-v1-13-0` | 13 | Event sourcing engine (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.hitl` | 13 | HITL | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.hitl-escalation-engine-v1-13-0` | 13 | HITL escalation engine (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.hitl-pattern-v1-13-0` | 13 | HITL pattern (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.hitl-platform-v1-13-0` | 13 | HITL platform (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.human-in-the-loop` | 13 | Human-in-the-loop | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.idempotency-key-header-ietf-draft-v1-13-0` | 13 | Idempotency-Key header IETF draft (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.ipaas-adoption-v1-13-0` | 13 | iPaaS adoption (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.ipaas-platform-adoption-v1-13-0` | 13 | iPaaS platform adoption (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.job-queue-library-v1-13-0` | 13 | Job queue library (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.kubernetes-native-orchestration-v1-13-0` | 13 | Kubernetes-native orchestration (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.message-broker-for-jobs-v1-13-0` | 13 | Message broker for jobs (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.modelo-coordenacao` | 13 | Modelo coordenacao | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.pipeline-dag-engine-v1-13-0` | 13 | Pipeline DAG engine (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.pivot-step-identification-v1-13-0` | 13 | Pivot Step identification (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.politica-retry` | 13 | Politica retry | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.postura-sobre-agentes-ia-orquestrados` | 13 | Postura sobre agentes IA orquestrados | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.postura-sobre-cancelation` | 13 | Postura sobre cancelation | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.process-manager-pattern-v1-13-0` | 13 | Process Manager pattern (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.retry-budget-v1-13-0` | 13 | Retry Budget (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.retry-policy-granularity-v1-13-0` | 13 | Retry policy granularity (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.saga-style-v1-13-0` | 13 | Saga style (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.scheduler-v1-13-0` | 13 | Scheduler (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.signal-wait-pattern-adoption-v1-13-0` | 13 | Signal/Wait pattern adoption (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.streaming-orchestration-v1-13-0` | 13 | Streaming orchestration (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.stripe-style-idempotency-v1-13-0` | 13 | Stripe-style idempotency (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.versioning-workflow` | 13 | Versioning workflow | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.workflow-as-code-paradigm-v1-13-0` | 13 | Workflow as Code paradigm (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.workflow-engine-product-v1-13-0` | 13 | Workflow engine product (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.workflow-observability-integration-v1-13-0` | 13 | Workflow observability integration (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-13.workflow-versioning-strategy-v1-13-0` | 13 | Workflow versioning strategy (v1.13.0+) | `core/lens-13-orchestration/axis-cross.md` |
| `lens-14.anti-corruption-layer` | 14 | Anti-Corruption Layer | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.api-gateway` | 14 | API Gateway | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.api-gateway-tool-v1-13-0` | 14 | API Gateway tool (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.api-gateway-type-v1-13-0` | 14 | API Gateway type (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.architecture-variant-v1-13-0` | 14 | Architecture variant (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.bff-strategy-v1-13-0` | 14 | BFF strategy (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.bff-type-v1-13-0` | 14 | BFF type (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.blast-radius-minimization` | 14 | Blast Radius minimization | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.bulkhead-pattern` | 14 | Bulkhead pattern | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.cell-based-architecture` | 14 | Cell-Based Architecture | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.cell-partition-strategy-v1-13-0` | 14 | Cell partition strategy (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.cell-router-v1-13-0` | 14 | Cell Router (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.circuit-breaker-usage` | 14 | Circuit Breaker usage | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.composable-maturity-v1-13-0` | 14 | Composable Maturity (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.coupling-metrics-tool-v1-13-0` | 14 | Coupling metrics tool (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.coupling-metrics-v1-13-0` | 14 | Coupling Metrics (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.coupling-target` | 14 | Coupling target | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.dado-coupled-detection-v1-13-0` | 14 | Dado-coupled detection (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.database-refactoring-v1-13-0` | 14 | Database Refactoring (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.dependency-inversion` | 14 | Dependency Inversion | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.deploy-coupled-detection-v1-13-0` | 14 | Deploy-coupled detection (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.di-sistemico-maturity-v1-13-0` | 14 | DI sistemico maturity (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.direcionalidade-verification-v1-13-0` | 14 | Direcionalidade verification (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.distributed-monolith-posture` | 14 | Distributed monolith posture | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.estrategia-de-anti-corruption-layer` | 14 | Estrategia de anti-corruption layer | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.estrategia-de-dependency-inversion` | 14 | Estrategia de Dependency Inversion | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.estrategia-para-fan-out-critico` | 14 | Estrategia para fan-out critico | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.fan-out-critico` | 14 | Fan-out critico | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.feature-toggle-posture` | 14 | Feature Toggle posture | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.feature-toggle-sunset-enforcement-v1-13-0` | 14 | Feature Toggle sunset enforcement (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.fitness-functions` | 14 | Fitness Functions | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.fitness-functions-ci` | 14 | Fitness Functions ci | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.governanca-fronteiras` | 14 | Governanca fronteiras | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.graphql-federation-v1-13-0` | 14 | GraphQL Federation (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.hexagonal-adoption` | 14 | Hexagonal adoption | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.mach-alliance-certification-v1-13-0` | 14 | MACH Alliance certification (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.microfrontend-versioning-v1-13-0` | 14 | Microfrontend versioning (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.microfrontends-v1-13-0` | 14 | Microfrontends (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.ohs-adoption` | 14 | OHS adoption | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.pbc-contracts-versioning` | 14 | PBC contracts versioning | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.per-pbc-fallback-pattern-v1-13-0` | 14 | Per-PBC Fallback Pattern (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.per-pbc-sla-monitoring-v1-13-0` | 14 | Per-PBC SLA monitoring (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.postura-composable-mach` | 14 | Postura Composable / MACH | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.postura-sobre-distributed-monolith` | 14 | Postura sobre distributed monolith | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.postura-sobre-shared-database` | 14 | Postura sobre shared database | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.project-boundary-tool-v1-13-0` | 14 | Project boundary tool (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.project-boundary-tools` | 14 | Project boundary tools | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.promessa-de-substituibilidade-test-v1-13-0` | 14 | Promessa de substituibilidade test (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.published-language` | 14 | Published Language | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.refactoring-patterns-v1-13-0` | 14 | Refactoring patterns (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.release-coupled-detection-v1-13-0` | 14 | Release-coupled detection (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.resilience-patterns-v1-13-0` | 14 | Resilience patterns (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.service-mesh-mode-v1-13-0` | 14 | Service Mesh mode (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.service-mesh-product-v1-13-0` | 14 | Service Mesh product (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.service-mesh-strategy-v1-13-0` | 14 | Service Mesh strategy (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.service-mesh-use-cases-v1-13-0` | 14 | Service Mesh use cases (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.shared-database-posture` | 14 | Shared database posture | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.sidecar-pattern` | 14 | Sidecar pattern | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.solid-alternatives-v1-13-0` | 14 | SOLID alternatives (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.strangler-fig` | 14 | Strangler Fig | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.tipos-de-acoplamento-monitorados` | 14 | Tipos de acoplamento monitorados | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.tipos-monitorados` | 14 | Tipos monitorados | `core/lens-14-coupling/axis-cross.md` |
| `lens-14.vendor-change-tracking-v1-13-0` | 14 | Vendor change tracking (v1.13.0+) | `core/lens-14-coupling/axis-cross.md` |
| `lens-15.disciplina-de-descarte` | 15 | Disciplina de descarte | `core/lens-15-opportunities/axis-cross.md` |
| `lens-15.framework-estrategico-predominante-v1-13-0` | 15 | Framework estrategico predominante (v1.13.0+) | `core/lens-15-opportunities/axis-cross.md` |
| `lens-15.horizonte-modelado` | 15 | Horizonte modelado | `core/lens-15-opportunities/axis-cross.md` |
| `lens-15.mapa-de-oportunidades-por-superficie` | 15 | Mapa de oportunidades por superficie | `core/lens-15-opportunities/axis-cross.md` |
| `lens-15.modo-de-validacao-de-oportunidade-v1-13-0` | 15 | Modo de validacao de oportunidade (v1.13.0+) | `core/lens-15-opportunities/axis-cross.md` |
| `lens-15.postura-sobre-optionality` | 15 | Postura sobre optionality | `core/lens-15-opportunities/axis-cross.md` |
| `lens-15.postura-sobre-platform-play-v1-13-0` | 15 | Postura sobre platform play (v1.13.0+) | `core/lens-15-opportunities/axis-cross.md` |
| `lens-15.sinais-para-ativacao` | 15 | Sinais para ativacao | `core/lens-15-opportunities/axis-cross.md` |
| `lens-15.tipos-de-oportunidade-explicitamente-catalogados` | 15 | Tipos de oportunidade explicitamente catalogados | `core/lens-15-opportunities/axis-cross.md` |
| `lens-16.categorizacao-de-risco` | 16 | Categorizacao de risco | `core/lens-16-risks/axis-cross.md` |
| `lens-16.defense-in-depth` | 16 | Defense in depth | `core/lens-16-risks/axis-cross.md` |
| `lens-16.framework-adversarial-v1-13-0` | 16 | Framework adversarial (v1.13.0+) | `core/lens-16-risks/axis-cross.md` |
| `lens-16.framework-de-threat-modeling-predominante-v1-13-0` | 16 | Framework de threat modeling predominante (v1.13.0+) | `core/lens-16-risks/axis-cross.md` |
| `lens-16.guardrails-de-ia` | 16 | Guardrails de IA | `core/lens-16-risks/axis-cross.md` |
| `lens-16.modelo-de-aprovacao-humana` | 16 | Modelo de aprovacao humana | `core/lens-16-risks/axis-cross.md` |
| `lens-16.modelo-de-risk-appetite-v1-13-0` | 16 | Modelo de risk appetite (v1.13.0+) | `core/lens-16-risks/axis-cross.md` |
| `lens-16.politica-de-chaos-engineering-v1-13-0` | 16 | Politica de chaos engineering (v1.13.0+) | `core/lens-16-risks/axis-cross.md` |
| `lens-16.politica-de-runbooks` | 16 | Politica de runbooks | `core/lens-16-risks/axis-cross.md` |
| `lens-16.postura-sobre-acoes-irreversiveis` | 16 | Postura sobre acoes irreversiveis | `core/lens-16-risks/axis-cross.md` |
| `lens-16.red-team-strategy-v1-13-0` | 16 | Red team strategy (v1.13.0+) | `core/lens-16-risks/axis-cross.md` |
| `lens-16.risk-quantification-approach-v1-13-0` | 16 | Risk quantification approach (v1.13.0+) | `core/lens-16-risks/axis-cross.md` |
| `lens-16.threat-modeling` | 16 | Threat modeling | `core/lens-16-risks/axis-cross.md` |
| `lens-16.threat-modeling-por-superficie` | 16 | Threat modeling por superficie | `core/lens-16-risks/axis-cross.md` |
| `lens-17.ai-cost-per-outcome-v1-13-0` | 17 | AI Cost per outcome (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.ai-observability-platform-v1-13-0` | 17 | AI Observability platform (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.alerting-platform-v1-13-0` | 17 | Alerting platform (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.continuous-profiling-adoption-v1-13-0` | 17 | Continuous Profiling adoption (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.correlation-cross-surface` | 17 | Correlation cross-surface | `core/lens-17-observability/axis-cross.md` |
| `lens-17.dashboards-separation-v1-13-0` | 17 | Dashboards separation (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.ebpf-observability-v1-13-0` | 17 | eBPF observability (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.error-budget-burn-rate-v1-13-0` | 17 | Error budget burn rate (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.error-budget-policy-enforcement-v1-13-0` | 17 | Error Budget policy enforcement (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.estrategia-coleta` | 17 | Estrategia coleta | `core/lens-17-observability/axis-cross.md` |
| `lens-17.eval-pass-rates-tracking-v1-13-0` | 17 | Eval pass rates tracking (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.hallucination-rate-measurement-v1-13-0` | 17 | Hallucination rate measurement (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.log-backend-v1-13-0` | 17 | Log backend (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.log-format-v1-13-0` | 17 | Log format (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.log-retention-strategy-v1-13-0` | 17 | Log retention strategy (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.log-sampling-v1-13-0` | 17 | Log sampling (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.logs-metrics-traces-correlation-v1-13-0` | 17 | Logs+Metrics+Traces correlation (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.metric-histogram-strategy-v1-13-0` | 17 | Metric histogram strategy (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.metrics-backend-v1-13-0` | 17 | Metrics backend (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.model-drift-detection-v1-13-0` | 17 | Model drift detection (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.multi-cardinality-db-choice-v1-13-0` | 17 | Multi-cardinality DB choice (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.observabilidade-ia` | 17 | Observabilidade IA | `core/lens-17-observability/axis-cross.md` |
| `lens-17.observability-vendor-architecture-v1-13-0` | 17 | Observability vendor architecture (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.openllmetry-traceloop-adoption-v1-13-0` | 17 | OpenLLMetry (Traceloop) adoption (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.otel-collector-deployment-v1-13-0` | 17 | OTel Collector deployment (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.otel-sdk-adoption-v1-13-0` | 17 | OTel SDK adoption (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.otlp-transport-v1-13-0` | 17 | OTLP transport (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.padrao-instrumentation` | 17 | Padrao instrumentation | `core/lens-17-observability/axis-cross.md` |
| `lens-17.pii-redaction-in-logs-v1-13-0` | 17 | PII redaction in logs (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.pilares-cobertos` | 17 | Pilares cobertos | `core/lens-17-observability/axis-cross.md` |
| `lens-17.politica-anti-ruido` | 17 | Politica anti-ruido | `core/lens-17-observability/axis-cross.md` |
| `lens-17.post-mortem-culture-v1-13-0` | 17 | Post-mortem culture (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.profiles-backend-v1-13-0` | 17 | Profiles backend (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.promql-recording-rules-v1-13-0` | 17 | PromQL recording rules (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.refusal-abstention-rate-tracking-v1-13-0` | 17 | Refusal/Abstention rate tracking (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.rum` | 17 | RUM | `core/lens-17-observability/axis-cross.md` |
| `lens-17.rum-product-v1-13-0` | 17 | RUM product (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.runbook-automation-v1-13-0` | 17 | Runbook automation (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.semantic-conventions-v1-30-v1-13-0` | 17 | Semantic Conventions v1.30+ (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.separacao-tecnica-vs-negocio` | 17 | Separacao tecnica vs negocio | `core/lens-17-observability/axis-cross.md` |
| `lens-17.session-replay-v1-13-0` | 17 | Session Replay (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.sli-slo-platform-v1-13-0` | 17 | SLI/SLO platform (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.sli-types-tracked-v1-13-0` | 17 | SLI types tracked (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.slis-slos` | 17 | SLIs/SLOs | `core/lens-17-observability/axis-cross.md` |
| `lens-17.status-page-v1-13-0` | 17 | Status Page (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.synthetic-monitoring-product-v1-13-0` | 17 | Synthetic Monitoring product (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.telemetria-sintetica` | 17 | Telemetria sintetica | `core/lens-17-observability/axis-cross.md` |
| `lens-17.token-observability-v1-13-0` | 17 | Token observability (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.tool-invocation-tracing-v1-13-0` | 17 | Tool invocation tracing (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.toxicity-sentiment-scores-v1-13-0` | 17 | Toxicity/Sentiment scores (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.tpot-time-per-output-token-tracking-v1-13-0` | 17 | TPOT (Time per Output Token) tracking (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.trace-exemplars-in-metrics-v1-13-0` | 17 | Trace Exemplars in metrics (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.trace-sampling-v1-13-0` | 17 | Trace sampling (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.traces-backend-v1-13-0` | 17 | Traces backend (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.ttft-time-to-first-token-tracking-v1-13-0` | 17 | TTFT (Time to First Token) tracking (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-17.w3c-tracecontext-propagation-v1-13-0` | 17 | W3C TraceContext propagation (v1.13.0+) | `core/lens-17-observability/axis-cross.md` |
| `lens-18.adr-format-v1-13-0` | 18 | ADR format (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.adr-tool-v1-13-0` | 18 | ADR tool (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.adrs-como-pratica` | 18 | ADRs como pratica | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.api-change-detection-tool-v1-13-0` | 18 | API change detection tool (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.api-versioning-approach-v1-13-0` | 18 | API versioning approach (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.architecture-gate-stack-gate-adrs-first-class-v1-13-0` | 18 | Architecture Gate + Stack Gate ADRs first-class (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.backwards-compatible-api-discipline-v1-13-0` | 18 | Backwards Compatible API discipline (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.breaking-change-policy-per-api-tier-v1-13-0` | 18 | Breaking change policy per API tier (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.brownfield-vs-greenfield-context-v1-13-0` | 18 | Brownfield vs Greenfield context (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.code-archaeology-practice-v1-13-0` | 18 | Code archaeology practice (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.code-rewrite-vs-refactor-decision-v1-13-0` | 18 | Code rewrite vs refactor decision (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.codebase-age-health-metrics-v1-13-0` | 18 | Codebase age health metrics (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.continuous-architecture-v1-13-0` | 18 | Continuous Architecture (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.continuous-delivery-evolution-discipline-v1-13-0` | 18 | Continuous Delivery + Evolution discipline (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.cqrs-evolution-v1-13-0` | 18 | CQRS evolution (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.database-migration-tool-v1-13-0` | 18 | Database migration tool (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.deprecation-http-standard-v1-13-0` | 18 | Deprecation HTTP standard (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.documentation-versioning-v1-13-0` | 18 | Documentation versioning (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.estrategia-padrao-mudanca` | 18 | Estrategia padrao mudanca | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.event-sourcing-evolution-cross-lens-11-v1-13-0` | 18 | Event sourcing evolution (cross lens-11) (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.evolucao-por-superficie` | 18 | Evolucao por superficie | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.feature-lifecycle-management-cross-lens-9-v1-13-0` | 18 | Feature lifecycle management (cross lens-9) (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.fitness-functions-automated-v1-13-0` | 18 | Fitness functions automated (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.legacy-code-treatment-v1-13-0` | 18 | Legacy code treatment (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.lifecycle-stages-v1-13-0` | 18 | Lifecycle stages (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.microservices-versioning-patterns-v1-13-0` | 18 | Microservices versioning patterns (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.migration-pattern-primary-v1-13-0` | 18 | Migration pattern primary (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.migration-safety-patterns-v1-13-0` | 18 | Migration safety patterns (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.online-schema-migration-tool-cross-lens-25-v1-13-0` | 18 | Online schema migration tool (cross lens-25) (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.per-surface-evolution-policy-cross-lens-31-v1-13-0` | 18 | Per-surface evolution policy (cross lens-31) (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.politica-breaking-change` | 18 | Politica breaking change | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.politica-deprecation` | 18 | Politica deprecation | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.refactoring-sprint-allocation-v1-13-0` | 18 | Refactoring sprint allocation (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.reusable-protobuf-field-numbers-v1-13-0` | 18 | Reusable Protobuf field numbers (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.schema-evolution-strategy-v1-13-0` | 18 | Schema evolution strategy (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.schema-registry-v1-13-0` | 18 | Schema registry (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.schema-versioning-per-row-v1-13-0` | 18 | Schema versioning per row (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.sunset-metrics-tracking-v1-13-0` | 18 | Sunset metrics tracking (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.sunset-telemetria-driven` | 18 | Sunset telemetria-driven | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.tech-debt-management-v1-13-0` | 18 | Tech debt management (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.tratamento-codigo-legado` | 18 | Tratamento codigo legado | `core/lens-18-evolution/axis-cross.md` |
| `lens-18.versioning-strategy-v1-13-0` | 18 | Versioning strategy (v1.13.0+) | `core/lens-18-evolution/axis-cross.md` |
| `lens-19.ai-cost-observability-platform-cross-lens-17-21-v1-13-0` | 19 | AI cost observability platform (cross lens-17+21) (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.ai-cost-optimization-technique-v1-13-0` | 19 | AI cost optimization technique (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.ai-cost-tracking-granularity-cross-lens-21-v1-13-0` | 19 | AI cost tracking granularity (cross lens-21) (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.ai-provider-pricing-api-v1-13-0` | 19 | AI provider pricing API (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.anomaly-detection-tool-v1-13-0` | 19 | Anomaly detection tool (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.budget-alerts-platform-v1-13-0` | 19 | Budget alerts platform (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.cac-tracking-cross-lens-24-v1-13-0` | 19 | CAC tracking (cross lens-24) (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.carbon-aware-finops-greenops-v1-13-0` | 19 | Carbon-aware FinOps GreenOps (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.cloud-cost-data-source-v1-13-0` | 19 | Cloud cost data source (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.cogs-components-v1-13-0` | 19 | COGS components (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.contribution-margin-per-tenant-v1-13-0` | 19 | Contribution margin per tenant (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.cost-aware-design-patterns-v1-13-0` | 19 | Cost-aware design patterns (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.cost-aware-slo-definition-cross-lens-17-v1-13-0` | 19 | Cost-aware SLO definition (cross lens-17) (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.custo-por-superficie` | 19 | Custo por superficie | `core/lens-19-cost/axis-cross.md` |
| `lens-19.customer-success-cost-v1-13-0` | 19 | Customer success cost (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.database-cost-optimization-v1-13-0` | 19 | Database cost optimization (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.egress-cost-mitigation-v1-13-0` | 19 | Egress cost mitigation (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.finops-maturity-v1-13-0` | 19 | FinOps maturity (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.finops-tool-v1-13-0` | 19 | FinOps tool (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.granularidade-unit-economics` | 19 | Granularidade unit economics | `core/lens-19-cost/axis-cross.md` |
| `lens-19.greenops-adoption-v1-13-0` | 19 | GreenOps adoption (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.gross-margin-target-saas-v1-13-0` | 19 | Gross margin target SaaS (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.hosting-commissions-cost-cross-lens-31-v1-13-0` | 19 | Hosting commissions cost cross lens-31 (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.kill-switches-cost-cross-lens-16-v1-13-0` | 19 | Kill switches cost (cross lens-16) (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.ltv-cac-ratio-target-v1-13-0` | 19 | LTV:CAC ratio target (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.ltv-tracking-cross-lens-24-v1-13-0` | 19 | LTV tracking (cross lens-24) (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.mandatory-tags-v1-13-0` | 19 | Mandatory tags (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.margin-analysis-dimensions-v1-13-0` | 19 | Margin analysis dimensions (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.modelagem-margem` | 19 | Modelagem margem | `core/lens-19-cost/axis-cross.md` |
| `lens-19.payback-period-target-v1-13-0` | 19 | Payback period target (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.politica-orcamento` | 19 | Politica orcamento | `core/lens-19-cost/axis-cross.md` |
| `lens-19.postura-custo-ia` | 19 | Postura custo IA | `core/lens-19-cost/axis-cross.md` |
| `lens-19.postura-finops` | 19 | Postura FinOps | `core/lens-19-cost/axis-cross.md` |
| `lens-19.postura-sobre-custo-de-ia` | 19 | Postura sobre custo de IA | `core/lens-19-cost/axis-cross.md` |
| `lens-19.pricing-intelligence-cross-lens-24-v1-13-0` | 19 | Pricing intelligence cross lens-24 (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.pricing-substrate-delivery-v1-53-0` | 19 | Pricing substrate delivery (v1.53.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.reserved-capacity-strategy-v1-13-0` | 19 | Reserved capacity strategy (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.rightsizing-tool-v1-13-0` | 19 | Rightsizing tool (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.showback-vs-chargeback-maturity-v1-13-0` | 19 | Showback vs Chargeback maturity (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.spot-adoption-strategy-v1-13-0` | 19 | Spot adoption strategy (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.spot-adoption-v1-13-0` | 19 | Spot adoption (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.storage-tier-strategy-v1-13-0` | 19 | Storage tier strategy (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.tag-governance-enforcement-v1-13-0` | 19 | Tag governance enforcement (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.tagging-atribuicao` | 19 | Tagging atribuicao | `core/lens-19-cost/axis-cross.md` |
| `lens-19.tax-fiscal-inputs-posture-v1-53-0` | 19 | Tax/fiscal inputs posture (v1.53.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.third-party-api-cost-tracking-v1-13-0` | 19 | Third-party API cost tracking (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-19.trade-off-ux-custo` | 19 | Trade-off UX × custo | `core/lens-19-cost/axis-cross.md` |
| `lens-19.unit-cost-trajectory-tracking-v1-13-0` | 19 | Unit cost trajectory tracking (v1.13.0+) | `core/lens-19-cost/axis-cross.md` |
| `lens-20.access-review` | 20 | Access review | `core/lens-20-governance/axis-cross.md` |
| `lens-20.change-management` | 20 | Change management | `core/lens-20-governance/axis-cross.md` |
| `lens-20.continuous-control-monitoring-ccm-v1-13-0` | 20 | Continuous Control Monitoring (CCM) (v1.13.0+) | `core/lens-20-governance/axis-cross.md` |
| `lens-20.dpo-ciso-presence-v1-13-0` | 20 | DPO + CISO presence (v1.13.0+) | `core/lens-20-governance/axis-cross.md` |
| `lens-20.framework-grc-predominante-v1-13-0` | 20 | Framework GRC predominante (v1.13.0+) | `core/lens-20-governance/axis-cross.md` |
| `lens-20.frameworks-aplicaveis` | 20 | Frameworks aplicaveis | `core/lens-20-governance/axis-cross.md` |
| `lens-20.modelo-de-controles-v1-13-0` | 20 | Modelo de controles (v1.13.0+) | `core/lens-20-governance/axis-cross.md` |
| `lens-20.modelo-raci` | 20 | Modelo RACI | `core/lens-20-governance/axis-cross.md` |
| `lens-20.politica-de-retention-v1-13-0` | 20 | Politica de retention (v1.13.0+) | `core/lens-20-governance/axis-cross.md` |
| `lens-20.postura-compliance` | 20 | Postura compliance | `core/lens-20-governance/axis-cross.md` |
| `lens-20.postura-sobre-data-residency` | 20 | Postura sobre data residency | `core/lens-20-governance/axis-cross.md` |
| `lens-20.segregacao-de-ambientes` | 20 | Segregacao de ambientes | `core/lens-20-governance/axis-cross.md` |
| `lens-20.trilhas-de-auditoria` | 20 | Trilhas de auditoria | `core/lens-20-governance/axis-cross.md` |
| `lens-21.agent-framework-v1-13-0` | 21 | Agent framework (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.agent-graph-state-management-v1-52-0` | 21 | Agent graph state management (v1.52.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.agent-metrics-tracked-v1-13-0` | 21 | Agent metrics tracked (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.agentic-complexity-tier-v1-52-0` | 21 | Agentic complexity tier (v1.52.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.ai-cost-caps-automaticos-cross-lens-19-v1-13-0` | 21 | AI cost caps automaticos (cross lens-19) (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.ai-observability-platform-cross-lens-17-v1-13-0` | 21 | AI observability platform (cross lens-17) (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.ai-safety-policy-cross-lens-16-lens-20-v1-13-0` | 21 | AI safety policy (cross lens-16, lens-20) (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.benchmark-leaderboards-v1-13-0` | 21 | Benchmark leaderboards (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.chunking-strategy-primary-v1-13-0` | 21 | Chunking strategy primary (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.communication-posture-v1-21-0-fecha-9-dimensoes-communication` | 21 | Communication posture (v1.21.0+, fecha 9 dimensoes — Communication) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.computer-use-v1-13-0` | 21 | Computer Use (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.context-engineering-v1-13-0` | 21 | Context engineering (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.context-window-management-v1-13-0` | 21 | Context window management (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.contexto-e-memoria` | 21 | Contexto e memoria | `core/lens-21-harness/axis-cross.md` |
| `lens-21.control-limits-v1-21-0-fecha-9-dimensoes-control` | 21 | Control limits (v1.21.0+, fecha 9 dimensoes — Control) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.cost-per-outcome-tracking-v1-13-0` | 21 | Cost per outcome tracking (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.embedding-model-v1-13-0` | 21 | Embedding model (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.embedding-model-versioning-v1-13-0` | 21 | Embedding model versioning (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.enrichment-loop-v1-21-0-edd` | 21 | Enrichment loop (v1.21.0+, EDD) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.estrategia-de-contexto-e-memoria` | 21 | Estrategia de contexto e memoria | `core/lens-21-harness/axis-cross.md` |
| `lens-21.estrategia-evals` | 21 | Estrategia evals | `core/lens-21-harness/axis-cross.md` |
| `lens-21.estrategia-fundamentacao` | 21 | Estrategia fundamentacao | `core/lens-21-harness/axis-cross.md` |
| `lens-21.eval-categories-v1-13-0` | 21 | Eval categories (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.eval-datasets-used-v1-13-0` | 21 | Eval datasets used (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.eval-framework-v1-13-0` | 21 | Eval framework (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.eval-gates-in-ci-v1-13-0` | 21 | Eval gates in CI (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.evaluation-dimensions-v1-21-0-edd-canonico` | 21 | Evaluation dimensions (v1.21.0+, EDD canonico) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.fine-tuning-approach-v1-13-0` | 21 | Fine-tuning approach (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.golden-dataset-governance-v1-21-0-edd` | 21 | Golden dataset governance (v1.21.0+, EDD) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.guardrails-framework-v1-13-0` | 21 | Guardrails framework (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.hallucination-rate-measurement-v1-13-0` | 21 | Hallucination rate measurement (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.hybrid-search-adoption-v1-13-0` | 21 | Hybrid search adoption (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.intent-routing-posture-v1-52-0` | 21 | Intent routing posture (v1.52.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.json-mode-structured-outputs-v1-13-0` | 21 | JSON Mode/Structured Outputs (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.judge-strategy-v1-21-0-edd` | 21 | Judge strategy (v1.21.0+, EDD) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.llm-gateway-abstraction-v1-13-0` | 21 | LLM gateway abstraction (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.llm-provider-primary-v1-13-0` | 21 | LLM provider primary (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.mcp-model-context-protocol-adoption-v1-13-0` | 21 | MCP (Model Context Protocol) adoption (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.mcp-primitives-used-v1-13-0` | 21 | MCP primitives used (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.memory-framework-v1-13-0` | 21 | Memory framework (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.memory-variants-used-v1-13-0` | 21 | Memory variants used (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.model-drift-detection-v1-13-0` | 21 | Model drift detection (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.model-tiering-right-sizing-v1-52-0` | 21 | Model tiering / right-sizing (v1.52.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.modelo-agentes` | 21 | Modelo agentes | `core/lens-21-harness/axis-cross.md` |
| `lens-21.multimodal-ai-v1-13-0` | 21 | Multimodal AI (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.observability-depth-v1-21-0-fecha-9-dimensoes-observability` | 21 | Observability depth (v1.21.0+, fecha 9 dimensoes — Observability) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.online-evaluation-posture-v1-21-0-edd` | 21 | Online evaluation posture (v1.21.0+, EDD) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.orquestracao-agentes` | 21 | Orquestracao agentes | `core/lens-21-harness/axis-cross.md` |
| `lens-21.permission-model-v1-21-0-fecha-9-dimensoes-permission` | 21 | Permission model (v1.21.0+, fecha 9 dimensoes — Permission) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.postura-llm` | 21 | Postura LLM | `core/lens-21-harness/axis-cross.md` |
| `lens-21.postura-mcp` | 21 | Postura MCP | `core/lens-21-harness/axis-cross.md` |
| `lens-21.postura-provedor` | 21 | Postura provedor | `core/lens-21-harness/axis-cross.md` |
| `lens-21.prompt-injection-defense-cross-lens-16-v1-13-0` | 21 | Prompt injection defense (cross lens-16) (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.prompt-management-v1-13-0` | 21 | Prompt management (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.prompt-versioning-v1-13-0` | 21 | Prompt versioning (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.query-rewriting-v1-13-0` | 21 | Query rewriting (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.rag` | 21 | RAG | `core/lens-21-harness/axis-cross.md` |
| `lens-21.rag-metrics-tracked-v1-13-0` | 21 | RAG metrics tracked (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.re-ranking-v1-13-0` | 21 | Re-ranking (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.reasoning-control-cot-v1-32-0` | 21 | Reasoning control / COT (v1.32.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.red-teaming-tools-v1-13-0` | 21 | Red-teaming tools (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.retry-backoff-strategy-llm-calls-v1-13-0` | 21 | Retry/backoff strategy LLM calls (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.rlhf-rlaif-dpo-v1-13-0` | 21 | RLHF/RLAIF/DPO (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.sandbox-isolation-for-tool-use-cross-lens-16-v1-13-0` | 21 | Sandbox isolation for tool use (cross lens-16) (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.self-hosted-llm-deployment-v1-13-0` | 21 | Self-hosted LLM deployment (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.streaming-responses-v1-13-0` | 21 | Streaming responses (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.subgraph-encapsulation-v1-52-0` | 21 | Subgraph encapsulation (v1.52.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.system-prompt-artefato` | 21 | System prompt artefato | `core/lens-21-harness/axis-cross.md` |
| `lens-21.system-prompt-layers-v1-13-0` | 21 | System prompt layers (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.token-observability-sistemic-v1-13-0` | 21 | Token observability sistemic (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.tool-calling-standard-v1-13-0` | 21 | Tool calling standard (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.tool-tracing-v1-13-0` | 21 | Tool tracing (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.tool-use` | 21 | Tool use | `core/lens-21-harness/axis-cross.md` |
| `lens-21.transversal-layers-coverage-v1-32-0` | 21 | Transversal layers coverage (v1.32.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-21.vector-store-v1-13-0` | 21 | Vector store (v1.13.0+) | `core/lens-21-harness/axis-cross.md` |
| `lens-22.active-active-conflict-resolution-v1-13-0` | 22 | Active-active conflict resolution (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.adr-adoption` | 22 | ADR adoption | `core/lens-22-systems/axis-cross.md` |
| `lens-22.adr-template-v1-13-0` | 22 | ADR template (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.antifragility-posture` | 22 | Antifragility posture | `core/lens-22-systems/axis-cross.md` |
| `lens-22.arc42-sections-coverage-v1-13-0` | 22 | arc42 sections coverage (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.archimate` | 22 | ArchiMate | `core/lens-22-systems/axis-cross.md` |
| `lens-22.asrs-declared-v1-13-0` | 22 | ASRs declared (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.atam-usage-v1-13-0` | 22 | ATAM usage (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.c4-model-levels-v1-13-0` | 22 | C4 Model levels (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.capacidade-limits-explicit-v1-13-0` | 22 | Capacidade limits explicit (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.cbam-usage-v1-13-0` | 22 | CBAM usage (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.cell-based-architecture-v1-13-0` | 22 | Cell-Based Architecture (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.chaos-engineering-v1-13-0` | 22 | Chaos engineering (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.cognitive-load-monitoring-v1-13-0` | 22 | Cognitive load monitoring (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.conway-s-law-awareness` | 22 | Conway's Law awareness | `core/lens-22-systems/axis-cross.md` |
| `lens-22.cosmovisao-mach-v1-13-0` | 22 | Cosmovisao MACH (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.decomposicao-multi-superficie` | 22 | Decomposicao multi-superficie | `core/lens-22-systems/axis-cross.md` |
| `lens-22.decomposicao-predominante` | 22 | Decomposicao predominante | `core/lens-22-systems/axis-cross.md` |
| `lens-22.dependencias-externas-estruturais-map-v1-13-0` | 22 | Dependencias externas estruturais map (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.distributed-consensus-v1-13-0` | 22 | Distributed consensus (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.distributed-patterns` | 22 | Distributed patterns | `core/lens-22-systems/axis-cross.md` |
| `lens-22.documentation-framework-v1-13-0` | 22 | Documentation framework (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.documentation-tooling-v1-13-0` | 22 | Documentation tooling (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.edge-architecture-v1-13-0` | 22 | Edge architecture (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.edge-compute-provider` | 22 | Edge compute provider | `core/lens-22-systems/axis-cross.md` |
| `lens-22.edge-database` | 22 | Edge database | `core/lens-22-systems/axis-cross.md` |
| `lens-22.edge-databases-v1-13-0` | 22 | Edge databases (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.eight-fallacies-awareness-v1-13-0` | 22 | Eight Fallacies awareness (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.emergent-properties-tracked-v1-13-0` | 22 | Emergent properties tracked (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.estrategia-multi-regiao` | 22 | Estrategia multi-regiao | `core/lens-22-systems/axis-cross.md` |
| `lens-22.eval-driven-architecture-v1-13-0` | 22 | Eval-Driven Architecture (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.fitness-functions-v1-13-0` | 22 | Fitness Functions (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.fluxos-de-energia-tracked-v1-13-0` | 22 | Fluxos de energia tracked (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.fram-adoption` | 22 | FRAM adoption | `core/lens-22-systems/axis-cross.md` |
| `lens-22.gossip-protocols-v1-13-0` | 22 | Gossip protocols (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.graceful-degradation-v1-13-0` | 22 | Graceful degradation (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.hedged-requests-v1-13-0` | 22 | Hedged Requests (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.hollnagel-4-abilities` | 22 | Hollnagel 4 Abilities | `core/lens-22-systems/axis-cross.md` |
| `lens-22.ieee-42010` | 22 | IEEE 42010 | `core/lens-22-systems/axis-cross.md` |
| `lens-22.just-culture` | 22 | Just Culture | `core/lens-22-systems/axis-cross.md` |
| `lens-22.just-culture-dekker-v1-13-0` | 22 | Just Culture Dekker (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.llm-gateway-pattern-v1-13-0` | 22 | LLM Gateway Pattern (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.loops-de-feedback-explicit-v1-13-0` | 22 | Loops de feedback explicit (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.modelo-de-degradacao` | 22 | Modelo de degradacao | `core/lens-22-systems/axis-cross.md` |
| `lens-22.modos-de-falha-distincao-v1-13-0` | 22 | Modos de falha distincao (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.multi-llm-provider-failover-v1-13-0` | 22 | Multi-LLM Provider Failover (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.multi-region-strategy` | 22 | Multi-region strategy | `core/lens-22-systems/axis-cross.md` |
| `lens-22.pontos-de-alavancagem-usados-v1-13-0` | 22 | Pontos de alavancagem usados (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.postura-sobre-fronteiras` | 22 | Postura sobre fronteiras | `core/lens-22-systems/axis-cross.md` |
| `lens-22.postura-sobre-lei-de-conway` | 22 | Postura sobre Lei de Conway | `core/lens-22-systems/axis-cross.md` |
| `lens-22.quality-attribute-scenarios-v1-13-0` | 22 | Quality Attribute Scenarios (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.rag-systems-architecture-v1-13-0` | 22 | RAG Systems Architecture (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.reactive-manifesto-adherence-v1-13-0` | 22 | Reactive Manifesto adherence (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.reconhecimento-de-estilo-arquitetural` | 22 | Reconhecimento de estilo arquitetural | `core/lens-22-systems/axis-cross.md` |
| `lens-22.reference-architecture-per-industry-v1-13-0` | 22 | Reference Architecture per industry (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.reference-architecture-v1-13-0` | 22 | Reference Architecture (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.resilience-engineering-v1-13-0` | 22 | Resilience Engineering (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.resiliencia-alvo` | 22 | Resiliencia alvo | `core/lens-22-systems/axis-cross.md` |
| `lens-22.steady-state-hypothesis-v1-13-0` | 22 | Steady State Hypothesis (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.structurizr-dsl-adoption-v1-13-0` | 22 | Structurizr DSL adoption (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.system-dynamics-modeling-v1-13-0` | 22 | System Dynamics modeling (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.systems-thinking-framework-v1-13-0` | 22 | Systems Thinking framework (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.systems-thinking-patterns` | 22 | Systems Thinking patterns | `core/lens-22-systems/axis-cross.md` |
| `lens-22.team-topologies-alignment` | 22 | Team Topologies alignment | `core/lens-22-systems/axis-cross.md` |
| `lens-22.togaf-adm-adoption-v1-13-0` | 22 | TOGAF ADM adoption (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.token-streaming-architecture` | 22 | Token Streaming Architecture | `core/lens-22-systems/axis-cross.md` |
| `lens-22.topologia-macro` | 22 | Topologia macro | `core/lens-22-systems/axis-cross.md` |
| `lens-22.topology` | 22 | Topology | `core/lens-22-systems/axis-cross.md` |
| `lens-22.utility-tree-atam` | 22 | Utility Tree (ATAM) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.utility-tree-atam-v1-13-0` | 22 | Utility Tree ATAM (v1.13.0+) | `core/lens-22-systems/axis-cross.md` |
| `lens-22.zachman-framework` | 22 | Zachman Framework | `core/lens-22-systems/axis-cross.md` |
| `lens-23.baas-backend-as-a-service-v1-13-0` | 23 | BaaS Backend-as-a-Service (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.carbon-aware-computing-v1-13-0` | 23 | Carbon-aware computing (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.categoria-de-execucao` | 23 | Categoria de execucao | `core/lens-23-platform/axis-cross.md` |
| `lens-23.cdn-provider-v1-13-0` | 23 | CDN provider (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.certificate-manager-v1-13-0` | 23 | Certificate manager (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.cloud-native-security-stack-v1-13-0` | 23 | Cloud-native security stack (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.cloud-provider-primary-v1-13-0` | 23 | Cloud provider primary (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.configuration-management-v1-13-0` | 23 | Configuration management (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.container-base-image-v1-13-0` | 23 | Container base image (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.container-orchestration-platform-v1-13-0` | 23 | Container orchestration platform (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.container-signing-v1-13-0` | 23 | Container signing (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.container-vulnerability-scanner-v1-13-0` | 23 | Container vulnerability scanner (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.cost-observability-maturity-cross-lens-19-v1-13-0` | 23 | Cost observability maturity (cross lens-19) (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.cost-tagging-strategy-v1-13-0` | 23 | Cost tagging strategy (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.data-replication-cross-region-v1-13-0` | 23 | Data replication cross-region (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.dbaas-v1-13-0` | 23 | DBaaS (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.ddos-protection-v1-13-0` | 23 | DDoS protection (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.dns-provider-failover-v1-13-0` | 23 | DNS provider + failover (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.drift-detection-v1-13-0` | 23 | Drift detection (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.edge-database-v1-13-0` | 23 | Edge database (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.edge-first-architecture-v1-13-0` | 23 | Edge-first architecture (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.edge-platform-v1-13-0` | 23 | Edge platform (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.ephemeral-environment-tool-v1-13-0` | 23 | Ephemeral environment tool (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.estrategia-multi-regiao` | 23 | Estrategia multi-regiao | `core/lens-23-platform/axis-cross.md` |
| `lens-23.finops-tool-v1-13-0` | 23 | FinOps tool (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.frontend-paas-v1-13-0` | 23 | Frontend PaaS (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.gitops-controller-v1-13-0` | 23 | GitOps controller (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.gitops-maturity-v1-13-0` | 23 | GitOps maturity (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.iac` | 23 | IaC | `core/lens-23-platform/axis-cross.md` |
| `lens-23.iac-tool-v1-13-0` | 23 | IaC tool (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.ingress-controller-v1-13-0` | 23 | Ingress controller (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.kms-provider-v1-13-0` | 23 | KMS provider (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.kubernetes-operators-v1-13-0` | 23 | Kubernetes operators (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.lock-in-posture-v1-13-0` | 23 | Lock-in posture (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.modelo-de-provedor` | 23 | Modelo de provedor | `core/lens-23-platform/axis-cross.md` |
| `lens-23.multi-cloud-abstraction-tool-v1-13-0` | 23 | Multi-cloud abstraction tool (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.multi-region-detalhada-v1-13-0` | 23 | Multi-region detalhada (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.multi-region-strategy-detalhada-v1-13-0` | 23 | Multi-region strategy detalhada (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.multi-tenancy-isolation-cross-lens-22-v1-13-0` | 23 | Multi-tenancy isolation (cross lens-22) (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.network-architecture-v1-13-0` | 23 | Network architecture (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.org-hierarchy-v1-13-0` | 23 | Org hierarchy (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.paas-container-platform-v1-13-0` | 23 | PaaS container platform (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.postura-edge` | 23 | Postura edge | `core/lens-23-platform/axis-cross.md` |
| `lens-23.postura-lock-in` | 23 | Postura lock-in | `core/lens-23-platform/axis-cross.md` |
| `lens-23.postura-sobre-lock-in` | 23 | Postura sobre lock-in | `core/lens-23-platform/axis-cross.md` |
| `lens-23.reserved-compute-commitment-v1-13-0` | 23 | Reserved compute commitment (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.rightsizing-tool-v1-13-0` | 23 | Rightsizing tool (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.rpo-rto-documented-v1-13-0` | 23 | RPO/RTO documented (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.sandbox-e-ambientes-efemeros` | 23 | Sandbox e ambientes efemeros | `core/lens-23-platform/axis-cross.md` |
| `lens-23.secrets-manager-v1-13-0` | 23 | Secrets manager (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.serverless-containers-v1-13-0` | 23 | Serverless containers (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.serverless-functions-provider-v1-13-0` | 23 | Serverless functions provider (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.service-mesh-v1-13-0` | 23 | Service mesh (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.spot-adoption-v1-13-0` | 23 | Spot adoption (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.topologia-de-rede` | 23 | Topologia de rede | `core/lens-23-platform/axis-cross.md` |
| `lens-23.waf-v1-13-0` | 23 | WAF (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-23.zero-trust-networking-v1-13-0` | 23 | Zero-trust networking (v1.13.0+) | `core/lens-23-platform/axis-cross.md` |
| `lens-24.brand-archetype-dominante-v1-13-0` | 24 | Brand archetype dominante (v1.13.0+) | `core/lens-24-positioning/axis-cross.md` |
| `lens-24.canais-predominantes` | 24 | Canais predominantes | `core/lens-24-positioning/axis-cross.md` |
| `lens-24.categoria-competitiva` | 24 | Categoria competitiva | `core/lens-24-positioning/axis-cross.md` |
| `lens-24.estrategia-go-to-market` | 24 | Estrategia go-to-market | `core/lens-24-positioning/axis-cross.md` |
| `lens-24.estrategia-seo-organica` | 24 | Estrategia SEO/organica | `core/lens-24-positioning/axis-cross.md` |
| `lens-24.framework-de-positioning-predominante-v1-13-0` | 24 | Framework de positioning predominante (v1.13.0+) | `core/lens-24-positioning/axis-cross.md` |
| `lens-24.framework-de-pricing-predominante-v1-13-0` | 24 | Framework de pricing predominante (v1.13.0+) | `core/lens-24-positioning/axis-cross.md` |
| `lens-24.framework-de-storytelling-predominante-v1-13-0` | 24 | Framework de storytelling predominante (v1.13.0+) | `core/lens-24-positioning/axis-cross.md` |
| `lens-24.identidade-verbal` | 24 | Identidade verbal | `core/lens-24-positioning/axis-cross.md` |
| `lens-24.moats-principais` | 24 | Moats principais | `core/lens-24-positioning/axis-cross.md` |
| `lens-24.modelo-de-pricing` | 24 | Modelo de pricing | `core/lens-24-positioning/axis-cross.md` |
| `lens-24.persona-de-compra` | 24 | Persona de compra | `core/lens-24-positioning/axis-cross.md` |
| `lens-25.artifact-management` | 25 | Artifact management | `core/lens-25-release/axis-cross.md` |
| `lens-25.auto-rollback-policy-v1-13-0` | 25 | Auto-rollback policy (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.branching-strategy` | 25 | Branching strategy | `core/lens-25-release/axis-cross.md` |
| `lens-25.browser-extension-pipeline-cross-lens-31-v1-13-0` | 25 | Browser extension pipeline (cross lens-31) (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.build-provenance-attestation-v1-13-0` | 25 | Build provenance attestation (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.build-tool-v1-13-0` | 25 | Build tool (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.cache-strategy-v1-13-0` | 25 | Cache strategy (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.cadencia` | 25 | Cadencia | `core/lens-25-release/axis-cross.md` |
| `lens-25.canary-analysis-tool-v1-13-0` | 25 | Canary analysis tool (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.ci-cd-container-scanning-v1-13-0` | 25 | CI/CD container scanning (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.ci-cd-dast-v1-13-0` | 25 | CI/CD DAST (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.ci-cd-dependency-scanning-v1-13-0` | 25 | CI/CD dependency scanning (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.ci-cd-iac-scanning-v1-13-0` | 25 | CI/CD IaC scanning (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.ci-cd-license-scanning-v1-13-0` | 25 | CI/CD license scanning (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.ci-cd-platform-v1-13-0` | 25 | CI/CD platform (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.ci-cd-sast-v1-13-0` | 25 | CI/CD SAST (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.ci-cd-secret-scanning-v1-13-0` | 25 | CI/CD secret scanning (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.commit-conventions-v1-13-0` | 25 | Commit conventions (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.container-registry-v1-13-0` | 25 | Container registry (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.continuous-delivery-maturity-v1-13-0` | 25 | Continuous Delivery maturity (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.database-deployment-pattern-v1-13-0` | 25 | Database deployment pattern (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.deployment-gate-composition-v1-59-0` | 25 | Deployment gate composition (v1.59.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.deployment-risk-evaluation-v1-13-0` | 25 | Deployment risk evaluation (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.deployment-strategy-primary-v1-13-0` | 25 | Deployment strategy primary (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.desktop-release-pipeline-cross-lens-31-v1-13-0` | 25 | Desktop release pipeline (cross lens-31) (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.dora-metrics-platform-v1-13-0` | 25 | DORA metrics platform (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.dora-tier-targeted-v1-13-0` | 25 | DORA tier targeted (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.feature-flag-platform-cross-lens-9-v1-13-0` | 25 | Feature flag platform (cross lens-9) (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.feature-flags` | 25 | Feature flags | `core/lens-25-release/axis-cross.md` |
| `lens-25.feature-flags-como-disciplina` | 25 | Feature flags como disciplina | `core/lens-25-release/axis-cross.md` |
| `lens-25.gitops-for-cd-cross-lens-23-v1-13-0` | 25 | GitOps for CD (cross lens-23) (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.hermetic-builds-v1-13-0` | 25 | Hermetic builds (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.hotfix-process-v1-13-0` | 25 | Hotfix process (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.metricas-dora` | 25 | Metricas DORA | `core/lens-25-release/axis-cross.md` |
| `lens-25.mobile-release-pipeline-cross-lens-31-v1-13-0` | 25 | Mobile release pipeline (cross lens-31) (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.monorepo-tooling-v1-13-0` | 25 | Monorepo tooling (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.pipeline-as-code-format-v1-13-0` | 25 | Pipeline-as-Code format (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.pipeline-por-superficie` | 25 | Pipeline por superficie | `core/lens-25-release/axis-cross.md` |
| `lens-25.pre-commit-hooks-v1-13-0` | 25 | Pre-Commit hooks (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.progressive-delivery` | 25 | Progressive delivery | `core/lens-25-release/axis-cross.md` |
| `lens-25.progressive-delivery-tool-v1-13-0` | 25 | Progressive delivery tool (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.release-coordination-tool-v1-13-0` | 25 | Release coordination tool (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.release-notes-automation-v1-13-0` | 25 | Release notes automation (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.release-orchestration-multi-servico` | 25 | Release orchestration multi-servico | `core/lens-25-release/axis-cross.md` |
| `lens-25.rollback` | 25 | Rollback | `core/lens-25-release/axis-cross.md` |
| `lens-25.rollback-strategy-v1-13-0` | 25 | Rollback strategy (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.sbom-tool-v1-13-0` | 25 | SBOM tool (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.slsa-level-v1-13-0` | 25 | SLSA Level (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.supply-chain-security-framework-v1-13-0` | 25 | Supply chain security framework (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.webhook-release-pipeline-cross-lens-31-v1-13-0` | 25 | Webhook release pipeline (cross lens-31) (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-25.wordpress-plugin-pipeline-cross-lens-31-v1-13-0` | 25 | WordPress plugin pipeline (cross lens-31) (v1.13.0+) | `core/lens-25-release/axis-cross.md` |
| `lens-26.aarrr-pirate-metrics-mcclure-2007-v1-13-0` | 26 | AARRR Pirate Metrics McClure 2007 (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.ai-analytics-integration-cross-lens-21-v1-13-0` | 26 | AI Analytics integration (cross lens-21) (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.bi-dashboards-platform-v1-13-0` | 26 | BI dashboards platform (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.catalogo-experimentos` | 26 | Catalogo experimentos | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.causal-inference-platform-v1-13-0` | 26 | Causal inference platform (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.cdp-customer-data-platform-v1-13-0` | 26 | CDP Customer Data Platform (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.coleta` | 26 | Coleta | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.consent-management-platform-cross-lens-28-v1-13-0` | 26 | Consent management platform (cross lens-28) (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.cookieless-tracking-v1-13-0` | 26 | Cookieless tracking (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.cost-attribution-instrumentation-v1-53-0` | 26 | Cost attribution instrumentation (v1.53.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.data-contracts-adoption-jones-v1-13-0` | 26 | Data Contracts adoption Jones (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.data-lineage-tool-v1-13-0` | 26 | Data lineage tool (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.data-mesh-adoption-dehghani-2019-v1-13-0` | 26 | Data Mesh adoption Dehghani 2019 (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.data-products-discipline-v1-13-0` | 26 | Data Products discipline (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.data-quality-observability-tool-v1-13-0` | 26 | Data quality observability tool (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.data-transformation-tool-v1-13-0` | 26 | Data transformation tool (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.data-warehouse-v1-13-0` | 26 | Data warehouse (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.event-taxonomy-framework-v1-13-0` | 26 | Event taxonomy framework (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.experimentation-platform-v1-13-0` | 26 | Experimentation platform (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.feature-usage-analytics-granularity-v1-13-0` | 26 | Feature usage analytics granularity (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.framework-experimentacao` | 26 | Framework experimentacao | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.heart-framework-google-v1-13-0` | 26 | HEART framework Google (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.holdout-geographies-synthetic-control-v1-13-0` | 26 | Holdout geographies / synthetic control (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.identity-resolution-strategy-v1-13-0` | 26 | Identity resolution strategy (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.lakehouse-architecture-v1-13-0` | 26 | Lakehouse architecture (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.marketing-automation-reverse-etl-destination-v1-13-0` | 26 | Marketing automation reverse ETL destination (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.multi-armed-bandit-method-v1-13-0` | 26 | Multi-armed bandit method (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.north-star-metric` | 26 | North star metric | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.north-star-metric-framework-ellis-v1-13-0` | 26 | North Star Metric framework Ellis (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.notebooks-platform-v1-13-0` | 26 | Notebooks platform (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.olap-cubes-platform-v1-13-0` | 26 | OLAP cubes platform (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.per-surface-event-taxonomy-consistency-cross-lens-31-v1-13-0` | 26 | Per-surface event taxonomy consistency (cross lens-31) (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.personalization-engines-v1-13-0` | 26 | Personalization engines (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.plg-product-led-growth-metrics-v1-13-0` | 26 | PLG Product-Led Growth metrics (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.postura-peeking` | 26 | Postura peeking | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.postura-sobre-peeking` | 26 | Postura sobre peeking | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.privacy-preserving-analytics-cross-lens-28-v1-13-0` | 26 | Privacy-preserving analytics (cross lens-28) (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.product-analytics-maturity-tier-reforge-v1-13-0` | 26 | Product analytics maturity tier (Reforge) (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.product-analytics-platform-v1-13-0` | 26 | Product analytics platform (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.reverse-etl-tool-v1-13-0` | 26 | Reverse ETL tool (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.sample-ratio-mismatch-srm-detection-v1-13-0` | 26 | Sample Ratio Mismatch (SRM) detection (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.self-serve-analytics-maturity-v1-13-0` | 26 | Self-Serve Analytics maturity (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.semantic-layer-v1-13-0` | 26 | Semantic layer (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.session-analysis-tool-v1-13-0` | 26 | Session analysis tool (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.statistical-methods-v1-13-0` | 26 | Statistical methods (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.streaming-analytics-platform-v1-13-0` | 26 | Streaming analytics platform (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.switchback-experiments-v1-13-0` | 26 | Switchback experiments (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.taxonomia-cross-superficie` | 26 | Taxonomia cross-superficie | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.taxonomia-eventos` | 26 | Taxonomia eventos | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.warehouse` | 26 | Warehouse | `core/lens-26-analytics/axis-cross.md` |
| `lens-26.web-analytics-platform-v1-13-0` | 26 | Web analytics platform (v1.13.0+) | `core/lens-26-analytics/axis-cross.md` |
| `lens-27.4-team-types-explicit-v1-13-0` | 27 | 4 team types explicit (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.adocao-de-team-topologies` | 27 | Adocao de Team Topologies | `core/lens-27-teams/axis-cross.md` |
| `lens-27.api-contracts-entre-times-v1-13-0` | 27 | API contracts entre times (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.codeowners-file-github-v1-13-0` | 27 | CODEOWNERS file GitHub (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.cognitive-load` | 27 | Cognitive load | `core/lens-27-teams/axis-cross.md` |
| `lens-27.cognitive-load-theory-sweller-1988-explicit-v1-13-0` | 27 | Cognitive Load Theory (Sweller 1988) explicit (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.communities-of-practice-cop-v1-13-0` | 27 | Communities of Practice (CoP) (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.communities-of-practice-cop-wenger-1998-v1-13-0` | 27 | Communities of Practice (CoP) — Wenger 1998 (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.cross-team-coord-framework-v1-13-0` | 27 | Cross-team coord framework (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.devex-framework-adoption-v1-13-0` | 27 | DevEx Framework adoption (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.dora-4-metrics-tracked-v1-13-0` | 27 | DORA 4 metrics tracked (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.dora-metrics-adoption-per-team-v1-13-0` | 27 | DORA Metrics adoption per team (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.dx-engineering-discipline-v1-13-0` | 27 | DX Engineering discipline (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.enabling-team-posture-v1-13-0` | 27 | Enabling team posture (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.gitops-for-team-topology-v1-13-0` | 27 | GitOps for Team Topology (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.idp-product-v1-13-0` | 27 | IDP product (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.inner-source` | 27 | Inner source | `core/lens-27-teams/axis-cross.md` |
| `lens-27.inner-source-framework-v1-13-0` | 27 | Inner Source framework (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.inner-source-product-framework-v1-13-0` | 27 | Inner Source product framework (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.innersource-maturity-model-v1-13-0` | 27 | InnerSource Maturity Model (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.inverse-conway-maneuver-awareness-v1-13-0` | 27 | Inverse Conway Maneuver awareness (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.liberating-structures-usage-v1-13-0` | 27 | Liberating Structures usage (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.modalidades-de-interacao` | 27 | Modalidades de interacao | `core/lens-27-teams/axis-cross.md` |
| `lens-27.okr-cadence-v1-13-0` | 27 | OKR cadence (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.okrs-cross-team-v1-13-0` | 27 | OKRs cross-team (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.on-call-rotation-per-component-v1-13-0` | 27 | On-call rotation per component (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.ownership-maps` | 27 | Ownership maps | `core/lens-27-teams/axis-cross.md` |
| `lens-27.ownership-policy-contra-zonas-cinzentas-orfas-v1-13-0` | 27 | Ownership policy contra zonas cinzentas/orfas (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.platform-as-product-mindset-v1-13-0` | 27 | Platform-as-Product mindset (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.platform-engineering-as-discipline-v1-13-0` | 27 | Platform Engineering as discipline (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.platform-team-maturity-v1-13-0` | 27 | Platform team maturity (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.postura-sobre-reorgs` | 27 | Postura sobre reorgs | `core/lens-27-teams/axis-cross.md` |
| `lens-27.reverse-conway-detection-v1-13-0` | 27 | Reverse Conway detection (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.rfc-canonical-sections-v1-13-0` | 27 | RFC canonical sections (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.rfc-process` | 27 | RFC process | `core/lens-27-teams/axis-cross.md` |
| `lens-27.rfc-template-v1-13-0` | 27 | RFC template (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.self-organization-framework-v1-13-0` | 27 | Self-organization framework (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.service-catalog-v1-13-0` | 27 | Service Catalog (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.sociotechnical-systems-theory-v1-13-0` | 27 | Sociotechnical Systems Theory (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.space-framework-adoption-v1-13-0` | 27 | SPACE Framework adoption (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.spotify-model-adoption-v1-13-0` | 27 | Spotify model adoption (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.team-api-canvas-adoption-v1-13-0` | 27 | Team API Canvas adoption (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.team-lifecycle-tuckman-awareness-v1-13-0` | 27 | Team lifecycle (Tuckman) awareness (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.team-performance-curve-katzenbach-smith-awareness-v1-13-0` | 27 | Team Performance Curve (Katzenbach-Smith) awareness (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.team-sizing-canonical-v1-13-0` | 27 | Team Sizing canonical (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.tech-radar-adoption-v1-13-0` | 27 | Tech Radar adoption (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-27.tech-radar-v1-13-0` | 27 | Tech Radar (v1.13.0+) | `core/lens-27-teams/axis-cross.md` |
| `lens-28.adocao-de-privacy-by-design` | 28 | Adocao de Privacy by Design | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.ai-privacy-4-categorias-tracked-v1-13-0` | 28 | AI Privacy 4 categorias tracked (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.ai-privacy-specifics-v1-13-0` | 28 | AI Privacy specifics (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.bases-legais-predominantes-v1-13-0` | 28 | Bases legais predominantes (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.canary-token-detection-v1-13-0` | 28 | Canary token detection (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.cmp-product-v1-13-0` | 28 | CMP product (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.compliance-regime-coverage-v1-13-0` | 28 | Compliance regime coverage (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.consent-dashboard-pattern-v1-13-0` | 28 | Consent dashboard pattern (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.consent-management-approach-v1-13-0` | 28 | Consent management approach (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.cross-border-transfers-v1-13-0` | 28 | Cross-border Transfers (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.cross-tenant-retrieval-bypass-detection-v1-13-0` | 28 | Cross-tenant retrieval bypass detection (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.data-discovery-tool-v1-13-0` | 28 | Data Discovery Tool (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.data-flow-mapping` | 28 | Data flow mapping | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.data-flow-mapping-cadence-v1-13-0` | 28 | Data Flow Mapping cadence (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.data-minimization-audit-cadence-v1-13-0` | 28 | Data Minimization audit cadence (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.differential-privacy-mode-v1-13-0` | 28 | Differential Privacy mode (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.direito-ao-esquecimento` | 28 | Direito ao esquecimento | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.dpia-frequency-v1-13-0` | 28 | DPIA frequency (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.dsar-automation-v1-13-0` | 28 | DSAR Automation (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.federated-learning-algorithm-v1-13-0` | 28 | Federated Learning algorithm (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.global-privacy-control-gpc-v1-13-0` | 28 | Global Privacy Control (GPC) (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.granularidade-de-consent` | 28 | Granularidade de consent | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.homomorphic-encryption-scheme-v1-13-0` | 28 | Homomorphic Encryption scheme (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.iab-tcf-adoption-v1-13-0` | 28 | IAB TCF adoption (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.key-management-strategy-v1-13-0` | 28 | Key management strategy (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.llm-memorization-defense-v1-13-0` | 28 | LLM Memorization Defense (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.memorization-mitigation-v1-13-0` | 28 | Memorization mitigation (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.postura-sobre-fronteiras-geograficas` | 28 | Postura sobre fronteiras geograficas | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.privacidade-em-ia` | 28 | Privacidade em IA | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.privacy-ai-maturity-v1-13-0` | 28 | Privacy AI maturity (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.privacy-attack-defense-v1-13-0` | 28 | Privacy Attack Defense (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.privacy-budget-calculus-v1-13-0` | 28 | Privacy Budget Calculus (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.privacy-design-strategies-hoepman-v1-13-0` | 28 | Privacy Design Strategies Hoepman (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.privacy-framework-adoption-v1-13-0` | 28 | Privacy framework adoption (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.privacy-preserving-ml-technique-v1-13-0` | 28 | Privacy-preserving ML technique (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.revogacao-parity-v1-13-0` | 28 | Revogacao parity (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.schrems-ii-compliance-v1-13-0` | 28 | Schrems II Compliance (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.schrems-ii-per-sub-processor-evaluation-v1-13-0` | 28 | Schrems II per-sub-processor evaluation (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.solove-taxonomy-of-privacy-v1-13-0` | 28 | Solove Taxonomy of Privacy (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.sub-processor-management-v1-13-0` | 28 | Sub-processor management (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.synthetic-data-approach-v1-13-0` | 28 | Synthetic Data approach (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.tecnicas-de-protecao-predominantes` | 28 | Tecnicas de protecao predominantes | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.tee-adoption-v1-13-0` | 28 | TEE adoption (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.tenant-data-vs-prompt-context-isolation-v1-13-0` | 28 | Tenant data vs prompt context isolation (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.vendor-training-prohibition-v1-13-0` | 28 | Vendor training prohibition (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.watermarking-llm-outputs-v1-13-0` | 28 | Watermarking LLM Outputs (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-28.zero-knowledge-proofs-v1-13-0` | 28 | Zero-Knowledge Proofs (v1.13.0+) | `core/lens-28-privacy/axis-cross.md` |
| `lens-29.ai-content-detection-v1-13-0` | 29 | AI Content Detection (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.ai-content-tooling-v1-13-0` | 29 | AI Content tooling (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.cdn-for-content-v1-13-0` | 29 | CDN for content (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.chaves-de-i18n-desde-o-dia-1-v1-53-0` | 29 | Chaves de i18n desde o dia 1 (v1.53.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.cms` | 29 | CMS | `core/lens-29-content/axis-cross.md` |
| `lens-29.conhecimento-tacito` | 29 | Conhecimento tacito | `core/lens-29-content/axis-cross.md` |
| `lens-29.content-analytics-v1-13-0` | 29 | Content Analytics (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.content-model` | 29 | Content model | `core/lens-29-content/axis-cross.md` |
| `lens-29.content-modeling-principles-v1-13-0` | 29 | Content Modeling principles (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.content-personalization-v1-13-0` | 29 | Content personalization (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.content-strategy-framework-v1-13-0` | 29 | Content Strategy framework (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.content-surface-inventory-360-v1-54-0` | 29 | Content surface inventory 360 (v1.54.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.content-versioning-v1-13-0` | 29 | Content versioning (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.dam-product-v1-13-0` | 29 | DAM product (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.documentation-framework-v1-13-0` | 29 | Documentation framework (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.documentation-hosting-v1-13-0` | 29 | Documentation hosting (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.editorial-calendar-v1-13-0` | 29 | Editorial Calendar (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.entrega-por-superficie` | 29 | Entrega por superficie | `core/lens-29-content/axis-cross.md` |
| `lens-29.fonte-unica-de-verdade` | 29 | Fonte unica de verdade | `core/lens-29-content/axis-cross.md` |
| `lens-29.governanca-de-conhecimento-tacito` | 29 | Governanca de conhecimento tacito | `core/lens-29-content/axis-cross.md` |
| `lens-29.headless-cms-product-v1-13-0` | 29 | Headless CMS product (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.help-center-product-v1-13-0` | 29 | Help Center product (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.i18n` | 29 | i18n | `core/lens-29-content/axis-cross.md` |
| `lens-29.i18n-library-v1-13-0` | 29 | i18n library (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.internacionalizacao` | 29 | Internacionalizacao | `core/lens-29-content/axis-cross.md` |
| `lens-29.knowledge-graph-for-content-v1-13-0` | 29 | Knowledge graph for content (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.knowledge-graph-product-v1-13-0` | 29 | Knowledge graph product (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.legal-institutional-content-authorship-v1-54-0` | 29 | Legal & institutional content authorship (v1.54.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.markdown-extension-v1-13-0` | 29 | Markdown extension (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.native-platform-localization-v1-53-0` | 29 | Native-platform localization (v1.53.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.prose-linter-v1-13-0` | 29 | Prose linter (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.rag-chunking-strategy-v1-13-0` | 29 | RAG chunking strategy (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.rag-content` | 29 | RAG content | `core/lens-29-content/axis-cross.md` |
| `lens-29.rag-embedding-model-v1-13-0` | 29 | RAG embedding model (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.rag-hybrid-search-v1-13-0` | 29 | RAG hybrid search (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.rag-re-ranking-v1-13-0` | 29 | RAG re-ranking (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.rag-vector-store-v1-13-0` | 29 | RAG vector store (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.readability-targets-v1-13-0` | 29 | Readability targets (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.retrieval-framework-v1-13-0` | 29 | Retrieval framework (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.schema-org-json-ld-adoption-v1-13-0` | 29 | Schema.org / JSON-LD adoption (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.ssot-single-source-of-truth` | 29 | SSOT (Single Source of Truth) | `core/lens-29-content/axis-cross.md` |
| `lens-29.static-site-generator-for-docs-v1-13-0` | 29 | Static Site Generator for docs (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.style-guide-adoption-v1-13-0` | 29 | Style Guide adoption (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.technical-content-markup-v1-13-0` | 29 | Technical content markup (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.tms-product-v1-13-0` | 29 | TMS product (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.tone-of-voice-framework-v1-13-0` | 29 | Tone of Voice framework (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.translation-file-format-v1-13-0` | 29 | Translation file format (v1.13.0+) | `core/lens-29-content/axis-cross.md` |
| `lens-29.workflow-publicacao` | 29 | Workflow publicacao | `core/lens-29-content/axis-cross.md` |
| `lens-30.bug-report-channels-v1-13-0` | 30 | Bug report channels (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.churn-prevention-playbooks-v1-13-0` | 30 | Churn prevention playbooks (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.co-browse-screen-share-v1-13-0` | 30 | Co-browse/Screen share (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.community-driven-support-v1-13-0` | 30 | Community-driven support (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.console-de-admin-internal-tooling-v1-13-0` | 30 | Console de admin / internal tooling (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.conversational-support-ai-chatbot-v1-13-0` | 30 | Conversational support/AI chatbot (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.csm-account-ratio-v1-13-0` | 30 | CSM:account ratio (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.csm-model-v1-13-0` | 30 | CSM model (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.customer-education-academy-v1-13-0` | 30 | Customer Education/Academy (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.customer-facing-slas-v1-13-0` | 30 | Customer-facing SLAs (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.customer-health-score-components-v1-13-0` | 30 | Customer Health Score components (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.customer-identity-resolution-cross-surface-cross-lens-26-31-v1-13-0` | 30 | Customer identity resolution cross-surface (cross lens-26+31) (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.customer-journey-orchestration-v1-13-0` | 30 | Customer journey orchestration (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.customer-success-platform-v1-13-0` | 30 | Customer Success platform (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.customer-support-platform-v1-13-0` | 30 | Customer support platform (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.documentation-maturity-diataxis-procida-cross-lens-29-v1-13-0` | 30 | Documentation maturity Diataxis Procida (cross lens-29) (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.expansion-playbooks-v1-13-0` | 30 | Expansion playbooks (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.ferramentas-internas` | 30 | Ferramentas internas | `core/lens-30-support/axis-cross.md` |
| `lens-30.friccoes-as-roadmap-pipeline-v1-13-0` | 30 | Friccoes-as-roadmap pipeline (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.grr-gross-revenue-retention-target-v1-13-0` | 30 | GRR Gross Revenue Retention target (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.handoff-contracts-maturity-v1-13-0` | 30 | Handoff contracts maturity (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.handoffs-entre-estagios` | 30 | Handoffs entre estagios | `core/lens-30-support/axis-cross.md` |
| `lens-30.health-score-framework-v1-13-0` | 30 | Health score framework (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.hitl-operacional` | 30 | HITL operacional | `core/lens-30-support/axis-cross.md` |
| `lens-30.hitl-operacional-patterns-cross-lens-21-v1-13-0` | 30 | HITL operacional patterns (cross lens-21) (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.impersonation-auditada-v1-13-0` | 30 | Impersonation auditada (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.in-app-engagement-v1-13-0` | 30 | In-app engagement (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.incident-management-platform-v1-13-0` | 30 | Incident management platform (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.incident-roles-google-sre-v1-13-0` | 30 | Incident roles Google SRE (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.internal-operations-back-office-tools-v1-13-0` | 30 | Internal operations back-office tools (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.knowledge-base-ai-v1-13-0` | 30 | Knowledge base AI (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.knowledge-base-platform-cross-lens-29-v1-13-0` | 30 | Knowledge base platform (cross lens-29) (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.macros-templates-versioning-v1-13-0` | 30 | Macros/Templates versioning (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.metricas` | 30 | Metricas | `core/lens-30-support/axis-cross.md` |
| `lens-30.modelo-de-suporte` | 30 | Modelo de suporte | `core/lens-30-support/axis-cross.md` |
| `lens-30.nrr-net-revenue-retention-target-v1-13-0` | 30 | NRR Net Revenue Retention target (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.operational-metrics-v1-13-0` | 30 | Operational metrics (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.per-surface-support-taxonomy-cross-lens-31-v1-13-0` | 30 | Per-surface support taxonomy (cross lens-31) (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.politica-incidente` | 30 | Politica incidente | `core/lens-30-support/axis-cross.md` |
| `lens-30.postmortem-culture-v1-13-0` | 30 | Postmortem culture (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.postura-friccoes-repetidas` | 30 | Postura friccoes repetidas | `core/lens-30-support/axis-cross.md` |
| `lens-30.renewal-forecasting-v1-13-0` | 30 | Renewal forecasting (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.severity-matrix-v1-13-0` | 30 | Severity matrix (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.sla-credits-policy-v1-13-0` | 30 | SLA credits policy (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.status-page-platform-v1-13-0` | 30 | Status page platform (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.suporte-por-superficie` | 30 | Suporte por superficie | `core/lens-30-support/axis-cross.md` |
| `lens-30.support-tiers-v1-13-0` | 30 | Support tiers (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.survey-voc-platform-v1-13-0` | 30 | Survey/VOC platform (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.telemetry-driven-cs-v1-13-0` | 30 | Telemetry-driven CS (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.touch-model-v1-13-0` | 30 | Touch model (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.visao-360-da-conta-v1-13-0` | 30 | Visao 360 da conta (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.voice-of-customer-programs-v1-13-0` | 30 | Voice of Customer programs (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-30.voice-support-v1-13-0` | 30 | Voice support (v1.13.0+) | `core/lens-30-support/axis-cross.md` |
| `lens-31.additional-surfaces-support-v1-13-0` | 31 | Additional Surfaces support (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.apple-notarization-v1-13-0` | 31 | Apple Notarization (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.autenticacao-unificada` | 31 | Autenticacao unificada | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.background-sync-api-v1-13-0` | 31 | Background Sync API (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.biometric-auth-v1-13-0` | 31 | Biometric auth (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.biometric-authentication-v1-13-0` | 31 | Biometric authentication (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.browser-extension-manifest-version-v1-13-0` | 31 | Browser Extension Manifest version (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.cloudevents-spec-adoption-v1-13-0` | 31 | CloudEvents spec adoption (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.code-push-strategy-v1-13-0` | 31 | Code push strategy (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.code-push-v1-13-0` | 31 | Code push (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.crdt-vs-ot-choice-v1-13-0` | 31 | CRDT vs OT choice (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.cross-browser-polyfill-v1-13-0` | 31 | Cross-Browser polyfill (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.cross-surface-state-sync-v1-13-0` | 31 | Cross-Surface state sync (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.decisoes-internas-por-superficie` | 31 | Decisoes internas por superficie | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.deep-linking-strategy-v1-13-0` | 31 | Deep linking strategy (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.deprecation-http-header-rfc-9745-draft-v1-13-0` | 31 | Deprecation HTTP header RFC 9745 draft (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.desktop-auto-update-mechanism-v1-13-0` | 31 | Desktop Auto-Update mechanism (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.desktop-auto-update-v1-13-0` | 31 | Desktop Auto-Update (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.desktop-distribution-channels-v1-13-0` | 31 | Desktop Distribution channels (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.desktop-framework-v1-13-0` | 31 | Desktop Framework (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.estrategia-de-extensao-futura` | 31 | Estrategia de extensao futura | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.extension-framework-v1-13-0` | 31 | Extension Framework (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.extension-native-messaging-host-v1-13-0` | 31 | Extension Native Messaging Host (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.extension-offscreen-documents-api-v1-13-0` | 31 | Extension Offscreen Documents API (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.extension-side-panel-api-v1-13-0` | 31 | Extension Side Panel API (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.extension-stores-supported-v1-13-0` | 31 | Extension stores supported (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.file-system-access-api-v1-13-0` | 31 | File System Access API (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.fragmentacao-de-versao` | 31 | Fragmentacao de versao | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.iap-commission-awareness-v1-13-0` | 31 | IAP commission awareness (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.iap-provider-v1-13-0` | 31 | IAP provider (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.in-app-purchase-iap-provider-v1-13-0` | 31 | In-App Purchase (IAP) provider (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.linux-signature-v1-13-0` | 31 | Linux signature (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.mapa-de-superficies` | 31 | Mapa de superficies | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.mobile-architecture-pattern-v1-13-0` | 31 | Mobile architecture pattern (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.mobile-hybrid-framework-v1-13-0` | 31 | Mobile hybrid framework (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.mobile-permissions-strategy-v1-13-0` | 31 | Mobile permissions strategy (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.mobile-permissions-v1-13-0` | 31 | Mobile permissions (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.mobile-persistence-android-v1-13-0` | 31 | Mobile persistence Android (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.mobile-persistence-cross-platform-v1-13-0` | 31 | Mobile persistence cross-platform (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.mobile-persistence-ios-v1-13-0` | 31 | Mobile persistence iOS (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.mobile-state-management-react-native-v1-13-0` | 31 | Mobile state management React Native (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.mobile-state-mgmt-android-v1-13-0` | 31 | Mobile state mgmt Android (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.mobile-state-mgmt-flutter-v1-13-0` | 31 | Mobile state mgmt Flutter (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.mobile-state-mgmt-ios-v1-13-0` | 31 | Mobile state mgmt iOS (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.mobile-state-mgmt-rn-v1-13-0` | 31 | Mobile state mgmt RN (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.oauth-flow-per-surface-v1-13-0` | 31 | OAuth flow per surface (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.offline-sync` | 31 | Offline + sync | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.push-notification-provider-v1-13-0` | 31 | Push notification provider (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.push-provider-v1-13-0` | 31 | Push provider (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.pwa-installability-v1-13-0` | 31 | PWA Installability (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.release-coordenado` | 31 | Release coordenado | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.restoring-purchases-v1-13-0` | 31 | Restoring purchases (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.reuso-de-codigo` | 31 | Reuso de codigo | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.standard-webhooks-spec-adoption-v1-13-0` | 31 | Standard Webhooks spec adoption (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.sunset-http-header-rfc-8594-v1-13-0` | 31 | Sunset HTTP header RFC 8594 (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.surface-analytics-crash-reporting-v1-13-0` | 31 | Surface Analytics + Crash Reporting (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.surface-analytics-v1-13-0` | 31 | Surface Analytics (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.surface-lifecycle-stage-v1-13-0` | 31 | Surface Lifecycle stage (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.sync-library-v1-13-0` | 31 | Sync library (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.telemetria-por-superficie` | 31 | Telemetria por superficie | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.token-storage-per-surface-v1-13-0` | 31 | Token storage per surface (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.versionamento-api-multi-superficie` | 31 | Versionamento API multi-superficie | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.web-bluetooth-api-v1-13-0` | 31 | Web Bluetooth API (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.web-bluetooth-web-usb-web-nfc-api-v1-13-0` | 31 | Web Bluetooth / Web USB / Web NFC API (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.web-nfc-api-v1-13-0` | 31 | Web NFC API (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.web-push-protocol-rfc-8030-v1-13-0` | 31 | Web Push Protocol RFC 8030 (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.web-share-api-v1-13-0` | 31 | Web Share API (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.web-usb-api-v1-13-0` | 31 | Web USB API (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.webhook-management-ui-api-v1-13-0` | 31 | Webhook management UI/API (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.webhook-payload-versioning-v1-13-0` | 31 | Webhook payload versioning (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.webhook-producer-infra-v1-13-0` | 31 | Webhook Producer infra (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.webhook-producer-infrastructure-v1-13-0` | 31 | Webhook Producer infrastructure (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.webhook-retry-policy-v1-13-0` | 31 | Webhook retry policy (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.webhook-signature-standard-v1-13-0` | 31 | Webhook Signature standard (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.webhook-signature-v1-13-0` | 31 | Webhook Signature (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.windows-code-signing-v1-13-0` | 31 | Windows Code Signing (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.wordpress-build-v1-13-0` | 31 | WordPress build (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.wordpress-distribution-v1-13-0` | 31 | WordPress distribution (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.wordpress-integration-scope-v1-13-0` | 31 | WordPress integration scope (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.wordpress-license-management-v1-13-0` | 31 | WordPress License management (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.wordpress-php-compatibility-v1-13-0` | 31 | WordPress PHP compatibility (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.wordpress-plugin-build-v1-13-0` | 31 | WordPress plugin build (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.wordpress-plugin-licensing-v1-13-0` | 31 | WordPress plugin licensing (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-31.wordpress-version-compatibility-v1-13-0` | 31 | WordPress version compatibility (v1.13.0+) | `core/lens-31-surfaces/axis-cross.md` |
| `lens-32.code-duplication-threshold` | 32 | Code Duplication Threshold | `core/lens-32-static-code-quality/axis-cross.md` |
| `lens-32.cognitive-complexity-threshold` | 32 | Cognitive Complexity Threshold | `core/lens-32-static-code-quality/axis-cross.md` |
| `lens-32.cyclomatic-complexity-threshold` | 32 | Cyclomatic Complexity Threshold | `core/lens-32-static-code-quality/axis-cross.md` |
| `lens-32.function-size-threshold` | 32 | Function Size Threshold | `core/lens-32-static-code-quality/axis-cross.md` |
| `lens-32.hotspot-detection` | 32 | Hotspot Detection | `core/lens-32-static-code-quality/axis-cross.md` |
| `lens-32.maintainability-index` | 32 | Maintainability Index | `core/lens-32-static-code-quality/axis-cross.md` |
| `lens-32.module-size-threshold` | 32 | Module Size Threshold | `core/lens-32-static-code-quality/axis-cross.md` |
| `lens-32.nesting-depth-threshold` | 32 | Nesting Depth Threshold | `core/lens-32-static-code-quality/axis-cross.md` |
| `lens-32.new-code-period-policy` | 32 | New Code Period Policy | `core/lens-32-static-code-quality/axis-cross.md` |
| `lens-32.static-analysis-tool` | 32 | Static Analysis Tool | `core/lens-32-static-code-quality/axis-cross.md` |
| `lens-32.static-quality-owner` | 32 | Static Quality Owner | `core/lens-32-static-code-quality/axis-cross.md` |
| `lens-32.threshold-strategy` | 32 | Threshold Strategy | `core/lens-32-static-code-quality/axis-cross.md` |
| `lens-32.trend-dashboard` | 32 | Trend Dashboard | `core/lens-32-static-code-quality/axis-cross.md` |
