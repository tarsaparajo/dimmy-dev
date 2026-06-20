---
type: lens_portal_taxonomy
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

# Portal Taxonomico — Lente 11: Modelagem de Eventos e Causalidade

**Tipo:** Documento canonico de lente.
**Consumidor primario:** agente `lens-11-events` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-11-events/axis-cross.md`.

---

## Filosofia

Esta lente modela **eventos como first-class abstractions** — domain events (cross lens-01), integration events, system events, event schemas, event brokers, delivery semantics, ordering, dedup, outbox/inbox patterns, sagas (choreographed), CQRS read models, Event Sourcing, event versioning, replay, event-driven architecture.

**Tres categorias canonicas (do framework):**
- **Eventos de Dominio.** Fatos internos do bounded context. Cross lens-01.
- **Eventos de Integracao.** Propagados entre contextos ou servicos proprios.
- **Eventos de Ecossistema Externo.** Consumidos de ou emitidos para plataformas parceiras — pagamento, CRM, identity, suporte, observabilidade, infraestrutura.

**Produto como No Reativo em Ecossistema Orientado a Eventos.** Consome e emite eventos externos para abrir workflows internos, ajustar limites, disparar remediacao, enriquecer dados e sincronizar estados. **Reduz dependencia de polling e integracoes ponto a ponto rigidas.**

**Distincao Event Notification vs Event Sourcing (Fowler):** event notification carries minimal payload (read original); event sourcing as source of truth carries full state for projection.

**Padroes avancados de coordenacao** (do framework):
- **Sagas com compensacao** para consistencia distribuida em fluxos que atravessam **billing, provisionamento, permissoes e comunicacao** (progressao por eventos positivos + recuperacao por eventos compensatorios).
- **CQRS com projecoes dirigidas por eventos** alimentando **visoes otimizadas para leitura** (dashboards em tempo real, timelines, **scores, visoes consolidadas por tenant**) sem sobrecarregar servicos transacionais.
- **Transactional Outbox** para publicacao confiavel, evitando inconsistencia classica entre banco e broker que pode quebrar **billing, ativacao de direitos, permissoes, auditoria ou integracoes com terceiros**.

**Distincao fundamental:** lens-11 modela **transport + delivery + schema + ordering** de eventos. lens-01 catalogou os events do dominio (naming + semantics); lens-04 fez triggers comportamentais; lens-11 operacionaliza no broker + schema + delivery.

**Anti-pattern explicito (do framework):** **Transacoes distribuidas evitadas** (2PC). Use Sagas com compensation no lugar.

**Posicao:** Onda 2 (Nucleo). **Predecessoras:** Lente 1 (Domain events identificados), Lente 4 (Behavior triggers). **Sucessoras:** Lente 13 (orchestration), Lente 12 (integration), Lente 17 (observability events). **Fase 2 pos-Stack:** Sim (broker concreto + schema registry escolhidos pos-Stack).

---

## Metodos e frameworks aplicaveis

### Event-driven architecture (EDA)

- **Event-Driven Architecture (Hohpe, Woolf — Enterprise Integration Patterns 2003).** 65 messaging patterns canonicos.
- **EDA Reference Architecture.** Producers / Broker / Consumers / Subscriptions / Schema Registry.
- **Reactive Manifesto.** Responsive / Resilient / Elastic / Message-Driven.
- **Reactive Streams.** Back-pressure protocol Publisher/Subscriber/Subscription/Processor + TCK.
- **Building Event-Driven Microservices (Adam Bellemare, 2020).** EDA aplicado a microservices.
- **Streaming Systems (Tyler Akidau, Slava Chernyak, Reuven Lax, 2018).** O&Reilly definitivo sobre stream processing.

### EIP Message Construction patterns (Hohpe-Woolf)

- **Command Message.** Intent to invoke.
- **Document Message.** Data transfer.
- **Event Message.** State change notification.
- **Request-Reply.** Synchronous over messaging.
- **Return Address.** Reply-to channel.
- **Correlation ID.** Match request to reply.
- **Message Sequence.** Ordered messages with sequence number.
- **Message Expiration.** TTL.
- **Format Indicator.** Schema version in payload.

### EIP Message Routing patterns

- **Content-Based Router.** Route by payload content.
- **Message Filter.** Drop messages not matching criteria.
- **Dynamic Router.** Routing rules updated runtime.
- **Recipient List.** Multiple recipients per message.
- **Splitter.** Split single message into multiple.
- **Aggregator.** Combine multiple messages into one.
- **Resequencer.** Restore ordering.
- **Composed Message Processor.** Splitter + Aggregator combined.
- **Scatter-Gather.** Multiple recipients + aggregate replies.
- **Routing Slip.** Predetermined route encoded in message.
- **Process Manager.** Stateful routing (cross-reference lens-01, lens-13).

### EIP Message Transformation patterns

- **Content Enricher.** Add data from external source.
- **Content Filter.** Remove sensitive/unneeded data.
- **Claim Check.** Large payload externalized, reference in message.
- **Normalizer.** Multiple formats → canonical.
- **Canonical Data Model.** Shared schema across systems.

### EIP Messaging Endpoint patterns

- **Polling Consumer.** Pull-based.
- **Event-Driven Consumer.** Push-based.
- **Competing Consumers.** Load balancing.
- **Message Dispatcher.** Single endpoint multiple consumers.
- **Selective Consumer.** Filter at consumer.
- **Durable Subscriber.** Persistent subscription.
- **Idempotent Receiver.** Cross-reference lens-04.
- **Service Activator.** Bridge messaging to service invocation.

### EIP System Management patterns

- **Control Bus.** Management channel.
- **Detour.** Route via additional steps for inspection.
- **Wire Tap.** Sniff messages without disrupting.
- **Message History.** Track path through system.
- **Message Store.** Persistent message archive.
- **Smart Proxy.** Augment routing logic.
- **Test Message.** Health-check via test message.
- **Channel Purger.** Clear messages from channel.

### Event categorization

- **Domain Event (cross lens-01).** Algo que aconteceu no dominio. Past tense (OrderPlaced, PaymentReceived).
  - **Caracteristicas:** Fato interno do bounded context, naming em ubiquitous language, carries event ID + occurred_at + aggregate_id + version.
  - **Examples:** OrderPlaced, PaymentReceived, InvoiceGenerated, SubscriptionCancelled.
  - **Consumers tipicos:** Same bounded context handlers + projecoes + sagas internas.
- **Integration Event.** Cross-context communication. Published Language.
  - **Caracteristicas:** Fact propagated entre contextos OR servicos proprios, schema versionado, Backward Compatible.
  - **Examples:** UserRegistered (Onboarding → Billing), OrderShipped (Fulfillment → Notification).
  - **Consumers tipicos:** Outros bounded contexts + sub-systems.
- **Ecosystem External Event.** Consumidos de OR emitidos para plataformas parceiras.
  - **Caracteristicas:** Adapter pattern (ACL), schema externo, vendor-specific.
  - **Inbound:** payment.charge.completed (Stripe), email.delivered (SendGrid), user.identity.verified (Auth0).
  - **Outbound:** order.created → CRM, lead.qualified → Marketing platform.
  - **Consumers tipicos:** Internal handlers que projetam externo em interno.
- **System Event.** Infrastructure event (DeploymentStarted, MetricThreshold).
  - **Examples:** DeploymentStarted, ContainerOOMKilled, ScalingTriggered.
  - **Consumers:** Observability + alerting + automation.
- **Command vs Event.** Command = intent imperativo (PlaceOrder); Event = fact past tense (OrderPlaced).
- **Notification Event vs Event-Carried State Transfer (Martin Fowler).** Pure notification (read original) vs full state.
- **Event-Carried State Transfer.** Event carries enough state for consumer to act.

### Produto como No Reativo em Ecossistema (v1.13.0+)

- **Outside-In Integration.** Produto consome eventos externos para abrir workflows internos.
  - **Use cases canonicos:**
    - **Billing.** Subscription updates de Stripe → ajustar entitlements.
    - **CRM.** Lead updates do CRM → trigger onboarding flow.
    - **Identity.** Auth updates do IdP → propagar para internal user state.
    - **Suporte.** Ticket events → trigger SLA tracking + escalation.
    - **Observabilidade.** Alert events → trigger remediation flows.
    - **Infraestrutura.** Resource events → trigger scaling responses.
- **Inside-Out Integration.** Produto emite eventos para sistemas externos.
  - **Use cases:** Order events → Shipping providers, User events → Analytics platforms, Audit events → SIEM systems.
- **Reduz dependencia de polling.** Event-driven > polling (latency + cost).
- **Reduz dependencia de integracao ponto a ponto rigida.** Event broker > point-to-point HTTP.
- **Standard patterns:** Webhook intake + outbox emit + CDC + Schema Registry para versioning.

### Sagas com Compensacao Cross-Domain (v1.13.0+)

- **Use cases canonicos (framework):** Consistencia distribuida em fluxos atravessando **billing + provisionamento + permissoes + comunicacao**.
- **Progressao por eventos positivos.** Saga avanca conforme cada step emite event de sucesso.
- **Recuperacao por eventos compensatorios.** Quando falha no meio, eventos compensatorios reversam steps anteriores.
- **Example concreto (Subscription Onboarding Saga):**
  - Step 1: PaymentCharged → emite PaymentSucceeded (compensa: PaymentRefunded).
  - Step 2: AccountProvisioned → emite AccountReady (compensa: AccountDeprovisioned).
  - Step 3: PermissionsGranted → emite PermissionsActive (compensa: PermissionsRevoked).
  - Step 4: WelcomeEmailSent → emite EmailDelivered (no compensation OR resend correction email).
  - Falha em Step 3 → compensate Step 2 (deprovision) + Step 1 (refund).
- **Tools.** Temporal (popular para sagas), Camunda, AWS Step Functions, Zeebe, Conductor (Netflix).

### CQRS com Projecoes Dirigidas por Eventos (v1.13.0+)

- **Read Models Otimizados.** Visoes especificas per query type.
  - **Dashboards em tempo real.** Stream → materialized view (Materialize, ksqlDB).
  - **Timelines.** Time-series read model.
  - **Scores.** Aggregated score per user/tenant computed from events.
  - **Visoes consolidadas por tenant.** Tenant-specific aggregation.
- **Beneficios:** Sem sobrecarregar servicos transacionais; query patterns otimizados; horizontal scale read independente.
- **Tradeoffs:** Eventual consistency; complexity de manter projecoes; schema evolution em multiple read models.
- **Projection Engines.** Kafka Streams, Flink, Materialize, Debezium + Kafka, Decodable.

### Transactional Outbox detailed (v1.13.0+)

- **Problem solved:** Dual-write inconsistency entre banco e broker.
- **Pattern canonical:**
  1. Aplicacao escreve state change + event row em outbox **na mesma transacao**.
  2. Outbox publisher (separate process) le outbox + publica events ao broker.
  3. Marca event como publicado (ou deleta).
- **Impl variants:**
  - **Polling Outbox.** Worker poll outbox table periodically.
  - **CDC Outbox (Debezium).** WAL-based stream of outbox writes ao Kafka.
  - **Hybrid.** Polling + WAL.
- **Outbox table schema canonical:** event_id, aggregate_type, aggregate_id, event_type, payload (JSON/Avro), occurred_at, published_at, retry_count.
- **Evita inconsistencia classica.** Sem outbox, falha entre commit DB + publish broker = state e event divergem. Outbox elimina via atomicidade.

### 2PC anti-pattern + Sagas como solucao (v1.13.0+)

- **Two-Phase Commit (2PC).** Distributed transaction protocol.
- **Problema em microservices:**
  - **Blocking.** Cada participant bloqueia ate coordinator decidir commit/rollback.
  - **Coordinator single point of failure.**
  - **Performance impact.** Locks held por longo periodo.
  - **Operational complexity.** Recovery de coordinator failure dificil.
- **Solucao canonical:** Sagas com compensation.
- **Quando 2PC ainda faz sentido?** Single DB cluster com XA (rare, geralmente nao). Em microservices distribuidos = always avoid.

### Event Sourcing + CQRS

- **Event Sourcing (Greg Young).** State = event sequence. Replay derives state.
- **CQRS (Greg Young).** Command-Query Responsibility Segregation. Separate read + write models.
- **Aggregate Event Sourcing.** Per-aggregate event stream.
- **Snapshotting Strategies.** Periodic (every N events) / Threshold-based (load time too high) / Online (write snapshot in line) / Offline (background process).
- **Snapshot Versioning.** Schema evolution em snapshots.
- **Projection / Read Model.** Derived view from events.
- **Read Model Projection Strategies.** Eager (project on event arrival) / Lazy (project on first query) / On-Demand (project on each query).
- **Read Model Versioning.** Multiple versions during transition.
- **Multiple Read Models per Aggregate.** Different views for different queries.
- **Eventual Consistency Indicators (UI).** Visual signals (spinner, "syncing", timestamp last updated) para users.
- **Event Sourcing Reference Architecture (Vaughn Vernon).**
- **EventStore.** Event Sourcing DB (Greg Young's company).
- **Axon Framework.** Java/Kotlin Event Sourcing + CQRS framework.
- **Eventuate (Chris Richardson).** Event Sourcing framework.
- **Kafka + Event Sourcing (Confluent pattern).**
- **Event Upcasting.** In-place migration (apply transformation) vs Lazy migration (transform on read).
- **Aggregate Recreation.** Rebuild aggregate from events post-schema change.
- **Event Stream Compaction.** Remove obsolete events (cross lens-03).
- **Tombstones.** Mark events for deletion (compacted topics).
- **GDPR Right to Erasure em Event Sourcing.** Crypto-shredding (key deletion = events unreadable), Encryption-per-tenant key.
- **CQRS + Event Sourcing Tactical Patterns.** Command Handler + Aggregate + Event Store + Projector + Read Model + Query Handler.

### Sagas

- **Saga Pattern (Garcia-Molina & Salem 1987).** Long-running distributed transaction.
- **Orchestrated Saga.** Single orchestrator coordinates steps.
- **Choreographed Saga.** Events trigger events. No central orchestrator.
- **Compensating Transaction.** Reverse a completed step.
- **Saga Execution Coordinator (SEC).** Centralized orchestrator.
- **Pivot Step.** Point of no return — beyond this, only compensate forward.
- **Saga Naming Conventions.** Past-tense for events; imperative for commands.
- **Saga Versioning.** Semver per saga definition.
- **Saga Timeout Handling.** Escalation policy if step doesnt complete.
- **Saga Recovery from Crash.** Resume from last persisted state.
- **Distributed Saga Trace.** OpenTelemetry traceparent propagation cross-saga steps.
- **Long-Running Action (LRA) — Eclipse MicroProfile.** Standard for distributed transactions.

### Outbox + Inbox patterns

- **Transactional Outbox (Chris Richardson).** Event publication transactional with state change. Avoids dual-write problem.
- **Polling Outbox.** Polling-based reader.
- **CDC Outbox (Change Data Capture).** Debezium + Kafka pattern.
- **Eventual Outbox (lazy).** Outbox eventually processed by background job.
- **Inbox Pattern.** Idempotent consumer with dedup table.
- **Transactional Inbox.** Inbox + state change atomic.
- **Outbox em multi-aggregate transactions.** Outbox aggregate per state change.
- **Dual-write Problem.** Anti-pattern: write to DB + broker separately.
- **Outbox Schema.** event_id, aggregate_type, aggregate_id, event_type, payload, occurred_at, published_at, retry_count.

### Event schemas + registry

- **Apache Avro.** Schema with evolution rules.
- **Avro Schema Evolution Rules** (Confluent): **Backward** (consumer reads new written by old) / **Forward** (consumer reads old written by new) / **Full** (both) / **None** (no compatibility check).
- **Protocol Buffers (ProtoBuf).** Google schema language. Wire format ordering matters.
- **ProtoBuf Wire Format Compatibility.** Reserved tags + field number stability + optional field semantics.
- **JSON Schema.** JSON-based schemas.
- **JSON Schema Evolution.** Additive properties + optional field semantics.
- **GraphQL schema evolution.** Additive operations vs breaking (field removal).
- **CloudEvents (CNCF).** Standard envelope for events across providers.
- **CloudEvents Conformance.** Required attributes: id, source, specversion, type. Optional: subject, time, data.
- **AsyncAPI 2.x / 3.x.** API definition for async messaging.
- **Schema Registry (Confluent).** Schema versioning + compatibility.
- **Schema Registry Alternatives.** Apicurio, AWS Glue Schema Registry, Azure Schema Registry, IBM Event Streams Schema Registry.
- **Schema Evolution.** Backward / Forward / Full compatibility.
- **Versioning Strategies.** Semantic versioning per event type.
- **Schema-first vs Code-first.** Schema-first preferida em production.
- **Schema Registry Subjects.** Topic-Name strategy, Record-Name strategy, Topic-Record-Name strategy.

### Brokers + transport

- **Apache Kafka.** Distributed log. Partitions + offsets + consumer groups.
- **RabbitMQ.** AMQP-based message broker.
- **Apache Pulsar.** Apache successor to Kafka with multi-tenancy.
- **NATS / NATS JetStream.** Lightweight pub/sub + persistence.
- **AWS SNS + SQS.** Cloud-native pub/sub + queue.
- **Google Pub/Sub.**
- **Azure Service Bus + Event Hubs.**
- **Redis Streams.**
- **AWS EventBridge.** Event routing service.

### Delivery semantics

- **At-Most-Once Delivery.** Lose events possible.
- **At-Least-Once Delivery.** Duplicates possible. Standard.
- **Exactly-Once Semantics.** Illusory in distributed systems. Achievable via idempotent consumer + dedup.
- **Idempotent Consumer.** Cross lens-04.
- **Dedup Window.**
- **Effectively-Once (Kafka Streams).** Marketing term.

### Ordering

- **Total Ordering.** All events in single sequence.
- **Partition Ordering.** Per-partition ordering only (Kafka).
- **Causal Ordering.** Happens-before respected (Lamport).
- **Vector Clocks.** Track causality across distributed nodes.
- **Sequence Numbers.** Per-event sequence.

### Replay + retention

- **Event Replay.** Re-process from beginning.
- **Compacted Topics (Kafka).** Latest value per key.
- **Retention Policies.** Time-based / Size-based / Forever.
- **Event Versioning Strategies.** Upcasting / Lazy migration / Multiple versions.

### Stream processing

- **Kafka Streams (Confluent).** Stream processing library.
- **Kafka Streams DSL.** mapValues, flatMapValues, filter, groupBy, count, aggregate, reduce, join, leftJoin, outerJoin, windowedBy.
- **Apache Flink.** Stream processing engine.
- **Flink DataStream API + Table API + SQL.**
- **Apache Beam.** Unified batch + stream processing.
- **ksqlDB (Confluent).** SQL over Kafka streams.
- **Materialize.** Streaming SQL DB.
- **RisingWave.** Open-source streaming DB alternative.
- **Apache Storm (legacy).**
- **Apache Spark Streaming.**

### Windowing semantics

- **Tumbling Window.** Fixed-size non-overlapping.
- **Sliding Window.** Fixed-size with slide interval.
- **Hopping Window.** Variant of sliding with offset.
- **Session Window.** Variable size based on inactivity gap.
- **Global Window (default).** No windowing.
- **Watermarks.** Event time progression.
- **Allowed Lateness.** Buffer for late events.
- **Triggers.** When to emit window result (early, on time, late).
- **Late Events Handling.** Drop / Update / Side-output.
- **State Stores.** Persistent state for stream processing (RocksDB in Kafka Streams).
- **Interactive Queries.** Query state from Kafka Streams app.

### Kafka deep

- **Partitions + Offsets + Consumer Groups + Rebalancing.**
- **Sticky Assignor (default since Kafka 2.4).** Minimize partition movement during rebalance.
- **Cooperative Rebalancing.** Incremental rebalance.
- **Transactional Producer.** Idempotent + Exactly-Once Semantics within Kafka.
- **EOS (Exactly-Once Semantics).** Within Kafka, illusory across systems.
- **Compacted Topics + Log-compaction strategy.** Latest value per key.
- **MirrorMaker / MirrorMaker 2.** Cross-cluster replication.
- **Connect (Kafka Connect).** Source/Sink connectors.
- **Topic Naming Conventions.** {domain}.{aggregate}.{event} or {team}.{service}.{type}.

### Patterns operacionais

- **Pub/Sub Pattern.**
- **Message Channels.** Hohpe & Woolf.
- **Content-Based Router.**
- **Message Filter.**
- **Message Translator.**
- **Aggregator Pattern.**
- **Splitter Pattern.**
- **Resequencer.**
- **Claim Check Pattern.** Large payload in storage + reference in message.
- **Dead Letter Queue (DLQ).** Cross lens-04.
- **Poison Message Handling.**

### Observability

- **Event Tracing.** Correlation IDs + traceparent (cross lens-17).
- **OpenTelemetry traceparent + tracestate.** W3C standard.
- **Causation ID.** ID of event that caused this event.
- **Correlation ID vs Causation ID.** Correlation groups events; Causation chains causality.
- **Event Lineage.** Provenance tracking — upstream + downstream.
- **Audit Log.** Event log as audit trail.
- **Distributed Saga Trace.** OpenTelemetry traceparent across saga steps.

### Cloud-native specifics

- **AWS EventBridge.** Event routing service.
- **AWS EventBridge Schema Discovery.** Auto-detect schemas.
- **Google Pub/Sub Ordering Keys.** Per-key ordering guarantee.
- **Azure Service Bus Sessions.** Stateful processing.
- **Azure Event Hubs Partition Keys.**
- **Cloud-events Conformance.** Cross-cloud portability.

### AI event-driven specifics

- **Agent Events.** TurnCompleted, ToolCalled, ResponseStreamed, MemoryUpdated, GuardrailTriggered.
- **Event-Sourced Agent Memory.** Conversation as event stream.
- **Streaming Token Events.** Server-Sent Events (SSE) com chunked tokens.
- **LLM Invocation Events.** PromptSent, ResponseReceived, EvalCompleted.

---

## Vocabulario canonico (ubiquitous language da lente)

### Event types

- **Event** — fact past tense.
- **Command** — intent imperativo (cross lens-01).
- **Domain Event** — algo do dominio.
- **Integration Event** — cross-context.
- **System Event** — infrastructure.
- **Notification Event** vs **Event-Carried State Transfer**.

### Architecture

- **Producer / Publisher.**
- **Consumer / Subscriber.**
- **Broker / Message Bus.**
- **Topic / Queue / Subscription / Channel.**
- **Partition / Offset / Consumer Group (Kafka).**
- **Stream / Materialized View.**

### Event Sourcing

- **Event Stream.**
- **Aggregate Event Stream.**
- **Snapshot.**
- **Projection / Read Model.**
- **Replay.**

### CQRS

- **Command Side.**
- **Query Side / Read Model.**
- **Projection.**

### Schemas

- **Schema Registry.**
- **Schema Evolution (Backward / Forward / Full compatibility).**
- **CloudEvents Envelope.**
- **AsyncAPI Document.**
- **Avro / ProtoBuf / JSON Schema.**

### Delivery

- **At-Least-Once / At-Most-Once / Exactly-Once.**
- **Idempotent Consumer.**
- **Dedup Window / Dedup Key.**
- **Effectively-Once.**

### Ordering

- **Total Order / Partition Order / Causal Order.**
- **Vector Clock / Lamport Clock / Sequence Number.**
- **Happens-Before Relation.**

### Patterns

- **Outbox / Inbox.**
- **Saga (Orchestrated / Choreographed).**
- **Compensating Transaction.**
- **Dual-Write Problem.**
- **Pub/Sub.**
- **Claim Check.**
- **DLQ / Poison Message.**

### Stream processing

- **Stream / Stream Processor.**
- **Stateless / Stateful Processor.**
- **Windowing (Tumbling / Sliding / Session / Hopping / Global).**
- **Watermark / Allowed Lateness / Triggers.**
- **Late Events Handling** (Drop / Update / Side-output).
- **State Stores** (in-memory / RocksDB).
- **Interactive Queries.**
- **Backfill.**
- **Kafka Streams DSL operators.**
- **Flink DataStream / Table API / SQL.**

### EIP Patterns

- **Message Construction** (Command / Document / Event / Request-Reply / Return Address / Correlation ID / Sequence / Expiration / Format Indicator).
- **Message Routing** (Content-Based Router / Filter / Dynamic Router / Recipient List / Splitter / Aggregator / Resequencer / Composed Message Processor / Scatter-Gather / Routing Slip / Process Manager).
- **Message Transformation** (Content Enricher / Filter / Claim Check / Normalizer / Canonical Data Model).
- **Messaging Endpoints** (Polling / Event-Driven / Competing Consumers / Message Dispatcher / Selective / Durable Subscriber / Idempotent Receiver / Service Activator).
- **System Management** (Control Bus / Detour / Wire Tap / Message History / Message Store / Smart Proxy / Test Message / Channel Purger).

### Schema deep

- **Schema-first vs Code-first.**
- **Schema Subject Strategies** (Topic-Name / Record-Name / Topic-Record-Name).
- **Schema Registry Alternatives** (Confluent / Apicurio / AWS Glue / Azure / IBM Event Streams).
- **Avro Compatibility Rules** (Backward / Forward / Full / None).
- **ProtoBuf Wire Format Compatibility.**
- **CloudEvents Conformance** (id, source, specversion, type required).

### Saga deep

- **Pivot Step.**
- **Saga Naming Conventions.**
- **Saga Versioning.**
- **Saga Timeout Handling.**
- **Saga Recovery from Crash.**
- **Distributed Saga Trace.**
- **Long-Running Action (LRA) — Eclipse MicroProfile.**

### Event Sourcing deep

- **Snapshotting Strategies** (Periodic / Threshold / Online / Offline).
- **Snapshot Versioning.**
- **Read Model Projection Strategies** (Eager / Lazy / On-Demand).
- **Read Model Versioning.**
- **Eventual Consistency UI Indicators.**
- **Event Upcasting** (In-place / Lazy).
- **Aggregate Recreation.**
- **Event Stream Compaction.**
- **Tombstones.**
- **GDPR Right to Erasure em ES** (Crypto-shredding / Encryption-per-tenant).

### Cloud-native

- **AWS EventBridge Schema Discovery.**
- **Google Pub/Sub Ordering Keys.**
- **Azure Service Bus Sessions.**
- **Azure Event Hubs Partition Keys.**
- **CloudEvents Conformance.**

### AI event-driven

- **Agent Events** (TurnCompleted / ToolCalled / ResponseStreamed / MemoryUpdated / GuardrailTriggered).
- **Event-Sourced Agent Memory.**
- **Streaming Token Events** (SSE chunked).
- **LLM Invocation Events** (PromptSent / ResponseReceived / EvalCompleted).

---

## Praticas recomendadas

### Event design

- **Domain events em past tense, named in ubiquitous language (cross lens-01).**
- **Notification events vs Event-Carried State Transfer escolha consciente.**
- **Events idempotent in semantics.**
- **Event schema versioned + registered.**

### Schema management

- **Schema Registry com Backward Compatibility enforced em CI.**
- **CloudEvents envelope para cross-provider portability.**
- **AsyncAPI document para inter-team contracts.**
- **Avro com schema evolution rules para Kafka.**

### Delivery + reliability

- **At-Least-Once + Idempotent Consumer pattern canonico.**
- **Transactional Outbox para event publication.**
- **Inbox Pattern para consumer idempotency.**
- **DLQ + monitoring + replay strategy.**
- **Poison message handling explicito.**

### Sagas

- **Choreographed saga em flows naturais (events trigger events).**
- **Orchestrated saga em flows com audit trail mandatorio.**
- **Compensation explicito per step.**
- **Saga timeout + escalation.**

### Event Sourcing

- **Aggregate event stream per aggregate.**
- **Snapshot periodic (>1000 events).**
- **Projection async com eventual consistency.**
- **Event versioning via upcasting.**

### Ordering

- **Causal ordering via correlation/causation IDs.**
- **Partition key escolha consciente (Kafka).**
- **Vector clocks ou Lamport quando ordering critico.**

### Stream processing

- **Kafka Streams para topology dentro de Kafka.**
- **Flink para complex event processing + windowing.**
- **Materialize ou ksqlDB para SQL over streams.**

### Observability

- **Correlation IDs propagados.**
- **Event tracing via OpenTelemetry (cross lens-17).**
- **Event lineage tracked.**

---

## Anti-padroes

### Dual-write problem

- **Write to DB + publish to broker em sequencia sem outbox.** State + event divergem em failure.
- **Outbox sem CDC ou polling.** Latency alta.
- **Inbox sem dedup table.** Idempotency claimed sem enforcement.

### Schema drift

- **Schema mudado sem registry.** Consumers quebram.
- **Schema sem versioning.** Breaking change invisivel.
- **CloudEvents nao adopted em ambiente multi-provider.** Vendor lock-in.

### Delivery semantics confusion

- **Exactly-once claimed sem idempotent consumer.** Distributed systems impossivel.
- **At-most-once em domain events criticos.** Lost events = lost state.

### Sagas

- **Choreographed em flow com audit mandatorio.** Audit difficult.
- **Orchestrated em flow 2-step trivial.** Overkill.
- **Saga sem compensation.** Failure = inconsistent state.
- **Saga timeout ausente.** Stuck forever.

### Event Sourcing

- **Event Sourcing em dominio que nao precisa de audit/replay.** Overkill.
- **Event Sourcing sem snapshotting.** Replay explode com volume.
- **Mutable events.** Events sao facts; nunca editar.

### Ordering

- **Total ordering claimed em sistema distribuido.** Impossivel.
- **Partition key arbitrario.** Hot partitions.
- **Causal ordering claimed sem clocks.** Drift silencioso.

### Stream processing

- **Stateful stream processor sem state store backup.** Lost em restart.
- **Windowing sem watermark.** Late events lost.

### Observability

- **Events sem correlation IDs.** Tracing impossivel.
- **Causation IDs ausentes em event chains.** Causality opaque.
- **Event lineage ausente.** Debug impossivel.
- **DLQ sem monitoring.** Failures invisible.
- **OpenTelemetry traceparent ausente em sagas distribuidas.** Debug impossivel.

### Saga deep

- **Saga sem Pivot Step em flows com side effects irreversiveis.** Compensation impossivel post-pivot.
- **Saga sem timeout policy.** Stuck forever.
- **Saga sem versioning em production.** Migrations quebram sagas em-flight.
- **Saga recovery ad-hoc sem persistent log.** Crash = inconsistencia.

### Event Sourcing deep

- **GDPR Right to Erasure em ES sem crypto-shredding.** Compliance violation.
- **Snapshot ausente em high-volume ES.** Replay explode.
- **Mutable events.** Catastrofico.
- **Read Model Projection Eager para todas read models.** Write amplification.
- **Event Upcasting In-place em large event stores.** Migration risk.

### Cloud-native

- **CloudEvents nao adopted em multi-provider.** Vendor lock-in.
- **Provider-specific features sem fallback portable.** Vendor lock-in.

### AI event-driven

- **Streaming token events sem back-pressure.** Memory explosion.
- **LLM invocation events ausentes em production.** Cost + audit gap.
- **Agent events em present tense.** Convention break.

### EIP

- **Process Manager sem state persistence.** Crash = lost state.
- **Aggregator sem completeness condition.** Stuck forever.
- **Wire Tap em production sem rate limiting.** Tap floods downstream.

### Stream processing

- **State Store in-memory em production stateful processor.** Lost em restart.
- **Windowing sem watermarks.** Late events lost.
- **Interactive Queries em high-write topology.** Performance impact.

---

## Gatilhos de deteccao

### Explicita

- **EDA termos:** "event-driven", "EDA", "pub/sub", "message broker", "Kafka", "RabbitMQ", "NATS", "Pulsar", "EventBridge".
- **Event Sourcing termos:** "Event Sourcing", "CQRS", "event store", "projection", "read model", "snapshot", "Axon".
- **Saga termos:** "saga", "orchestrated saga", "choreographed saga", "compensation".
- **Outbox/Inbox termos:** "outbox", "inbox", "transactional outbox", "CDC", "Debezium", "dual-write".
- **Schema termos:** "schema registry", "Avro", "ProtoBuf", "CloudEvents", "AsyncAPI", "schema evolution".
- **Delivery termos:** "at-least-once", "at-most-once", "exactly-once", "idempotent consumer", "dedup".
- **Ordering termos:** "total ordering", "partition ordering", "causal ordering", "vector clock", "Lamport".
- **Stream termos:** "Kafka Streams", "Flink", "ksqlDB", "Materialize", "windowing", "backfill".

### Implicita

- **Briefing menciona "eventos" / "mensagens" / "filas":** EDA provavel.
- **Briefing menciona "audit trail" / "replay" / "historico":** Event Sourcing.
- **Briefing menciona "long-running" / "multi-step":** Saga.
- **Briefing menciona "integracao entre servicos":** Integration events.
- **Briefing menciona "schemas" / "contratos":** Schema Registry.
- **Briefing menciona "garantia de entrega":** Delivery semantics.

---

## Heuristicas finais

### Event design

- **Past tense + domain language sempre.**
- **Notification > State Transfer quando consumer pode rebuscar.**

### Schema

- **Schema Registry mandatorio em production EDA.**
- **CloudEvents para multi-provider portability.**
- **Backward compatibility enforced em CI.**

### Delivery

- **At-Least-Once + Idempotent Consumer pattern canonico.**
- **Exactly-Once = idempotent consumer + dedup.**

### Outbox

- **Transactional Outbox mandatoria em production state-changing events.**
- **CDC > polling para latency.**

### Sagas

- **Choreographed = decoupled mas audit difficult.**
- **Orchestrated = audit trail mas single point.**
- **Compensation explicito sempre.**

### Event Sourcing

- **Aggregate per stream.**
- **Snapshot periodic.**
- **Mutable events = anti-pattern.**

### Ordering

- **Partition key escolha consciente.**
- **Vector clocks quando causal importa.**

### Stream processing

- **Kafka Streams para Kafka topologies.**
- **Flink para complex CEP + windowing.**

### Observability

- **Correlation IDs sempre.**
- **Causation IDs em event chains.**
- **OpenTelemetry traceparent W3C standard.**
- **Event lineage tracked.**
- **Distributed Saga Trace via traceparent propagation.**
- **Audit log as event stream.**

### Schema management

- **Schema-first > Code-first em production.**
- **Schema Registry Backward Compatibility enforced em CI.**
- **CloudEvents conformance em multi-provider.**
- **Avro/ProtoBuf preferida sobre JSON Schema em high-volume.**

### Saga deep

- **Pivot Step identificado per saga critical.**
- **Saga timeout policy per-step + global.**
- **Saga Versioning semver per saga definition.**
- **Saga recovery from crash via persistent log.**
- **Saga distributed trace via OpenTelemetry.**
- **LRA MicroProfile em ambiente Jakarta EE.**

### Event Sourcing deep

- **Snapshot periodic (every 1000 events typical).**
- **Read Model Projection Lazy > Eager para reduce write amplification.**
- **Eventual Consistency UI Indicators para users.**
- **Event Upcasting Lazy > In-place para minimize migration risk.**
- **GDPR Right to Erasure via Crypto-shredding em Event Sourcing.**
- **Encryption-per-tenant para per-tenant erasure.**

### Stream processing

- **Watermarks + Allowed Lateness em windowing.**
- **State Stores persistent (RocksDB) em production.**
- **Interactive Queries para low-latency state lookup.**
- **Compacted topics como Aggregate State store.**

### Cloud-native

- **CloudEvents para cross-provider portability.**
- **Provider-specific features (EventBridge schema discovery, Pub/Sub ordering keys) usados conscientemente.**

### AI event-driven

- **Agent events em past tense.**
- **Streaming token events via SSE com back-pressure.**
- **LLM invocation events para cost tracking + audit.**

---

## Conexao com lentes irmas (F1)

### Upstream

- **Lente 1 — Domain.** Domain events cataloged. **Termos:** Domain Event, Event naming.
- **Lente 4 — Behavior.** Triggers + actions disparam events. **Termos:** Event, Trigger, Idempotency.

### Downstream

- **Lente 13 — Orchestration.** Sagas orchestrated implementados aqui. **Termos:** Saga, Orchestrator, Compensation.
- **Lente 12 — Integration.** Integration events viram contratos API. **Termos:** Integration Event, Published Language.
- **Lente 17 — Observability.** Event tracing + correlation IDs. **Termos:** Correlation ID, Event Lineage.
- **Lente 3 — Data.** Event store persistence + projection read models. **Termos:** Event Stream, Projection.

### Irmas Onda 2

- **Lente 1 — Domain** (`lens-01-domain`)
- **Lente 4 — Behavior** (`lens-04-behavior`)

### Vocabulario compartilhado

- **Event / Domain Event** — lens-01 (canonical, named), lens-04 (triggered), lens-11 (transported). Convencao: named in lens-01; triggered in lens-04; transported in lens-11.
- **Saga / Compensation** — lens-04 (pattern declared), lens-11 (events choreographed), lens-13 (orchestration impl). Convencao: pattern declared in lens-04; impl in lens-11/13.
- **Pivot Step / Compensation Strategy** — lens-04 (declared), lens-11 (events impl). Convencao: declared in lens-04.
- **Idempotency / Dedup** — lens-04 (canonical), lens-11 (consumer impl). Convencao: declared in lens-04; impl in lens-11.
- **CQRS / Event Sourcing** — lens-04 (state management pattern), lens-11 (operationalized). Convencao: declared in lens-04; impl in lens-11.
- **Outbox / Inbox** — lens-11 (canonical). Convencao: pattern aqui; impl em lens-11.
- **Schema / Schema Registry** — lens-11 (canonical), lens-12 (API contracts). Convencao: event schemas aqui; API schemas em lens-12.
- **Schema Evolution (Backward/Forward/Full)** — lens-11 (canonical), lens-12 (API impl). Convencao: rules aqui.
- **CloudEvents** — lens-11 (canonical for events), lens-12 (API impl for HTTP transport). Convencao: declared aqui.
- **Correlation ID / Causation ID** — lens-11 (canonical), lens-17 (tracing impl). Convencao: declared aqui; propagated via lens-17.
- **OpenTelemetry traceparent** — lens-11 (mandate), lens-17 (impl). Convencao: required aqui; impl em lens-17.
- **Event Sourcing / Snapshot / Projection** — lens-11 (canonical), lens-03 (storage impl). Convencao: pattern aqui; impl em lens-03.
- **Crypto-shredding** — lens-11 (declared for ES), lens-28 (privacy), lens-03 (encryption impl). Convencao: pattern aqui.
- **Stream Processor / Windowing / Watermark** — lens-11 (canonical), lens-17 (observability), lens-26 (analytics). Convencao: declared aqui.
- **Compacted Topic** — lens-11 (canonical), lens-03 (storage pattern). Convencao: declared aqui.
- **Kafka EOS** — lens-11 (canonical), lens-04 (idempotency). Convencao: declared aqui.
- **Read Model Projection (Eager/Lazy/On-Demand)** — lens-11 (canonical for CQRS), lens-03 (storage). Convencao: pattern aqui; impl em lens-03.
- **Eventual Consistency UI Indicators** — lens-11 (canonical), lens-06/07 (UI impl). Convencao: pattern aqui; impl em UI.
- **Process Manager (EIP)** — lens-01 (domain pattern), lens-04 (behavior), lens-11 (event-driven impl), lens-13 (orchestration). Convencao: pattern em lens-01.
- **Aggregator / Splitter / Scatter-Gather** — lens-11 (canonical EIP), lens-13 (orchestration impl). Convencao: pattern aqui.
- **Streaming Token Events** — lens-11 (event delivery), lens-21 (Harness AI). Convencao: pattern aqui.

### Anti-padroes de fronteira

- **Modelar workflow engine impl aqui.** Pertence a lens-13.
- **Modelar API contract aqui.** Pertence a lens-12.
- **Modelar persistencia tecnica aqui.** Pertence a lens-3.
- **Modelar metricas tecnicas aqui.** Pertence a lens-17.
- **Modelar UI event impl aqui.** Pertence a lens-06/07.

---

## Limites

- **Workflow engine impl** — lens-13.
- **API contract impl** — lens-12.
- **Persistencia event store** — lens-3.
- **Metrics + tracing tecnico** — lens-17.
- **Stack broker concreto** — Stack Gate.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-11-events/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 11)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-11/`
- **Agente da lente:** `agents/modeling/wave-2/lens-11-events.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial. |
| 1.1.0 | 2026-05-28 | Re-materializacao com riqueza completa (taxonomy 25kB+). ~70 termos canonicos + 50 metodos/frameworks (EDA Hohpe-Woolf 65 patterns 2003, Reactive Manifesto, Reactive Streams, Notification vs Event-Carried State Transfer Fowler, Event Sourcing + CQRS Greg Young, EventStore, Axon, Eventuate Richardson, Kafka + ES Confluent, Saga Garcia-Molina-Salem 1987 Orchestrated/Choreographed, Compensating Transactions, SEC, Transactional Outbox Richardson, Inbox Pattern, Outbox Polling, CDC Debezium, Dual-write Problem, Avro, ProtoBuf, JSON Schema, CloudEvents CNCF, AsyncAPI, Schema Registry Confluent, Schema Evolution Backward/Forward/Full, Kafka, RabbitMQ, Pulsar, NATS JetStream, SNS+SQS, Pub/Sub, Service Bus, Event Hubs, Redis Streams, EventBridge, At-Most-Once / At-Least-Once / Exactly-Once / Effectively-Once, Idempotent Consumer, Dedup Window, Total Ordering / Partition Ordering / Causal Ordering, Vector Clocks, Lamport Clocks, Sequence Numbers, Event Replay, Compacted Topics, Retention Policies, Event Versioning Upcasting/Lazy migration/Multiple versions, Kafka Streams, Flink, Beam, ksqlDB, Materialize, Message Channels, Content-Based Router, Message Filter, Message Translator, Aggregator, Splitter, Resequencer, Claim Check, DLQ, Poison Message Handling, Event Tracing, Event Lineage, Audit Log). 18 praticas + 22 anti-padroes + 9 categorias heuristicas + 4 lentes downstream + 7 termos compartilhados + 5 anti-padroes de fronteira + 5 limites. |
