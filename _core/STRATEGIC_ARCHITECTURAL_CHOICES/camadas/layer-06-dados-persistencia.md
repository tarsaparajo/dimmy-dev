---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-06-dados-persistencia
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-strategic-architectural-choices
must_read_together_with:
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-01-estilo-macro.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-02-composicao-produto.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-03-organizacao-dominio.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-04-backend-aplicacao.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-05-frontend-experiencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-06-dados-persistencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-07-eventos-mensagens.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-08-infra-deploy.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-09-multi-tenant.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-10-seguranca-governanca.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-11-superficies-cliente.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-12-ai-agentic.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-13-organizacao-codigo.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-14-decisoes-transversais.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/sintese-horizontal-e-casos.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-06-dados-persistencia`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 6. Dados e Persistência

> **Diagnóstico:** como os dados são modelados, armazenados, consultados e governados?

| Escolha                  | Recomendação de quando usar                                       | Atenção                                       |
| ------------------------ | ------------------------------------------------- | --------------------------------------------- |
| **Relational Database**  | Dados estruturados, consistência, relações fortes | Default sólido para SaaS transacional         |
| **Document Database**    | Dados flexíveis, schema variável, documentos      | Joins e consistência exigem mais esforço      |
| **Key-Value Store**      | Cache, sessões, contadores, lookups simples       | Redis, DynamoDB; não é fonte de verdade       |
| **Graph Database**       | Relações complexas, redes, recomendações          | Neo4j, Memgraph; útil em conhecimento e identidade |
| **Vector Database**      | Busca semântica, RAG, memória de agentes          | Pinecone, Weaviate, pgvector; cuidar de chunking e avaliação |
| **Time-Series Database** | Métricas, IoT, telemetria                         | TimescaleDB, InfluxDB; otimizado para append e janelas |
| **Search Engine**        | Busca textual, filtros facetados, ranking         | Elasticsearch, OpenSearch, Meilisearch; índice secundário, não fonte de verdade |
| **Event Store**          | Histórico imutável de eventos do sistema          | Base do Event Sourcing                        |
| **Data Lake**            | Armazenamento bruto para analytics e ML           | Requer governança forte (catálogo, qualidade) |
| **Warehouse**            | BI, métricas, análise histórica                   | Snowflake, BigQuery; não substitui transacional |
| **Lakehouse**            | Lake + warehouse unificados                       | Databricks, Iceberg; comum em dados corporativos |

**Polyglot Persistence** (meta-escolha): usar bancos diferentes para necessidades diferentes (Postgres + Redis + pgvector, por exemplo). Aumenta complexidade operacional, mas frequentemente é a escolha certa em produtos maduros.

**Decisão no Architecture Gate (parcial) e Stack Gate (parcial).** No Architecture Gate decide-se as **categorias** de banco que o sistema precisa: tem OLTP relacional? Tem vector store? Tem warehouse? Tem cache? Tem search? Tem event store? Essas são decisões estruturais agnósticas de produto. No Stack Gate decide-se **qual** banco em cada categoria (Postgres vs MySQL, pgvector vs Pinecone, Snowflake vs BigQuery). Decisões como CRDT (para sync multi-superfície offline-first), event sourcing (para auditoria forte), e modelo de consistência (forte vs eventual) são de Gate de Arquitetura porque moldam o modelo de domínio.

---
