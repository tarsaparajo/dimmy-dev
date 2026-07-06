---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 5
lens_slug: "experience"
lens_name: "Modelagem de Experiencia"
wave: 5
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 05: Modelagem de Experiencia

**Companheiro:** `_core/MODELING_PORTAL/core/lens-05-experience/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 5). Arquetipos representam combinacoes coerentes. Decisoes sobre **Research depth + Personas granularity + Accessibility + i18n + UI states + Onboarding + Dark patterns + Latency perceived + Cross-surface** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Profundidade de pesquisa** | descoberta inicial / continua estruturada / + telemetria comportamental |
| **Granularidade de personas** | unica / operacionais por role / segmento / + JTBD / por segmento de mercado / + jobs-to-be-done |
| **Postura em acessibilidade** | best effort / WCAG AA / + AAA criticos / AAA + 3rd party audit / + AAA em fluxos criticos / + auditoria por terceiro |
| **Estrategia i18n** | single-locale / multi-locale com fallback / + adaptacao cultural |
| **Estados de UI** | apenas happy / happy + loading + error / completo 6 estados (vazio+loading+parcial+erro+sucesso+offline) |
| **Onboarding** | auto-servico linear / adaptativo por papel/maturidade / assistido / hibrido / assistido por humano |
| **Dark Patterns** | sem disciplina / lista proibida / auditoria periodica / aprovacao etica |
| **Latencia percebida NFR** | nao tratada / orcamento por interacao / + por jornada com RUM / orcamento por jornada com instrumentacao real-user (liga com Lente 17) |
| **Cross-superficie** | unica / multiplas identicas / multiplas adaptadas |
| **Estrategia de internacionalizacao** | single-locale / multi-locale com fallback / + adaptacao cultural por mercado (liga com Lente 29). **Pre-decidido por `metadata.yaml#product_locales` — ver nota canonica acima da onda.** |
| **Tratamento de estados de UI** | apenas happy / happy + loading + error / completo (vazio + loading + parcial + erro + sucesso + offline) |
| **Postura em dark patterns** | sem disciplina / lista de proibidos / auditoria periodica / aprovacao etica |
| **Estrategia cross-superficie** | unica / multiplas com experiencia identica / multiplas com experiencia adaptada (liga com Lente 31) |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **UCD framework (v1.13.0+)** | ad-hoc / UCD ISO 9241-210 / + Design Thinking IDEO 5-stages / + Double Diamond Design Council UK / User-Centered Design ISO 9241-210 / + Double Diamond (Design Council UK) |
| **Service Design adoption (v1.13.0+)** | nao / Service Blueprint Shostack 1984 / + Customer Journey Map Forrester / Service Blueprint (Lynn Shostack 1984) / + Experience Map (Adaptive Path) |
| **JTBD framework (v1.13.0+)** | nao / Christensen / + Outcome-Driven Innovation Ulwick / + Forces of Progress Moesta + Switch Interview / Jobs-to-Be-Done (Christensen) |
| **Persona type (v1.13.0+)** | Proto-Personas Lean UX Gothelf-Seiden / Cooper 1999 classical / + Empathy Maps Gray / + JTBD / Proto-Personas (Lean UX Gothelf-Seiden) / + Mental Models (Indi Young) |
| **Behavioral Design framework (v1.13.0+)** | nao / Fogg Behavior Model 2009 / + Hooked Model ethical concerns / + Cognitive Biases Kahneman / + Hooked Model (Eyal) com ethical review / + Cognitive Biases (Kahneman System 1/2) / + Choice Architecture (Thaler-Sunstein Nudge) |
| **Heuristic Evaluation (v1.13.0+)** | nao / Nielsen 10 heuristics / + Cognitive Walkthrough |
| **HEART Framework (v1.13.0+)** | nao / Goals/Signals/Metrics / sistemic per quarter |
| **AARRR Pirate Metrics (v1.13.0+)** | nao / opt-in / sistemic |
| **Satisfaction metric (v1.13.0+)** | nenhum / NPS Reichheld 2003 / + CSAT / + CES / NPS (Reichheld 2003 HBR) |
| **Usability metric (v1.13.0+)** | nenhum / SUS Brooke 1986 / + SEQ Sauro / SUS (John Brooke 1986 10-item) / + SEQ (Jeff Sauro) |
| **User Testing methodology (v1.13.0+)** | nao / Moderated / + Diary / + Card sorting + Tree testing / Moderated remote (UserTesting/Userlytics/dscout) / + Diary studies / + Five-Second Test / + A/B testing |
| **UX Research Repository tool (v1.13.0+)** | nenhum / Dovetail / Reframer / Aurelius / EnjoyHQ / Notably |
| **Lean UX adoption (v1.13.0+)** | nao / opt-in / sistemic (early stage) |
| **Design Sprint adoption (v1.13.0+)** | nao / opt-in / quarterly / quarterly (Knapp 2016 / Design Sprint 2.0 AJ&Smart) |
| **Design System (v1.13.0+)** | nao / adopt existing (Material/Apple HIG/Fluent/Polaris/Carbon/Lightning/Atlassian/Primer) / + build proprio / adopt existing (Material Design / Apple HIG / Fluent UI / Polaris Shopify / Carbon IBM / Lightning Salesforce / Atlassian / GitHub Primer) |
| **Microcopy framework (v1.13.0+)** | ad-hoc / UX Writing Yifrah 2017 / + MailChimp Content Style Guide / UX Writing (Kinneret Yifrah 2017 "Microcopy") / + Plain Language Movement |
| **Tone of Voice framework (v1.13.0+)** | nao / 4 dimensions Nielsen Norman / sistemic |
| **WCAG version target (v1.13.0+)** | 2.0 obsoleto / 2.1 / 2.2 (default 2026+) / 3.0 Silver draft awareness / 2.0 (obsoleto 2026+) |
| **EAA 2025 compliance EU (v1.13.0+)** | nao aplicavel (no EU market) / preparation / sistemic / sistemic compliance |
| **Accessibility tooling (v1.13.0+)** | nenhum / Axe DevTools / + WAVE + Lighthouse + Pa11y / + Storybook a11y + Stark Figma / + Pa11y CLI / + Storybook a11y addon / + Tenon.io / + Siteimprove (enterprise) / + Stark (Figma plugin) |
| **Screen reader testing (v1.13.0+)** | nao / NVDA + VoiceOver / + JAWS + TalkBack / + JAWS + TalkBack + Narrator |
| **Inclusive Design (v1.13.0+)** | nao / Microsoft Inclusive Design Toolkit / + Persona Spectrum Permanent/Temporary/Situational / + Persona Spectrum sistemic |
| **Universal Design (v1.13.0+)** | nao / Ronald Mace 1985 7 principles / sistemic |
| **Dark Patterns awareness (v1.13.0+)** | nenhum / Brignull Deceptive Design 12 patterns / + EU DSA + FTC enforcement awareness / Brignull Deceptive Design Taxonomy 12 patterns (Bait+Switch / Confirmshaming / Disguised Ads / Forced Continuity / Friend Spam / Hidden Costs / Misdirection / Price Comparison Prevention / Privacy Zuckering / Roach Motel / Sneak into Basket / Trick Questions) |
| **Optimistic UI pattern (v1.13.0+)** | nao / em mutations criticas / sistemic |
| **Skeleton screens adoption (v1.13.0+)** | nao / em loading critico / sistemic |
| **Progressive Loading (v1.13.0+)** | nao / above-the-fold prioritization / + lazy loading sistemic / + lazy loading sistemic + image lazy loading="lazy" |
| **Performance Budgets (v1.13.0+)** | nao / per page byte budget / + JS budget + image budget |
| **Core Web Vitals tracking (v1.13.0+)** | nao / LCP only / + INP + CLS (all 3) / + FCP + TTFB + Speed Index + TTI + TBT |
| **RUM product (v1.13.0+)** | nenhum / SpeedCurve / Calibre / Sentry Performance / New Relic Browser / Datadog RUM / Akamai mPulse / Catchpoint / Honeycomb / Honeycomb Web Performance |
| **Synthetic monitoring (v1.13.0+)** | nenhum / WebPageTest / Lighthouse CI / Calibre / SpeedCurve LUX / Pingdom / Sematext |
| **Onboarding tool (v1.13.0+)** | nenhum / Driver.js (open source) / Intro.js / Shepherd.js / Userpilot / Appcues / Pendo / WalkMe / Chameleon / UserGuiding |
| **Activation funnel platform (v1.13.0+)** | nenhum / Amplitude / Mixpanel / PostHog (open source) / Heap / Fullstory |
| **TTV (Time to Value) tracking (v1.13.0+)** | nao / opt-in / sistemic per persona |
| **Adaptive UI / Progressive Disclosure (v1.13.0+)** | nao / opt-in / sistemic per role / sistemic per role + per tier |
| **Cross-device sync pattern (v1.13.0+)** | nao / single account multi-device / + offline-first sync |
| **Offline-First Pattern (v1.13.0+)** | nao / PWA basic / + Service Workers + IndexedDB sistemic |
| **Responsive Design strategy (v1.13.0+)** | desktop-first / Mobile-First Wroblewski 2009 / + Responsive Marcotte 2010 / + Adaptive Design / Mobile-First (Wroblewski 2009) / + Responsive (Marcotte 2010) |
| **Conversational UX (AI) (v1.13.0+)** | nao / chat basic / + Microsoft HAX Toolkit Amershi 2019 18 guidelines / + Streaming UI + Explainability + Confidence indicators |
| **Persona Spectrum awareness (v1.13.0+)** | nao / Microsoft Inclusive Design Toolkit Permanent/Temporary/Situational disabilities |
| **Flow + Friction awareness (v1.13.0+)** | nao / Flow State (Csikszentmihalyi 1990) / + Hick's Law + Fitts's Law + Doherty Threshold (IBM 1979 400ms) + Nielsen Response Time Thresholds (0.1s / 1s / 10s) |
| **ResearchOps as discipline (v1.13.0+)** | nao / opt-in / sistemic |
| **Information Architecture framework (v1.13.0+)** | ad-hoc / Rosenfeld-Morville Polar Bear Book 1998 / + Card sorting + Tree testing validacao |
| **Wireframing tool (v1.13.0+)** | ad-hoc / Figma / Sketch / Balsamiq / Whimsical / Excalidraw |
| **Prototyping tool (v1.13.0+)** | ad-hoc / Figma prototypes / Framer / Principle / ProtoPie / Origami Studio |
| **Design System docs (v1.13.0+)** | ad-hoc / Storybook (cross lens-07) / zeroheight |
| **WCAG Principles POUR (v1.13.0+)** | nao explicit / Perceivable+Operable+Understandable+Robust sistemic |
| **WAI-ARIA usage (v1.13.0+)** | nao / opt-in / sistemic (Roles + States + Properties) |
| **Section 508 / EN 301 549 / ADA / AODA (v1.13.0+)** | nao aplicavel / opt-in per market / sistemic compliance |
| **ATAG / UAAG awareness (v1.13.0+)** | nao / opt-in / sistemic |
| **Deceptive Design audit (v1.13.0+)** | nao / opt-in / periodic + approval etica em mudancas sensiveis |
| **Web Vitals JS library (v1.13.0+)** | nao / opt-in / sistemic em production (Google) |
| **Aha Moment definition (v1.13.0+)** | nao / opt-in / sistemic identified per persona (Sean Ellis GrowthHackers) |
| **Conversational UX framework (AI) (v1.13.0+)** | nao / chat basic / + Microsoft HAX Toolkit Amershi 2019 18 guidelines / + Streaming UI token-by-token + Explainability + Confidence indicators / + Multi-modal voice+text+visual |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Consumer App Conversion-Focused

**Combinacao:**
- Profundidade de pesquisa: continua estruturada + telemetria comportamental
- Granularidade de personas: segmento de mercado + JTBD
- Acessibilidade: WCAG AA
- i18n: single-locale (1-2 locales)
- Estados UI: completo 6 estados
- Onboarding: auto-servico adaptativo + Aha moment identificado
- Dark Patterns: sem disciplina (anti — recommend caution)
- Latencia percebida: + orcamento por jornada com RUM
- Cross-superficie: multiplas adaptadas
- UCD framework: Lean UX
- JTBD: + Switch Interview
- Persona type: + Empathy Maps Gray + JTBD
- Behavioral Design: Fogg + Hooked Model (com ethical review)
- HEART + AARRR sistemic
- NPS quarterly
- User Testing: + Diary studies
- Design System: adopt existing (Tailwind UI / Mantine)
- Microcopy: UX Writing Yifrah
- Tone of Voice: 4 dimensions Nielsen Norman
- WCAG: 2.2 (mandatory)
- Optimistic UI: sistemic
- Skeleton screens: sistemic
- Performance Budgets: per page
- Core Web Vitals: all 3 (LCP/INP/CLS)
- RUM: SpeedCurve OR Sentry Performance
- Onboarding tool: Driver.js OR Userpilot
- Activation funnel: Amplitude OR Mixpanel
- TTV tracking: sistemic
- Mobile-First Design + Responsive

**Quando aplica:**
- Consumer apps (B2C)
- Conversion-focused growth products
- High-volume free + paid tiers

**Tradeoffs:**
- Conversion maximizada.
- Ethical concerns Hooked Model addresses.
- Dark patterns temptation alta (regulatory risk).

---

### Arquetipo B — B2B SaaS Mainstream Persona-Heavy

**Combinacao:**
- Pesquisa: continua estruturada
- Personas: operacionais por papel (owner/gestor/operador/analista/financeiro/suporte/compliance/admin) + JTBD
- Acessibilidade: WCAG AA + AAA em fluxos criticos
- i18n: multi-locale com fallback (3-5 locales)
- Estados UI: completo 6 estados
- Onboarding: adaptativo por papel/maturidade + Aha moment identificado
- Dark Patterns: lista proibida + auditoria periodica
- Latencia percebida: orcamento por interacao
- Cross-superficie: multiplas adaptadas
- UCD: Design Thinking IDEO 5-stages
- Service Design: Service Blueprint + Customer Journey Map
- JTBD: Christensen + ODI Ulwick
- Persona type: Cooper classical + Empathy Maps + JTBD
- Behavioral Design: Fogg + Cognitive Biases
- Heuristic Evaluation: Nielsen 10 heuristics antes de release
- HEART Framework: sistemic per quarter
- NPS quarterly + CSAT
- SUS post-task
- User Testing: Moderated + Unmoderated + Card sorting + Tree testing
- UX Research Repository: Dovetail
- Lean UX: opt-in (early stage)
- Design Sprint: quarterly
- Design System: adopt + Storybook docs
- Microcopy: UX Writing Yifrah
- Tone of Voice: 4 dimensions Nielsen Norman
- WCAG: 2.2 mandatory + AAA em fluxos criticos
- EAA 2025: preparation
- Accessibility tooling: Axe + WAVE + Lighthouse + Pa11y + Storybook a11y
- Screen reader: NVDA + VoiceOver
- Inclusive Design: Microsoft Toolkit + Persona Spectrum
- Universal Design: 7 principles awareness
- Optimistic UI: em mutations criticas
- Skeleton screens: sistemic
- Performance Budgets: per page + JS budget
- Core Web Vitals: all 3 (LCP/INP/CLS)
- RUM: SpeedCurve OR Datadog RUM
- Synthetic: Lighthouse CI
- Onboarding tool: Pendo OR Appcues
- Activation funnel: Amplitude
- TTV tracking: sistemic per persona
- Adaptive UI / Progressive Disclosure: sistemic per role
- Mobile-First Design + Responsive

**Quando aplica:**
- B2B SaaS mainstream
- Multi-persona organizational
- Multi-locale 3-5
- 50-500 customers

**Tradeoffs:**
- Investment proporcional ao value B2B.
- Multi-persona overhead.
- Stack canonical moderno.

---

### Arquetipo C — Enterprise Compliance + Accessibility Heavy

**Combinacao:**
- Pesquisa: + telemetria comportamental
- Personas: operacionais + JTBD + Persona Spectrum
- Acessibilidade: AAA + 3rd party audit
- i18n: multi-locale + adaptacao cultural (10+ locales + RTL Day 1)
- Estados UI: completo 6 estados sistemic
- Onboarding: hibrido (assistido por humano em tier alto)
- Dark Patterns: aprovacao etica para mudancas sensiveis
- Latencia percebida: + por jornada com RUM real-user
- Cross-superficie: multiplas adaptadas
- UCD framework: + Double Diamond
- Service Design: + Customer Journey Map sistemic
- JTBD: + Outcome-Driven Innovation Ulwick + Switch Interview
- Persona type: + JTBD
- Behavioral Design: + Cognitive Biases Kahneman sistemic
- Heuristic Evaluation: Nielsen 10 + Cognitive Walkthrough
- HEART + AARRR + NPS + CSAT + CES sistemic
- SUS + SEQ
- User Testing: Moderated + Unmoderated + Diary + Card sorting + Tree testing + A/B testing for UX
- UX Research Repository: Dovetail + Reframer
- Design Sprint: quarterly
- Design System: adopt + customize (Carbon IBM / Lightning Salesforce / Material)
- Microcopy: UX Writing Yifrah sistemic
- Tone of Voice: 4 dimensions + Plain Language sistemic
- WCAG: 2.2 AA + AAA fluxos criticos + 3rd party audit
- EAA 2025: sistemic compliance
- Section 508 + EN 301 549 + ATAG: compliance
- Accessibility tooling: + Tenon + Siteimprove enterprise
- Screen reader: NVDA + JAWS + VoiceOver + TalkBack
- Inclusive Design: + Persona Spectrum sistemic
- Universal Design: 7 principles sistemic
- Dark Patterns: EU DSA + FTC enforcement sistemic awareness
- Optimistic UI: sistemic
- Skeleton screens: sistemic
- Performance Budgets: per page + JS + image budgets
- Core Web Vitals: all + FCP + TTFB + Speed Index + TTI + TBT
- RUM: SpeedCurve + Datadog RUM dual
- Synthetic: Lighthouse CI + WebPageTest
- Onboarding tool: WalkMe enterprise
- Activation funnel: Amplitude + Heap dual
- TTV tracking: sistemic per persona + per tier
- Adaptive UI: sistemic per role + per tier
- Cross-device sync: offline-first sync
- Offline-First: PWA + Service Workers + IndexedDB sistemic
- Responsive: Mobile-First + Adaptive
- Conversational UX (AI): + Microsoft HAX Toolkit + Streaming + Explainability + Confidence

**Quando aplica:**
- Enterprise SaaS regulated
- Compliance heavy (banking, healthcare, gov)
- Multi-persona + multi-tenant + multi-locale + AI

**Tradeoffs:**
- Compliance + accessibility garantidos.
- Operational complexity alta.
- Onboarding longo.

---

### Arquetipo D — Multi-Surface Cross-Device

**Combinacao:**
- Cross-superficie: multiplas adaptadas
- Cross-device sync: offline-first sync sistemic
- Offline-First: PWA + Service Workers + IndexedDB
- Responsive Design: Mobile-First + Adaptive
- Estados UI: completo 6 estados (especialmente Offline + Partial)
- Acessibilidade: WCAG AA per surface
- Performance Budgets: per surface
- Core Web Vitals: all per surface
- RUM: per surface
- Touchpoints + Channels mapped

**Quando aplica:**
- Multi-device products (web + mobile + extension + watch + TV)
- Offline-critical scenarios
- Field/Mobile workers

**Tradeoffs:**
- UX consistency cross-surface.
- Operational complexity per surface.
- Offline-first investment significativo.

---

### Arquetipo E — AI-Native Conversational UX

**Combinacao:**
- Conversational UX: Microsoft HAX Toolkit Amershi 2019 18 guidelines
- Streaming UI: token-by-token sistemic
- Multi-modal: voice + text + visual
- Explainability: show AI reasoning steps
- Confidence indicators: show AI confidence levels
- Cognitive Biases awareness: System 1/2 Kahneman
- Personas: + AI persona consumer
- Latencia percebida: + streaming hides latency
- Performance Budgets: + token streaming budget

**Quando aplica:**
- AI-Native products (chatbot, agent, copilot)
- LLM-driven UX
- Conversational interfaces

**Tradeoffs:**
- Streaming UI = latency hiding.
- Explainability = user trust.
- Confidence indicators = realistic expectations.

---

### Arquetipo F — Multi-Locale Global

**Combinacao:**
- i18n: multi-locale + adaptacao cultural por mercado (10+ locales)
- RTL Day 1
- Pseudo-localization em CI
- ICU Message Format
- Locale Adaptation Module (cross lens-09)
- Cultural Adaptation per mercado
- Acessibilidade: WCAG AA per locale
- Date/Number/Currency formatting locale-specific
- Bidirectional Text (BiDi) support

**Quando aplica:**
- Global consumer products
- Multi-region B2B
- Compliance regional

**Tradeoffs:**
- Global reach.
- Translation + cultural adaptation overhead.
- RTL adds UI complexity.

---

### Arquetipo G — Onboarding-Heavy Activation Platform

**Combinacao:**
- Onboarding: adaptativo por papel + maturity + use case
- TTV tracking: sistemic per persona
- Aha moment identified per persona
- Activation funnel: Amplitude + Mixpanel
- HEART + AARRR sistemic
- User Testing onboarding: continuous
- Onboarding tool: Userpilot OR Appcues OR Pendo
- A/B testing onboarding flows
- Cognitive Biases + Behavioral Design: applied to onboarding

**Quando aplica:**
- Product-Led Growth (PLG)
- High signup + low activation gap
- Complex products needing trail

**Tradeoffs:**
- TTV optimization = retention.
- Onboarding tool overhead.
- A/B testing investment.

---

## Anti-padroes cruzados

### UCD mismatch

- **Design sem pesquisa.** Assumption-driven.
- **Pesquisa apenas inicial.** Continuous needed.
- **Design Sprint sem follow-through.** Workshop perdido.

### Personas mismatch

- **Single persona em multi-tenant B2B.** Operational personas needed.
- **Personas demograficas sem JTBD.** Surface-level.
- **Proto-personas permanentes.** Refinar com pesquisa.

### Behavioral mismatch

- **Hooked Model sem ethical review.** Manipulative risk.
- **Dark patterns aceitos.** Compliance + reputational risk.

### Usability mismatch

- **Heuristic Evaluation skipped.** Issues obvios missed.

### Metrics mismatch

- **PULSE metrics sozinhas.** Use HEART.
- **NPS sem contexto.** Misleading.
- **TTV nao tracked em SaaS.** Activation invisible.

### Accessibility mismatch

- **WCAG AA claimed sem audit.** Cosmetic.
- **Screen reader nao testado.** AAA missed.
- **WCAG 2.0 obsoleto em 2026.** Use 2.2.
- **EAA 2025 ignorado em EU market.** Compliance risk.

### Dark Patterns mismatch

- **Dark patterns aceitos por business.** Reputational + legal risk.
- **EU DSA / FTC ignorados.** Enforcement risk.

### Performance mismatch

- **Performance budget ausente.** Bloat acumulado.
- **Core Web Vitals nao tracked.** SEO penalty + UX pobre.
- **RUM ausente.** Lab vs reality gap.

### Onboarding mismatch

- **Linear onboarding em product complex.** TTV alto.
- **Aha moment nao identificado.** Activation random.

### AI UX mismatch

- **AI sem explainability.** User mistrust.
- **AI sem confidence indicators.** Overconfidence harm.
- **Streaming UI ausente em LLM apps.** Perceived latency.

### i18n mismatch

- **i18n afterthought.** Hardcoded strings.
- **RTL nao testado em EAA market.** Layout broken.
- **Translation sem cultural adaptation.** Superficial.

### Cross-device mismatch

- **Desktop-first em mobile-heavy.** Bad mobile UX.
- **Offline-first claimed sem Service Workers.** Falso.

---

## Heuristicas de calibracao

### UCD

- **UCD ISO baseline.**
- **Pesquisa continua como governance.**

### Personas

- **Personas operacionais em B2B multi-tenant.**
- **JTBD complementa personas demograficas.**

### Accessibility

- **WCAG 2.2 AA mandatory.**
- **AAA em fluxos criticos.**
- **EAA 2025 compliance EU.**

### Dark Patterns

- **Lista proibida + audit periodica.**
- **EU DSA + FTC awareness.**

### Performance

- **Core Web Vitals tracked.**
- **Performance Budgets per page.**
- **RUM em production.**

### Onboarding

- **TTV/TTFV mandatory em SaaS.**
- **Aha moment identified.**

### AI UX

- **HAX Toolkit + Streaming + Explainability + Confidence.**

### i18n

- **i18n Day 1.**
- **RTL Day 1 em mercado RTL.**

---

## Regras de combinacao invalida (R1-R20)

### R1 — Single persona em multi-tenant B2B
- **Padrao:** `multi_tenant == true AND personas_count == 1`
- **Acao:** AVISAR. Operational personas needed.

### R2 — WCAG AA claimed sem audit
- **Padrao:** `wcag_target == "AA" AND audit_3rd_party == false`
- **Acao:** AVISAR. Cosmetic claim.

### R3 — EAA 2025 ignorado em EU market
- **Padrao:** `markets_includes_eu == true AND eaa_2025_compliance == "nao"`
- **Acao:** PAUSAR. Compliance risk.

### R4 — Dark patterns aceitos
- **Padrao:** `dark_patterns_discipline == "sem"`
- **Acao:** AVISAR. Reputational + legal risk.

### R5 — TTV nao tracked em SaaS
- **Padrao:** `product_type == "saas" AND ttv_tracking == "nao"`
- **Acao:** AVISAR. Activation invisible.

### R6 — Hooked Model sem ethical review
- **Padrao:** `behavioral_framework == "hooked" AND ethical_review == "nao"`
- **Acao:** PAUSAR. Manipulative risk.

### R7 — Core Web Vitals nao tracked
- **Padrao:** `production_web == true AND cwv_tracked == "nao"`
- **Acao:** AVISAR. SEO + UX penalty.

### R8 — Streaming UI ausente em LLM app
- **Padrao:** `ai_native_llm == true AND streaming_ui == "nao"`
- **Acao:** AVISAR. Perceived latency alta.

### R9 — AI sem explainability
- **Padrao:** `ai_decision_critical == true AND explainability == "nao"`
- **Acao:** PAUSAR. User mistrust + compliance.

### R10 — Linear onboarding em product complex
- **Padrao:** `product_complexity == "high" AND onboarding == "linear"`
- **Acao:** AVISAR. TTV alta.

### R11 — Aha moment nao identificado
- **Padrao:** `product_type == "saas" AND aha_moment_defined == "nao"`
- **Acao:** AVISAR. Activation random.

### R12 — i18n afterthought em mercado multi-locale
- **Padrao:** `markets >= 3 AND i18n_posture == "afterthought"`
- **Acao:** AVISAR. Refactor caro.

### R13 — RTL nao testado em EAA/RTL market
- **Padrao:** `markets_includes_rtl == true AND rtl_testing == "nao"`
- **Acao:** PAUSAR. Layout broken.

### R14 — Performance Budgets ausente
- **Padrao:** `production_web == true AND performance_budgets == "nao"`
- **Acao:** AVISAR. Bloat acumulado.

### R15 — Screen reader nao testado em AAA claim
- **Padrao:** `wcag_target == "AAA" AND screen_reader_testing == "nao"`
- **Acao:** PAUSAR. Falso AAA.

### R16 — Desktop-first em produto mobile-heavy
- **Padrao:** `mobile_usage_ratio > 0.5 AND design_approach == "desktop_first"`
- **Acao:** AVISAR. Bad mobile UX.

### R17 — Offline-first claimed sem Service Workers
- **Padrao:** `offline_first_claim == true AND service_workers == "nao"`
- **Acao:** AVISAR. Falso.

### R18 — Pesquisa apenas inicial
- **Padrao:** `product_age_months > 6 AND research_cadence == "initial_only"`
- **Acao:** AVISAR. Continuous research needed.

### R19 — Heuristic Evaluation skipped
- **Padrao:** `feature_release_count_monthly > 5 AND heuristic_evaluation == "nao"`
- **Acao:** AVISAR. Issues obvios missed.

### R20 — HEART Framework ausente em scale
- **Padrao:** `dau >= 10000 AND heart_framework == "nao"`
- **Acao:** AVISAR. Single metric obsession.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-05-experience/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 5)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-05/`
- **Agente da lente:** `agents/modeling/wave-5/lens-05-experience.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross 22kB+). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=Consumer App Conversion-Focused, B=B2B SaaS Mainstream Persona-Heavy, C=Enterprise Compliance + Accessibility Heavy, D=Multi-Surface Cross-Device, E=AI-Native Conversational UX, F=Multi-Locale Global, G=Onboarding-Heavy Activation Platform). 12 categorias anti-padroes cruzados. 8 categorias heuristicas. 20 regras invalidas R1-R20. |
