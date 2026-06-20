---
type: lens_portal_taxonomy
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

# Portal Taxonomy — Lente 8: Modelagem de Testes e Validacao

**Companheiro:** `_core/MODELING_PORTAL/core/lens-08-tests/axis-cross.md`.

## Filosofia

**Test-Driven Development (TDD) como Disciplina Estrutural (Kent Beck).** TDD nao e sobre "escrever testes primeiro" — e sobre **design emergente guiado por feedback**. Ciclo red-green-refactor cria modulos coesos, baixo acoplamento, codigo testavel. Mocks sao **especificacao antecipada do contrato** — quando funcionalidade ainda nao existe, mock modela o que sera validado. Especialmente relevante quando codigo e produzido com assistencia de IA.

**Test Pyramid (Mike Cohn 2009) como Modelo Default.** Muitos unit tests + alguns integration + poucos E2E. Variacoes contextuais: Diamond (Spotify) heavy integration, Honeycomb (Spotify alt) integration-dominant, Trophy (Kent C. Dodds) modern frontend static+unit+integration+E2E. Inverted (E2E heavy) e anti-padrao na maioria dos contextos.

**Gates de Qualidade no CI como Bloqueio Sistemico.** Linter + Formatter + Testes automatizados + SAST + Dependency audit + Coverage minima + AI eval regression + Cost regression. Bloqueia merge em main ate suite inteira passar. master sempre publicavel — small releases.

**Divida Tecnica como Passivo Governado.** Nao residuo aceitavel. A cada conjunto de stories, revisao critica + identificacao de duplicacoes + refatoracao imediata. Extracao de services, reorganizacao de dominios. _Boy Scout Rule_ (Robert Martin): leave the code cleaner than you found it.

**IA Pair Programmer Workflow.** Explorar → Avaliar → Decidir → Reconstruir corretamente → Iterar com testes. Artefatos exploratorios (scripts, benchmarks, A/B comparisons) sao descartaveis. So apos decisao reconstroi em projeto de producao ja estruturado com testes desde o inicio.

**Definition of Done (DoD) Objetiva.** Codigo passa em testes automatizados. Cobertura minima cumprida. SAST sem high severity. Dependency audit sem critical. Documentacao atualizada. PR review aprovada. Feature flag definida se aplicavel.

## Termos canonicos

### Test Pyramid Models

- **Test Pyramid (Mike Cohn 2009 _Succeeding with Agile_).** Many unit + some integration + few E2E. Industry default.
- **Test Diamond (Spotify Engineering).** Heavy integration + balanced unit + E2E.
- **Test Honeycomb (Spotify alt).** Integration-dominant.
- **Test Trophy (Kent C. Dodds 2018).** Static (TS+ESLint) base + Unit + Integration + E2E. Modern frontend.
- **Inverted Pyramid.** Many E2E + few unit. Anti-pattern usually (slow + flaky + expensive).

### Test Categories

- **Unit tests.** Single function/class isolated.
- **Integration tests.** Multiple units together (DB + service + adapter).
- **Contract tests.** Provider+Consumer contract verification.
- **E2E (End-to-End) tests.** User journey full stack.
- **Visual regression tests.** Pixel/perceptual diff.
- **Accessibility (a11y) tests.** WCAG compliance automated.
- **Performance tests.** Latency + throughput.
- **Load tests.** Sustained traffic at target load.
- **Stress tests.** Beyond capacity (find breaking point).
- **Soak tests.** Long-duration (memory leaks).
- **Spike tests.** Sudden burst.
- **Security tests.** SAST + DAST + penetration.
- **Chaos engineering tests.** Failure injection (Netflix Chaos Monkey).
- **Mutation tests.** Code mutation + test suite verification.
- **Property-based tests.** Generative input + invariants (QuickCheck/Hypothesis/fast-check).
- **Snapshot tests.** Output diff vs stored snapshot (Jest).
- **Fuzz tests.** Random input attack (libFuzzer + AFL).
- **AI evals.** Quality + cost + latency + safety (cross lens-21).

### Test Frameworks per Language

**JavaScript/TypeScript:**

- **Jest Facebook.** De facto standard React/Node.
- **Vitest.** Vite-native, Jest-compatible.
- **Mocha.** Original Node.js.
- **Jasmine.** Behavior-driven.
- **AVA.** Concurrent + minimal.
- **Tape.** Minimal.
- **Playwright Test.** E2E + unit support.
- **Cypress.io.** E2E framework with great DX.
- **Testing Library.** Best-practice DOM testing (React+Vue+Angular+Svelte+Solid).
- **Storybook Interactions Test.** Component-level testing.

**Python:**

- **pytest.** De facto modern Python.
- **unittest.** Standard library xUnit.
- **nose2.** unittest successor.
- **Hypothesis.** Property-based testing.

**Java/JVM:**

- **JUnit 5 (Jupiter).** De facto Java.
- **TestNG.** Alternative.
- **Spock Groovy.** BDD-style.
- **AssertJ.** Fluent assertions.
- **Mockito.** Mocking framework.

**Ruby:**

- **RSpec.** BDD-style de facto Ruby.
- **Minitest.** Rails standard library.
- **Cucumber.** BDD Gherkin.
- **FactoryBot Thoughtbot.** Fixtures factory.

**Go:**

- **testing (stdlib).** Standard.
- **testify.** Assertions + mocks.
- **Ginkgo.** BDD-style.
- **Gomega.** Matcher library.
- **gocheck.** Alternative.

**Rust:**

- **cargo test (built-in).** Standard.
- **proptest.** Property-based.
- **quickcheck.** Property-based Haskell-style.

**C#/.NET:**

- **xUnit.NET.** Modern de facto.
- **NUnit.** Classic.
- **MSTest.** Microsoft.
- **FluentAssertions.** Fluent.
- **Moq.** Mocking.

**PHP:**

- **PHPUnit.** De facto.
- **Pest.** Modern Laravel-style.
- **Codeception.** Multi-level.
- **Behat.** BDD Gherkin.

**Swift:**

- **XCTest.** Apple standard.
- **Quick + Nimble.** RSpec-style.
- **Swift Testing.** Apple new 2024.

**Kotlin:**

- **JUnit5 + Kotest.** De facto.
- **MockK.** Kotlin-native mocking.

### E2E Frameworks

- **Playwright Microsoft.** Cross-browser + mobile emulation + tracing + visual.
- **Cypress.io.** JavaScript-first E2E + great DX.
- **Selenium.** Original (declining mindshare).
- **WebdriverIO.** Selenium-based but improved.
- **Puppeteer Google.** Chrome-only.
- **TestCafe DevExpress.** Cross-browser.
- **Nightwatch.js.** Selenium-based.

### Mobile Testing

- **Detox Wix.** React Native E2E.
- **Maestro mobile.dev.** Cross-platform mobile UI.
- **Appium.** Cross-platform mobile (Selenium-based).
- **XCUITest.** iOS native.
- **Espresso.** Android native.
- **UI Automator.** Android system-level.
- **EarlGrey Google.** iOS native.

### Visual Regression

- **Percy BrowserStack.** Visual review platform.
- **Chromatic Storybook.** UI review + visual regression integrated Storybook.
- **Applitools Eyes.** Visual AI testing.
- **BackstopJS.** Open source CSS regression.
- **Playwright Visual Comparisons.** Built-in.
- **Cypress Visual Regression.** Plugin.
- **reg-suit.** OS visual regression.

### Accessibility (a11y) Testing

- **axe-core Deque Systems.** Industry standard library.
- **Pa11y.** OS CLI.
- **WAVE WebAIM.** Browser extension + API.
- **Lighthouse Google.** Built-in a11y audit.
- **jest-axe.** axe for Jest.
- **playwright-axe.** axe for Playwright.
- **cypress-axe.** axe for Cypress.
- **NVDA.** Screen reader.
- **JAWS.** Screen reader (Windows).
- **VoiceOver.** Apple screen reader.

### Performance / Load Testing

- **k6 Grafana.** Modern load testing (Go-based, JS scripting).
- **JMeter Apache.** Original Java-based.
- **Locust.** Python distributed.
- **Gatling.** Scala-based high-performance.
- **Artillery.** Node.js-based.
- **Vegeta.** Go-based HTTP load testing.
- **wrk2.** HTTP benchmarking tool.

### Contract Testing

- **Pact Pact Foundation.** Consumer-driven contract testing CDC.
- **Spring Cloud Contract.** JVM-native.
- **Hoverfly.** Service virtualization.
- **OpenAPI schema validation.** Spec-first contracts (cross lens-12).
- **AsyncAPI testing.** Event contracts (cross lens-12).
- **gRPC Buf breaking-change detection.** Protobuf schema evolution.
- **JSON Schema validation.** Generic contract.

### Chaos Engineering

- **Chaos Monkey Netflix.** Original — random instance termination.
- **Chaos Toolkit.** Open source.
- **Litmus CNCF.** Kubernetes chaos.
- **Gremlin.** Commercial chaos platform.
- **AWS Fault Injection Simulator FIS.** Native AWS.
- **Steadybit.** Modern chaos engineering.
- **Toxiproxy Shopify.** Network proxy + failure injection.

### Mutation Testing

- **Stryker Mutator.** JS/TS + .NET + Scala.
- **PIT pitest.** Java mutation testing.
- **mutmut.** Python.
- **mutant.** Ruby.

### Property-Based Testing

- **QuickCheck Haskell.** Original.
- **Hypothesis Python.** Most popular.
- **fast-check JS/TS.** Modern.
- **proptest Rust.** Rust.
- **ScalaCheck Scala.** Scala.

### Security Testing (Cross Lens-25)

- **SAST:** SonarQube, Semgrep, CodeQL, Snyk Code, Checkmarx, Veracode, Brakeman (Ruby), Bandit (Python), gosec (Go), Roslyn analyzers (.NET).
- **DAST:** OWASP ZAP, Burp Suite Professional, Acunetix, Netsparker.
- **Dependency audit:** Dependabot, Renovate Mend, Snyk, npm audit, pip-audit, bundle audit, cargo audit, OWASP Dependency-Check.
- **Container scanning:** Trivy, Grype, Snyk Container, Anchore.
- **IaC scanning:** Checkov Bridgecrew, tfsec, KICS, Snyk IaC, Terrascan.
- **License scanning:** FOSSA, Snyk License, WhiteSource Mend.
- **Secret scanning:** Gitleaks, TruffleHog, GitGuardian.
- **Penetration testing:** Manual professional pentest + bug bounty programs.

### AI Evals (Cross Lens-21)

- **LangSmith.** LangChain tracing + evals integrated.
- **Langfuse.** OS LLM observability + evals.
- **Ragas.** RAG evaluation framework.
- **DeepEval.** Pytest-style LLM evals.
- **Promptfoo.** Prompt eval + red-teaming.
- **OpenAI Evals.** OpenAI native.
- **Inspect AI.** Anthropic + UK AISI safety.
- **Confident AI.** Production evals.
- **TruLens.** LLM eval framework.
- **Galileo.** LLM evaluation.

### Device Farms

- **BrowserStack.** Real device cloud + Mac/Windows VMs.
- **Sauce Labs.** Browser + mobile cloud.
- **AWS Device Farm.** AWS-managed real devices.
- **Firebase Test Lab.** Google-managed Android+iOS.
- **LambdaTest.** Cross-browser + mobile.
- **Perfecto Perforce.** Enterprise.
- **Kobiton.** Real device cloud.

### Coverage Tools

- **Istanbul/nyc.** JS/TS.
- **coverage.py.** Python.
- **JaCoCo.** Java.
- **SimpleCov.** Ruby.
- **gocover.** Go.
- **tarpaulin.** Rust.

### Coverage Thresholds

- **Sem minimo.** No gate.
- **Linha 70-80%.** Baseline.
- **Branch 60-70%.** Tighter.
- **Mutation score 60%+.** Strongest signal.

### BDD Behavior-Driven Development

- **Dan North 2003.** Introduced BDD.
- **Gojko Adzic 2011.** _Specification by Example_.
- **Cucumber.** Gherkin syntax (Given/When/Then).
- **SpecFlow .NET.**
- **Behat PHP.**
- **Behave Python.**
- **JBehave Java.**
- **Concordion.** Java.

### TDD / ATDD / Outside-In

- **TDD Kent Beck 2002.** _Test-Driven Development By Example_ Addison-Wesley.
- **Acceptance Test Driven Development ATDD.** Acceptance tests guide development.
- **Outside-In TDD.** Steve Freeman + Nat Pryce _Growing Object-Oriented Software, Guided by Tests_ 2009. ATDD → BDD → Unit TDD.

### Test Doubles Taxonomy (Meszaros 2007)

- **Dummy.** Object passed but never used.
- **Stub.** Returns canned responses.
- **Spy.** Records calls.
- **Mock.** Verifies interactions.
- **Fake.** Working implementation (in-memory DB).

### Mocking Philosophy

- **London school.** Interaction tests + heavy mocks (outside-in).
- **Detroit/Chicago school.** State tests + minimal mocks (classical).

### Test Smells (Meszaros 2007 _xUnit Test Patterns_)

- **Obscure test.** Hard to understand.
- **Conditional test logic.** if/else in tests.
- **Test code duplication.** DRY violations.
- **Test logic in production.** if (test) checks.
- **Erratic test.** Flaky.
- **Slow test.** Slow feedback.
- **Mystery guest.** External hidden dependencies.

### Flaky Test Management

- **Detection:** Buildkite Test Analytics, CircleCI Test Insights, Datadog Test Visibility, Launchable.
- **Mitigation:** Retry once + quarantine + root-cause fix mandatory.
- **Anti-pattern:** Mass retry without investigation.

### Test Parallelization

- **Jest --maxWorkers.** Built-in parallelization.
- **pytest-xdist.** pytest parallel.
- **Playwright workers.** Built-in.
- **Cypress Parallelization.** Cypress Cloud.
- **CircleCI test splitting.** Auto-split.
- **Buildkite parallelism.** Built-in.

### Test Impact Analysis

- **Microsoft Test Impact Analysis.** Microsoft research.
- **Launchable.** ML-based test selection.
- **Bazel test selection.** Hermetic build-aware.

### Test Data Management

- **Synthetic data generation:** Faker (multi-lang), Snaplet, Tonic.ai, Mockaroo, mimesis Python.
- **Data masking (cross lens-28):** dbt-data-quality, Snowflake masking policies, Acra Cossack Labs.
- **Data sanitization.** Remove PII from prod copies.
- **Database snapshots.** Aurora snapshots, RDS snapshots, pg_dump.
- **Fixture factories:** FactoryBot Ruby, Factory Boy Python, factory.ts JS.

### Test Environments

- **Ephemeral environments (cross lens-23, lens-25):** Vercel Preview, Netlify Deploy Preview, per-PR K8s namespaces.
- **Testcontainers.** Docker-based test infra (PostgreSQL+Kafka+Redis containers).
- **LocalStack.** AWS local emulation.
- **Mockoon.** OpenAPI mock server.
- **WireMock.** HTTP mock server.

### Snapshot Testing Best Practices

- **Limit usage.** Prefer assertions.
- **Review snapshots in PR.** Don't auto-update.
- **Inline snapshots.** Easier review (`toMatchInlineSnapshot()`).

### Test Reporting Platforms

- **Allure Framework.** Multi-language test reports.
- **ReportPortal.** Real-time reporting.
- **Datadog Test Visibility.** Test analytics + flaky detection.
- **Buildkite Test Analytics.** Native Buildkite.
- **CircleCI Test Insights.** Native.

### A/B Test Infrastructure (Cross Lens-26)

- **Statistical significance frameworks:** Frequentist (p-values + power), Bayesian (posterior probability).
- **Experiment platforms:** GrowthBook OS, Statsig, Optimizely, LaunchDarkly Experimentation, Split.io.

### AI Testing Maturity (Cross Lens-21)

- **Manual evals.** Ad-hoc human review.
- **Eval framework.** Structured eval datasets + metrics.
- **CI evals.** Automatic eval gates in CI.
- **Production evals.** Continuous monitoring of LLM outputs in production.
- **Adversarial red-team.** Continuous adversarial testing (PyRIT + Garak).

### Contract Testing Maturity (Cross Lens-12)

- **Manual mocks.** Hand-crafted.
- **OpenAPI mocks.** Generated from spec (Mockoon + Prism).
- **Pact CDC.** Consumer-driven.
- **Schema registry.** Centralized contract management.

### Per-Surface Test Strategy (Cross Lens-31)

- **Web:** Playwright OR Cypress + Testing Library + axe-core + Percy.
- **Mobile native:** XCUITest + Espresso + Detox/Maestro for E2E + Firebase Test Lab device farm.
- **Mobile hybrid:** Same web tools + native bridges + CodePush testing.
- **Browser extension:** Playwright with extension loaded + Chrome Web Store testing.
- **Desktop:** Spectron (Electron) + Playwright Desktop + Squirrel update testing.
- **WordPress plugin:** PHPUnit + Cypress + WordPress.org compatibility matrix.
- **Webhooks:** Contract testing + replay testing + signature verification.

## Heuristicas de modelagem

### Quando Test Pyramid vs Trophy vs Diamond

- **Pyramid** padrao em backend.
- **Trophy** frontend moderno (TS + ESLint + RTL).
- **Diamond** se integration-heavy + microservices contract testing.
- **Inverted** NUNCA proposital — sintoma de problema arquitetural.

### Quando contract testing

- **Microservices > 5.** CDC Pact mandatory.
- **API publica.** OpenAPI spec-first.
- **Event-driven.** AsyncAPI contracts.

### Quando E2E heavy

- **E2E focado em critical user journeys.** Nao tudo.
- **E2E E2E < 10% suite total.** Senao slow + flaky.

### Quando AI evals

- **AI em production user-facing.** CI evals mandatory.
- **AI em decisao critica.** Production evals + red-team.

### Quando chaos engineering

- **Multi-region active-active.** Staging chaos baseline.
- **Mission-critical SaaS.** Production chaos (Game Day exercises).

### Quando mutation testing

- **High-trust code (financial/healthcare).** Mutation score 70%+.
- **Open source library.** Mutation score 60%+.

### Quando property-based testing

- **Pure functions + invariants claros.**
- **Numerical/data structure code.**

### Coverage thresholds

- **70-80% line baseline.**
- **60-70% branch tighter.**
- **Mutation 60%+ strongest signal.**

### Flaky tests

- **Quarantine > 1% flaky rate.**
- **Root-cause mandatory.**

### Test parallelization

- **Mandatory em suites > 100 tests.**
- **Sharding em E2E heavy.**

## Referencias bibliograficas

### TDD / BDD

- **Beck, Kent. _Test-Driven Development By Example_.** Addison-Wesley 2002. Foundational.
- **Freeman, Steve + Pryce, Nat. _Growing Object-Oriented Software, Guided by Tests_.** Addison-Wesley 2009. Outside-In TDD.
- **North, Dan.** "Introducing BDD" 2006.
- **Adzic, Gojko. _Specification by Example_.** Manning 2011.

### Test Pyramid

- **Cohn, Mike. _Succeeding with Agile_.** Addison-Wesley 2009. Test Pyramid introduced.

### Test Patterns

- **Meszaros, Gerard. _xUnit Test Patterns_.** Addison-Wesley 2007. Test doubles taxonomy + smells.

### Modern Testing

- **Dodds, Kent C.** "The Testing Trophy" 2018 blog.
- **Crispin, Lisa + Gregory, Janet. _Agile Testing_.** Addison-Wesley 2008.

### Chaos Engineering

- **Rosenthal, Casey et al. _Chaos Engineering_.** O'Reilly 2020. Netflix team.

### Property-Based Testing

- **Hughes, John. "QuickCheck: A Lightweight Tool for Random Testing".** 2000.

## Ferramentas e plataformas

### JS/TS Testing
- **Jest / Vitest.** Unit + integration.
- **Playwright.** E2E.
- **Testing Library.** Best practices DOM.

### Python Testing
- **pytest.** De facto.
- **Hypothesis.** Property-based.

### Mobile Testing
- **Detox / Maestro.** RN + cross-platform.
- **Firebase Test Lab.** Device farm.

### Visual / a11y
- **Chromatic.** Storybook visual.
- **axe-core.** a11y industry standard.

### Performance
- **k6.** Modern load testing.
- **JMeter.** Java classic.

### Contract
- **Pact.** CDC.
- **OpenAPI mocks.** Spec-first.

### Chaos
- **Chaos Monkey.** Netflix original.
- **Gremlin.** Commercial.

### Security
- **Semgrep.** SAST.
- **OWASP ZAP.** DAST.
- **Snyk.** Multi-purpose.

### AI Evals
- **LangSmith / Langfuse.** OS + commercial.
- **Ragas.** RAG specific.

## Anti-padroes

### Pyramid mismatch

- **Inverted Pyramid (E2E heavy).** Slow + flaky + expensive.
- **Only unit tests.** No integration confidence.

### Coverage mismatch

- **100% coverage mandatory.** Test quality nao = coverage.
- **Coverage 0% accepted.** No quality signal.

### Mocking mismatch

- **Mocking everything.** Brittle tests.
- **Mocking own code.** Tests verify implementation, not behavior.

### Contract testing mismatch

- **Microservices sem contract testing.** Breakage cascade.
- **API publica sem OpenAPI spec.** Client integration pain.

### E2E mismatch

- **E2E heavy sem contract testing.** Slow + redundant.
- **E2E em business logic.** Unit tests should cover.

### Flaky tests mismatch

- **Mass retry sem investigation.** Flake accumulation.
- **Disable failing tests.** Test debt.

### AI evals mismatch

- **AI production sem evals.** Quality drift.
- **Apenas offline evals.** Production blind spot.

### Chaos mismatch

- **Production chaos sem staging baseline.** Unprepared.
- **Chaos sem game day exercises.** Unprepared.

### Security testing mismatch

- **Apenas dependency audit.** SAST missed.
- **Sem DAST em internet-facing.** Runtime vulnerabilities.

### a11y mismatch

- **Consumer-facing sem a11y testing.** WCAG fail + ADA risk.
- **Manual a11y apenas.** Coverage limited.

### Visual mismatch

- **UI-heavy sem visual regression.** Visual bugs prod.
- **Pixel-perfect threshold zero.** Excessive false positives.

### Snapshot testing mismatch

- **Snapshots everywhere.** Maintenance burden.
- **Auto-update snapshots.** Verification lost.

## Conexoes com outras lentes

- **Lente 4 (Comportamento):** BDD scenarios + cenarios.
- **Lente 12 (Integracoes):** Contract testing.
- **Lente 16 (Riscos):** Security testing (SAST+DAST+pentest).
- **Lente 17 (Observabilidade):** Synthetic monitoring + production observability.
- **Lente 21 (Harness):** AI evals.
- **Lente 22 (Sistemas):** Integration test boundaries.
- **Lente 23 (Plataforma):** Test environments + Testcontainers.
- **Lente 25 (Release):** CI gates + supply chain security.
- **Lente 26 (Analytics):** A/B test infrastructure.
- **Lente 28 (Privacy):** Data masking em test data.
- **Lente 31 (Surfaces):** Per-surface test strategy + device farms.

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (~50kB). Test Pyramid Models (Pyramid Cohn 2009+Diamond Spotify+Honeycomb+Trophy Dodds+Inverted), Test Categories (Unit+Integration+Contract+E2E+Visual+a11y+Performance+Load+Stress+Soak+Spike+Security+Chaos+Mutation+Property+Snapshot+Fuzz+AI evals), Test Frameworks per Language (JS/TS Jest+Vitest+Playwright Test+Cypress+Testing Library+Storybook Interactions / Python pytest+Hypothesis / Java JUnit5+TestNG+Spock+Mockito / Ruby RSpec+Minitest+Cucumber+FactoryBot / Go testing+testify+Ginkgo / Rust cargo test+proptest / C# xUnit+NUnit+Moq / PHP PHPUnit+Pest / Swift XCTest+Quick+Swift Testing / Kotlin JUnit5+Kotest+MockK), E2E Frameworks, Mobile Testing (Detox+Maestro+Appium+XCUITest+Espresso), Visual Regression (Percy+Chromatic+Applitools+BackstopJS+Playwright Visual), a11y Testing (axe-core+Pa11y+WAVE+Lighthouse), Performance Testing (k6+JMeter+Locust+Gatling+Artillery), Contract Testing (Pact+Spring Cloud Contract+OpenAPI+AsyncAPI+gRPC Buf), Chaos Engineering (Chaos Monkey+Gremlin+Litmus+AWS FIS+Steadybit+Toxiproxy), Mutation Testing (Stryker+PIT+mutmut), Property-Based Testing (QuickCheck+Hypothesis+fast-check+proptest), Security Testing cross lens-25 (SAST+DAST+Dependency+Container+IaC+License+Secret+Pentest), AI Evals cross lens-21 (LangSmith+Langfuse+Ragas+DeepEval+Promptfoo+OpenAI Evals+Inspect AI), Device Farms, Coverage Tools, Coverage Thresholds, BDD, TDD/ATDD/Outside-In, Test Doubles Taxonomy Meszaros, Mocking Philosophy London vs Detroit, Test Smells, Flaky Test Management, Test Parallelization, Test Impact Analysis, Test Data Management, Test Environments (Testcontainers+LocalStack), Snapshot Testing Best Practices, Test Reporting, A/B Test Infrastructure cross lens-26, AI Testing Maturity, Contract Testing Maturity, Per-Surface Test Strategy cross lens-31. Bibliografia Beck/Freeman+Pryce/North/Adzic/Cohn/Meszaros/Dodds/Rosenthal/Hughes. |
