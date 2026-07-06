---
type: lens_portal_axis_cross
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

# Portal Axis-Cross — Lente 09: Modelagem de Variabilidade e Configuracao

**Companheiro:** `_core/MODELING_PORTAL/core/lens-09-variability/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 9). Arquetipos representam combinacoes coerentes. Decisoes sobre **Separacao entitlements/flags/policies + Hierarquia de precedencia + Policy engine + Schema-driven posture + Tiering operacional + AI runtime config + Validacao de mudanca** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Separacao entitlements/flags/policies** | sem distincao / distincao logica mesma ferramenta / distincao fisica ferramentas diferentes |
| **Hierarquia de precedencia** | unica global / global→tenant / global→tenant→user→context |
| **Politica de propagacao** | eager push / lazy pull / hibrido com cache TTL / eager (push) / lazy (pull) |
| **Policy engine** | no codigo / OPA externo / Cedar / Casbin / proprio |
| **Policy-as-Data vs Policy-as-Code** | code only / data only / hybrid |
| **Postura schema-driven** | nao / parcial em forms / completa (UI + workflows + agents) / parcial em formularios dinamicos |
| **Tiering de tenants** | sem tiers / tiers so de features / tiers de features + topologia operacional / so de features |
| **AI runtime config** | hard-coded / versionados em arquivo / gerenciados externamente como artefato primeira classe / nao (prompts hard-coded) |
| **Validacao de mudanca** | sem / schema validation / + dry-run em staging / + rollback automatico por alarme |
| **Separacao entre entitlements / feature flags / policies** | sem distincao / logica mas mesma ferramenta / fisica com ferramentas diferentes |
| **Modelo de policy engine** | policies no codigo / OPA externo / Cedar / Casbin / proprio |
| **Validacao de mudanca de configuracao** | sem / schema / + dry-run em staging / + rollback automatico por alarme |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Feature flag platform (v1.13.0+)** | nenhum / LaunchDarkly / Optimizely Rollouts / Split.io / ConfigCat / Unleash / Flagsmith / GrowthBook / Statsig / Harness Feature Flags / AWS AppConfig+Evidently / Harness |
| **OpenFeature abstraction (v1.13.0+)** | nao / opt-in / sistemico (CNCF vendor portability) |
| **Feature Toggle categories (v1.13.0+)** | indistinto / Release+Experiment+Ops+Permissioning (4 canonical Hodgson-Fowler) |
| **Feature Toggle lifecycle (v1.13.0+)** | sem tracking / inventory / + sunset dates / + auto-cleanup |
| **Experimentation platform (v1.13.0+)** | nenhum / Optimizely / GrowthBook / Eppo / Statsig / Amplitude Experiment / LaunchDarkly Experimentation / Split / VWO / Convert / Adobe Target / LaunchDarkly Exp |
| **A/B testing methodology (v1.13.0+)** | frequentist / Bayesian / Multi-Armed Bandit (Thompson Sampling/UCB/Epsilon-Greedy) / Sequential Always Valid Inference |
| **Variance reduction (v1.13.0+)** | nao / CUPED (Microsoft) / CUPED Microsoft |
| **SRM detection (v1.13.0+)** | nao / opt-in / automatica em CI |
| **Power Analysis (v1.13.0+)** | nao / opt-in / mandatory pre-experiment |
| **Guardrail metrics (v1.13.0+)** | nao / opt-in / sistemico em todos experiments |
| **Holdout groups (v1.13.0+)** | nao / opt-in / sistemico para long-term measurement |
| **OEC (Overall Evaluation Criterion) (v1.13.0+)** | nao / opt-in / sistemico declared per experiment |
| **Authorization model (v1.13.0+)** | hardcoded if/switch / RBAC / ABAC / PBAC / mix |
| **ReBAC implementation (v1.13.0+)** | nao / Google Zanzibar architecture / OpenFGA (CNCF) / SpiceDB (AuthZed) / Permify / Permit.io / Zanzibar |
| **Policy engine product (v1.13.0+)** | nao / OPA Rego (CNCF) / Cedar (AWS) / Casbin / Sentinel (HashiCorp) / proprio |
| **Pricing model (v1.13.0+)** | unico tier / freemium / usage-based / seat-based / hybrid |
| **Tier features dimensions (v1.13.0+)** | nao / features per tier / + quota limits per tier / + topology operacional per tier (isolation + region + retention + SLO + worker pool + backup + audit) |
| **Soft vs Hard limits (v1.13.0+)** | hard limits only / soft + upgrade prompts / + grace periods + billing-aware |
| **Metering posture (v1.13.0+)** | nao / per billable event / + cost tracking / + AI metering (tokens/inference) |
| **Billing integration (v1.13.0+)** | manual / Stripe Billing / Recurly / Chargebee / Paddle / Lago (open source) / Orb |
| **Entitlement decisioning (v1.13.0+)** | per request DB hit / cached + TTL / pre-computed materialized |
| **Grace periods (v1.13.0+)** | nao / per tier / per billing event |
| **Config delivery (v1.13.0+)** | static (deploy) / config service centralized / GitOps |
| **Config service product (v1.13.0+)** | nao / Spring Cloud Config / AWS AppConfig / Consul KV / etcd / HashiCorp Vault / Vault |
| **Config hierarchy (v1.13.0+)** | flat / hierarchical (defaults → env → tenant → user → context) |
| **Hot reload (v1.13.0+)** | nao (restart needed) / opt-in per service / sistemico |
| **Secrets management (v1.13.0+)** | misturado com config / vault separado (HashiCorp Vault / AWS Secrets Manager / Azure Key Vault / GCP Secret Manager) |
| **Config validation (v1.13.0+)** | nao / schema-validation / + dry-run / + rollback on alarm |
| **i18n posture (v1.13.0+)** | single locale / opt-in / i18n Day 1 sistemico |
| **Translation format (v1.13.0+)** | gettext / ICU Message Format / Fluent (Mozilla) / proprio |
| **TMS product (v1.13.0+)** | nao / Lokalise / Crowdin / Phrase / Smartling / Transifex / POEditor / Localize |
| **RTL support (v1.13.0+)** | nao / parcial / completo Day 1 (Locale Adaptation Module) |
| **Pseudo-localization em CI (v1.13.0+)** | nao / opt-in / sistematica |
| **Theming approach (v1.13.0+)** | hardcoded / CSS variables / Design Tokens (W3C draft) + Style Dictionary (Amazon) / + theme provider runtime |
| **White-label maturity (v1.13.0+)** | nao / per-tenant logo+colors / completa (logos+colors+copy+templates+emails) |
| **Dark mode + custom themes (v1.13.0+)** | nao / dark/light only / + custom themes per tenant |
| **SPL adoption (v1.13.0+)** | nao / opt-in / Feature Model (FODA Kang 1990) / Orthogonal Variability Model (Pohl-Bockle-vanderLinden) |
| **AOP usage (v1.13.0+)** | nao / opt-in / sistemico em cross-cutting |
| **Prompt management platform (v1.13.0+)** | nao / PromptLayer / Helicone / Langfuse / Phoenix Arize / Pezzo / Mirascope |
| **Prompt versioning (v1.13.0+)** | nao / semver / + audit trail |
| **Prompt A/B testing (v1.13.0+)** | nao / manual / via platform |
| **Model selection as config (v1.13.0+)** | hardcoded / per env / per tenant + per query class |
| **Guardrails as config (v1.13.0+)** | hardcoded / config / per tenant config |
| **AI rollout gradual (v1.13.0+)** | nao / opt-in / sistemico (canary + audience segmentation + eval promotion) |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Variability Minimal (CRUD-Simples)

**Combinacao:**
- Separacao entitlements/flags/policies: sem distincao
- Hierarquia: unica global
- Propagacao: eager push
- Policy engine: no codigo (if/switch)
- Schema-driven: nao
- Tiering: sem tiers
- AI runtime config: hard-coded
- Feature flag platform: nenhum
- Authorization: hardcoded
- Pricing: unico tier
- Config: static (deploy)
- i18n: single locale
- Theming: hardcoded

**Quando aplica:**
- MVP early stage
- Single tenant
- Single locale
- No experimentation

**Tradeoffs:**
- Simplicity maxima.
- Refactor inevitavel ao crescer.

---

### Arquetipo B — SaaS B2B Mainstream

**Combinacao:**
- Separacao: distincao logica mesma ferramenta
- Hierarquia: global → tenant → user
- Propagacao: hibrido (cache TTL)
- Policy engine: OPA externo
- Policy-as-Data: hybrid
- Schema-driven: parcial em forms
- Tiering: tiers de features + quota limits
- AI runtime config: versionados em arquivo
- Feature flag platform: LaunchDarkly OR Unleash
- OpenFeature abstraction: opt-in
- Feature Toggle categories: + Experiment + Ops
- Toggle lifecycle: inventory + sunset dates
- Experimentation: GrowthBook OR Statsig
- Methodology: Bayesian
- Authorization: RBAC + ABAC
- Pricing: Freemium + Usage-Based
- Tier features: features + quota
- Soft limits: + upgrade prompts
- Metering: per billable event
- Billing integration: Stripe Billing
- Config delivery: config service
- Config service: AWS AppConfig
- Hierarchy config: hierarchical
- Hot reload: opt-in
- Secrets: Vault separado
- i18n: i18n Day 1 sistemico (3-5 locales)
- TMS: Lokalise
- Theming: Design Tokens + CSS Variables
- White-label: per-tenant logo+colors

**Quando aplica:**
- B2B SaaS mainstream
- Multi-tenant
- 3-10 tiers
- Multi-locale 3-5
- Experimentation active

**Tradeoffs:**
- Variability proporcional.
- LaunchDarkly + GrowthBook + Stripe Billing stack canonico.

---

### Arquetipo C — Enterprise Multi-Tenant Compliance

**Combinacao:**
- Separacao: distincao fisica ferramentas diferentes
- Hierarquia: global → tenant → user → context
- Policy engine: OPA Rego sistemico + Cedar AWS
- Policy-as-Data: sistemico
- Schema-driven: completa (UI + workflows + agents)
- Tiering: tiers de features + topologia operacional (isolation + region + retention + SLO + worker pool + backup + audit)
- AI runtime config: gerenciados externamente
- Validacao de mudanca: + dry-run + rollback automatico
- Authorization: ReBAC (Google Zanzibar / OpenFGA)
- Pricing: hybrid (usage + seats + tiers)
- Metering: + cost tracking + AI metering
- Grace periods: per tier + per billing event
- Config: GitOps
- Secrets: Vault HSM-backed
- i18n: i18n Day 1 sistemico (10+ locales + RTL)
- White-label: completa
- SPL: Feature Model (FODA)
- Prompt management: Langfuse OR PromptLayer
- AI rollout: sistemico

**Quando aplica:**
- Enterprise SaaS regulated (banking, healthcare, gov)
- Compliance heavy
- Multi-tenant scale (>1000 tenants)
- Multi-region + multi-locale + AI-Native

---

### Arquetipo D — AI-Native Variability (Schema + Prompt Heavy)

**Combinacao:**
- Schema-driven: completa (UI + workflows + agents)
- AI runtime config: gerenciados externamente como artefato primeira classe
- Prompt management: Langfuse / PromptLayer / Helicone / Phoenix Arize
- Prompt versioning: + audit trail
- Prompt A/B testing: via platform
- Model selection: per tenant + per query class
- Guardrails as config: per tenant
- AI rollout gradual: sistemico (canary + audience + eval promotion)
- Policy engine: OPA OR Cedar para tool access policy + guardrail profile
- Authorization: ReBAC (agent acessa quais resources)
- Pricing: usage-based (tokens)
- Metering: AI metering (tokens/inference)

**Quando aplica:**
- AI-Native products
- Multi-agent systems
- Tenant-customized AI flows

---

### Arquetipo E — Experimentation-Heavy / Growth Product

**Combinacao:**
- Feature flag platform: Statsig OR LaunchDarkly Experimentation
- Toggle categories: Release + Experiment + Ops + Permissioning
- Experimentation: Statsig OR Optimizely
- Methodology: Bayesian + Sequential Always Valid Inference
- Variance reduction: CUPED
- SRM detection: automatica
- Power Analysis: mandatory
- Guardrail metrics: sistemico
- Holdout groups: long-term measurement
- OEC: explicit
- HEART OR AARRR frameworks: explicit
- North Star Metric: declared

**Quando aplica:**
- Growth-focused consumer apps
- Continuous experimentation culture
- Trustworthy Online Experiments (Kohavi)

---

### Arquetipo F — Multi-Locale Global (i18n Heavy)

**Combinacao:**
- i18n: Day 1 sistemico (10+ locales + RTL)
- Translation format: ICU Message Format
- TMS: Smartling OR Lokalise enterprise
- RTL: completo Day 1
- Pseudo-localization: sistematica em CI
- Locale Adaptation Module: centralized
- Theming: Design Tokens + locale-aware
- White-label: per-region + per-tenant
- Hierarchy config: + locale dimension
- Bidirectional Text (BiDi): supported

**Quando aplica:**
- Global consumer products
- Multi-region B2B
- Compliance regional (data sovereignty)

---

### Arquetipo G — Schema-Driven Platform (Headless)

**Combinacao:**
- Schema-driven: completa
- Metadata-Driven: sistemico
- Config service: hierarchical
- Hot reload: sistemico
- Theming: Design Tokens + runtime switching
- White-label: completa
- Pricing: per-platform usage
- Authorization: ABAC + ReBAC (multi-tenant headless)

**Quando aplica:**
- Headless platforms (CMS, commerce, identity)
- Customizable per-tenant via metadata
- White-label enterprise

---

## Anti-padroes cruzados

### Separation mismatch

- **Tudo via feature flags.** Entitlements/policies misturados gera bagunca.
- **Distincao logica sem distincao fisica em scale.** Mesma ferramenta vira gargalo.

### Hierarquia mismatch

- **Hierarquia profunda sem precedence rules explicit.** Conflitos silenciosos.
- **Latencia de propagacao indefinida.** UX surpresa.

### Policy engine mismatch

- **Policies hardcoded em codigo + claim de policy-as-data.** Inconsistencia.
- **OPA Rego sem testing (Conftest).** Production bugs.
- **Cedar em ambiente nao-AWS.** Reduced ecosystem.

### Schema-driven mismatch

- **Schema-driven everything sem governance.** Schema sprawl.
- **Schema-driven UI sem validation.** Bad UX.
- **Schema-driven workflows sem versioning.** Breaking changes silenciosos.

### Tiering mismatch

- **Tier explosion (>10 tiers).** Pricing confusion.
- **Tiering so de features sem topology.** Loses scalability differentiation.
- **Topology tier sem isolation real.** Compliance violation.

### AI runtime config mismatch

- **Prompts hard-coded em production AI.** Cant iterate.
- **AI rollout sem eval promotion gates.** Quality drift.
- **Prompt versioning sem audit trail.** Compliance gap.
- **Model selection hardcoded em multi-LLM strategy.** Cant rotate.

### Validation mismatch

- **Config changes sem validation.** Production breaks.
- **Validation sem dry-run em staging.** Cant catch issues pre-prod.
- **Validation sem rollback automatico.** Manual recovery slow.

### Feature flag mismatch

- **Toggle Hell (flags nunca removidos).** Code paths explode.
- **Client-side flag em security decision.** Bypass facil.
- **No OpenFeature abstraction em multi-platform.** Vendor lock-in.

### A/B testing mismatch

- **Underpowered tests.** False negatives.
- **SRM ignorado.** Biased results.
- **Multiple comparisons sem correction.** False positives.
- **Peeking p-values.** Always Valid Inference necessario.
- **Guardrail metrics ausentes.** Regressions invisible.

### Authorization mismatch

- **RBAC quando ReBAC needed.** Wrong tool.
- **Permission Soup (ad-hoc permissions).** Sem model.
- **Entitlement check no client only.** Bypass.

### Pricing mismatch

- **Quota sem metering.** Cant enforce.
- **Hard limits sem grace periods.** Bad UX em billing failures.
- **Pricing tier sem alignment com features+topology.** Mismatch valor.

### Config mismatch

- **Secrets em config plain.** Security risk.
- **No hierarchical config em multi-tenant.** Cant override.
- **No hot reload em production-critical config.** Restart needed.

### i18n mismatch

- **i18n Afterthought.** Hardcoded strings.
- **No pseudo-localization em CI.** Strings escape.
- **RTL nao testado.** Layout broken.
- **String concatenation em traducoes.** Word order breaks.

### Theming mismatch

- **Theme Override Hell.** Themes sem tokens.
- **Inline styles bypassing theme.** Inconsistency.

### SPL mismatch

- **No feature model em complex variability.** Combinatorial explosion.
- **Feature Model sem governance.** Stale.

---

## Heuristicas de calibracao

### Separacao

- **Distincao tripla canonica:** Entitlements / Flags / Policies separados.
- **Mesma ferramenta OK em early stage; distincao fisica em scale.**

### Hierarquia

- **Global → Tenant → User → Context canonical.**
- **Precedence rules explicit.**
- **Latencia de propagacao SLO declared.**

### Policy engine

- **OPA Rego sistemico em policy-as-data.**
- **Cedar em ambiente AWS.**
- **Policy bundles versioned.**

### Schema-driven

- **Schema-driven com governance.**
- **Schema versioning + validation + audit.**

### Tiering

- **Tier dirige features + topologia operacional.**
- **Topology per tier (isolation/region/retention/SLO/worker pool/backup/audit).**

### AI runtime config

- **Prompts as primeira classe (gerenciados externamente).**
- **Versioning + audit + eval promotion.**
- **Multi-LLM com fallback policy as config.**

### Validation

- **Schema validation + dry-run + rollback on alarm.**

### Feature flags

- **OpenFeature abstraction.**
- **Toggle inventory + sunset dates.**
- **Categories explicit (Release / Experiment / Ops / Permissioning).**

### Experimentation

- **Power Analysis pre-experiment.**
- **SRM + Guardrails + CUPED + Bayesian.**
- **Holdout groups long-term.**

### Authorization

- **ReBAC em complex relationships.**
- **Cache entitlements com TTL.**

### Pricing

- **Plan = bundle (features + limits + topology).**
- **Metering all billable events.**
- **Grace periods + billing-aware entitlements.**

### Config

- **12-Factor baseline.**
- **Hierarchical config (defaults → env → tenant → user).**
- **Secrets em vault separado.**

### i18n

- **i18n Day 1 se multi-locale planned.**
- **ICU Message Format.**
- **Pseudo-localization em CI.**
- **Locale Adaptation Module centralized.**

### Theming

- **Design Tokens via Style Dictionary.**
- **CSS Variables runtime.**

---

## Regras de combinacao invalida (R1-R15)

### R1 — Tudo via feature flags (entitlements + policies confundidos)
- **Padrao:** `separacao_tipos == "sem_distincao" AND production == true`
- **Acao:** AVISAR. Bagunca operacional.

### R2 — Multi-tenant + AI sem AI runtime config
- **Padrao:** `multi_tenant == true AND ai_native == true AND ai_runtime_config == "hard_coded"`
- **Acao:** PAUSAR. Per-tenant AI customization impossivel.

### R3 — Tier explosion
- **Padrao:** `tier_count > 10`
- **Acao:** AVISAR. Pricing confusion.

### R4 — Config changes sem validation
- **Padrao:** `production == true AND config_validation == "sem"`
- **Acao:** PAUSAR. Production risk alto.

### R5 — Toggle Hell (flags sem sunset)
- **Padrao:** `flag_count > 50 AND toggles_without_sunset > 10`
- **Acao:** AVISAR. Technical debt.

### R6 — i18n Afterthought
- **Padrao:** `markets >= 3 AND i18n_posture == "afterthought"`
- **Acao:** AVISAR. Refactor expensive.

### R7 — RBAC quando ReBAC needed
- **Padrao:** `relationships_complex == true AND authorization_model == "RBAC"`
- **Acao:** AVISAR. Wrong tool. Consider ReBAC.

### R8 — Entitlement check no client only
- **Padrao:** `entitlement_check_location == "client_only"`
- **Acao:** PAUSAR. Bypass facil.

### R9 — Quota sem metering
- **Padrao:** `quota_enforced == true AND metering == "nao"`
- **Acao:** PAUSAR. Cant enforce.

### R10 — Hard limits sem grace periods em billing
- **Padrao:** `hard_limits == true AND billing_failure_handling == "nao" AND grace_periods == "nao"`
- **Acao:** AVISAR. Bad UX em billing issues.

### R11 — Prompt hard-coded em production AI
- **Padrao:** `ai_production == true AND prompt_management == "hard_coded"`
- **Acao:** AVISAR. Cant iterate prompts.

### R12 — AI rollout sem eval gates
- **Padrao:** `ai_rollout == "sistemico" AND eval_promotion_gates == "nao"`
- **Acao:** PAUSAR. Quality drift inevitavel.

### R13 — Schema-driven sem governance
- **Padrao:** `schema_driven == "completa" AND schema_governance == "nao"`
- **Acao:** AVISAR. Schema sprawl.

### R14 — RTL nao testado em RTL markets
- **Padrao:** `markets_includes_rtl == true AND rtl_testing == "nao"`
- **Acao:** PAUSAR. Layout breaks em production.

### R15 — Secrets em config plain
- **Padrao:** `secrets_storage == "config_plain"`
- **Acao:** PAUSAR. Security violation.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-09-variability/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 9)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-09/`
- **Agente da lente:** `agents/modeling/wave-4/lens-09-variability.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross 22kB+). 7 arquetipos (A=Variability Minimal CRUD, B=SaaS B2B Mainstream, C=Enterprise Multi-Tenant Compliance, D=AI-Native Variability Schema+Prompt Heavy, E=Experimentation-Heavy Growth Product, F=Multi-Locale Global i18n Heavy, G=Schema-Driven Platform Headless). 15 categorias anti-padroes cruzados. 13 categorias heuristicas. 15 regras invalidas R1-R15. |
