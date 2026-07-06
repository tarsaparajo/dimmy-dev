---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 11
lens_slug: "events"
lens_name: "Modelagem de Eventos e Causalidade"
wave: 2
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 11: Modelagem de Eventos e Causalidade

**Companheiro:** `_core/MODELING_PORTAL/core/lens-11-events/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md`. Arquetipos representam combinacoes coerentes. Decisoes sobre **EDA adoption + Event Sourcing depth + Schema management maturity + Delivery semantics + Saga style + Outbox + Stream processing** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **EDA adoption** | request-response only / event-augmented / event-first |
| **Event Sourcing depth** | nao / per-aggregate critico / sistemico |
| **CQRS adoption** | nao / read models simples / read models projetados sistemicos |
| **Event payload style** | Notification (read-back) / State Transfer / Mixto |
| **Schema management** | ad-hoc / Schema Registry / Schema Registry + CI compatibility |
| **Schema format** | JSON ad-hoc / JSON Schema / Avro / ProtoBuf |
| **Schema compatibility** | sem regras / Backward / Forward / Full |
| **Broker choice** | none / pub-sub leve (Redis/NATS) / Kafka / Pulsar / Cloud-native (SNS/SQS, EventBridge, Pub/Sub) |
| **Delivery semantics** | at-most-once / at-least-once + idempotent / effectively-once |
| **Idempotency consumer** | nao / em consumers criticos / sistemico |
| **Outbox pattern** | nao / em state-changing events / sistemico |
| **Outbox impl** | nenhum / polling / CDC (Debezium) |
| **Inbox pattern** | nao / em consumers criticos / sistemico |
| **Saga style** | nao usa / orchestrated / choreographed / mixto |
| **Saga compensation** | nao / parcial / sistemica |
| **Ordering guarantee** | none / partition (Kafka) / causal |
| **Replay strategy** | nao / per-aggregate / sistemico |
| **Retention policy** | minutos / dias / semanas / forever (compacted) |
| **Stream processing** | nao / consumer-side processing / Kafka Streams/Flink |
| **Event versioning** | sem versioning / semver per type / upcasting |
| **Correlation ID propagation** | nao / opt-in / sistemico (header padrao) |
| **DLQ + replay** | sem DLQ / DLQ basica / DLQ com monitoring + replay automatizado |
| **State Stores (stream processor)** | nao / in-memory / persistent (RocksDB) |
| **Postura event-driven** | nao (sincrono predominante) / event-driven seletivo em fronteiras / event-driven sistemico |
| **Tipos de evento distinguidos** | apenas dominio / dominio + integracao / dominio + integracao + ecossistema externo |
| **Garantia de entrega** | at-most-once / at-least-once com idempotencia / exactly-once via outbox + idempotency / effectively-once explicit (v1.13.0+) |
| **Ordenacao** | sem garantia / por particao / global / causal (Lamport/Vector Clocks) (v1.13.0+) |
| **Padrao de publicacao confiavel** | dual-write (anti-pattern aceito conscientemente) / Transactional Outbox / Event Sourcing como fonte de verdade / CDC via Debezium (v1.13.0+) |
| **Postura sobre Sagas** | sem sagas / sagas em fluxos cross-domain / sagas como padrao sistemico / + Process Manager para state-critical (v1.13.0+) |
| **CQRS via projecoes** | nao / apenas em contextos com leituras complexas / sistemico |
| **Schema registry** | nao / arquivo no repo / dedicado com governanca |
| **Versionamento de evento** | apenas aditiva / aditiva + janela de convivencia / multiplas versoes em paralelo |
| **Replay** | nao / sob demanda / mecanismo padrao de recuperacao |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Event envelope standard (v1.13.0+)** | nao (custom) / CloudEvents (CNCF) / vendor-specific (Kafka headers) |
| **DLQ + recovery policy (v1.13.0+)** | sem DLQ / DLQ sem processo / DLQ + manual recovery / DLQ + automated reprocessing |
| **CDC strategy (v1.13.0+)** | nao / CDC para integration / + CDC como event-source primario |
| **EIP Message Routing coverage (v1.13.0+)** | nenhum / Content-Based Router / + Aggregator + Splitter + Scatter-Gather + Routing Slip (Hohpe-Woolf canonical) |
| **EIP Message Transformation (v1.13.0+)** | nenhum / Content Enricher + Filter / + Claim Check + Normalizer + Canonical Data Model |
| **Read Model Projection (v1.13.0+)** | nao / Eager (on event arrival) / Lazy (on first query) / On-Demand / hybrid |
| **Read Model Versioning (v1.13.0+)** | nao / opt-in / sistemico durante transitions |
| **Eventual Consistency UI Indicators (v1.13.0+)** | nao / spinners ad-hoc / sistemicos (last-updated badges, syncing signals) |
| **Saga Pivot Step (v1.13.0+)** | nao identificado / per saga / sistemico per saga critical / sistemico |
| **Saga Timeout Handling (v1.13.0+)** | nao / escalation policy / per-step + global |
| **Saga Recovery from Crash (v1.13.0+)** | nao / opt-in / sistemica via persistent log / sistemica |
| **Saga Versioning (v1.13.0+)** | nao / semver opt-in / sistemico em production |
| **Long-Running Action (LRA) MicroProfile (v1.13.0+)** | nao / opt-in / sistemico em Jakarta EE / sistemico |
| **GDPR Right to Erasure em ES (v1.13.0+)** | nao / soft-delete / crypto-shredding + encryption-per-tenant |
| **Crypto-shredding strategy (v1.13.0+)** | nao / per-tenant key / per-aggregate key |
| **Event Upcasting strategy (v1.13.0+)** | nao / in-place migration / lazy migration / hybrid / in-place |
| **Tombstones em compacted (v1.13.0+)** | nao / per delete / sistemico em compacted topics / sistemico |
| **Kafka Transactional Producer (v1.13.0+)** | nao / opt-in / sistemico (EOS within Kafka) |
| **Kafka Connect (v1.13.0+)** | nao / per-source/sink / sistemico |
| **Stream processor windowing (v1.13.0+)** | nao / Tumbling / Sliding / Session / Hopping / mix |
| **Watermarks + Allowed Lateness (v1.13.0+)** | nao / event-time only / event-time + lateness window |
| **State Stores stream processor (v1.13.0+)** | nao / in-memory / persistent (RocksDB / Kafka changelog) |
| **Interactive Queries (v1.13.0+)** | nao / opt-in / sistemico em Kafka Streams apps / sistemico |
| **OpenTelemetry traceparent (v1.13.0+)** | nao / opt-in / sistemico (W3C standard) |
| **Causation ID propagation (v1.13.0+)** | nao / opt-in / sistemico em event chains / sistemico |
| **Event Lineage tracking (v1.13.0+)** | nao / opt-in / sistemico (upstream + downstream) |
| **Streaming Token Events (v1.13.0+)** | nao / SSE / WebSocket / gRPC streaming (AI-Native) |
| **No Reativo em Ecossistema (v1.13.0+)** | sem integration externa / outside-in opt-in (1-3 ecossistemas) / sistemico (>5 ecossistemas + webhook intake + outbox emit) |
| **Saga concrete use case coverage (v1.13.0+)** | nenhum / 1-2 sagas (billing OR provisioning) / canonical full coverage (billing + provisionamento + permissoes + comunicacao) |
| **Compensacao progression (v1.13.0+)** | nao usa / event-positivo + compensatorio per step / + Pivot Step explicit + Saga Recovery Log persistente |
| **CQRS read model types deployed (v1.13.0+)** | nao / dashboards real-time / + timelines / + scores agregados / + visoes consolidadas por tenant |
| **Transactional Outbox completeness (v1.13.0+)** | nao / opt-in events state-changing / sistemico com schema canonical (event_id, aggregate_type, aggregate_id, event_type, payload, occurred_at, published_at, retry_count) |
| **2PC posture (v1.13.0+)** | usado em XA single-cluster / evitado em microservices (use Sagas) |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos (combinacoes coerentes)

### Arquetipo A — Request-Response Only / EDA Ausente

**Combinacao:**
- EDA adoption: request-response only
- Event Sourcing: nao
- CQRS: nao
- Broker choice: none
- Delivery: N/A
- Outbox: nao
- Saga: nao usa
- Replay: nao
- Stream processing: nao
- Correlation ID propagation: nao

**Quando aplica:**
- CRUD-simples
- MVP early stage
- Time pequeno
- Sem integration cross-service

**Tradeoffs:**
- Simplicity maxima.
- Coupling tight FE↔BE.
- Refactor caro quando precisar de integration assincrona.

---

### Arquetipo B — Event-Augmented / Mainstream EDA

**Combinacao:**
- EDA adoption: event-augmented (HTTP + events em selected flows)
- Event Sourcing: nao OR per-aggregate critico
- CQRS: read models simples
- Event payload: Notification + State Transfer mixto
- Schema management: Schema Registry
- Schema format: JSON Schema OR Avro
- Schema compatibility: Backward enforced em CI
- Broker choice: pub-sub leve OR cloud-native
- Delivery: at-least-once + idempotent
- Idempotency consumer: em consumers criticos
- Outbox: em state-changing events
- Outbox impl: polling OR CDC
- Saga: orchestrated em flows criticos
- Saga compensation: parcial
- Ordering: partition (Kafka)
- Replay: per-aggregate
- Retention: dias
- Stream processing: consumer-side processing
- Event versioning: semver per type
- Correlation ID propagation: opt-in
- DLQ + replay: DLQ basica

**Quando aplica:**
- Produto B2B mainstream
- SaaS com integration assincrona
- Time 5-20 devs
- Multi-service

**Tradeoffs:**
- EDA proporcional ao need.
- Schema Registry previne breaking changes.
- Saga orchestrated audit trail.
- Stream processing consumer-side.

**Praticas:**
- Schema Registry com Backward compatibility em CI.
- Outbox para events de state-change.
- Idempotency consumer mandatorio.
- Saga orchestrated em flows >2 steps com audit.
- DLQ monitoring.

---

### Arquetipo C — Event-First / Event Sourcing + CQRS

**Combinacao:**
- EDA adoption: event-first
- Event Sourcing: sistemico
- CQRS: read models projetados sistemicos
- Event payload: Event-Carried State Transfer
- Schema management: Schema Registry + CI compatibility
- Schema format: Avro
- Schema compatibility: Full
- Broker choice: Kafka
- Delivery: effectively-once (idempotent + dedup)
- Idempotency consumer: sistemico
- Outbox: sistemico
- Outbox impl: CDC (Debezium)
- Inbox: sistemico
- Saga: choreographed default + orchestrated em audit-mandatory
- Saga compensation: sistemica (compensating events)
- Ordering: partition + causal via clocks
- Replay: sistemico
- Retention: compacted forever para aggregate streams
- Stream processing: Kafka Streams ou Flink
- Event versioning: upcasting
- Correlation ID propagation: sistemico (W3C traceparent)
- DLQ + replay: DLQ com monitoring + replay automatizado

**Quando aplica:**
- Sistemas event-driven nativos
- Audit trail mandatorio
- Replay capability necessaria
- Temporal queries
- Multiple read models

**Tradeoffs:**
- Audit trail nativo.
- Replay = re-derive state.
- Temporal queries naturais.
- Eventual consistency boundaries claras.
- Onboarding longo.

**Praticas:**
- Aggregate event stream per aggregate.
- Snapshot >1000 events.
- CDC Debezium para outbox.
- Compensating events nominados.
- Kafka Streams para read models.

---

### Arquetipo D — Saga-Heavy / Long-Running Distributed Transactions

**Combinacao:**
- EDA adoption: event-augmented
- Event Sourcing: per-aggregate critico
- CQRS: read models simples
- Broker choice: Kafka OR cloud-native
- Delivery: at-least-once + idempotent
- Outbox: sistemico
- Saga: orchestrated mandatorio
- Saga compensation: sistemica
- Replay: per-aggregate
- DLQ + replay: monitoring + replay

**Quando aplica:**
- Long-running distributed transactions
- Multi-service business processes
- Compensation mandatory

**Tradeoffs:**
- Audit trail explicito via saga orchestrator.
- Compensation reverte side effects.
- Single point of orchestration.
- Workflow engine pode ser melhor (cross lens-13).

---

### Arquetipo E — Stream Processing / Analytics-Heavy

**Combinacao:**
- EDA adoption: event-first
- Event Sourcing: per-aggregate critico
- CQRS: read models projetados sistemicos
- Broker choice: Kafka
- Delivery: at-least-once + idempotent
- Outbox: sistemico
- Stream processing: Kafka Streams + Flink + Materialize
- Schema format: Avro
- Schema compatibility: Full
- Retention: compacted forever
- DLQ + replay: monitoring + replay

**Quando aplica:**
- Real-time analytics
- Stream processing intensivo
- Complex Event Processing (CEP)
- Materialized views from streams

**Tradeoffs:**
- Real-time analytics nativo.
- Flink CEP para complex patterns.
- Materialize SQL over streams.
- Operational complexity alto.

---

### Arquetipo F — Cloud-Native / Serverless EDA

**Combinacao:**
- EDA adoption: event-augmented OR event-first
- Broker choice: cloud-native (SNS+SQS, EventBridge, Pub/Sub)
- Delivery: at-least-once + idempotent
- Schema management: Schema Registry OR provider-native
- Outbox: CDC quando disponivel
- Saga: orchestrated via Step Functions OR choreographed
- Stream processing: cloud-native (Kinesis Data Streams + Analytics, Dataflow)
- Correlation ID propagation: provider headers

**Quando aplica:**
- Cloud-native arquiteturas
- Serverless-first
- Multi-region native via cloud provider

**Tradeoffs:**
- Operational burden reduzido.
- Vendor lock-in moderado.
- Pricing model por event.
- Cross-cloud portability via CloudEvents.

---

### Arquetipo G — AI-Native Events (LLM Workflows)

**Combinacao:**
- EDA adoption: event-augmented
- Event Sourcing: per-conversation/per-agent
- Schema management: Schema Registry
- Broker choice: pub-sub leve OR cloud-native
- Delivery: at-least-once + idempotent
- Outbox: para events post-LLM (state-changing)
- Saga: orchestrated em multi-step AI flows
- DLQ + replay: para LLM failures
- Correlation ID propagation: sistemico (LLM cost tracking)
- Agent events: TurnCompleted, ToolCalled, ResponseStreamed
- Streaming token events: SSE com chunked tokens

**Quando aplica:**
- AI-native products
- Multi-step LLM flows
- Agent orchestration

**Tradeoffs:**
- LLM failures sao expected.
- Outbox transactional para post-LLM state changes.
- Compensation pattern para refunds/rollbacks.
- Streaming tokens via SSE — back-pressure tradeoffs.

---

### Arquetipo H — Compacted Topics + KSQL/Materialize (Materialized Views Reactive)

**Combinacao:**
- EDA adoption: event-first
- Event Sourcing: per-aggregate critico
- Schema management: Schema Registry + CI compatibility
- Schema format: Avro
- Schema compatibility: Full
- Broker choice: Kafka with compacted topics
- Delivery: at-least-once + idempotent
- Outbox: sistemico
- Outbox impl: CDC (Debezium)
- Inbox: sistemico
- Stream processing: ksqlDB OR Materialize OR Flink SQL
- Materialized Views: as Read Models
- Retention: compacted forever
- Event versioning: upcasting
- Correlation ID propagation: sistemico (W3C traceparent)
- DLQ + replay: monitoring + replay automatizado

**Quando aplica:**
- Real-time analytics + operational dashboards
- Materialized views as queries
- SQL over streams preferida
- Time confortavel com Kafka ecosystem

**Tradeoffs:**
- SQL over streams reduces code.
- Compacted topics forever retention manageable.
- Vendor lock-in to Kafka ecosystem.
- Latency tradeoffs based on materialization strategy.

**Praticas:**
- Compacted topics para aggregates state.
- ksqlDB para SQL transformations.
- Materialize para low-latency SQL queries.
- Schema Registry Backward compatibility.

---

### Arquetipo I — Reactive Streams + Back-Pressure (High-Throughput Streaming)

**Combinacao:**
- EDA adoption: event-first
- Event Sourcing: per-aggregate critico
- Schema management: Schema Registry
- Schema format: ProtoBuf (binary efficiency)
- Broker choice: Kafka OR Pulsar
- Delivery: at-least-once + idempotent
- Reactive Streams: sistemico (Reactor / Akka Streams / RxJava)
- Back-pressure protocol: sistemico
- Stream processing: Flink + Reactor combined
- Saga: choreographed em flows reactive
- DLQ + replay: monitoring

**Quando aplica:**
- High-throughput (>100k events/sec)
- Latency tail critical
- Reactive stack maturo
- Time confortavel com Reactive

**Tradeoffs:**
- Back-pressure prevents memory explosion.
- Reactive operators expressive.
- Onboarding alto.
- Debugging dificil.

---

## Anti-padroes cruzados

### Schema-Delivery mismatch

- **Schema drift sem Registry.** Consumers quebram silenciosamente.
- **Schema sem versioning.** Breaking changes invisible.
- **Exactly-once claimed sem idempotent consumer.** Distributed systems impossivel.

### Outbox-Dual-Write mismatch

- **State change + publish broker em sequencia sem outbox.** Divergencia em failure.
- **Outbox sem CDC/polling.** Latency alta.
- **Inbox sem dedup table.** Idempotency claimed sem enforcement.

### Saga-Audit mismatch

- **Choreographed em flow com audit mandatorio.** Audit difficult.
- **Orchestrated em flow 2-step trivial.** Overkill.
- **Saga sem compensation.** Failure = inconsistent state.

### Event Sourcing-Need mismatch

- **Event Sourcing sem audit/replay/temporal queries need.** Overkill.
- **Event Sourcing sem snapshotting.** Replay explode.
- **Mutable events.** Events sao facts.

### Ordering-Distributed mismatch

- **Total ordering em distributed system.** Impossivel.
- **Partition key arbitrario.** Hot partitions.
- **Causal ordering claimed sem clocks.** Drift silencioso.

### Stream-Stateful mismatch

- **Stateful stream processor sem state store backup.** Lost em restart.
- **Windowing sem watermark.** Late events lost.

### Retention-Replay mismatch

- **Retention minutes em stream que precisa replay dias.** Replay impossivel.
- **Forever retention sem compacted topics.** Storage explosion.

### Observability mismatch

- **Events sem correlation IDs.** Tracing impossivel.
- **Causation IDs ausentes em event chains.** Causality opaque.
- **Event lineage ausente.** Debug impossivel.
- **DLQ sem monitoring.** Failures invisible.
- **OpenTelemetry traceparent ausente em sagas distribuidas.** Debug impossivel.

### EIP mismatch

- **Process Manager sem state persistence.** Crash = lost state.
- **Aggregator sem completeness condition.** Stuck forever.
- **Wire Tap em production sem rate limiting.** Tap floods downstream.
- **Routing Slip em flows que evoluem.** Cada mudanca de rota = atualizacao de payload.

### Saga deep mismatch

- **Saga sem Pivot Step em flows com side effects irreversiveis.** Compensation impossivel post-pivot.
- **Saga sem timeout policy.** Stuck forever.
- **Saga sem versioning em production.** Migrations quebram sagas em-flight.
- **Saga recovery ad-hoc sem persistent log.** Crash = inconsistencia.

### Event Sourcing deep mismatch

- **GDPR Right to Erasure em ES sem crypto-shredding.** Compliance violation.
- **Snapshot ausente em high-volume ES.** Replay explode.
- **Mutable events.** Catastrofico.
- **Read Model Projection Eager para todas read models.** Write amplification.
- **Event Upcasting In-place em large event stores.** Migration risk.

### Cloud-native mismatch

- **CloudEvents nao adopted em multi-provider.** Vendor lock-in.
- **Provider-specific features sem fallback portable.** Vendor lock-in.

### AI event-driven mismatch

- **Streaming token events sem back-pressure.** Memory explosion.
- **LLM invocation events ausentes em production.** Cost + audit gap.
- **Agent events em present tense.** Convention break.

### Stream processing mismatch

- **State Store in-memory em production stateful processor.** Lost em restart.
- **Windowing sem watermarks.** Late events lost.
- **Interactive Queries em high-write topology.** Performance impact.

---

## Heuristicas de calibracao

### EDA adoption

- **Request-response only OK em CRUD-simples.**
- **Event-augmented mainstream.**
- **Event-first quando audit/replay/temporal queries necessario.**

### Event Sourcing

- **Per-aggregate critico (not sistemico) tipicamente.**
- **Sistemico apenas em dominios com audit/replay/temporal queries em todos aggregates.**

### Schema

- **Schema Registry mandatorio em production EDA.**
- **CloudEvents para multi-provider.**
- **Backward compatibility enforced em CI.**

### Delivery

- **At-Least-Once + Idempotent Consumer canonico.**
- **Exactly-once = idempotent + dedup.**

### Outbox

- **Transactional Outbox mandatoria em production state-changing events.**
- **CDC > polling para latency.**

### Saga

- **Choreographed = decoupled.**
- **Orchestrated = audit trail + single orchestrator.**
- **Compensation explicito sempre.**

### Stream processing

- **Kafka Streams para Kafka topologies.**
- **Flink para complex CEP + windowing.**
- **Materialize para SQL over streams.**

### Observability

- **Correlation IDs sempre.**
- **Event lineage tracked.**
- **DLQ com monitoring + alerting + replay.**

---

## Regras de combinacao invalida (R1-R12)

### R1 — Exactly-once claimed sem idempotent consumer
- **Padrao:** `delivery_semantics == "exactly_once" AND idempotent_consumer == false`
- **Acao:** PAUSAR. Distributed systems impossivel.

### R2 — Dual-write sem outbox
- **Padrao:** `state_change_publishes_event == true AND outbox_pattern == "nao"`
- **Acao:** PAUSAR. Divergencia em failure.

### R3 — Schema mudado sem registry
- **Padrao:** `production_eda == true AND schema_registry == "ad_hoc"`
- **Acao:** AVISAR. Consumers quebram.

### R4 — Saga sem compensation
- **Padrao:** `saga_used == true AND compensation == "nao"`
- **Acao:** PAUSAR. Failure = inconsistent state.

### R5 — Choreographed saga em audit mandatorio
- **Padrao:** `saga_style == "choreographed" AND audit_trail == "mandatorio"`
- **Acao:** AVISAR. Audit difficult.

### R6 — Event Sourcing sem snapshotting
- **Padrao:** `event_sourcing == "sistemico" AND snapshotting == false`
- **Acao:** AVISAR. Replay explode.

### R7 — Total ordering em distributed
- **Padrao:** `ordering == "total" AND distributed == true`
- **Acao:** PAUSAR. Impossivel.

### R8 — Inbox sem dedup table
- **Padrao:** `inbox_pattern == true AND dedup_table == false`
- **Acao:** PAUSAR. Idempotency sem enforcement.

### R9 — Events sem correlation IDs em production
- **Padrao:** `production_eda == true AND correlation_id_propagation == "nao"`
- **Acao:** AVISAR. Tracing impossivel.

### R10 — Stateful stream sem state store backup
- **Padrao:** `stateful_stream_processor == true AND state_store_backup == false`
- **Acao:** PAUSAR. Lost em restart.

### R11 — Mutable events
- **Padrao:** `event_mutability == true`
- **Acao:** PAUSAR. Events sao facts.

### R12 — Retention < replay window
- **Padrao:** `retention_days < expected_replay_window_days`
- **Acao:** AVISAR. Replay impossivel.

### R13 — Pivot Step ausente em saga com side effects irreversiveis
- **Padrao:** `saga_used == true AND irreversible_side_effects == true AND pivot_step == "nao"`
- **Acao:** PAUSAR. Compensation parcial impossivel.

### R14 — Saga sem timeout handling
- **Padrao:** `saga_used == true AND timeout_policy == "nao"`
- **Acao:** PAUSAR. Saga stuck forever.

### R15 — GDPR Right to Erasure em Event Sourcing sem crypto-shredding
- **Padrao:** `event_sourcing == "sistemico" AND markets_includes_eu_or_br == true AND crypto_shredding == false`
- **Acao:** PAUSAR. GDPR/LGPD violation. Events imutaveis vs Right to Erasure.

### R16 — Stream processor sem watermark em windowing
- **Padrao:** `stream_processing == true AND windowing != "global" AND watermarks == false`
- **Acao:** AVISAR. Late events lost.

### R17 — Kafka EOS claimed cross-system
- **Padrao:** `kafka_transactional_producer == true AND eos_claim_cross_system == true`
- **Acao:** AVISAR. EOS within Kafka only.

### R18 — CloudEvents nao adopted em multi-provider
- **Padrao:** `provider_count >= 2 AND cloudevents_adoption == "nao"`
- **Acao:** AVISAR. Vendor lock-in.

### R19 — Streaming token events sem back-pressure
- **Padrao:** `ai_streaming_tokens == true AND backpressure == "nao"`
- **Acao:** AVISAR. Memory explosion em slow consumers.

### R20 — Saga Versioning ausente em production
- **Padrao:** `saga_used == true AND production == true AND saga_versioning == "nao"`
- **Acao:** AVISAR. Migrations quebram sagas em-flight.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-11-events/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 11)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-11/`
- **Agente da lente:** `agents/modeling/wave-2/lens-11-events.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial. |
| 1.1.0 | 2026-05-28 | Re-materializacao com riqueza completa (axis-cross 22kB+). 7 arquetipos (A=Request-Response Only, B=Event-Augmented Mainstream, C=Event-First ES+CQRS, D=Saga-Heavy, E=Stream Processing Analytics, F=Cloud-Native Serverless, G=AI-Native LLM Workflows). 23 anti-padroes cruzados em 8 categorias. 8 categorias heuristicas. 12 regras invalidas R1-R12. |
