---
type: lens_portal_taxonomy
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

# Portal Taxonomy — Lente 26: Modelagem de Dados de Produto e Experimentacao

**Companheiro:** `_core/MODELING_PORTAL/core/lens-26-analytics/axis-cross.md`.

## Filosofia

**Comportamento de Usuario como Evidencia Quantitativa.** Distinta de Observabilidade (Lente 17, saude operacional) e de Dados transacionais (Lente 3, persistencia de negocio). Modela a disciplina pela qual o uso real do produto vira sinal acionavel para decisoes de produto, marketing, monetizacao.

**Taxonomia de Eventos como Vocabulario Compartilhado.** O caos classico — mesmo ato do usuario rastreado de tres formas diferentes por tres times — se previne com taxonomia versionada, schema por evento, governanca de quem pode adicionar/alterar eventos. _Tracking Plan_ como artefato versionado igual a codigo de producao.

**Single Source of Truth Analitica via Data Warehouse + Semantic Layer.** Pipeline ELT (Extract-Load-Transform): coleta + warehouse (Snowflake/BigQuery/Databricks/Redshift) + dbt transformacao + semantic layer (Cube/dbt Semantic Layer/MetricFlow). _Usuario ativo_ definido uma vez, consumido por dashboards, notebooks, reverse ETL, IA — todos veem a mesma metrica.

**North Star Metric + Camadas de Metricas (Sean Ellis).** North star metric unica refletindo valor entregue. Input metrics influenciaveis. Counter metrics protegendo contra otimizacao local destrutiva. Guardrail metrics que nao podem degradar. Funis (ativacao+retencao+engajamento+monetizacao) como molduras de analise. AARRR Pirate Metrics (Dave McClure 2007). HEART framework (Google).

**Experimentacao Controlada com Rigor Estatistico.** A/B com alocacao consistente por unidade. Sample size + MDE calculados. Sequential testing OR alpha spending para mitigar peeking. CUPED variance reduction. SRM detection. Catalogo de experimentos para evitar colisao. Distincao A/B vs Multi-Armed Bandit vs Switchback vs Holdout geografico.

**Reverse ETL Fecha o Loop Analitico-Operacional.** Metricas do warehouse alimentando produto, marketing, suporte, CRM, agentes IA. Hightouch/Census. Activation segment lists. Personalization signals.

**Data Mesh + Data Products (Zhamak Dehghani 2019).** Em scale, dominios sao donos dos dados como produto. Self-serve infra + federated governance.

## Termos canonicos

### Event Taxonomy Frameworks

- **Amplitude Taxonomy Playbook.** Industry reference for event naming.
- **Mixpanel Naming Conventions.** Object-Action pattern.
- **Snowplow Iglu Schema Registry.** Schema-first taxonomy.
- **Segment Protocols.** Tracking plan enforcement.
- **RudderStack Tracking Plan.** OS tracking plan.
- **Amplitude Govern.** Schema governance.
- **PostHog Data Management.** OS taxonomy + governance.

### Event Naming Conventions

- **Object-Action.** "user signed_up", "subscription created", "feature used".
- **Past tense.** Events are facts that happened.
- **Snake_case OR camelCase consistent.**
- **Standard properties:** event_id (idempotency), user_id, anonymous_id, tenant_id, timestamp, source, version, context.

### Product Analytics Platforms

- **Amplitude.** Industry leader product analytics.
- **Mixpanel.** Event-based analytics pioneer.
- **Heap.** Auto-capture (no tracking plan needed).
- **PostHog.** OS modern stack — analytics + feature flags + experiments + session replay + surveys + AI analytics.
- **June.** B2B SaaS metrics specialized.
- **Pendo.** Product analytics + product-led + in-app guidance.
- **Userpilot.** Product analytics + user onboarding.
- **FullStory.** Digital experience + session replay.
- **Sprig.** Surveys + research integrated analytics.
- **Hotjar.** Heatmaps + session recordings + surveys.
- **Smartlook.** Session replay.

### Web Analytics

- **Google Analytics 4 (GA4).** Successor of Universal Analytics. Event-based.
- **Adobe Analytics.** Enterprise.
- **Matomo.** OS + self-hosted.
- **Plausible Analytics.** Privacy-friendly OS.
- **Fathom Analytics.** Privacy-friendly commercial.
- **Simple Analytics.** Privacy-friendly.
- **Umami.** OS privacy-friendly.
- **Cloudflare Web Analytics.** Privacy-friendly.

### Customer Data Platforms (CDP)

- **Segment Twilio.** Industry leader CDP.
- **RudderStack.** OS Segment alternative.
- **mParticle.** Enterprise CDP.
- **Tealium AudienceStream.** Enterprise.
- **Treasure Data.** Enterprise.
- **BlueConic.** CDP.
- **Lytics.** CDP.
- **Hightouch CDP.** Warehouse-native CDP.
- **Census.** Reverse ETL + CDP.

### Data Warehouses

- **Snowflake.** Cloud-native data warehouse leader.
- **Google BigQuery.** GCP serverless.
- **Databricks Lakehouse.** Spark + Delta Lake.
- **Amazon Redshift.** AWS-native.
- **Microsoft Synapse Analytics.** Azure data warehouse.
- **Firebolt.** High-performance.
- **ClickHouse.** OS columnar.
- **MotherDuck.** DuckDB serverless cloud.
- **DuckDB.** OS in-process analytics DB.

### Lakehouse Architecture

- **Databricks + Delta Lake.** Original lakehouse.
- **Apache Iceberg.** Netflix open table format.
- **Apache Hudi.** Uber open table format.
- **Snowflake Iceberg.** Iceberg integration.
- **BigQuery + Iceberg.** GCP Iceberg.

### Data Transformation (T in ELT)

- **dbt (data build tool).** Modern de facto for SQL-based transformation.
- **Dataform.** Google acquired (now in BigQuery).
- **Coalesce.** Visual SQL transformation.
- **SQLMesh.** Modern dbt alternative with native versioning.

### Semantic Layer

- **Cube.** Semantic layer + caching + APIs.
- **dbt Semantic Layer + MetricFlow.** dbt-native semantic layer.
- **Lightdash + dbt.** dbt-native BI with semantic layer.
- **Looker LookML.** Looker semantic modeling.
- **AtScale.** Enterprise semantic layer.
- **Trino + Hyper.** Salesforce open data.
- **Holistics.** Modern BI + semantic layer.

### BI Tools / Dashboards

- **Looker (Google).** Enterprise BI with LookML.
- **Tableau (Salesforce).** Industry leader visualization.
- **Power BI (Microsoft).** Microsoft ecosystem.
- **Hex.** Notebook + dashboards collaborative.
- **Mode Analytics.** Notebooks + dashboards (Thoughtspot acquired).
- **Metabase.** OS BI.
- **Apache Superset.** OS BI.
- **Sigma Computing.** Cloud-native BI.
- **Preset.** Commercial Superset.
- **Lightdash.** dbt-native BI.
- **ThoughtSpot.** Search-based analytics.
- **Looker Studio (formerly Data Studio).** Free Google.
- **Evidence.dev.** OS code-based BI.

### Notebooks

- **Jupyter.** Industry standard.
- **Hex.** Collaborative.
- **Deepnote.** Modern collaborative.
- **Mode Analytics.** SQL + Python.
- **Databricks Notebooks.** Spark integrated.
- **Google Colab.** Free notebooks.
- **Observable.** JavaScript notebooks.

### Reverse ETL

- **Hightouch.** Reverse ETL leader.
- **Census.** Reverse ETL.
- **Polytomic.** Reverse ETL.
- **Grouparoo.** OS (now part of Airbyte).
- **RudderStack Reverse ETL.**

### Experimentation Platforms

- **Optimizely.** Industry leader experimentation.
- **VWO (Visual Website Optimizer).** Visual editor experimentation.
- **AB Tasty.** Experimentation.
- **Convert.com.** Experimentation.
- **LaunchDarkly Experimentation.** Feature flags + experiments.
- **Statsig.** Modern experimentation + feature flags + analytics.
- **GrowthBook.** OS modern experimentation + feature flags.
- **Eppo.** Modern statistics-first experimentation.
- **Split.io.** Feature flags + experiments.
- **Amplitude Experiment.** Amplitude-integrated.
- **PostHog Experiments.** OS PostHog-native.
- **Microsoft Experimentation Platform (ExP).** Microsoft internal (research papers).

### Statistical Methods

- **Frequentist.** Null hypothesis testing + p-values + confidence intervals + power analysis.
- **Bayesian.** Posterior probability + credible intervals + sequential analysis.
- **Sequential testing.**
  - **mSPRT (Lai 1979).** Mixture Sequential Probability Ratio Test.
  - **Group Sequential Testing (GST).** Pocock + O'Brien-Fleming.
  - **Always-Valid p-values (Howard et al 2018).** Anytime confidence sequences.
- **CUPED (Microsoft 2013 Deng et al).** Controlled-experiment Using Pre-Experiment Data — variance reduction 30-50%.
- **Stratified randomization.** Block by segment for balance.
- **Difference-in-Differences (DiD).** Causal inference quasi-experimental.
- **Synthetic Control.** Causal inference (Abadie 2003+).
- **Interleaving.** Search ranking experiments (Netflix).
- **Cluster randomization.** For network effects (Facebook).

### Sample Ratio Mismatch (SRM)

- **Chi-square test for traffic split sanity.** Detects broken allocation.
- **Industry rule:** SRM detected = invalidate experiment.

### Multi-Armed Bandit

- **Thompson Sampling.** Bayesian bandit.
- **Upper Confidence Bound (UCB).** Auer 2002.
- **Epsilon-greedy.** Simple exploration.
- **Use cases:** High exploration cost (content recommendations).

### Switchback Experiments

- **Network effects + marketplaces.** Allocation per user contaminates.
- **Time-based switching.** Treatment vs control alternates.
- **Uber + DoorDash + Lyft published research.**

### Holdout Geographies / Synthetic Control

- **Geographical holdout.** Treatment region vs control region.
- **Synthetic control.** Weighted combination of control regions.

### Data Quality / Data Observability

- **Monte Carlo Data Observability.** Industry leader.
- **Great Expectations.** OS data testing.
- **Soda Data Reliability.** Data quality monitoring.
- **Anomalo.** Modern data quality.
- **Datafold.** Data diffs + monitoring.
- **Bigeye.** Data observability.
- **dbt tests.** Built-in data tests.

### Data Lineage

- **OpenLineage.** OS standard.
- **DataHub LinkedIn.** OS metadata platform.
- **Marquez.** OS lineage.
- **Amundsen LinkedIn.** OS data discovery.
- **Atlan.** Modern data catalog.
- **Alation.** Enterprise data catalog.
- **Collibra.** Enterprise data governance.

### Reverse ETL Destinations

- **CRMs:** Salesforce, HubSpot.
- **Marketing automation:** Marketo, Customer.io, Braze, Intercom, Iterable, Klaviyo.
- **Communication:** Slack, Email.
- **AI:** Snowflake Cortex, OpenAI, Anthropic.
- **Productivity:** Notion, Airtable.
- **Custom APIs:** Webhooks + Custom destinations.

### Product Analytics Maturity (Reforge)

- **Counting.** Raw events + dashboards.
- **Diagnostic.** Funnels + cohorts + segmentation.
- **Predictive.** Forecasting + churn prediction + LTV models.
- **Causal.** Experimentation + causal inference + uplift modeling.

### HEART Framework (Google)

- **Happiness.** Satisfaction (NPS+CSAT).
- **Engagement.** Frequency + intensity.
- **Adoption.** New users.
- **Retention.** Returning users.
- **Task success.** Completion rate.

### AARRR Pirate Metrics (Dave McClure 2007)

- **Acquisition.** How users find us.
- **Activation.** First good experience.
- **Retention.** Coming back.
- **Referral.** Telling others.
- **Revenue.** Monetization.

### North Star Metric Framework (Sean Ellis)

- **NSM.** Single metric reflecting product value delivered.
- **Input metrics.** Levers influencing NSM.
- **Counter metrics.** Protect against local optimization.
- **Guardrail metrics.** Don't degrade.

### Data Contracts (Andrew Jones)

- **Producer-consumer contracts for data products.**
- **Schema enforcement at producer side.**
- **Versioning + deprecation policy for data products.**
- **Tools:** Avro + Protobuf + JSON Schema + Open Data Contract Standard.

### Data Mesh (Zhamak Dehghani 2019)

- **4 Principles:** Domain-oriented + Data as product + Self-serve data infra + Federated computational governance.
- **Tools enabling Data Mesh:** dbt + Snowflake + Hightouch + Atlan + Trino.

### Data Products

- **First-class deliverables.** Treated like software with discoverability + SLA + ownership.
- **Data product owner role.**

### Activity Schema (Ahmed Aly)

- **Single time-series table model.** Customer activity stream.
- **Activity entries.** customer + ts + activity + feature_json.

### Privacy-Preserving Analytics (Cross Lens-28)

- **Differential privacy.** Apple Privacy + Google Privacy Sandbox.
- **k-anonymity.** Generalization to N+ users.
- **PII-free events.** No PII em event properties.
- **Server-side hashing.** User identifiers hashed.

### Cookieless Tracking

- **First-party identifiers.** Server-side cookies.
- **Server-side tracking.** Conversion API Facebook + Server-side GTM Google.
- **Fingerprinting alternatives.** Aggregated reporting.

### GDPR/CCPA Compliance Analytics

- **Consent management platforms (CMPs):** OneTrust + Didomi + Cookiebot + Termly + Iubenda + TrustArc + Usercentrics.
- **Consent-aware tracking.**
- **Right to be forgotten data deletion.**

### Identity Resolution

- **Anonymous + Identified user stitching.**
- **Identity graph.** Cross-device + cross-session identity.
- **Tools:** Amplitude Identity + Segment Identity + RudderStack Identity Resolution.

### Cohort Analysis

- **Retention curves.** Day-1 + Day-7 + Day-30 retention.
- **LTV cohorts.** Lifetime value by cohort.

### Funnels Analysis

- **Conversion + drop-off identification.**
- **Multi-step funnels with time windows.**

### Path Analysis / Journey Mapping

- **User journey discovery.**
- **Pathfinder Amplitude + Heap.**

### Session Analysis

- **Session replay.** Hotjar + FullStory + LogRocket + Smartlook + PostHog Session Replay + Sentry Session Replay.
- **Heatmaps.** Hotjar + Crazy Egg + Mouseflow.
- **Frustration signals.** Rage clicks + dead clicks + error clicks.

### Feature Usage Analytics

- **Adoption tracking per feature.**
- **Feature stickiness ratio (DAU/MAU per feature).**

### Product-Led Growth (PLG) Metrics

- **Time to value (TTV).**
- **Activation rate.**
- **Product Qualified Lead (PQL).**
- **Expansion revenue.**
- **Free-to-paid conversion.**

### AI Analytics Integration (Cross Lens-21)

- **LangSmith + Langfuse usage analytics.**
- **AI feature usage + cost tracking + outcome tracking.**

### Streaming Analytics

- **Apache Kafka + Kafka Streams.** Stream processing.
- **Apache Flink.** Stream processing.
- **Materialize.** Streaming SQL.
- **Tinybird.** Real-time analytics platform.
- **ksqlDB Confluent.** Streaming SQL.

### OLAP Cubes / Real-Time Analytics

- **Apache Druid.** OLAP.
- **Apache Pinot LinkedIn.** OLAP.
- **Rockset.** OLAP cloud.
- **ClickHouse.** Columnar OLAP.

### Marketing Automation (Reverse ETL Destinations)

- **Customer.io.** Behavioral marketing.
- **Iterable.** Cross-channel.
- **Braze.** Customer engagement.
- **Intercom.** Customer messaging.
- **Klaviyo.** Email + SMS marketing.

### Personalization Engines

- **Dynamic Yield.** Personalization.
- **Algolia Recommend.** Recommendations.
- **Constructor.io.** Search + discovery.

### Causal Inference Platforms

- **Microsoft EconML.** Python causal ML.
- **CausalML Uber.** Python causal ML.
- **DoWhy Microsoft.** OS causal inference.
- **ASOS Causal Inference.** Retail causal.

## Heuristicas de modelagem

### Quando taxonomia formal

- **Single team / single surface** = convencao documentada OK.
- **Multi-team / multi-surface** = schema por evento + governance mandatory.
- **Multi-tenant SaaS** = + versioning + deprecation policy.

### Quando warehouse vs OLTP

- **OLTP direct query** apenas em < 10k events/day.
- **Warehouse** apos $1M ARR OR > 100k events/day.
- **dbt transformation** baseline em warehouse.
- **Semantic layer** apos > 10 dashboards OR multi-team consumption.

### Quando A/B vs Bandit vs Switchback

- **A/B classico** = hipotese binaria + decisao discreta + > 1k users/variant.
- **Multi-armed bandit** = exploration cost alto + continuous optimization (content recs).
- **Switchback** = network effects (marketplaces).
- **Holdout geo** = randomization fina impossivel.

### Quando sequential testing

- **Peeking inevitavel** = sequential testing OR alpha spending mandatory.

### Quando CUPED

- **Pre-experiment data disponivel.** Variance reduction 30-50%.

### Quando reverse ETL

- **Apos warehouse maturity.** Loop fechado quando metricas viram acoes.

### NSM discipline

- **NSM definida + input + counter + guardrail** em product-led companies.

## Referencias bibliograficas

### Product Analytics

- **Croll, Alistair + Yoskovitz, Benjamin. _Lean Analytics_.** O'Reilly 2013.
- **McClure, Dave. "Pirate Metrics".** 500 Startups 2007. AARRR framework.
- **Reforge frameworks.** reforge.com.

### Experimentation

- **Kohavi, Ron + Tang, Diane + Xu, Ya. _Trustworthy Online Controlled Experiments_.** Cambridge 2020. Microsoft researchers.
- **Deng, Xu, Kohavi 2013.** "Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data". CUPED paper.
- **Howard et al 2018.** "Uniform, nonparametric, non-asymptotic confidence sequences". Always-valid p-values.

### Data Mesh

- **Dehghani, Zhamak. _Data Mesh_.** O'Reilly 2022.
- **Dehghani, Zhamak.** "How to Move Beyond a Monolithic Data Lake to a Distributed Data Mesh". 2019 blog.

### Data Contracts

- **Jones, Andrew. _Driving Data Quality with Data Contracts_.** Packt 2023.

### dbt / Analytics Engineering

- **dbt Labs documentation.**
- **Analytics Engineering Guide.** Locally Optimistic + Modern Data Stack.

### North Star Metric

- **Ellis, Sean.** GrowthHackers founder.

### Privacy Analytics

- **Apple Differential Privacy.**
- **Google Privacy Sandbox.**

## Ferramentas e plataformas

### Product Analytics
- **Amplitude.** Industry leader.
- **Mixpanel.** Event-based pioneer.
- **PostHog.** OS modern stack.

### Warehouses
- **Snowflake.** Cloud-native leader.
- **BigQuery.** GCP serverless.
- **Databricks.** Lakehouse.

### Transformation
- **dbt.** De facto.

### Semantic Layer
- **Cube.** Semantic + caching.
- **dbt Semantic Layer + MetricFlow.** dbt-native.

### BI
- **Looker.** Enterprise.
- **Hex.** Collaborative notebooks.
- **Metabase / Superset.** OS.

### Reverse ETL
- **Hightouch.** Leader.
- **Census.** Alternative.

### Experimentation
- **Statsig + GrowthBook.** Modern stack.
- **Eppo.** Statistics-first.
- **Optimizely.** Enterprise.

### Data Quality
- **Monte Carlo.** Industry leader.
- **dbt tests + Great Expectations.** OS baseline.

### Data Lineage
- **DataHub.** OS LinkedIn.
- **OpenLineage.** Standard.

### CDP
- **Segment + RudderStack.** Top tier.

### Session Replay
- **PostHog Session Replay.** OS.
- **FullStory + LogRocket.** Commercial.

## Anti-padroes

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

## Conexoes com outras lentes

- **Lente 3 (Dados):** Transactional vs analytical separation.
- **Lente 5 (Experiencia):** Behavioral evidence informs UX.
- **Lente 9 (Variabilidade):** Feature flags + A/B testing integration.
- **Lente 11 (Eventos):** Event-driven shares ingestion infra.
- **Lente 15 (Oportunidades):** Quantitative signals.
- **Lente 17 (Observabilidade):** Shared collection infra + separated audience.
- **Lente 18 (Evolucao):** Sunset telemetria-driven.
- **Lente 19 (Custo):** Margin per segment + unit economics.
- **Lente 20 (Governanca):** Data governance + privacy.
- **Lente 21 (Harness):** AI feature usage analytics.
- **Lente 24 (Posicionamento):** Segment analysis + go-to-market.
- **Lente 28 (Privacy):** Consent management + PII-free events.
- **Lente 31 (Surfaces):** Cross-surface taxonomy consistency.

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (~48kB). Event Taxonomy Frameworks (Amplitude+Mixpanel+Snowplow Iglu+Segment Protocols+RudderStack Tracking Plan+Amplitude Govern+PostHog Data Management), Event Naming Conventions, Product Analytics Platforms (Amplitude+Mixpanel+Heap+PostHog+June+Pendo+Userpilot+FullStory+Sprig+Hotjar+Smartlook), Web Analytics (GA4+Adobe+Matomo+Plausible+Fathom+Simple+Umami+Cloudflare), CDPs (Segment+RudderStack+mParticle+Tealium+Treasure Data+BlueConic+Lytics+Hightouch+Census), Data Warehouses (Snowflake+BigQuery+Databricks+Redshift+Synapse+Firebolt+ClickHouse+MotherDuck+DuckDB), Lakehouse (Databricks Delta Lake+Apache Iceberg+Apache Hudi+Snowflake Iceberg+BigQuery Iceberg), Data Transformation (dbt+Dataform+Coalesce+SQLMesh), Semantic Layer (Cube+dbt Semantic Layer+MetricFlow+Lightdash+Looker LookML+AtScale+Holistics), BI Tools (Looker+Tableau+Power BI+Hex+Mode+Metabase+Superset+Sigma+Preset+Lightdash+ThoughtSpot+Looker Studio+Evidence.dev), Notebooks, Reverse ETL (Hightouch+Census+Polytomic+Grouparoo+RudderStack), Experimentation Platforms (Optimizely+VWO+AB Tasty+Convert+LaunchDarkly+Statsig+GrowthBook+Eppo+Split.io+Amplitude Experiment+PostHog Experiments+Microsoft ExP), Statistical Methods (Frequentist+Bayesian+Sequential mSPRT+GST+Always-Valid Howard+CUPED Deng Microsoft 2013+Stratified+DiD+Synthetic Control+Interleaving Netflix+Cluster), SRM detection, Multi-Armed Bandit, Switchback experiments, Holdout geographies, Data Quality (Monte Carlo+Great Expectations+Soda+Anomalo+Datafold+Bigeye+dbt tests), Data Lineage (OpenLineage+DataHub+Marquez+Amundsen+Atlan+Alation+Collibra), Reverse ETL Destinations, Product Analytics Maturity Reforge (Counting+Diagnostic+Predictive+Causal), HEART framework Google, AARRR McClure 2007, North Star Metric Ellis, Data Contracts Jones, Data Mesh Dehghani 2019, Data Products, Activity Schema Aly, Privacy-Preserving Analytics cross lens-28, Cookieless Tracking, GDPR/CCPA Compliance, Identity Resolution, Cohort Analysis, Funnels Analysis, Path Analysis, Session Analysis, Feature Usage Analytics, PLG Metrics, AI Analytics Integration cross lens-21, Streaming Analytics (Kafka Streams+Flink+Materialize+Tinybird+ksqlDB), OLAP Cubes (Druid+Pinot+Rockset+ClickHouse), Marketing Automation, Personalization Engines, Causal Inference Platforms (EconML+CausalML+DoWhy+ASOS). Bibliografia Croll+Yoskovitz/McClure/Reforge/Kohavi+Tang+Xu/Deng+Xu+Kohavi CUPED/Howard et al/Dehghani Data Mesh/Jones Data Contracts/Ellis NSM. |
