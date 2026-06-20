---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 13
lens_slug: "orchestration"
lens_name: "Modelagem de Orquestracao"
wave: 6
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 13: Modelagem de Orquestracao

**Tipo:** Documento canonico de lente.
**Consumidor primario:** agente `lens-13-orchestration`.
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-13-orchestration/axis-cross.md`.

---

## Filosofia

Esta lente modela **workers, agentes, filas, pipelines, schedulers, DAGs, sagas e compensacoes, execucoes longas, retry e idempotencia em cada passo, dead jobs, priorizacao e SLAs de execucao**, coordenacao entre processos e automacoes multi-etapas com rastreabilidade ponta-a-ponta.

**Orquestracao vs Coreografia** — distincao canonical. Orquestracao central vs choreography event-driven vs hibrido.

**Short-lived Jobs vs Long-running Workflows:**

- **Short-lived jobs.** Processamento async em segundos, tolerante a perda + reprocessavel.
- **Long-running workflows.** Execucoes que duram horas/dias/meses — cobranca recorrente, onboarding em etapas, processos com SLA contratual, fluxos regulatorios.

**Durabilidade de Execucao mandatoria em long-running.** Estado do workflow sobrevive a crashes, deploys e reinicios do worker. Workflow engines: **Temporal, Cadence (legacy), AWS Step Functions, Azure Durable Functions** ou implementacoes proprias baseadas em **event sourcing**.

**Padroes de Coordenacao canonicos:**
- **Signal/Wait.** Workflow pausa aguardando sinal externo (aprovacao humana, callback parceiro, evento de negocio).
- **Child Workflows.** Decomposicao hierarquica.
- **Timers + Deadlines Durables.**
- **Cancelation Propagation.**
- **Workflow Versioning.** Para lidar com instancias em voo quando definicao muda.

**3 Tipos canonicos de Execucao:**

1. **Maquinas de Estado Explicitas.** Quando espaco de estados e pequeno e fechado.
2. **Workflow Engines.** Quando fluxo e longo, ramificado e versionado.
3. **Pipeline DAGs.** Quando foco e processamento de dados batch ou streaming.

**Human-in-the-Loop (HITL) como No de Primeira Classe.** Nao como excecao ao fluxo automatizado:
- Timeout
- Reassinatura
- Escalonamento por ausencia
- Trilha de decisao
- Reversibilidade

**Politica de Retry por Natureza do Erro:**
- **Transiente** (retry com backoff)
- **Permanente** (descarte ou DLQ)
- **Ambiguo** (limitado retries + human triage)

**Estrategias:**
- Exponential backoff + jitter
- Circuit breakers no nivel de passo
- Dead Letter com triagem (auto-reprocess / revisao humana / descarte auditado)

**Agentes IA como Participantes Orquestrados:**
- Contrato entrada/saida
- Limites de iteracao
- Caps de custo
- Guardrails de acao (cross lens-16)
- Observabilidade cadeia de raciocinio (cross lens-17 + lens-21)

**Posicao na Pipeline:**
- **Onda:** 6 (Orchestration + Observability + Harness AI)
- **Predecessoras:** Lente 4 (Behavior — state machines + sagas declared), Lente 11 (Events — broker + outbox)
- **Sucessoras:** Lente 17 (Observability — workflow tracing), Lente 21 (Harness AI — agent observability)
- **Fase 2 pos-Stack Gate:** Sim — Workflow engine choice + Job queue product + DAG engine sao stack-specific.

---

## Metodos e frameworks aplicaveis

### Workflow Engines comparison

- **Temporal (Uber → Temporal Technologies, 2019).** Modern workflow-as-code. Strong durability. Multi-language SDKs.
- **Cadence (Uber, legacy now Temporal fork).** Java/Go.
- **AWS Step Functions.** Serverless ASL (Amazon States Language).
- **Azure Durable Functions.** .NET / Python / JS / Java.
- **GCP Workflows.** YAML-based.
- **Inngest.** Event-driven serverless workflows.
- **Hatchet.** Distributed task orchestration.
- **Zeebe (Camunda).** BPMN-based.
- **Conductor (Netflix).** Microservices orchestration.
- **Restate.** Durable execution + state machines.
- **DBOS Cloud.** Durable execution + database integration.

### Workflow as Code paradigms

- **Code-first.** Temporal, Cadence, Inngest, Hatchet — workflows em codigo (Python, TypeScript, Go, Java).
- **DSL-first.** Step Functions ASL, Argo Workflows YAML, Tekton, GitHub Actions YAML.
- **Visual.** n8n, Pipedream, Zapier, Make.com, Camunda Modeler BPMN.

### Apache Airflow ecosystem

- **Apache Airflow 2.x.** Python-based DAG orchestration.
- **Airflow 3.0 (beta).** Modern Airflow.
- **Astronomer.** Managed Airflow.
- **MWAA (AWS Managed Workflows for Apache Airflow).**
- **Cloud Composer (GCP).**
- **Airflow Operators.** Built-in + Custom.

### Modern data orchestration

- **Prefect 2.0.** Modern Python orchestration.
- **Dagster.** Asset-based orchestration with strong typing.
- **Mage.** Modern data orchestration.
- **Kestra.** Java-based orchestration.
- **Flyte.** Kubernetes-native ML/data orchestration.
- **Luigi (Spotify).** Legacy Python orchestrator.

### Kubernetes-native orchestration

- **Argo Workflows (CNCF).** Kubernetes-native.
- **Argo Events.** Event-driven workflows.
- **Argo CD.** GitOps deployments.
- **Tekton (CNCF).** CI/CD pipelines.
- **Knative.** Serverless on Kubernetes.
- **KEDA.** Kubernetes Event-Driven Autoscaling.

### Saga Patterns

- **Saga Pattern (Garcia-Molina & Salem, 1987).** Foundational paper.
- **Orchestration-based saga.** Central orchestrator.
- **Choreography-based saga.** Event-driven, no central orchestrator.
- **Saga Execution Coordinator (SEC).** Orchestrator role.
- **Compensating Transactions.** Reverse a completed step.
- **Pivot Step.** Point of no return.
- **Backward Recovery vs Forward Recovery.**
- **Saga as Process Manager (EIP).**

### Process Managers (Enterprise Integration Patterns)

- **Process Manager pattern (Hohpe-Woolf).** Stateful coordination.
- **NServiceBus Sagas.** .NET.
- **MassTransit Sagas.** .NET.
- **Akka FSM.** Scala/Java finite state machines.
- **Brighter.** .NET.

### Workflow Versioning patterns

- **Temporal Workflow Versioning.** patched / GetVersion API.
- **Step Functions versioning.** Aliases + versions.
- **Workflow.Versioning.GetVersion (.NET).**
- **Continue-as-New pattern.** Workflow rotation.

### Long-running Workflow patterns

- **Subscription billing workflows.**
- **Multi-step onboarding workflows.**
- **KYC/AML compliance workflows.**
- **Document review workflows.**
- **Order fulfillment workflows.**
- **Approval chain workflows.**

### Signal/Wait patterns

- **External signals.** From external systems.
- **Timer signals.** Scheduled signals.
- **Activity-based signals.** From sub-workflows.
- **Continue-as-new pattern.** Workflow rotation.

### Activity patterns (Temporal-style)

- **Heartbeating activities.** Long-running activities reporting progress.
- **Local activities.** Same-process activities.
- **Remote activities.** Cross-service activities.
- **Per-activity retry policies.**
- **Activity cancellation.**

### Background Job patterns

- **Job-per-process model.**
- **Queue per priority.**
- **Job scheduling.**
- **Dead Letter Queue (DLQ) handling.**
- **Job retry with exponential backoff.**

### Job Queue Libraries

- **Sidekiq (Ruby).** Background processing leader Ruby.
- **BullMQ (Node.js).** Redis-based modern.
- **Bull (Node.js).** Legacy BullMQ predecessor.
- **Celery (Python).** Distributed task queue.
- **Hangfire (.NET).** Background jobs.
- **Quartz (Java).** Job scheduler.
- **River (Go).** Postgres-backed.
- **Resque (Ruby).** Sidekiq predecessor.
- **Faktory (Sidekiq author).** Polyglot job server.

### Message Brokers for Jobs

- **RabbitMQ.** AMQP standard.
- **Apache Kafka.** Distributed log.
- **AWS SQS.** Managed queue.
- **AWS SNS + SQS.** Pub/sub + queue.
- **Azure Service Bus.** Managed.
- **GCP Pub/Sub.** Managed.
- **Redis Streams.** Modern Redis.
- **NATS / NATS JetStream.** Lightweight.
- **ActiveMQ.** Legacy.

### Schedulers + Cron

- **Cron.** Unix scheduler.
- **Anacron.** Cron for systems not always on.
- **Kubernetes CronJobs.** Cluster-native.
- **AWS EventBridge Scheduler.** Managed.
- **Temporal Schedules.** Workflow scheduling.
- **Airflow Schedule.** DAG scheduling.
- **Quartz.** Java scheduling.
- **Cloudflare Cron Triggers.** Edge scheduling.
- **systemd timers.** Modern Linux.

### Idempotency patterns

- **Idempotency Keys.** Stripe pattern.
- **IETF Idempotency-Key header (draft).**
- **Database constraints (unique index).**
- **At-least-once + Idempotent Consumer.**
- **Exactly-once illusion.** Achievable via idempotency.
- **Per-tenant idempotency.**

### Backoff strategies

- **Fixed backoff.**
- **Linear backoff.**
- **Exponential backoff.**
- **Exponential backoff + Jitter.**
  - **Full Jitter.**
  - **Equal Jitter.**
  - **Decorrelated Jitter (AWS Builders Library).**
- **Capped backoff.**

### Circuit Breaker patterns

- **Hystrix (Netflix, deprecated).**
- **Resilience4j (Java/Kotlin).** Modern.
- **Polly (.NET).**
- **Sentinel (Alibaba).**
- **Failsafe (Java).**

### HITL platforms

- **Camunda Tasklist.** BPMN-based.
- **Camunda Optimize.** Process intelligence.
- **Kissflow.** No-code workflows.
- **Pipefy.** Process automation.
- **Approveit.** Approval workflows.
- **Approver.app.** Simple approvals.
- **Slack Workflow Builder.** Slack-native.
- **Microsoft Power Automate Approvals.**

### AI Agent Orchestration

- **LangChain.** Python LLM orchestration.
- **LangChain.js.** JS LLM orchestration.
- **LangGraph.** Stateful agent workflows.
- **LlamaIndex Agents.** Agent abstractions.
- **AutoGen (Microsoft).** Multi-agent conversations.
- **CrewAI.** Agent crew orchestration.
- **OpenAI Assistants API.** Hosted agents.
- **Anthropic Tool Use.** Claude tool integration.
- **AutoGPT.** Autonomous agents.
- **BabyAGI.** Autonomous task creation.
- **OpenDevin.** Open source autonomous developer.
- **MetaGPT.** Multi-agent software company.
- **Semantic Kernel (Microsoft).** .NET agent SDK.

### Agent Patterns

- **ReAct (Yao et al, 2022).** Reasoning + Acting cycle.
- **Plan-and-Solve.** Decompose then execute.
- **Tree of Thoughts (ToT).** Explore reasoning trees.
- **Reflexion.** Self-correcting agents.
- **CoT (Chain-of-Thought).** Reasoning step-by-step.
- **Self-Consistency.** Multiple samples + majority vote.
- **ToT + Search.** Combined with BFS/DFS.

### Agent Guardrails (cross lens-16)

- **Cap de iteracoes.** Prevent infinite loops.
- **Cap de custo.** Prevent runaway costs.
- **Tool allowlist.** Restrict agent capabilities.
- **Output validation.** Schema-driven.
- **Sandbox de execucao.** Isolated environment.
- **NeMo Guardrails (NVIDIA).** Open source.
- **Guardrails AI.** Python guardrails library.
- **LangChain Output Parsers.**
- **Pydantic AI.** Type-safe agents.

### Workflow Observability (cross lens-17)

- **Temporal Web UI.** Workflow visualization.
- **Step Functions execution history.**
- **Argo Workflows UI.**
- **Workflow tracing.** OpenTelemetry-based.
- **Workflow metrics (SLI).** Per-workflow metrics.

### Event Sourcing for Workflows

- **EventStoreDB.** Event store.
- **Marten (.NET).** PostgreSQL event sourcing.
- **Axon Framework (Java).** CQRS + event sourcing.
- **Eventuate (Java/Scala).** Microservices framework.
- **Kafka as event store.**

### Durable Execution patterns

- **Deterministic execution.** Temporal's core concept.
- **Replayable workflows.** State reconstruction.
- **History-driven execution.** Event sourcing under the hood.
- **Side effect patterns.** Activity isolation.

### DAG patterns

- **DAG visualization.**
- **DAG scheduling (cron-based / event-based).**
- **DAG dependencies.**
- **DAG retry strategies.**
- **DAG SLA monitoring.**
- **Dynamic DAGs.**
- **DAG factories.**

### Streaming Orchestration

- **Kafka Streams.** Stream processing.
- **Apache Flink.** Stream + batch.
- **Apache Beam.** Unified API.
- **Confluent ksqlDB.** Streaming SQL.
- **Materialize.** Streaming DB.
- **RisingWave.** Streaming DB.

### iPaaS platforms

- **n8n (open source).** Self-hosted.
- **Pipedream.** Developer-focused.
- **Zapier.** SMB.
- **Make.com (formerly Integromat).** Visual.
- **Tray.io.** Enterprise.
- **Workato.** Enterprise iPaaS.
- **MuleSoft (Salesforce).** Enterprise.
- **Boomi (Dell).** Enterprise iPaaS.

---

## Vocabulario canonico

### Tipos de execucao

- **Short-lived jobs / Long-running workflows / Maquinas de estado / Workflow engines / Pipeline DAGs.**

### Coordination

- **Orchestration / Choreography / Hybrid.**
- **Signal/Wait / Child Workflows / Timers + Deadlines / Cancelation Propagation / Versioning.**

### Workflow Engines

- **Temporal / Cadence legacy / AWS Step Functions / Azure Durable Functions / GCP Workflows / Inngest / Hatchet / Zeebe Camunda / Conductor Netflix / Restate / DBOS Cloud.**

### Workflow as Code

- **Code-first / DSL-first / Visual.**

### Data Orchestration

- **Apache Airflow 2.x / 3.0 / Astronomer / MWAA / Cloud Composer / Prefect 2.0 / Dagster / Mage / Kestra / Flyte / Luigi.**

### Kubernetes-native

- **Argo Workflows CNCF / Argo Events / Argo CD / Tekton CNCF / Knative / KEDA.**

### Saga Patterns

- **Garcia-Molina-Salem 1987.**
- **Orchestration-based / Choreography-based / SEC / Compensating Transactions / Pivot Step / Backward+Forward Recovery / Process Manager EIP.**

### Process Managers

- **NServiceBus Sagas / MassTransit Sagas / Akka FSM / Brighter.**

### Workflow Versioning

- **Temporal patched / GetVersion API / Step Functions aliases / Continue-as-New.**

### Activity Patterns

- **Heartbeating / Local / Remote / Per-activity retry / Cancellation.**

### Job Queue Libraries

- **Sidekiq Ruby / BullMQ Node / Bull legacy / Celery Python / Hangfire .NET / Quartz Java / River Go / Resque / Faktory.**

### Message Brokers

- **RabbitMQ / Kafka / SQS / SNS+SQS / Service Bus / GCP Pub/Sub / Redis Streams / NATS+JetStream / ActiveMQ.**

### Schedulers

- **Cron / Anacron / Kubernetes CronJobs / AWS EventBridge Scheduler / Temporal Schedules / Airflow Schedule / Quartz / Cloudflare Cron Triggers / systemd timers.**

### Idempotency

- **Idempotency Keys Stripe / IETF Idempotency-Key header / Database constraints / Per-tenant / At-least-once + Idempotent Consumer.**

### Backoff

- **Fixed / Linear / Exponential / + Jitter Full+Equal+Decorrelated AWS Builders Library.**

### Circuit Breaker

- **Hystrix Netflix deprecated / Resilience4j / Polly .NET / Sentinel Alibaba / Failsafe.**

### HITL

- **Camunda Tasklist BPMN / Camunda Optimize / Kissflow no-code / Pipefy / Approveit / Approver.app / Slack Workflow Builder / Microsoft Power Automate Approvals.**

### AI Agent Orchestration

- **LangChain / LangChain.js / LangGraph stateful / LlamaIndex Agents / AutoGen Microsoft multi-agent / CrewAI crew / OpenAI Assistants API / Anthropic Tool Use / AutoGPT / BabyAGI / OpenDevin / MetaGPT / Semantic Kernel Microsoft .NET.**

### Agent Patterns

- **ReAct Yao 2022 reasoning+acting / Plan-and-Solve / Tree of Thoughts ToT / Reflexion / CoT Chain-of-Thought / Self-Consistency / ToT+Search BFS+DFS.**

### Agent Guardrails

- **Cap iteracoes / Cap custo / Tool allowlist / Output validation / Sandbox / NeMo Guardrails NVIDIA / Guardrails AI Python / LangChain Output Parsers / Pydantic AI.**

### Workflow Observability

- **Temporal Web UI / Step Functions execution history / Argo Workflows UI / Workflow tracing OpenTelemetry / Workflow metrics SLI.**

### Event Sourcing for Workflows

- **EventStoreDB / Marten .NET PostgreSQL / Axon Framework Java / Eventuate Java-Scala / Kafka as event store.**

### Durable Execution

- **Deterministic execution Temporal / Replayable workflows / History-driven execution / Side effect patterns.**

### DAG Patterns

- **DAG visualization / cron+event scheduling / DAG dependencies / DAG retry / DAG SLA monitoring / Dynamic DAGs / DAG factories.**

### Streaming

- **Kafka Streams / Apache Flink / Apache Beam / Confluent ksqlDB / Materialize / RisingWave.**

### iPaaS

- **n8n open source / Pipedream developer / Zapier SMB / Make.com visual / Tray.io enterprise / Workato / MuleSoft Salesforce / Boomi Dell.**

### Anti-padroes nomeados

- **Long-running workflow em job queue.** Wrong tool.
- **HITL como excecao.** Should be first-class.
- **Retry sem politica per-error-type.** All errors treated equal.
- **Sem workflow versioning em production.** Instancias em voo quebram.
- **Agente sem guardrails.** Cost runaway.
- **Saga sem compensation.** State inconsistente.
- **Backoff sem jitter.** Thundering herd.

---

## Praticas recomendadas

### Workflow Engine Selection

- **Temporal default modern para long-running workflows.**
- **AWS Step Functions em ambiente serverless AWS.**
- **Airflow / Prefect / Dagster em data pipelines.**
- **Argo Workflows em Kubernetes-native.**

### Saga Patterns

- **Orchestration-based saga em flows complex.**
- **Choreography-based em decoupled microservices.**
- **Compensation explicit per step.**
- **Pivot Step identified.**

### Job Queues

- **Sidekiq em Ruby / Celery em Python / BullMQ em Node / Hangfire em .NET.**
- **DLQ + monitoring + replay strategy.**

### Idempotency

- **Idempotency keys sistemic em writes.**
- **At-least-once + idempotent consumer canonical.**

### Backoff

- **Exponential backoff + Decorrelated Jitter (AWS Builders Library).**
- **Capped backoff em retries muito longos.**

### HITL

- **First-class node em workflow.**
- **SLA + escalation engine.**
- **Reassinatura + escalonamento por ausencia.**

### AI Agents

- **LangGraph para stateful workflows.**
- **Cap iteracoes + Cap custo sistemic.**
- **Tool allowlist explicit.**
- **Output validation via Pydantic.**
- **NeMo Guardrails OR Guardrails AI.**

### Observability

- **Temporal Web UI / Step Functions History em production.**
- **OpenTelemetry workflow tracing.**
- **Workflow SLI metrics.**

### Versioning

- **Workflow versioning explicit em production.**
- **Continue-as-New para long-running.**

---

## Anti-padroes

### Engine Selection mismatch

- **Long-running em job queue (Sidekiq/Celery).** Wrong tool.
- **Workflow engine para short-lived jobs.** Overkill.
- **Custom durability em vez de Temporal.** Reinvention.

### Saga mismatch

- **Saga sem compensation.** Inconsistente em failure.
- **Choreography em flow com audit mandatory.** Audit difficult.
- **Orchestration em flow simples 2-step.** Overkill.

### Retry mismatch

- **Retry sem backoff.** Thundering herd.
- **Backoff sem jitter.** Synchronized retries.
- **Sem per-error-type strategy.** All errors retry.
- **Sem retry budget.** Cost runaway.

### Idempotency mismatch

- **Writes sem idempotency keys.** Duplicates.
- **At-most-once em critical writes.** Lost.

### HITL mismatch

- **HITL via email apenas.** Sem audit trail.
- **HITL sem SLA + escalation.** Tarefas stuck.
- **HITL sem trilha de decisao.** Compliance gap.

### Versioning mismatch

- **Sem workflow versioning em production.** Breaking changes.
- **Versioning sem in-flight instance handling.** Instancias quebram.

### Agent mismatch

- **Sem cap iteracoes.** Runaway loops.
- **Sem cap custo.** Bill surprises.
- **Tool sem allowlist.** Security risk.
- **Output sem validation.** Garbage downstream.
- **Sem sandbox em untrusted actions.** Security risk.

### Observability mismatch

- **Workflow sem tracing.** Debug impossivel.
- **Sem SLI per workflow.** Quality drift.

### Streaming mismatch

- **Stream processing em batch use case.** Overkill.
- **Sem watermarks em streaming.** Late events lost.

### iPaaS mismatch

- **iPaaS para 1-2 integrations.** Overkill.
- **iPaaS sem governance.** Workflow sprawl.

---

## Gatilhos de deteccao

### Explicita

- **Workflow engines:** "Temporal", "Cadence", "Step Functions", "Durable Functions", "Inngest", "Hatchet", "Zeebe", "Camunda", "Conductor", "Restate", "DBOS Cloud".
- **Workflow as Code:** "workflow-as-code", "Step Functions ASL", "Argo Workflows YAML".
- **Airflow:** "Apache Airflow", "Astronomer", "MWAA", "Cloud Composer".
- **Modern data orch:** "Prefect", "Dagster", "Mage", "Kestra", "Flyte", "Luigi".
- **Kubernetes-native:** "Argo Workflows", "Argo Events", "Tekton", "Knative", "KEDA".
- **Saga:** "Saga Pattern", "Garcia-Molina", "Orchestration-based saga", "Choreography-based saga", "Compensating Transactions", "Pivot Step".
- **Process Managers:** "NServiceBus Sagas", "MassTransit Sagas", "Akka FSM".
- **Job Queues:** "Sidekiq", "BullMQ", "Celery", "Hangfire", "Quartz", "River", "Resque", "Faktory".
- **Message Brokers:** "RabbitMQ", "Kafka", "SQS", "Service Bus", "GCP Pub/Sub", "Redis Streams", "NATS", "ActiveMQ".
- **Schedulers:** "Cron", "Anacron", "Kubernetes CronJobs", "AWS EventBridge Scheduler", "Temporal Schedules", "Cloudflare Cron Triggers", "systemd timers".
- **Idempotency:** "Idempotency keys", "Stripe pattern", "Idempotency-Key header".
- **Backoff:** "Exponential backoff", "Jitter", "Decorrelated jitter", "AWS Builders Library".
- **Circuit Breaker:** "Hystrix", "Resilience4j", "Polly", "Sentinel", "Failsafe".
- **HITL:** "Human-in-the-loop", "Camunda Tasklist", "Kissflow", "Pipefy", "Approveit", "Slack Workflow Builder".
- **AI Agents:** "LangChain", "LangGraph", "LlamaIndex Agents", "AutoGen", "CrewAI", "OpenAI Assistants", "Anthropic Tool Use", "AutoGPT", "BabyAGI", "OpenDevin", "MetaGPT", "Semantic Kernel".
- **Agent Patterns:** "ReAct", "Yao 2022", "Plan-and-Solve", "Tree of Thoughts", "Reflexion", "Chain-of-Thought", "Self-Consistency".
- **Agent Guardrails:** "NeMo Guardrails", "Guardrails AI", "Pydantic AI".
- **Event Sourcing:** "EventStoreDB", "Marten", "Axon Framework", "Eventuate".
- **iPaaS:** "n8n", "Pipedream", "Zapier", "Make.com", "Tray.io", "Workato", "MuleSoft".

### Implicita

- **Briefing menciona "workflow longo":** Workflow engine (Temporal / Step Functions).
- **Briefing menciona "background jobs":** Job queue (Sidekiq / Celery / BullMQ).
- **Briefing menciona "data pipeline":** Airflow / Prefect / Dagster.
- **Briefing menciona "saga" / "transacao distribuida":** Saga Pattern + Compensation.
- **Briefing menciona "aprovacao humana":** HITL como first-class.
- **Briefing menciona "agente IA":** LangGraph / Agent guardrails.
- **Briefing menciona "Kubernetes":** Argo Workflows.

---

## Heuristicas finais

### Workflow Engine

- **Temporal default modern.**
- **Step Functions em AWS serverless.**

### Saga

- **Orchestration em complex flows.**
- **Compensation explicit per step.**

### Job Queues

- **Sidekiq / Celery / BullMQ / Hangfire per language.**

### Idempotency

- **Sistemic em writes.**

### Backoff

- **Exponential + Decorrelated Jitter.**

### HITL

- **First-class node + SLA + escalation.**

### AI Agents

- **LangGraph + Cap + Guardrails.**

### Versioning

- **Workflow versioning sistemic em production.**

---

## Conexao com lentes irmas

### Upstream

- **Lente 4 — Behavior.** State machines + sagas declared. **Termos:** State, Transition, Saga.
- **Lente 11 — Events.** Event broker + outbox. **Termos:** Event, Outbox, Inbox.

### Downstream

- **Lente 17 — Observability.** Workflow tracing + metrics. **Termos:** Tracing, SLI.
- **Lente 21 — Harness AI.** Agent observability + evals. **Termos:** Agent, ReAct, Eval.
- **Lente 16 — Risks.** Agent guardrails. **Termos:** Guardrails, Cap.
- **Lente 30 — Support.** HITL escalation. **Termos:** Escalation, SLA.

### Irmas Onda 6

- **Lente 17 — Observability** (`lens-17-observability`)
- **Lente 21 — Harness AI** (`lens-21-harness`)

### Vocabulario compartilhado

- **Workflow / Saga / Compensation** — lens-04 (declared), lens-11 (event impl), lens-13 (canonical orchestration). Convencao: canonical aqui.
- **Process Manager** — lens-01 (domain pattern), lens-04 (behavior), lens-11 (event impl), lens-13 (canonical impl). Convencao: pattern em lens-01.
- **Retry + Backoff + Jitter** — lens-13 (canonical), lens-12 (integration). Convencao: canonical aqui.
- **Circuit Breaker** — lens-14 (coupling), lens-17 (metrics), lens-13 (step-level). Convencao: pattern em lens-14.
- **Idempotency Keys** — lens-04 (declared), lens-13 (workflow), lens-12 (API). Convencao: declared em lens-04.
- **DLQ + Replay** — lens-11 (event), lens-13 (workflow). Convencao: canonical aqui em workflow context.
- **AI Agent / ReAct / Tool Use** — lens-04 (behavior), lens-13 (orchestration), lens-21 (Harness AI). Convencao: declared em lens-04.
- **Agent Guardrails** — lens-16 (risks), lens-13 (orchestration), lens-21 (Harness AI). Convencao: canonical em lens-16.
- **HITL** — lens-13 (canonical orchestration), lens-30 (support escalation). Convencao: canonical aqui.
- **Workflow Versioning** — lens-13 (canonical), lens-25 (release). Convencao: canonical aqui.

### Anti-padroes de fronteira

- **Modelar event broker impl aqui.** Pertence a lens-11.
- **Modelar agent harness aqui.** Pertence a lens-21.
- **Modelar observability impl aqui.** Pertence a lens-17.
- **Modelar coupling architecture aqui.** Pertence a lens-14.

---

## Limites

- **Event broker impl** — lens-11.
- **Agent harness + RAG** — lens-21.
- **Observability impl** — lens-17.
- **Coupling architecture** — lens-14.
- **Cost analysis** — lens-19.
- **Stack Workflow engine choice** — Stack Gate.
- **Stack Job queue product** — Stack Gate.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-13-orchestration/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 13)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-13/`
- **Agente da lente:** `agents/modeling/wave-6/lens-13-orchestration.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa partindo do framework canonical (taxonomy 32kB+). Termos taxonomicos canonicos em ingles. ~150 termos + 80 metodos/frameworks (Workflow Engines Temporal Uber 2019+Cadence legacy+AWS Step Functions ASL+Azure Durable Functions+GCP Workflows YAML+Inngest event-driven+Hatchet distributed+Zeebe Camunda BPMN+Conductor Netflix+Restate durable execution+DBOS Cloud database integration, Workflow as Code Code-first vs DSL-first vs Visual, Apache Airflow 2.x+3.0 beta+Astronomer managed+MWAA AWS+Cloud Composer GCP+Operators custom, Modern data orchestration Prefect 2.0+Dagster asset-based strong typing+Mage+Kestra Java+Flyte K8s ML+Luigi Spotify legacy, Kubernetes-native Argo Workflows CNCF+Argo Events+Argo CD GitOps+Tekton CNCF CI/CD+Knative serverless+KEDA event-driven autoscaling, Saga Pattern Garcia-Molina-Salem 1987 foundational+Orchestration-based central+Choreography-based event-driven+Saga Execution Coordinator SEC+Compensating Transactions+Pivot Step point of no return+Backward+Forward Recovery+Saga as Process Manager EIP, Process Managers Hohpe-Woolf+NServiceBus Sagas .NET+MassTransit Sagas .NET+Akka FSM Scala/Java+Brighter .NET, Workflow Versioning Temporal patched+GetVersion API+Step Functions aliases+versions+Continue-as-New rotation, Long-running workflows Subscription billing+Multi-step onboarding+KYC/AML compliance+Document review+Order fulfillment+Approval chain, Signal/Wait External signals+Timer signals+Activity-based signals+Continue-as-new, Activity patterns Heartbeating long-running+Local same-process+Remote cross-service+Per-activity retry+Cancellation, Background Job Job-per-process+Queue per priority+Job scheduling+DLQ+exponential backoff retry, Job Queue Sidekiq Ruby leader+BullMQ Node Redis modern+Bull legacy+Celery Python distributed+Hangfire .NET+Quartz Java+River Go Postgres+Resque Ruby Sidekiq predecessor+Faktory polyglot, Message Brokers RabbitMQ AMQP+Kafka distributed log+AWS SQS managed+SNS+SQS+Azure Service Bus+GCP Pub/Sub+Redis Streams+NATS+JetStream+ActiveMQ legacy, Schedulers Cron Unix+Anacron+Kubernetes CronJobs+AWS EventBridge Scheduler+Temporal Schedules+Airflow Schedule+Quartz Java+Cloudflare Cron Triggers edge+systemd timers, Idempotency Stripe pattern+IETF Idempotency-Key header+Database constraints+At-least-once+Idempotent Consumer canonical+Per-tenant+Exactly-once illusion, Backoff Fixed+Linear+Exponential+Jitter Full+Equal+Decorrelated AWS Builders Library+Capped, Circuit Breaker Hystrix Netflix deprecated+Resilience4j+Polly .NET+Sentinel Alibaba+Failsafe Java, HITL Camunda Tasklist BPMN+Camunda Optimize+Kissflow no-code+Pipefy+Approveit+Approver.app+Slack Workflow Builder+Microsoft Power Automate Approvals, AI Agent Orchestration LangChain Python+LangChain.js+LangGraph stateful+LlamaIndex Agents+AutoGen Microsoft multi-agent+CrewAI crew+OpenAI Assistants API hosted+Anthropic Tool Use+AutoGPT autonomous+BabyAGI task creation+OpenDevin developer+MetaGPT software company+Semantic Kernel Microsoft .NET, Agent Patterns ReAct Yao 2022 reasoning+acting+Plan-and-Solve decompose+Tree of Thoughts ToT explore+Reflexion self-correcting+CoT Chain-of-Thought+Self-Consistency multiple samples majority vote+ToT+Search BFS+DFS, Agent Guardrails Cap iteracoes+Cap custo+Tool allowlist+Output validation schema+Sandbox isolated+NeMo Guardrails NVIDIA+Guardrails AI Python+LangChain Output Parsers+Pydantic AI type-safe, Workflow Observability Temporal Web UI+Step Functions execution history+Argo Workflows UI+Workflow tracing OpenTelemetry+Workflow metrics SLI, Event Sourcing for Workflows EventStoreDB+Marten .NET PostgreSQL+Axon Framework Java+Eventuate Java-Scala+Kafka as event store, Durable Execution Deterministic Temporal+Replayable workflows+History-driven+Side effect patterns activity isolation, DAG patterns visualization+cron+event scheduling+dependencies+retry+SLA monitoring+Dynamic DAGs+DAG factories, Streaming Orchestration Kafka Streams+Apache Flink+Apache Beam+Confluent ksqlDB+Materialize+RisingWave, iPaaS n8n open source+Pipedream developer+Zapier SMB+Make.com formerly Integromat visual+Tray.io enterprise+Workato+MuleSoft Salesforce+Boomi Dell). 17 praticas + 17 anti-padroes + 8 categorias heuristicas + 4 lentes downstream + 10 termos compartilhados + 4 anti-padroes de fronteira + 7 limites. |
