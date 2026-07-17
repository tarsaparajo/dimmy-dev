---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 19
lens_slug: "cost"
lens_name: "Modelagem de Custo e Unit Economics"
wave: 7
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 19: Modelagem de Custo e Unit Economics

**Companheiro:** `_core/MODELING_PORTAL/core/lens-19-cost/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 19). Arquetipos representam combinacoes coerentes. Decisoes sobre **FinOps Maturity + Unit Economics + Tagging + AI Cost + Budgets + Margin + UX×Custo + Superficie + Reserved/Spot + Anomaly + CAC/LTV + GreenOps** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Granularidade unit economics** | custo total / por request / por tenant / por feature / por jornada / por jornada de usuario |
| **Postura FinOps** | sem / showback informal / chargeback / sem disciplina |
| **Tagging atribuicao** | sem / ambiente / bounded context / + feature + tenant |
| **Postura custo IA** | nao tratado / agregado / por tenant+feature / + caps automaticos |
| **Politica orcamento** | sem budgets / mensais / + alertas 50/80/100% / + kill switches / por mes / + kill switches automaticos |
| **Modelagem margem** | nao / por plano / por tenant / + feature |
| **Trade-off UX × custo** | nao / decisoes grandes / instrumentado por feature / nao considerado |
| **Custo por superficie** | cross lens-31 |
| **Postura sobre custo de IA** | nao tratado / monitorado em agregado / por tenant + feature / + caps automaticos por categoria (liga com Lente 16) |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **FinOps maturity (v1.13.0+)** | nao / Crawl visibility / Walk optimize / Run continuous improvement (FinOps Foundation maturity model) |
| **FinOps tool (v1.13.0+)** | nao / Vantage modern / CloudHealth VMware enterprise / Cloudability Apptio / CloudZero engineering-centric / Kubecost OS K8s / OpenCost CNCF / Spot.io NetApp rightsizing / Cast.ai K8s / Densify multi-cloud / Anodot ML anomaly / Harness Cloud Cost Management / FinOut modern / Zesty Spot+Reserved automation |
| **Cloud cost data source (v1.13.0+)** | nao / AWS Cost Explorer + CUR Cost and Usage Report / GCP Cloud Billing + BigQuery export / Azure Cost Management + Power BI / Kubernetes resource requests+limits Kubecost basis |
| **Reserved capacity strategy (v1.13.0+)** | nao / AWS Reserved Instances 1y+3y standard+convertible / AWS Savings Plans Compute+EC2 Instance / GCP Committed Use Discounts 1y+3y resource+spend-based / Azure Reserved VM Instances + Savings Plans / ProsperOps automation / Spot.io reserved+spot blend |
| **Spot adoption (v1.13.0+)** | nao / AWS Spot up to 90% interruptible / Spot Fleet diversification / GCP Preemptible+Spot VMs up to 91% / Azure Spot VMs / Karpenter K8s autoscaler spot / Spot.io algorithmic orchestration / Zesty automation |
| **Rightsizing tool (v1.13.0+)** | nao / AWS Compute Optimizer ML-driven / AWS Cost Explorer Rightsizing / GCP Recommender / Azure Advisor / Cast.ai K8s rightsizing automation / Densify multi-cloud |
| **AI cost tracking granularity (cross lens-21) (v1.13.0+)** | nao / per-request / per-token input+output / per-model / per-feature / per-tenant / per-conversation / per-outcome successful task |
| **AI provider pricing API (v1.13.0+)** | nao / OpenAI Usage API / Anthropic Usage API / Google Gemini billing GCP integrated / Cohere usage / Together AI usage open model hosting / Replicate usage per-second / Together AI usage |
| **AI cost observability platform (cross lens-17+21) (v1.13.0+)** | nao / Helicone LLM observability+cost / Langfuse OS LLM tracing+cost / LangSmith LangChain integrated / OpenLLMetry Traceloop OTel-based / PromptLayer prompt cost tracking / Pezzo OS LLM ops |
| **AI cost optimization technique (v1.13.0+)** | nao / Model routing cheap-first fallback expensive cascade / Prompt caching Anthropic 90% input cost reduction OR OpenAI Prompt Caching / Context compression Summarization+pruning+LLMLingua / Batching multiple requests single call / Embeddings caching / Semantic caching Redis Semantic Cache+GPTCache / Token budget management per-conversation+per-user / Streaming partial outputs / Smaller models Llama 3 8B classification vs GPT-4 / Self-hosted LLMs at scale vLLM ROI |
| **Budget alerts platform (v1.13.0+)** | nao / AWS Budgets thresholds / GCP Budget Alerts / Azure Budgets / Kubecost Budgets K8s namespace / Custom Prometheus alerts threshold-based |
| **Anomaly detection tool (v1.13.0+)** | nao / AWS Cost Anomaly Detection ML-driven / GCP Cost Anomaly / Anodot ML anomaly platform / Densify multi-cloud anomaly / CloudZero anomaly |
| **Carbon-aware FinOps GreenOps (v1.13.0+)** | nao / Cloud Carbon Footprint Thoughtworks OS / GreenPixie carbon-aware cost / Green Software Foundation GSF Linux Foundation / Google Carbon-Aware SDK / AWS Carbon Footprint Tool / Azure Sustainability Calculator |
| **Margin analysis dimensions (v1.13.0+)** | nao / per-plan Starter+Pro+Enterprise / per-tenant per-customer B2B SaaS critical / per-feature feature-level profitability / per-region / per-segment SMB+Mid-Market+Enterprise |
| **Cost-aware design patterns (v1.13.0+)** | nao / Caching CDN+browser+app+DB query cache / Pagination vs unbounded list / Lazy loading defer expensive / Pre-aggregation materialized views+summary tables / Batching API calls reduce round-trips / Compression gzip+brotli+zstd / Image optimization WebP+AVIF+responsive / Edge computing reduce egress+latency |
| **Egress cost mitigation (v1.13.0+)** | nao / Cloudflare R2 zero-egress S3-compatible / AWS PrivateLink avoid public egress / CloudFront caching reduce origin egress / Multi-CDN cost arbitrage+redundancy / Regional caches reduce inter-region traffic |
| **Storage tier strategy (v1.13.0+)** | nao / AWS S3 Standard+Intelligent-Tiering+Standard-IA+One Zone-IA+Glacier Instant+Glacier Flexible+Glacier Deep Archive / Azure Hot+Cool+Cold+Archive / GCP Standard+Nearline+Coldline+Archive / Lifecycle policies automatic transition |
| **Database cost optimization (v1.13.0+)** | nao / Read replicas vs caching tradeoff / Index optimization reduce IOPS / Connection pooling PgBouncer+RDS Proxy / Query optimization EXPLAIN+slow query log / Materialized views pre-aggregation / Aurora Serverless v2 auto-pause+scale / Neon Serverless scale-to-zero / DynamoDB on-demand vs provisioned tradeoff |
| **Kill switches cost (cross lens-16) (v1.13.0+)** | nao / API rate limiting per tenant / LLM cost caps per session / Token budget limits per user / Auto-disable on budget threshold / Graceful degradation fallback cheaper UX |
| **CAC tracking (cross lens-24) (v1.13.0+)** | nao / per-channel / per-segment SMB+Mid-Market+Enterprise / + LTV calculation / + payback period tracking |
| **LTV tracking (cross lens-24) (v1.13.0+)** | nao / cohort-based / + retention curves / + churn rate decomposition |
| **LTV:CAC ratio target (v1.13.0+)** | nao tracked / 1:1 unprofitable ANTI / 3:1 healthy SaaS target / 5+:1 underinvesting growth |
| **Payback period target (v1.13.0+)** | nao / > 24 months unhealthy / 12-24 months acceptable / < 12 months healthy SaaS |
| **COGS components (v1.13.0+)** | nao / Infrastructure / + Third-party APIs / + Support / + AI inference cost (cross lens-21) / + Customer success / + Hosting commissions cross lens-31 |
| **Gross margin target SaaS (v1.13.0+)** | < 60% concerning / 60-70% acceptable / 70-85% healthy SaaS target / 85%+ exceptional |
| **Contribution margin per tenant (v1.13.0+)** | nao / opt-in / sistemic em B2B SaaS / + per-tenant P&L review cycles |
| **Unit cost trajectory tracking (v1.13.0+)** | nao / opt-in / sistemic (cost-per-unit at 10+100+1000+10000 tenants benchmarking scale economics) |
| **Cost-aware SLO definition (cross lens-17) (v1.13.0+)** | nao / opt-in / sistemic (SLO calibrated by cost 99.99% vs 99.9% 10x cost) |
| **GreenOps adoption (v1.13.0+)** | nao / opt-in carbon-aware regions / sistemic carbon budget+green workload scheduling |
| **Tag governance enforcement (v1.13.0+)** | nao / AWS Tag Policies / AWS Config Rules tagging / GCP Organization Policy / Tagging mandatory at provisioning Terraform+Pulumi enforce |
| **Mandatory tags (v1.13.0+)** | nenhum ANTI / Environment / + Owner+Team / + BoundedContext / + Tenant / + Feature / + CostCenter chargeback |
| **Showback vs Chargeback maturity (v1.13.0+)** | sem disciplina / showback informal ad-hoc reports / showback formal monthly cycles+dashboards per team / chargeback P&L allocation per team budget |
| **Pricing intelligence cross lens-24 (v1.13.0+)** | nao / pricing tiers calibration / + feature gating cost analysis / + bundling strategy economics |
| **Customer success cost (v1.13.0+)** | nao / per-segment / + per-tier (high-touch vs low-touch CS) / + per-tier high-touch vs low-touch CS |
| **Third-party API cost tracking (v1.13.0+)** | nao / per-vendor / per-feature / + per-tenant attribution |
| **Hosting commissions cost cross lens-31 (v1.13.0+)** | nao / Apple App Store 15-30% / Google Play 15-30% / WordPress.org free / Chrome Web Store $5 dev fee / desktop installer signing fees |
| **Spot adoption strategy (v1.13.0+)** | nao / AWS Spot up to 90% interruptible / Spot Fleet diversification / GCP Preemptible+Spot VMs up to 91% / Azure Spot VMs / Karpenter K8s autoscaler spot / Spot.io algorithmic orchestration / Zesty automation |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Eixos novos v1.53.0+

Ate v1.52.0 esta lente permanecia agnostica (sem Fase 2) e entregava modelagem qualitativa — nenhum substrato com numeros reais de unit economics, nenhuma entrada fiscal, nenhum hand-off computado a Lente 24. Estes eixos operacionalizam uma **fase 2 leve opcional** (pos-Stack Gate, opt-in) que produz o substrato de precificacao real, e introduzem os impostos como entrada — sempre declarados pelo operador, nunca inferidos. Plataformas com infra AWS usam o AWS Pricing MCP para os numeros reais; caso contrario, web_search nas paginas de pricing do provedor.

| Eixo | Opcoes | Nota |
|------|--------|------|
| **Tax/fiscal inputs posture (v1.53.0+)** | nao considerado / carga tributaria efetiva declarada pelo operador (agregada) / por jurisdicao declarada pelo operador com human-gate | o plugin NUNCA infere aliquota — input humano obrigatorio; consumido pela fase 2 leve como `tax_inputs` para a margem liquida de imposto |
| **Pricing substrate delivery (v1.53.0+)** | qualitativo apenas (Fase 1 agnostica) / fase 2 leve com numeros reais do provedor (tabela cost-per-user + acao + AI-credit por cenario, COGS, margem) + hand-off pricing_inputs a Lente 24 | operacionaliza a "fase 2 leve" doutrinaria (stack-gate + phase-2-orchestrator) como opt-in; fora do conjunto obrigatorio de 15 lentes de Fase 2; nao seta `phase_2_completed`; output em `lens-19-cost.phase-2.md` |

## Arquetipos canonicos

### Arquetipo A — Solo Dev Predictable Pricing PaaS

**Combinacao:**
- Granularidade unit economics: custo total apenas
- Postura FinOps: sem disciplina (small scope)
- Tagging atribuicao: sem (single environment)
- Postura custo IA: nao tratado OR agregado simples
- Politica orcamento: sem budgets formais
- Modelagem margem: nao (pre-revenue)
- Trade-off UX × custo: nao considerado
- FinOps maturity: nao (pre-Crawl)
- FinOps tool: Vercel/Netlify built-in cost dashboard
- Cloud cost data source: PaaS billing UI
- Reserved capacity: nao (PaaS pricing)
- Spot adoption: nao (PaaS)
- AI cost tracking: per-request agregado se LLM usado
- Budget alerts: PaaS alerts opt-in
- Storage tier: PaaS managed
- LTV:CAC: nao tracked (pre-monetization)
- Showback vs Chargeback: nao
- Tagging: nao

**Quando aplica:**
- Solo dev / hobby projects
- MVP early stage
- Cost predictable PaaS pricing

**Tradeoffs:**
- Operational simplicity maxima.
- Limited scalability cost-wise.
- Unit economics blind.

---

### Arquetipo B — Startup Showback FinOps Basic (Series A-B)

**Combinacao:**
- Granularidade unit economics: custo por request + custo por tenant baseline
- Postura FinOps: showback informal monthly review
- Tagging atribuicao: ambiente + bounded context
- Postura custo IA: monitorado agregado per-feature
- Politica orcamento: budgets mensais + alertas 50/80/100%
- Modelagem margem: por plano baseline
- Trade-off UX × custo: considerado em decisoes grandes
- FinOps maturity: Crawl (visibility)
- FinOps tool: Vantage modern OR AWS Cost Explorer native
- Cloud cost data source: AWS Cost Explorer + CUR
- Reserved capacity strategy: AWS Reserved Instances + Savings Plans 30%
- Spot adoption: opt-in AWS Spot em batch workloads
- Rightsizing tool: AWS Compute Optimizer baseline
- AI cost tracking granularity: per-feature + per-model
- AI provider pricing API: OpenAI Usage API + Anthropic Usage API
- AI cost observability platform: Langfuse OS
- AI cost optimization technique: Model routing cheap-first + Prompt caching opt-in
- Budget alerts platform: AWS Budgets thresholds
- Anomaly detection tool: AWS Cost Anomaly Detection native
- Margin analysis dimensions: per-plan
- Cost-aware design patterns: Caching CDN + Pagination + Compression baseline
- Storage tier strategy: S3 Intelligent-Tiering + Lifecycle policies
- Kill switches cost: API rate limiting per tenant + LLM caps opt-in
- CAC tracking: per-channel
- LTV tracking: cohort-based
- LTV:CAC ratio target: 3:1 healthy SaaS target
- Payback period target: 12-24 months acceptable
- COGS components: Infrastructure + Third-party APIs + Support + AI inference
- Gross margin target SaaS: 70-85% healthy target
- Tag governance enforcement: Tagging mandatory at provisioning Terraform
- Mandatory tags: Environment + Owner + BoundedContext
- Showback vs Chargeback maturity: showback formal monthly cycles

**Quando aplica:**
- Series A-B SaaS startup
- $10K-50K/month cloud spend
- 5-30 engineers

**Tradeoffs:**
- Discipline iniciada.
- Unit economics visibility.
- Investment proporcional ao stage.

---

### Arquetipo C — B2B SaaS Chargeback Mature FinOps

**Combinacao:**
- Granularidade unit economics: custo por tenant + custo por feature
- Postura FinOps: chargeback formal P&L allocation
- Tagging atribuicao: ambiente + bounded context + feature + tenant + CostCenter
- Postura custo IA: por tenant + feature + caps automaticos
- Politica orcamento: budgets + alertas + kill switches automaticos
- Modelagem margem: por tenant + feature
- Trade-off UX × custo: instrumentado por feature
- FinOps maturity: Run (continuous improvement)
- FinOps tool: CloudZero engineering-centric OR Vantage + Kubecost K8s
- Cloud cost data source: AWS Cost Explorer + CUR + GCP Cloud Billing + BigQuery export multi-cloud
- Reserved capacity strategy: AWS Savings Plans heavy + Reserved Instances baseline 50%
- Spot adoption: Karpenter K8s autoscaler spot 60-70% stateless
- Rightsizing tool: Cast.ai K8s + AWS Compute Optimizer + Spot.io
- AI cost tracking granularity: per-tenant + per-feature + per-conversation + per-outcome
- AI provider pricing API: OpenAI + Anthropic + Google Gemini multi
- AI cost observability platform: Helicone + Langfuse dual
- AI cost optimization technique: Model routing cascade + Prompt caching Anthropic + Context compression + Semantic caching GPTCache + Token budget management sistemic + Smaller models
- Budget alerts platform: AWS Budgets + GCP Budget Alerts + Kubecost Budgets
- Anomaly detection tool: AWS Cost Anomaly Detection + Anodot ML
- Margin analysis dimensions: per-plan + per-tenant + per-feature + per-segment
- Cost-aware design patterns: completo (Caching + Pagination + Lazy loading + Pre-aggregation + Batching + Compression + Image optimization + Edge computing)
- Egress cost mitigation: Cloudflare R2 zero-egress + CloudFront caching + Regional caches
- Storage tier strategy: S3 Intelligent-Tiering + Glacier + Lifecycle policies completo
- Database cost optimization: Aurora Serverless v2 + Connection pooling RDS Proxy + Read replicas + Materialized views
- Kill switches cost: completo (API rate + LLM caps + Token budget + Auto-disable + Graceful degradation)
- CAC tracking: per-channel + per-segment + LTV calculation + payback period
- LTV tracking: cohort-based + retention curves + churn rate decomposition
- LTV:CAC ratio target: 3:1 healthy
- Payback period target: < 12 months healthy
- COGS components: Infrastructure + Third-party APIs + Support + AI inference + Customer success
- Gross margin target SaaS: 80-85% mature target
- Contribution margin per tenant: sistemic + per-tenant P&L review cycles
- Unit cost trajectory tracking: sistemic
- Cost-aware SLO definition: sistemic
- Tag governance enforcement: AWS Tag Policies + Config Rules + Terraform enforce
- Mandatory tags: completo (Environment + Owner + BoundedContext + Tenant + Feature + CostCenter)
- Showback vs Chargeback maturity: chargeback P&L allocation per team

**Quando aplica:**
- Mid-late stage B2B SaaS ($50M+ ARR)
- Multi-team org > 50 engineers
- Mature FinOps culture

**Tradeoffs:**
- Discipline maxima.
- Investment platform engineering significativo.
- ROI claro em economies of scale.

---

### Arquetipo D — AI-Heavy Cost-Optimized Multi-Model Routing

**Combinacao:**
- Granularidade unit economics: custo por outcome + custo por conversation
- Postura FinOps: showback formal
- Tagging atribuicao: + feature + tenant
- Postura custo IA: por tenant + feature + caps automaticos + per-conversation budget
- Politica orcamento: + kill switches automaticos per-tenant
- Modelagem margem: por tenant + feature (AI feature-level economics)
- Trade-off UX × custo: instrumentado por feature (streaming vs full response, smaller models for simple tasks)
- FinOps maturity: Walk (optimize)
- FinOps tool: CloudZero engineering-centric (AI cost first-class)
- AI cost tracking granularity: per-conversation + per-outcome + per-token + per-model
- AI provider pricing API: OpenAI + Anthropic + Google Gemini + Cohere + Together AI + Replicate multi
- AI cost observability platform: Helicone + Langfuse + OpenLLMetry triple
- AI cost optimization technique: completo (Model routing cascade Llama 3 8B → GPT-4o-mini → GPT-4o → Claude Opus + Prompt caching Anthropic + Context compression LLMLingua + Batching + Embeddings caching + Semantic caching GPTCache + Token budget management + Streaming + Smaller models + Self-hosted vLLM em scale)
- Self-hosted LLM: vLLM em workloads de scale (ROI > $10K/month)
- Budget alerts platform: Custom Prometheus alerts AI-specific
- Anomaly detection tool: Anodot ML + custom AI anomaly
- Margin analysis dimensions: per-feature (AI feature profitability)
- Kill switches cost: completo + per-conversation token budget + Auto-disable on budget threshold
- COGS components: AI inference cost dominante (40-60% COGS)
- Gross margin target SaaS: 50-70% (AI-heavy tradeoff)
- Unit cost trajectory tracking: sistemic (AI cost per outcome scaling)
- Cost-aware SLO definition: sistemic (AI quality SLO calibrated by cost)

**Quando aplica:**
- AI-native products (LLM dominante)
- Chatbots / Copilots / Agentic
- $10K-500K/month AI spend

**Tradeoffs:**
- AI cost dominante COGS.
- Otimizacao essencial para gross margin viable.
- Multi-model routing complexity.

---

### Arquetipo E — Enterprise Multi-Cloud FinOps Foundation

**Combinacao:**
- Granularidade unit economics: completo (request+tenant+feature+jornada+outcome+segment)
- Postura FinOps: chargeback formal + FinOps team dedicated
- Tagging atribuicao: completo (ambiente+bounded context+feature+tenant+CostCenter+region+service)
- Postura custo IA: por tenant + feature + caps automaticos + per-conversation
- Politica orcamento: + kill switches + governance policies + procurement integration
- Modelagem margem: completo (plan+tenant+feature+region+segment)
- Trade-off UX × custo: instrumentado por feature + design reviews cost-aware
- FinOps maturity: Run + multi-cloud governance
- FinOps tool: CloudHealth VMware enterprise + Cloudability Apptio multi-cloud + Kubecost K8s + Anodot anomaly
- Cloud cost data source: AWS CUR + GCP BigQuery + Azure Cost Management multi-cloud
- Reserved capacity strategy: ProsperOps automation + Spot.io blend + Reserved 50% baseline
- Spot adoption: Spot.io algorithmic orchestration + Karpenter + Zesty automation
- Rightsizing tool: Cast.ai K8s + Densify multi-cloud + Spot.io
- AI cost tracking granularity: completo
- AI cost observability platform: Helicone enterprise + Langfuse + OpenLLMetry + Pezzo OS multi
- AI cost optimization technique: completo + Self-hosted LLMs em scale + Multi-region AI cost optimization
- Budget alerts platform: AWS Budgets + GCP Budget Alerts + Azure Budgets + governance integration
- Anomaly detection tool: Anodot ML + AWS Cost Anomaly + custom enterprise
- Carbon-aware FinOps GreenOps: Cloud Carbon Footprint + Green Software Foundation principles
- Margin analysis dimensions: completo (plan+tenant+feature+region+segment+vertical)
- Cost-aware design patterns: completo + design reviews cost-aware sistemic
- Egress cost mitigation: Cloudflare R2 + Multi-CDN + PrivateLink + Regional caches completo
- Storage tier strategy: completo + Cross-region lifecycle policies
- Database cost optimization: completo + Aurora Serverless + Neon Serverless + DynamoDB
- Kill switches cost: completo + procurement governance integration
- CAC tracking: per-channel + per-segment + per-vertical + LTV + payback completo
- LTV tracking: cohort + retention + churn + segment + vertical
- LTV:CAC ratio target: 3:1 healthy + per-segment tracking
- Payback period target: < 12 months healthy + segment-specific targets
- COGS components: completo + AI inference + Customer success + Hosting commissions per-surface
- Gross margin target SaaS: 80-85% mature SaaS
- Contribution margin per tenant: sistemic + per-tenant P&L review
- Unit cost trajectory tracking: sistemic + benchmarking against industry
- Cost-aware SLO definition: sistemic + per-tier SLO+cost calibration
- GreenOps adoption: sistemic + carbon budget per team
- Tag governance enforcement: AWS Tag Policies + Config Rules + GCP Organization Policy + Terraform enforce
- Mandatory tags: completo + governance audit
- Showback vs Chargeback maturity: chargeback P&L allocation + procurement integration

**Quando aplica:**
- Enterprise multi-cloud ($1M+/month spend)
- Multiple business units
- Dedicated FinOps team

**Tradeoffs:**
- Operational complexity maxima.
- ROI significativo em economies of scale.
- Investment dedicated FinOps team.

---

### Arquetipo F — Edge-First Low-Egress Cost Architecture

**Combinacao:**
- Granularidade unit economics: por request
- Postura FinOps: showback informal
- Tagging atribuicao: por feature
- Postura custo IA: opt-in (edge AI emerging)
- Politica orcamento: budgets predictable edge billing
- Modelagem margem: por plano (predictable)
- Trade-off UX × custo: instrumentado (edge reduce cost+latency)
- FinOps maturity: Crawl
- FinOps tool: Cloudflare Analytics + Vercel cost dashboard
- Cloud cost data source: Cloudflare billing + Vercel billing
- Reserved capacity: nao (edge billing per request)
- Egress cost mitigation: Cloudflare R2 zero-egress dominante + CloudFront NAO usado
- Storage tier strategy: Cloudflare R2 + KV + D1 edge-native
- Cost-aware design patterns: completo + Edge computing first-class
- COGS components: Infrastructure low (edge predictable) + Third-party APIs
- Gross margin target SaaS: 85%+ exceptional (edge predictable cost)

**Quando aplica:**
- Edge-first products
- Globally distributed audience
- Predictable cost critical

**Tradeoffs:**
- Cost predictability maxima.
- Lock-in Cloudflare/Vercel.
- Limited compute per-request.

---

### Arquetipo G — GreenOps Carbon-Aware Cost Strategy

**Combinacao:**
- Granularidade unit economics: + carbon emissions per request
- Postura FinOps: showback formal + carbon budget per team
- Tagging atribuicao: + carbon emissions dimension
- Postura custo IA: monitorado + carbon-aware model selection (smaller models green)
- Politica orcamento: + carbon budget alerts
- Trade-off UX × custo: instrumentado + carbon dimension
- FinOps maturity: Run + GreenOps integration
- FinOps tool: Vantage + Cloud Carbon Footprint Thoughtworks
- Carbon-aware FinOps GreenOps: Cloud Carbon Footprint + Green Software Foundation principles + AWS Carbon Footprint Tool + Google Carbon-Aware SDK
- Cost-aware design patterns: + Edge computing reduce carbon + Time-flexible workloads carbon-aware scheduling
- Egress cost mitigation: Cloudflare R2 + CloudFront caching reduce data movement carbon
- Storage tier strategy: + Glacier Deep Archive cold data low carbon
- GreenOps adoption: sistemic + carbon budget per team + green workload scheduling
- Reserved capacity strategy: + Low-carbon regions selection
- Tag governance enforcement: + Carbon tagging mandatory

**Quando aplica:**
- B Corp / ESG-focused company
- Sustainability mandate
- Mature FinOps + ESG integration

**Tradeoffs:**
- ESG/Sustainability differentiation.
- Operational complexity GreenOps maturity.
- Investment carbon-aware tooling.

---

## Anti-padroes cruzados

### FinOps mismatch

- **Sem tagging em $50K+/month spend.** Cost attribution impossivel.
- **Sem budget alerts em $50K+/month spend.** Cost runaway.
- **Chargeback prematuro em time imaturo.** Friction organizacional.

### Reserved/Spot mismatch

- **Spot em stateful workloads.** Data loss em interruption.
- **Reserved sem usage planning.** Overcommit waste 20-40%.

### AI cost mismatch

- **AI sem caps per tenant.** Cost runaway per customer.
- **AI sem observability cost.** Blind spend.
- **Prompt caching nao habilitado.** Wasted 80%+ input cost (Anthropic 90% reduction).
- **GPT-4 para classificacao simples.** Wasted on Llama-tier task.
- **Sem model routing cascade.** Expensive default model.

### Unit economics mismatch

- **Sem margin analysis em B2B SaaS.** Tenants deficitarios escondidos.
- **Sem CAC/LTV em product-led growth.** Unsustainable economics.
- **LTV:CAC < 3:1 sustained.** Business unsustainable.
- **Payback > 24 months.** Capital inefficient.

### Egress mismatch

- **Egress dominante sem optimization.** Cost inflation 30-50%.
- **Sem CDN em static assets.** Origin overload + cost.
- **Sem Cloudflare R2 em high-egress.** Wasted AWS egress fees.

### Storage mismatch

- **S3 Standard para cold data.** Storage waste 80%+.
- **Sem lifecycle policies.** Storage grows unbounded.

### SLO mismatch

- **99.99% SLO sem necessidade.** 10x cost vs 99.9%.

### Tag mismatch

- **Tags optional vs mandatory.** Compliance fail + cost attribution impossivel.

### Database mismatch

- **DynamoDB on-demand em high-throughput.** 7-10x more expensive than provisioned.
- **Sem connection pooling em high-RPS.** Connection exhaustion + cost.

### Pricing mismatch

- **Pricing tier nao alinhado com COGS.** Margin negativa em plan especifico.

---

## Heuristicas de calibracao

### FinOps maturity

- **Crawl** em < $50K/month spend.
- **Walk** em $50K-200K/month spend.
- **Run** em $200K+/month spend.

### Tagging

- **Mandatory at provisioning.**
- **Terraform/Pulumi enforce.**

### AI cost

- **Per-tenant caps mandatory.**
- **Prompt caching mandatory em Anthropic Claude.**
- **Model routing cascade em production.**

### Margin

- **Per-tenant em B2B SaaS sempre.**
- **LTV:CAC 3:1 target SaaS healthy.**

### Reserved + Spot

- **Spot 70-80% stateless.**
- **Reserved 30-50% baseline.**

### Anomaly

- **AWS Cost Anomaly Detection** baseline.
- **Anodot em $500K+/month.**

### GreenOps

- **Opt-in em Run maturity.**

---

## Regras de combinacao invalida (R1-R22)

### R1 — Sem tagging em high spend
- **Padrao:** `monthly_spend > 50000 USD AND tagging_strategy == "nao"`
- **Acao:** PAUSAR. Cost attribution impossivel.

### R2 — Sem budget alerts em high spend
- **Padrao:** `monthly_spend > 50000 USD AND budget_alerts == "nao"`
- **Acao:** AVISAR. Cost runaway.

### R3 — Spot em stateful workloads
- **Padrao:** `spot_adoption == true AND workload_stateful == true`
- **Acao:** PAUSAR. Data loss em interruption.

### R4 — Reserved sem usage planning
- **Padrao:** `reserved_compute == "Reserved Instances" AND usage_planning == "nao"`
- **Acao:** AVISAR. Overcommit waste.

### R5 — AI sem caps per tenant
- **Padrao:** `ai_multi_tenant == true AND ai_caps_per_tenant == "nao"`
- **Acao:** PAUSAR. Cost runaway per customer.

### R6 — AI sem observability cost
- **Padrao:** `ai_production == true AND ai_cost_observability == "nao"`
- **Acao:** AVISAR. Blind spend.

### R7 — Prompt caching nao habilitado em Anthropic
- **Padrao:** `llm_provider == "Anthropic Claude" AND prompt_caching == "nao" AND high_volume_static_context == true`
- **Acao:** AVISAR. Wasted 80%+ input cost.

### R8 — GPT-4 para classificacao simples
- **Padrao:** `llm_use == "classification_simple" AND llm_model == "GPT-4"`
- **Acao:** AVISAR. Wasted on Llama-tier task. Use Llama 3 8B OR GPT-4o-mini.

### R9 — Sem margin analysis em B2B SaaS
- **Padrao:** `business_model == "B2B_SaaS" AND margin_analysis_per_tenant == "nao"`
- **Acao:** AVISAR. Tenants deficitarios escondidos.

### R10 — Sem CAC/LTV em product-led growth
- **Padrao:** `growth_strategy == "product_led" AND cac_ltv_tracking == "nao"`
- **Acao:** AVISAR. Unsustainable economics.

### R11 — LTV:CAC < 3:1 sustained
- **Padrao:** `ltv_cac_ratio < 3 AND duration > 12_months`
- **Acao:** AVISAR. Business unsustainable.

### R12 — Payback > 24 months
- **Padrao:** `payback_period > 24_months`
- **Acao:** AVISAR. Capital inefficient.

### R13 — Egress dominante sem optimization
- **Padrao:** `egress_cost_share > 30% AND egress_optimization == "nao"`
- **Acao:** AVISAR. Cost inflation 30-50%.

### R14 — S3 Standard para cold data
- **Padrao:** `s3_tier == "Standard" AND access_frequency < 1_per_month`
- **Acao:** AVISAR. Storage waste 80%+.

### R15 — Sem lifecycle policies em S3
- **Padrao:** `s3_used == true AND lifecycle_policies == "nao"`
- **Acao:** AVISAR. Storage grows unbounded.

### R16 — 99.99% SLO sem necessidade
- **Padrao:** `slo_target == "99.99%" AND business_criticality_justification == false`
- **Acao:** AVISAR. 10x cost vs 99.9%.

### R17 — Chargeback prematuro
- **Padrao:** `showback_maturity < "showback_formal" AND chargeback_attempted == true`
- **Acao:** AVISAR. Friction organizacional.

### R18 — DynamoDB on-demand em high-throughput
- **Padrao:** `dynamodb_mode == "on_demand" AND rps > 1000`
- **Acao:** AVISAR. 7-10x more expensive than provisioned.

### R19 — Pricing tier nao alinhado com COGS
- **Padrao:** `pricing_tier_margin < 50%`
- **Acao:** PAUSAR. Margin negativa em plan especifico.

### R20 — Sem cost anomaly detection em production
- **Padrao:** `production_active == true AND monthly_spend > 100000 USD AND anomaly_detection == "nao"`
- **Acao:** AVISAR. Cost surprises.

### R21 — Sem cost-aware SLO em multi-tier service
- **Padrao:** `service_tiers > 1 AND cost_aware_slo == "nao"`
- **Acao:** AVISAR. Over-engineered SLOs.

### R22 — Sem model routing cascade em AI production
- **Padrao:** `ai_production == true AND multiple_query_complexity == true AND model_routing == "nao"`
- **Acao:** AVISAR. Expensive default model.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-19-cost/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 19)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-19/`
- **Agente da lente:** `agents/modeling/wave-7/lens-19-cost.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross ~24kB). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=Solo Dev Predictable Pricing PaaS, B=Startup Showback FinOps Basic Series A-B, C=B2B SaaS Chargeback Mature FinOps, D=AI-Heavy Cost-Optimized Multi-Model Routing, E=Enterprise Multi-Cloud FinOps Foundation, F=Edge-First Low-Egress Cost Architecture, G=GreenOps Carbon-Aware Cost Strategy). 11 categorias anti-padroes cruzados. 7 categorias heuristicas. 22 regras invalidas R1-R22. |
| 1.2.0 | 2026-07-16 | Eixos novos v1.53.0+ — Tax/fiscal inputs posture (impostos declarados pelo operador) + Pricing substrate delivery (fase 2 leve opcional pos-Stack Gate: unit economics com numeros reais + COGS + margem + hand-off pricing_inputs a Lente 24). Operacionaliza a fase 2 leve doutrinaria. |
