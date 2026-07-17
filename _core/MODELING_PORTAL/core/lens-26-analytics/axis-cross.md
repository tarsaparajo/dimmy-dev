---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 26
lens_slug: "analytics"
lens_name: "Modelagem de Dados de Produto e Experimentacao"
wave: 8
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 26: Modelagem de Dados de Produto e Experimentacao

**Companheiro:** `_core/MODELING_PORTAL/core/lens-26-analytics/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 26). Arquetipos representam combinacoes coerentes. Decisoes sobre **Taxonomia + Coleta + Warehouse + Semantic Layer + NSM + Experimentacao + Peeking + Catalogo + Reverse ETL + Privacy + Cross-Superficie** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Taxonomia eventos** | informal / convencao documentada / schema + governanca / + versionamento + deprecation |
| **Coleta** | apenas client-side / + server-side / + CDP / + reverse ETL |
| **Warehouse** | sem (OLTP) / sink / + dbt / + semantic layer / sem warehouse / + transformacao dbt |
| **North star metric** | nao / definida / + input / + counter / + guardrail / + input metrics |
| **Framework experimentacao** | nao / A/B ad hoc / A/B com rigor / + multi-armed bandit / + switchback / + holdouts geograficos / A/B com rigor estatistico |
| **Postura peeking** | sem disciplina / proibido / mitigado via sequential testing |
| **Catalogo experimentos** | nao / planilha / ferramenta dedicada / + governance colisao |
| **Taxonomia cross-superficie** | cross lens-31 |
| **Postura sobre peeking** | sem disciplina / proibido por convencao / mitigado via sequential testing |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Event taxonomy framework (v1.13.0+)** | nao / Amplitude Taxonomy Playbook industry reference / Mixpanel Naming Conventions Object-Action / Snowplow Iglu Schema Registry schema-first / Segment Protocols tracking plan enforcement / RudderStack Tracking Plan OS / Amplitude Govern schema governance / PostHog Data Management OS / Amplitude Taxonomy Playbook / Segment Protocols / Amplitude Govern |
| **Product analytics platform (v1.13.0+)** | nao / Amplitude industry leader / Mixpanel event-based pioneer / Heap auto-capture / PostHog OS modern stack analytics+flags+experiments+session replay+surveys+AI / June B2B SaaS metrics / Pendo product analytics+product-led+in-app guidance / Userpilot product analytics+onboarding / FullStory digital experience+session replay / Sprig surveys+research / Hotjar heatmaps+session+surveys / Smartlook session replay / June B2B SaaS / Userpilot / Smartlook |
| **Web analytics platform (v1.13.0+)** | nao / Google Analytics 4 GA4 successor event-based / Adobe Analytics enterprise / Matomo OS self-hosted / Plausible privacy-friendly OS / Fathom privacy-friendly commercial / Simple Analytics / Umami OS privacy-friendly / Cloudflare Web Analytics privacy / GA4 successor event-based / Umami OS |
| **CDP Customer Data Platform (v1.13.0+)** | nao / Segment Twilio industry leader / RudderStack OS Segment alternative / mParticle enterprise / Tealium AudienceStream enterprise / Treasure Data enterprise / BlueConic / Lytics / Hightouch CDP warehouse-native / Census reverse ETL+CDP / RudderStack OS / Treasure Data |
| **Data warehouse (v1.13.0+)** | nao / Snowflake cloud-native leader / Google BigQuery GCP serverless / Databricks Lakehouse Spark+Delta Lake / Amazon Redshift AWS / Microsoft Synapse Analytics / Firebolt high-performance / ClickHouse OS columnar / MotherDuck DuckDB serverless cloud / DuckDB OS in-process |
| **Lakehouse architecture (v1.13.0+)** | nao / Databricks + Delta Lake original / Apache Iceberg Netflix open table format / Apache Hudi Uber / Snowflake Iceberg / BigQuery + Iceberg |
| **Data transformation tool (v1.13.0+)** | nao / dbt data build tool modern de facto SQL-based / Dataform Google acquired BigQuery / Coalesce visual SQL / SQLMesh modern dbt alternative native versioning / SQLMesh modern dbt alternative |
| **Semantic layer (v1.13.0+)** | nao / Cube semantic+caching+APIs / dbt Semantic Layer + MetricFlow dbt-native / Lightdash + dbt dbt-native BI / Looker LookML semantic modeling / AtScale enterprise / Trino + Hyper Salesforce open / Holistics modern BI / Lightdash + dbt / Looker LookML |
| **BI dashboards platform (v1.13.0+)** | nao / Looker Google enterprise+LookML / Tableau Salesforce industry leader visualization / Power BI Microsoft / Hex notebook+dashboards collaborative / Mode Analytics Thoughtspot acquired / Metabase OS / Apache Superset OS / Sigma Computing cloud-native / Preset commercial Superset / Lightdash dbt-native / ThoughtSpot search-based / Looker Studio formerly Data Studio free / Evidence.dev OS code-based / Preset / Looker Studio free |
| **Notebooks platform (v1.13.0+)** | nao / Jupyter industry standard / Hex collaborative / Deepnote modern collaborative / Mode Analytics SQL+Python / Databricks Notebooks Spark integrated / Google Colab free / Observable JavaScript / Deepnote modern |
| **Reverse ETL tool (v1.13.0+)** | nao / Hightouch reverse ETL leader / Census / Polytomic / Grouparoo OS Airbyte / RudderStack Reverse ETL / Hightouch leader |
| **Experimentation platform (v1.13.0+)** | nao / Optimizely industry leader / VWO Visual Website Optimizer visual editor / AB Tasty / Convert.com / LaunchDarkly Experimentation feature flags+experiments / Statsig modern experimentation+flags+analytics / GrowthBook OS modern experimentation+flags / Eppo modern statistics-first / Split.io / Amplitude Experiment / PostHog Experiments OS / Microsoft Experimentation Platform ExP internal / GrowthBook OS modern |
| **Statistical methods (v1.13.0+)** | Frequentist null hypothesis+p-values+confidence intervals+power analysis / Bayesian posterior probability+credible intervals+sequential / Sequential testing mSPRT Lai 1979+GST Pocock+O'Brien-Fleming+Always-Valid Howard 2018 / CUPED Microsoft Deng 2013 variance reduction 30-50% / Stratified randomization block by segment / Difference-in-Differences DiD causal inference / Synthetic Control Abadie 2003 / Interleaving search ranking Netflix / Cluster randomization network effects Facebook / Bayesian posterior+credible intervals / Difference-in-Differences DiD / Interleaving Netflix |
| **Sample Ratio Mismatch (SRM) detection (v1.13.0+)** | nao / opt-in / sistemic Chi-square test for traffic split sanity broken allocation invalidate experiment |
| **Multi-armed bandit method (v1.13.0+)** | nao / Thompson Sampling Bayesian / Upper Confidence Bound UCB Auer 2002 / Epsilon-greedy simple exploration / UCB Auer 2002 / Epsilon-greedy |
| **Switchback experiments (v1.13.0+)** | nao / Time-based switching treatment vs control alternates network effects marketplaces Uber+DoorDash+Lyft |
| **Holdout geographies / synthetic control (v1.13.0+)** | nao / Geographical holdout treatment vs control region / Synthetic control weighted combination control regions / Geographical holdout |
| **Data quality observability tool (v1.13.0+)** | nao / Monte Carlo Data Observability industry leader / Great Expectations OS data testing / Soda Data Reliability / Anomalo modern / Datafold data diffs+monitoring / Bigeye / dbt tests built-in |
| **Data lineage tool (v1.13.0+)** | nao / OpenLineage OS standard / DataHub LinkedIn OS metadata platform / Marquez OS lineage / Amundsen LinkedIn OS discovery / Atlan modern data catalog / Alation enterprise / Collibra enterprise governance / DataHub LinkedIn OS / Marquez OS / Amundsen LinkedIn OS |
| **Product analytics maturity tier (Reforge) (v1.13.0+)** | nao / Counting raw events+dashboards / Diagnostic funnels+cohorts+segmentation / Predictive forecasting+churn+LTV models / Causal experimentation+causal inference+uplift modeling |
| **HEART framework Google (v1.13.0+)** | nao / Happiness NPS+CSAT / + Engagement frequency+intensity / + Adoption new users / + Retention returning users / + Task success completion rate / + Engagement / + Adoption / + Retention / + Task success |
| **AARRR Pirate Metrics McClure 2007 (v1.13.0+)** | nao / Acquisition / + Activation / + Retention / + Referral / + Revenue |
| **North Star Metric framework Ellis (v1.13.0+)** | nao / NSM single metric value delivered / + Input metrics levers / + Counter metrics protect local optimization / + Guardrail metrics don't degrade |
| **Data Contracts adoption Jones (v1.13.0+)** | nao / opt-in / sistemic Producer-consumer contracts+Schema enforcement+Versioning+Deprecation policy via Avro+Protobuf+JSON Schema+Open Data Contract Standard / sistemic Producer-consumer contracts+Schema enforcement+Versioning+Deprecation policy |
| **Data Mesh adoption Dehghani 2019 (v1.13.0+)** | nao / opt-in / sistemic 4 Principles Domain-oriented+Data as product+Self-serve data infra+Federated computational governance |
| **Data Products discipline (v1.13.0+)** | nao / opt-in / sistemic First-class deliverables+discoverability+SLA+ownership+data product owner role |
| **Self-Serve Analytics maturity (v1.13.0+)** | nao / opt-in dashboards / sistemic self-serve via semantic layer+notebooks+governance |
| **Privacy-preserving analytics (cross lens-28) (v1.13.0+)** | nao / Differential privacy Apple+Google Privacy Sandbox / k-anonymity generalization / PII-free events / Server-side hashing / k-anonymity |
| **Cookieless tracking (v1.13.0+)** | nao / First-party identifiers server-side cookies / Server-side tracking Conversion API Facebook+Server-side GTM Google / Fingerprinting alternatives aggregated reporting / First-party identifiers |
| **Consent management platform (cross lens-28) (v1.13.0+)** | nao / OneTrust / Didomi / Cookiebot / Termly / Iubenda / TrustArc / Usercentrics |
| **Identity resolution strategy (v1.13.0+)** | nao / Anonymous + Identified user stitching / Identity graph cross-device+cross-session / Amplitude Identity + Segment Identity + RudderStack Identity Resolution |
| **Session analysis tool (v1.13.0+)** | nao / Session replay Hotjar+FullStory+LogRocket+Smartlook+PostHog Session Replay+Sentry Session Replay / Heatmaps Hotjar+Crazy Egg+Mouseflow / Frustration signals rage clicks+dead clicks+error clicks |
| **Feature usage analytics granularity (v1.13.0+)** | nao / per-feature adoption tracking / + Feature stickiness ratio DAU/MAU per feature / + Feature stickiness DAU/MAU |
| **PLG Product-Led Growth metrics (v1.13.0+)** | nao / Time to value TTV / + Activation rate / + Product Qualified Lead PQL / + Expansion revenue / + Free-to-paid conversion / + PQL |
| **AI Analytics integration (cross lens-21) (v1.13.0+)** | nao / LangSmith + Langfuse usage analytics / + AI feature usage + cost tracking + outcome tracking |
| **Streaming analytics platform (v1.13.0+)** | nao / Apache Kafka + Kafka Streams / Apache Flink stream processing / Materialize streaming SQL / Tinybird real-time analytics / ksqlDB Confluent streaming SQL / Apache Flink / Tinybird real-time / ksqlDB Confluent |
| **OLAP cubes platform (v1.13.0+)** | nao / Apache Druid / Apache Pinot LinkedIn / Rockset cloud / ClickHouse columnar |
| **Marketing automation reverse ETL destination (v1.13.0+)** | nao / Customer.io behavioral / Iterable cross-channel / Braze engagement / Intercom messaging / Klaviyo email+SMS |
| **Personalization engines (v1.13.0+)** | nao / Dynamic Yield / Algolia Recommend / Constructor.io search+discovery |
| **Causal inference platform (v1.13.0+)** | nao / Microsoft EconML Python causal ML / CausalML Uber Python / DoWhy Microsoft OS / ASOS Causal Inference retail |
| **Per-surface event taxonomy consistency (cross lens-31) (v1.13.0+)** | nao / shared schema cross-surface / + identity stitching cross-surface / + cross-surface taxonomy validation in CI |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Eixos novos v1.53.0+

Custo-por-usuario e custo-por-acao — que a Lente 19 modela como granularidade de unit economics — so viram MENSURAVEIS em producao quando os eventos de uso sao instrumentados junto com a atribuicao de custo. A taxonomy da Lente 19 declarava o desejo desse link ("Lente 26: Cost attribution analytics") mas a Lente 26 nao reciprocava. Este eixo fecha a reciprocidade: quando a Lente 19 declara granularidade alem do custo total, esta lente modela o contrato de join usage x custo.

| Eixo | Opcoes | Nota |
|------|--------|------|
| **Cost attribution instrumentation (v1.53.0+)** | nenhuma / usage-only (eventos de uso sem custo) / join usage x custo por acao-usuario (contrato de campos que torna cost-per-user + acao mensuravel) / dashboards de unit economics em producao | reciprocidade do link da taxonomy da Lente 19; ativo quando a Lente 19 declara granularidade alem de custo total (ou existe `lens-19-cost.phase-2.md`); o contrato de campos e o que liga o evento de uso a atribuicao de custo da Lente 19 |

## Arquetipos canonicos

### Arquetipo A — Solo Dev PostHog OS All-in-One

**Combinacao:**
- Taxonomia eventos: informal
- Coleta: apenas client-side SDK
- Warehouse: sem
- NSM: nao definida formalmente
- Framework experimentacao: nao OR A/B ad hoc
- Postura peeking: sem disciplina
- Catalogo experimentos: nao
- Event taxonomy framework: PostHog Data Management baseline
- Product analytics platform: PostHog OS modern stack all-in-one (analytics + flags + experiments + session replay)
- Web analytics platform: PostHog OR Plausible privacy-friendly
- CDP: nao
- Data warehouse: nao (PostHog native storage)
- Data transformation tool: nao
- Semantic layer: nao
- BI dashboards: PostHog built-in
- Reverse ETL: nao
- Experimentation platform: PostHog Experiments
- Statistical methods: Frequentist baseline
- Product analytics maturity: Counting raw events+dashboards
- NSM framework: nao OR loose definition
- Data Contracts: nao
- Privacy: Plausible cookieless

**Quando aplica:**
- Solo dev / hobby projects
- MVP early stage
- Privacy-first by default

**Tradeoffs:**
- Operational simplicity maxima.
- Single vendor lock-in (PostHog).
- Scalability limits emerge em > 1M events/month.

---

### Arquetipo B — Startup Mixpanel/Amplitude + Segment + GrowthBook A/B

**Combinacao:**
- Taxonomia eventos: convencao documentada via Segment Protocols
- Coleta: client-side SDK + server-side opt-in
- Warehouse: opt-in sink Snowflake
- NSM: definida + input metrics + guardrail
- Framework experimentacao: A/B com rigor estatistico baseline
- Postura peeking: proibido por convencao
- Catalogo experimentos: planilha OR GrowthBook native
- Event taxonomy framework: Segment Protocols tracking plan enforcement
- Product analytics platform: Mixpanel OR Amplitude industry leader
- Web analytics platform: GA4 baseline
- CDP: Segment Twilio
- Data warehouse: Snowflake cloud-native baseline
- Data transformation tool: dbt baseline
- Semantic layer: opt-in dbt Semantic Layer
- BI dashboards: Hex collaborative OR Metabase OS
- Notebooks platform: Hex collaborative
- Reverse ETL: opt-in Hightouch
- Experimentation platform: GrowthBook OS + LaunchDarkly Experimentation
- Statistical methods: Frequentist + opt-in Sequential mSPRT
- SRM detection: opt-in
- Data quality observability tool: dbt tests baseline + opt-in Great Expectations
- Product analytics maturity: Diagnostic funnels+cohorts+segmentation
- HEART framework: Engagement + Retention + Adoption
- AARRR: Activation + Retention + Revenue
- NSM framework: NSM + input metrics + guardrail
- Privacy-preserving analytics: PII-free events baseline
- Consent management platform: Cookiebot OR Termly
- Identity resolution strategy: Segment Identity baseline
- Session analysis tool: opt-in Hotjar OR PostHog Session Replay
- PLG metrics: Activation rate + Free-to-paid conversion

**Quando aplica:**
- Startup Series A-B (5-30 engineers)
- B2B/B2C SaaS web
- Modest experimentation cadence

**Tradeoffs:**
- Modern data stack baseline.
- Investment moderado em data team.
- Velocity solida.

---

### Arquetipo C — Mature SaaS dbt + Snowflake + Semantic Layer + Hightouch Reverse ETL

**Combinacao:**
- Taxonomia eventos: schema por evento + governanca + versionamento + deprecation
- Coleta: + server-side + CDP + reverse ETL para fechar loop
- Warehouse: + dbt + semantic layer
- NSM: + input metrics + counter metrics + guardrail metrics
- Framework experimentacao: A/B com rigor estatistico + sequential testing
- Postura peeking: mitigado via sequential testing
- Catalogo experimentos: ferramenta dedicada + governance colisao
- Event taxonomy framework: Snowplow Iglu Schema Registry + Amplitude Govern
- Product analytics platform: Amplitude industry leader
- CDP: Segment Twilio + Hightouch CDP warehouse-native
- Data warehouse: Snowflake cloud-native
- Lakehouse architecture: opt-in Snowflake Iceberg
- Data transformation tool: dbt de facto + opt-in SQLMesh
- Semantic layer: Cube + dbt Semantic Layer + MetricFlow dual
- BI dashboards: Looker enterprise + Hex collaborative + Lightdash dbt-native
- Notebooks platform: Hex + Mode Analytics dual
- Reverse ETL: Hightouch leader
- Experimentation platform: Statsig modern + Eppo statistics-first dual-stack
- Statistical methods: Frequentist + Bayesian + Sequential mSPRT + CUPED Microsoft + Stratified randomization
- SRM detection: sistemic
- Multi-armed bandit method: Thompson Sampling em content recommendations
- Data quality observability tool: Monte Carlo industry leader + dbt tests + Great Expectations triple
- Data lineage tool: DataHub LinkedIn OS + OpenLineage standard
- Product analytics maturity: Predictive forecasting+churn+LTV models
- HEART framework: completo (Happiness+Engagement+Adoption+Retention+Task success)
- AARRR: completo (Acquisition+Activation+Retention+Referral+Revenue)
- NSM framework: NSM + input + counter + guardrail completo
- Data Contracts: sistemic Producer-consumer contracts
- Data Products: opt-in discipline first-class deliverables
- Self-Serve Analytics maturity: sistemic via semantic layer + notebooks + governance
- Privacy-preserving analytics: PII-free events + Server-side hashing + Differential privacy opt-in
- Cookieless tracking: First-party identifiers + Server-side Conversion API
- Consent management platform: OneTrust enterprise OR Didomi
- Identity resolution strategy: Identity graph cross-device+cross-session
- Session analysis tool: FullStory enterprise OR LogRocket
- Feature usage analytics granularity: per-feature + Feature stickiness DAU/MAU
- PLG metrics: TTV + Activation rate + PQL + Expansion revenue + Free-to-paid conversion
- AI Analytics integration: LangSmith + Langfuse usage analytics (se AI)
- Streaming analytics platform: opt-in Tinybird real-time
- Marketing automation reverse ETL destination: Customer.io + Iterable + Klaviyo multi
- Per-surface event taxonomy consistency: shared schema cross-surface + identity stitching

**Quando aplica:**
- Mature SaaS ($10M-$100M ARR)
- 30-200 engineers
- Strong data team + analytics engineering

**Tradeoffs:**
- Quality maxima.
- Investment significativo em data team + tooling.
- Velocity solida + experimentation cadence high.

---

### Arquetipo D — PLG Product-Led Growth Activation Funnel Focus

**Combinacao:**
- Taxonomia eventos: schema + governance (PLG event taxonomy)
- Coleta: client + server + CDP
- Warehouse: + dbt + semantic layer
- NSM: PLG-focused (Activated users / TTV / Free-to-paid)
- Framework experimentacao: A/B com rigor + sequential
- Catalogo experimentos: ferramenta dedicada + PLG experiment cadence high
- Event taxonomy framework: Snowplow + custom PLG taxonomy
- Product analytics platform: Amplitude PLG focus OR Mixpanel
- Web analytics platform: GA4
- CDP: Segment OR RudderStack
- Data warehouse: Snowflake OR BigQuery
- Data transformation tool: dbt
- Semantic layer: dbt Semantic Layer + MetricFlow
- BI dashboards: Mode + Hex collaborative
- Reverse ETL: Hightouch dominante (PLG signals → Sales/Support)
- Experimentation platform: Statsig modern + LaunchDarkly Experimentation
- Statistical methods: Frequentist + CUPED + Stratified by segment
- SRM detection: sistemic
- Product analytics maturity: Predictive (churn + LTV models)
- HEART framework: Adoption + Retention + Task success focus
- AARRR: Activation + Retention + Revenue focus
- NSM framework: NSM PLG (Activated users) + input + guardrail
- Data Contracts: sistemic PLG events
- Privacy-preserving analytics: PII-free PLG events
- Cookieless tracking: First-party identifiers
- Identity resolution strategy: Anonymous → Activated → Paid funnel stitching
- Session analysis tool: FullStory PLG sessions analysis
- Feature usage analytics granularity: per-feature + Activation feature flags + Feature stickiness
- PLG metrics: TTV + Activation rate + PQL + Expansion revenue + Free-to-paid conversion completo
- Reverse ETL destination: Salesforce PLG signals + HubSpot + Customer.io behavioral
- Personalization engines: opt-in Dynamic Yield OR Algolia Recommend

**Quando aplica:**
- PLG companies (Notion / Figma / Linear style)
- Self-serve sign-up
- Bottom-up adoption motion

**Tradeoffs:**
- PLG metrics first-class.
- Investment data team significativo.
- Velocity experimentation alta.

---

### Arquetipo E — Marketplace Switchback + Causal Inference

**Combinacao:**
- Taxonomia eventos: schema + governance + marketplace-specific (supply + demand)
- Coleta: client + server + CDP + streaming
- Warehouse: + dbt + semantic layer
- NSM: marketplace-specific (GMV / Take rate / Active supply+demand)
- Framework experimentacao: A/B + multi-armed bandit + switchback + holdouts geograficos
- Postura peeking: mitigado sequential
- Catalogo experimentos: ferramenta + governance colisao marketplace
- Event taxonomy framework: Snowplow Iglu marketplace schema
- Product analytics platform: Amplitude OR Mixpanel
- CDP: Segment + RudderStack
- Data warehouse: Snowflake OR BigQuery
- Lakehouse architecture: Apache Iceberg
- Data transformation tool: dbt + SQLMesh
- Semantic layer: Cube + MetricFlow dual
- BI dashboards: Looker + Hex
- Notebooks platform: Hex + Databricks Notebooks Spark integrated
- Reverse ETL: Hightouch + Census
- Experimentation platform: Eppo statistics-first + custom switchback engine
- Statistical methods: Frequentist + Bayesian + Sequential + CUPED + Stratified + Cluster randomization + Difference-in-Differences DiD + Synthetic Control
- SRM detection: sistemic
- Multi-armed bandit method: Thompson Sampling content recommendations
- Switchback experiments: Time-based switching marketplace network effects
- Holdout geographies: Geographical holdout + Synthetic control
- Data quality observability tool: Monte Carlo
- Data lineage tool: DataHub
- Product analytics maturity: Causal experimentation+causal inference+uplift modeling
- Streaming analytics platform: Apache Kafka + Materialize streaming SQL + Tinybird
- OLAP cubes platform: Apache Pinot + Rockset
- Causal inference platform: Microsoft EconML + CausalML Uber + DoWhy
- Personalization engines: Algolia Recommend + Constructor.io
- Per-surface event taxonomy consistency: sistemic supply+demand sides

**Quando aplica:**
- Marketplace products (Uber + DoorDash + Lyft + Airbnb style)
- Network effects critical
- Causal inference required

**Tradeoffs:**
- Causal inference rigor maxima.
- Operational complexity alta.
- Investment data science team significativo.

---

### Arquetipo F — Privacy-First Cookieless First-Party Server-Side

**Combinacao:**
- Taxonomia eventos: schema + governance + PII-free strict
- Coleta: server-side dominante + first-party identifiers
- Warehouse: + dbt
- NSM: definida
- Framework experimentacao: A/B com rigor
- Event taxonomy framework: PostHog OS privacy-friendly OR Snowplow self-hosted
- Product analytics platform: PostHog OS self-hosted OR Plausible
- Web analytics platform: Plausible privacy-friendly OR Matomo OS self-hosted
- CDP: RudderStack OS self-hosted (privacy control)
- Data warehouse: Snowflake EU region OR BigQuery EU
- Data transformation tool: dbt
- Privacy-preserving analytics: Differential privacy + k-anonymity + PII-free events + Server-side hashing strict
- Cookieless tracking: First-party identifiers + Server-side Conversion API + Fingerprinting alternatives aggregated reporting
- Consent management platform: Cookiebot + Didomi GDPR-strict
- Identity resolution strategy: Anonymous focus + opt-in Identified
- Statistical methods: Frequentist + Bayesian
- BI dashboards: Metabase OS OR Apache Superset OS
- Session analysis tool: PostHog Session Replay OS (privacy-controlled)
- Per-surface event taxonomy consistency: privacy-aware cross-surface

**Quando aplica:**
- EU-focused / GDPR-strict
- Healthcare / financial regulated
- Privacy-first positioning

**Tradeoffs:**
- Compliance maxima.
- Insights tradeoff (less granular).
- Operational complexity self-hosted.

---

### Arquetipo G — AI-Native Eppo Sequential + CUPED + LangSmith Integration

**Combinacao:**
- Taxonomia eventos: schema + governance + AI-specific events (token+model+outcome)
- Coleta: client + server + CDP + AI tracing
- Warehouse: + dbt + semantic layer
- NSM: AI-native (AI feature adoption + outcome success)
- Framework experimentacao: A/B com rigor estatistico + sequential testing + multi-armed bandit (LLM routing) + CUPED
- Postura peeking: mitigado via sequential testing always-valid
- Catalogo experimentos: ferramenta + AI experiment cadence
- Event taxonomy framework: Snowplow + AI-specific schema
- Product analytics platform: Amplitude + PostHog AI analytics
- CDP: Segment + RudderStack
- Data warehouse: Snowflake + Snowflake Cortex AI integration
- Data transformation tool: dbt
- Semantic layer: dbt Semantic Layer + MetricFlow + AI metrics layer
- BI dashboards: Hex + Mode
- Reverse ETL: Hightouch (warehouse → AI feature personalization)
- Experimentation platform: Eppo statistics-first + Statsig dual + custom LLM A/B routing
- Statistical methods: Frequentist + Bayesian + Sequential mSPRT + Always-Valid Howard + CUPED + Stratified
- SRM detection: sistemic
- Multi-armed bandit method: Thompson Sampling LLM model routing (cheap-first cascade cross lens-21)
- Data quality observability tool: Monte Carlo + dbt tests
- Product analytics maturity: Causal + Predictive (AI outcome models)
- AI Analytics integration: LangSmith + Langfuse usage analytics + AI feature usage + cost tracking + outcome tracking + Helicone cost cross lens-19+21
- Causal inference platform: Microsoft EconML + DoWhy AI causal
- Personalization engines: Algolia Recommend (AI-powered)
- Streaming analytics platform: Tinybird real-time AI metrics
- Marketing automation reverse ETL: Customer.io behavioral + AI-personalized messaging

**Quando aplica:**
- AI-native products (chatbots / copilots / agentic)
- AI feature experimentation critical
- LLM model routing optimization

**Tradeoffs:**
- AI optimization rigor maxima.
- Investment AI analytics infrastructure.
- Cost+outcome+quality tradeoffs continuous.

---

## Anti-padroes cruzados

### Taxonomy mismatch

- **Eventos informais em multi-team.** Inconsistency chaos.
- **Eventos sem schema.** Garbage data.
- **Eventos sem versioning.** Breaking changes silent.

### Coleta mismatch

- **Apenas client-side em mobile.** Loss em fragmented sessions.
- **Sem server-side em pagamentos.** Conversion miscounted.
- **Sem deduplication via event_id.** Double counting.

### Warehouse mismatch

- **Sem warehouse em > 1M events/day.** OLTP overloaded.
- **dbt sem tests.** Data quality silent.
- **Sem semantic layer em > 10 dashboards.** Metric drift.

### NSM mismatch

- **NSM ausente em product-led.** No alignment.
- **NSM sem guardrails.** Local optimization destrutiva.

### Experimentation mismatch

- **A/B sem rigor estatistico.** False positives.
- **Peeking sem mitigation.** Inflated alpha.
- **Sem SRM check.** Broken allocation.
- **Multi-armed bandit em low-traffic.** Statistical power insuficiente.
- **A/B em marketplace network effects.** Cross-contamination.
- **Sem experiment catalog.** Colliding experiments.

### Privacy mismatch (cross lens-28)

- **PII em event properties.** GDPR/CCPA violation.
- **Sem consent management.** Compliance fail.
- **Cookieless sem migration plan.** Tracking deteriora.

### AI integration mismatch (cross lens-21)

- **AI feature usage sem analytics.** Cost+outcome blind.

### Per-surface mismatch

- **Mesmo evento nomeado diferente em web vs mobile.** Cross-surface analysis impossivel.

### Reverse ETL mismatch

- **Reverse ETL sem warehouse maturity.** Garbage propagated.

### Data Mesh mismatch

- **Data Mesh em small org.** Premature complexity.

### CUPED mismatch

- **CUPED em produtos novos sem historico.** Variance reduction inutil.

### Session replay mismatch

- **Session replay sem privacy masking.** PII vazada.

---

## Heuristicas de calibracao

### Taxonomy

- **Schema + governance em multi-team.**

### Warehouse

- **Snowflake / BigQuery em > $1M ARR.**
- **dbt baseline em transformation.**
- **Semantic layer em > 10 dashboards.**

### Experimentation

- **A/B com rigor + SRM + sequential testing mandatory em production.**

### Privacy

- **PII-free events + consent management mandatory em EU.**

### Per-surface

- **Shared schema cross-surface.**

---

## Regras de combinacao invalida (R1-R22)

### R1 — Eventos informais em multi-team
- **Padrao:** `team_count > 1 AND event_taxonomy == "informal"`
- **Acao:** AVISAR. Inconsistency chaos.

### R2 — Eventos sem schema em multi-surface
- **Padrao:** `multi_surface == true AND event_schema == "nao"`
- **Acao:** PAUSAR. Cross-surface analysis impossivel.

### R3 — Sem warehouse em high-volume
- **Padrao:** `daily_events > 1_000_000 AND warehouse == "nao"`
- **Acao:** PAUSAR. OLTP overloaded.

### R4 — dbt sem tests
- **Padrao:** `dbt_active == true AND dbt_tests == "nao"`
- **Acao:** AVISAR. Data quality silent.

### R5 — Sem semantic layer em > 10 dashboards
- **Padrao:** `dashboards_count > 10 AND semantic_layer == "nao"`
- **Acao:** AVISAR. Metric drift.

### R6 — NSM ausente em product-led
- **Padrao:** `business_model == "product_led" AND nsm == "nao"`
- **Acao:** AVISAR. No alignment.

### R7 — NSM sem guardrails
- **Padrao:** `nsm == "definida" AND guardrail_metrics == "nao"`
- **Acao:** AVISAR. Local optimization destrutiva.

### R8 — A/B sem rigor estatistico em production
- **Padrao:** `ab_active == true AND statistical_rigor == "nao"`
- **Acao:** PAUSAR. False positives.

### R9 — Peeking sem mitigation
- **Padrao:** `peeking_practiced == true AND sequential_testing == "nao"`
- **Acao:** PAUSAR. Inflated alpha.

### R10 — Sem SRM check
- **Padrao:** `ab_active == true AND srm_detection == "nao"`
- **Acao:** AVISAR. Broken allocation undetected.

### R11 — Multi-armed bandit em low-traffic
- **Padrao:** `bandit_active == true AND daily_traffic < 1000`
- **Acao:** AVISAR. Statistical power insuficiente.

### R12 — A/B em marketplace network effects
- **Padrao:** `marketplace == true AND ab_user_allocation == true`
- **Acao:** PAUSAR. Cross-contamination. Use switchback.

### R13 — Sem experiment catalog
- **Padrao:** `experiments_active > 3 AND experiment_catalog == "nao"`
- **Acao:** AVISAR. Colliding experiments.

### R14 — PII em event properties
- **Padrao:** `pii_in_events == true`
- **Acao:** PAUSAR. GDPR/CCPA violation cross lens-28.

### R15 — Sem consent management em EU
- **Padrao:** `eu_users == true AND consent_management == "nao"`
- **Acao:** PAUSAR. Compliance fail.

### R16 — Cookieless sem migration plan
- **Padrao:** `cookies_deprecating == true AND first_party_migration == "nao"`
- **Acao:** AVISAR. Tracking deteriora.

### R17 — AI feature usage sem analytics
- **Padrao:** `ai_feature_production == true AND ai_analytics == "nao"`
- **Acao:** AVISAR. Cost+outcome blind.

### R18 — Mesmo evento nomeado diferente em surfaces
- **Padrao:** `multi_surface == true AND event_naming_consistency == "nao"`
- **Acao:** PAUSAR. Cross-surface analysis impossivel.

### R19 — Reverse ETL sem warehouse maturity
- **Padrao:** `reverse_etl == true AND warehouse_maturity < "Walk"`
- **Acao:** AVISAR. Garbage propagated.

### R20 — Data Mesh em small org
- **Padrao:** `data_mesh == true AND team_count < 5`
- **Acao:** AVISAR. Premature complexity.

### R21 — CUPED em produto sem historico
- **Padrao:** `cuped_active == true AND user_history_days < 30`
- **Acao:** AVISAR. Variance reduction inutil.

### R22 — Session replay sem privacy masking
- **Padrao:** `session_replay == true AND privacy_masking == "nao"`
- **Acao:** PAUSAR. PII vazada.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-26-analytics/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 26)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-26/`
- **Agente da lente:** `agents/modeling/wave-8/lens-26-analytics.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross ~25kB). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=Solo Dev PostHog OS All-in-One, B=Startup Mixpanel/Amplitude + Segment + GrowthBook A/B, C=Mature SaaS dbt + Snowflake + Semantic Layer + Hightouch Reverse ETL, D=PLG Product-Led Growth Activation Funnel Focus, E=Marketplace Switchback + Causal Inference, F=Privacy-First Cookieless First-Party Server-Side, G=AI-Native Eppo Sequential + CUPED + LangSmith Integration). 12 categorias anti-padroes cruzados. 5 categorias heuristicas. 22 regras invalidas R1-R22. |
| 1.2.0 | 2026-07-16 | Eixo novo v1.53.0+ — Cost attribution instrumentation (join usage x custo por acao-usuario). Reciproca o link da Lente 19 (custo-por-usuario/acao mensuravel em producao). |
