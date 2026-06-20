---
type: lens_portal_taxonomy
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

# Portal Taxonomico — Lente 17: Modelagem de Observabilidade

**Tipo:** Documento canonico de lente.
**Consumidor primario:** agente `lens-17-observability`.
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-17-observability/axis-cross.md`.

---

## Filosofia

Esta lente modela **logs estruturados + metricas + traces distribuidos + profiles** (os **4 pilares da observabilidade moderna**), eventos analiticos, auditoria, correlation IDs cruzando sistemas, **SLIs/SLOs/SLAs**, alertas com politicas anti-ruido (noise budget), dashboards separando observabilidade tecnica de observabilidade de negocio, debugging operacional e visibilidade do sistema em producao.

**OpenTelemetry como padrao instrumentation vendor-neutral.** Traces + metricas + logs correlacionados por trace/span ID + semantic conventions compartilhadas. Reduz lock-in a provedores especificos de observabilidade e alinha com lens-23 (Plataforma).

**Telemetria Sintetica vs RUM (Real User Monitoring):**
- **Sintetica:** probes que executam jornadas criticas continuamente de localizacoes diversas, expondo degradacao antes que usuario real sofra.
- **RUM:** captura de metricas reais do navegador/dispositivo do usuario — Core Web Vitals, errors, performance, geografia.
- **Complementares** — respondem perguntas diferentes.

**SLIs / SLOs / Error Budgets canonical:**
- Cada SLO consome **orcamento de erro** num periodo (99,9% mes = ~43 min degradacao aceita).
- Esgotar orcamento **bloqueia deploys de risco** em favor de estabilizacao.
- Tensao saudavel entre **velocidade e confiabilidade**.

**Observabilidade especifica de IA (classe propria):**
- Consumo de tokens (input/output) por request, feature, tenant
- Latencia do modelo vs latencia da aplicacao
- Taxa de erro do modelo (timeouts, rate limits, content filters)
- Traces da cadeia de ferramentas (qual tool, argumentos, ordem, resultado)
- Taxa de alucinacao medida contra ground truth quando disponivel
- Taxa de recusa/abstencao
- Cost per conversation / cost per successful outcome
- Drift do modelo ao longo do tempo

**Observabilidade Tecnica vs Negocio:**
- **Tecnica:** latencia, erro, saturacao, saude de dependencias — **o que SRE precisa ver**.
- **Negocio:** conversao, receita, ativacao, engajamento, saude por tenant — **o que produto e operacao precisa ver**.
- **Audiences distintas com dashboards proprios** apesar de compartilharem mesma infra.

**Alimenta:** lens-20 (Governance — auditoria + forense), incident response.

**Posicao na Pipeline:**
- **Onda:** 6 (Orchestration + Observability + Harness AI)
- **Predecessoras:** Lente 22 (Systems — topology informa metricas), Lente 11 (Events — event tracing), Lente 14 (Coupling — Circuit Breaker metrics)
- **Sucessoras:** Lente 20 (Governance — audit), Lente 25 (Release Engineering — DORA metrics), Lente 30 (Support — incident response)
- **Fase 2 pos-Stack Gate:** Sim — Observability backend choice + RUM product + SLO platform sao stack-specific.

---

## Metodos e frameworks aplicaveis

### OpenTelemetry foundational

- **OpenTelemetry (CNCF, 2019).** Vendor-neutral observability standard.
- **Foundational paper.** OpenCensus + OpenTracing merge.
- **OpenTelemetry Collector.** Receivers / Processors / Exporters architecture.
- **OTLP (OpenTelemetry Protocol).** gRPC / HTTP transports.
- **OpenTelemetry SDKs.** Python / Java / Node.js / .NET / Go / Ruby / Rust / PHP / Swift / Erlang.
- **Auto-instrumentation libraries.** Per-language.
- **Manual instrumentation.** Custom spans + metrics + logs.
- **Semantic Conventions (stable v1.30+ 2024).** Standard attributes.
- **Resource attributes.** Service name / version / environment.
- **Spans + Span Events + Span Links.** Trace structure.
- **Metric Instruments.** Counter / UpDownCounter / Histogram / Gauge / ObservableCounter / ObservableUpDownCounter / ObservableGauge.
- **Log SDK API.** Structured logs API.
- **Context propagation.** W3C TraceContext + Baggage.

### Logging deep

- **Structured Logging.** JSON / MessagePack / Logfmt formats.
- **Log Levels.** TRACE / DEBUG / INFO / WARN / ERROR / FATAL.
- **Log Aggregation.**
  - **Loki (Grafana).** Promtail-collected.
  - **Vector (Datadog).** High-performance.
  - **Fluent Bit / Fluentd (CNCF).**
  - **Logstash (Elastic).**
  - **Promtail.** Loki agent.
- **Log Stacks:**
  - **ELK.** Elasticsearch + Logstash + Kibana.
  - **EFK.** Elasticsearch + Fluentd + Kibana.
  - **PLG.** Promtail + Loki + Grafana.
- **Commercial Log Platforms.**
  - **Splunk.** Industry leader.
  - **Datadog Logs.**
  - **Sumo Logic.**
  - **New Relic Logs.**
  - **Coralogix.**
  - **ChaosSearch.**
- **Log retention strategies.** Hot / Warm / Cold + lifecycle policies.
- **Log sampling.** Reduce volume + cost.
- **PII redaction in logs.** GDPR + CCPA compliance (cross lens-28).

### Metrics deep

- **Prometheus (CNCF).** Foundational time-series DB.
- **VictoriaMetrics.** Prometheus-compatible high-performance.
- **Mimir (Grafana).** Multi-tenant Prometheus.
- **Thanos.** Long-term Prometheus storage.
- **Cortex (now merged into Mimir).**
- **OpenMetrics.** Prometheus exposition format standard.
- **StatsD.** Push-based metrics protocol.
- **Graphite.** Legacy time-series.
- **InfluxDB.** Time-series purpose-built.
- **TimescaleDB.** Postgres-based TS.
- **Metric types.** Counter / Gauge / Histogram / Summary.
- **Histogram patterns.** Linear buckets / Exponential buckets.
- **PromQL.** Query language.
- **Recording rules.** Pre-aggregations.
- **Exemplars.** Link metrics to traces.

### Traces deep

- **Distributed Tracing.** Cross-service tracing.
- **W3C TraceContext spec.** traceparent + tracestate + Baggage headers.
- **Jaeger (CNCF, Uber origin).** Open source tracing.
- **Tempo (Grafana).** Tracing backend.
- **Zipkin (Twitter origin).** Original distributed tracing.
- **AWS X-Ray.** Managed AWS.
- **Datadog APM.** Commercial.
- **New Relic Distributed Tracing.**
- **Honeycomb.** High-cardinality observability.
- **Lightstep (now ServiceNow Cloud Observability).**
- **Sampling strategies.** Head-based / Tail-based / Adaptive.
- **Trace Exemplars.** Link metrics to traces.

### Profiles deep

- **Continuous Profiling.** Always-on profiling.
- **Pyroscope (Grafana).** Continuous profiling.
- **Parca (Polar Signals).** Continuous profiling.
- **Polar Signals Cloud.** Managed Parca.
- **py-spy.** Python profiler.
- **Async Profiler.** Java profiler.
- **perf.** Linux profiler.
- **eBPF profiling.** Modern kernel-level.
- **Profile formats.** pprof (Go) / DWARF.
- **OpenTelemetry Profiles.** Emerging signal (CNCF).

### RUM (Real User Monitoring)

- **RUM products.**
  - **SpeedCurve.** Performance analytics.
  - **Calibre.** Performance monitoring.
  - **Sentry Performance.** Error + perf.
  - **New Relic Browser.**
  - **Datadog RUM.** Enterprise.
  - **Akamai mPulse.**
  - **Catchpoint.** Enterprise synthetic + RUM.
  - **Honeycomb Web Performance.**
- **Core Web Vitals tracking.** LCP / INP (replaced FID Mar 2024) / CLS (cross lens-5).
- **Web Vitals JS library (Google).**
- **User Session Replay.**
  - **Sentry Session Replay.**
  - **LogRocket.**
  - **FullStory.**
  - **Hotjar Recordings.**
  - **Smartlook.**
  - **Datadog Session Replay.**
- **Heatmaps.** Hotjar / Microsoft Clarity / Mouseflow.

### Synthetic Monitoring deep

- **Datadog Synthetics.** API + Browser tests.
- **New Relic Synthetics.**
- **Checkly.** Modern synthetic.
- **Pingdom (SolarWinds).** Foundational.
- **Catchpoint.** Enterprise.
- **Grafana Synthetic Monitoring (Grafana Cloud).**
- **Status Cake.**
- **Uptrends.**
- **Site24x7.**
- **WebPageTest.** Open source web perf.
- **Lighthouse CI.** Google performance.

### SLI / SLO / SLA frameworks

- **Site Reliability Engineering (Google).** Foundational 2016 book (Beyer-Jones-Petoff-Murphy).
- **The Site Reliability Workbook (Google).** 2018 follow-up.
- **Implementing Service Level Objectives (Alex Hidalgo, 2020).** SLO practitioners guide.
- **Seeking SRE (David Blank-Edelman, 2018).** Multi-author.
- **SLI/SLO platforms.**
  - **Nobl9.** SLO platform.
  - **Squadcast.** SLO + incident.
  - **Sloth.** Open source SLO generator.
  - **Pyrra.** Open source SLO + monitoring.
- **OpenSLO spec.** Standard SLO format.
- **SLI types (Google SRE).** Availability / Latency / Throughput / Correctness / Quality / Durability / Coverage / Freshness.
- **Error Budget Burn Rate.** Multi-window multi-burn rate alerts (Google SRE Workbook chapter).
- **Error Budget Policies.** When budget exhausted: freeze deploys.

### Alerting deep

- **PagerDuty.** On-call leader.
- **Opsgenie (Atlassian).** Alternative.
- **VictorOps (now Splunk On-Call).**
- **Squadcast.** Modern incident.
- **GrafanaOnCall (now incident.io).**
- **Better Stack (formerly Better Uptime).**
- **xMatters.**
- **Alert fatigue patterns.** Noise budgets / Smart routing / Deduplication.
- **Alert escalation policies.** Primary / Secondary / Manager.
- **Alert routing.** Service + severity-based.

### Incident Management

- **Incident Response (Google SRE).** Roles + Communication patterns.
- **Roles.** Incident Commander / Communications Lead / Operations Lead / Subject Matter Experts.
- **Post-mortems / Retrospectives.** Blameless culture.
- **Blameless Post-mortems (John Allspaw, Etsy).**
- **Status Pages.**
  - **Statuspage.io (Atlassian).**
  - **Better Stack Status.**
  - **Incident.io.**
  - **Cachet (open source).**
- **Runbooks.** Documented procedures.
- **Runbook automation.** Rundeck / Ansible playbooks.

### AI Observability deep (cross lens-21)

- **LangSmith (LangChain).** Tracing + evals for LLM apps.
- **Langfuse.** Open source LLM observability.
- **Phoenix (Arize).** Open source LLM/ML observability.
- **Helicone.** LLM observability proxy.
- **Pezzo.** Open source LLM ops.
- **PromptLayer.** Prompt observability.
- **Weights & Biases Prompts.** W&B for LLMs.
- **OpenLLMetry (Traceloop).** OpenTelemetry-based LLM observability.
- **TruLens.** LLM evals + observability.
- **Galileo.** LLM observability platform.
- **Arize AI.** ML observability.
- **WhyLabs.** ML observability open source.
- **Aporia.** ML observability.

### Token Observability

- **Input tokens / Output tokens / Total tokens per request.**
- **Token cost calculation per model.**
- **Token usage per feature / per tenant / per persona.**
- **Token leakage detection in prompts.**

### Latency Observability (AI)

- **Time to First Token (TTFT).**
- **Time per Output Token (TPOT).**
- **Total request latency.**
- **Model latency vs application latency separation.**

### AI Tool Tracing

- **Tool invocation traces.**
- **Tool arguments + results.**
- **Tool chain reconstruction.**
- **Function Calling traces.**

### AI Quality Metrics

- **Hallucination rate (vs ground truth).**
- **Refusal rate / Abstention rate.**
- **Toxicity scores.**
- **Sentiment scores.**
- **Eval pass rates.**
- **Drift detection.**

### AI Cost Observability

- **Cost per conversation.**
- **Cost per successful outcome.**
- **Cost per tenant.**
- **Cost per feature.**

### Model Drift Detection

- **Distribution shift detection.**
- **Performance drift over time.**
- **Concept drift.**
- **Feature drift.**

### Logs + Metrics + Traces Correlation

- **Trace exemplars in metrics.**
- **Trace IDs in logs.**
- **Span IDs in logs.**
- **Correlated dashboards.**
- **Single-pane-of-glass observability.**

### eBPF Observability

- **eBPF.** Modern Linux kernel observability.
- **Pixie (New Relic).** eBPF-based observability.
- **Cilium Tetragon.** eBPF security.
- **Falco (CNCF).** eBPF security.
- **Inspektor Gadget.** eBPF tools collection.

### Observability Backends comparison

- **Open Source Stack.** Grafana + Loki + Tempo + Mimir + Pyroscope + OpenTelemetry.
- **Datadog.** All-in-one commercial.
- **New Relic.** All-in-one commercial.
- **Splunk.** Enterprise (also Splunk Observability via SignalFx).
- **Dynatrace.** Enterprise AI-driven.
- **AppDynamics (Cisco).** Enterprise APM.
- **Sumo Logic.** Cloud-native.
- **Honeycomb.** High-cardinality.
- **Elastic Observability.**
- **Chronosphere.** High-cardinality.
- **Lightstep / ServiceNow Cloud Observability.**
- **Coralogix.**
- **Grafana Cloud.** Managed Grafana stack.

### Events Analytics (cross lens-26)

- **AWS EventBridge.**
- **Segment.**
- **Snowplow.**
- **RudderStack.**
- **PostHog.**

### Correlation IDs Standards

- **W3C Trace Context.** traceparent + tracestate.
- **Baggage.** Cross-cutting attributes.
- **Custom Correlation IDs.** X-Request-ID / X-Correlation-ID headers.
- **B3 Propagation (Zipkin legacy).**

### DORA Metrics (cross lens-25 + lens-27)

- **Deployment Frequency.**
- **Lead Time for Changes.**
- **Mean Time to Restore (MTTR).**
- **Change Failure Rate.**
- **Accelerate book (Forsgren-Humble-Kim 2018).**

---

## Vocabulario canonico

### 4 Pilares

- **Logs Estruturados / Metricas / Traces Distribuidos / Profiles.**

### OpenTelemetry

- **OTel SDK / OTel Collector / OTLP gRPC+HTTP / OTel Semantic Conventions stable v1.30+.**
- **Auto-instrumentation / Manual instrumentation.**
- **Spans / Span Events / Span Links.**
- **Metric Instruments (Counter / UpDownCounter / Histogram / Gauge / Observable variants).**
- **Log SDK API.**
- **W3C TraceContext + Baggage.**

### Logging

- **Structured Logging JSON/MessagePack/Logfmt.**
- **Log Aggregation (Loki / Vector / Fluent Bit / Fluentd / Logstash / Promtail).**
- **Log Stacks (ELK / EFK / PLG).**
- **Commercial Log Platforms (Splunk / Datadog / Sumo Logic / New Relic Logs / Coralogix / ChaosSearch).**
- **Log retention (Hot/Warm/Cold).**
- **Log sampling.**
- **PII redaction.**

### Metrics

- **Prometheus / VictoriaMetrics / Mimir / Thanos / OpenMetrics / StatsD / Graphite / InfluxDB / TimescaleDB.**
- **Counter / Gauge / Histogram / Summary.**
- **PromQL / Recording rules / Exemplars.**

### Traces

- **W3C TraceContext / traceparent / tracestate / Baggage / B3.**
- **Jaeger / Tempo / Zipkin / AWS X-Ray / Datadog APM / New Relic Distributed Tracing / Honeycomb / Lightstep ServiceNow.**
- **Sampling (Head-based / Tail-based / Adaptive).**
- **Trace Exemplars.**

### Profiles

- **Continuous Profiling / Pyroscope / Parca / Polar Signals / py-spy / Async Profiler / perf / eBPF profiling.**

### RUM

- **SpeedCurve / Calibre / Sentry Performance / New Relic Browser / Datadog RUM / Akamai mPulse / Catchpoint / Honeycomb Web Performance.**
- **Core Web Vitals (LCP/INP/CLS).**
- **Session Replay (Sentry / LogRocket / FullStory / Hotjar / Smartlook / Datadog Session Replay).**

### Synthetic

- **Datadog Synthetics / New Relic Synthetics / Checkly / Pingdom / Catchpoint / Grafana Synthetic / WebPageTest / Lighthouse CI.**

### SLI / SLO

- **SRE Google book 2016 / SRE Workbook 2018 / Implementing SLOs Hidalgo 2020.**
- **Nobl9 / Squadcast / Sloth / Pyrra.**
- **OpenSLO spec.**
- **SLI types (Availability / Latency / Throughput / Correctness / Quality / Durability / Coverage / Freshness).**
- **Error Budget Burn Rate / Multi-window multi-burn rate alerts.**
- **Error Budget Policies.**

### Alerting

- **PagerDuty / Opsgenie / Splunk On-Call / Squadcast / GrafanaOnCall (incident.io) / Better Stack / xMatters.**
- **Noise budgets / Smart routing / Deduplication.**

### Incident Management

- **Incident Response (Google SRE) roles (Incident Commander / Comms Lead / Ops Lead / SMEs).**
- **Blameless Post-mortems (Allspaw Etsy).**
- **Status Pages (Statuspage.io / Better Stack / Incident.io / Cachet).**
- **Runbooks + Runbook automation (Rundeck / Ansible).**

### AI Observability

- **LangSmith / Langfuse / Phoenix Arize / Helicone / Pezzo / PromptLayer / W&B Prompts / OpenLLMetry Traceloop / TruLens / Galileo / Arize AI / WhyLabs / Aporia.**

### Token + Latency AI

- **Input tokens / Output tokens / Total tokens.**
- **Time to First Token (TTFT) / Time per Output Token (TPOT) / Total latency.**
- **Model vs application latency separation.**

### AI Tool Tracing

- **Tool invocation traces / arguments + results / chain reconstruction / Function Calling traces.**

### AI Quality

- **Hallucination rate / Refusal rate / Abstention rate / Toxicity / Sentiment / Eval pass rates.**

### AI Cost

- **Cost per conversation / per successful outcome / per tenant / per feature.**

### Model Drift

- **Distribution shift / Performance drift / Concept drift / Feature drift.**

### Correlation

- **Trace exemplars in metrics / Trace IDs in logs / Span IDs in logs / Single-pane-of-glass.**

### eBPF

- **eBPF / Pixie New Relic / Cilium Tetragon / Falco CNCF / Inspektor Gadget.**

### Backends

- **Open Source (Grafana + Loki + Tempo + Mimir + Pyroscope + OTel) / Datadog / New Relic / Splunk / Dynatrace / AppDynamics / Sumo Logic / Honeycomb / Elastic / Chronosphere / Lightstep ServiceNow / Coralogix / Grafana Cloud.**

### DORA Metrics

- **Deployment Frequency / Lead Time / MTTR / Change Failure Rate.**

### Anti-padroes nomeados

- **Logs sem structured format.** Search caro.
- **Metrics sem semantic conventions.** Inconsistent.
- **Traces sem context propagation.** Broken traces.
- **SLOs sem error budgets.** Cosmetic.
- **Alertas sem noise budget.** Alert fatigue.
- **AI sem token observability.** Cost surprises.
- **Dashboards misturando tecnica + negocio.** Audiences confused.

---

## Praticas recomendadas

### OpenTelemetry

- **OTel SDK + Collector default modern.**
- **OTLP gRPC default protocol.**
- **Semantic Conventions stable v1.30+ adoption.**
- **Auto-instrumentation primeiro + custom para business-specific.**

### Logging

- **Structured Logging JSON sistemic.**
- **PII redaction em logs mandatory (GDPR/CCPA).**
- **Log retention Hot/Warm/Cold tiered.**
- **Loki em open source / Datadog em commercial.**

### Metrics

- **Prometheus + OpenMetrics standard.**
- **Mimir / Thanos para long-term storage.**
- **Histogram exponential buckets em high-cardinality.**
- **Recording rules para pre-aggregations.**

### Traces

- **Jaeger OR Tempo open source.**
- **W3C TraceContext propagation mandatory.**
- **Tail-based sampling em high-traffic.**
- **Trace Exemplars conectando metrics + traces.**

### Profiles

- **Continuous Profiling (Pyroscope / Parca) em latency-critical.**
- **eBPF profiling em modern Linux.**

### RUM + Synthetic

- **RUM em production web mandatory (Core Web Vitals).**
- **Synthetic em critical journeys + comparison com RUM.**
- **Session Replay em UX debugging.**

### SLO

- **OpenSLO spec adoption.**
- **Multi-window multi-burn rate alerts.**
- **Error budget policy enforcing freezes.**

### Alerting

- **Noise budget formal.**
- **PagerDuty OR Opsgenie em on-call.**
- **Alert routing + escalation policies.**

### Incident Management

- **Blameless post-mortems.**
- **Runbook automation.**
- **Status page publico (Statuspage.io / Incident.io).**

### AI Observability

- **LangSmith / Langfuse em LLM apps.**
- **Token observability sistemic em production.**
- **Hallucination rate measurement vs ground truth.**
- **Cost per outcome tracking.**

---

## Anti-padroes

### Logs mismatch

- **Logs sem structured format.** Search caro.
- **Logs com PII sem redaction.** GDPR violation.
- **Log retention indefinida.** Cost explosion.

### Metrics mismatch

- **Metrics sem semantic conventions.** Inconsistent.
- **Cardinality explosion.** Storage caro.
- **Sem recording rules em hot queries.** Slow dashboards.

### Traces mismatch

- **Traces sem context propagation.** Broken.
- **Head-based sampling em low-volume errors.** Errors missed.
- **Sem trace exemplars.** Metrics-traces disconnected.

### Profiles mismatch

- **Profiling em sampling-based apenas.** Miss rare events.

### RUM mismatch

- **RUM sem privacy considerations.** PII leakage.
- **Sem Core Web Vitals tracking.** SEO penalty + UX miss.

### Synthetic mismatch

- **Synthetic apenas em landing page.** Critical journeys missed.

### SLO mismatch

- **SLOs sem error budgets.** Cosmetic.
- **Sem error budget policy.** No teeth.
- **SLI types nao alinhados com user impact.** Wrong measurement.

### Alerting mismatch

- **Alertas sem noise budget.** Alert fatigue.
- **Sem escalation policy.** Missed incidents.
- **Alertas em metrics sem SLO basis.** Wrong threshold.

### AI Observability mismatch

- **AI sem token observability.** Cost surprises.
- **Sem hallucination rate measurement.** Quality drift.
- **Tool tracing ausente em agents.** Debug impossivel.

### Backend mismatch

- **All-in-one commercial sem cost awareness.** Lock-in + cost.
- **Open source stack sem operational capacity.** Maintenance burden.

---

## Gatilhos de deteccao

### Explicita

- **OpenTelemetry:** "OpenTelemetry", "OTel", "OTLP", "OTel Collector", "Semantic Conventions", "traceparent", "tracestate", "Baggage", "W3C TraceContext".
- **Logging:** "Structured Logging", "Loki", "Vector", "Fluent Bit", "Fluentd", "Logstash", "Promtail", "ELK", "EFK", "PLG", "Splunk", "Sumo Logic", "Coralogix".
- **Metrics:** "Prometheus", "VictoriaMetrics", "Mimir", "Thanos", "OpenMetrics", "StatsD", "Graphite", "InfluxDB", "TimescaleDB", "PromQL", "Recording rules", "Exemplars".
- **Traces:** "Jaeger", "Tempo", "Zipkin", "AWS X-Ray", "Datadog APM", "New Relic Distributed Tracing", "Honeycomb", "Lightstep", "ServiceNow Cloud Observability".
- **Profiles:** "Continuous Profiling", "Pyroscope", "Parca", "Polar Signals", "py-spy", "Async Profiler", "perf", "eBPF profiling".
- **RUM:** "SpeedCurve", "Calibre", "Sentry Performance", "New Relic Browser", "Datadog RUM", "Akamai mPulse", "Catchpoint".
- **Session Replay:** "Sentry Session Replay", "LogRocket", "FullStory", "Hotjar", "Smartlook", "Datadog Session Replay".
- **Synthetic:** "Datadog Synthetics", "New Relic Synthetics", "Checkly", "Pingdom", "Grafana Synthetic", "WebPageTest", "Lighthouse CI".
- **SLO:** "SRE Google", "Site Reliability Engineering", "Beyer", "SLO", "Error Budget", "Burn Rate", "Multi-window multi-burn rate", "OpenSLO", "Nobl9", "Squadcast", "Sloth", "Pyrra", "Implementing SLOs Hidalgo".
- **Alerting:** "PagerDuty", "Opsgenie", "Splunk On-Call", "Squadcast", "GrafanaOnCall", "incident.io", "Better Stack", "xMatters", "noise budget", "alert fatigue".
- **Incident:** "Blameless Post-mortems", "Allspaw", "Incident Commander", "Status Pages", "Statuspage.io", "Cachet", "Runbook".
- **AI Observability:** "LangSmith", "Langfuse", "Phoenix Arize", "Helicone", "Pezzo", "PromptLayer", "W&B Prompts", "OpenLLMetry", "Traceloop", "TruLens", "Galileo", "Arize AI", "WhyLabs", "Aporia".
- **AI metrics:** "TTFT", "Time to First Token", "TPOT", "Time per Output Token", "hallucination rate", "refusal rate", "cost per outcome", "model drift".
- **eBPF:** "eBPF", "Pixie", "Cilium Tetragon", "Falco", "Inspektor Gadget".
- **Backends:** "Datadog", "New Relic", "Splunk", "Dynatrace", "AppDynamics", "Sumo Logic", "Honeycomb", "Elastic Observability", "Chronosphere", "Grafana Cloud".
- **DORA:** "DORA Metrics", "Lead Time", "Deployment Frequency", "MTTR", "Change Failure Rate", "Accelerate book".

### Implicita

- **Briefing menciona "monitoring":** OpenTelemetry + 4 pillars.
- **Briefing menciona "SLO" / "uptime":** SLI/SLO/Error Budget.
- **Briefing menciona "alertas":** PagerDuty + noise budget.
- **Briefing menciona "AI" / "LLM":** AI Observability + token + hallucination.
- **Briefing menciona "performance":** RUM + Synthetic + Core Web Vitals.
- **Briefing menciona "debug":** Distributed Tracing + Trace IDs in logs.
- **Briefing menciona "compliance":** PII redaction + audit logs.

---

## Heuristicas finais

### OpenTelemetry

- **OTel SDK + Collector default modern.**
- **Vendor-neutral mindset.**

### Logging

- **Structured JSON sistemic.**
- **PII redaction mandatory.**
- **Loki OS / Datadog commercial.**

### Metrics

- **Prometheus + Mimir/Thanos para long-term.**
- **Exemplars conectando metrics + traces.**

### Traces

- **Tail-based sampling em high-traffic.**
- **W3C TraceContext mandatory.**

### Profiles

- **Continuous (Pyroscope/Parca) em latency-critical.**

### RUM + Synthetic

- **RUM em production web.**
- **Synthetic em critical journeys.**

### SLO

- **OpenSLO spec.**
- **Multi-window multi-burn rate alerts.**

### Alerting

- **Noise budget formal.**

### Incident

- **Blameless post-mortems.**

### AI

- **LangSmith / Langfuse em LLM apps.**
- **Token observability sistemic.**

---

## Conexao com lentes irmas

### Upstream

- **Lente 22 — Systems.** Topology → metrics structure. **Termos:** Service topology.
- **Lente 11 — Events.** Event tracing. **Termos:** Correlation ID, Causation ID.
- **Lente 14 — Coupling.** Circuit Breaker metrics. **Termos:** Circuit Breaker, Bulkhead.
- **Lente 4 — Behavior.** OpenTelemetry traceparent mandate. **Termos:** Correlation, OpenTelemetry.

### Downstream

- **Lente 20 — Governance.** Audit + forense. **Termos:** Audit log, Forensics.
- **Lente 25 — Release Engineering.** DORA Metrics. **Termos:** Lead Time, MTTR.
- **Lente 30 — Support.** Incident response. **Termos:** Status page, Runbook.
- **Lente 21 — Harness AI.** AI observability. **Termos:** LangSmith, Token tracking.
- **Lente 19 — Cost.** Cost per query/inference. **Termos:** Cost per outcome.
- **Lente 23 — Platform.** Infra metrics. **Termos:** Resource utilization.
- **Lente 27 — Teams.** DORA per team. **Termos:** DORA.

### Irmas Onda 6

- **Lente 13 — Orchestration** (`lens-13-orchestration`)
- **Lente 21 — Harness AI** (`lens-21-harness`)

### Vocabulario compartilhado

- **OpenTelemetry / traceparent / Correlation ID** — lens-11 (events), lens-4 (behavior), lens-17 (canonical). Convencao: canonical aqui.
- **SLI / SLO / Error Budget** — lens-17 (canonical), lens-25 (release gates), lens-22 (architecture). Convencao: canonical aqui.
- **Core Web Vitals (LCP/INP/CLS)** — lens-5 (UX metric), lens-17 (observability), lens-25 (release gates). Convencao: declared em lens-5; impl aqui.
- **Distributed Tracing** — lens-17 (canonical), lens-11 (event tracing), lens-12 (integration). Convencao: canonical aqui.
- **DORA Metrics** — lens-25 (canonical Release Eng), lens-27 (per team), lens-17 (observability). Convencao: canonical em lens-25.
- **Blameless Post-mortems** — lens-17 (incident mgmt), lens-30 (support). Convencao: canonical aqui.
- **AI Observability (LangSmith / Token tracking / Hallucination rate)** — lens-17 (canonical), lens-21 (Harness AI). Convencao: canonical aqui.
- **Profiling (Pyroscope / Parca)** — lens-17 (canonical), lens-23 (platform). Convencao: canonical aqui.
- **RUM (SpeedCurve / Datadog RUM)** — lens-5 (UX metric), lens-17 (observability), lens-31 (per surface). Convencao: declared em lens-5; impl aqui.
- **Synthetic Monitoring** — lens-17 (canonical), lens-25 (release validation). Convencao: canonical aqui.

### Anti-padroes de fronteira

- **Modelar incident response cultura aqui.** Pertence a lens-30.
- **Modelar release gates aqui.** Pertence a lens-25.
- **Modelar AI orchestration aqui.** Pertence a lens-21.
- **Modelar audit policy aqui.** Pertence a lens-20.

---

## Limites

- **Incident response cultura** — lens-30.
- **Release gates + DORA** — lens-25.
- **AI orchestration** — lens-21.
- **Audit policy** — lens-20.
- **Cost per inference** — lens-19.
- **Stack Observability backend choice** — Stack Gate.
- **Stack SLO platform choice** — Stack Gate.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-17-observability/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 17)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-17/`
- **Agente da lente:** `agents/modeling/wave-6/lens-17-observability.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa partindo do framework canonical (taxonomy 32kB+). Termos taxonomicos canonicos em ingles. ~150 termos + 90 metodos/frameworks (OpenTelemetry CNCF 2019 + OTel Collector Receivers/Processors/Exporters + OTLP gRPC+HTTP + SDKs Python/Java/Node.js/.NET/Go/Ruby/Rust/PHP + Auto-instrumentation + Manual instrumentation + Semantic Conventions stable v1.30+ + Resource attributes + Spans+Span Events+Span Links + Metric Instruments Counter/UpDownCounter/Histogram/Gauge/Observable variants + Log SDK API + Context propagation W3C TraceContext+Baggage, Structured Logging JSON/MessagePack/Logfmt + Log Levels TRACE/DEBUG/INFO/WARN/ERROR/FATAL + Loki Grafana+Vector Datadog+Fluent Bit CNCF+Fluentd+Logstash Elastic+Promtail + ELK+EFK+PLG stacks + Splunk+Datadog+Sumo Logic+New Relic Logs+Coralogix+ChaosSearch + Log retention Hot/Warm/Cold + Log sampling + PII redaction GDPR/CCPA, Prometheus CNCF + VictoriaMetrics + Mimir Grafana + Thanos + Cortex now Mimir + OpenMetrics + StatsD + Graphite + InfluxDB + TimescaleDB + Counter/Gauge/Histogram/Summary + Linear/Exponential buckets + PromQL + Recording rules + Exemplars, W3C TraceContext spec + traceparent+tracestate+Baggage headers + Jaeger CNCF Uber + Tempo Grafana + Zipkin Twitter + AWS X-Ray + Datadog APM + New Relic Distributed Tracing + Honeycomb high-cardinality + Lightstep ServiceNow + Head-based/Tail-based/Adaptive sampling + Trace Exemplars, Continuous Profiling + Pyroscope Grafana + Parca Polar Signals + Polar Signals Cloud + py-spy Python + Async Profiler Java + perf Linux + eBPF profiling + pprof Go + DWARF + OpenTelemetry Profiles emerging, RUM SpeedCurve+Calibre+Sentry Performance+New Relic Browser+Datadog RUM+Akamai mPulse+Catchpoint+Honeycomb Web Performance + Core Web Vitals LCP/INP/CLS + Web Vitals JS library Google + Session Replay Sentry+LogRocket+FullStory+Hotjar+Smartlook+Datadog Session Replay + Heatmaps Hotjar+Microsoft Clarity+Mouseflow, Synthetic Datadog Synthetics+New Relic Synthetics+Checkly+Pingdom SolarWinds+Catchpoint+Grafana Synthetic Monitoring+Status Cake+Uptrends+Site24x7+WebPageTest+Lighthouse CI, Site Reliability Engineering Google 2016 Beyer-Jones-Petoff-Murphy + SRE Workbook 2018 + Implementing SLOs Hidalgo 2020 + Seeking SRE Blank-Edelman 2018 + Nobl9 SLO platform + Squadcast SLO+incident + Sloth open source SLO generator + Pyrra open source SLO+monitoring + OpenSLO spec + SLI types Availability/Latency/Throughput/Correctness/Quality/Durability/Coverage/Freshness + Error Budget Burn Rate Multi-window Multi-burn rate alerts + Error Budget Policies, Alerting PagerDuty leader+Opsgenie Atlassian+VictorOps Splunk On-Call+Squadcast modern+GrafanaOnCall incident.io+Better Stack formerly Better Uptime+xMatters + Noise budgets+Smart routing+Deduplication + Alert escalation Primary/Secondary/Manager, Incident Management Google SRE roles Incident Commander+Comms Lead+Ops Lead+SMEs + Blameless Post-mortems Allspaw Etsy + Status Pages Statuspage.io Atlassian+Better Stack Status+Incident.io+Cachet open source + Runbooks + Runbook automation Rundeck+Ansible playbooks, AI Observability LangSmith LangChain tracing+evals + Langfuse open source + Phoenix Arize OS LLM/ML obs + Helicone LLM observability proxy + Pezzo open source LLM ops + PromptLayer + W&B Prompts + OpenLLMetry Traceloop OTel-based + TruLens + Galileo + Arize AI ML obs + WhyLabs OS ML obs + Aporia ML obs, Token observability Input/Output/Total tokens + cost calc per model + per feature/tenant/persona + Token leakage detection, Latency AI TTFT Time to First Token + TPOT Time per Output Token + Total latency + Model vs application separation, AI Tool tracing invocation+arguments+results+chain reconstruction+Function Calling traces, AI Quality hallucination rate vs ground truth+refusal rate+abstention rate+toxicity+sentiment+eval pass rates+drift detection, AI Cost per conversation+per successful outcome+per tenant+per feature, Model Drift distribution shift+performance drift+concept drift+feature drift, Correlation Trace exemplars in metrics+Trace IDs in logs+Span IDs in logs+Single-pane-of-glass observability, eBPF Pixie New Relic+Cilium Tetragon security+Falco CNCF security+Inspektor Gadget eBPF tools, Observability Backends comparison Open source Grafana+Loki+Tempo+Mimir+Pyroscope+OTel stack OR Datadog all-in-one OR New Relic all-in-one OR Splunk enterprise+Observability via SignalFx OR Dynatrace AI-driven OR AppDynamics Cisco OR Sumo Logic cloud-native OR Honeycomb high-cardinality OR Elastic OR Chronosphere high-cardinality OR Lightstep ServiceNow OR Coralogix OR Grafana Cloud managed, Events Analytics AWS EventBridge+Segment+Snowplow+RudderStack+PostHog, Correlation IDs W3C Trace Context+Baggage+Custom X-Request-ID+X-Correlation-ID+B3 Propagation Zipkin legacy, DORA Metrics Deployment Frequency+Lead Time for Changes+MTTR+Change Failure Rate+Accelerate Forsgren-Humble-Kim 2018). 19 praticas + 18 anti-padroes + 9 categorias heuristicas + 7 lentes downstream + 10 termos compartilhados + 4 anti-padroes de fronteira + 7 limites. |
