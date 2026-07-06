---
type: lens_portal_axis_cross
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

# Portal Axis-Cross — Lente 13: Modelagem de Orquestracao

**Companheiro:** `_core/MODELING_PORTAL/core/lens-13-orchestration/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 13). Arquetipos representam combinacoes coerentes. Decisoes sobre **Categoria execucao + Coordination + Engine workflow + Retry + HITL + Cancelation + Versioning + Agent orchestration** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Categoria execucao** | sincrono / + filas / + workflow engine / + DAG engine / + filas para jobs / + DAG engine para batch e streaming |
| **Modelo coordenacao** | orchestration central / choreography eventos / hibrido |
| **Engine workflow** | sem / proprio sobre fila / Temporal-Cadence / Step Functions / Inngest-Hatchet / Airflow batch / sem engine / Airflow |
| **Politica retry** | sem / fixed / exponential backoff jitter / per-error-type / per-error-type strategy |
| **HITL** | nao / excecao via email / no primeira classe com SLA |
| **Cancelation** | nao / por sinal / + compensacao cascata |
| **Versioning workflow** | sem / explicit com instancias antigas terminando / sem versao |
| **Agentes IA orquestrados** | sem / opacos / primeira classe com contrato+observabilidade |
| **Human-in-the-loop** | nao / como excecao via email/notificacao / como no de primeira classe com SLA |
| **Postura sobre cancelation** | nao suportado / por sinal / com compensacao cascata |
| **Postura sobre agentes IA orquestrados** | sem agentes / agentes como passos opacos / como participantes de primeira classe (liga com Lente 21) |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Workflow engine product (v1.13.0+)** | nao / Temporal (Uber 2019) / Cadence legacy / AWS Step Functions ASL / Azure Durable Functions / GCP Workflows YAML / Inngest event-driven / Hatchet distributed / Zeebe Camunda BPMN / Conductor Netflix / Restate / DBOS Cloud database integration / Inngest (event-driven serverless) / Hatchet (distributed task orchestration) / Zeebe (Camunda BPMN-based) / Conductor (Netflix microservices) / DBOS Cloud (durable execution + database integration) |
| **Workflow as Code paradigm (v1.13.0+)** | Code-first (Temporal/Cadence/Inngest/Hatchet) / DSL-first (Step Functions ASL/Argo Workflows YAML/Tekton/GitHub Actions) / Visual (n8n/Pipedream/Zapier/Make.com/Camunda Modeler BPMN) |
| **Saga style (v1.13.0+)** | Orchestration-based central / Choreography-based event-driven / Saga Execution Coordinator (SEC) / nao usado / Orchestration-based saga central orchestrator / Saga Execution Coordinator (SEC) centralized orchestrator role |
| **Compensating Transactions (v1.13.0+)** | nao / parcial / sistemic per step |
| **Process Manager pattern (v1.13.0+)** | nao / NServiceBus Sagas .NET / MassTransit Sagas .NET / Akka FSM Scala+Java / Brighter .NET / Akka FSM Scala+Java finite state machines |
| **Job queue library (v1.13.0+)** | nao / Sidekiq Ruby leader / BullMQ Node Redis modern / Bull legacy / Celery Python distributed / Hangfire .NET / Quartz Java / River Go Postgres-backed / Resque Ruby Sidekiq predecessor / Faktory polyglot |
| **Message broker for jobs (v1.13.0+)** | nao / RabbitMQ AMQP / Kafka distributed log / AWS SQS managed / SNS+SQS / Azure Service Bus / GCP Pub/Sub / Redis Streams / NATS+JetStream / ActiveMQ legacy / RabbitMQ AMQP standard / SNS+SQS pub/sub+queue / Redis Streams modern Redis / NATS+JetStream lightweight |
| **Pipeline DAG engine (v1.13.0+)** | nao / Apache Airflow 2.x / Airflow 3.0 beta / Prefect 2.0 modern Python / Dagster asset-based strong typing / Luigi Spotify legacy / Argo Workflows CNCF / Tekton CNCF / Apache Beam unified API / AWS Glue / Azure Data Factory / GCP Dataflow / Mage modern data / Kestra Java / Flyte K8s ML / Apache Airflow 2.x Python DAG / Argo Workflows CNCF K8s-native / Tekton CNCF CI/CD / Flyte Kubernetes-native ML/data |
| **Kubernetes-native orchestration (v1.13.0+)** | nao / Argo Workflows CNCF / Argo Events / Argo CD GitOps / Tekton CNCF CI/CD / Knative serverless / KEDA event-driven autoscaling / Tekton CNCF CI/CD pipelines |
| **Workflow versioning strategy (v1.13.0+)** | nao / Temporal patched+GetVersion API / Step Functions aliases+versions / Continue-as-New pattern rotation |
| **Activity heartbeat strategy (v1.13.0+)** | nao / opt-in long-running / sistemic / opt-in long-running activities |
| **Continue-as-new pattern (v1.13.0+)** | nao / opt-in / sistemic em long-running |
| **Signal/Wait pattern adoption (v1.13.0+)** | nao / External signals / + Timer signals / + Activity-based signals / External signals from external systems / + Timer signals scheduled / + Activity-based signals from sub-workflows |
| **Child workflows pattern (v1.13.0+)** | nao / opt-in / sistemic decomposicao hierarquica / sistemic (decomposicao hierarquica) |
| **Backoff strategy (v1.13.0+)** | Fixed / Linear / Exponential / Exponential + Jitter Full / + Equal Jitter / + Decorrelated Jitter (AWS Builders Library) / Capped backoff |
| **Retry policy granularity (v1.13.0+)** | uniform / per-workflow / per-activity / per-error-type strategy (transient/permanent/ambiguous) |
| **Retry Budget (v1.13.0+)** | nao / token bucket per service / global / global budget |
| **Circuit Breaker at step level (v1.13.0+)** | nao / Hystrix Netflix deprecated / Resilience4j / Polly .NET / Sentinel Alibaba / Failsafe Java / Resilience4j Java/Kotlin modern |
| **Dead Letter Queue (DLQ) handling (v1.13.0+)** | nao / DLQ basica / + manual triage / + auto reprocess / + audited discard |
| **Idempotency-Key header IETF draft (v1.13.0+)** | nao / opt-in / sistemic |
| **Stripe-style idempotency (v1.13.0+)** | nao / opt-in / sistemic em writes |
| **HITL pattern (v1.13.0+)** | None / Email notification / + In-app notification / + First-class node SLA + escalation engine |
| **HITL platform (v1.13.0+)** | nao / Camunda Tasklist BPMN / Camunda Optimize / Kissflow no-code / Pipefy / Approveit / Approver.app / Slack Workflow Builder / Microsoft Power Automate Approvals / Camunda Optimize process intelligence |
| **HITL escalation engine (v1.13.0+)** | nao / opt-in / sistemic (timeout+reassinatura+escalonamento+RACI integration) |
| **AI Agent orchestration framework (v1.13.0+)** | nao / LangChain Python / LangChain.js / LangGraph stateful workflows / LlamaIndex Agents / AutoGen Microsoft multi-agent / CrewAI crew / OpenAI Assistants API hosted / Anthropic Tool Use / AutoGPT autonomous / BabyAGI task creation / OpenDevin developer / MetaGPT software company / Semantic Kernel Microsoft .NET / LangChain Python LLM orchestration / LlamaIndex Agents abstractions / CrewAI agent crew orchestration / Anthropic Tool Use Claude tool integration / BabyAGI autonomous task creation / OpenDevin open source autonomous developer |
| **Agent pattern (v1.13.0+)** | nao / ReAct (Yao 2022 reasoning + acting) / Plan-and-Solve decompose / Tree of Thoughts (ToT) explore / Reflexion self-correcting / CoT Chain-of-Thought / Self-Consistency multiple samples majority vote / ToT + Search BFS+DFS / Plan-and-Solve decompose then execute / Tree of Thoughts (ToT) explore reasoning trees / CoT Chain-of-Thought reasoning step-by-step |
| **Agent caps (v1.13.0+)** | nao / Iteration cap / + Cost cap / + Tool allowlist / + Output validation schema / Iteration cap prevent infinite loops / + Cost cap prevent runaway costs / + Tool allowlist restrict agent capabilities |
| **Agent guardrails (v1.13.0+)** | nao / NeMo Guardrails NVIDIA / Guardrails AI Python / LangChain Output Parsers / Pydantic AI type-safe / NeMo Guardrails NVIDIA open source / Guardrails AI Python guardrails library |
| **Agent sandbox de execucao (v1.13.0+)** | nao / opt-in / sistemic em untrusted actions |
| **Event sourcing engine (v1.13.0+)** | nao / EventStoreDB / Marten .NET PostgreSQL / Axon Framework Java CQRS+ES / Eventuate Java-Scala microservices / Kafka as event store |
| **Durable execution mode (v1.13.0+)** | nao / Temporal deterministic+replayable / proprietary event sourcing / Temporal deterministic execution + replayable workflows + history-driven |
| **Scheduler (v1.13.0+)** | nao / Cron / Anacron / Kubernetes CronJobs / AWS EventBridge Scheduler / Temporal Schedules / Airflow Schedule / Quartz Java / Cloudflare Cron Triggers edge / systemd timers / Cron Unix / Kubernetes CronJobs cluster-native / Quartz Java scheduling / systemd timers modern Linux |
| **Workflow observability integration (v1.13.0+)** | nao / Temporal Web UI / Step Functions execution history / Argo Workflows UI / + OpenTelemetry tracing + Workflow SLI metrics (cross lens-17) / Temporal Web UI workflow visualization / + Workflow tracing OpenTelemetry-based + Workflow metrics SLI (cross lens-17) |
| **DAG patterns (v1.13.0+)** | none / visualization / + cron vs event scheduling / + dependencies / + retry / + SLA monitoring / + Dynamic DAGs / + DAG factories / + DAG retry strategies |
| **Streaming orchestration (v1.13.0+)** | nao / Kafka Streams / Apache Flink / Apache Beam / Confluent ksqlDB / Materialize / RisingWave / Kafka Streams stream processing / Apache Flink stream + batch / Apache Beam unified API / Confluent ksqlDB streaming SQL / Materialize streaming DB / RisingWave streaming DB |
| **iPaaS adoption (v1.13.0+)** | nao / n8n self-hosted open source / Pipedream developer-focused / Zapier SMB / Make.com (formerly Integromat) visual / Tray.io enterprise / Workato enterprise iPaaS / MuleSoft Salesforce / Boomi Dell |
| **Compensating Transactions adoption (v1.13.0+)** | nao / parcial / sistemic per step (Garcia-Molina-Salem 1987 foundational paper) |
| **Pivot Step identification (v1.13.0+)** | nao / per saga critical / sistemic |
| **Airflow ecosystem (v1.13.0+)** | nao / Apache Airflow 2.x / Astronomer managed / MWAA AWS Managed Workflows for Apache Airflow / Cloud Composer GCP / Custom Operators |
| **iPaaS platform adoption (v1.13.0+)** | nao / n8n self-hosted open source / Pipedream developer-focused / Zapier SMB / Make.com (formerly Integromat) visual / Tray.io enterprise / Workato enterprise iPaaS / MuleSoft Salesforce enterprise / Boomi Dell enterprise iPaaS |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Sidekiq-Style Background Jobs Mainstream

**Combinacao:**
- Categoria: + filas para jobs assincronos
- Coordenacao: orchestration central
- Engine workflow: proprio sobre fila
- Politica retry: exponential backoff com jitter
- HITL: excecao via notification
- Cancelation: por sinal
- Versioning: sem
- Agentes IA: opacos
- Job queue: Sidekiq (Ruby) OR Celery (Python) OR BullMQ (Node) OR Hangfire (.NET)
- Message broker: Redis OR RabbitMQ
- Backoff: Exponential + Decorrelated Jitter
- Retry policy: per-error-type strategy
- DLQ: + manual triage
- Idempotency: Stripe-style sistemic em writes
- Scheduler: Cron OR Kubernetes CronJobs

**Quando aplica:**
- B2B SaaS mainstream
- Short-lived jobs predominant
- Background processing < horas

**Tradeoffs:**
- Operational simplicity.
- Background processing canonical.
- Sem long-running workflows native.

---

### Arquetipo B — Temporal Long-Running Workflows Enterprise

**Combinacao:**
- Categoria: + workflow engine para long-running
- Coordenacao: orchestration central
- Engine workflow: Temporal
- Politica retry: per-error-type strategy
- HITL: no de primeira classe com SLA
- Cancelation: + compensacao cascata
- Versioning: explicit (Temporal patched + GetVersion API)
- Agentes IA: primeira classe com contrato + observabilidade
- Workflow as Code: Code-first
- Saga style: Orchestration-based
- Compensating Transactions: sistemic per step
- Continue-as-new: sistemic em long-running
- Signal/Wait: External + Timer + Activity-based
- Child workflows: sistemic
- Activity heartbeat: sistemic
- Backoff: Exponential + Decorrelated Jitter
- Idempotency-Key: sistemic
- HITL platform: Camunda Tasklist BPMN OR Slack Workflow Builder
- HITL escalation: sistemic (timeout + reassinatura + escalonamento + RACI)
- AI Agent: LangGraph stateful + caps + guardrails
- Agent caps: Iteration + Cost + Tool allowlist + Output validation
- Agent guardrails: Guardrails AI
- Durable execution: Temporal deterministic + replayable
- Workflow observability: Temporal Web UI + OpenTelemetry

**Quando aplica:**
- Long-running workflows (horas-dias-meses)
- Subscription billing / Onboarding / KYC/AML / Document review
- Compliance + audit trail mandatory
- Enterprise scale

**Tradeoffs:**
- Durability garantida.
- Workflow-as-code velocity.
- Operational complexity Temporal cluster.

---

### Arquetipo C — AWS Step Functions Serverless Cloud-Native

**Combinacao:**
- Categoria: + workflow engine serverless
- Engine workflow: AWS Step Functions
- Workflow as Code: DSL-first (ASL Amazon States Language)
- Coordenacao: orchestration central
- Politica retry: per-error-type ASL Retry construct
- HITL: no primeira classe (Wait for Token pattern)
- Cancelation: Step Functions Stop Execution
- Versioning: aliases + versions
- Backoff: Exponential + Jitter (ASL built-in)
- Compensating Transactions: sistemic via ASL Catch
- Workflow observability: Step Functions Execution History + X-Ray tracing
- Scheduler: AWS EventBridge Scheduler

**Quando aplica:**
- AWS serverless first
- Multi-service orchestration
- Cost-effective serverless

**Tradeoffs:**
- Serverless operacional.
- AWS lock-in.
- ASL aprendizado curva.

---

### Arquetipo D — Airflow Batch Data Pipelines

**Combinacao:**
- Categoria: + DAG engine para batch
- Pipeline DAG engine: Apache Airflow 2.x + Astronomer managed OR MWAA AWS OR Cloud Composer GCP
- Workflow as Code: Code-first (Python DAGs)
- Coordenacao: orchestration central
- DAG patterns: visualization + dependencies + retry + SLA monitoring + Dynamic DAGs
- Scheduler: Airflow Schedule (cron-based)
- Politica retry: exponential backoff per task
- HITL: integration via Airflow Sensors
- Activity heartbeat: opt-in long tasks
- Streaming orchestration: opt-in (Flink integration)

**Quando aplica:**
- ETL/ELT batch processing
- Data engineering teams
- Multi-step data pipelines

**Tradeoffs:**
- DAG ecosystem maturity.
- Python-focused.
- Schedule-based (vs event-driven).

---

### Arquetipo E — Argo Workflows Kubernetes-Native

**Combinacao:**
- Categoria: + workflow engine + DAG engine
- Engine workflow: Argo Workflows (CNCF)
- Kubernetes-native: sistemic (+ Argo Events + Tekton + Knative + KEDA)
- Workflow as Code: DSL-first (YAML)
- Coordenacao: orchestration central
- Politica retry: per-task retry strategy
- Versioning: Workflow template versioning
- DAG patterns: K8s-native + DAG visualization Argo UI

**Quando aplica:**
- Kubernetes-native infrastructure
- ML workflows (Kubeflow integration)
- CI/CD pipelines (Tekton)
- CNCF stack

**Tradeoffs:**
- K8s-native cloud-portable.
- YAML verbose.
- K8s operational expertise required.

---

### Arquetipo F — AI Agent Orchestration LangGraph

**Combinacao:**
- Agentes IA: primeira classe com contrato + observabilidade
- AI Agent orchestration: LangGraph (stateful agent workflows) OR AutoGen Microsoft (multi-agent) OR CrewAI (crew orchestration)
- Agent pattern: ReAct (Yao 2022) + Plan-and-Solve + Tree of Thoughts + Reflexion + Self-Consistency
- Agent caps: Iteration cap + Cost cap + Tool allowlist + Output validation schema
- Agent guardrails: NeMo Guardrails NVIDIA + Guardrails AI + LangChain Output Parsers + Pydantic AI
- Agent sandbox: sistemic em untrusted actions
- Workflow observability: LangSmith / Langfuse (cross lens-17)
- Backoff: Exponential + Jitter para LLM retries
- HITL: no primeira classe + escalation para low confidence
- DLQ: para LLM failures + replay

**Quando aplica:**
- AI-Native products
- Multi-agent systems
- Autonomous agents

**Tradeoffs:**
- Agent capability max.
- Cost runaway risk (mitigated com caps).
- Determinism via guardrails.

---

### Arquetipo G — Choreography Event-Driven Microservices

**Combinacao:**
- Categoria: + filas + workflow engine
- Coordenacao: choreography por eventos
- Saga style: Choreography-based event-driven
- Engine workflow: nao (events orchestrate)
- Message broker: Kafka primary
- Compensating Transactions: sistemic (compensating events)
- Process Manager: opt-in per Process Manager service
- Workflow observability: Distributed tracing OpenTelemetry mandatory
- Politica retry: per-service strategy
- Versioning: event schema versioning (cross lens-11)
- HITL: events trigger HITL workflow service
- Agentes IA: agents emit events

**Quando aplica:**
- Microservices event-first
- Decoupled organizations
- High autonomy per service

**Tradeoffs:**
- Service autonomy max.
- Audit trail via events.
- Observability complexity (distributed traces mandatory).

---

## Anti-padroes cruzados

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

### iPaaS mismatch

- **iPaaS para 1-2 integrations.** Overkill.
- **iPaaS sem governance.** Workflow sprawl.

### Cancelation mismatch

- **Cancelation sem compensation cascade.** Inconsistente.
- **Sem cancelation em long-running.** Stuck workflows.

---

## Heuristicas de calibracao

### Workflow Engine

- **Temporal default modern para long-running.**
- **AWS Step Functions em serverless AWS.**
- **Airflow em data pipelines.**
- **Argo Workflows em Kubernetes-native.**

### Saga

- **Orchestration em complex flows.**
- **Compensation explicit per step.**

### Job Queues

- **Sidekiq / Celery / BullMQ / Hangfire per language.**

### Idempotency

- **Sistemic em writes.**

### Backoff

- **Exponential + Decorrelated Jitter (AWS Builders Library).**

### HITL

- **First-class node + SLA + escalation.**

### AI Agents

- **LangGraph stateful + Caps + Guardrails sistemic.**

### Versioning

- **Workflow versioning sistemic em production.**

---

## Regras de combinacao invalida (R1-R20)

### R1 — Long-running em job queue
- **Padrao:** `workflow_duration > "hours" AND engine == "job_queue"`
- **Acao:** PAUSAR. Wrong tool. Use Temporal / Step Functions.

### R2 — Saga sem compensation
- **Padrao:** `saga_used == true AND compensation == "nao"`
- **Acao:** PAUSAR. State inconsistente em failure.

### R3 — Retry sem backoff
- **Padrao:** `retry_strategy == true AND backoff == "nao"`
- **Acao:** PAUSAR. Thundering herd.

### R4 — Backoff sem jitter
- **Padrao:** `backoff == "exponential" AND jitter == "nao"`
- **Acao:** AVISAR. Synchronized retries.

### R5 — Sem per-error-type strategy
- **Padrao:** `retry_used == true AND retry_strategy == "uniform"`
- **Acao:** AVISAR. All errors retry equally.

### R6 — Writes sem idempotency keys
- **Padrao:** `write_endpoints == true AND idempotency_keys == "nao"`
- **Acao:** PAUSAR. Duplicates.

### R7 — HITL via email apenas
- **Padrao:** `hitl_used == true AND hitl_pattern == "email_only"`
- **Acao:** AVISAR. Sem audit trail + sem SLA.

### R8 — Sem workflow versioning em production
- **Padrao:** `production == true AND workflow_versioning == "nao"`
- **Acao:** PAUSAR. Breaking changes em in-flight.

### R9 — Agent sem cap iteracoes
- **Padrao:** `agent_orchestrated == true AND iteration_cap == "nao"`
- **Acao:** PAUSAR. Runaway loops.

### R10 — Agent sem cap custo
- **Padrao:** `agent_orchestrated == true AND cost_cap == "nao"`
- **Acao:** PAUSAR. Bill surprises.

### R11 — Tool sem allowlist em agent
- **Padrao:** `agent_orchestrated == true AND tool_allowlist == "nao"`
- **Acao:** PAUSAR. Security risk.

### R12 — Workflow sem tracing
- **Padrao:** `workflow_production == true AND workflow_tracing == "nao"`
- **Acao:** AVISAR. Debug impossivel.

### R13 — Choreography em flow com audit mandatory
- **Padrao:** `saga_style == "choreography" AND audit_mandatory == true`
- **Acao:** AVISAR. Audit difficult.

### R14 — Cancelation sem compensation cascade
- **Padrao:** `cancelation_supported == true AND compensation_cascade == "nao"`
- **Acao:** AVISAR. Inconsistente.

### R15 — iPaaS para 1-2 integrations
- **Padrao:** `integration_count <= 2 AND ipaas_adopted == true`
- **Acao:** AVISAR. Overkill.

### R16 — Sem DLQ em production
- **Padrao:** `production == true AND dlq == "nao"`
- **Acao:** AVISAR. Lost messages.

### R17 — Sem agent sandbox em untrusted actions
- **Padrao:** `agent_untrusted_actions == true AND sandbox == "nao"`
- **Acao:** PAUSAR. Security risk.

### R18 — Sem HITL SLA em compliance flows
- **Padrao:** `compliance_flow == true AND hitl_used == true AND sla == "nao"`
- **Acao:** AVISAR. Compliance gap.

### R19 — Output sem validation em agent
- **Padrao:** `agent_orchestrated == true AND output_validation == "nao"`
- **Acao:** AVISAR. Garbage downstream.

### R20 — Sem retry budget em LLM workflows
- **Padrao:** `llm_workflows == true AND retry_budget == "nao"`
- **Acao:** AVISAR. Cost runaway.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-13-orchestration/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 13)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-13/`
- **Agente da lente:** `agents/modeling/wave-6/lens-13-orchestration.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross 22kB+). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=Sidekiq-Style Background Jobs Mainstream, B=Temporal Long-Running Workflows Enterprise, C=AWS Step Functions Serverless Cloud-Native, D=Airflow Batch Data Pipelines, E=Argo Workflows Kubernetes-Native, F=AI Agent Orchestration LangGraph, G=Choreography Event-Driven Microservices). 10 categorias anti-padroes cruzados. 8 categorias heuristicas. 20 regras invalidas R1-R20. |
