---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 17
lens_slug: "observability"
lens_name: "Modelagem de Observabilidade"
wave: 6
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 17: Modelagem de Observabilidade

**Companheiro:** `_core/MODELING_PORTAL/core/lens-17-observability/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 17). Arquetipos representam combinacoes coerentes. Decisoes sobre **4 pilares + OTel + SLO + RUM + Synthetic + AI Obs + Backends + Alerting + Incident Mgmt** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Pilares cobertos** | apenas logs / + metrics / + traces / + profiles + events (completo) / completo (logs + metricas + traces + profiles + events) |
| **Padrao instrumentation** | proprio / OpenTelemetry / vendor-specific (Datadog/New Relic agents) |
| **Estrategia coleta** | push agents / OpenTelemetry Collector / mistura |
| **SLIs/SLOs** | nao / SLOs internos / + por jornada critica com error budgets / + por tenant SaaS / internos |
| **Telemetria sintetica** | nao / probes em jornadas criticas / + todas + comparacao com RUM |
| **RUM** | nao / web apenas / + mobile + extension |
| **Observabilidade IA** | nao (sem IA) / tokens+latencia / completa (tokens + latencia + cadeia de tools + alucinacao + drift) |
| **Separacao tecnica vs negocio** | mesmo dashboard / separados por audience / + por tenant SaaS |
| **Politica anti-ruido** | sem disciplina / noise budget formal / on-call rotation com SLO alerta-para-acao |
| **Correlation cross-surface** | sem / opt-in / sistemic (cross lens-31) |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **OTel SDK adoption (v1.13.0+)** | nao / opt-in / sistemic com Auto-instrumentation |
| **OTel Collector deployment (v1.13.0+)** | none / Agent (per-host) / Gateway (centralized) / hybrid Agent+Gateway / Agent per-host / Gateway centralized |
| **OTLP transport (v1.13.0+)** | gRPC / HTTP |
| **Semantic Conventions v1.30+ (v1.13.0+)** | nao / partial / stable adoption |
| **Log backend (v1.13.0+)** | Loki Grafana / Vector Datadog / Fluent Bit CNCF / Fluentd / Logstash / Promtail / ELK / EFK / PLG / Splunk / Datadog Logs / Sumo Logic / New Relic Logs / Coralogix / ChaosSearch / nao / Loki Grafana + Promtail / Logstash Elastic / PLG stacks |
| **Log format (v1.13.0+)** | unstructured / JSON / MessagePack / Logfmt |
| **Log retention strategy (v1.13.0+)** | indefinida / Hot only / + Warm / + Cold tiered |
| **Log sampling (v1.13.0+)** | nao / opt-in / sistemic for high-volume |
| **PII redaction in logs (v1.13.0+)** | nao / opt-in / mandatory GDPR/CCPA |
| **Metrics backend (v1.13.0+)** | nao / Prometheus / VictoriaMetrics / Mimir Grafana / Thanos / OpenMetrics / StatsD / InfluxDB / TimescaleDB / Mimir Grafana multi-tenant / Thanos long-term / OpenMetrics standard |
| **Metric histogram strategy (v1.13.0+)** | none / Linear buckets / Exponential buckets |
| **PromQL recording rules (v1.13.0+)** | nao / opt-in / sistemic pre-aggregations |
| **Traces backend (v1.13.0+)** | nao / Jaeger CNCF / Tempo Grafana / Zipkin / AWS X-Ray / Datadog APM / New Relic Distributed Tracing / Honeycomb / Lightstep ServiceNow / Zipkin Twitter / Honeycomb high-cardinality / Lightstep ServiceNow Cloud Observability |
| **Trace sampling (v1.13.0+)** | none / Head-based / Tail-based / Adaptive |
| **W3C TraceContext propagation (v1.13.0+)** | nao / opt-in / sistemic (mandatory) / sistemic mandatory (traceparent + tracestate + Baggage) |
| **Trace Exemplars in metrics (v1.13.0+)** | nao / opt-in / sistemic |
| **Profiles backend (v1.13.0+)** | nao / Pyroscope Grafana / Parca Polar Signals / Polar Signals Cloud / py-spy / Async Profiler / perf / eBPF profiling / py-spy Python / perf Linux |
| **Continuous Profiling adoption (v1.13.0+)** | nao / opt-in / sistemic em latency-critical |
| **RUM product (v1.13.0+)** | nao / SpeedCurve / Calibre / Sentry Performance / New Relic Browser / Datadog RUM / Akamai mPulse / Catchpoint / Honeycomb Web Performance |
| **Session Replay (v1.13.0+)** | nao / Sentry Session Replay / LogRocket / FullStory / Hotjar Recordings / Smartlook / Datadog Session Replay |
| **Synthetic Monitoring product (v1.13.0+)** | nao / Datadog Synthetics / New Relic Synthetics / Checkly modern / Pingdom SolarWinds / Catchpoint enterprise / Grafana Synthetic Monitoring / WebPageTest / Lighthouse CI / Datadog Synthetics API+Browser / Status Cake / Uptrends / Site24x7 / WebPageTest open source / Lighthouse CI Google |
| **SLI/SLO platform (v1.13.0+)** | nao / Nobl9 / Squadcast SLO+incident / Sloth open source / Pyrra open source / OpenSLO spec / Nobl9 SLO platform / Sloth open source SLO generator / Pyrra open source SLO+monitoring |
| **SLI types tracked (v1.13.0+)** | none / Availability / + Latency / + Throughput / + Correctness / + Quality / + Durability / + Coverage / + Freshness (Google SRE 8 types) |
| **Error budget burn rate (v1.13.0+)** | nao / single rate / Multi-window multi-burn rate alerts (Google SRE Workbook) |
| **Error Budget policy enforcement (v1.13.0+)** | nao / opt-in / sistemic (freeze deploys when budget exhausted) |
| **Alerting platform (v1.13.0+)** | nao / PagerDuty / Opsgenie Atlassian / Splunk On-Call / Squadcast modern / GrafanaOnCall incident.io / Better Stack / xMatters / PagerDuty on-call leader / VictorOps now Splunk On-Call / GrafanaOnCall (now incident.io) / Better Stack formerly Better Uptime |
| **Status Page (v1.13.0+)** | nao / Statuspage.io Atlassian / Better Stack Status / Incident.io / Cachet open source |
| **Runbook automation (v1.13.0+)** | nao / opt-in / sistemic (Rundeck / Ansible playbooks) |
| **AI Observability platform (v1.13.0+)** | nao / LangSmith LangChain / Langfuse open source / Phoenix Arize OS / Helicone proxy / Pezzo OS LLM ops / PromptLayer / W&B Prompts / OpenLLMetry Traceloop OTel-based / TruLens / Galileo / Arize AI / WhyLabs OS / Aporia / Phoenix Arize OS LLM/ML / Helicone LLM observability proxy / TruLens LLM evals |
| **Token observability (v1.13.0+)** | nao / opt-in / sistemic (input/output/total + cost calc per model + per feature/tenant/persona) |
| **TTFT (Time to First Token) tracking (v1.13.0+)** | nao / opt-in / sistemic |
| **TPOT (Time per Output Token) tracking (v1.13.0+)** | nao / opt-in / sistemic |
| **Hallucination rate measurement (v1.13.0+)** | nao / opt-in vs ground truth / sistemic com evals |
| **Refusal/Abstention rate tracking (v1.13.0+)** | nao / opt-in / sistemic |
| **Toxicity/Sentiment scores (v1.13.0+)** | nao / opt-in / sistemic |
| **Eval pass rates tracking (v1.13.0+)** | nao / opt-in / sistemic |
| **AI Cost per outcome (v1.13.0+)** | nao / per conversation / + per successful outcome / + per tenant / + per feature |
| **Model drift detection (v1.13.0+)** | nao / opt-in / sistemic (distribution shift + performance drift + concept drift + feature drift) |
| **Logs+Metrics+Traces correlation (v1.13.0+)** | nao / Trace IDs in logs / + Trace exemplars in metrics / + Span IDs in logs (single-pane-of-glass) |
| **eBPF observability (v1.13.0+)** | nao / opt-in / Pixie New Relic / Cilium Tetragon / Falco CNCF / Inspektor Gadget / Cilium Tetragon security / Falco CNCF security / Inspektor Gadget eBPF tools |
| **Observability vendor architecture (v1.13.0+)** | Open Source Grafana stack (Grafana+Loki+Tempo+Mimir+Pyroscope+OTel) / Datadog all-in-one / New Relic all-in-one / Splunk Observability via SignalFx / Dynatrace AI-driven / AppDynamics Cisco / Sumo Logic cloud-native / Honeycomb high-cardinality / Elastic Observability / Chronosphere high-cardinality / Lightstep ServiceNow / Coralogix / Grafana Cloud managed / Lightstep ServiceNow Cloud Observability |
| **Dashboards separation (v1.13.0+)** | mesmo / Tecnica vs Negocio separados / + Per-tenant SaaS |
| **Post-mortem culture (v1.13.0+)** | none / opt-in / blameless retrospectives sistemic (Allspaw Etsy) |
| **Multi-cardinality DB choice (v1.13.0+)** | nao / Honeycomb / Chronosphere |
| **Tool invocation tracing (v1.13.0+)** | nao / opt-in / sistemic (Tool arguments + results + chain reconstruction + Function Calling traces) |
| **OpenLLMetry (Traceloop) adoption (v1.13.0+)** | nao / opt-in / sistemic (OpenTelemetry-based LLM observability) |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Sentry-Only Startup

**Combinacao:**
- Pilares: logs + metrics + traces basicos via Sentry
- Padrao instrumentation: Sentry SDK
- SLOs: nao
- Synthetic: nao
- RUM: Sentry Performance
- AI Obs: nao
- Separacao: mesmo dashboard
- Politica anti-ruido: sem
- Observability vendor: Sentry single

**Quando aplica:**
- MVP / Pre-PMF
- Single team
- Single product

**Tradeoffs:**
- Setup minimo.
- Sentry coverage limitada.
- Refactor inevitavel ao crescer.

---

### Arquetipo B — Datadog All-in-One Mainstream

**Combinacao:**
- Pilares: completo (logs + metrics + traces + profiles + events) via Datadog
- Padrao instrumentation: Datadog Agent + OTel SDK
- OTel Collector: hybrid
- OTLP transport: gRPC
- Semantic Conventions: stable adoption
- Logs: Datadog Logs + JSON
- PII redaction: mandatory
- Metrics: Datadog Metrics + Prometheus integration
- Traces: Datadog APM + W3C TraceContext
- Trace sampling: Tail-based
- Profiles: Datadog Profiler
- RUM: Datadog RUM
- Session Replay: Datadog Session Replay
- Synthetic: Datadog Synthetics
- SLI/SLO: Datadog SLOs (built-in)
- Error budget burn rate: Multi-window multi-burn rate
- Error Budget policy: opt-in
- Alerting: Datadog Monitors + PagerDuty
- Status Page: Statuspage.io
- AI Observability: opt-in (Datadog LLM Observability emerging)
- Token observability: opt-in
- Dashboards separation: Tecnica vs Negocio
- Post-mortem: blameless opt-in
- Observability vendor: Datadog all-in-one

**Quando aplica:**
- B2B SaaS mainstream
- 50-500 engineers
- Compliance moderada

**Tradeoffs:**
- Operational simplicity (single vendor).
- Cost considerations.
- Vendor lock-in.

---

### Arquetipo C — Grafana OSS Stack Enterprise

**Combinacao:**
- Pilares: completo via Grafana stack
- Padrao instrumentation: OpenTelemetry vendor-neutral
- OTel Collector: Gateway sistemic
- OTLP transport: gRPC + HTTP fallback
- Semantic Conventions: stable adoption sistemic
- Logs backend: Loki + Promtail
- Log format: JSON + structured
- Log retention: Hot + Warm + Cold tiered
- PII redaction: mandatory
- Metrics backend: Mimir multi-tenant + Thanos long-term
- PromQL recording rules: sistemic
- Traces backend: Tempo
- Trace sampling: Tail-based sistemic
- Trace Exemplars: sistemic em metrics
- Profiles backend: Pyroscope continuous
- Continuous Profiling: sistemic em latency-critical
- RUM: Grafana Cloud Frontend Observability OR Sentry
- Synthetic: Grafana Synthetic Monitoring
- SLI/SLO: OpenSLO spec + Sloth OR Pyrra
- SLI types: 8 types tracked
- Error budget burn rate: Multi-window multi-burn rate
- Error Budget policy: sistemic (freeze deploys)
- Alerting: Grafana Alerting + PagerDuty + GrafanaOnCall (incident.io)
- Status Page: Incident.io
- Runbook automation: Ansible playbooks
- AI Observability: OpenLLMetry Traceloop OTel-based
- Logs+Metrics+Traces correlation: sistemic (Trace IDs in logs + Exemplars + Single-pane-of-glass)
- eBPF observability: Cilium Tetragon + Falco
- Observability vendor: Open Source Grafana stack
- Dashboards separation: Tecnica + Negocio + Per-tenant SaaS
- Post-mortem: blameless sistemic

**Quando aplica:**
- Enterprise large-scale
- Cost-conscious enterprise
- Cloud-native expertise
- Vendor-neutral mandatory

**Tradeoffs:**
- Operational complexity (multi-component).
- Cost optimization (no vendor margin).
- Vendor-neutral (portable).

---

### Arquetipo D — AI-Native LLM Observability Heavy

**Combinacao:**
- Pilares: completo + AI-specific layer
- Padrao instrumentation: OpenTelemetry + OpenLLMetry
- AI Observability platform: LangSmith OR Langfuse + Phoenix Arize
- Token observability: sistemic (input/output/total + cost per model + per feature/tenant)
- TTFT tracking: sistemic
- TPOT tracking: sistemic
- Hallucination rate: sistemic vs ground truth
- Refusal/Abstention rate: sistemic
- Toxicity/Sentiment scores: sistemic
- Eval pass rates: sistemic em production
- AI Cost per outcome: per conversation + per successful outcome + per tenant + per feature
- Model drift detection: sistemic
- Tool tracing: invocation + arguments + results + chain reconstruction
- Synthetic: AI-specific probes
- SLOs: AI quality SLOs + latency SLOs + cost SLOs
- Alerting: AI-specific alerts (hallucination spike / cost runaway / latency degradation)
- Dashboards: AI-specific dashboards
- Observability vendor: LangSmith + Sentry hybrid

**Quando aplica:**
- AI-Native products
- Agent platforms
- LLM-heavy products

**Tradeoffs:**
- AI quality observability mandatory.
- Cost tracking critical.
- Eval-driven engineering.

---

### Arquetipo E — SLO-Driven Reliability Culture

**Combinacao:**
- SLI/SLO: sistemic per jornada critica + per tenant SaaS
- SLI types: 8 types tracked (Google SRE)
- Error budget burn rate: Multi-window multi-burn rate alerts
- Error Budget policy: sistemic enforcement (freeze deploys)
- SLO platform: Nobl9 OR Sloth
- OpenSLO spec adoption: sistemic
- Synthetic: probes em todas jornadas + comparacao RUM
- Post-mortem: blameless sistemic
- Runbook automation: sistemic
- Alerting: SLO-based alerts (burn rate) + noise budget formal
- DORA Metrics: tracked per team

**Quando aplica:**
- Reliability mandatory (financial / healthcare / infra)
- SRE team established
- Mature engineering culture

**Tradeoffs:**
- Reliability investment alto.
- Cultural shift requires.
- Velocity tradeoff explicit (error budgets).

---

### Arquetipo F — Multi-Vendor Best-of-Breed

**Combinacao:**
- Logs: Splunk OR Sumo Logic
- Metrics: Prometheus + Mimir
- Traces: Honeycomb (high-cardinality)
- Profiles: Pyroscope
- RUM: Sentry Performance + Datadog RUM
- Synthetic: Checkly OR Datadog Synthetics
- AI Obs: LangSmith + Langfuse
- Alerting: PagerDuty
- Padrao instrumentation: OpenTelemetry vendor-neutral
- OTel Collector: Gateway centralized + multi-exporter
- Correlation: OTel TraceContext cross-vendor

**Quando aplica:**
- Enterprise multi-team
- Best-of-breed mindset
- OTel maturity

**Tradeoffs:**
- Best capability per tool.
- Operational complexity (multiple vendors).
- Integration overhead.

---

### Arquetipo G — Splunk/Dynatrace Enterprise Compliance

**Combinacao:**
- Pilares: completo via Splunk Observability OR Dynatrace
- Padrao instrumentation: vendor-specific agents + OTel
- Logs: Splunk + PII redaction sistemic
- Log retention: Hot + Warm + Cold + Compliance (7+ years)
- Metrics: Splunk Observability via SignalFx OR Dynatrace
- Traces: Splunk APM OR Dynatrace
- Profiles: Dynatrace Continuous Profiling
- RUM: Dynatrace RUM
- Synthetic: Dynatrace Synthetic
- SLI/SLO: Dynatrace SLOs OR Nobl9
- Alerting: Dynatrace Davis AI OR Splunk Alerts + PagerDuty
- AI Observability: AI Insights (Dynatrace) OR custom
- Audit logs: sistemic (cross lens-20)
- Compliance: SOC2 / HIPAA / FedRAMP
- Observability vendor: Splunk OR Dynatrace enterprise

**Quando aplica:**
- Enterprise heavily regulated
- Banking / Healthcare / Gov
- Compliance audit mandatory

**Tradeoffs:**
- Compliance coverage.
- Enterprise vendor cost.
- Vendor lock-in significant.

---

## Anti-padroes cruzados

### Pilares mismatch

- **Apenas logs em production critical.** Metrics + traces gaps.
- **Sem profiles em latency-critical.** Bottlenecks invisible.
- **Sem events em product analytics.** Cross-correlation impossivel.

### OTel mismatch

- **Padrao proprietary em multi-vendor strategy.** Vendor lock-in.
- **OTel sem Collector em scale.** Operational burden.

### Logs mismatch

- **Logs unstructured em production.** Search caro.
- **PII em logs sem redaction.** GDPR violation.
- **Log retention indefinida.** Cost explosion.

### Metrics mismatch

- **Cardinality explosion em high-traffic.** Cost.
- **Sem recording rules em hot dashboards.** Slow.

### Traces mismatch

- **Sem W3C TraceContext propagation.** Broken cross-service.
- **Head-based sampling em low-volume errors.** Errors missed.

### RUM mismatch

- **Sem RUM em production web.** Performance invisible.
- **RUM sem PII considerations.** GDPR risk.

### Synthetic mismatch

- **Synthetic apenas em landing.** Critical journeys missed.

### SLO mismatch

- **SLOs cosmeticos sem error budgets.** No teeth.
- **Error budget policy sem enforcement.** Cultural failure.

### Alerting mismatch

- **Alertas sem noise budget.** Alert fatigue.
- **Alertas em metric thresholds sem SLO basis.** Wrong basis.

### AI Observability mismatch

- **AI production sem token observability.** Cost surprises.
- **Sem hallucination rate measurement.** Quality drift.
- **Tool tracing ausente em agents.** Debug impossivel.

---

## Heuristicas de calibracao

### OpenTelemetry

- **OTel + Collector default modern.**
- **Vendor-neutral mindset.**

### Logging

- **Structured JSON sistemic.**
- **PII redaction mandatory.**

### Metrics

- **Prometheus + Mimir long-term.**

### Traces

- **Tail-based sampling em high-traffic.**

### SLO

- **OpenSLO spec.**
- **Multi-window multi-burn rate alerts.**

### Alerting

- **Noise budget formal.**

### AI

- **LangSmith / Langfuse em LLM apps.**
- **Token observability sistemic.**

---

## Regras de combinacao invalida (R1-R20)

### R1 — Apenas logs em production critical
- **Padrao:** `production_critical == true AND pilares == "logs_only"`
- **Acao:** AVISAR. Metrics + traces gaps.

### R2 — Padrao proprietary em multi-vendor strategy
- **Padrao:** `multi_vendor_strategy == true AND padrao_instrumentation == "proprietary"`
- **Acao:** AVISAR. Vendor lock-in. Use OpenTelemetry.

### R3 — Logs unstructured em production
- **Padrao:** `production == true AND log_format == "unstructured"`
- **Acao:** AVISAR. Search caro.

### R4 — PII em logs sem redaction
- **Padrao:** `pii_in_logs == true AND pii_redaction == "nao"`
- **Acao:** PAUSAR. GDPR violation.

### R5 — Sem W3C TraceContext em microservices
- **Padrao:** `microservices == true AND w3c_tracecontext == "nao"`
- **Acao:** PAUSAR. Broken cross-service traces.

### R6 — SLOs sem error budgets
- **Padrao:** `slo_adopted == true AND error_budget == "nao"`
- **Acao:** AVISAR. Cosmetic.

### R7 — Error budget policy sem enforcement
- **Padrao:** `error_budget == true AND policy_enforcement == "nao"`
- **Acao:** AVISAR. Cultural failure. No teeth.

### R8 — Alertas sem noise budget
- **Padrao:** `alerts_count > 50 AND noise_budget == "nao"`
- **Acao:** PAUSAR. Alert fatigue.

### R9 — AI production sem token observability
- **Padrao:** `ai_production == true AND token_observability == "nao"`
- **Acao:** PAUSAR. Cost surprises.

### R10 — AI production sem hallucination rate
- **Padrao:** `ai_production == true AND hallucination_rate == "nao"`
- **Acao:** AVISAR. Quality drift.

### R11 — Tool tracing ausente em agents
- **Padrao:** `ai_agents == true AND tool_tracing == "nao"`
- **Acao:** PAUSAR. Debug impossivel.

### R12 — Sem RUM em production web
- **Padrao:** `production_web == true AND rum == "nao"`
- **Acao:** AVISAR. Performance invisible.

### R13 — Synthetic apenas em landing
- **Padrao:** `critical_journeys_count > 3 AND synthetic_coverage == "landing_only"`
- **Acao:** AVISAR. Critical journeys missed.

### R14 — Sem profiles em latency-critical
- **Padrao:** `latency_critical == true AND profiles == "nao"`
- **Acao:** AVISAR. Bottlenecks invisible.

### R15 — Head-based sampling em low-volume errors
- **Padrao:** `error_volume_low == true AND trace_sampling == "head_based"`
- **Acao:** AVISAR. Errors missed.

### R16 — Cardinality explosion em metrics
- **Padrao:** `metric_cardinality > 1000000`
- **Acao:** AVISAR. Cost.

### R17 — Sem Logs+Metrics+Traces correlation
- **Padrao:** `pilares_completos == true AND correlation == "nao"`
- **Acao:** AVISAR. Single-pane-of-glass miss.

### R18 — Dashboards tecnico+negocio misturados
- **Padrao:** `audiences == "multiple" AND dashboards_separation == "mesmo"`
- **Acao:** AVISAR. Audiences confused.

### R19 — Post-mortem nao blameless
- **Padrao:** `incidents_count > 0 AND postmortem_culture == "blame"`
- **Acao:** PAUSAR. Cultural failure.

### R20 — Log retention indefinida em scale
- **Padrao:** `log_volume_high == true AND log_retention == "indefinida"`
- **Acao:** AVISAR. Cost explosion.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-17-observability/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 17)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-17/`
- **Agente da lente:** `agents/modeling/wave-6/lens-17-observability.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross 22kB+). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=Sentry-Only Startup, B=Datadog All-in-One Mainstream, C=Grafana OSS Stack Enterprise, D=AI-Native LLM Observability Heavy, E=SLO-Driven Reliability Culture, F=Multi-Vendor Best-of-Breed, G=Splunk/Dynatrace Enterprise Compliance). 10 categorias anti-padroes cruzados. 7 categorias heuristicas. 20 regras invalidas R1-R20. |
