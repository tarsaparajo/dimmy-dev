---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 9
lens_slug: "variability"
lens_name: "Modelagem de Variabilidade e Configuracao"
wave: 4
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 09: Modelagem de Variabilidade e Configuracao

**Tipo:** Documento canonico de lente — vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente.
**Consumidor primario:** agente `lens-09-variability` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-09-variability/axis-cross.md`.

---

## Filosofia

Esta lente modela **como o produto se adapta a diferentes contextos** — entitlements (quem pode acessar o que), feature flags (toggle de funcionalidades), A/B testing (experimentacao controlada), configuration (parametros por tenant/locale/ambiente), tiering (planos pago/free/enterprise), white-labeling (re-branding), localizacao (i18n + l10n), customization (overrides per cliente).

**Base teorica:** **Data-Driven Configuration**. Tudo que pode mudar por plano, tenant, usuario, contexto, ambiente, feature flag, experimento, regra comercial ou decisao operacional, com hierarquia de precedencia entre niveis (global → tenant → usuario → contexto), resolucao de conflitos, latencia de propagacao e governanca sobre quem altera cada nivel — **sem alterar codigo diretamente**.

**Distincao fundamental:** lens-09 modela **dimensoes de variacao** (tier, tenant, role, locale, feature flag, experiment) e **mecanismos de adaptacao** (entitlements engine, feature flag platform, A/B testing platform, policy engine, config service, theme system). Distinto de lens-20 (governance — policies regulatorias), lens-26 (analytics — measurement de experiments), lens-29 (content — localization de strings UI).

**Distincao tripla canonica:**
- **Entitlements** — o que cada cliente comprou e pode usar (features ligadas a produtos, add-ons, limites quantitativos, grace periods, efeitos de billing status).
- **Feature Flags** — rollout progressivo, segmentacao por tier, kill switches, experimentos.
- **Policies** — regras de autorizacao, compliance e decisao contextual multi-fator.

**Policy-as-Data (vs Policy-as-Code):** policies como **dados externos** a aplicacao, reutilizadas entre API, UI, workers, pipelines e agentes. Camada desacoplada da logica de negocio.

**Tiering de tenants** vai alem de features — dirige **topologia operacional**: nivel de isolamento, regiao permitida, politica de retencao, perfil de escalabilidade, SLO aplicavel, fila/pool de workers atribuido, modo de backup, nivel de auditoria.

**Schema-Driven Product:** UI (form schema, UI schema), workflows (workflow schema) e comportamento de agentes (agent prompt profile, model selection policy, tool access policy, guardrail profile, output contract) dirigidos por **metamodelo configuravel por tenant**.

**AI Runtime Configuration:** prompts, selecao de modelo, temperatura, guardrails e fallbacks gerenciados **fora do codigo**, com rollout gradual, segmentacao por audiencia, aprovacoes para mudancas em targeting e comparacao de variacoes por custo, latencia e metricas de satisfacao.

**Posicao na Pipeline:**
- **Onda:** 4 (Estrutura + Composicao)
- **Predecessoras:** Lente 22 (topology informa onde variability vive), Lente 14 (coupling informa boundaries)
- **Sucessoras:** Lente 20 (Governance — policy gates), Lente 25 (Release — progressive delivery via flags), Lente 26 (Analytics — experiment measurement), Lente 5 (Experience — entitlement-aware UX)
- **Fase 2 pos-Stack Gate:** Sim (entitlements engine + feature flag platform + experimentation platform sao stack-specific)

---

## Metodos e frameworks aplicaveis

### Feature Flags / Toggles

- **Feature Toggles (Pete Hodgson + Martin Fowler, 2017 article).** Canonical reference. Categorization: Release Toggles (short-lived) / Experiment Toggles (A/B) / Ops Toggles (kill-switch) / Permissioning Toggles (entitlements).
- **Feature Toggle Lifecycle.** Birth → Active → Sunset → Removed.
- **Feature Toggle Inventory.** Track active toggles + sunset dates.
- **Feature Toggle Platforms.** LaunchDarkly, Optimizely Rollouts, Split.io, ConfigCat, Unleash (open source), Flagsmith (open source), GrowthBook (open source), Statsig, Harness Feature Flags, AWS AppConfig + Evidently.
- **OpenFeature (CNCF).** Open standard for feature flagging.
- **Local-only flags.** Static config files.
- **Remote flags.** Server evaluates rules.
- **Client-side flags.** Browser/mobile evaluates locally.
- **Server-side flags.** Backend evaluates.
- **Bootstrap flags.** Initial state from server, then updates real-time.

### A/B testing + Experimentation

- **A/B Testing.** Two variants comparison.
- **Multivariate Testing (MVT).** Multiple variations.
- **Multi-Armed Bandit.** Adaptive allocation (Thompson Sampling, UCB, Epsilon-Greedy).
- **CUPED (Controlled Experiments using Pre-Experiment Data — Microsoft).** Variance reduction technique.
- **Sequential Testing.** Statistical testing during experiment (Always Valid Inference).
- **Statistical Significance.** p-value, confidence intervals.
- **Frequentist vs Bayesian.** Two paradigms.
- **Bayesian A/B Testing.** GrowthBook, Eppo defaults.
- **Holdout Groups.** Long-term measurement.
- **Experimentation Platforms.** Optimizely, GrowthBook, Eppo, Statsig, Amplitude Experiment, LaunchDarkly Experimentation, Split, VWO, Convert, Adobe Target.
- **Sample Ratio Mismatch (SRM).** Detection of imbalanced assignment.
- **Power Analysis.** Pre-experiment calculation.
- **MDE (Minimum Detectable Effect).**
- **Guardrail Metrics.** Metrics that should not regress during experiment.
- **OEC (Overall Evaluation Criterion).** Composite metric.

### Entitlements + Authorization

- **RBAC (Role-Based Access Control).** Roles → Permissions.
- **ABAC (Attribute-Based Access Control).** Subject/Resource/Action/Environment attributes.
- **ReBAC (Relationship-Based Access Control).** Google Zanzibar pattern. Relations between entities.
- **PBAC (Policy-Based Access Control).** Generalized.
- **Google Zanzibar.** Distributed authorization system (2019 paper).
- **OpenFGA (CNCF).** Open-source Zanzibar implementation.
- **SpiceDB (AuthZed).** Zanzibar-inspired.
- **Permify.** Zanzibar-inspired.
- **Warrant (now Permit.io).** Zanzibar-inspired.
- **OPA (Open Policy Agent — CNCF).** General-purpose policy engine. Rego language.
- **Cedar (AWS).** Policy language.
- **Casbin.** Access control library multi-language.
- **AuthZ Standards.** XACML, RBAC NIST.
- **Authorization Concerns.** Multi-tenancy isolation + tier-based gating + role-based + relationship-based.

### Pricing tiers + Plans

- **Pricing Tier Patterns.** Free / Starter / Professional / Enterprise.
- **Freemium.** Free tier + paid upgrade.
- **Usage-Based Pricing.** Pay-per-use.
- **Seat-Based Pricing.** Per user.
- **Hybrid Pricing.** Combination.
- **Plan as Entitlement.** Plan = bundle of features + limits.
- **Soft Limits / Hard Limits.** Warning vs blocking.
- **Quota Management.** Track + enforce limits.
- **Metering.** Usage tracking.
- **Billing Integration.** Stripe Billing, Recurly, Chargebee, Paddle, Lago (open source), Orb.

### Configuration management

- **Config as Code (12-Factor App).** Config in environment.
- **Config Service.** Centralized config (Spring Cloud Config, AWS AppConfig, Consul KV).
- **Hierarchical Config.** Defaults / environment / tenant / user.
- **Hot Reload.** Reload without restart.
- **Validation.** Schema validation (JSON Schema, ProtoBuf).
- **Versioning.** Config versions + rollback.
- **Secrets vs Config.** Secrets em vault separado.
- **Environment-Specific Config.** Dev / Staging / Prod.
- **Tenant-Specific Config.** Per-tenant overrides.
- **GitOps for Config.** Config in Git, deploy via PR.

### i18n + l10n

- **i18n (Internationalization).** Code prepared for multiple locales.
- **l10n (Localization).** Translation + cultural adaptation per locale.
- **Locale.** Language + region (en-US, pt-BR, ar-SA).
- **Translation Management Systems (TMS).** Lokalise, Crowdin, Phrase, Smartling, Transifex, POEditor, Localize.
- **Translation Memory.** Reuse of past translations.
- **CAT Tools (Computer-Assisted Translation).**
- **ICU Message Format.** Plural + gender + select.
- **Fluent (Mozilla).** Modern translation format.
- **gettext (.po files).** Classic format.
- **Number / Date / Currency Formatting.** Locale-specific.
- **RTL Support.** Right-to-Left (Arabic, Hebrew).
- **Bidirectional Text (BiDi).**
- **Pseudo-localization.** Testing i18n readiness.
- **Locale Adaptation Module.** Centralized locale-aware logic.

### Theming + White-labeling

- **Theme System.** Design tokens + CSS variables + theme provider.
- **Design Tokens (W3C draft).** Standardized variables for design.
- **Style Dictionary (Amazon).** Token translation tool.
- **CSS Variables.** Runtime theme switching.
- **CSS-in-JS Themes.** styled-components, emotion themes.
- **Dark Mode + Light Mode + Custom Themes.**
- **White-label Architecture.** Per-tenant branding (logo, colors, copy).
- **Brand Templates.** Reusable branding.
- **Email Templates per Tenant.**

### Variability modeling formal

- **Software Product Lines (SPL) — Clements & Northrop.** Family of products from common platform.
- **Feature Models (Kang FODA 1990).** Hierarchical feature trees.
- **Cardinality-Based Feature Models.**
- **Orthogonal Variability Model (OVM — Pohl-Bockle-vanderLinden).**
- **Decision Models.** Variability via decisions.
- **Aspect-Oriented Programming (AOP).** Cross-cutting concerns.
- **Domain-Specific Languages (DSL).** For variability expression.

### Experiment culture

- **Hypothesis-Driven Development.**
- **Continuous Experimentation.**
- **Trustworthy Online Experiments (Kohavi-Tang-Xu 2020 book).**
- **HEART Framework (Google).** Happiness / Engagement / Adoption / Retention / Task success.
- **AARRR Pirate Metrics.** Acquisition / Activation / Retention / Referral / Revenue.
- **North Star Metric.**

### Policy as Code

- **OPA Rego language.** Policy-as-code.
- **Cedar Language (AWS).**
- **Casbin language.**
- **Sentinel (HashiCorp).**
- **Conftest.** Test OPA policies.
- **Policy Bundle Distribution.** OPA, Cedar.

### Multi-tenancy variability

- **Tenant Isolation Models.** Cross-reference lens-03.
- **Tenant-Specific Variability.** Per-tenant features + config + theme.
- **Tenant Tier Mapping.** Tenant → Plan → Entitlements.

### Tiering de tenants — topologia operacional

- **Tier dirige topologia operacional alem de features.** Canonical (do framework).
- **Tier-driven isolation level.** Shared / dedicated schema / dedicated DB / dedicated infra.
- **Tier-driven region permitida.** Data sovereignty per tier.
- **Tier-driven retention policy.** Data retention windows per tier.
- **Tier-driven scalability profile.** Autoscaling caps per tier.
- **Tier-driven SLO aplicavel.** Different SLOs per tier (free vs enterprise).
- **Tier-driven worker pool.** Dedicated queues per tier.
- **Tier-driven backup mode.** Backup frequency + retention per tier.
- **Tier-driven audit level.** Audit detail per tier (cross lens-20).

### Runtime control de produto

- **Runtime Control Patterns.**
- **Percentual de rollout.** % de traffic exposto a feature.
- **Operational Thresholds.** CPU/memory/latency caps configuravel runtime.
- **Fallback provider.** Switch entre providers em runtime.
- **Timeouts por integracao.** Configuravel sem deploy.
- **Limites de retry.** Configuravel runtime.
- **Circuit breaker policy.** Configuravel runtime.
- **Comportamento de degradacao.** Configuravel runtime.
- **Flags de emergencia por tenant.** Kill-switch per tenant.
- **Validadores de configuracao.** Schema + business rules.
- **Rollback automatico associado a alarmes.** Watcher + auto-revert.

### Schema-Driven Product

- **Schema-Driven UI (form schema, UI schema).** JSON Schema-driven forms (react-jsonschema-form, formily, JSONForms, AntD ProForm).
- **Schema-Driven Workflows (workflow schema).** BPMN-as-data + workflow definitions as config.
- **Schema-Driven Agents.**
  - **Agent prompt profile.** Prompt template as data.
  - **Model selection policy.** Which LLM per use case as data.
  - **Tool access policy.** Which tools agent can use as data.
  - **Guardrail profile.** Per-tenant guardrail config.
  - **Output contract.** Expected structure of LLM output as schema.
- **JSON Schema / Yup / Zod / Joi** — schema validation tools.
- **OpenAPI / JSON Schema as schema-driven API definition.**

### Metadata-Driven Product

- **Metadata-Driven** (canonical do framework).
- **Metadata-driven Tables.** Salesforce object architecture.
- **Metadata-driven Forms.**
- **Metadata-driven Workflows.**
- **Metadata-driven Reports.**

### AI Runtime Configuration

- **AI Runtime Configuration (canonical do framework).** Prompts/model/temperature/guardrails/fallbacks gerenciados fora do codigo.
- **Prompt Management Platforms.** PromptLayer, Helicone, Langfuse, Phoenix Arize, Pezzo, Mirascope.
- **Prompt Versioning.** Semver per prompt.
- **Prompt A/B Testing.** Compare variants by output quality + cost + latency.
- **Model Selection Policy as Config.** Which model per query class.
- **Temperature/Top-P as Config.**
- **Guardrails as Config.** Per-tenant safety policies.
- **Fallback Policy as Config.** Provider failover rules.
- **AI Rollout Gradual.** Progressive rollout of new prompt/model.
- **AI Audience Segmentation.** Different prompts per cohort.
- **AI Eval-Driven Promotion.** Promote new prompt only if eval passes.

### Entitlements deep — billing-aware

- **Grace Periods.** Tolerance after payment failure.
- **Billing Status Effects.** Active / Trialing / Past Due / Canceled / Paused effects em entitlements.
- **Add-ons.** Optional features per add-on purchase.
- **Bundles.** Grouped features.
- **Custom Plans.** Enterprise-negotiated.
- **Entitlement Decisioning.** Synchronous vs cached vs eventually-consistent.

### Hierarquia + propagacao + conflitos

- **Hierarquia de precedencia.** Global → Tenant → User → Context.
- **Resolucao de conflitos.** Merge strategy quando multiple levels define mesma chave.
- **Propagation Patterns.** Eager (push) / Lazy (pull) / Hybrid (cache TTL).
- **Latencia de propagacao.** Time-to-effect quando config muda.
- **Governanca de mudanca.** Quem pode alterar cada nivel + audit.

---

## Vocabulario canonico

### Feature Flags

- **Feature Toggle / Feature Flag.**
- **Toggle Categories** (Release / Experiment / Ops / Permissioning).
- **Toggle Lifecycle** (Birth / Active / Sunset / Removed).
- **Toggle Inventory.**
- **Local vs Remote vs Client-side vs Server-side flags.**
- **Bootstrap flags.**

### A/B Testing

- **A/B Test / Multivariate Test (MVT) / Multi-Armed Bandit.**
- **Variant / Control / Treatment.**
- **CUPED / Sequential Testing.**
- **Frequentist vs Bayesian.**
- **Statistical Significance / p-value / Confidence Interval.**
- **Holdout Group.**
- **Sample Ratio Mismatch (SRM).**
- **Power Analysis / MDE / Guardrail Metrics / OEC.**
- **Always Valid Inference.**

### Entitlements

- **RBAC / ABAC / ReBAC / PBAC.**
- **Google Zanzibar / OpenFGA / SpiceDB / Permify / Permit.io.**
- **OPA / Cedar / Casbin / XACML.**
- **Role / Permission / Resource / Action / Subject / Environment.**

### Pricing

- **Plan / Tier / Quota / Metering.**
- **Soft Limit vs Hard Limit.**
- **Freemium / Usage-Based / Seat-Based / Hybrid.**
- **Pay-per-use / Per-seat.**

### Config

- **12-Factor Config.**
- **Hierarchical Config.**
- **Hot Reload.**
- **GitOps for Config.**
- **Secrets vs Config.**

### i18n + l10n

- **Locale (language + region).**
- **TMS (Translation Management System).**
- **ICU Message Format / Fluent / gettext.**
- **RTL / BiDi.**
- **Pseudo-localization.**
- **Locale Adaptation Module.**

### Theming

- **Design Tokens / CSS Variables / Theme Provider.**
- **White-label / Brand Templates.**
- **Dark Mode / Light Mode / Custom Themes.**

### Variability modeling

- **Software Product Line (SPL).**
- **Feature Model (FODA).**
- **Cardinality-Based Feature Model.**
- **Orthogonal Variability Model (OVM).**

### Anti-padroes nomeados

- **Toggle Hell.** Flags nunca removidos acumulam.
- **Permission Soup.** Permissions ad-hoc sem model.
- **Pricing Tier Explosion.** Tiers demais.
- **i18n Afterthought.** Localization adicionada tardiamente.
- **Theme Override Hell.** Themes sem token system.

---

## Praticas recomendadas

### Feature Flags

- **Feature Toggle inventory tracked.** Sem isso, flags acumulam.
- **Toggle lifecycle com sunset dates.** Auto-cleanup quando sunset.
- **Toggle categories explicitas** (Release / Experiment / Ops / Permissioning).
- **OpenFeature como abstraction layer.** Avoids vendor lock-in.
- **Server-side flags preferred para feature toggles criticos.**
- **Client-side flags para UI-only changes.**

### A/B Testing

- **Power Analysis pre-experiment.** Avoid underpowered tests.
- **Guardrail Metrics declared.** Detect regressions.
- **SRM detection automatica.** Detect imbalanced assignment.
- **CUPED para variance reduction.**
- **Bayesian + frequentist mix consciente.**
- **Holdout groups para long-term measurement.**
- **Experimentation platform com integration analytics (lens-26).**

### Entitlements

- **Authorization model explicito** (RBAC / ABAC / ReBAC / mix).
- **Google Zanzibar / OpenFGA em scale + complex relationships.**
- **OPA Rego para policy-as-code.**
- **Cedar (AWS) em ambiente AWS.**
- **Multi-tenancy isolation + tier-based + role-based combinados.**
- **Entitlement decisions cacheadas com TTL apropriado.**

### Pricing tiers

- **Plan como bundle (features + limits).**
- **Quota enforcement no edge ou middleware.**
- **Soft limits com upgrade prompts.**
- **Metering em todo billable event.**
- **Billing integration com stripe billing OR similar.**

### Config

- **12-Factor App config baseline.**
- **Hierarchical config (defaults → env → tenant → user).**
- **GitOps for config em production.**
- **Secrets em vault separado.**
- **Hot reload em config changes (no restart needed).**

### i18n

- **i18n setup desde Day 1 se multi-locale planned.**
- **ICU Message Format para plural + gender.**
- **TMS (Lokalise/Crowdin/Phrase) para workflow translation.**
- **Pseudo-localization em CI para detect hardcoded strings.**
- **RTL support em todos UI components quando multi-locale RTL.**
- **Locale Adaptation Module centralizado.**

### Theming

- **Design tokens via W3C draft OR Style Dictionary.**
- **CSS Variables para runtime theme switching.**
- **Theme provider em componentes.**
- **White-label architecture com per-tenant branding.**

### Variability modeling

- **Feature Model em produtos com variability heavy.**
- **OVM em large product lines.**
- **AOP para cross-cutting variability.**

### Policy

- **OPA Rego para policy-as-code.**
- **Cedar em AWS.**
- **Policy bundles distributed.**

---

## Anti-padroes

### Feature Flags

- **Toggle Hell.** Flags nunca removidos. Code paths explode.
- **Toggle sem sunset date.** Technical debt accumulator.
- **Client-side flag em decisao critica security.** Bypass facil.
- **Server-side flag para UI-only.** Latency penalty.
- **Feature toggle abuse.** All-flags-on-for-test em production.

### A/B Testing

- **Underpowered tests.** False negatives.
- **SRM ignorado.** Biased results.
- **Multiple comparisons sem correction.** False positives.
- **Peeking p-values.** Always Valid Inference necessario.
- **Guardrail metrics ausentes.** Regressions invisible.
- **HARKing (Hypothesizing After Results Known).** Confirmation bias.

### Entitlements

- **Permission Soup.** Ad-hoc permissions sem model.
- **Hardcoded role checks em codigo.** Inflexivel.
- **RBAC quando ReBAC needed.** Wrong tool.
- **Entitlement check no client only.** Bypass facil.
- **No cache de entitlements.** Performance hit.

### Pricing

- **Pricing Tier Explosion.** Demais tiers.
- **Quota sem metering.** Cant enforce.
- **Hard limits sem warning.** Bad UX.
- **Tier downgrade sem grace period.**

### Config

- **Config em codigo.** 12-Factor violation.
- **Secrets em config plain.** Security risk.
- **No validation de config.** Runtime surprises.
- **No hot reload.** Restart needed for config change.

### i18n

- **i18n Afterthought.** Hardcoded strings em codigo.
- **String concatenation em traducoes.** Breaks word order.
- **No pseudo-localization em CI.** Hardcoded strings escape.
- **RTL nao testado.** Layout broken in production.
- **Hardcoded date/number formats.** Locale violations.

### Theming

- **Theme Override Hell.** Themes sem tokens.
- **Inline styles bypassing theme.** Inconsistency.
- **CSS variables em styles.** Specificity hell.

### Variability modeling

- **No feature model em complex variability.** Combinatorial explosion.
- **AOP overuse.** Spaghetti via aspects.

---

## Gatilhos de deteccao

### Explicita

- **Feature flag termos:** "feature flag", "feature toggle", "LaunchDarkly", "Optimizely", "Split.io", "Unleash", "Flagsmith", "ConfigCat", "Statsig", "OpenFeature".
- **A/B testing termos:** "A/B test", "experimentation", "MVT", "Multi-Armed Bandit", "Bayesian", "CUPED", "SRM", "MDE", "OEC", "GrowthBook", "Eppo", "Amplitude Experiment".
- **Entitlements termos:** "RBAC", "ABAC", "ReBAC", "Zanzibar", "OpenFGA", "SpiceDB", "OPA", "Cedar", "Casbin", "policy engine", "authorization".
- **Pricing termos:** "tier", "plan", "freemium", "usage-based", "quota", "metering", "Stripe Billing", "billing integration".
- **Config termos:** "12-Factor", "config service", "AWS AppConfig", "Spring Cloud Config", "Consul KV", "hot reload", "GitOps".
- **i18n termos:** "i18n", "l10n", "locale", "ICU Message Format", "Fluent", "RTL", "TMS", "Lokalise", "Crowdin", "Phrase", "Translation Memory".
- **Theming termos:** "design tokens", "Style Dictionary", "white-label", "dark mode", "theme provider", "CSS variables".
- **SPL termos:** "Software Product Line", "Feature Model", "FODA", "OVM", "Orthogonal Variability".

### Implicita

- **Briefing menciona "planos" / "tiers" / "pago vs free":** entitlements + pricing.
- **Briefing menciona "experimentos" / "rollout gradual":** feature flags + A/B testing.
- **Briefing menciona "multi-idioma" / "global":** i18n + l10n.
- **Briefing menciona "white-label" / "branding":** theming.
- **Briefing menciona "configuracao por cliente":** hierarchical config.
- **Briefing menciona "permissoes complexas":** ReBAC + policy engine.
- **Briefing menciona "compliance regional":** locale-based variability.

---

## Heuristicas finais

### Feature Flags

- **Toggle inventory + sunset dates mandatorios.**
- **OpenFeature como abstraction (vendor portability).**
- **Server-side flags para critical decisions.**

### A/B Testing

- **Power Analysis pre-experiment sempre.**
- **Guardrail metrics declared.**
- **SRM detection automatica.**
- **CUPED para variance reduction.**

### Entitlements

- **ReBAC (Zanzibar/OpenFGA) em complex relationships.**
- **OPA Rego para policy-as-code.**
- **Cache entitlements com TTL.**

### Pricing

- **Plan = bundle (features + limits).**
- **Metering all billable events.**
- **Soft limits com upgrade prompts.**

### Config

- **12-Factor baseline.**
- **Hierarchical (defaults → env → tenant → user).**
- **Secrets em vault separado.**

### i18n

- **i18n Day 1 se multi-locale planned.**
- **ICU Message Format.**
- **Pseudo-localization em CI.**

### Theming

- **Design tokens via Style Dictionary.**
- **CSS Variables para runtime.**

### SPL

- **Feature Model em complex variability.**
- **AOP para cross-cutting.**

---

## Conexao com lentes irmas

### Upstream

- **Lente 22 — Systems.** Topology informa onde variability live.
- **Lente 14 — Coupling.** Coupling informa boundaries.

### Downstream

- **Lente 20 — Governance.** Policy gates + compliance. **Termos:** Policy, OPA Rego, Cedar.
- **Lente 25 — Release Engineering.** Progressive delivery via flags. **Termos:** Feature Toggle, Canary.
- **Lente 26 — Analytics.** Experiment measurement. **Termos:** A/B Test, OEC, Guardrail Metric.
- **Lente 5 — Experience.** Entitlement-aware UX. **Termos:** Tier, Plan, Entitlement.
- **Lente 29 — Content.** Localization de strings. **Termos:** i18n, l10n, Locale.

### Irmas Onda 4

- **Lente 10 — Structural** (`lens-10-structural`)
- **Lente 12 — Integrations** (`lens-12-integrations`)

### Vocabulario compartilhado

- **Feature Toggle / Feature Flag** — lens-09 (canonical), lens-14 (coupling pattern), lens-25 (release). Convencao: canonical aqui.
- **Entitlement / Plan / Tier** — lens-09 (canonical), lens-05 (UX impl). Convencao: canonical aqui.
- **A/B Test / Experiment** — lens-09 (canonical), lens-26 (analytics). Convencao: canonical aqui.
- **OPA Rego / Cedar / Casbin** — lens-09 (variability), lens-20 (governance). Convencao: canonical aqui.
- **RBAC / ABAC / ReBAC / Zanzibar / OpenFGA** — lens-09 (canonical), lens-20 (compliance). Convencao: canonical aqui.
- **Locale / i18n / l10n** — lens-09 (canonical), lens-29 (content impl). Convencao: canonical aqui.
- **Design Tokens / Theme** — lens-09 (variability), lens-07 (components). Convencao: pattern aqui; component impl em lens-07.
- **White-label** — lens-09 (canonical), lens-31 (surfaces). Convencao: pattern aqui.
- **Quota / Metering** — lens-09 (canonical), lens-19 (cost). Convencao: pattern aqui; billing em lens-19.

### Anti-padroes de fronteira

- **Modelar billing impl tecnica aqui.** Pertence a lens-19.
- **Modelar policy regulatoria aqui.** Pertence a lens-20.
- **Modelar UI theme impl aqui.** Pertence a lens-07.
- **Modelar content i18n strings aqui.** Pertence a lens-29.

---

## Limites

- **Billing impl tecnica** — lens-19.
- **Policy regulatoria** — lens-20.
- **UI theme impl** — lens-07.
- **Content i18n strings** — lens-29.
- **Analytics impl** — lens-26.
- **Stack feature flag platform** — Stack Gate.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-09-variability/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 9)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-09/`
- **Agente da lente:** `agents/modeling/wave-4/lens-09-variability.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa com riqueza canonica (taxonomy 25kB+). ~100 termos + 70 metodos/frameworks (Feature Toggles Hodgson+Fowler 2017, 12 platforms LaunchDarkly/Optimizely/Split/ConfigCat/Unleash/Flagsmith/GrowthBook/Statsig/Harness/AppConfig+Evidently, OpenFeature CNCF, A/B Testing + MVT + Multi-Armed Bandit Thompson/UCB/Epsilon-Greedy, CUPED Microsoft, Sequential Testing/Always Valid Inference, Bayesian, SRM detection, Power Analysis, MDE, Guardrail Metrics, OEC, 10 experimentation platforms, Trustworthy Online Experiments Kohavi-Tang-Xu 2020, HEART Google + AARRR + North Star, RBAC/ABAC/ReBAC/PBAC, Google Zanzibar 2019 paper, OpenFGA/SpiceDB/Permify/Permit.io, OPA Rego CNCF + Cedar AWS + Casbin, XACML, Pricing Tier Patterns + Freemium + Usage-Based + Seat-Based + Hybrid, Plan as Entitlement, Soft/Hard Limits, Quota Management + Metering, Billing 6 platforms Stripe/Recurly/Chargebee/Paddle/Lago/Orb, 12-Factor Config + Config Service + Hierarchical + Hot Reload + Validation + Versioning + GitOps, i18n + l10n + Locale + TMS 6 platforms Lokalise/Crowdin/Phrase/Smartling/Transifex/POEditor, ICU Message Format + Fluent Mozilla + gettext, RTL + BiDi + Pseudo-localization + Locale Adaptation Module, Theme System + Design Tokens W3C + Style Dictionary Amazon + CSS Variables + CSS-in-JS Themes, Dark/Light/Custom Themes, White-label Architecture + Brand Templates, SPL Clements-Northrop + FODA Kang 1990 + Cardinality-Based + OVM Pohl-Bockle-vanderLinden, AOP, DSL, OPA Rego + Cedar + Casbin + Sentinel HashiCorp + Conftest + Policy Bundle Distribution). 24 praticas + 22 anti-padroes + 8 categorias heuristicas + 5 lentes downstream + 9 termos compartilhados + 4 anti-padroes de fronteira + 6 limites. |
