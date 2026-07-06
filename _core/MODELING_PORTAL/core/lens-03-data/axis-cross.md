---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 3
lens_slug: "data"
lens_name: "Modelagem de Dados"
wave: 3
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 03: Modelagem de Dados

**Companheiro:** `_core/MODELING_PORTAL/core/lens-03-data/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md`. Arquetipos representam combinacoes coerentes. Decisoes sobre **paradigm choice (relational/NoSQL/Vector) + Distributed consistency + Sharding + Multi-tenancy + Privacy + Warehouse + Vector store + CDC + Migrations** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Paradigma primario** | relacional / document / KV / wide-column / graph / time-series / search / vector / poliglota |
| **Normalizacao** | 3NF baseline / denormalizado para read / 6NF data vault |
| **Distributed consistency** | single-node / eventual / causal / strong / linearizable |
| **ACID vs BASE** | ACID puro / BASE / hybrid |
| **Isolation level** | Read Uncommitted / Repeatable Read / Serializable / Snapshot |
| **Replication strategy** | nenhum / master-replica / master-master / leaderless |
| **Replication mode** | sync / quorum-based |
| **Sharding strategy** | nao / hash / range / geographic / directory |
| **CDC adoption** | nao / per-table / sistemico |
| **Vector store** | nao / pgvector (embedded) / dedicated (Pinecone/Weaviate) / sem IA → nao / pgvector ao lado do OLTP / dedicado externo / hybrid search vector + keyword (v1.13.0+) |
| **Hybrid search** | vector only / keyword only / hybrid vector+BM25 |
| **Warehouse adoption** | nao / DWH classico / lakehouse |
| **Lakehouse format** | nao / Delta Lake / Iceberg / Hudi |
| **Medallion layers** | nao aplicado / bronze+silver+gold / fewer |
| **Data Mesh adoption** | nao / domain-oriented / full mesh principles |
| **Multi-tenancy isolation** | tenant-per-DB / tenant-per-schema / tenant-per-row+RLS / hybrid |
| **Privacy enforcement** | ad-hoc / encryption at rest / field-level encryption + tokenization |
| **Right to Erasure** | nao implementado / soft delete + retention / hard delete agendado + cascade |
| **Soft delete vs hard delete** | hard delete / soft + retention / hybrid |
| **Audit tables** | nao / per-critical-entity / sistemico |
| **Encryption** | none / at rest / at rest + in transit + field-level |
| **Migration strategy** | big-bang / blue-green / expand-contract |
| **Online migration tools** | nao / gh-ost / pt-osc |
| **Indexing posture** | defensive (all columns) / based em access patterns / cost-based + EXPLAIN |
| **Backup + DR** | manual snapshots / PITR / cross-region replication + RTO/RPO targets |
| **Data Catalog** | nao / DataHub/OpenMetadata / + Lineage + Contracts |
| **Data Quality** | nao / Great Expectations + dbt tests / + Data Observability (Monte Carlo) |
| **Data Contracts** | nao / opt-in / sistemico |
| **Compute engine (warehouse)** | nao / Trino / Spark / Athena / BigQuery / Snowflake |
| **Categorias de banco** | apenas relacional / + KV/cache / + documento / poliglota completa |
| **Modelo de consistencia por bounded context** | forte global / forte local com eventual entre contextos / eventual com CRDTs / causal |
| **Posicao CQRS** | sem CQRS / por contexto sensivel / sistemico |
| **Estrategia de schema evolution** | sempre aditiva / + janela de convivencia para renames / big-bang em janela de manutencao / Expand-Contract pattern (v1.13.0+) |
| **Lineage** | nao rastreado / em pipelines analiticos / ponta a ponta para auditoria regulatoria |
| **Estrategia de ID** | UUID v4 / UUID v7 ou ULID / sequencial / snowflake / por bounded context com namespacing |
| **Tier de armazenamento** | apenas OLTP / + warehouse / + lake/lakehouse / Hot/Warm/Cold tiers (v1.13.0+) |
| **Politica de retencao** | indefinida / por categoria / por base legal (liga com Lente 28) |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Multi-tenant data strategy (v1.13.0+)** | single-tenant / shared schema + tenant_id / schema-per-tenant / DB-per-tenant |
| **Caching strategy (v1.13.0+)** | sem cache / Cache-Aside / Read-Through / Write-Through / Write-Behind / Refresh-Ahead / nao |
| **Backup + DR strategy (v1.13.0+)** | sem strategy / snapshot apenas / + PITR / + cross-region replication / + geo-replicated active-active |
| **Migration tool (v1.13.0+)** | manual SQL / Flyway / Liquibase / Prisma Migrate / Alembic / ActiveRecord / golang-migrate / online schema change (pt-osc/gh-ost) |
| **ORM framework (v1.13.0+)** | nenhum (raw SQL) / Hibernate/JPA / EF Core / SQLAlchemy / Prisma / Drizzle / GORM / Diesel / TypeORM / MikroORM |
| **ORM pattern (v1.13.0+)** | nenhum / Active Record (Fowler) / Data Mapper (Fowler) / Repository + ORM |
| **Unit of Work + Identity Map (v1.13.0+)** | nao / opt-in / sistemico (Fowler patterns) |
| **Lazy vs Eager Loading (v1.13.0+)** | ad-hoc / Lazy default / Eager seletivo em hot paths / Eager seletivo |
| **Graph DB query language (v1.13.0+)** | N/A / Cypher (Neo4j) / Gremlin (TinkerPop) / SPARQL (RDF) / AQL (ArangoDB) / GSQL (TigerGraph) / DQL (Dgraph) |
| **ANN algorithm (v1.13.0+)** | N/A / Flat (brute force) / HNSW / IVF / LSH / Annoy / ScaNN |
| **Embedding model versioning (v1.13.0+)** | nao / opt-in / sistemico + re-embed strategy |
| **Cache eviction policy (v1.13.0+)** | nenhum / LRU / LFU / FIFO / ARC / TTL / hybrid |
| **Cache stampede mitigation (v1.13.0+)** | nao / stale-while-revalidate / request coalescing / jittered TTL |
| **CDN caching (v1.13.0+)** | nao / static / dynamic + edge functions |
| **CRDT adoption (v1.13.0+)** | nao / opt-in collaborative features / sistemico (local-first/offline-first) |
| **CRDT type usage (v1.13.0+)** | nenhum / G-Counter+OR-Set / + RGA + LWW-Register + MV-Register (Yjs/Automerge libs) |
| **Open Table Format (v1.13.0+)** | nao / Iceberg / Delta / Hudi |
| **Catalog service (v1.13.0+)** | nao / AWS Glue Data Catalog / Unity Catalog (Databricks) / Polaris (Snowflake) / Apache Atlas / Hive Metastore / Glue / Atlas |
| **Compute engine warehouse (v1.13.0+)** | nao / Trino (PrestoDB fork) / Apache Spark / AWS Athena / BigQuery / Snowflake |
| **dbt adoption (v1.13.0+)** | nao / opt-in models / sistemico (dbt Cloud + Semantic Layer MetricFlow) |
| **Lambda vs Kappa (v1.13.0+)** | nao / Lambda (Nathan Marz batch+speed+serving) / Kappa (Jay Kreps stream-only) / hybrid |
| **Differential Privacy (v1.13.0+)** | nao / opt-in / sistemica em analytics (Dwork epsilon-delta privacy) |
| **k-Anonymity / l-Diversity / t-Closeness (v1.13.0+)** | nao / opt-in publishing / sistemico em data release / sistemico |
| **Confidential Computing (v1.13.0+)** | nao / TEE opt-in / SGX/SEV/AWS Nitro Enclaves sistemico / SGX/SEV sistemico |
| **Federated Learning (v1.13.0+)** | nao / opt-in / sistemico (McMahan FedAvg) |
| **Data Quality Dimensions tracked (v1.13.0+)** | nenhum / 4 basicos (Accuracy/Completeness/Consistency/Timeliness) / 6 + 4 ISO 8000 |
| **OpenLineage adoption (v1.13.0+)** | nao / opt-in / sistemica (open standard) |
| **Data Contract Specification (v1.13.0+)** | ad-hoc / ODCS (Open Data Contract Standard) / ODCS Open Data Contract Standard |
| **Resharding strategy (v1.13.0+)** | nao planejada / Online resharding / Vitess / MongoDB resharding |
| **Hot Key Mitigation (v1.13.0+)** | nao / Salting / Read replicas / Caching |
| **Hot/Warm/Cold tiering automation (v1.13.0+)** | nao / manual lifecycle / + lifecycle automation (S3 Intelligent-Tiering / Snowflake auto-clustering) |
| **Cross-tier query strategy (v1.13.0+)** | N/A / per-tier separate queries / Lakehouse Iceberg/Delta cross-tier transparent |
| **Indexing review cadence (v1.13.0+)** | nao / annual / quarterly / per-release (unused index detection via pg_stat_user_indexes OR similar) |
| **ID strategy detailed (v1.13.0+)** | UUID v4 (random) / ULID (Crockford base32) / Snowflake 64-bit / Sequential int |
| **ID style (v1.13.0+)** | Opaque (random no meaning) / Significativo (business meaning embedded) / Composite hybrid (e.g., {tenant}-{type}-{ulid}) |
| **Chunking strategy RAG (v1.13.0+)** | nao / Fixed-size / Recursive (LangChain RecursiveCharacterTextSplitter) / Semantic (LLM-based) / Document-level / Sentence-level / Sliding Window / Hierarchical |
| **Re-embed strategy (v1.13.0+)** | nao planejada / Full re-embed (all docs) / Incremental (new docs only) / Dual-write (both versions during transition) |
| **Embedding model versioning detailed (v1.13.0+)** | nao / opt-in / sistemico (track embedding model version per vector) |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos (combinacoes coerentes)

### Arquetipo A — Single-DB Relational (CRUD-Simples)

**Combinacao:**
- Paradigma: relacional (Postgres ou MySQL)
- Normalizacao: 3NF baseline
- Distributed consistency: single-node
- ACID puro
- Isolation: Read Committed
- Sharding: nao
- CDC: nao
- Vector store: nao
- Warehouse: nao
- Multi-tenancy: tenant-per-row + RLS basica
- Privacy enforcement: encryption at rest
- Right to Erasure: soft delete + retention
- Migration strategy: blue-green
- Indexing posture: based em access patterns
- Backup: PITR

**Quando aplica:**
- CRUD-simples
- MVP
- Time pequeno
- Sem requisitos compliance heavy
- Sem AI features

**Tradeoffs:**
- Simplicity maxima.
- Postgres + JSONB cobre muito.
- Refactor inevitavel quando vector/scale chegar.

---

### Arquetipo B — Mainstream B2B SaaS (Relational + Vector + Warehouse)

**Combinacao:**
- Paradigma: poliglota (Postgres OLTP + pgvector + warehouse)
- Normalizacao: 3NF + denormalizado em read models
- Distributed consistency: eventual entre OLTP e warehouse
- ACID em OLTP, BASE em analytics
- Sharding: nao OR range em high-volume tables
- CDC: per-table critico (Debezium → Kafka → warehouse)
- Vector store: pgvector embedded
- Hybrid search: hybrid vector+BM25
- Warehouse: lakehouse Delta Lake
- Medallion: bronze+silver+gold
- Data Mesh: nao
- Multi-tenancy: tenant-per-row + RLS
- Privacy enforcement: encryption at rest + field-level para PII
- Right to Erasure: hard delete agendado + cascade
- Audit tables: per-critical-entity
- Migration: expand-contract + gh-ost para large tables
- Indexing: based em access patterns + cost-based
- Backup: PITR + cross-region replication
- Data Catalog: DataHub
- Data Quality: Great Expectations + dbt tests
- Data Contracts: opt-in

**Quando aplica:**
- B2B SaaS mainstream
- Time 5-20 devs
- Multi-tenant
- BI + analytics
- AI features (RAG)

**Tradeoffs:**
- Postgres + pgvector cobre OLTP + vector.
- Warehouse + lakehouse cobre BI.
- CDC mantem warehouse fresh.
- Operacao mais complexa que A.

---

### Arquetipo C — Enterprise / Compliance-Heavy

**Combinacao:**
- Paradigma: poliglota
- Normalizacao: data vault para warehouse
- Distributed consistency: strong em OLTP
- ACID puro + Serializable isolation
- Replication: sync + quorum
- Sharding: directory-based
- CDC: sistemico
- Vector store: dedicated (Pinecone OR Weaviate)
- Hybrid search: hybrid
- Warehouse: lakehouse Iceberg
- Medallion: bronze+silver+gold
- Data Mesh: domain-oriented
- Multi-tenancy: tenant-per-DB (compliance isolation)
- Privacy enforcement: encryption at rest + in transit + field-level + tokenization
- Right to Erasure: hard delete agendado + cascade + audit trail
- Audit tables: sistemico
- Encryption: at rest + in transit + field-level + tokenization
- Migration: expand-contract + canary + gh-ost
- Indexing: cost-based + EXPLAIN sistemico
- Backup: PITR + cross-region + RTO/RPO targets
- Data Catalog: DataHub + Atlas
- Data Quality: Great Expectations + dbt + Monte Carlo
- Data Contracts: sistemico

**Quando aplica:**
- Banking / Healthcare / Insurance
- Compliance heavy (GDPR, LGPD, HIPAA, SOC2)
- Multi-team / Multi-domain
- Audit trail mandatory

**Tradeoffs:**
- Compliance + auditability garantidos.
- Operational complexity alta.
- Onboarding longo.

---

### Arquetipo D — Distributed-First (Global SaaS)

**Combinacao:**
- Paradigma: relacional distributed (CockroachDB/Spanner/YugabyteDB)
- Normalizacao: 3NF
- Distributed consistency: linearizable OR strong
- ACID puro
- Replication: sync multi-region
- Sharding: geographic
- CDC: sistemico
- Vector store: dedicated (Pinecone) ou pgvector quando possivel
- Warehouse: BigQuery OR Snowflake
- Medallion: bronze+silver+gold
- Multi-tenancy: tenant-per-row + RLS + geographic affinity
- Privacy enforcement: encryption + tokenization
- Right to Erasure: hard delete + cascade
- Audit: per-critical-entity
- Migration: blue-green + canary
- Backup: cross-region PITR
- Data Catalog: DataHub

**Quando aplica:**
- Global SaaS multi-region
- Strong consistency + multi-region requirement
- Data sovereignty compliance

**Tradeoffs:**
- Multi-region strong consistency.
- Latency tradeoffs.
- Vendor lock-in (Spanner) OR open source (CockroachDB).

---

### Arquetipo E — AI-Native / Vector-Heavy

**Combinacao:**
- Paradigma: poliglota (Postgres + dedicated vector + warehouse)
- Distributed consistency: eventual entre OLTP + vector
- CDC: sistemico (Postgres → embeddings via Kafka)
- Vector store: dedicated (Pinecone/Weaviate/Milvus)
- Hybrid search: hybrid vector+BM25
- Warehouse: lakehouse Delta/Iceberg
- Medallion: bronze+silver+gold
- Multi-tenancy: tenant-per-row + RLS + vector namespaces
- Privacy: encryption + PII redaction antes de embedding
- Indexing: ANN HNSW
- Data Quality: vector quality monitoring

**Quando aplica:**
- AI-native products (RAG, agents, semantic search)
- Vector-heavy
- LLM-driven flows

**Tradeoffs:**
- Vector + relational complementam.
- Re-embed obrigatorio em embedding model upgrade.
- PII redaction antes de embedding mandatory.

---

### Arquetipo F — Data Mesh / Domain-Oriented

**Combinacao:**
- Paradigma: poliglota per domain
- Distributed consistency: eventual cross-domain
- CDC: sistemico (domain → mesh)
- Warehouse: lakehouse domain-owned
- Data Mesh: full principles
- Federated Computational Governance
- Multi-tenancy: tenant-per-domain
- Data Catalog: DataHub federated
- Data Contracts: sistemico (per domain)
- Data Quality: per-domain

**Quando aplica:**
- Large enterprise (>50 teams)
- Domain-oriented teams (Team Topologies)
- Self-serve data platform
- Federated governance

**Tradeoffs:**
- Domain autonomy.
- Federated governance balance.
- Setup cost alto.
- Cultural change required.

---

### Arquetipo G — Event-Sourced Data (CQRS + Event Store)

**Combinacao:**
- Paradigma: event store (EventStoreDB OR Kafka + projections) + relational read models
- Distributed consistency: eventual
- CDC: sistemico (events → projections)
- Vector store: opt-in para semantic search em projections
- Multi-tenancy: tenant-per-event-stream
- Right to Erasure: crypto-shredding (key per tenant)
- Audit: nativo via events
- Replication: per event stream
- Backup: event stream backup

**Quando aplica:**
- Event Sourcing (cross lens-11)
- Audit trail nativo
- Replay capability
- Temporal queries

**Tradeoffs:**
- Audit nativo.
- Replay = re-derive.
- Right to Erasure via crypto-shredding (chave deletada → events ilegiveis).

---

### Arquetipo H — OLAP-Heavy Analytics (Lakehouse + ClickHouse)

**Combinacao:**
- Paradigma: poliglota (Postgres OLTP + ClickHouse OLAP + Lakehouse)
- Distributed consistency: eventual entre OLTP + OLAP
- CDC: sistemico (Postgres → Kafka → ClickHouse/Lakehouse)
- Warehouse: lakehouse Iceberg
- Compute engines: Trino
- Catalog services: Polaris OR Unity Catalog
- Medallion: bronze+silver+gold
- dbt: sistemico para transformations
- Multi-tenancy: tenant-per-row em OLTP, tenant_id column em analytics
- Privacy enforcement: encryption + tokenization
- Data Catalog: DataHub + OpenLineage
- Data Quality: Great Expectations + dbt tests + Monte Carlo
- Data Contracts: sistemico

**Quando aplica:**
- Analytics-heavy products
- Real-time dashboards
- BI + ad-hoc analytics
- High-volume reporting

**Tradeoffs:**
- ClickHouse para low-latency analytics queries.
- Lakehouse para historical data.
- Operational complexity.

---

### Arquetipo I — CRDT-Based Collaborative

**Combinacao:**
- Paradigma: CRDT-aware DB (Riak, Redis CRDTs, ElectricSQL, Replicache)
- Distributed consistency: strong eventual (CRDTs)
- Conflict resolution: CRDTs (G-Counter, OR-Set, LWW-Register)
- Multi-region: active-active
- Backup: per-region snapshot

**Quando aplica:**
- Collaborative apps (Figma-style)
- Offline-first apps
- Local-first software
- Multi-region active-active sem conflict pain

**Tradeoffs:**
- Strong eventual consistency.
- Local-first = great UX.
- CRDT operations devem ser commutative + associative.
- Storage overhead (CRDT metadata).

**Praticas:**
- Yjs / Automerge libraries.
- ElectricSQL / Replicache para sync.
- RGA para text editing.
- OR-Set para collections.

---

### Arquetipo J — Privacy-Heavy / Differential Privacy

**Combinacao:**
- Paradigma: poliglota com privacy layer
- Distributed consistency: strong em OLTP
- Sharding: tenant-per-row + geographic
- Privacy enforcement: encryption + field-level + tokenization + Differential Privacy
- Multi-tenancy: tenant-per-DB (compliance)
- Right to Erasure: hard delete + cascade + audit
- Differential Privacy: sistemica em analytics
- k-Anonymity / l-Diversity em publicacao analytics
- Confidential Computing: opt-in TEE
- Audit: sistemico
- Backup: encrypted + cross-region

**Quando aplica:**
- Healthcare (HIPAA)
- Financial services
- Public datasets release
- Government

**Tradeoffs:**
- Privacy by Design.
- Differential Privacy adds noise to analytics.
- Operational complexity alta.

---

## Anti-padroes cruzados

### Paradigm-Need mismatch

- **NoSQL claimed sem access pattern analysis.** Hot keys / wrong shard.
- **Vector store em <100k vectors.** pgvector enough.
- **Graph DB sem graph queries.** Relational suffices.
- **Time-series DB em CRUD.** Overkill.

### Consistency-Architecture mismatch

- **Strong consistency em distributed system claimed sem quorum.** Impossivel.
- **CAP claim sem PACELC.** Incomplete analysis.
- **Eventual consistency em domain que requires strong.** Bugs.

### Sharding-Access mismatch

- **Sharding sem access pattern analysis.** Hot shards.
- **Hash sharding em range queries.** Scatter-gather.

### CDC-Integration mismatch

- **Trigger-based CDC moderno.** Legacy.
- **CDC sem schema registry.** Breaking changes silent.
- **Polling-based CDC em high-volume.** Latency alta.

### Vector mismatch

- **Vector store sem hybrid search.** Recall pobre.
- **Embedding model sem versioning.** Re-embed forced.
- **PII em embeddings sem redaction.** GDPR violation.

### Multi-tenancy mismatch

- **Tenant-per-Row sem RLS.** Data leak risk.
- **Tenant-per-DB em SaaS 10k tenants.** Operational explosion.
- **Tenant isolation parcial.** Compliance gap.

### Privacy mismatch

- **Right to Erasure ausente em SaaS UE/BR.** GDPR/LGPD violation.
- **PII em plaintext.** Compliance violation.
- **Backups com PII sem encryption.** Compliance violation.
- **Soft delete sem retention enforcement.** Indefinite retention.

### Migration mismatch

- **Big-bang em production.** Downtime + risk.
- **Migration irreversible sem backup.** Disaster risk.
- **Online tools nao usados em large tables.** Lock + timeout.

### Backup mismatch

- **Backup sem restore drill.** False sense of security.
- **PITR off em production.** Data loss inevitavel.

### Governance mismatch

- **Data lineage ausente.** Debug impossivel.
- **Schema sem contracts.** Consumers quebram.
- **Data quality ausente.** Bad data downstream.

---

## Heuristicas de calibracao

### Paradigm

- **Postgres + JSONB + pgvector cobre 80% de casos.**
- **NoSQL apenas com access pattern claro.**
- **Vector dedicated em >1M vectors.**

### Consistency

- **PACELC > CAP.**
- **Eventual consistency com boundaries documented.**

### Sharding

- **Sharding apenas com access pattern analysis.**
- **Geographic em global SaaS.**

### CDC

- **WAL-based > trigger-based.**
- **Debezium standard.**

### Vector

- **Hybrid search sempre.**
- **PII redaction antes de embedding.**

### Multi-tenancy

- **Row + RLS mainstream.**
- **Schema for stronger isolation.**
- **DB for enterprise compliance.**

### Privacy

- **Right to Erasure mandatorio em UE/BR.**
- **Encryption at rest sistemica.**
- **Field-level encryption para PII.**

### Migration

- **Expand-Contract para zero-downtime.**
- **gh-ost para large tables.**

### Backup

- **PITR obrigatorio.**
- **Restore drill regular.**
- **Cross-region replication para DR.**

### Governance

- **Data catalog populated.**
- **Data lineage tracked.**
- **Data contracts em integration boundaries.**
- **Great Expectations + dbt tests.**

---

## Regras de combinacao invalida (R1-R12)

### R1 — Right to Erasure ausente + UE/BR market
- **Padrao:** `markets_includes_eu_or_br == true AND right_to_erasure == "nao"`
- **Acao:** PAUSAR. GDPR/LGPD violation.

### R2 — PII em plaintext
- **Padrao:** `pii_present == true AND encryption_field_level == false`
- **Acao:** PAUSAR. Compliance violation.

### R3 — Strong consistency em distributed sem quorum
- **Padrao:** `consistency == "strong" AND distributed == true AND quorum_config == false`
- **Acao:** PAUSAR. Impossivel.

### R4 — Tenant-per-Row sem RLS
- **Padrao:** `multi_tenancy == "tenant_per_row" AND rls == false`
- **Acao:** PAUSAR. Data leak risk.

### R5 — Big-bang migration em production
- **Padrao:** `migration_strategy == "big_bang" AND environment == "production"`
- **Acao:** PAUSAR. Risk alto.

### R6 — Backup sem restore drill
- **Padrao:** `backup_strategy != "none" AND restore_drill == false`
- **Acao:** AVISAR. False sense of security.

### R7 — Vector store sem hybrid search
- **Padrao:** `vector_store == true AND hybrid_search == false`
- **Acao:** AVISAR. Recall pobre.

### R8 — PII em embeddings sem redaction
- **Padrao:** `pii_in_embeddings == true AND pii_redaction == false`
- **Acao:** PAUSAR. GDPR violation.

### R9 — Schema sem contracts em integration boundary
- **Padrao:** `integration_boundary == true AND data_contracts == false`
- **Acao:** AVISAR. Consumers quebram.

### R10 — Trigger-based CDC moderno
- **Padrao:** `cdc_impl == "trigger" AND modern_stack == true`
- **Acao:** AVISAR. Legacy. Use WAL.

### R11 — PITR off em production
- **Padrao:** `environment == "production" AND pitr == false`
- **Acao:** PAUSAR. Data loss inevitavel.

### R12 — Sharding sem access pattern analysis
- **Padrao:** `sharding == true AND access_pattern_analysis == false`
- **Acao:** AVISAR. Hot shards.

### R13 — Lakehouse claimed sem Open Table Format
- **Padrao:** `lakehouse == "claimed" AND open_table_format == "nao"`
- **Acao:** PAUSAR. Sem Iceberg/Delta/Hudi, e data lake, nao lakehouse.

### R14 — ANN sem indexing strategy explicita
- **Padrao:** `vector_store == true AND ann_algorithm == "flat" AND vector_count > 100k`
- **Acao:** PAUSAR. Flat scan = latency inaceitavel.

### R15 — Embedding model upgrade sem re-embed plan
- **Padrao:** `embedding_model_upgrade_planned == true AND reembed_strategy == "nao"`
- **Acao:** PAUSAR. Old vectors incompativeis com new model.

### R16 — Cache stampede sem mitigation
- **Padrao:** `cache_used == true AND stampede_mitigation == "nao"`
- **Acao:** AVISAR. Thundering herd em cache miss.

### R17 — CRDT claimed sem operations commutative
- **Padrao:** `crdt_claim == true AND operations_commutative == false`
- **Acao:** PAUSAR. CRDT requires commutative + associative.

### R18 — Differential Privacy claimed sem epsilon configured
- **Padrao:** `differential_privacy_claim == true AND epsilon_budget == "ad_hoc"`
- **Acao:** AVISAR. Epsilon budget mandatory.

### R19 — Data Contracts ausentes em integration boundary
- **Padrao:** `integration_boundary == true AND data_contracts == "nao"`
- **Acao:** AVISAR. Consumers quebram.

### R20 — Migration testing ausente
- **Padrao:** `migration_planned == true AND staging_test == false`
- **Acao:** PAUSAR. Production risk alto.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-03-data/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 3)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-03/`
- **Agente da lente:** `agents/modeling/wave-3/lens-03-data.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial. |
| 1.1.0 | 2026-05-28 | Re-materializacao com riqueza completa (axis-cross 22kB+). 7 arquetipos (A=Single-DB Relational CRUD, B=Mainstream B2B SaaS Relational+Vector+Warehouse, C=Enterprise Compliance-Heavy, D=Distributed-First Global SaaS, E=AI-Native Vector-Heavy, F=Data Mesh Domain-Oriented, G=Event-Sourced Data CQRS+ES). 24 anti-padroes cruzados em 10 categorias. 10 categorias heuristicas. 12 regras invalidas R1-R12. |
