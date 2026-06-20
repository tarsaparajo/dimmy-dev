---
type: lens_portal_taxonomy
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

# Portal Taxonomy — Lente 19: Modelagem de Custo e Unit Economics

**Companheiro:** `_core/MODELING_PORTAL/core/lens-19-cost/axis-cross.md`.

## Filosofia

**Custo como Dimensao de Design, Nao Afterthought.** Modela a economia tecnica e operacional do sistema: custo por request, usuario ativo, tenant, transacao, execucao de workflow, inferencia de modelo. Decisoes de UX tem custo. Decisoes arquiteturais tem custo. Margem por tenant identifica clientes deficitarios. Custo de IA por 1k requests ou 1M tokens e unidade economica critica em sistemas com LLM. Custo nao e responsabilidade exclusiva de finance — e conversa de produto + engenharia + finance integrada.

**FinOps como Disciplina Continua (FinOps Foundation).** Linux Foundation project. Colaboracao sistematica entre engenharia, produto e finance. Ciclo: **inform** (visibility) → **optimize** (rightsizing+commitment+anomaly+wastes) → **operate** (continuous improvement, governance, automation). Principles: collaboration, ownership, accessibility, real-time, business value. Maturity: Crawl → Walk → Run.

**Showback vs Chargeback (Maturity Progression).** **Showback** (visibility apenas, sem implicacao orcamentaria) cria consciencia. **Showback formal** com review cycles cria responsabilidade. **Chargeback** com alocacao real ao orcamento do time forca accountability. Escolha coerente com maturidade organizacional — chargeback prematuro em time imaturo causa friction.

**Custo de IA como Unidade Economica Critica (AI-Native era).** Per-token (input+output), per-model, per-feature, per-tenant, per-conversation, per-outcome. Decomposicao: prompt fixo (system+RAG) + input usuario + output gerado. Sensibilidade a escolha de modelo (GPT-4 vs Claude vs Llama), prompt caching, context compression, batching, fallback para modelos menores. Custo de IA pode dominar COGS em produtos AI-heavy.

**Unit Economics como Espelho da Viabilidade.** LTV:CAC ratio 3:1 baseline em SaaS healthy. Gross margin SaaS 70-85% target. Custo marginal por tenant cresce ou nao com escala — economias de escala vs cliffs de tier. Tenants deficitarios podem exigir mudanca de plano, limite de uso, renegociacao.

## Termos canonicos

### FinOps Foundation Framework

- **FinOps Foundation.** Linux Foundation project. finops.org.
- **FinOps Lifecycle:** Inform (visibility) → Optimize (rightsizing+commitments+anomaly) → Operate (continuous improvement).
- **FinOps Principles (6):** Teams collaborate. Decisions driven by business value. Everyone takes ownership. Accessible+timely reports. Centralized team drives FinOps. Variable cost model of cloud advantage.
- **FinOps Maturity Model:** Crawl → Walk → Run.
- **FinOps Persona:** FinOps Practitioner, Engineering, Finance, Procurement, Leadership.

### Unit Economics Granularity

- **Cost per request.** Infra cost / total requests.
- **Cost per user MAU/DAU.** Monthly Active Users / Daily Active Users.
- **Cost per tenant.** Per-customer in B2B SaaS.
- **Cost per feature.** Feature-level attribution.
- **Cost per journey.** End-to-end user journey cost.
- **Cost per outcome (AI).** Successful AI task cost.
- **Cost per token (AI).** Input + output token attribution.
- **Cost per conversation (AI).** Multi-turn AI conversation total.

### Showback vs Chargeback Maturity

- **Sem disciplina FinOps.** Cost opaque to teams.
- **Showback informal.** Ad-hoc reports.
- **Showback formal.** Monthly cycles + dashboards per team.
- **Chargeback.** P&L allocation per team budget.

### Cost Attribution Dimensions

- **Environment.** Prod / Staging / Dev / Sandbox.
- **Owner.** Team / Squad / Tribe.
- **Bounded Context.** Domain (cross lens-1).
- **Tenant.** Customer per-tenant attribution.
- **Feature.** Feature-level cost.
- **Region.** Multi-region attribution.
- **Service.** Microservice/component attribution.
- **Workload type.** Batch vs realtime vs async.

### FinOps Tools

- **Vantage.** Modern cost mgmt + multi-cloud.
- **CloudHealth Tech VMware.** Multi-cloud enterprise.
- **Cloudability Apptio.** Cost optimization.
- **CloudZero.** Engineering-centric (cost per outcome).
- **Kubecost OS.** Kubernetes-native cost.
- **OpenCost CNCF.** Open source K8s cost (Kubecost contributed).
- **Spot.io NetApp.** Rightsizing + spot orchestration.
- **Cast.ai.** Kubernetes automated optimization.
- **Densify.** Multi-cloud rightsizing.
- **Anodot.** Anomaly detection ML.
- **Harness Cloud Cost Management.** Continuous Delivery + cost.
- **FinOut.** Modern cloud cost.
- **Zesty.** Spot + Reserved automation.

### Cloud Cost Data Sources

- **AWS Cost Explorer + CUR Cost and Usage Report.** Detailed billing data.
- **GCP Cloud Billing + BigQuery export.** Native billing analytics.
- **Azure Cost Management + Power BI.** Microsoft billing.
- **Kubernetes resource requests/limits.** Kubecost basis.

### Reserved Capacity Strategies

- **AWS Reserved Instances RIs.** 1y+3y standard+convertible EC2 commitments.
- **AWS Savings Plans.** Compute Savings Plans (flexible) + EC2 Instance Savings Plans.
- **GCP Committed Use Discounts CUDs.** 1y+3y resource-based + spend-based.
- **Azure Reserved VM Instances + Savings Plans.** Microsoft commitments.
- **Reserved Capacity tooling:** AWS Cost Explorer recommendations, ProsperOps automation, Spot.io reserved + spot blend.

### Spot/Preemptible Strategies

- **AWS Spot Instances.** Up to 90% discount, interruptible.
- **Spot Fleet diversification.** Multiple instance types.
- **GCP Preemptible/Spot VMs.** Up to 91% discount.
- **Azure Spot VMs.** Microsoft equivalent.
- **Karpenter AWS.** K8s autoscaler with spot.
- **Spot.io.** Algorithmic spot orchestration.
- **Zesty.** Spot automation.

### Rightsizing Tools

- **AWS Compute Optimizer.** ML-driven recommendations.
- **AWS Cost Explorer Rightsizing.** Built-in recommendations.
- **GCP Recommender.** GCP native rightsizing.
- **Azure Advisor.** Microsoft advisor.
- **Cast.ai.** K8s rightsizing automation.
- **Densify.** Multi-cloud rightsizing.

### AI Cost Tracking (Cross Lens-21)

- **Per-token.** Input tokens + output tokens (different pricing typically 3-4x).
- **Per-model.** GPT-4o vs Claude Opus vs Llama 3 self-hosted pricing.
- **Per-feature.** Feature-level AI cost attribution.
- **Per-tenant.** Per-customer AI cost.
- **Per-conversation.** Multi-turn conversation total cost.
- **Per-outcome.** Successful AI task cost (failure cost also tracked).

### AI Provider Pricing APIs

- **OpenAI Usage API.** Per-request usage metadata.
- **Anthropic Usage API.** Per-request usage.
- **Google Gemini billing.** GCP billing integrated.
- **Cohere usage.** API usage tracking.
- **Together AI usage.** Open model hosting.
- **Replicate usage.** Per-second pricing.

### AI Cost Observability Platforms (Cross Lens-17, Lens-21)

- **Helicone.** LLM observability + cost.
- **Langfuse.** OS LLM tracing + cost.
- **LangSmith.** LangChain integrated.
- **OpenLLMetry Traceloop.** OTel-based.
- **PromptLayer.** Prompt cost tracking.
- **Pezzo OS.** LLM ops.

### AI Cost Optimization Techniques

- **Model routing.** Cheap model first, fallback to expensive (cascade routing).
- **Prompt caching.** Anthropic Prompt Caching (90% input cost reduction on cached prefix), OpenAI Prompt Caching.
- **Context compression.** Summarization + pruning + LLMLingua.
- **Batching.** Multiple requests in single API call.
- **Embeddings caching.** Cache embeddings vs re-compute.
- **Semantic caching.** Cache responses by query semantic similarity (Redis Semantic Cache, GPTCache).
- **Token budget management.** Per-conversation + per-user token caps.
- **Streaming.** Partial outputs reduce abandonment (better UX + cost).
- **Smaller models for simple tasks.** Llama 3 8B vs GPT-4 for classification.
- **Self-hosted LLMs at scale.** vLLM + own hardware ROI calc.

### Budget Alerts

- **AWS Budgets.** Alerts at thresholds.
- **GCP Budget Alerts.** Native budget+alert.
- **Azure Budgets.** Microsoft budgets.
- **Kubecost Budgets.** K8s namespace budgets.
- **Custom Prometheus alerts.** Threshold-based.

### Anomaly Detection

- **AWS Cost Anomaly Detection.** ML-driven detection.
- **GCP Cost Anomaly.** GCP native.
- **Anodot.** ML anomaly detection.
- **Densify.** Multi-cloud anomaly.
- **CloudZero anomaly.** Anomaly detection.

### Carbon-Aware FinOps / GreenOps

- **Cloud Carbon Footprint Thoughtworks.** OS emissions calc.
- **GreenPixie.** Carbon-aware cost.
- **Green Software Foundation GSF.** Linux Foundation initiative.
- **Google Carbon-Aware SDK.** Emissions API.
- **AWS Carbon Footprint Tool.** AWS emissions reports.
- **Azure Sustainability Calculator.** Microsoft.

### Margin Analysis Dimensions

- **Per-plan.** Starter / Pro / Enterprise margin.
- **Per-tenant.** Per-customer margin (B2B SaaS critical).
- **Per-feature.** Feature-level profitability.
- **Per-region.** Regional cost differentials.
- **Per-segment.** SMB / Mid-Market / Enterprise margins.

### Cost-Aware Design Patterns

- **Caching strategies.** CDN + browser + app + DB query cache.
- **Pagination.** vs unbounded list (expensive in scale).
- **Lazy loading.** Defer expensive operations.
- **Pre-aggregation.** Materialized views + summary tables.
- **Batching API calls.** Reduce round-trips.
- **Compression.** gzip + brotli + zstd.
- **Image optimization.** WebP + AVIF + responsive images.
- **Edge computing.** Reduce egress + improve latency.

### Egress Cost Mitigation

- **Cloudflare R2.** Zero-egress S3-compatible.
- **AWS PrivateLink.** Avoid public egress charges.
- **CloudFront caching.** Reduce origin egress.
- **Multi-CDN.** Cost arbitrage + redundancy.
- **Regional caches.** Reduce inter-region traffic.

### Storage Tier Strategies

- **AWS S3 tiers.** Standard / Intelligent-Tiering / Standard-IA / One Zone-IA / Glacier Instant Retrieval / Glacier Flexible Retrieval / Glacier Deep Archive.
- **Azure Storage tiers.** Hot / Cool / Cold / Archive.
- **GCP Cloud Storage tiers.** Standard / Nearline / Coldline / Archive.
- **Lifecycle policies.** Automatic transition rules.

### Database Cost Optimization

- **Read replicas vs caching tradeoff.**
- **Index optimization.** Reduce IOPS.
- **Connection pooling.** PgBouncer + RDS Proxy.
- **Query optimization.** EXPLAIN + slow query log.
- **Materialized views.** Pre-aggregation.
- **Aurora Serverless v2.** Auto-pause + scale.
- **Neon Serverless.** Scale-to-zero.
- **DynamoDB on-demand vs provisioned tradeoff.**

### Kill Switches / Circuit Breakers (Cross Lens-16)

- **API rate limiting per tenant.**
- **LLM cost caps per session.**
- **Token budget limits per user.**
- **Auto-disable on budget threshold.**
- **Graceful degradation.** Fallback to cheaper UX vs hard error.

### Unit Economics Concepts (Cross Lens-24)

- **CAC Customer Acquisition Cost.** Marketing cost / new customers.
- **LTV Customer Lifetime Value.** Revenue per customer * retention (or 1/churn rate).
- **LTV:CAC ratio.** 3:1 target SaaS healthy. 1:1 unprofitable. 5+:1 underinvesting in growth.
- **Payback period.** Months to recover CAC. 12 months target SaaS healthy.
- **COGS Cost of Goods Sold (SaaS).** Infrastructure + Third-party APIs + Support + AI inference.
- **Gross margin SaaS target.** 70-85% healthy. < 60% concerning.
- **Contribution margin per tenant.** Revenue - direct costs (infra+APIs+support).
- **Unit cost trajectory.** Cost-per-unit at 10/100/1000/10000 tenants.

### Cost-Aware SLO Definition (Cross Lens-17)

- **SLO calibrated by cost.** 99.99% costs 10x more than 99.9%.
- **Error budget as cost control mechanism.**

### Tag Governance Enforcement

- **AWS Tag Policies.** Org-level tag enforcement.
- **AWS Config Rules tagging.** Compliance.
- **GCP Organization Policy.** Tag constraints.
- **Tagging mandatory at provisioning.** Terraform+Pulumi enforce.

### Mandatory Tags (Cost FinOps)

- **Environment.**
- **Owner / Team.**
- **BoundedContext.**
- **Tenant (if multi-tenant).**
- **Feature.**
- **CostCenter (chargeback).**

## Heuristicas de modelagem

### Quando FinOps formal

- **Sem FinOps** se: < $10K/month cloud spend.
- **Showback informal** se: $10K-50K/month spend.
- **Showback formal** se: $50K-200K/month spend OR multi-team.
- **Chargeback** se: $200K+/month spend OR multiple business units.

### Quando unit economics per-tenant

- **Per-request** baseline.
- **Per-tenant** em B2B SaaS sempre.
- **Per-feature** apos product-market fit (otimizacao).
- **Per-outcome** em AI-native products.

### Quando reserved + spot

- **Spot 70-80%** se: stateless workloads dominant + interruption tolerable.
- **Reserved 30-50%** baseline workloads.
- **On-demand 10-20%** burst capacity.

### Quando AI cost caps

- **Per-tenant caps** baseline em multi-tenant SaaS com IA.
- **Per-session caps** em UX consumer-facing.
- **Auto-disable** em budget exhausted.

### LTV:CAC discipline

- **LTV:CAC 3:1** target SaaS healthy.
- **Payback < 12 months** healthy.
- **Gross margin 70-85%** target.

### Anomaly detection

- **AWS Cost Anomaly Detection** baseline.
- **Anodot** em high spend ($500K+/month).

### Carbon-aware

- **GreenOps** opt-in em maturity Run.
- **Carbon-aware regions** em workloads time-flexible.

## Referencias bibliograficas

### FinOps

- **Storment, J.R. + Fuller, Mike. _Cloud FinOps_.** O'Reilly 2023 (2nd ed). FinOps Foundation co-founders.
- **FinOps Foundation.** finops.org. Linux Foundation project.
- **FinOps Open Cost Specification.** Standard for cloud cost data.

### Cloud Economics

- **AWS Well-Architected Cost Optimization Pillar.** Whitepaper.
- **GCP Cloud Adoption Framework Cost Optimization.**
- **Microsoft Cloud Adoption Framework.**

### Unit Economics

- **Skok, David.** SaaS metrics articles. forEntrepreneurs.com.
- **Maor, Yair + Schultz, John.** SaaS Unit Economics.

### Carbon-Aware

- **Green Software Foundation.** greensoftware.foundation. Linux Foundation.
- **Cloud Carbon Footprint Thoughtworks.** cloudcarbonfootprint.org OS.

### AI Cost

- **Anthropic Prompt Caching docs.**
- **OpenAI Pricing and Optimization Guide.**
- **Helicone LLM Cost Optimization Guide.**

## Ferramentas e plataformas

### FinOps Tools
- **Vantage.** Modern.
- **CloudHealth.** Enterprise.
- **CloudZero.** Engineering-centric.

### Kubernetes Cost
- **Kubecost.** OS leader.
- **OpenCost.** CNCF.

### Rightsizing
- **AWS Compute Optimizer.** Native.
- **Cast.ai.** K8s automation.
- **Spot.io.** Spot orchestration.

### Anomaly Detection
- **AWS Cost Anomaly Detection.** Native ML.
- **Anodot.** ML platform.

### AI Cost
- **Helicone.** LLM observability+cost.
- **Langfuse.** OS LLM tracing+cost.

### Carbon-Aware
- **Cloud Carbon Footprint.** Thoughtworks OS.
- **Google Carbon-Aware SDK.**

## Anti-padroes

### FinOps mismatch

- **Sem tagging em high spend.** Cost attribution impossivel.
- **Sem budget alerts em high spend.** Cost runaway.
- **Chargeback prematuro.** Friction organizacional.

### Reserved/Spot mismatch

- **Spot em stateful workloads.** Data loss em interruption.
- **Reserved sem usage planning.** Overcommit waste.

### AI cost mismatch

- **AI sem caps per tenant.** Cost runaway per customer.
- **AI sem observability cost.** Blind spend.
- **Prompt caching nao habilitado.** Wasted 80%+ input cost.
- **GPT-4 para classificacao simples.** Wasted on Llama-tier task.

### Unit economics mismatch

- **Sem margin analysis em B2B SaaS.** Tenants deficitarios escondidos.
- **Sem CAC/LTV em product-led growth.** Unsustainable economics.

### Egress mismatch

- **Egress dominante sem optimization.** Cost inflation.
- **Sem CDN em static assets.** Origin overload.

### Storage mismatch

- **S3 Standard para cold data.** Storage waste.
- **Sem lifecycle policies.** Storage grows unbounded.

### SLO mismatch

- **99.99% SLO sem necessidade.** 10x cost vs 99.9%.

### Tag mismatch

- **Tags optional vs mandatory.** Compliance fail.

## Conexoes com outras lentes

- **Lente 15 (Oportunidades):** Unit economics ruim mata mercados atrativos.
- **Lente 16 (Riscos):** Kill switches + caps + circuit breakers.
- **Lente 17 (Observabilidade):** Cost observability + AI cost observability platforms.
- **Lente 21 (Harness):** AI cost dominante em AI-native products.
- **Lente 23 (Plataforma):** Reserved + Spot + Rightsizing + FinOps tools.
- **Lente 24 (Posicionamento):** Preco coerente com COGS + LTV:CAC.
- **Lente 25 (Release):** Feature flags + progressive delivery reduce cost surprises.
- **Lente 26 (Analytics):** Cost attribution analytics.
- **Lente 27 (Times):** Ownership de cost per team.
- **Lente 31 (Surfaces):** Mobile commission stores / WordPress licensing / Webhook delivery guarantees.

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (~46kB). Secoes FinOps Foundation Framework, Unit Economics Granularity, Showback vs Chargeback Maturity, Cost Attribution Dimensions, FinOps Tools (Vantage+CloudHealth+CloudZero+Kubecost+OpenCost+Spot.io+Cast.ai+Densify+Anodot+Harness+FinOut+Zesty), Cloud Cost Data Sources, Reserved Capacity Strategies, Spot/Preemptible Strategies, Rightsizing Tools, AI Cost Tracking cross lens-21, AI Provider Pricing APIs, AI Cost Observability Platforms cross lens-17, AI Cost Optimization Techniques (Model routing+Prompt caching+Context compression+Batching+Semantic caching+Token budget+Streaming+Smaller models+Self-hosted), Budget Alerts, Anomaly Detection, Carbon-Aware FinOps/GreenOps, Margin Analysis, Cost-Aware Design Patterns, Egress Cost Mitigation, Storage Tier Strategies, Database Cost Optimization, Kill Switches cross lens-16, Unit Economics Concepts cross lens-24 (CAC+LTV+LTV:CAC+Payback+COGS+Gross margin+Contribution margin+Unit cost trajectory), Cost-Aware SLO Definition cross lens-17, Tag Governance Enforcement, Mandatory Tags. Bibliografia Storment+Fuller/FinOps Foundation/Skok/Green Software Foundation. |
