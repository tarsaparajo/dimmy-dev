---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 4
lens_slug: "behavior"
lens_name: "Modelagem de Comportamento"
wave: 2
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 04: Modelagem de Comportamento

**Tipo:** Documento canonico de lente — vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente.
**Consumidor primario:** agente `lens-04-behavior` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-04-behavior/axis-cross.md`.

---

## Filosofia

Esta lente modela **regras, acoes, estados e transicoes, maquinas de estado explicitas, permissoes, fluxos de decisao, cenarios cobrindo happy path + edge cases + failure paths, idempotencia, side effects esperados, comportamento em condicoes normais e degradadas**, expressos em linguagem proxima do negocio. E a lente que decide como o sistema **reage a inputs + eventos** em termos de comportamento observavel — distinto de lens-01 (conceitos do dominio), lens-11 (events operacionais), lens-13 (orchestration tecnica), lens-08 (test impl).

**Cenarios como contratos comportamentais entre dominios e times** em SaaS modulares — evitam que squads (billing, onboarding, permissions, UI, workers, agentes) desenvolvam **interpretacoes divergentes da mesma regra**.

**Documentacao viva do produto** = **memoria funcional** ao longo da evolucao. Responde:
- O que acontece HOJE num fluxo?
- Uma mudanca quebra comportamento esperado?
- Uma excecao e regra oficial ou improviso historico?
- Comportamento atual reflete intencao do negocio?

**Cobertura de cadeias orquestradas (agentes IA):** quando o agente pode agir sozinho / quando precisa pedir confirmacao / quando deve escalar para humano / quando deve interromper / quando deve reprocessar.

**Protecao contra regressao semantica:** o sistema que continua compilando e passando em testes unitarios mas **deixou de se comportar da forma certa para o negocio**. Behavior modeling previne essa classe de falha invisivel.

**Distincao fundamental:** lens-04 modela **comportamento como contrato observavel** via cenarios Given/When/Then e maquinas de estado explicitas. Behavior aqui informa lens-08 (testes), lens-13 (orchestration), lens-11 (events triggers).

**Posicao na Pipeline:**
- **Onda:** 2 (Nucleo semantico do produto)
- **Predecessoras:** Lente 1 (Domain — domain events + policies + invariants), Lente 16 (Risks — constraints comportamentais)
- **Sucessoras:** Lente 8 (Tests — cenarios viram testes), Lente 13 (Orchestration), Lente 11 (Events)
- **Fase 2 pos-Stack Gate:** Sim (alguns refinamentos pos-stack — idempotency strategies dependem de stack)

---

## Metodos e frameworks aplicaveis

### BDD (Behavior-Driven Development)

- **BDD (Dan North, 2003 + 2006 "Introducing BDD").** Behavior como specification executavel. Given/When/Then format canonico.
- **Gherkin Syntax (Cucumber).** DSL canonica do BDD: Feature / Background / Scenario / Given / When / Then / And / But.
- **Specification by Example (Gojko Adzic, 2011 — "Bridging the Communication Gap").** Examples sao specs executaveis. Cross-reference lens-02.
- **Bridging the Communication Gap (Gojko Adzic).** Tres amigos workshop pattern.
- **Example Mapping (Matt Wynne).** Discovery de cenarios — rules + examples + questions com cards coloridos.
- **Three Amigos Workshop (George Dinwiddie).** PO + Dev + QA modelando cenarios juntos. Hot/Warm/Cold patterns (hot=critical features, warm=mainstream, cold=routine).
- **Living Documentation (Cyrille Martraire, 2018).** Specs executaveis = documentacao viva.
- **Acceptance Test-Driven Development (ATDD — Lasse Koskela).** TDD em nivel de feature.
- **Behavior Specification by Example.** Variante de specification by example focada em behavior.

### BDD frameworks per language

- **Cucumber (Ruby, Java, JS).** Original.
- **SpecFlow (.NET).** Cucumber for .NET.
- **Behave (Python).** Pythonic BDD.
- **RSpec (Ruby).** BDD-style testing alem de Cucumber.
- **Mocha + Chai (JS).** BDD-style assertions.
- **JBehave (Java).** Original Java BDD framework por Dan North.
- **Karate Framework.** API testing + BDD syntax.
- **REST Assured + BDD (Java).** API BDD pattern.
- **Concordion (Java).** HTML-based specification-by-example.
- **FitNesse.** Wiki-based acceptance testing.
- **Geb + Spock (Groovy).** Web BDD.
- **Cucumber-rust.** Rust BDD.
- **godog (Go).** Cucumber for Go.

### BDD mobile + cross-platform

- **Appium + Cucumber.** Cross-platform mobile BDD.
- **WebdriverIO + Cucumber.** Web + mobile cross-platform.
- **Detox + Cucumber.** React Native BDD.

### Specification workshops detalhados

- **Specification Workshops (Adzic).** Three Amigos formal workshop pattern.
- **Example Mapping cadence:** Pre-iteration (story refinement) + Spike (research) + Just-in-time (during iteration).
- **Hot/Warm/Cold criticality classification.**
- **Living Documentation continuous publication.** Cucumber-jvm reports, Allure, Spectacle.

### State machines

- **Finite State Machine (FSM) — Mealy / Moore.** Estados + transicoes + actions.
- **Hierarchical State Machine (HSM) — Harel Statecharts (1987).** Estados aninhados + history states + concurrent regions.
- **Statecharts (David Harel).** Specifica formalmente HSM. State Pattern + composition.
- **UML 2.5 State Diagram (extended).** Notacao standard com pseudostates: Initial / Final / Choice / Junction / Fork / Join / Entry Point / Exit Point / Deep History (H*) / Shallow History (H) / Terminate.
- **XState (David Khourshid, v5).** Implementacao JS/TS de statecharts. Mais expressivo que FSM puro. Features: sub-machines, parent-child communication, actor model integration, persistence.
- **Robot3.** State machine library JS minimalista com actor pattern.
- **Stately.ai.** Visual editor de statecharts. Live collaboration.
- **Workflow Engines.** Temporal, Camunda, Zeebe — state machines em runtime distribuido (cross-reference lens-13).
- **Petri Nets aplicado a behavior.** Concurrent state machines com tokens + transitions.
- **Process Calculi.** CCS (Milner), π-calculus (Milner), CSP (Hoare). Foundational formalisms para concurrent behavior.
- **Behavior Trees (Game AI Patterns).** Hierarchical decision trees + tick-based execution. Aplicavel a agent orchestration.
- **Decision Trees + State Tables.** Tabular formalisms para state machines simples.
- **NFA (Non-deterministic Finite Automaton) vs DFA (Deterministic).** Tradeoffs em DSL parsers + matchers.
- **Statechart Concurrency Semantics.** AND-states (concurrent regions) vs OR-states (mutually exclusive). Harel original.

### State management patterns

- **State Pattern (GoF).** Behavior depende de state interno.
- **Strategy Pattern (GoF).** Alternative para State quando algorithm muda em runtime sem state internal.
- **Template Method (GoF).** Skeleton + hooks.
- **Visitor Pattern (GoF).** Operations cross-state.
- **Command Pattern (GoF).** Intent encapsulada (cross-reference lens-01).
- **Memento Pattern (GoF).** Snapshot de state + Originator pattern.
- **Observer Pattern (GoF).** State change notification.
- **Mediator Pattern (GoF).** Centralized coordination cross-objects.
- **Chain of Responsibility (GoF).** Sequential handlers.
- **Iterator Pattern (GoF).** Sequential access para collections.
- **Saga Pattern.** Long-running stateful workflow (cross-reference lens-13).
- **CQRS (Greg Young).** Command-Query Responsibility Segregation. Cross-reference lens-11.
- **Event Sourcing (Greg Young).** State = sequence of events. Cross-reference lens-11.
- **Process Manager.** Stateful coordination of long-running domain processes. Cross-reference lens-01, lens-13.

### Idempotencia

- **Idempotent Operations.** f(f(x)) = f(x). Aplicada em retries, message processing, API calls.
- **Idempotency Keys (Stripe pattern).** Client provides unique key per operation. Server dedup.
- **Idempotency via Database Constraint (unique index).** Database enforces single execution.
- **Idempotency via Event Hash.** Hash of payload as natural key.
- **Per-tenant Idempotency.** Key scoped to tenant.
- **At-Least-Once Delivery + Idempotent Consumer.** Pattern canonico para message processing.
- **Exactly-Once Semantics (illusory in distributed systems).** Achievable via idempotent consumer + dedup.
- **Conditional Updates (compare-and-swap, optimistic locking).** State change with version check.
- **Bounded Idempotency Window** (24h, 7d typical) vs **Forever Idempotency** (storage explosion).
- **Idempotency Token Bucket.** Rate limit + idempotency combined.
- **Distributed Locks (Redis SETNX, ZooKeeper, etcd).** For non-idempotent critical sections.

### Exception handling + resilience comportamental

- **Result Type / Either Monad.** Erros como first-class values vs exceptions.
- **Result Type Variants per language:** Either Monad (Haskell/Scala), Result<T,E> (Rust), Result<T> (Kotlin), Outcome<T,F,T,A> (Rust outcome crate), Try (Scala), Validation Applicative, IO Monad (Haskell), TaskEither (fp-ts TypeScript), ResultBuilder pattern (.NET).
- **Railway Oriented Programming (Scott Wlaschin).** Pipeline de results.
- **Functional Error Handling (Wlaschin).** Errors as data, not exceptions.
- **Effect-Tracked Errors (Algebraic Effects).** Errors em type system (Effekt, OCaml 5 effects).
- **Exception Hierarchy Design.** Domain Exception vs Infrastructure Exception. Checked vs Unchecked.
- **Bulkhead Pattern.** Isolation de falhas (cross-reference lens-22, lens-16).
- **Circuit Breaker Pattern (Hystrix, Resilience4j, Polly .NET).** Cross-reference lens-17.
- **Retry with Exponential Backoff + Jitter (AWS Builders Library).** Cross-reference lens-13.
- **Retry Budget.** Token bucket for retries.
- **Timeout Pattern.** Cross-reference lens-22.
- **Compensation Pattern.** Reverter side effects (sagas).
- **Compensation Strategies:** Backward Recovery (rollback), Forward Recovery (compensate forward), Pivot Step (point of no return).
- **Dead Letter Queue (DLQ).** Mensagens que falharam apos retries esgotados.
- **Poison Message Detection.** Repeated failures pattern detection.

### Side effects + functional purity

- **Pure Function.** Sem side effects, mesma input → mesmo output.
- **Functional Core, Imperative Shell (Gary Bernhardt).** Pure logic + thin IO wrapper.
- **Onion Architecture (Jeffrey Palermo).** Pure domain core. Cross-reference lens-14.
- **Side Effect Tracking via Effects (Algebraic Effects, Kotlin coroutines).**
- **Effect Systems.** Track side effects no type system (Haskell IO, Scala ZIO).

### Workflow + process orchestration

- **BPMN 2.0 (Business Process Model and Notation).** Standard para process modeling. Cross-reference lens-13.
- **DMN (Decision Model and Notation).** Decision tables formal.
- **Workflow Patterns (van der Aalst).** 43 control-flow patterns canonicos.
- **Workflow Patterns Categorization (van der Aalst):**
  - **Basic Control-Flow Patterns** (Sequence, Parallel Split, Synchronization, Exclusive Choice, Simple Merge).
  - **Advanced Branching Patterns** (Multi-Choice, Synchronizing Merge, Multi-Merge, Discriminator).
  - **Structural Patterns** (Arbitrary Cycles, Implicit Termination).
  - **Multiple Instance Patterns** (MI without Synchronization, MI with a priori Design-Time Knowledge, MI with a priori Run-Time Knowledge, MI without a priori Run-Time Knowledge).
  - **State-Based Patterns** (Deferred Choice, Interleaved Parallel Routing, Milestone).
  - **Cancellation and Termination Patterns** (Cancel Activity, Cancel Case).
  - **Iteration Patterns** (Recursion, Standard Loop).
- **Process Mining.** Discover processes from logs.
- **Long-Running Workflows.** Camunda, Temporal, Step Functions, Argo Workflows, Conductor (Netflix). Cross-reference lens-13.
- **Saga Orchestration Patterns:** Centralized (orchestrator coordinates) vs Distributed (services coordinate via events).
- **Two-Phase Commit (2PC) anti-pattern em microservices.** Blocking. Use Sagas instead.
- **Saga Recovery Logging.** Persistent log of saga steps for recovery.

### Test-as-specification

- **Specification by Example (Adzic).**
- **Living Documentation (Martraire).**
- **Property-Based Testing (QuickCheck, Hypothesis, fast-check).** Properties > examples para invariants. Cross-reference lens-08.
- **Approval Testing (Llewellyn Falco).** Snapshot-based.
- **Model-Based Testing.** Tests geradas a partir de models.

### Contract Testing — contratos comportamentais (v1.13.0+)

- **Consumer-Driven Contracts (CDC) — Ian Robinson, 2006.** Consumer define o contrato, producer respeita.
- **Pact (consumer-driven).** Mais popular CDC tool multi-language (JS/Java/Ruby/Python/Go/.NET).
- **Spring Cloud Contract.** Spring ecosystem.
- **Pactflow / Pact Broker.** Hosted CDC + can-i-deploy gate.
- **Hoverfly.** Service virtualization + contract testing.
- **mountebank.** Multi-protocol stub server.
- **WireMock.** HTTP mock + contract verification.
- **OpenAPI / AsyncAPI Schema Contracts.** Schema-driven contracts (vs CDC).
- **Provider-Driven vs Consumer-Driven.** Tradeoffs.
- **Bi-Directional Contract Testing.** New paradigm (Pactflow) combinando schema + CDC.
- **Contract Verification em CI.** Mandatory para evitar breaking changes.

### Memoria funcional + Living Documentation

- **Living Documentation (Cyrille Martraire, 2018).** Specs executaveis = documentacao viva.
- **Memoria Funcional como pratica.** Behavior baselines + snapshots de intent + audit trail de mudancas comportamentais.
- **Behavior Baseline Tests.** Tests que capturam current behavior (mesmo se "errado") para detectar mudancas.
- **Golden Master Tests / Approval Tests (Llewellyn Falco).** Compare output vs approved snapshot.
- **Snapshot Testing (Jest, vitest, RSpec snapshot).** Modern variants.
- **Living Documentation Tools.** Cucumber Reports, Allure Framework, Spectacle, Pickles, Concordion.
- **Decision Records.** ADRs + ADRBs (Behavior Decision Records).

### Regressao Semantica detection (v1.13.0+)

- **Definicao.** Sistema continua compilando + testes unitarios passam, MAS comportamento divergiu da intencao do negocio.
- **Detection Strategies:**
  - **BDD scenarios em CI.** Gherkin scenarios execute. Falha = regressao semantica visible.
  - **Behavior Baseline Tests.** Snapshot de behavior critico.
  - **Semantic Diff Tools.** Comparison de outputs textuais com semantic understanding (LLM-based comparators).
  - **Contract Testing em CI.** Consumer contracts quebram = regressao.
  - **Property-Based Testing.** Properties violated = regressao.
- **Tools.** Pact + Cucumber + LLM-based semantic diff + snapshot tests.
- **Prevention.** Living Documentation + Three Amigos + BDD em CI canonical.

### Cadeias Orquestradas para Agentes IA (v1.13.0+)

- **Agent Autonomy Levels (Anthropic + others canonical):**
  - **Level 0:** No autonomy. Tudo human-driven.
  - **Level 1:** Single action with confirmation. Agente sugere; humano aprova cada acao.
  - **Level 2:** Multi-step com confirmacao em decisao critica.
  - **Level 3:** Multi-step com escalation only quando confidence baixa.
  - **Level 4:** Autonomous com human-in-the-loop pos-fato.
  - **Level 5:** Full autonomous (raro em production).
- **Decision Matrix do Agente:**
  - **Quando agir sozinho?** Action class A: low-stakes + high-confidence + reversible.
  - **Quando pedir confirmacao?** Action class B: medium-stakes OR low-confidence OR partially reversible.
  - **Quando escalar para humano?** Action class C: high-stakes OR very-low-confidence OR irreversible.
  - **Quando interromper?** Anomaly detected OR confidence drops below threshold OR external signal.
  - **Quando reprocessar?** Eval failed OR user feedback indicates error.
- **Confirmation Patterns.** Inline confirmation / batched confirmation / async confirmation.
- **Escalation Patterns.** Direct human / escalation tree / round-robin / on-call rotation.
- **Interruption Signals.** Time-based / cost-based / confidence-based / external user signal.
- **Reprocessing Strategies.** Same prompt / different prompt / different model / different agent / human takeover.

### Happy Path + Edge Cases + Failure Paths (v1.13.0+)

- **Happy Path.** Cenario ideal sem erros.
- **Edge Cases.** Boundaries + rare conditions (empty inputs, max values, race conditions, network partitions).
- **Failure Paths.** Errors gracefully handled (validation errors, integration failures, timeouts, partial failures).
- **Degradation Scenarios.** Graceful degradation behavior quando dependencies fail.
- **Coverage matrix.** Happy 100% / Edge 80%+ / Failure 60%+ / Degradation 40%+ (varies per criticality).

### Cross-reference para Living Documentation tooling

- **Cucumber Reports.** HTML reports per CI run.
- **Allure Framework.** Multi-language test reports.
- **Spectacle.** Static HTML from Gherkin.
- **Pickles.** Living documentation generator.
- **Concordion HTML.** Spec-as-HTML.
- **Living Documentation via Backstage TechDocs.** Internal developer portal.

### Causalidade + ordering

- **Causal Consistency.** Cross-reference lens-11.
- **Happens-Before Relation (Lamport).** Ordering em sistemas distribuidos.
- **Vector Clocks.** Track causality.
- **Saga Pattern (cross-reference lens-13).** Causally ordered steps.

### Reactive + event-driven behavior

- **Reactive Manifesto.** Responsive / Resilient / Elastic / Message-Driven.
- **Reactive Programming Foundational Paradigms.** Pull-based vs Push-based, Cold vs Hot streams.
- **Reactive Streams (Spec).** Back-pressure protocol.
- **RxJS (JS/TS), Reactor (Java), Akka Streams (Scala/Java), RxSwift (iOS), RxKotlin, ReactiveX family.**
- **Actor Model.** Erlang OTP, Akka, Pony, Pekko. Message-passing concurrency.
- **Backpressure Strategies.** Buffer / Drop / Latest / Sample / Throttle / Debounce.
- **Reactive Operators (RxJS canonical):** map, flatMap (mergeMap), switchMap, concatMap, scan, filter, debounceTime, throttleTime, distinctUntilChanged, take, takeUntil, share, replay, multicast.
- **Reactive State Management.** Redux (single store + reducers), MobX (observables), NgRx (Redux + RxJS), Zustand, Jotai, Recoil.
- **Cross-reference lens-11.**

### Property-Based Testing deep

- **Hypothesis (Python).** Property-based testing.
- **QuickCheck (Haskell).** Original property-based testing framework.
- **ScalaCheck (Scala).**
- **fast-check (TypeScript).**
- **PropEr (Erlang).**
- **Shrinking Strategies.** Find minimal counter-example.
- **Stateful Property Testing.** Properties em state machines (model-based testing).
- **Generative Property Testing.** Random inputs guided by generators.

### AI behavior + LLM specifics

- **LLM Eval Frameworks.** LangChain Evals, Ragas, Promptfoo, OpenAI Evals, DeepEval, Inspect AI (Anthropic).
- **Guardrails Frameworks.** NeMo Guardrails (NVIDIA), Llama Guard (Meta), Constitutional AI (Anthropic), Guardrails AI.
- **Behavior Trees em LLM Agents.** Hierarchical decision tree para agent orchestration.
- **Memory Patterns em Agents.** Short-Term Memory (conversation context), Long-Term Memory (persistent), Episodic Memory (event sequences), Semantic Memory (knowledge graph).
- **ReAct Pattern (Yao et al., 2022).** Reasoning + Acting cycle em agents.
- **Reflection Pattern.** Agent reviews own outputs.
- **Tool Use Pattern.** Agent invokes external tools.
- **Self-Consistency (Wang et al.).** Multiple samples + majority vote.
- **Chain-of-Thought (Wei et al.).** Reasoning step-by-step explicit.

---

## Vocabulario canonico (ubiquitous language da lente)

### Cenarios + behavior

- **Scenario** — Given/When/Then triplet.
- **Feature** — agrupamento logico de scenarios.
- **Background** — context compartilhado entre scenarios.
- **Given** — pre-condicao + state inicial.
- **When** — acao + trigger.
- **Then** — outcome + observable change.
- **And / But** — continuacao de step.
- **Example Mapping (rules / examples / questions / cards coloridos).**
- **Three Amigos Workshop.**
- **Living Documentation.**

### State machines

- **State** — situacao do sistema em tempo.
- **Transition** — mudanca de state.
- **Trigger** — evento que dispara transition.
- **Guard** — condicao em transition.
- **Action** — side effect em transition.
- **Initial State / Final State.**
- **History State** (HSM).
- **Concurrent Region** (HSM).
- **Mealy Machine** (output em transition).
- **Moore Machine** (output em state).
- **Statechart** (Harel).

### Idempotency + retries

- **Idempotent Operation.**
- **Idempotency Key.**
- **At-Least-Once / At-Most-Once / Exactly-Once Delivery.**
- **Dedup Window.**
- **Compare-and-Swap (CAS) / Optimistic Lock.**
- **Conditional Update.**
- **Retry with Exponential Backoff + Jitter.**
- **Dead Letter Queue (DLQ).**

### Side effects

- **Pure Function.**
- **Side Effect.**
- **Effect System.**
- **Algebraic Effect.**
- **Functional Core / Imperative Shell.**
- **Result / Either / Maybe / Option.**

### Causalidade + ordering

- **Happens-Before / Concurrent / Causally Consistent.**
- **Vector Clock / Lamport Clock.**
- **Saga / Compensation.**

### Workflow

- **BPMN / DMN / Workflow Pattern.**
- **Workflow Patterns Categories** (Basic Control-Flow / Advanced Branching / Structural / Multiple Instance / State-Based / Cancellation+Termination / Iteration).
- **Long-Running Workflow.**
- **Saga Orchestration Patterns** (Centralized / Distributed).
- **Saga Compensation Strategies** (Backward Recovery / Forward Recovery / Pivot Step).
- **Saga Recovery Log.**
- **Two-Phase Commit (2PC) anti-pattern.**
- **Process Manager.**

### BDD frameworks

- **Cucumber / SpecFlow / Behave / RSpec / Mocha / JBehave / Karate / REST Assured / Concordion / FitNesse / Geb+Spock / Cucumber-rust / godog.**
- **Appium+Cucumber / WebdriverIO+Cucumber / Detox+Cucumber.**
- **Hot/Warm/Cold criticality classification.**
- **Three Amigos Hot/Warm/Cold patterns.**

### State machine extended

- **UML 2.5 Pseudostates** (Initial / Final / Choice / Junction / Fork / Join / Entry Point / Exit Point / Deep History / Shallow History / Terminate).
- **Statechart Concurrency Semantics** (AND-states / OR-states / Concurrent Regions).
- **Behavior Trees** (Game AI Patterns).
- **Petri Nets.**
- **Process Calculi** (CCS / π-calculus / CSP).
- **NFA vs DFA.**

### State management deep

- **State Pattern / Strategy Pattern / Template Method / Visitor / Command / Memento+Originator / Observer / Mediator / Chain of Responsibility / Iterator.**

### Idempotency variants

- **Idempotency Key (Stripe pattern).**
- **Idempotency via Database Constraint.**
- **Idempotency via Event Hash.**
- **Per-tenant Idempotency.**
- **Bounded Idempotency Window / Forever Idempotency.**
- **Idempotency Token Bucket.**
- **Distributed Locks** (Redis SETNX / ZooKeeper / etcd).

### Result Type variants

- **Either Monad** (Haskell / Scala).
- **Result<T,E>** (Rust).
- **Result<T>** (Kotlin).
- **Outcome<T,F,T,A>** (Rust outcome crate).
- **Try** (Scala).
- **Validation Applicative.**
- **IO Monad** (Haskell).
- **TaskEither** (fp-ts TypeScript).
- **ResultBuilder pattern** (.NET).
- **Effect-Tracked Errors** (Algebraic Effects, ZIO, Cats Effect).

### Reactive patterns

- **Reactive Manifesto.**
- **Reactive Streams.**
- **RxJS / Reactor / Akka Streams / RxSwift / RxKotlin.**
- **Actor Model** (Erlang OTP / Akka / Pony / Pekko).
- **Backpressure Strategies** (Buffer / Drop / Latest / Sample / Throttle / Debounce).
- **Reactive Operators canonical** (RxJS).
- **Reactive State Management** (Redux / MobX / NgRx / Zustand / Jotai / Recoil).
- **Cold vs Hot Streams.**

### Property-based testing

- **Hypothesis / QuickCheck / ScalaCheck / fast-check / PropEr.**
- **Shrinking Strategies.**
- **Stateful Property Testing.**
- **Generative Property Testing.**

### AI behavior + LLM

- **LLM Eval Frameworks** (LangChain Evals / Ragas / Promptfoo / OpenAI Evals / DeepEval / Inspect AI).
- **Guardrails Frameworks** (NeMo Guardrails / Llama Guard / Constitutional AI / Guardrails AI).
- **Memory Patterns em Agents** (Short-Term / Long-Term / Episodic / Semantic).
- **ReAct (Reasoning + Acting).**
- **Reflection Pattern.**
- **Tool Use Pattern.**
- **Self-Consistency.**
- **Chain-of-Thought.**
- **Behavior Trees em LLM Agents.**

### Anti-padroes nomeados

- **God Behavior Class.** Single class com 50+ methods orchestrando everything.
- **Anemic Behavior (similar a Anemic Domain).** Cenarios CRUD-trivial sem invariants reais.
- **State Hell.** State machine implicita sem documentation.
- **Idempotency Skipped.** Retry sem dedup → duplicated effects.

---

## Praticas recomendadas

### BDD + cenarios

- **Cenarios canonicos em Gherkin.** Linguagem ubiqua + executavel.
- **Three Amigos Workshop para cenarios criticos.** PO + Dev + QA juntos.
- **Example Mapping para discovery de regras complexas.**
- **Living Documentation via tests executaveis.**
- **Specification by Example para regras com edge cases.**

### State machines

- **State machine explicita para flows complexos (>4 estados).** XState ou library equivalente.
- **Hierarchical state machine para flows com sub-states.**
- **Visual statechart (Stately.ai) para review com stakeholders.**
- **Guards + actions sempre explicitos em transitions.**
- **Initial + final states declarados.**
- **Concurrent regions para parallel behaviors.**

### Idempotency

- **Idempotent operations em retries + message processing.** Garantia mandatoria em event-driven.
- **Idempotency keys client-provided.** Pattern Stripe canonico.
- **Conditional updates (CAS) para state changes concorrentes.**
- **Dedup window explicita (tempo + size).**

### Exception handling

- **Result type / Either monad em vez de exceptions para business errors.** Exceptions reservadas para programming errors.
- **Compensation pattern para reverter side effects.**
- **DLQ com retention + alerting.**
- **Circuit breaker em external dependencies.**

### Side effects

- **Functional Core, Imperative Shell.** Pure logic + thin IO wrapper.
- **Effect tracking em type system quando possivel (Kotlin Result, Scala ZIO, Rust Result).**
- **Side effects isolados em adapters (Hexagonal).**

### Causalidade

- **Causal ordering explicito em sistemas distribuidos.**
- **Vector clocks ou Lamport clocks quando ordering importa.**
- **Sagas com compensation para long-running flows.**

### Workflow

- **BPMN para process modeling cross-funcional.**
- **Workflow engines (Temporal, Camunda) para long-running stateful flows.**
- **DMN para decision tables formais.**
- **Workflow Patterns canonicos (van der Aalst 43) — coverage proportional ao tamanho do flow.**
- **Saga Orchestrated vs Choreographed escolha consciente.**
- **Saga Recovery Log persistente.**

### AI behavior

- **Eval suites mandatorias em production AI flows.**
- **Guardrails (NeMo, Llama Guard, Constitutional AI) em LLM outputs.**
- **Memory patterns escolha consciente (Short/Long/Episodic/Semantic).**
- **ReAct para reasoning + acting cycle.**
- **Reflection pattern para self-correction.**
- **Tool Use pattern para external invocation.**
- **Self-Consistency para reduzir variance.**
- **Chain-of-Thought para reasoning explicit.**

### Property-based testing

- **Property-based para invariants criticos.**
- **Stateful Property Testing para state machines.**
- **Shrinking strategies para minimal counter-examples.**

### Reactive patterns

- **Backpressure strategy explicita (Buffer/Drop/Latest/Sample/Throttle/Debounce).**
- **Cold vs Hot streams escolha consciente.**
- **Reactive operators canonicos (RxJS canonical).**
- **Actor Model em high-concurrency.**

---

## Anti-padroes

### BDD + cenarios

- **Cenarios escritos por engineering only.** Sem business validation. Vira test theater.
- **Gherkin acoplado a UI implementation.** Cenarios quebram em UI change. Pertence a integration layer.
- **Cenarios CRUD-trivial (Anemic Behavior).** "Given user, When click, Then redirect" — sem invariant real.
- **Living documentation desatualizada.** Specs nao executam em CI; viram stale.

### State machines

- **State Hell.** State machine implicita espalhada em ifs/switches sem visualization.
- **State machine sem actions/guards documentados.** Comportamento opaco.
- **State explosion.** Combinatorial state count → unmaintainable. Hierarchical solve.
- **Concurrent regions sem synchronization.** Race conditions.

### Idempotency

- **Retry sem idempotency.** Duplicated side effects em production.
- **Idempotency key sem TTL.** Storage explosion.
- **Idempotency claimed sem dedup verification em integration tests.**

### Exception handling

- **Exceptions usadas para business errors.** Control flow via exceptions = perda de type safety.
- **Catch-all blocks com `catch (Exception e)` ou `catch (Throwable t)`.** Mask de bugs.
- **DLQ sem monitoring.** Mensagens acumulam silenciosamente.
- **Compensation pattern parcial.** Algumas operacoes reversiveis, outras nao = state inconsistente.

### Side effects

- **God function com 500+ linhas misturando pure + IO.** Untestable.
- **Side effects implicitos em getters.** Surprise behavior.

### Causalidade

- **Distributed system sem causal awareness.** Anomalias de ordering em production.
- **Saga sem compensation defined.** Failure mode = inconsistent state.

### Workflow

- **Long-running flows em controllers HTTP.** Timeout + lost state.
- **State em memoria entre HTTP calls.** Lost em restart.
- **Workflow engine usado para tudo (overkill).**
- **Two-Phase Commit (2PC) em microservices.** Bloqueia. Use sagas.
- **Saga sem recovery log.** Crash = state inconsistente.
- **Cycles em choreographed sagas.** Infinite event loops.

### AI behavior

- **LLM call sem cache idempotente.** Cost + latency explosion.
- **Eval suites ausentes em production.** Quality drift inevitavel.
- **Guardrails ausentes em LLM output.** Unsafe outputs.
- **Memory pattern unico para todos cases.** Lacks granularity.

### Property-based

- **Property-based sem Shrinking.** Counter-examples gigantes.
- **Stateful Property Testing claimed sem model.** Coverage incompleta.

### Reactive

- **Reactive sem backpressure strategy.** Memory explosion.
- **Cold/Hot streams confundidos.** Subscribers comportamento surpresa.
- **Reactive operators ad-hoc.** Code hard to read.

### Distributed tracing

- **Sagas distribuidas sem distributed tracing.** Debug impossivel.
- **Correlation IDs ausentes.** Tracing impossivel.

---

## Gatilhos de deteccao

### Modalidade explicita (palavras-chave no briefing)

- **BDD termos:** "BDD", "Gherkin", "Given-When-Then", "scenario", "feature file", "Cucumber", "SpecFlow", "Behave".
- **State machine termos:** "state machine", "FSM", "statechart", "Harel", "XState", "transition", "state", "Mealy", "Moore", "hierarchical state".
- **Idempotency termos:** "idempotent", "idempotency key", "retry", "at-least-once", "exactly-once", "dedup", "deduplication".
- **Exception termos:** "Result type", "Either monad", "Railway Oriented", "compensation", "DLQ", "Dead Letter Queue", "circuit breaker".
- **Side effects termos:** "pure function", "functional core", "side effect", "algebraic effect", "effect system".
- **Workflow termos:** "BPMN", "DMN", "workflow engine", "Temporal", "Camunda", "Zeebe", "Step Functions", "saga".
- **Reactive termos:** "Reactive Manifesto", "back-pressure", "RxJS", "Reactor", "Akka Streams".

### Modalidade implicita (padroes semanticos)

- **Briefing menciona "fluxos" / "processos" / "regras":** scenarios + state machines provaveis.
- **Briefing menciona "estados" / "transicoes" / "ciclo de vida":** state machine explicita.
- **Briefing menciona "tentar de novo" / "retry" / "garantia":** idempotency + retry strategy.
- **Briefing menciona "filas" / "mensagens" / "eventos":** at-least-once + idempotent consumer.
- **Briefing menciona "long-running" / "horas" / "dias":** workflow engine.
- **Briefing menciona "compensacao" / "reverter":** saga pattern.
- **Briefing menciona "regras de negocio complexas":** Example Mapping + Three Amigos.

---

## Heuristicas finais

### BDD investment

- **BDD em features com business value visible. Skip em features tecnicas (auth, logging).**
- **Three Amigos > engineering-only writing scenarios.**
- **Living documentation que nao executa = stale documentation.**

### State machines

- **State machine explicita acima de 4 estados.** Abaixo, switch e suficiente.
- **Hierarchical state machine acima de 10 estados.** Flat explode.
- **Visual statechart para review com non-tech stakeholders.**

### Idempotency

- **Idempotency e mandatoria em event-driven systems.** Sem isso, retries quebram.
- **Idempotency key TTL explicita.** Forever = storage explosion.
- **Idempotent operations sao mais facil de testar.**

### Exception handling

- **Result type > exceptions para business errors.**
- **Exceptions reservadas para programming errors (assert, panic).**
- **DLQ com monitoring + alerting + replay strategy.**

### Side effects

- **Functional Core, Imperative Shell e o pattern mais subestimado.**
- **Side effects isolados em adapters = testability alta.**
- **Effect system em type checker = invariants enforced.**

### Workflow

- **Long-running flows = workflow engine.** Nao tentar implementar em HTTP.
- **Workflow engine overkill em flows curtos.**
- **BPMN para process modeling com stakeholders.**
- **Saga orchestrated > choreographed quando audit trail importa.**
- **Saga recovery log persistente.**

### AI behavior

- **Cache idempotente para LLM calls.**
- **Eval suites em CI mandatorias.**
- **Guardrails em production AI flows.**
- **Memory patterns escolha consciente per agent type.**
- **ReAct + Reflection + Tool Use canonical em agents.**

### Property-based

- **Property-based para invariants criticos.**
- **Examples + properties = melhor coverage.**
- **Shrinking strategies para minimal counter-examples.**

### Reactive

- **Backpressure strategy explicita (Buffer/Drop/Latest/Sample/Throttle).**
- **Cold vs Hot streams escolha consciente.**
- **Reactive operators canonicos (RxJS canonical).**

### Distributed tracing

- **OpenTelemetry sistemico em sagas distribuidas.**
- **Correlation IDs sempre.**

---

## Conexao com lentes irmas (F1)

### Lentes que esta consome (upstream)

- **Lente 1 — Domain.** Domain events + policies + invariants viram triggers + guards + actions.
- **Lente 16 — Risks.** Constraints comportamentais + failure modes.

### Lentes que esta alimenta (downstream)

- **Lente 8 — Tests.** Cenarios Gherkin viram testes executaveis. **Termos compartilhados:** Scenario, Given/When/Then, Feature.
- **Lente 13 — Orchestration.** State machines + sagas viram workflow orchestration. **Termos compartilhados:** State, Transition, Saga, Compensation.
- **Lente 11 — Events.** Triggers + actions disparam events. **Termos compartilhados:** Event, Trigger, Action.
- **Lente 17 — Observability.** Behavior observable + metrics. **Termos compartilhados:** Event, State.

### Lentes irmas intra-onda (Onda 2)

- **Lente 1 — Domain** (`lens-01-domain`)
- **Lente 11 — Events** (`lens-11-events`)

### Vocabulario compartilhado

- **Scenario / Given/When/Then** — lens-04 (canonico), lens-08 (test impl). Convencao: escrito aqui; executado em lens-08.
- **State / Transition / Guard / Action** — lens-04 (canonico), lens-13 (workflow impl). Convencao: design aqui; impl em lens-13.
- **Event** — lens-04 (trigger), lens-11 (operationalized), lens-01 (domain event). Convencao: triggered aqui; routed em lens-11; named em lens-01.
- **Saga / Compensation** — lens-04 (pattern declarado), lens-13 (orchestration impl), lens-11 (event-driven choreography). Convencao: pattern aqui; engine em lens-13; choreography em lens-11.
- **Process Manager** — lens-01 (domain pattern), lens-04 (behavior coordination), lens-13 (orchestration impl). Convencao: pattern em lens-01; behavior aqui; impl em lens-13.
- **Idempotency / Idempotency Key** — lens-04 (canonico), lens-11 (consumer impl), lens-12 (API impl). Convencao: declarado aqui; impl em consumers.
- **Side Effect / Pure Function** — lens-04 (canonical), lens-14 (architecture impl). Convencao: tracked aqui; isolated em lens-14 (Hexagonal/Onion).
- **Invariant** — lens-01 (domain invariants), lens-04 (state machine constraint), lens-08 (test assertion). Convencao: declarado em lens-01; verificado em lens-04 + lens-08.
- **Result Type / Either** — lens-04 (canonical), lens-12 (API contracts return), lens-08 (test patterns). Convencao: declarado aqui.
- **Compensation Strategy** — lens-04 (canonical), lens-13 (orchestration impl). Convencao: declarado aqui; impl em lens-13.
- **Property-Based** — lens-04 (declared), lens-08 (test impl). Convencao: declarado aqui; executado em lens-08.
- **Eval Suite** — lens-04 (AI behavior), lens-08 (test impl), lens-21 (Harness AI). Convencao: criteria aqui; impl em lens-08; orchestration em lens-21.
- **Guardrails** — lens-04 (AI behavior), lens-16 (risk mitigation), lens-21 (Harness AI). Convencao: declared aqui.
- **Reactive Streams / Backpressure** — lens-04 (declared), lens-11 (event streams), lens-22 (resilience). Convencao: pattern aqui.
- **Actor Model** — lens-04 (declared), lens-22 (concurrency style). Convencao: pattern aqui.
- **Memory Pattern (Agent)** — lens-04 (declared), lens-21 (Harness AI). Convencao: pattern aqui.
- **OpenTelemetry / Correlation ID** — lens-04 (mandate), lens-17 (impl). Convencao: required aqui; impl em lens-17.

### Anti-padroes de fronteira

- **Modelar event broker + delivery aqui.** Pertence a lens-11.
- **Modelar workflow engine impl aqui.** Pertence a lens-13.
- **Modelar test impl tecnica aqui.** Pertence a lens-08. Aqui apenas cenarios.
- **Modelar circuit breaker config tecnica aqui.** Pertence a lens-17.
- **Modelar persistencia de state aqui.** Pertence a lens-3.

---

## Limites

- **Test impl tecnica** — pertence a lens-08.
- **Workflow engine impl** — pertence a lens-13.
- **Event broker + delivery** — pertence a lens-11.
- **Circuit breaker config** — pertence a lens-17.
- **State persistence** — pertence a lens-3.
- **UI behavior tecnica** — pertence a lens-06/07.

---

## Referencias cruzadas

- **Axis-cross desta lente:** `_core/MODELING_PORTAL/core/lens-04-behavior/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 4)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-04/`
- **Agente da lente:** `agents/modeling/wave-2/lens-04-behavior.md`
- **Protocolo do portal:** `_core/MODELING_PORTAL/README.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial. |
| 1.1.0 | 2026-05-28 | Re-materializacao com riqueza completa (taxonomy 25kB+). ~60 termos canonicos + 35 metodos/frameworks. 16 praticas + 17 anti-padroes + 13 heuristicas + 4 lentes downstream + 7 termos compartilhados + 5 anti-padroes de fronteira + 6 limites. |
