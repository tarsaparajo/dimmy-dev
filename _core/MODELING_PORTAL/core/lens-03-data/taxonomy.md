---
type: lens_portal_taxonomy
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

# Portal Taxonomico — Lente 03: Modelagem de Dados

**Tipo:** Documento canonico de lente.
**Consumidor primario:** agente `lens-03-data`.
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-03-data/axis-cross.md`.

---

## Filosofia

Esta lente modela **persistencia, schemas, indexes, queries, consistency, partitioning, sharding, CDC, vector stores, lineage, data warehouse vs lakehouse, data mesh, governance, retention, archival, GDPR/LGPD compliance, multi-tenancy data isolation, migrations**.

**Distincao fundamental:** lens-03 modela **dados persistidos + access patterns + governance**, distinto de lens-01 (conceptual model), lens-26 (analytics product data), lens-28 (privacy engineering).

**Posicao:** Onda 3 (Substrate de armazenamento). **Predecessoras:** Lente 1 (Domain — entities + aggregates), Lente 11 (Events — event store), Lente 28 (Privacy — DPIA + data classification). **Sucessoras:** Lente 12 (Integration — APIs), Lente 17 (Observability — metrics storage), Lente 26 (Analytics — product data). **Fase 2 pos-Stack:** Sim (DB concreto + storage tech escolhidos pos-Stack).

---

## Metodos e frameworks aplicaveis

### Conceitos canonicos (framework) — expansao H+V

#### Camadas Quentes / Mornas / Frias (Hot / Warm / Cold tiers)

- **Hot Tier (OLTP).** Latency <10ms, IOPS alto, custo alto. Tech: Postgres, MySQL, MongoDB, DynamoDB.
- **Warm Tier (Analytical).** Latency 100ms-10s, scan throughput alto, custo medio. Tech: Snowflake, BigQuery, Redshift, ClickHouse, Druid.
- **Cold Tier (Archive).** Latency segundos-minutos, throughput batch, custo baixissimo. Tech: S3 Glacier, GCS Archive, Azure Cool/Archive, Parquet on S3.
- **Lifecycle Automation.** Auto-move data entre tiers conforme age + access patterns (S3 Intelligent-Tiering, Snowflake auto-clustering).
- **Cost Economics per tier.** Hot $$$$ / Warm $$ / Cold $.
- **Access Patterns per tier.** Hot = transactional + real-time / Warm = batch analytics + dashboards / Cold = compliance + historical research.
- **Cross-tier query strategies.** Lakehouse com Iceberg/Delta permite query cross-tier transparentemente.

#### Indice vs Custo vs Latencia

- **Trade-off explicito.** Cada indice = +read speed mas:
  - **+Write penalty.** Index update on every insert/update/delete. Typical 5-20% per index.
  - **+Storage cost.** Index can be 30-100% size of indexed columns.
  - **+Backup cost.** Larger DB = larger backups.
  - **+Maintenance cost.** Rebuilds + statistics updates.
- **Quantitative analysis canonica.**
  - DB com 10 indexes em 1TB table = ~1.5TB total storage, 5-10x write slowdown vs no-index, 50% backup overhead.
  - Recomendacao: only indexes baseados em access patterns reais. Use EXPLAIN ANALYZE.
- **Index review cadence.** Quarterly review unused indexes via pg_stat_user_indexes (Postgres) OR similar.

#### Chaves / IDs / Identificadores deep

- **UUID v4 (random).** 128-bit random. No ordering. Standard universal mas indexing penalty (random insertion order).
- **UUID v7 (timestamp + random).** 128-bit, first 48 bits = ms timestamp. Sortable. Recommended modern.
- **ULID.** 128-bit, Crockford base32. Sortable + URL-safe. Alt to UUID v7.
- **Snowflake (Twitter).** 64-bit, distributed-friendly (machine id + timestamp + sequence). Compact.
- **Sequential Int.** Compact + sortable. Bad for distribution (centralized issuer) + privacy leak (count visible).
- **IDs Opacos vs Significativos.**
  - **Opaque** (random UUID/ULID): no business meaning. Pros: privacy, no leak. Cons: hard debugging, no human readability.
  - **Significativos** (e.g., ORD-2026-001234): business meaning embedded. Pros: human-readable, debugging-friendly. Cons: leak business state, harder to scale.
  - **Composite** (e.g., {tenant}-{type}-{ulid}): hybrid. Tenant namespace + type + sortable random.
- **Idempotency Keys.** Cross lens-04. Cliente-provided UUID per operation.
- **Implicacoes:**
  - **Privacidade.** Sequential IDs leak count. Opaque IDs preserve privacy.
  - **Ordenacao.** UUID v4 no; UUID v7 / ULID / Snowflake yes.
  - **Debugging.** Significativos > Opacos.
  - **Integracao externa.** Stable IDs mandatory. URL-safe preferred.

#### Vector Stores deep + RAG canonical pattern

- **Strategy de embedding.** Single model vs multi-model OR ensemble.
- **Dimensao.** 384 (small/fast — bge-small, e5-small) / 768 (medium — bge-base) / 1536 (large — OpenAI ada-002) / 3072 (XL — OpenAI text-embedding-3-large).
- **Metrica de similaridade.** Cosine (most common) / Euclidean / Dot Product. Different models prefer different metrics.
- **Index type.** HNSW (recommended) / IVF / Flat (small datasets).
- **Chunking strategies (RAG critical):**
  - **Fixed-size.** N tokens (e.g., 512). Simple. Loses semantic boundaries.
  - **Recursive.** Try semantic boundaries (paragraphs → sentences → words). LangChain RecursiveCharacterTextSplitter.
  - **Semantic.** LLM-based boundary detection. Best quality, expensive.
  - **Document-level.** Whole document chunks. For short docs.
  - **Sentence-level.** Per sentence. Granular but loses context.
  - **Sliding Window.** Overlapping chunks. Mais retrieval recall.
  - **Hierarchical Chunking.** Parent-child relationships (parent doc + child chunks).
- **Reindexacao / Re-embedding.**
  - **Trigger.** Embedding model upgrade.
  - **Strategy 1: Full re-embed.** Re-embed all docs. Cost = N docs × cost-per-embed.
  - **Strategy 2: Incremental.** Re-embed new docs only, query both old + new versions.
  - **Strategy 3: Dual-write.** Write both versions during transition.
  - **Cost calculation.** OpenAI ada-002: $0.0001/1k tokens. 1M docs × 1k tokens = $100. Larger models 10x more.
- **Versionamento de embeddings.** Track embedding model version per vector. Required para re-embed strategy.
- **Custo de ingestao vs consulta.** Ingest = one-time per doc (embed). Query = per request (embed query + ANN search). Optimization: cache query embeddings.

#### Dual-writes (anti-pattern explicito)

- **Anti-pattern.** Aplicacao escreve em DB + emite event para broker em sequencia.
- **Failure mode.** Crash entre DB commit e broker publish = state changed mas event lost. Bugs reais: billing changes nao chegam a downstream, audit gaps, integration failures.
- **Solucao canonical.** Transactional Outbox pattern. Cross lens-11.

### Modeling foundations

- **Relational Model (Codd, 1970).** Foundational paper.
- **Normal Forms (Codd).** 1NF / 2NF / 3NF / BCNF / 4NF / 5NF / 6NF.
- **Denormalization Patterns.** Read optimization.
- **Entity-Relationship Modeling (Chen, 1976).** ER diagrams canonicos.
- **Crow's Foot Notation.** ER notation moderno.
- **Dimensional Modeling (Kimball).** Star schema + Snowflake schema.
- **Data Vault Modeling (Linstedt).** Enterprise data warehouse pattern.
- **Anchor Modeling.** Variant of 6NF.

### ORM frameworks per language

- **Hibernate (Java).** JPA implementation, fundacional.
- **JPA — Jakarta Persistence API.** Java standard.
- **Entity Framework Core (.NET).**
- **SQLAlchemy (Python).** SQL toolkit + ORM.
- **ActiveRecord (Ruby on Rails).**
- **Sequel (Ruby).** Lightweight alternative.
- **GORM (Go).**
- **Diesel (Rust).** Type-safe ORM.
- **Prisma (TypeScript/JS).** Type-safe modern.
- **TypeORM (TypeScript).** TypeScript classic.
- **Drizzle ORM (TypeScript).** Lightweight.
- **MikroORM (TypeScript).** Data Mapper pattern.

### ORM patterns + tradeoffs

- **Active Record (Fowler).** Object = row + behavior. Simplicity. Coupling alto a DB.
- **Data Mapper (Fowler).** Separation entity vs persistence. Flexibility. Setup cost.
- **Repository Pattern + ORM.** Repository abstrai ORM, expose collection-like interface.
- **Unit of Work pattern (Fowler).** Track changes during business transaction, commit atomically.
- **Identity Map (Fowler).** One object instance per identifier within session.
- **Lazy Loading vs Eager Loading.** Tradeoffs em N+1 prevention.
- **Hydration / Dehydration.**
- **ORM Object-Relational Impedance Mismatch.** Fundamental tradeoff.

### NoSQL paradigms

- **Document Store.** MongoDB, CouchDB, RavenDB, FaunaDB.
- **Key-Value Store.** Redis, DynamoDB (KV mode), Memcached, Aerospike.
- **Wide-Column Store.** Cassandra, ScyllaDB, HBase, BigTable.
- **Graph Database.** Neo4j (Cypher), ArangoDB (AQL), JanusGraph, TigerGraph (GSQL), Amazon Neptune (Gremlin/SPARQL), Memgraph, Dgraph (DQL).
- **Time-Series DB.** InfluxDB, TimescaleDB, QuestDB, Prometheus, VictoriaMetrics, M3DB.
- **Search Engine.** Elasticsearch, OpenSearch, Solr, Meilisearch, Typesense, Algolia (managed), MeiliSearch.
- **Vector Store.** Pinecone, Weaviate, Milvus, Qdrant, ChromaDB, pgvector, lancedb, Vespa, FAISS (library), Annoy (library).
- **OLAP / Columnar.** ClickHouse, DuckDB, Apache Druid, Apache Pinot, StarRocks, Doris.
- **Multi-model.** ArangoDB, OrientDB, Cosmos DB.
- **Embedded.** SQLite, DuckDB, LevelDB, RocksDB.

### Graph DB query languages

- **Cypher (Neo4j).** Declarative graph query.
- **Gremlin (Apache TinkerPop).** Imperative graph traversal.
- **SPARQL.** RDF triple store query language.
- **GraphQL como API layer sobre graph DBs.**
- **AQL (ArangoDB).**
- **GSQL (TigerGraph).**
- **DQL (Dgraph).**

### Search engine specifics

- **Inverted Index.** Foundational data structure.
- **TF-IDF + BM25.** Ranking algorithms.
- **Vector + BM25 Hybrid (RRF — Reciprocal Rank Fusion).**
- **Lucene-based** (Elasticsearch, OpenSearch, Solr).
- **Tantivy (Rust).** Lucene alternative.
- **Mappings + Analyzers.** Tokenization + filters.

### ANN algorithms (Vector store deep)

- **HNSW (Hierarchical Navigable Small World).** State-of-the-art.
- **IVF (Inverted File Index).** Partition-based.
- **LSH (Locality-Sensitive Hashing).** Hash-based.
- **Annoy (Spotify).** Tree-based.
- **ScaNN (Google).** State-of-the-art alternativa.
- **NSW.** Predecessor de HNSW.
- **Flat (brute force).** Exact, slow.

### Vector store specifics

- **Pinecone.** Managed, serverless.
- **Weaviate.** Open source + managed.
- **Milvus.** Open source.
- **Qdrant.** Open source, Rust.
- **ChromaDB.** Open source, simple.
- **pgvector.** Postgres extension.
- **lancedb.** Embedded vector DB.
- **Vespa (Yahoo).** Hybrid search engine.
- **FAISS (Facebook).** Library.
- **Annoy (Spotify).** Library.

### NewSQL distributed SQL deep

- **CockroachDB.** Serializable isolation default. Range-based sharding.
- **YugabyteDB.** YSQL (Postgres-compatible) + YCQL (Cassandra-compatible).
- **Google Spanner.** TrueTime API. Externally consistent transactions.
- **TiDB.** HTAP (OLTP + OLAP). TiKV storage + TiFlash columnar.
- **AlloyDB (Google).** PostgreSQL-compatible distributed.
- **Aurora DSQL (AWS).** Distributed SQL.

### OLAP + Columnar deep

- **ClickHouse.** Columnar, real-time analytics.
- **DuckDB.** Embedded columnar.
- **Apache Druid.** Real-time analytics.
- **Apache Pinot.** Real-time OLAP.
- **Apache Cassandra (wide-column).** OLTP scale.
- **StarRocks / Doris.** MPP analytics.

### Modern relational

- **PostgreSQL.** Multi-paradigm (relational + JSONB + pgvector + extensions).
- **MySQL / MariaDB.**
- **SQL Server.**
- **Oracle Database.**
- **SQLite.**
- **CockroachDB.** Distributed SQL.
- **YugabyteDB.** Distributed SQL.
- **Google Spanner.** Distributed SQL.
- **TiDB.** Distributed HTAP.

### Distributed consistency

- **CAP Theorem (Brewer, 2000).** Consistency / Availability / Partition Tolerance — pick 2.
- **PACELC Theorem (Abadi).** Extension considering latency in normal operation.
- **BASE (Basically Available, Soft state, Eventual consistency).** NoSQL pattern.
- **ACID Properties.** Atomicity / Consistency / Isolation / Durability.
- **Isolation Levels.** Read Uncommitted / Read Committed / Repeatable Read / Serializable.
- **Snapshot Isolation.** MVCC-based.
- **Linearizability.** Strong consistency.
- **Sequential Consistency.**
- **Eventual Consistency.**
- **Causal Consistency.**
- **Strong Eventual Consistency (CRDTs).**

### Replication + sharding

- **Master-Replica Replication** (Primary-Secondary).
- **Master-Master Replication** (Multi-Primary).
- **Leaderless Replication (Dynamo style — Amazon).**
- **Synchronous vs Asynchronous Replication.**
- **Sharding Strategies.** Hash / Range / Geographic / Directory-based.
- **Consistent Hashing (Karger et al, 1997).** Reduce shard rebalancing on add/remove.
- **Replication Factor.**
- **Quorum (W + R > N).**
- **Hot Key Mitigation.** Salting, Read replicas, Caching.
- **Resharding Strategies.** Online resharding, Vitess, MongoDB Atlas resharding.
- **Sharding Key Selection Criteria.** Cardinality, distribution, query patterns.

### CRDTs deep (Conflict-Free Replicated Data Types)

- **State-Based CRDTs** (CvRDTs).
- **Operation-Based CRDTs** (CmRDTs).
- **G-Counter (Grow-only counter).**
- **PN-Counter (Increment + Decrement).**
- **G-Set (Grow-only set).**
- **2P-Set (Two-phase set).**
- **OR-Set (Observed-Remove Set).**
- **LWW-Element-Set (Last-Write-Wins).**
- **LWW-Register.**
- **MV-Register (Multi-Value).**
- **RGA (Replicated Growable Array).**
- **Causal Trees.**
- **Yjs / Automerge libraries.**

### Caching strategies

- **Cache-Aside (Lazy Loading).** Application caches on miss.
- **Read-Through.** Cache fetches on miss.
- **Write-Through.** Cache writes synchronously.
- **Write-Behind / Write-Back.** Cache writes asynchronously.
- **Refresh-Ahead.** Proactive refresh before TTL.
- **Eviction Policies.** LRU, LFU, FIFO, ARC, Random, TTL.
- **Cache Invalidation Patterns.** TTL, Versioning, Pub/Sub invalidation, CDC-driven.
- **Cache Stampede Mitigation.** Stale-while-revalidate, request coalescing, jittered TTL.
- **CDN Caching.** Edge caching, Cloudflare, Fastly, Akamai.

### CDC + streaming

- **Change Data Capture (CDC).** Debezium, Maxwell, AWS DMS, GCP Datastream.
- **WAL-based CDC.** Postgres logical replication.
- **Trigger-based CDC.** Legacy approach.
- **Log-based CDC (modern).**
- **Outbox Pattern via CDC.** Cross-reference lens-11.

### Data warehouse + lakehouse

- **Data Warehouse.** Snowflake, BigQuery, Redshift, Synapse, Firebolt.
- **Data Lake.** S3 / GCS / Azure Blob + Parquet / ORC / Avro / JSON.
- **Lakehouse (Databricks).** Delta Lake / Apache Iceberg / Apache Hudi.
- **Medallion Architecture (Databricks).** Bronze (raw) / Silver (cleaned) / Gold (business-ready) layers.
- **Star Schema (Kimball).**
- **Snowflake Schema.**
- **Data Vault 2.0 (Linstedt).**
- **One Big Table (OBT) pattern.**
- **Wide Table Pattern.**
- **Open Table Formats.** Delta / Iceberg / Hudi.

### Open Table Formats comparison

- **Apache Iceberg.** ACID transactions, time travel, schema evolution, partition evolution. Originada na Netflix.
- **Delta Lake.** Databricks-driven. ACID + time travel. Open-sourced.
- **Apache Hudi.** Optimized for incremental updates. Originada na Uber.
- **Comparison criteria:** ACID guarantees, time travel, schema evolution, partition evolution, vendor neutrality, ecosystem maturity.

### Catalog services

- **AWS Glue Data Catalog.**
- **Unity Catalog (Databricks).**
- **Polaris (Snowflake — Iceberg-native).**
- **Hive Metastore.** Legacy.
- **Apache Atlas.**

### Compute engines

- **Trino (PrestoDB fork).** Distributed SQL.
- **Presto (original).**
- **Apache Spark.** Batch + streaming.
- **AWS Athena.** Managed Trino.
- **BigQuery.** Google managed.
- **Snowflake.** Managed.
- **Apache Drill.**

### Stream + Lambda + Kappa architectures

- **Lambda Architecture (Nathan Marz).** Batch layer + Speed layer + Serving layer.
- **Kappa Architecture (Jay Kreps, LinkedIn).** Stream-only — replay batch via stream.
- **Real-time Data Warehousing.**
- **Streaming SQL** (ksqlDB, Materialize, Flink SQL, RisingWave).

### dbt ecosystem

- **dbt Core.** Open source data transformation.
- **dbt Cloud.** Managed.
- **dbt Models.** SQL files defining transformations.
- **dbt Tests.** Schema tests + data tests.
- **dbt Docs.** Auto-generated documentation.
- **dbt Macros.** Reusable SQL.
- **dbt Semantic Layer (MetricFlow).** Metric definitions.
- **dbt Snapshots.** Slowly Changing Dimensions (SCD).
- **dbt Seeds.** CSV data loaders.

### Data mesh + decentralization

- **Data Mesh (Zhamak Dehghani, 2019).** Domain-oriented decentralized data ownership.
- **Data as a Product.** Mesh principle.
- **Self-Serve Data Platform.** Mesh principle.
- **Federated Computational Governance.** Mesh principle.
- **Domain-Oriented Decentralized Data Ownership.** Mesh principle.

### Vector + embeddings (AI-native)

- **Vector Embedding.** Dense numeric representation.
- **Cosine Similarity / Euclidean Distance / Dot Product.**
- **Approximate Nearest Neighbor (ANN).** HNSW, IVF, LSH, Annoy.
- **Hybrid Search.** Vector + keyword (BM25).
- **Vector Store.** Pinecone, Weaviate, Milvus, Qdrant, ChromaDB, pgvector.
- **RAG (Retrieval-Augmented Generation).** Cross-reference lens-21.
- **Embedding Models.** OpenAI ada-002, Cohere, BGE, e5, sentence-transformers.

### Indexes + access patterns

- **B-Tree Index.**
- **Hash Index.**
- **GIN / GIST / BRIN (Postgres).**
- **Bitmap Index.**
- **Covering Index.**
- **Partial Index.**
- **Composite Index.**
- **Full-Text Index.**
- **Spatial Index (R-Tree, Quadtree).**

### Query optimization

- **Query Planner / Optimizer.**
- **Cost-Based Optimization.**
- **EXPLAIN / EXPLAIN ANALYZE.**
- **Indexing Strategies.**
- **Materialized Views.**
- **Query Caching.**
- **N+1 Query Problem.**
- **Bulk Operations / Batch Inserts.**

### Data lineage + governance

- **Data Catalog.** DataHub, OpenMetadata, Apache Atlas, Amundsen, Marquez, Collibra, Alation.
- **Data Lineage.** Upstream / downstream tracking.
- **OpenLineage Specification.** Open standard for lineage.
- **Provenance Tracking.**
- **Data Quality.** Great Expectations, dbt tests, Soda Core, Soda Cloud, Monte Carlo, Bigeye.
- **Data Observability.** Monte Carlo, Bigeye, Anomalo, Acceldata, Lightup.
- **Data Contracts.** Schema as contract. Producer-Consumer agreement.
- **Data Contract Specifications.** ODCS (Open Data Contract Standard).
- **Anomaly Detection.** Statistical methods + ML-based.
- **Spline (Apache).** Spark lineage tracker.

### Data quality dimensions (6 + 4 ISO 8000)

- **Accuracy.** Correct vs reality.
- **Completeness.** All required values present.
- **Consistency.** Same value across sources.
- **Timeliness.** Available when needed.
- **Validity.** Conforms to schema.
- **Uniqueness.** No unwanted duplicates.
- **Integrity** (ISO 8000).
- **Conformity** (ISO 8000).
- **Reasonableness** (ISO 8000).
- **Identifiability** (ISO 8000).

### Migrations

- **Schema Migrations.** Flyway, Liquibase, Atlas, Prisma Migrate, Alembic, Active Record Migrations.
- **Blue-Green Migration.**
- **Expand-Contract Pattern.**
- **Backfill Strategies.**
- **Online Schema Migration.** gh-ost, pt-osc.

### Multi-tenancy

- **Tenant-per-Database.**
- **Tenant-per-Schema.**
- **Tenant-per-Row (with tenant_id).**
- **Hybrid Models.**
- **Row-Level Security (RLS).** Postgres.

### Privacy + governance (cross lens-28)

- **GDPR/LGPD Right to Erasure.**
- **Pseudonymization vs Anonymization.**
- **Data Classification** (Public / Internal / Confidential / Restricted / Secret).
- **Retention Policies.**
- **Soft Delete vs Hard Delete.**
- **Audit Tables.**
- **Encryption at Rest.**
- **Field-Level Encryption.**
- **Application-Level Encryption.**
- **Tokenization.**
- **Differential Privacy.** Add noise para anonymization preserving statistical properties.
- **k-Anonymity.** Each record indistinguishable from k-1 others.
- **l-Diversity.** Extension of k-anonymity.
- **t-Closeness.** Extension of l-diversity.
- **Homomorphic Encryption.** Compute on encrypted data.
- **Secure Multi-Party Computation (SMPC).** Distributed computation preserving privacy.
- **Confidential Computing.** Intel SGX, AMD SEV — hardware-isolated execution.
- **Trusted Execution Environments (TEE).**
- **Privacy-Preserving Analytics.**
- **Federated Learning.**
- **Zero-Knowledge Proofs (ZKP).**

### Backup + DR

- **Point-in-Time Recovery (PITR).**
- **Continuous Backup.**
- **Snapshots.**
- **Cross-Region Replication.**
- **RTO / RPO Targets.**

---

## Vocabulario canonico (ubiquitous language da lente)

### Schema

- **Schema / Table / Column / Row.**
- **Primary Key / Foreign Key / Unique Constraint / Check Constraint.**
- **Normal Form (1NF-6NF).**
- **Denormalization.**
- **Index (B-Tree, Hash, GIN, GIST, BRIN, Bitmap, Spatial).**
- **Materialized View.**
- **View.**

### Distributed

- **CAP / PACELC.**
- **ACID / BASE.**
- **Isolation Level.**
- **Eventual / Causal / Strong / Linearizable Consistency.**
- **Replication Factor / Quorum.**
- **Sharding (Hash / Range / Geographic).**

### NoSQL

- **Document Store / Key-Value / Wide-Column / Graph / Time-Series / Search / Vector Store / OLAP/Columnar / Multi-model / Embedded.**

### ORM patterns

- **Active Record / Data Mapper.**
- **Repository Pattern + ORM.**
- **Unit of Work.**
- **Identity Map.**
- **Lazy Loading / Eager Loading.**
- **Hydration / Dehydration.**

### Graph DB query languages

- **Cypher / Gremlin / SPARQL / AQL / GSQL / DQL.**

### ANN algorithms

- **HNSW / IVF / LSH / Annoy / ScaNN / NSW / Flat.**

### CRDTs

- **State-Based vs Operation-Based CRDTs.**
- **G-Counter / PN-Counter / G-Set / 2P-Set / OR-Set / LWW-Element-Set / LWW-Register / MV-Register / RGA.**
- **Causal Trees.**
- **Yjs / Automerge.**

### Caching

- **Cache-Aside / Read-Through / Write-Through / Write-Behind / Refresh-Ahead.**
- **Eviction Policies** (LRU / LFU / FIFO / ARC / TTL).
- **Cache Stampede / Stale-while-revalidate.**
- **CDN Caching.**

### Open Table Formats

- **Iceberg / Delta / Hudi.**

### Catalog services

- **Glue / Unity Catalog / Polaris / Hive Metastore / Atlas.**

### Compute engines

- **Trino / Presto / Spark / Athena / BigQuery / Snowflake / Drill.**

### Architectures

- **Lambda Architecture / Kappa Architecture / Real-time Data Warehousing.**

### Privacy advanced

- **Differential Privacy / k-Anonymity / l-Diversity / t-Closeness.**
- **Homomorphic Encryption / SMPC / TEE / Confidential Computing / ZKP / Federated Learning.**

### Data quality dimensions

- **Accuracy / Completeness / Consistency / Timeliness / Validity / Uniqueness / Integrity / Conformity / Reasonableness / Identifiability.**

### Data warehouse

- **Star Schema / Snowflake Schema / Data Vault.**
- **Fact Table / Dimension Table.**
- **OLAP vs OLTP.**
- **Bronze / Silver / Gold (medallion).**
- **Data Lake / Lakehouse.**
- **Delta / Iceberg / Hudi.**

### Modern

- **Data Mesh / Data as a Product.**
- **Data Catalog / Data Lineage / Data Contracts.**
- **CDC / Outbox.**
- **Vector Embedding / ANN / Hybrid Search.**
- **RAG.**

### Multi-tenancy

- **Tenant-per-Database / Schema / Row.**
- **Row-Level Security (RLS).**

### Privacy

- **Right to Erasure / Data Classification / Retention / Pseudonymization.**
- **Soft Delete vs Hard Delete.**
- **Encryption at Rest / Field-Level Encryption / Tokenization.**

### Backup

- **PITR / Snapshot / Replication / RTO / RPO.**

---

## Praticas recomendadas

### Schema design

- **Normalize until performance demands denormalization.**
- **Foreign keys com cascade behavior explicito.**
- **Constraints em DB (check, unique, NOT NULL) alem de app layer.**
- **Naming convention consistent (snake_case ou camelCase, never mixed).**

### Indexing

- **Index based em access patterns reais, nao defensivo.**
- **Composite index com columns ordered por selectivity.**
- **Partial index para queries comuns com WHERE.**
- **Covering index para queries hot.**
- **EXPLAIN ANALYZE antes de criar index.**

### Distributed

- **PACELC explicito em decisao de DB.**
- **Eventual consistency boundaries documented.**
- **Quorum config explicito.**
- **Sharding strategy alinhada com access patterns.**

### CDC + outbox

- **WAL-based CDC para minimal app intrusion.**
- **Debezium standard em Kafka.**
- **Outbox via CDC > polling.**

### Data warehouse

- **Star schema para BI.**
- **Medallion architecture (bronze/silver/gold) em lakehouse.**
- **Delta Lake ou Iceberg para open table format.**
- **dbt para transformations.**
- **Data contracts entre producers + consumers.**

### Vector stores

- **HNSW para ANN baseline.**
- **Hybrid search (vector + BM25) para recall.**
- **pgvector quando OLTP + vector simples.**
- **Pinecone/Weaviate quando vector-heavy.**

### Migrations

- **Expand-Contract pattern para zero-downtime.**
- **Backfill em batches.**
- **Online schema migration tools (gh-ost) para large tables.**
- **Migrations versionadas + tested.**

### Multi-tenancy

- **Tenant-per-Row + RLS para SaaS B2B mainstream.**
- **Tenant-per-Schema quando isolacao mais forte requerida.**
- **Tenant-per-DB em enterprise compliance.**

### Privacy

- **Right to Erasure implementado (cross lens-28).**
- **Soft delete com retention + hard delete agendado.**
- **Pseudonymization for analytics.**
- **Encryption at rest sistemica.**
- **Field-level encryption para PII sensitive.**
- **Audit tables para data access tracking.**

### Backup + DR

- **PITR enabled.**
- **Cross-region replication para DR.**
- **RTO/RPO targets documentados.**
- **Restore drill regular.**

### Governance

- **Data catalog (DataHub, OpenMetadata) populated.**
- **Data lineage tracked.**
- **OpenLineage adoption para standardizacao.**
- **Data contracts entre producers + consumers.**
- **ODCS (Open Data Contract Standard) preferida.**
- **Data quality (Great Expectations, dbt tests).**
- **Data observability (Monte Carlo).**
- **Data Quality Dimensions tracked (6 + 4 ISO 8000).**

### ORM patterns

- **Active Record para CRUD-simples + Rails-style.**
- **Data Mapper para domain-rich models.**
- **Repository Pattern + ORM em domain-driven projects.**
- **Unit of Work em transactions complexos.**
- **Identity Map para evitar object duplication.**
- **Lazy Loading default; Eager seletivo em hot paths.**
- **N+1 prevention via Eager Loading OR DataLoader pattern.**

### Caching

- **Cache-Aside default para CRUD-simples.**
- **Read-Through em hot reads.**
- **Write-Behind em high-write batch processing.**
- **Refresh-Ahead em reads predictable.**
- **TTL com jitter para evitar stampede.**
- **Stale-while-revalidate para latency.**
- **Request coalescing em hot keys.**

### CRDT

- **CRDTs em local-first / offline-first apps.**
- **Yjs / Automerge libraries production-ready.**
- **ElectricSQL / Replicache para sync.**
- **RGA para text editing collaborative.**
- **OR-Set para collections collaborative.**
- **LWW-Register para single-value last-write-wins.**

### Privacy advanced

- **Differential Privacy em analytics publishing.**
- **k-Anonymity / l-Diversity em data release.**
- **Homomorphic Encryption em compute-on-encrypted.**
- **SMPC em multi-party computation.**
- **Confidential Computing (SGX/SEV) em compliance heavy.**
- **Federated Learning em distributed ML.**

### Open Table Formats

- **Iceberg para vendor neutrality + ACID + time travel.**
- **Delta Lake em Databricks ecosystem.**
- **Hudi para incremental updates heavy.**
- **Polaris / Unity Catalog / Glue como catalog services.**

### Compute engines

- **Trino > Presto (active fork).**
- **Spark em batch + streaming.**
- **DuckDB embedded para analytics local.**
- **BigQuery / Snowflake managed.**

### dbt

- **dbt Core baseline em data transformations.**
- **dbt tests em CI mandatory.**
- **dbt docs auto-generated.**
- **dbt Semantic Layer (MetricFlow) para metric consistency.**
- **dbt Snapshots para SCD (Slowly Changing Dimensions).**

---

## Anti-padroes

### Schema design

- **God table com 100+ columns.** Untestable.
- **Polymorphic associations sem constraints.** Referential integrity perdida.
- **Boolean explosion (10+ boolean flags).** Status field melhor.
- **String enums sem validation.**
- **EAV (Entity-Attribute-Value) abusado.** Queries impossivel.

### Indexing

- **Index defensivo (em todo column).** Write performance destruida.
- **Index sem usage analysis.** Bloat.
- **Composite index com wrong column order.** Optimizer cannot use.

### Distributed

- **CAP claim sem PACELC consideration.**
- **Strong consistency claimed em system com partition tolerance.** Impossivel.
- **Sharding sem access pattern analysis.** Hot shards.

### Migrations

- **Big-bang migration em production.** Downtime + risk.
- **Backfill em single transaction.** Lock + timeout.
- **Migration irreversible sem backup.**
- **Migration sem testing em staging.**

### CDC

- **Polling-based CDC em high-volume.** Latency.
- **CDC sem schema registry.** Breaking changes silent.
- **Trigger-based CDC moderno.** Legacy. Use WAL.

### Vector stores

- **Vector store sem hybrid search.** Recall pobre.
- **Embedding model sem versioning.** Re-embed forced.
- **Vector store overkill em <100k vectors.** pgvector enough.

### Multi-tenancy

- **Tenant-per-Row sem RLS.** Bug = data leak.
- **Tenant-per-DB em SaaS com 10k tenants.** Operational explosion.

### Privacy

- **Right to Erasure ausente.** GDPR/LGPD violation.
- **Soft delete sem retention enforcement.** Indefinite retention.
- **PII em plaintext.** Compliance violation.
- **Backups com PII sem encryption.**

### Governance

- **Data lineage ausente.** Debug impossivel.
- **OpenLineage nao adopted em multi-tool ecosystem.** Lineage fragmentada.
- **Schema sem contracts.** Consumers quebram silenciosamente.
- **Data quality ausente.** Bad data downstream.
- **Data Quality Dimensions nao tracked.** Quality invisivel.

### ORM mismatch

- **Active Record em domain-rich models.** Coupling DB excessivo.
- **Data Mapper em CRUD-simples.** Overkill.
- **Repository per entity (sem aggregate).** Bypass aggregate root.
- **N+1 queries em production.** Performance degradada.
- **Lazy loading em hot paths.** N+1 inevitavel.

### Caching mismatch

- **Cache sem TTL.** Stale data forever.
- **Cache stampede sem mitigation.** Thundering herd.
- **Cache invalidation ad-hoc.** Inconsistencia silenciosa.

### CRDT mismatch

- **CRDT claimed sem operations commutative.** Fundamental violation.
- **CRDT metadata overhead em low-collaboration scenarios.** Overkill.

### Open Table Formats mismatch

- **Lakehouse claimed sem Iceberg/Delta/Hudi.** E data lake, nao lakehouse.
- **Multiple Open Table Formats em single project.** Operational chaos.

### Privacy advanced mismatch

- **Differential Privacy sem epsilon budget configured.** Privacy guarantee unclear.
- **k-Anonymity em dataset com unique combinations.** Re-identification possivel.
- **Confidential Computing claim sem TEE attestation.** Unverified.

### Compute engine mismatch

- **Spark em queries low-latency.** Overhead alto.
- **DuckDB em queries multi-user concurrent.** Single-process limit.

### dbt mismatch

- **dbt sem tests.** Quality drift.
- **dbt models sem documentation.** Stale docs.
- **Multiple dbt projects sem semantic layer.** Metric divergence.

### Backup

- **Backup sem restore drill.** False sense of security.
- **PITR off em production.** Data loss inevitavel.
- **Backup encryption ausente.** Compliance violation em PII.
- **Cross-region backup ausente em DR critical.** Single point of failure.

---

## Gatilhos de deteccao

### Explicita

- **Schema termos:** "schema", "table", "normal form", "denormalization", "ER diagram", "Crow's Foot".
- **NoSQL termos:** "MongoDB", "Cassandra", "DynamoDB", "Redis", "Neo4j", "Elasticsearch", "TimescaleDB".
- **Vector termos:** "Pinecone", "Weaviate", "pgvector", "vector store", "embeddings", "ANN", "HNSW", "RAG".
- **Distributed termos:** "CAP", "PACELC", "ACID", "BASE", "eventual consistency", "linearizability", "quorum", "sharding".
- **CDC termos:** "CDC", "Debezium", "WAL", "logical replication", "outbox".
- **Warehouse termos:** "Snowflake", "BigQuery", "Redshift", "lakehouse", "Delta Lake", "Iceberg", "medallion", "star schema".
- **Mesh termos:** "Data Mesh", "Data as a Product", "Federated Governance".
- **Privacy termos:** "GDPR", "LGPD", "right to erasure", "pseudonymization", "encryption at rest", "field-level encryption".
- **Backup termos:** "PITR", "RTO", "RPO", "snapshot", "cross-region replication".

### Implicita

- **Briefing menciona "regulado" / "compliance":** privacy + audit tables + encryption.
- **Briefing menciona "multi-tenant":** isolation strategy.
- **Briefing menciona "analytics" / "BI":** warehouse + dimensional modeling.
- **Briefing menciona "AI" / "RAG":** vector store + embeddings.
- **Briefing menciona "real-time":** CDC + streaming.
- **Briefing menciona "global" / "multi-region":** distributed consistency + replication.
- **Briefing menciona "escala":** sharding + partitioning.

---

## Heuristicas finais

### Schema

- **Normalize until proven slow.**
- **Constraints em DB > app layer.**
- **Naming convention consistent.**

### Indexing

- **Index based em access patterns reais.**
- **EXPLAIN ANALYZE antes de criar.**

### Distributed

- **PACELC > CAP.**
- **Eventual consistency boundaries documented.**

### CDC

- **WAL-based > trigger-based.**
- **Debezium standard.**

### Warehouse

- **Medallion (bronze/silver/gold) em lakehouse.**
- **Star schema para BI.**
- **dbt para transformations.**

### Vector

- **Hybrid search (vector + BM25).**
- **pgvector simple cases; Pinecone/Weaviate heavy.**

### Migrations

- **Expand-Contract para zero-downtime.**
- **Online tools para large tables.**

### Multi-tenancy

- **Row + RLS mainstream.**
- **Schema for stronger isolation.**
- **DB for enterprise compliance.**

### Privacy

- **Right to Erasure mandatorio.**
- **Encryption at rest sistemica.**
- **Field-level encryption PII.**

### Governance

- **Data catalog populated.**
- **Data lineage tracked.**
- **Data contracts.**
- **Data quality (Great Expectations).**

---

## Conexao com lentes irmas

### Upstream

- **Lente 1 — Domain.** Entities + aggregates + value objects → tables + columns.
- **Lente 11 — Events.** Event store impl. Projection read models.
- **Lente 28 — Privacy.** DPIA + data classification → encryption + retention + access control.

### Downstream

- **Lente 12 — Integration.** Data exposed via APIs. **Termos:** Data Contract.
- **Lente 17 — Observability.** Metrics storage + log retention.
- **Lente 26 — Analytics.** Product data + experimentation. **Termos:** Star Schema, Dimensional Modeling.
- **Lente 14 — Coupling.** Database-per-Service vs Shared. **Termos:** Database-per-Service.
- **Lente 23 — Platform.** DB infra concreto.

### Irmas Onda 3

- **Lente 14 — Coupling** (`lens-14-coupling`)
- **Lente 22 — Systems** (`lens-22-systems`)
- **Lente 27 — Teams** (`lens-27-teams`)

### Vocabulario compartilhado

- **Entity / Value Object / Aggregate** — lens-01 (canonical), lens-03 (data layer impl). Convencao: design em lens-01; impl aqui.
- **Database-per-Service** — lens-14 (coupling decision), lens-03 (data impl). Convencao: decision em lens-14; impl aqui.
- **CDC / Outbox** — lens-11 (event pattern), lens-03 (data impl). Convencao: pattern em lens-11; impl aqui.
- **Event Stream / Projection** — lens-11 (events), lens-03 (read model storage). Convencao: events em lens-11; storage aqui.
- **Right to Erasure / PII / Retention** — lens-28 (privacy policy), lens-03 (impl). Convencao: policy em lens-28; impl aqui.
- **Schema / Data Contract** — lens-03 (canonical), lens-12 (API contracts). Convencao: schema aqui; API contracts em lens-12.
- **Vector / Embedding / RAG** — lens-03 (vector store), lens-21 (RAG harness). Convencao: storage aqui; RAG pipeline em lens-21.

### Anti-padroes de fronteira

- **Modelar API contracts aqui.** Pertence a lens-12.
- **Modelar metrics tecnica aqui.** Pertence a lens-17.
- **Modelar privacy policy aqui.** Pertence a lens-28.
- **Modelar analytics taxonomy aqui.** Pertence a lens-26.
- **Modelar Database-per-Service decision aqui.** Pertence a lens-14.

---

## Limites

- **API contracts** — lens-12.
- **Privacy policy + DPIA** — lens-28.
- **Analytics taxonomy** — lens-26.
- **Database-per-Service decision** — lens-14.
- **DB infra concreto + provisioning** — lens-23.
- **Stack DB choice** — Stack Gate.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-03-data/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 3)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-03/`
- **Agente da lente:** `agents/modeling/wave-3/lens-03-data.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial. |
| 1.1.0 | 2026-05-28 | Re-materializacao com riqueza completa (taxonomy 25kB+). ~80 termos + 70 metodos/frameworks (Relational Model Codd 1970, Normal Forms 1NF-6NF, ER Modeling Chen 1976, Crow's Foot, Dimensional Kimball, Data Vault Linstedt, Anchor Modeling, Document/KV/Wide-Column/Graph/Time-Series/Search/Vector Stores, Postgres/MySQL/SQL Server/Oracle/SQLite/CockroachDB/YugabyteDB/Spanner/TiDB, CAP Brewer 2000, PACELC Abadi, BASE, ACID, Isolation Levels, Snapshot Isolation, Linearizability/Sequential/Eventual/Causal/Strong Eventual CRDTs, Master-Replica/Master-Master/Leaderless Dynamo, Sharding Hash/Range/Geographic/Directory, Consistent Hashing Karger, Replication Factor + Quorum, CDC Debezium/Maxwell/DMS/Datastream, WAL-based + Trigger-based + Log-based, Snowflake/BigQuery/Redshift/Synapse, Data Lake Parquet/ORC, Lakehouse Databricks Delta/Iceberg/Hudi, Medallion Bronze/Silver/Gold, Star/Snowflake/Data Vault 2.0/OBT/Open Table Formats, Data Mesh Dehghani 2019 4 principles, Vector Embedding Cosine/Euclidean/Dot Product, ANN HNSW/IVF/LSH/Annoy, Hybrid Search, Pinecone/Weaviate/Milvus/Qdrant/ChromaDB/pgvector, Embedding Models OpenAI/Cohere/BGE/e5/sentence-transformers, Indexes B-Tree/Hash/GIN/GIST/BRIN/Bitmap/Covering/Partial/Composite/Full-Text/Spatial, Query Planner + Cost-Based, EXPLAIN ANALYZE, Materialized Views, N+1, DataHub/OpenMetadata/Atlas/Amundsen/Marquez, Data Lineage + Provenance, Great Expectations + dbt tests + Soda, Monte Carlo + Bigeye + Anomalo, Data Contracts, Flyway/Liquibase/Atlas/Prisma/Alembic, Blue-Green + Expand-Contract, gh-ost/pt-osc, Tenant-per-DB/Schema/Row + RLS, GDPR/LGPD Right to Erasure, Pseudonymization vs Anonymization, Soft vs Hard Delete, Audit Tables, Encryption at Rest + Field-Level + Tokenization, PITR + Continuous Backup + Snapshots + Cross-Region Replication + RTO/RPO). 23 praticas + 22 anti-padroes + 9 categorias heuristicas + 5 lentes downstream + 7 termos compartilhados + 5 anti-padroes de fronteira + 6 limites. |
