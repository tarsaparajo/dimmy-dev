---
type: lens_portal_taxonomy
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

# Portal Taxonomico — Lente 05: Modelagem de Experiencia

**Tipo:** Documento canonico de lente — vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente.
**Consumidor primario:** agente `lens-05-experience` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-05-experience/axis-cross.md`.

---

## Filosofia

Esta lente modela **personas, contextos de uso, jornadas, telas, estados de UI, fluxos do usuario, onboarding, feedbacks, microcopy + tone of voice, acessibilidade (WCAG), i18n/l10n, responsividade + cross-device, latencia percebida, dark patterns a evitar, necessidades humanas e interacao humano-sistema**.

**Base teorica:** **User-Centered Design (UCD)** — Don Norman + ISO 9241-210. Foundational.

**Personas operacionais (distincao canonical do framework):** owner / gestor / operador / analista / financeiro / suporte / compliance / admin tecnico dentro do mesmo tenant — cada uma com objetivos, frequencia, linguagem e tolerancia a risco diferentes.

**Permissao vs Experiencia:** **Permission responds "who can do"; Experience responds "how each persona finds, understands, executes".**

**Density Calibration + Priorization per Profile.** Encapsulate complexity without destroying operational capacity — hide advanced complexity until the right moment, offer safe defaults, show priority actions per context.

**Time to Value (TTV)** as central onboarding/activation metric. Adapt trail to use case + role + customer maturity instead of standardized sequence.

**Operational Trust + Perceived Predictability** in critical flows: explicit impact before confirmation, show intermediate processing states, reinforce reversibility when it exists, explain why a restriction was applied.

**Continuous Research as Product Governance** — not just initial discovery. Detect invisible frictions to internal team, validate changes before wide rollout, discover differences between imagined use and real use.

**6 UI States canonicos:** Empty / Loading / Error / Success / Partial / Offline.

**Posicao na Pipeline:**
- **Onda:** 5 (Surfaces + Interaction)
- **Predecessoras:** Lente 9 (Variability — entitlements + roles), Lente 1 (Domain — bounded contexts)
- **Sucessoras:** Lente 6 (UI Macro), Lente 7 (Components), Lente 29 (Content), Lente 31 (Surfaces), Lente 26 (Analytics — measurement)
- **Fase 2 pos-Stack Gate:** Sim — accessibility tooling + RUM products + onboarding tools sao stack-specific.

---

## Metodos e frameworks aplicaveis

### User-Centered Design foundational

- **User-Centered Design (UCD) — Don Norman, 1986 ("User Centered System Design") + 1988 "Design of Everyday Things".** Foundational.
- **ISO 9241-210 (Human-Centred Design for Interactive Systems).** Standard.
- **IDEO Design Thinking (5 stages).** Empathize / Define / Ideate / Prototype / Test.
- **Stanford d.school Design Thinking.** Variant.
- **Double Diamond (Design Council UK, 2005).** Discover / Define / Develop / Deliver.

### Service Design + Customer Experience

- **Service Design (Marc Stickdorn).** "This is Service Design Doing" (2018) foundational.
- **Service Blueprint (Lynn Shostack, 1984).** Front-stage / back-stage / support processes.
- **Customer Journey Map (Forrester).** End-to-end journey.
- **Customer Experience (CX) vs User Experience (UX) vs Brand Experience (BX).** Distinct disciplines.
- **Touchpoints / Channels / Moments of Truth.**
- **Experience Map (Adaptive Path).** Holistic journey visualization.

### Jobs-to-Be-Done (JTBD)

- **JTBD (Clayton Christensen — "Competing Against Luck").** Foundational.
- **Outcome-Driven Innovation (Tony Ulwick).** ODI methodology.
- **Forces of Progress (Bob Moesta).** Switch Interview methodology.
- **Re-Wired (Joseph Pine).** Variant.
- **Strategyn.** Ulwick consulting.

### Personas + Empathy

- **Personas (Alan Cooper, 1999 "Inmates Running the Asylum").** Foundational.
- **Proto-Personas (Lean UX — Jeff Gothelf-Josh Seiden).** Lightweight personas.
- **Empathy Maps (XPLANE / Dave Gray).** Persona deep-dive tool.
- **User Archetypes (Adaptive Path).** Variant.
- **Mental Models (Indi Young).** Foundational.
- **Persona Spectrum (Microsoft Inclusive Design Toolkit).** Inclusive variant.

### Journey Mapping + Flows

- **User Flow.** Step-by-step interaction sequence.
- **Customer Journey Map.** Holistic with emotions.
- **Service Blueprint.** Cross-discipline.
- **User Story Mapping (Jeff Patton, 2014).** Cross lens-02.
- **Storyboards.** Visual narratives.

### Behavioral Design + Cognitive Science

- **Fogg Behavior Model (BJ Fogg, 2009).** B = MAP (Motivation × Ability × Prompt).
- **Hooked Model (Nir Eyal).** Trigger → Action → Variable Reward → Investment. **Ethical concerns explicit.**
- **Thinking Fast and Slow (Daniel Kahneman, 2011).** System 1 / System 2.
- **Cognitive Biases.** Anchoring / Confirmation Bias / Loss Aversion / Endowment Effect.
- **Persuasive Design / Choice Architecture (Thaler-Sunstein "Nudge").**
- **Behavioral Economics.** Daniel Ariely "Predictably Irrational".

### Flow + Friction

- **Flow State (Mihaly Csikszentmihalyi, 1990).** Foundational.
- **Friction vs Flow** in UX.
- **Hick's Law.** Decision time grows with options.
- **Fitts's Law.** Time to target = f(distance, size).
- **Doherty Threshold (IBM, 1979).** 400ms response = productive.
- **Jakob Nielsen Response Time Thresholds.** 0.1s / 1s / 10s.

### Heuristic Evaluation + Usability

- **Heuristic Evaluation (Jakob Nielsen, 1994).** 10 usability heuristics canonical:
  1. Visibility of System Status.
  2. Match Between System and Real World.
  3. User Control and Freedom.
  4. Consistency and Standards.
  5. Error Prevention.
  6. Recognition Rather Than Recall.
  7. Flexibility and Efficiency of Use.
  8. Aesthetic and Minimalist Design.
  9. Help Users Recognize, Diagnose, and Recover from Errors.
  10. Help and Documentation.
- **Cognitive Walkthrough.** Step-by-step task analysis.
- **Usability Inspection.**

### Metrics Frameworks

- **HEART Framework (Google — Kerry Rodden, 2010).** Happiness / Engagement / Adoption / Retention / Task Success + Goals/Signals/Metrics.
- **AARRR Pirate Metrics (Dave McClure 500 Startups).** Acquisition / Activation / Retention / Referral / Revenue.
- **PULSE Metrics (Google internal).** Page views / Uptime / Latency / 7-day active users / Earnings — replaced by HEART.
- **NPS (Net Promoter Score — Fred Reichheld 2003 HBR).** Promoters - Detractors.
- **CSAT (Customer Satisfaction).** Single-question survey.
- **CES (Customer Effort Score).** How easy was it.
- **SUS (System Usability Scale — John Brooke 1986).** 10-item validated instrument.
- **SEQ (Single Ease Question — Jeff Sauro).** 1-question alternative.
- **Time on Task / Task Success Rate.**
- **Activation Rate.**
- **Time to First Value (TTFV) / Time to Value (TTV).**

### User Testing methodologies

- **Moderated Remote Testing.** UserTesting, Userlytics, dscout.
- **Unmoderated Remote Testing.** UserTesting, Lookback, Maze, PlaybookUX.
- **In-Person Testing.** Field studies.
- **Diary Studies.** Longitudinal qualitative.
- **Card Sorting.** OptimalSort, UXMetrics. (Information Architecture validation)
- **Tree Testing.** TreeJack, Optimal Workshop.
- **Five-Second Test.** Quick impression test.
- **A/B Testing for UX.** Cross lens-09, lens-26.

### Lean UX + Design Sprint

- **Lean UX (Jeff Gothelf-Josh Seiden, 2013).** UX in lean startup context.
- **Lean UX Canvas.** Template.
- **Design Sprint (Google Ventures / Jake Knapp, 2016 "Sprint").** 5-day sprint canonical.
- **Design Sprint 2.0 (AJ&Smart).** 4-day variant.

### UX Research + ResearchOps

- **UX Research Repository.** Dovetail, Reframer (Optimal Workshop), Aurelius, EnjoyHQ, Notably.
- **ResearchOps.** Discipline for research operations.
- **Research Repository as Knowledge Base.**

### Information Architecture

- **Information Architecture (Rosenfeld-Morville, "Polar Bear Book", 1998).** Foundational.
- **Card Sorting.** Open / Closed / Hybrid.
- **Tree Testing.** IA validation.
- **Site Maps / Information Hierarchy.**
- **Navigation Patterns.** Tabs / Drawers / Hamburger / Mega-menus.

### Wireframing + Prototyping

- **Wireframing tools.** Figma, Sketch, Balsamiq, Whimsical, Excalidraw.
- **Prototyping tools.** Figma prototypes, Framer, Principle, ProtoPie, Origami Studio.
- **Sketch + InVision.** Legacy.
- **Adobe XD.**

### Design Systems (cross lens-07)

- **Material Design (Google).**
- **Apple Human Interface Guidelines (HIG).**
- **Fluent UI (Microsoft).**
- **Polaris (Shopify).**
- **Carbon Design System (IBM).**
- **Lightning Design System (Salesforce).**
- **Atlassian Design System.**
- **GitHub Primer.**
- **Storybook (cross lens-07).** Component documentation.
- **zeroheight / ZeroHeight.** Design system documentation.

### Microcopy + Tone of Voice

- **UX Writing (Kinneret Yifrah, "Microcopy: The Complete Guide" 2017).**
- **Voice & Tone (MailChimp Content Style Guide).**
- **Tone of Voice 4 dimensions (Nielsen Norman Group).** Funny / Formal / Respectful / Enthusiastic.
- **Microcopy patterns.** Empty states / Error messages / Confirmation / Onboarding / CTA buttons.
- **Plain Language Movement (US Government plainlanguage.gov).**

### Accessibility deep

- **WCAG (Web Content Accessibility Guidelines).** W3C standard.
- **WCAG 2.0** (2008) / **WCAG 2.1** (2018) / **WCAG 2.2** (2023 — 9 new success criteria) / **WCAG 3.0 draft "Silver"** (outcomes-based).
- **WCAG Levels.** A (must) / AA (should — most legal requirement) / AAA (may).
- **WCAG Principles (POUR).** Perceivable / Operable / Understandable / Robust.
- **WAI-ARIA (Accessible Rich Internet Applications).** Roles + States + Properties.
- **Section 508 (US Federal).**
- **EN 301 549 (EU Standard).**
- **EAA (European Accessibility Act, 2025 deadline).**
- **ATAG (Authoring Tool Accessibility Guidelines).**
- **UAAG (User Agent Accessibility Guidelines).**
- **ADA (Americans with Disabilities Act, USA).** Title III applies to digital.
- **AODA (Accessibility for Ontarians with Disabilities Act, Canada).**

### Accessibility tooling

- **Axe DevTools (Deque).** Browser extension + CI.
- **WAVE (WebAIM).** Browser extension.
- **Lighthouse (Google).** Built into Chrome DevTools.
- **Pa11y.** CLI accessibility testing.
- **Storybook a11y addon.**
- **Tenon.io.** Commercial.
- **Siteimprove.** Enterprise.
- **Stark (Figma plugin).** Design-time accessibility.

### Screen Reader Testing

- **NVDA (NonVisual Desktop Access).** Free Windows screen reader.
- **JAWS (Job Access With Speech).** Commercial Windows.
- **VoiceOver (Apple).** Built into macOS/iOS.
- **TalkBack (Android).** Built into Android.
- **Narrator (Microsoft).** Built into Windows.

### Inclusive + Universal Design

- **Inclusive Design (Microsoft Inclusive Design Toolkit).** Persona Spectrum approach.
- **Universal Design (Ronald Mace, 1985).** 7 principles canonical:
  1. Equitable Use.
  2. Flexibility in Use.
  3. Simple and Intuitive Use.
  4. Perceptible Information.
  5. Tolerance for Error.
  6. Low Physical Effort.
  7. Size and Space for Approach and Use.
- **Persona Spectrum.** Permanent / Temporary / Situational disabilities.

### Dark Patterns catalog

- **Harry Brignull "Deceptive Design" Taxonomy (originalmente "Dark Patterns" — renomeado 2023).** Catalog canonical:
  - **Bait and Switch.**
  - **Confirmshaming.**
  - **Disguised Ads.**
  - **Forced Continuity.**
  - **Friend Spam.**
  - **Hidden Costs.**
  - **Misdirection.**
  - **Price Comparison Prevention.**
  - **Privacy Zuckering.**
  - **Roach Motel.**
  - **Sneak into Basket.**
  - **Trick Questions.**
- **Deceptive Design Hall of Shame.** deceptive.design website.
- **EU Digital Services Act (DSA).** Regulation against dark patterns in EU.
- **FTC enforcement (US).** Federal Trade Commission actions.

### Optimistic UI + Perceived Performance

- **Optimistic UI Pattern.** Update UI before server confirms.
- **Skeleton Screens (Luke Wroblewski).** Perceived performance pattern.
- **Progressive Loading.** Above-the-fold prioritization.
- **Image lazy loading.** loading="lazy".
- **Performance Budgets.** Per-page byte/JS budgets (Tim Kadlec).

### Web Vitals (Google)

- **Core Web Vitals (2020-2024 evolving).**
  - **LCP (Largest Contentful Paint).** < 2.5s good.
  - **INP (Interaction to Next Paint).** Replaced FID em Mar 2024. < 200ms good.
  - **CLS (Cumulative Layout Shift).** < 0.1 good.
- **Additional metrics:** FCP (First Contentful Paint), TTFB (Time to First Byte), Speed Index, TTI (Time to Interactive), TBT (Total Blocking Time).
- **Web Vitals JS library (Google).** Track in production.

### Real User Monitoring (RUM) vs Synthetic

- **RUM products.** SpeedCurve, Calibre, Sentry Performance, New Relic Browser, Datadog RUM, Akamai mPulse, Catchpoint, Honeycomb Web Performance.
- **Synthetic Monitoring.** WebPageTest, Lighthouse CI, Calibre, SpeedCurve LUX, Pingdom, Sematext.
- **Difference.** RUM = real users; Synthetic = controlled lab environments.

### Onboarding tools

- **Driver.js.** Open source onboarding tour.
- **Intro.js.** Open source.
- **Shepherd.js.** Open source.
- **Userpilot.** SaaS onboarding.
- **Appcues.** SaaS onboarding + adoption.
- **Pendo.** SaaS product adoption.
- **WalkMe.** Enterprise.
- **Chameleon.** Onboarding.
- **UserGuiding.** Onboarding.

### Activation funnels (cross lens-26)

- **Amplitude.** Product analytics.
- **Mixpanel.** Product analytics.
- **PostHog.** Open source product analytics.
- **Heap.** Auto-capture analytics.
- **Fullstory.** Session replay + analytics.

### Aha Moment + TTV

- **Aha Moment (Sean Ellis — GrowthHackers).** The moment user gets the value.
- **Time to First Value (TTFV).** Time from signup to aha.
- **Activation Rate.** % users reaching aha.
- **Lenny Rachitsky frameworks.** Lenny's Newsletter benchmarks.

### Cross-device + Cross-surface

- **Responsive Design (Ethan Marcotte, 2010).** Foundational paper.
- **Mobile-First Design (Luke Wroblewski, 2009).** Foundational.
- **Adaptive Design.** Distinct breakpoints.
- **Responsive vs Adaptive distinction.**
- **Cross-device sync patterns.** Single account multiple devices.
- **Offline-First Patterns.** PWA / Service Workers / IndexedDB (cross lens-31).
- **Universal/Isomorphic Apps.** Server + client rendering.

### Conversational UX (AI-Native)

- **Conversational UX patterns.** Slack-style threads / ChatGPT-style chat / Linear-style inline AI / Copilot-style suggestions.
- **AI UX Patterns (Microsoft HAX Toolkit).** Guidelines for Human-AI Interaction (Amershi et al, 2019).
- **Streaming UI (token-by-token).**
- **Multi-modal interactions.** Voice + text + visual.
- **Explainability patterns.** Show AI reasoning steps.
- **Confidence indicators.** Show AI confidence levels.

### i18n + l10n (cross lens-09, lens-29)

- **i18n (Internationalization).** Code prepared for multiple locales.
- **l10n (Localization).** Translation + cultural adaptation.
- **Locale.** Language + region.
- **RTL Support.** Right-to-Left (Arabic, Hebrew).
- **Bidirectional Text (BiDi).**
- **Pseudo-Localization.** Testing i18n readiness.
- **Number / Date / Currency Formatting.** Locale-specific.
- **ICU Message Format.** Plural + gender + select.
- **Cultural Adaptation per Market.** Beyond translation.

---

## Vocabulario canonico

### UCD foundational

- **User-Centered Design (UCD).**
- **ISO 9241-210.**
- **Design Thinking (IDEO 5 stages / Stanford d.school).**
- **Double Diamond (Design Council UK).**
- **Lean UX.**
- **Design Sprint.**

### Service Design

- **Service Design / Service Blueprint.**
- **Customer Journey Map / Experience Map.**
- **Touchpoint / Channel / Moment of Truth.**
- **CX vs UX vs BX.**

### Personas + JTBD

- **Persona / Proto-Persona / Empathy Map / User Archetype / Mental Model.**
- **Persona Spectrum (Microsoft Inclusive Design).**
- **Personas operacionais (owner/gestor/operador/analista/financeiro/suporte/compliance/admin).**
- **Jobs-to-Be-Done (JTBD).**
- **Outcome-Driven Innovation (ODI — Ulwick).**
- **Forces of Progress (Moesta).**
- **Switch Interview.**

### Journey + Flows

- **User Flow / Customer Journey Map / Service Blueprint / User Story Mapping / Storyboard.**

### Behavioral Design

- **Fogg Behavior Model (B = MAP).**
- **Hooked Model (Eyal) — ethical concerns.**
- **Cognitive Biases (Kahneman System 1/2).**
- **Choice Architecture (Thaler-Sunstein "Nudge").**

### Flow + Friction

- **Flow State (Csikszentmihalyi).**
- **Hick's Law / Fitts's Law.**
- **Doherty Threshold (400ms).**
- **Nielsen Response Time Thresholds (0.1s / 1s / 10s).**

### Usability

- **Heuristic Evaluation (Nielsen 10 heuristics).**
- **Cognitive Walkthrough.**
- **Usability Inspection.**

### Metrics

- **HEART Framework (Google Rodden).**
- **AARRR Pirate Metrics (McClure).**
- **PULSE Metrics (replaced by HEART).**
- **NPS (Reichheld 2003).**
- **CSAT / CES.**
- **SUS (Brooke 1986) / SEQ (Sauro).**
- **Time on Task / Task Success Rate / Activation Rate / TTFV / TTV.**

### User Testing

- **Moderated / Unmoderated remote testing.**
- **In-person / Diary studies.**
- **Card sorting / Tree testing.**
- **Five-second test.**
- **A/B testing for UX.**

### IA

- **Information Architecture (Rosenfeld-Morville Polar Bear Book).**
- **Site map / Information hierarchy.**
- **Navigation patterns.**

### Design Systems

- **Material Design / Apple HIG / Fluent UI / Polaris / Carbon / Lightning / Atlassian / GitHub Primer.**
- **Storybook / zeroheight.**

### Microcopy + Voice

- **UX Writing (Yifrah).**
- **MailChimp Content Style Guide.**
- **Tone of Voice 4 dimensions (Nielsen Norman).**
- **Plain Language.**

### Accessibility

- **WCAG 2.0/2.1/2.2/3.0 (Silver draft).**
- **WCAG Levels A/AA/AAA.**
- **POUR (Perceivable/Operable/Understandable/Robust).**
- **WAI-ARIA.**
- **Section 508 / EN 301 549 / EAA / ATAG / UAAG / ADA / AODA.**
- **Inclusive Design (Microsoft).**
- **Universal Design (Ronald Mace 1985).**
- **Persona Spectrum (Permanent/Temporary/Situational).**

### Accessibility tools

- **Axe DevTools / WAVE / Lighthouse / Pa11y / Storybook a11y / Tenon / Siteimprove / Stark.**

### Screen Readers

- **NVDA / JAWS / VoiceOver / TalkBack / Narrator.**

### Dark Patterns

- **Brignull Deceptive Design Taxonomy (12 patterns).**
- **EU DSA enforcement / FTC enforcement.**
- **Deceptive Design Hall of Shame.**

### Performance

- **Optimistic UI / Skeleton Screens / Progressive Loading / Lazy Loading.**
- **Performance Budgets (Kadlec).**
- **Core Web Vitals (LCP / INP / CLS) + FCP/TTFB/SI/TTI/TBT.**
- **RUM (SpeedCurve/Calibre/Sentry/New Relic/Datadog/Akamai/Catchpoint).**
- **Synthetic (WebPageTest/Lighthouse CI/Calibre/SpeedCurve LUX/Pingdom).**

### Onboarding

- **Driver.js / Intro.js / Shepherd.js / Userpilot / Appcues / Pendo / WalkMe / Chameleon / UserGuiding.**
- **Aha moment (Sean Ellis).**
- **Time to First Value (TTFV) / TTV.**

### Activation

- **Amplitude / Mixpanel / PostHog / Heap / Fullstory.**

### Cross-device

- **Responsive Design (Marcotte 2010).**
- **Mobile-First (Wroblewski 2009).**
- **Adaptive Design.**
- **Offline-First / PWA / Service Workers.**
- **Universal/Isomorphic Apps.**

### Conversational UX (AI)

- **AI UX Patterns (Microsoft HAX Toolkit Amershi et al 2019).**
- **Streaming UI / Multi-modal / Explainability / Confidence indicators.**

### i18n + l10n

- **Locale / RTL / BiDi / Pseudo-localization / ICU Message Format / Cultural Adaptation.**

### 6 UI States canonicos

- **Empty / Loading / Error / Success / Partial / Offline.**

### Anti-padroes nomeados

- **Dark Patterns Brignull (12 patterns).**
- **Density overload.**
- **Onboarding linear sem adaptacao.**
- **Acessibilidade best-effort sem audit.**
- **Single locale claimed sem RTL test.**
- **Microcopy hardcoded sem voice guidelines.**
- **Performance budget ausente.**
- **Continuous research apenas discovery inicial.**

---

## Praticas recomendadas

### UCD discipline

- **UCD ISO 9241-210 baseline.**
- **Design Thinking 5-stages per feature critica.**
- **Lean UX em early stage.**
- **Design Sprint para problemas ambiguous.**

### Personas

- **Personas operacionais explicit (owner/gestor/operador/analista/etc).**
- **JTBD complementa personas.**
- **Empathy Maps para deep-dive.**
- **Proto-personas em early stage; refinar com pesquisa.**

### Journey

- **Customer Journey Map per persona critica.**
- **Service Blueprint cross-discipline.**
- **User Flow per fluxo critico.**

### Behavioral

- **Fogg Behavior Model awareness.**
- **Cognitive Biases mapped.**
- **Avoid Hooked Model dark side.**

### Usability

- **Heuristic Evaluation Nielsen 10 antes de release.**
- **Cognitive Walkthrough per fluxo critico.**

### Metrics

- **HEART Framework + Goals/Signals/Metrics.**
- **NPS quarterly.**
- **SUS para usability post-task.**
- **TTV/TTFV tracked.**
- **Activation rate per persona.**

### User Testing

- **Continuous research como governance.**
- **Mix moderated + unmoderated.**
- **Card sorting + tree testing para IA.**
- **Diary studies para longitudinal.**

### Design Systems

- **Adopt OR build Design System (cross lens-07).**
- **Storybook documentation.**

### Microcopy + Voice

- **Voice + Tone guidelines documented.**
- **UX Writing as discipline.**
- **Plain Language baseline.**

### Accessibility

- **WCAG 2.2 AA mandatory.**
- **WCAG AAA em fluxos criticos.**
- **Screen reader testing (NVDA + JAWS + VoiceOver).**
- **Axe DevTools em CI.**
- **EAA 2025 compliance EU.**
- **Inclusive Design (Persona Spectrum).**

### Dark Patterns

- **Lista de praticas proibidas documented.**
- **EU DSA + FTC awareness.**
- **Audit periodica.**
- **Approval etica em mudancas sensiveis.**

### Performance

- **Performance Budgets per page.**
- **Core Web Vitals (LCP/INP/CLS) tracked.**
- **RUM em production.**
- **Synthetic em CI.**
- **Skeleton screens em loading critico.**
- **Optimistic UI em mutations rapidas.**

### Onboarding

- **TTV como metrica central.**
- **Adaptive per persona/maturity.**
- **Aha moment identified + tracked.**

### Cross-device

- **Mobile-First Design baseline.**
- **Responsive 6 breakpoints canonical.**
- **Offline-First em mobile critico.**

### Conversational UX (AI)

- **Microsoft HAX Toolkit Amershi 2019 18 guidelines.**
- **Streaming UI para latency hiding.**
- **Explainability + confidence indicators.**

### i18n

- **i18n Day 1 se multi-locale planned.**
- **RTL Day 1 se mercado RTL.**
- **Pseudo-localization em CI.**
- **Cultural adaptation per mercado.**

---

## Anti-padroes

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

- **Heuristic Evaluation skipped.** Catch obvious issues missed.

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

### Cross-device mismatch

- **Desktop-first em produto mobile-heavy.** Bad UX mobile.
- **Responsive sem mobile-first.** Inferior mobile UX.

### Conversational UX (AI) mismatch

- **AI sem explainability.** User mistrust.
- **AI sem confidence indicators.** Overconfidence harm.
- **Streaming UI ausente em LLM apps.** Perceived latency.

### i18n mismatch

- **i18n afterthought.** Hardcoded strings.
- **RTL nao testado em EAA market.** Layout broken.
- **Translation sem cultural adaptation.** Localization superficial.

---

## Gatilhos de deteccao

### Explicita

- **UCD termos:** "User-Centered Design", "Norman", "ISO 9241-210", "Design Thinking", "IDEO", "Double Diamond", "Lean UX", "Design Sprint".
- **Service Design:** "Service Blueprint", "Customer Journey Map", "Stickdorn".
- **JTBD:** "Jobs-to-Be-Done", "Christensen", "Ulwick", "Moesta", "Switch Interview".
- **Personas:** "personas", "proto-personas", "Empathy Map", "Cooper".
- **Behavioral:** "Fogg Behavior Model", "Hooked Model", "Nir Eyal", "Kahneman", "Thinking Fast and Slow".
- **Usability:** "Heuristic Evaluation", "Nielsen 10 heuristics", "Cognitive Walkthrough".
- **Metrics:** "HEART Framework", "AARRR Pirate Metrics", "NPS", "CSAT", "CES", "SUS", "SEQ".
- **Testing:** "moderated testing", "unmoderated", "card sorting", "tree testing", "UserTesting", "Maze", "Lookback", "dscout".
- **IA:** "Information Architecture", "Rosenfeld", "Polar Bear Book".
- **Design Systems:** "Material Design", "Apple HIG", "Fluent UI", "Polaris", "Carbon", "Lightning", "Atlassian", "Storybook", "zeroheight".
- **Microcopy:** "UX Writing", "Yifrah", "MailChimp Content Style Guide", "Tone of Voice".
- **Accessibility:** "WCAG", "WCAG 2.2", "WCAG 3.0 Silver", "WAI-ARIA", "Section 508", "EN 301 549", "EAA", "ATAG", "ADA".
- **A11y tools:** "Axe DevTools", "WAVE", "Lighthouse", "Pa11y", "Storybook a11y", "Tenon", "Siteimprove", "Stark".
- **Screen Readers:** "NVDA", "JAWS", "VoiceOver", "TalkBack".
- **Inclusive Design:** "Inclusive Design Toolkit", "Persona Spectrum", "Universal Design", "Ronald Mace".
- **Dark Patterns:** "Brignull", "Deceptive Design", "EU DSA", "FTC enforcement".
- **Performance:** "Core Web Vitals", "LCP", "INP", "CLS", "Performance Budget", "Kadlec", "Skeleton Screens", "Optimistic UI".
- **RUM:** "SpeedCurve", "Calibre", "Sentry Performance", "New Relic Browser", "Datadog RUM".
- **Onboarding:** "Driver.js", "Intro.js", "Shepherd.js", "Userpilot", "Appcues", "Pendo", "WalkMe".
- **Activation:** "Amplitude", "Mixpanel", "PostHog", "Heap", "Fullstory".
- **Aha moment:** "Aha moment", "Sean Ellis", "Time to First Value", "TTV".
- **Responsive:** "Responsive Design", "Marcotte", "Mobile-First", "Wroblewski".
- **AI UX:** "HAX Toolkit", "Amershi", "Human-AI Interaction guidelines", "Conversational UX".

### Implicita

- **Briefing menciona "experiencia do usuario":** UCD + personas + journey + usability.
- **Briefing menciona "acessibilidade" / "WCAG":** Accessibility deep + screen readers + EAA.
- **Briefing menciona "onboarding":** TTV + Aha moment + adaptive trail.
- **Briefing menciona "multi-tenant":** Personas operacionais explicit.
- **Briefing menciona "compliance" / "regulado":** Dark patterns audit + EU DSA.
- **Briefing menciona "performance":** Core Web Vitals + Performance Budgets + RUM.
- **Briefing menciona "global" / "multi-idioma":** i18n + RTL + cultural adaptation.
- **Briefing menciona "AI" / "chatbot":** Conversational UX + HAX Toolkit + explainability.
- **Briefing menciona "metrics" / "engagement":** HEART + AARRR + NPS.

---

## Heuristicas finais

### UCD

- **UCD ISO baseline.**
- **Pesquisa continua como governance.**
- **Lean UX early stage; Design Sprint para ambiguity.**

### Personas

- **Personas operacionais em B2B multi-tenant.**
- **JTBD complementa personas demograficas.**

### Behavioral

- **Avoid Hooked Model dark side.**
- **Cognitive Biases mapped.**

### Usability

- **Nielsen 10 heuristics antes de release.**

### Metrics

- **HEART Framework canonical.**
- **TTV/TTFV mandatory em SaaS.**

### Accessibility

- **WCAG 2.2 AA mandatory.**
- **AAA em fluxos criticos.**
- **EAA 2025 compliance EU.**
- **Inclusive Design Persona Spectrum.**

### Dark Patterns

- **Lista proibida + audit periodica.**
- **Approval etica em mudancas sensiveis.**

### Performance

- **Performance Budgets per page.**
- **Core Web Vitals tracked.**
- **RUM em production.**

### AI UX

- **HAX Toolkit Microsoft.**
- **Streaming + Explainability + Confidence.**

### i18n

- **i18n Day 1.**
- **RTL Day 1 em mercado RTL.**

---

## Conexao com lentes irmas

### Upstream

- **Lente 9 — Variability.** Entitlements + roles → personas operacionais. **Termos:** Persona, Entitlement, Tier.
- **Lente 1 — Domain.** Bounded contexts → operational personas mapping. **Termos:** Bounded Context.

### Downstream

- **Lente 6 — UI Macro.** UX → UI architecture. **Termos:** Surface, Navigation.
- **Lente 7 — Components.** Design System + component library. **Termos:** Component, Design Tokens.
- **Lente 29 — Content.** Microcopy + i18n strings. **Termos:** Microcopy, Voice + Tone, i18n.
- **Lente 31 — Surfaces.** Cross-device + offline-first. **Termos:** Surface, PWA, Cross-device.
- **Lente 26 — Analytics.** HEART + AARRR + Activation. **Termos:** AARRR, HEART, Activation Rate.

### Irmas Onda 5

- **Lente 6 — UI Macro** (`lens-06-ui-macro`)
- **Lente 7 — Components** (`lens-07-components`)
- **Lente 29 — Content** (`lens-29-content`)
- **Lente 31 — Surfaces** (`lens-31-surfaces`)

### Vocabulario compartilhado

- **Persona** — lens-05 (canonical), lens-09 (entitlement context). Convencao: canonical aqui.
- **Customer Journey Map / Service Blueprint** — lens-05 (canonical). Convencao: canonical aqui.
- **JTBD** — lens-05 (canonical), lens-15 (opportunities). Convencao: canonical aqui.
- **Design System** — lens-05 (UX layer), lens-07 (components impl). Convencao: principles aqui; impl em lens-07.
- **Microcopy / Tone of Voice** — lens-05 (UX principles), lens-29 (content impl). Convencao: principles aqui.
- **WCAG / Accessibility** — lens-05 (canonical UX), lens-07 (component a11y), lens-31 (surfaces a11y). Convencao: canonical aqui.
- **Dark Patterns** — lens-05 (canonical), lens-16 (risks + compliance), lens-20 (governance). Convencao: canonical aqui.
- **Core Web Vitals / Performance Budgets** — lens-05 (canonical UX metric), lens-17 (observability impl), lens-25 (release gates). Convencao: declared aqui.
- **Onboarding tool** — lens-05 (canonical), lens-31 (surface-specific). Convencao: pattern aqui.
- **i18n / l10n / RTL** — lens-09 (variability), lens-05 (UX strategy), lens-29 (content). Convencao: strategy aqui; impl em lens-09/29.

### Anti-padroes de fronteira

- **Modelar component impl aqui.** Pertence a lens-07.
- **Modelar i18n string content aqui.** Pertence a lens-29.
- **Modelar UI navigation impl aqui.** Pertence a lens-06.
- **Modelar surface technical aqui.** Pertence a lens-31.

---

## Limites

- **Component impl** — lens-07.
- **i18n string content** — lens-29.
- **UI navigation impl** — lens-06.
- **Surface technical** — lens-31.
- **Analytics impl** — lens-26.
- **Stack RUM product** — Stack Gate.
- **Stack onboarding tool** — Stack Gate.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-05-experience/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 5)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-05/`
- **Agente da lente:** `agents/modeling/wave-5/lens-05-experience.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa partindo do framework canonical (taxonomy 30kB+). Termos taxonomicos canonicos em ingles per decisao v1.13.0+. ~120 termos + 80 metodos/frameworks (UCD Norman 1986/1988 + ISO 9241-210, IDEO Design Thinking + Stanford d.school + Double Diamond, Service Design Stickdorn + Service Blueprint Shostack 1984 + Customer Journey Map Forrester + Experience Map, CX vs UX vs BX, JTBD Christensen + ODI Ulwick + Forces of Progress Moesta + Switch Interview, Personas Cooper 1999 + Proto-Personas Lean UX Gothelf-Seiden + Empathy Maps XPLANE Gray + Mental Models Indi Young + Persona Spectrum Microsoft, User Flow + Customer Journey + Service Blueprint + User Story Mapping Patton + Storyboards, Fogg Behavior Model 2009 + Hooked Model Eyal + Thinking Fast and Slow Kahneman + Choice Architecture Thaler-Sunstein Nudge + Predictably Irrational Ariely, Flow State Csikszentmihalyi 1990 + Hick's Law + Fitts's Law + Doherty Threshold IBM 1979 + Nielsen Response Time Thresholds, Heuristic Evaluation Nielsen 1994 + 10 heuristics + Cognitive Walkthrough, HEART Framework Google Rodden 2010 + AARRR Pirate Metrics McClure + PULSE replaced + NPS Reichheld 2003 + CSAT + CES + SUS Brooke 1986 + SEQ Sauro + Time on Task, Moderated/Unmoderated remote testing + UserTesting/Userlytics/dscout/Lookback/Maze, Card Sorting OptimalSort + Tree Testing TreeJack + Five-Second Test, Lean UX Canvas + Design Sprint Knapp 2016 + Design Sprint 2.0 AJ&Smart, UX Research Repository Dovetail/Reframer/Aurelius/EnjoyHQ/Notably, IA Rosenfeld-Morville Polar Bear Book 1998, Figma/Sketch/Balsamiq/Whimsical/Excalidraw + Framer/Principle/ProtoPie/Origami Studio + Adobe XD, Material Design + Apple HIG + Fluent UI + Polaris + Carbon + Lightning + Atlassian + GitHub Primer + Storybook + zeroheight, UX Writing Yifrah 2017 + MailChimp Content Style Guide + Nielsen Norman 4 dimensions Tone of Voice + Plain Language Movement, WCAG 2.0/2.1/2.2/3.0 Silver draft + Levels A/AA/AAA + POUR + WAI-ARIA + Section 508 + EN 301 549 + EAA 2025 + ATAG + UAAG + ADA + AODA, Axe DevTools Deque + WAVE WebAIM + Lighthouse + Pa11y + Storybook a11y + Tenon + Siteimprove + Stark Figma, NVDA + JAWS + VoiceOver + TalkBack + Narrator, Inclusive Design Microsoft + Universal Design Ronald Mace 1985 7 principles + Persona Spectrum Permanent/Temporary/Situational, Brignull Deceptive Design Taxonomy 12 patterns + EU DSA + FTC enforcement + Deceptive Design Hall of Shame, Optimistic UI + Skeleton Screens Wroblewski + Progressive Loading + Performance Budgets Kadlec, Core Web Vitals LCP/INP/CLS + FCP/TTFB/SI/TTI/TBT + Web Vitals JS Google, RUM SpeedCurve/Calibre/Sentry/New Relic/Datadog/Akamai/Catchpoint/Honeycomb + Synthetic WebPageTest/Lighthouse CI/Calibre/SpeedCurve LUX/Pingdom/Sematext, Driver.js + Intro.js + Shepherd.js + Userpilot + Appcues + Pendo + WalkMe + Chameleon + UserGuiding, Amplitude + Mixpanel + PostHog + Heap + Fullstory, Aha Moment Sean Ellis + TTFV/TTV + Lenny Rachitsky, Responsive Design Marcotte 2010 + Mobile-First Wroblewski 2009 + Adaptive Design + Offline-First PWA/Service Workers + Universal/Isomorphic, AI UX Patterns Microsoft HAX Toolkit Amershi 2019 + Streaming UI + Multi-modal + Explainability + Confidence indicators, i18n + l10n + ICU Message Format + RTL + BiDi + Pseudo-localization). 24 praticas + 23 anti-padroes + 9 categorias heuristicas + 5 lentes downstream + 10 termos compartilhados + 4 anti-padroes de fronteira + 7 limites. |
