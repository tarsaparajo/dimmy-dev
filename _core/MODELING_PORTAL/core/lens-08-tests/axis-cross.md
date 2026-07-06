---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 8
lens_slug: "tests"
lens_name: "Modelagem de Testes e Validacao"
wave: 8
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 8: Modelagem de Testes e Validacao

**Companheiro:** `_core/MODELING_PORTAL/core/lens-08-tests/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 8). Arquetipos representam combinacoes coerentes. Decisoes sobre **Test Pyramid + Camadas + Contract Testing + Coverage + SAST/DAST + AI Evals + Chaos + Per-Superficie + Mutation + Property + Flaky + TDD/BDD** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Piramide de testes** | classica / diamante / inversa contract-heavy / trofeu / inversa (pesado em e2e via contract) |
| **Camadas obrigatorias** | unit / + integration / + contract / + e2e + visual + a11y |
| **Posicao contract testing** | nao / consumer-driven Pact / spec-first OpenAPI+AsyncAPI mocks |
| **Cobertura minima** | sem / linha / branch / mutation testing |
| **Postura SAST/DAST** | dependency audit / SAST em CI / + DAST / + SBOM |
| **Mocks para componentes estocasticos (v1.21.0+, ex-Testes de IA — movido para Lente 21)** | sem mocks / record-replay de respostas reais / deterministic seed quando provedor suporta / mock models para unit tests / hybrid record-replay + mock fallback |
| **Fixtures** | factories codigo / factory_bot / dataset referencia versionado |
| **Testes de caos** | nao / staging periodico / producao continuo / em producao como pratica continua |
| **Estrategia por superficie** | cross lens-31 |
| **Estrategia de fixtures** | factories no codigo / factory_bot ou equivalente / dataset de referencia versionado |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Test pyramid model (v1.13.0+)** | Pyramid Cohn 2009 default backend / Diamond Spotify integration-heavy / Honeycomb Spotify integration-dominant / Trophy Dodds 2018 modern frontend / Inverted E2E heavy ANTI |
| **Test category coverage (v1.13.0+)** | Unit only / + Integration / + Contract / + E2E / + Visual regression / + a11y / + Performance / + Load / + Stress / + Soak / + Spike / + Security SAST+DAST / + Chaos engineering / + Mutation testing / + Property-based / + Snapshot / + Fuzz / + AI evals cross lens-21 |
| **Test framework per language (v1.13.0+)** | JS Jest+Vitest+Mocha+AVA+Tape+Playwright Test+Cypress+Testing Library+Storybook Interactions / Python pytest+unittest+nose2+Hypothesis / Java JUnit5+TestNG+Spock+AssertJ+Mockito / Ruby RSpec+Minitest+Cucumber+FactoryBot / Go testing+testify+Ginkgo+Gomega+gocheck / Rust cargo test+proptest+quickcheck / C# xUnit+NUnit+MSTest+FluentAssertions+Moq / PHP PHPUnit+Pest+Codeception+Behat / Swift XCTest+Quick+Nimble+Swift Testing / Kotlin JUnit5+Kotest+MockK |
| **E2E framework (v1.13.0+)** | nao / Playwright Microsoft cross-browser+mobile emulation+tracing+visual / Cypress.io JS-first great DX / Selenium original declining / WebdriverIO Selenium improved / Puppeteer Google Chrome-only / TestCafe DevExpress / Nightwatch.js Selenium-based |
| **Mobile testing framework (v1.13.0+)** | nao / Detox Wix React Native E2E / Maestro mobile.dev cross-platform / Appium cross-platform Selenium-based / XCUITest iOS native / Espresso Android native / UI Automator Android system / EarlGrey Google iOS |
| **Visual regression tool (v1.13.0+)** | nao / Percy BrowserStack visual review / Chromatic Storybook UI review+visual integrated / Applitools Eyes visual AI / BackstopJS OS CSS regression / Playwright Visual Comparisons built-in / Cypress Visual Regression plugin / reg-suit OS |
| **a11y testing tool (v1.13.0+)** | nao / axe-core Deque industry standard / Pa11y OS CLI / WAVE WebAIM extension+API / Lighthouse Google built-in / jest-axe / playwright-axe / cypress-axe / NVDA screen reader / JAWS Windows / VoiceOver Apple |
| **Performance testing tool (v1.13.0+)** | nao / k6 Grafana modern Go+JS scripting / JMeter Apache Java classic / Locust Python distributed / Gatling Scala high-performance / Artillery Node.js / Vegeta Go HTTP / wrk2 HTTP benchmarking |
| **Contract testing tool (v1.13.0+)** | nao / Pact Pact Foundation CDC / Spring Cloud Contract JVM / Hoverfly service virtualization / OpenAPI schema validation spec-first cross lens-12 / AsyncAPI testing event contracts / gRPC Buf breaking-change detection Protobuf / JSON Schema validation generic |
| **Chaos engineering tool (v1.13.0+)** | nao / Chaos Monkey Netflix original random instance termination / Chaos Toolkit OS / Litmus CNCF Kubernetes / Gremlin commercial platform / AWS Fault Injection Simulator FIS native / Steadybit modern / Toxiproxy Shopify network proxy+failure injection |
| **Mutation testing tool (v1.13.0+)** | nao / Stryker Mutator JS+TS+.NET+Scala / PIT pitest Java / mutmut Python / mutant Ruby |
| **Property-based testing tool (v1.13.0+)** | nao / QuickCheck Haskell original / Hypothesis Python most popular / fast-check JS+TS modern / proptest Rust / ScalaCheck Scala |
| **SAST tool (cross lens-25) (v1.13.0+)** | nao / SonarQube / Semgrep / CodeQL GitHub / Snyk Code commercial / Checkmarx commercial / Veracode commercial / Brakeman Ruby / Bandit Python / gosec Go / Roslyn analyzers .NET |
| **DAST tool (cross lens-25) (v1.13.0+)** | nao / OWASP ZAP OS / Burp Suite Professional / Acunetix commercial / Netsparker commercial |
| **Dependency audit tool (v1.13.0+)** | nao / Dependabot GitHub / Renovate Mend / Snyk Dependencies / npm audit / pip-audit / bundle audit / cargo audit / OWASP Dependency-Check |
| **AI evals tool (cross lens-21) (v1.13.0+)** | nao / LangSmith LangChain tracing+evals integrated / Langfuse OS LLM observability+evals / Ragas RAG evaluation / DeepEval Pytest-style LLM / Promptfoo prompt eval+red-teaming / OpenAI Evals native / Inspect AI Anthropic+UK AISI safety / Confident AI production / TruLens / Galileo |
| **Device farm provider (v1.13.0+)** | nao / BrowserStack real device cloud+VMs / Sauce Labs browser+mobile cloud / AWS Device Farm AWS-managed real devices / Firebase Test Lab Google-managed Android+iOS / LambdaTest cross-browser+mobile / Perfecto Perforce enterprise / Kobiton |
| **Coverage tool (v1.13.0+)** | nao / Istanbul+nyc JS+TS / coverage.py Python / JaCoCo Java / SimpleCov Ruby / gocover Go / tarpaulin Rust |
| **Coverage threshold target (v1.13.0+)** | sem ANTI / linha 70-80% baseline / branch 60-70% tighter / mutation score 60%+ strongest signal |
| **BDD framework (v1.13.0+)** | nao / Cucumber Gherkin de facto / SpecFlow .NET / Behat PHP / Behave Python / JBehave Java / Concordion / Spock Groovy / Pest Laravel-style |
| **TDD discipline (v1.13.0+)** | nao / opt-in / sistemic red-green-refactor / + Outside-In ATDD+BDD+Unit |
| **Flaky test management tool (v1.13.0+)** | nao / Buildkite Test Analytics / CircleCI Test Insights / Datadog Test Visibility / Launchable ML test selection / GitHub Actions Flaky Tests / quarantine + root-cause mandatory |
| **Test parallelization strategy (v1.13.0+)** | nao / Jest --maxWorkers built-in / pytest-xdist parallel / Playwright workers built-in / Cypress Parallelization Cypress Cloud / CircleCI test splitting auto-split / Buildkite parallelism built-in / Bazel test selection hermetic |
| **Test impact analysis (v1.13.0+)** | nao / Microsoft Test Impact Analysis research / Launchable ML-based test selection / Bazel test selection hermetic |
| **Test data management (v1.13.0+)** | nao / Synthetic data generation Faker multi-lang+Snaplet+Tonic.ai+Mockaroo+mimesis Python / Data masking dbt-data-quality+Snowflake masking+Acra Cossack Labs cross lens-28 / Data sanitization PII removal / Database snapshots Aurora+RDS+pg_dump / Fixture factories FactoryBot Ruby+Factory Boy Python+factory.ts JS |
| **Test environments strategy (v1.13.0+)** | nao / Ephemeral per-PR cross lens-23+25 / Testcontainers Docker-based test infra PostgreSQL+Kafka+Redis / LocalStack AWS local emulation / Mockoon OpenAPI mock server / WireMock HTTP mock server / Prism OpenAPI mocks |
| **Snapshot testing usage (v1.13.0+)** | nao / opt-in limited / Inline snapshots toMatchInlineSnapshot easier review / Review snapshots in PR don't auto-update |
| **Mocking philosophy (v1.13.0+)** | nao / London school interaction tests+heavy mocks outside-in / Detroit+Chicago school state tests+minimal mocks classical / Test doubles taxonomy Meszaros Dummy+Stub+Spy+Mock+Fake |
| **Test reporting platform (v1.13.0+)** | nao / Allure Framework multi-language / ReportPortal real-time / Datadog Test Visibility analytics+flaky detection / Buildkite Test Analytics native / CircleCI Test Insights native |
| **A/B test infrastructure (cross lens-26) (v1.13.0+)** | nao / Frequentist p-values+power / Bayesian posterior probability / GrowthBook OS / Statsig / Optimizely / LaunchDarkly Experimentation / Split.io |
| **AI testing maturity (cross lens-21) (v1.13.0+)** | nao / Manual evals ad-hoc / Eval framework structured datasets+metrics / CI evals automatic gates in CI / Production evals continuous monitoring / + Adversarial red-team continuous PyRIT+Garak |
| **Contract testing maturity (cross lens-12) (v1.13.0+)** | Manual mocks / OpenAPI mocks generated from spec Mockoon+Prism / Pact CDC consumer-driven / Schema registry centralized |
| **Per-surface test strategy (cross lens-31) (v1.13.0+)** | nao / web Playwright+Cypress+Testing Library+axe-core+Percy / mobile native XCUITest+Espresso+Detox+Maestro+Firebase Test Lab / mobile hybrid web tools+native bridges+CodePush testing / browser extension Playwright with extension loaded+Chrome Web Store testing / desktop Spectron Electron+Playwright Desktop+Squirrel update testing / WordPress plugin PHPUnit+Cypress+WordPress.org compatibility matrix / webhooks contract testing+replay testing+signature verification |
| **Outside-In TDD adoption (v1.13.0+)** | nao / opt-in / sistemic (ATDD → BDD → Unit TDD Freeman+Pryce GOOS 2009) |
| **ATDD adoption (v1.13.0+)** | nao / opt-in / sistemic acceptance tests guide development |
| **Continuous testing in production (v1.13.0+)** | nao / Synthetic monitoring cross lens-17 / + Production canary evals / + Production Game Day chaos exercises |
| **Test smells review (Meszaros 2007) (v1.13.0+)** | nao / opt-in / sistemic (Obscure test + Conditional test logic + Test code duplication + Test logic in production + Erratic test + Slow test + Mystery guest) |
| **Eval gates in CI (cross lens-21+25) (v1.13.0+)** | nao / regression / + toxicity / + cost / + latency |
| **Penetration testing (v1.13.0+)** | nao / opt-in annual / sistemic + bug bounty programs (HackerOne+Bugcrowd) / sistemic + bug bounty programs HackerOne+Bugcrowd |
| **Test smells review Meszaros 2007 (v1.13.0+)** | nao / opt-in / sistemic (Obscure test + Conditional test logic + Test code duplication + Test logic in production + Erratic test + Slow test + Mystery guest) |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Solo Dev Minimal Testing Vibe

**Combinacao:**
- Piramide de testes: classica + apenas unit smoke
- Camadas obrigatorias: unit basico
- Posicao contract testing: nao
- Cobertura minima: sem
- Postura SAST/DAST: dependency audit basico
- Testes de IA: nao OR manuais ad hoc
- Fixtures: factories no codigo
- Testes de caos: nao
- Test pyramid model: Pyramid Cohn baseline
- Test category coverage: Unit only
- Test framework: Jest OR Vitest baseline
- E2E framework: nao (vibe coding)
- Coverage tool: opt-in
- Coverage threshold target: sem
- TDD discipline: nao (vibe coding)
- Mocking philosophy: minimal mocks
- Eval gates in CI: nao

**Quando aplica:**
- Solo dev / hobby projects
- MVP early stage
- Pre-monetization

**Tradeoffs:**
- Velocity maxima.
- Quality risk alto em production.
- Debt accumulation prevista.

---

### Arquetipo B — Startup TDD Trunk-Based + Jest/Vitest

**Combinacao:**
- Piramide de testes: classica Pyramid Cohn 2009
- Camadas obrigatorias: unit + integration baseline
- Posicao contract testing: opt-in OpenAPI mocks
- Cobertura minima: linha 70%
- Postura SAST/DAST: dependency audit + SAST em CI Semgrep
- Testes de IA: opt-in evals manuais ad hoc (se LLM usado)
- Fixtures: factories no codigo + factory_bot equivalent
- Testes de caos: nao
- Test pyramid model: Pyramid Cohn 2009 default backend
- Test category coverage: Unit + Integration + opt-in Contract
- Test framework: Jest OR Vitest + Testing Library + Storybook Interactions
- E2E framework: Playwright opt-in
- Mobile testing: nao (web-only)
- Visual regression: opt-in Chromatic se Storybook usado
- a11y testing: opt-in axe-core baseline
- Performance testing: opt-in k6
- Contract testing tool: opt-in OpenAPI schema validation
- SAST tool: Semgrep baseline
- DAST tool: opt-in OWASP ZAP
- Dependency audit tool: Dependabot + npm audit
- Coverage tool: Istanbul+nyc OR coverage.py
- Coverage threshold target: linha 70-80% baseline
- BDD framework: opt-in Cucumber se cenarios usados
- TDD discipline: opt-in red-green-refactor
- Flaky test management tool: GitHub Actions retry + quarantine basico
- Test parallelization strategy: Jest --maxWorkers
- Test data management: factory_bot OR Faker
- Test environments strategy: Testcontainers OR Vercel Preview ephemeral
- Snapshot testing usage: opt-in limited
- Mocking philosophy: Detroit minimal mocks
- Test reporting platform: GitHub Actions UI baseline
- Per-surface test strategy: web only
- Eval gates in CI: opt-in se AI em production
- Continuous testing in production: Synthetic monitoring opt-in

**Quando aplica:**
- Startup Series A-B (5-30 engineers)
- B2B SaaS web
- Trunk-based + CI gates established

**Tradeoffs:**
- Discipline + velocity balance.
- Coverage threshold pragmatico.
- Investment moderado.

---

### Arquetipo C — Mature SaaS Test Pyramid + Contract Testing + Visual + a11y

**Combinacao:**
- Piramide de testes: Pyramid classica + Trophy frontend
- Camadas obrigatorias: unit + integration + contract + e2e + visual + a11y
- Posicao contract testing: consumer-driven Pact CDC + OpenAPI spec-first
- Cobertura minima: linha 80% + branch 70%
- Postura SAST/DAST: SAST + DAST + SBOM + dependency audit
- Testes de IA: automatizados em CI (se LLM usado)
- Fixtures: factory_bot + dataset referencia versionado
- Testes de caos: staging periodico
- Test pyramid model: Pyramid backend + Trophy frontend
- Test category coverage: Unit + Integration + Contract + E2E + Visual regression + a11y + Performance + Load + Security
- Test framework: Jest+Vitest+Playwright Test (JS) + pytest+Hypothesis (Python) + JUnit5+Mockito (Java)
- E2E framework: Playwright cross-browser
- Mobile testing: Detox React Native OR Maestro cross-platform
- Visual regression tool: Chromatic Storybook integrated OR Percy
- a11y testing tool: axe-core + jest-axe + playwright-axe + Lighthouse
- Performance testing tool: k6 Grafana modern
- Contract testing tool: Pact CDC + OpenAPI schema validation
- SAST tool: SonarQube + Semgrep dual
- DAST tool: OWASP ZAP
- Dependency audit tool: Dependabot + Snyk Dependencies
- AI evals tool: Langfuse OS + LangSmith dual (se AI)
- Coverage tool: Istanbul + JaCoCo per language
- Coverage threshold target: linha 80% + branch 70%
- BDD framework: Cucumber Gherkin (opt-in se cenarios usados)
- TDD discipline: sistemic red-green-refactor
- Flaky test management tool: Buildkite Test Analytics OR Datadog Test Visibility + quarantine + root-cause mandatory
- Test parallelization strategy: Jest --maxWorkers + pytest-xdist + Playwright workers + Cypress Parallelization
- Test impact analysis: opt-in Launchable
- Test data management: factory_bot + Snaplet synthetic data + data masking cross lens-28
- Test environments strategy: Ephemeral per-PR + Testcontainers + LocalStack
- Snapshot testing usage: opt-in limited + Inline snapshots
- Mocking philosophy: Detroit minimal mocks + classical state tests
- Test reporting platform: Allure Framework OR Datadog Test Visibility
- A/B test infrastructure: GrowthBook OS
- AI testing maturity: CI evals (se AI)
- Contract testing maturity: Pact CDC + Schema registry centralized
- Per-surface test strategy: web Playwright+Cypress+axe-core+Percy + mobile XCUITest+Espresso+Detox+Firebase Test Lab
- Outside-In TDD adoption: opt-in
- Continuous testing in production: Synthetic monitoring + production canary
- Test smells review: sistemic Meszaros 2007
- Eval gates in CI: regression + cost + latency
- Penetration testing: annual professional

**Quando aplica:**
- Mature SaaS ($10M-$50M ARR)
- 30-100 engineers
- Compliance + quality focus

**Tradeoffs:**
- Quality maxima.
- Investment significativo em test infra.
- Velocity solida apos investment.

---

### Arquetipo D — AI-Native Production Evals + Eval Gates CI

**Combinacao:**
- Piramide de testes: Pyramid + AI evals layer
- Camadas obrigatorias: unit + integration + contract + e2e + AI evals
- Testes de IA: continuos producao + ground truth dataset
- Test pyramid model: Pyramid + AI evals dominante
- Test category coverage: Unit + Integration + Contract + E2E + AI evals + Adversarial red-team
- Test framework: Jest+pytest baseline
- E2E framework: Playwright
- Contract testing tool: Pact + OpenAPI + AI contract schemas
- AI evals tool: LangSmith + Langfuse + Ragas + DeepEval + Inspect AI multi-stack
- Dependency audit tool: Snyk + Dependabot
- SAST tool: Semgrep + CodeQL
- Coverage tool: Istanbul + coverage.py
- Coverage threshold target: linha 75% + AI eval pass rate > 90%
- TDD discipline: sistemic + AI evals first
- AI testing maturity: Production evals continuous monitoring + Adversarial red-team (PyRIT+Garak)
- Eval gates in CI: regression + toxicity + cost + latency completo
- Continuous testing in production: production canary evals + Adversarial red-team sistemic
- Penetration testing: sistemic + bug bounty programs HackerOne
- A/B test infrastructure: Statsig OR LaunchDarkly Experimentation
- Test environments strategy: + AI eval datasets versioned + RAG content fixtures

**Quando aplica:**
- AI-native products (chatbots / copilots / agentic)
- LLM dominante COGS
- Production AI critical

**Tradeoffs:**
- AI quality assurance maxima.
- Investment AI eval infrastructure.
- Slower deployment cycle (eval gates).

---

### Arquetipo E — Multi-Surface Matrix Testing Web+Mobile+Extension+Desktop

**Combinacao:**
- Piramide de testes: per-surface pyramid + cross-surface contract testing
- Camadas obrigatorias: unit + integration + contract + per-surface e2e + visual + a11y
- Test pyramid model: Pyramid per-surface
- Test category coverage: completo per-surface
- Test framework: Jest+Vitest+Playwright (web) + Detox+XCUITest+Espresso (mobile) + Playwright with extension (browser ext) + Spectron+Playwright Desktop (desktop)
- E2E framework: Playwright web + Detox+Maestro mobile + Playwright extension + Spectron desktop
- Mobile testing framework: Detox + Maestro + Appium + XCUITest + Espresso
- Visual regression tool: Chromatic Storybook web + Percy cross-surface
- a11y testing tool: axe-core + playwright-axe + jest-axe + manual screen reader NVDA+JAWS+VoiceOver
- Performance testing tool: k6 + Lighthouse per-surface
- Contract testing tool: Pact CDC + OpenAPI cross-surface contracts
- Device farm provider: Firebase Test Lab + BrowserStack + Sauce Labs multi
- Coverage tool: Istanbul + JaCoCo + gocover per language
- Coverage threshold target: linha 75% per-surface
- TDD discipline: sistemic
- Per-surface test strategy: web Playwright+Cypress+axe-core+Percy + mobile native XCUITest+Espresso+Detox+Firebase Test Lab + mobile hybrid web tools+native bridges+CodePush testing + browser extension Playwright with extension loaded + desktop Spectron Electron+Playwright Desktop + WordPress plugin PHPUnit+Cypress / Webhook contract testing+replay testing
- Continuous testing in production: Synthetic monitoring per-surface
- Contract testing maturity: Schema registry centralized

**Quando aplica:**
- Multi-surface product (web + mobile + extension + desktop)
- Cross-surface UX consistency critical
- Multiple platforms support

**Tradeoffs:**
- Coverage cross-surface assegurada.
- Operational complexity multi-pipeline.
- Device farm cost significativo.

---

### Arquetipo F — Chaos Engineering Continuous Production

**Combinacao:**
- Piramide de testes: Pyramid + chaos engineering layer
- Camadas obrigatorias: unit + integration + contract + e2e + chaos
- Testes de caos: producao continuo + Game Day exercises
- Test pyramid model: Pyramid + Chaos engineering integrated
- Test category coverage: Unit + Integration + Contract + E2E + Chaos engineering + Performance + Soak + Spike
- Chaos engineering tool: Chaos Monkey Netflix + Gremlin commercial + AWS Fault Injection Simulator FIS + Litmus CNCF K8s + Toxiproxy network failure injection
- Performance testing tool: k6 + JMeter + Locust multi
- Test framework: Jest+pytest+JUnit
- E2E framework: Playwright
- Contract testing tool: Pact CDC + OpenAPI
- SAST tool: SonarQube + Semgrep
- Dependency audit tool: Snyk + Dependabot
- Coverage tool: Istanbul
- TDD discipline: sistemic
- Continuous testing in production: production canary + Game Day chaos exercises sistemic + Synthetic monitoring
- Test reporting platform: Datadog Test Visibility + chaos run reports
- Flaky test management tool: Datadog Test Visibility + quarantine

**Quando aplica:**
- Mission-critical SaaS ($100M+ ARR)
- Multi-region active-active
- Strong SRE culture
- Resilience-first

**Tradeoffs:**
- Resilience maxima.
- Operational maturity required.
- Production risk durante chaos exercises (mitigated by Game Day discipline).

---

### Arquetipo G — Enterprise Regulated Mutation + Property + Security Heavy

**Combinacao:**
- Piramide de testes: Pyramid + Diamond integration-heavy
- Camadas obrigatorias: completo (unit+integration+contract+e2e+visual+a11y+performance+security+mutation+property+chaos)
- Posicao contract testing: Pact CDC + OpenAPI + Schema registry centralized
- Cobertura minima: mutation testing 70%+
- Postura SAST/DAST: SAST + DAST + SBOM + dependency audit + container scanning + IaC scanning + license scanning + pentest annual + bug bounty
- Testes de IA: continuos producao + Adversarial red-team (se AI)
- Fixtures: dataset referencia versionado + governance
- Testes de caos: staging periodico + Game Day exercises annual
- Test pyramid model: Pyramid backend + Diamond integration-heavy + Trophy frontend
- Test category coverage: completo TODOS categories
- Test framework: JUnit5+Mockito (Java) + pytest+Hypothesis (Python) + Jest+Vitest (JS) + Spock Groovy (BDD)
- E2E framework: Playwright + Selenium fallback
- Visual regression tool: Applitools Eyes visual AI + Percy
- a11y testing tool: axe-core + manual screen readers NVDA+JAWS+VoiceOver
- Performance testing tool: JMeter Apache + k6 modern + Gatling Scala
- Contract testing tool: Pact CDC + Spring Cloud Contract + OpenAPI + AsyncAPI + JSON Schema
- Chaos engineering tool: Gremlin commercial + AWS FIS + Litmus CNCF
- Mutation testing tool: Stryker Mutator + PIT pitest + mutmut
- Property-based testing tool: Hypothesis + fast-check + proptest
- SAST tool: SonarQube + Semgrep + CodeQL + Checkmarx + Veracode + Brakeman+Bandit per-stack
- DAST tool: OWASP ZAP + Burp Suite Professional + Acunetix
- Dependency audit tool: Snyk + Dependabot + OWASP Dependency-Check
- AI evals tool: LangSmith + Langfuse + Inspect AI + Ragas + DeepEval (se AI)
- Device farm provider: BrowserStack + Sauce Labs + Perfecto enterprise
- Coverage tool: Istanbul + JaCoCo + coverage.py + SimpleCov per language
- Coverage threshold target: mutation score 70%+ strongest signal
- BDD framework: Cucumber + SpecFlow .NET + Behave Python + JBehave Java
- TDD discipline: sistemic + Outside-In ATDD+BDD+Unit
- Flaky test management tool: Datadog Test Visibility + Launchable + quarantine + root-cause governance
- Test parallelization strategy: completo (Jest+pytest-xdist+Playwright+Cypress+CircleCI+Buildkite+Bazel)
- Test impact analysis: Launchable ML
- Test data management: Synthetic data Tonic.ai + Data masking dbt-data-quality+Snowflake+Acra + Data sanitization sistemic + Database snapshots
- Test environments strategy: Ephemeral per-PR + Testcontainers + LocalStack + Mockoon + WireMock + Prism completo
- Snapshot testing usage: limited + governance review
- Mocking philosophy: London school interaction tests + Detroit state tests context-dependent + Test doubles taxonomy Meszaros completo
- Test reporting platform: Allure Framework + ReportPortal + Datadog Test Visibility
- A/B test infrastructure: LaunchDarkly Experimentation + Optimizely + Statsig
- AI testing maturity: Production evals + Adversarial red-team continuous (se AI)
- Contract testing maturity: Schema registry centralized + Pact CDC
- Per-surface test strategy: completo cross lens-31
- Outside-In TDD adoption: sistemic
- ATDD adoption: sistemic
- Continuous testing in production: Synthetic monitoring + Production Game Day chaos + Production canary evals sistemic
- Test smells review: sistemic Meszaros 2007 + governance
- Eval gates in CI: regression + toxicity + cost + latency completo
- Penetration testing: sistemic + bug bounty HackerOne+Bugcrowd

**Quando aplica:**
- Enterprise regulated (financial / healthcare / gov)
- Compliance heavy (SOX / HIPAA / PCI-DSS / FedRAMP)
- High-stakes software (medical / financial / safety-critical)

**Tradeoffs:**
- Quality + security maxima.
- Investment massive em test infrastructure.
- Velocity Medium tradeoff.

---

## Anti-padroes cruzados

### Pyramid mismatch

- **Inverted Pyramid (E2E heavy).** Slow + flaky + expensive.
- **Only unit tests.** No integration confidence.
- **E2E em business logic.** Unit tests should cover.

### Coverage mismatch

- **100% coverage mandatory.** Test quality nao = coverage.
- **Coverage 0% accepted em production critical.** No quality signal.
- **Coverage gaming via meaningless tests.** Metric distortion.

### Mocking mismatch

- **Mocking everything.** Brittle tests.
- **Mocking own code.** Tests verify implementation, not behavior.
- **Heavy mocks em integration tests.** Defeats purpose.

### Contract testing mismatch

- **Microservices sem contract testing.** Breakage cascade.
- **API publica sem OpenAPI spec.** Client integration pain.
- **Pact CDC sem Schema registry em scale.** Manual contract sync.

### E2E mismatch

- **E2E heavy sem contract testing.** Slow + redundant.
- **E2E como unica camada.** Inverted pyramid trap.
- **E2E sem flaky management.** CI noise.

### Flaky tests mismatch

- **Mass retry sem investigation.** Flake accumulation.
- **Disable failing tests.** Test debt.
- **Flaky rate > 1% sustained.** Quality erosion.

### AI evals mismatch

- **AI production sem evals.** Quality drift.
- **Apenas offline evals.** Production blind spot.
- **Sem adversarial red-team em high-stakes.** Safety risk.

### Chaos mismatch

- **Production chaos sem staging baseline.** Unprepared.
- **Chaos sem game day exercises.** Unprepared.
- **Chaos sem rollback plan.** Cascading failure.

### Security testing mismatch

- **Apenas dependency audit.** SAST missed.
- **Sem DAST em internet-facing.** Runtime vulnerabilities.
- **Sem pentest em production user-facing.** Adversarial unprepared.

### a11y mismatch

- **Consumer-facing sem a11y testing.** WCAG fail + ADA risk.
- **Manual a11y apenas.** Coverage limited.
- **Sem screen reader testing.** Real user blind spot.

### Visual mismatch

- **UI-heavy sem visual regression.** Visual bugs prod.
- **Pixel-perfect threshold zero.** Excessive false positives.

### Snapshot testing mismatch

- **Snapshots everywhere.** Maintenance burden.
- **Auto-update snapshots.** Verification lost.

### TDD mismatch

- **TDD theatre.** Tests written after code.
- **No refactor step.** Test-after never refactors.

---

## Heuristicas de calibracao

### Pyramid

- **Pyramid Cohn baseline backend.**
- **Trophy Dodds frontend moderno.**

### Coverage

- **70-80% line baseline.**
- **Mutation 60%+ strongest signal.**

### Contract

- **Microservices > 5 = Pact CDC mandatory.**

### AI

- **AI production = CI evals mandatory.**

### Security

- **SAST + Dependency audit baseline.**

### Flaky

- **Quarantine > 1% rate.**

### Parallelization

- **Mandatory em suites > 100 tests.**

### Per-surface

- **Matrix per-surface em multi-surface product.**

---

## Regras de combinacao invalida (R1-R25)

### R1 — Continuous Deployment sem testes confiaveis
- **Padrao:** `cd_active == true AND test_coverage_critical < 70%`
- **Acao:** PAUSAR. Outages.

### R2 — Coverage 100% mandatory
- **Padrao:** `coverage_target == 100`
- **Acao:** AVISAR. Test quality nao = coverage. Meaningless tests.

### R3 — Inverted Pyramid (E2E heavy)
- **Padrao:** `test_pyramid == "Inverted" OR e2e_share > 50%`
- **Acao:** AVISAR. Slow + flaky + expensive.

### R4 — Microservices sem contract testing
- **Padrao:** `microservices_count > 5 AND contract_testing == "nao"`
- **Acao:** PAUSAR. Breakage cascade.

### R5 — API publica sem OpenAPI spec
- **Padrao:** `public_api == true AND openapi_spec == "nao"`
- **Acao:** PAUSAR. Client integration pain.

### R6 — Mocking own code
- **Padrao:** `mocks_internal_code == true AND mock_scope == "tested_class"`
- **Acao:** AVISAR. Tests verify implementation, not behavior.

### R7 — E2E heavy sem contract testing
- **Padrao:** `e2e_share > 30% AND contract_testing == "nao"`
- **Acao:** AVISAR. Slow + redundant.

### R8 — Mass retry sem investigation
- **Padrao:** `retry_strategy == "mass_retry" AND flaky_root_cause == "nao"`
- **Acao:** PAUSAR. Flake accumulation.

### R9 — AI production sem evals
- **Padrao:** `ai_production == true AND ai_evals == "nao"`
- **Acao:** PAUSAR. Quality drift.

### R10 — Sem adversarial red-team em high-stakes AI
- **Padrao:** `ai_high_stakes == true AND red_teaming == "nao"`
- **Acao:** AVISAR. Safety risk.

### R11 — Production chaos sem staging baseline
- **Padrao:** `production_chaos == true AND staging_chaos == "nao"`
- **Acao:** PAUSAR. Unprepared.

### R12 — Apenas dependency audit em security
- **Padrao:** `security_testing == "dependency_only" AND production_user_facing == true`
- **Acao:** AVISAR. SAST missed.

### R13 — Sem DAST em internet-facing production
- **Padrao:** `internet_facing == true AND dast == "nao"`
- **Acao:** AVISAR. Runtime vulnerabilities.

### R14 — Sem pentest em production user-facing
- **Padrao:** `production_user_facing == true AND penetration_testing == "nao"`
- **Acao:** AVISAR. Adversarial unprepared.

### R15 — Consumer-facing sem a11y testing
- **Padrao:** `consumer_facing == true AND a11y_testing == "nao"`
- **Acao:** AVISAR. WCAG fail + ADA risk.

### R16 — UI-heavy sem visual regression
- **Padrao:** `ui_heavy == true AND visual_regression == "nao"`
- **Acao:** AVISAR. Visual bugs prod.

### R17 — Snapshots auto-update
- **Padrao:** `snapshot_testing == true AND auto_update == true`
- **Acao:** PAUSAR. Verification lost.

### R18 — Mobile native sem device farm
- **Padrao:** `mobile_native_production == true AND device_farm == "nao"`
- **Acao:** AVISAR. Device fragmentation risk.

### R19 — Suite > 100 tests sem paralelizacao
- **Padrao:** `test_count > 100 AND parallelization == "nao"`
- **Acao:** AVISAR. Slow feedback.

### R20 — Flaky rate > 1% sustained
- **Padrao:** `flaky_rate_avg > 1% AND duration > 30_days`
- **Acao:** AVISAR. Quality erosion.

### R21 — TDD theatre tests-after
- **Padrao:** `tdd_claimed == true AND tests_after_code == true`
- **Acao:** AVISAR. No design feedback.

### R22 — Test data com PII real
- **Padrao:** `test_data == "production_copy" AND pii_masking == "nao"`
- **Acao:** PAUSAR. Privacy violation cross lens-28.

### R23 — Sem flaky test management em CI
- **Padrao:** `ci_active == true AND flaky_management_tool == "nao"`
- **Acao:** AVISAR. CI noise erosion.

### R24 — High-trust code sem mutation testing
- **Padrao:** `high_trust == true (financial+healthcare+safety) AND mutation_testing == "nao"`
- **Acao:** AVISAR. Coverage signal weak.

### R25 — Coverage gaming meaningless tests
- **Padrao:** `coverage_target_met == true AND test_quality_score < 50%`
- **Acao:** AVISAR. Metric distortion.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-08-tests/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 8)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-08/`
- **Agente da lente:** `agents/modeling/wave-8/lens-08-tests.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross ~25kB). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=Solo Dev Minimal Testing Vibe, B=Startup TDD Trunk-Based + Jest/Vitest, C=Mature SaaS Test Pyramid + Contract Testing + Visual + a11y, D=AI-Native Production Evals + Eval Gates CI, E=Multi-Surface Matrix Testing Web+Mobile+Extension+Desktop, F=Chaos Engineering Continuous Production, G=Enterprise Regulated Mutation + Property + Security Heavy). 12 categorias anti-padroes cruzados. 8 categorias heuristicas. 25 regras invalidas R1-R25. |
