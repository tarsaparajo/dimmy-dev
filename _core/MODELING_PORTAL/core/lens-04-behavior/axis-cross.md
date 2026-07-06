---
type: lens_portal_axis_cross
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

# Portal Axis-Cross — Lente 04: Modelagem de Comportamento

**Tipo:** Documento canonico de lente — eixos cruzados, arquetipos, anti-padroes cruzados, regras invalidas.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-04-behavior/taxonomy.md`.

## Filosofia

Os eixos canonicos estao em `_core/DECISION_AXES_BY_LENS.md`. Os arquetipos representam combinacoes coerentes observadas. Decisoes sobre **BDD coverage + State machine formality + Idempotency strategy + Exception handling + Workflow engine usage + Side effects discipline** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **BDD coverage** | nenhum / amostral / sistemico |
| **Cenario format** | ad-hoc / Gherkin / executavel via Cucumber |
| **State machine formality** | implicito (ifs) / FSM explicita / HSM Statecharts |
| **Statechart visualization** | nao / desenho one-shot / vivo |
| **State management pattern** | ad-hoc / State Pattern GoF / CQRS / Event Sourcing |
| **Idempotency strategy** | nao / em retries / sistemica |
| **Idempotency key provenance** | server-generated / client-provided |
| **At-least-once vs exactly-once** | nao consciente / at-least-once + idempotent / exactly-once illusion |
| **Exception handling** | exceptions throwados / Result type / mix por layer |
| **Compensation pattern** | nao / parcial / sistemica em sagas |
| **Circuit breaker usage** | nao / external deps / sistemico |
| **DLQ + retention** | sem DLQ / DLQ basica / DLQ com monitoring + replay |
| **Functional purity** | misturado / Functional Core Imperative Shell / Effect Systems |
| **Side effect isolation** | implicita / adapters Hexagonal / type-system tracked |
| **Workflow engine** | nao / curto-prazo / long-running (Temporal/Camunda) |
| **Saga orchestration** | nao / orchestrated / choreographed |
| **Causal ordering** | nao consciente / parcial / vector/Lamport clocks |
| **Property-based testing** | nao / casual / sistemico para invariants |
| **Hot/Warm/Cold classification** | nao / opt-in / sistemica |
| **Behavior Trees (Game AI)** | nao / em LLM agents / sistemico |
| **Formato dos cenarios** | Gherkin Given/When/Then / specifications by example em texto livre / state machines formais / decision tables / DMN OMG standard (v1.13.0+) |
| **Granularidade de maquina de estado** | implicita no codigo / explicita por agregado / sistemica para fluxos criticos / workflow duravel para fluxos longos (liga com Lente 13) / Statecharts Harel com hierarchy + parallelism (v1.13.0+) |
| **Posicao em idempotencia** | best-effort / idempotency keys obrigatorias em endpoints de escrita / idempotencia verificada em testes contract / exactly-once via Outbox + idempotency (v1.13.0+) |
| **Cobertura de cenarios** | apenas happy path / happy + edge cases / completa happy + edge + failure / + cenarios de degradacao |
| **Tratamento de policies** | codificadas no dominio / externalizadas em policy engine (liga com Lente 9) / mistura controlada |
| **Postura sobre comportamento de agentes IA** | sem agentes / agentes com evals (liga com Lente 21) / agentes com cenarios BDD por capability |
| **Documentacao viva** | cenarios como artefato separado / cenarios executaveis em CI / cenarios gerando documentacao automaticamente |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **State modeling tool (v1.13.0+)** | nao / UML diagrams / XState / Temporal/Inngest workflow / Petri Nets em domains complexos |
| **Rule expressiveness (v1.13.0+)** | hardcoded if/switch / decision tables / DMN OMG / OPA Rego / Cedar / Casbin |
| **Property-based testing posture (v1.13.0+)** | nao / property-based em invariants criticas / sistemica para domain logic |
| **BDD framework per language (v1.13.0+)** | nenhum / Cucumber (Ruby/Java/JS) / SpecFlow (.NET) / Behave (Python) / RSpec / Mocha / Karate / REST Assured / Concordion / FitNesse / Geb+Spock / godog (Go) |
| **BDD mobile/cross-platform (v1.13.0+)** | nao aplicavel / Appium+Cucumber / WebdriverIO+Cucumber / Detox+Cucumber |
| **Three Amigos cadence (v1.13.0+)** | ad-hoc / pre-iteration / continuous (Hot/Warm/Cold classification) |
| **Living Documentation publication (v1.13.0+)** | nao / manual / continuous (CI publishes) |
| **UML 2.5 pseudostates (v1.13.0+)** | nao usados / Initial+Final apenas / completo (Choice/Junction/Fork/Join/Deep History/Shallow History/Terminate) |
| **Statechart concurrency (v1.13.0+)** | flat / AND-states explicit / Harel semantics complete (concurrent regions + history states) |
| **Behavior Trees Game AI (v1.13.0+)** | nao / em LLM agents / sistemico |
| **Petri Nets (v1.13.0+)** | nao / em workflow specs / sistemico em concurrent specs / sistemico |
| **Process Calculi (v1.13.0+)** | nao / em formal specs / sistemico (CCS Milner / pi-calculus / CSP Hoare) / sistemico (CCS/π/CSP) |
| **Result Type variant per language (v1.13.0+)** | nenhum / Either Monad (Haskell/Scala) / Result<T,E> (Rust/Kotlin) / TaskEither (fp-ts) / Outcome (Rust) / Try (Scala) / ResultBuilder (.NET) / Either |
| **Compensation strategy (v1.13.0+)** | nao / Backward Recovery (rollback) / Forward Recovery (compensate forward) / Pivot Step (point of no return) |
| **Retry Budget (v1.13.0+)** | nao / token bucket per service / global budget / global |
| **Distributed locks (v1.13.0+)** | nao / Redis SETNX / ZooKeeper / etcd / Hazelcast |
| **Workflow Patterns coverage (v1.13.0+)** | basico (5 control-flow) / advanced branching / completo (43 patterns van der Aalst) |
| **Actor Model adoption (v1.13.0+)** | nao / Akka opt-in / Akka sistemico OR Erlang OTP / Pony / Pekko |
| **Reactive operators discipline (v1.13.0+)** | ad-hoc / per pattern / canonical (RxJS canonical map/flatMap/scan/switchMap/etc) |
| **Reactive State Management (v1.13.0+)** | nao / Redux / MobX / NgRx / Zustand / Jotai / Recoil |
| **LLM Eval Framework (v1.13.0+)** | nao / LangChain Evals / Ragas / Promptfoo / OpenAI Evals / DeepEval / Inspect AI (Anthropic) |
| **Guardrails Framework (v1.13.0+)** | nao / NeMo Guardrails (NVIDIA) / Llama Guard (Meta) / Constitutional AI (Anthropic) / Guardrails AI |
| **Agent Memory pattern (v1.13.0+)** | nao / Short-Term only / Short+Long-Term / + Episodic + Semantic / Short+Long+Episodic+Semantic |
| **ReAct + Reflection + Tool Use (v1.13.0+)** | nao / ad-hoc / sistemico em agents |
| **Contract Testing tool (v1.13.0+)** | nao / Pact (CDC consumer-driven) / Spring Cloud Contract / Hoverfly / mountebank / WireMock / Pactflow Bi-Directional |
| **Consumer-Driven Contracts adoption (v1.13.0+)** | nao / opt-in / sistemico em integration boundaries (Pact + can-i-deploy gate) |
| **Living Documentation tool (v1.13.0+)** | nao / Cucumber Reports / Allure Framework / Spectacle / Pickles / Concordion HTML / Backstage TechDocs |
| **Behavior Baseline Tests (v1.13.0+)** | nao / Golden Master / Approval Tests Falco / Snapshot Tests (Jest/vitest/RSpec) |
| **Regressao Semantica detection strategy (v1.13.0+)** | nao / BDD em CI / + Behavior Baselines / + Semantic Diff LLM-based / + Contract Testing / + Property-Based Testing |
| **Agent Autonomy Level (v1.13.0+)** | Level 0 (no autonomy) |
| **Agent Decision Matrix (v1.13.0+)** | nao / action class A/B/C explicit / + confirmation patterns + escalation patterns + interruption signals + reprocessing strategies |
| **Coverage matrix per criticality (v1.13.0+)** | Happy only / Happy + Edge / Happy + Edge + Failure / + Degradation scenarios |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos (combinacoes coerentes)

### Arquetipo A — Behavior Ad-Hoc / CRUD-Simples

**Combinacao base:**
- BDD coverage: nenhum
- Cenario format: ad-hoc (descritos em PR descriptions)
- State machine formality: implicito (ifs/switches)
- State management pattern: ad-hoc
- Idempotency strategy: nao
- Exception handling: exceptions throwados
- Compensation pattern: nao
- Circuit breaker usage: nao
- DLQ + retention: sem DLQ
- Functional purity: misturado
- Side effect isolation: implicita
- Workflow engine: nao
- Causal ordering: nao consciente
- Property-based testing: nao

**Quando aplica:**
- Produto CRUD-simples
- MVP early stage
- Time pequeno (1-3 devs)
- Behavior trivial (form → save → redirect)

**Tradeoffs:**
- Velocity inicial alta. Ceremony zero.
- Refactor caro quando behavior complicar.
- Bugs de retry duplicado quando integrar com message queue.
- State drift quando entities crescem.

**Praticas:**
- Aceitar sem culpa em CRUD trivial.
- Adicionar idempotency assim que entrar message queue.
- Adicionar BDD assim que entrar regras de negocio observable.

**Quando desviar:**
- Briefing menciona "fluxos complexos" → Arquetipo B.
- Briefing menciona "long-running" → Arquetipo D.
- Briefing menciona "compliance" / "auditoria" → Arquetipo C.

---

### Arquetipo B — BDD Pragmatico / Mainstream

**Combinacao base:**
- BDD coverage: sistemico em features com business value
- Cenario format: Gherkin
- State machine formality: FSM explicita em flows >4 estados
- Statechart visualization: desenho one-shot
- State management pattern: State Pattern GoF em flows complexos
- Idempotency strategy: em retries (event-driven endpoints)
- Idempotency key provenance: server-generated em APIs internas, client-provided em APIs externas
- At-least-once: assumido + idempotent consumer
- Exception handling: mix (Result em domain, exceptions em infra)
- Compensation pattern: parcial em sagas
- Circuit breaker usage: external deps
- DLQ + retention: DLQ basica
- Functional purity: Functional Core Imperative Shell
- Workflow engine: nao (flows curtos)
- Saga orchestration: orchestrated quando aplicavel
- Property-based testing: casual

**Quando aplica:**
- Produto B2B mainstream
- SaaS com behavior nao-trivial
- Time 5-20 devs
- Multiple integration points

**Tradeoffs:**
- BDD investment proportional ao valor.
- Idempotency previne bugs em retries.
- Functional Core melhora testability.
- DLQ basica precisa de monitoring upgrade.

**Praticas:**
- Three Amigos Workshop em features criticas.
- Gherkin cenarios atualizados em CI.
- XState ou State Pattern em flows >4 estados.
- Idempotency keys client-provided em APIs externas (pattern Stripe).
- Result type em domain layer.

**Quando desviar:**
- Compliance pesado → Arquetipo C.
- Long-running flows → Arquetipo D.

---

### Arquetipo C — BDD Completo / Compliance-Heavy

**Combinacao base:**
- BDD coverage: sistemico + Living Documentation
- Cenario format: Gherkin executavel
- State machine formality: HSM Statecharts (Harel)
- Statechart visualization: vivo via Stately.ai
- State management pattern: CQRS + Event Sourcing
- Idempotency strategy: sistemica
- Idempotency key provenance: client-provided sistemico
- At-least-once + idempotent + dedup audited
- Exception handling: Result type sistemico (Railway Oriented)
- Compensation pattern: sistemica em sagas
- Circuit breaker usage: sistemico
- DLQ + retention: DLQ com monitoring + replay + alerting
- Functional purity: Effect Systems (typed effects)
- Side effect isolation: type-system tracked
- Workflow engine: long-running (Camunda + DMN)
- Saga orchestration: orchestrated + audited
- Causal ordering: vector clocks
- Property-based testing: sistemico para invariants

**Quando aplica:**
- Produto regulado (banking, healthcare, insurance)
- Compliance + audit trail obrigatorio
- Multi-team
- Long-running business processes

**Tradeoffs:**
- Compliance + auditability garantidos.
- Living Documentation = spec authoritative.
- Effect systems = invariants enforced em compile-time.
- Onboarding longo (semanas).
- Ceremony alta.

**Praticas:**
- BDD Living Documentation em CI.
- Statecharts visuais para review com compliance.
- Idempotency keys client-provided + audited.
- DLQ replay com authorization audit.
- Saga orchestration via Camunda + DMN tables.
- Property-based testing para invariants criticos.

**Quando desviar:**
- Investment desproporcional ao compliance need → reduzir para B.

---

### Arquetipo D — Long-Running Workflows / Process-Heavy

**Combinacao base:**
- BDD coverage: amostral
- State machine formality: HSM Statecharts
- Statechart visualization: vivo
- State management pattern: State em workflow engine
- Idempotency strategy: sistemica
- Compensation pattern: sistemica
- Workflow engine: Temporal ou Camunda
- Saga orchestration: orchestrated com timer + signals
- DLQ + retention: DLQ com replay automatizado
- Causal ordering: workflow-managed
- Functional purity: Functional Core Imperative Shell

**Quando aplica:**
- Long-running business processes (horas, dias, semanas)
- Approval workflows
- Multi-step processes com humanos in-the-loop
- Pipelines de processamento longo

**Tradeoffs:**
- Workflow engine cuida de state persistence + retry + compensation.
- Visibility alta (workflow history).
- Vendor lock-in moderado (Temporal, Camunda).
- Setup cost inicial.

**Praticas:**
- Temporal ou Camunda como single source of truth de workflow state.
- Activities idempotent.
- Compensation activities first-class.
- Timer + signal handling explicito.
- Workflow versioning estrategia clara.
- Saga orchestrated com retry policy explicita.

---

### Arquetipo E — Event-Driven Behavior (Event Sourcing + CQRS)

**Combinacao base:**
- BDD coverage: sistemico
- Cenario format: Gherkin + Given-When-Then com events
- State machine formality: state derivado de events
- State management pattern: Event Sourcing + CQRS
- Idempotency strategy: sistemica em consumers
- Idempotency key provenance: event ID
- At-least-once + idempotent consumer sistemico
- Exception handling: Result type sistemico
- Compensation pattern: compensating events
- DLQ + retention: DLQ basica + replay
- Saga orchestration: choreographed (events trigger events)
- Causal ordering: event sequence number + vector clocks

**Quando aplica:**
- Sistemas event-driven nativos (cross-reference lens-11)
- Audit trail mandatorio
- Replay capability necessaria
- Temporal queries necessarias

**Tradeoffs:**
- Audit trail nativo (events sao log).
- Replay = re-derive state.
- Temporal queries naturais.
- Eventual consistency boundaries devem ser claras.
- Event schema versioning critico (cross-reference lens-11).

**Praticas:**
- Event Sourcing com snapshot strategy.
- CQRS com read models projetados.
- Idempotency via event ID dedup.
- Compensating events nominados (no past tense).
- Saga choreographed quando flows sao naturais; orchestrated quando audit trail e mandatorio.

---

### Arquetipo F — AI-Native Behavior (LLM-Driven Flows)

**Combinacao base:**
- BDD coverage: amostral + eval suites
- Cenario format: Gherkin + AI eval criteria
- State machine formality: FSM com nodes que invocam LLM
- State management pattern: Conversation state + AI artifacts
- Idempotency strategy: sistemica (LLM calls expensive)
- Idempotency key provenance: prompt hash + context window hash
- Exception handling: Result type (LLM failures common)
- Compensation pattern: rollback de side effects post-LLM
- Circuit breaker usage: sistemico (LLM provider limits)
- DLQ + retention: para LLM failures
- Workflow engine: para multi-step AI flows
- Property-based testing: para eval criteria

**Quando aplica:**
- Produtos AI-native (chatbot, agent, RAG)
- LLM como step de workflow
- Eval-driven development

**Tradeoffs:**
- LLM failures sao expected, nao exceptional.
- Idempotency via prompt+context hash evita re-call expensive.
- Eval suites substituem unit tests parciais.
- Latency tail variavel exige timeout + circuit breaker.

**Praticas:**
- Cache idempotente para LLM calls.
- Eval suites em CI (LangChain Evals, Ragas, Promptfoo, DeepEval).
- Guardrails frameworks (NeMo Guardrails, Llama Guard, Constitutional AI).
- Circuit breaker em LLM provider.
- Fallback gracioso (degradation explicita).
- Compensation pattern para side effects post-LLM (se nao satisfaz eval).
- ReAct pattern para reasoning + acting cycle.
- Memory patterns (Short-Term, Long-Term, Episodic, Semantic).

---

### Arquetipo G — Choreographed Sagas (Event-First Distributed)

**Combinacao base:**
- BDD coverage: sistemico
- State machine formality: state derivado de events
- State management pattern: Event Sourcing + CQRS
- Idempotency strategy: sistemica em consumers (Event ID-based)
- Saga style: choreographed (events trigger events)
- Saga compensation: compensating events
- Workflow engine: nao (events trigger choreography)
- DLQ + retention: DLQ com replay automatizado
- Process Manager: nao (decentralized)
- Causal ordering: vector clocks + event sequence

**Quando aplica:**
- Event-first microservices
- Decentralized orchestration preferida
- Audit trail nativa via events
- Service autonomy alto

**Tradeoffs:**
- Decoupling alto entre services.
- Audit trail emerges dos events.
- Visibility difficult (no central orchestrator).
- Debug requires distributed tracing.
- Cycles em event chains podem emergir.

**Praticas:**
- Event Storming Design-Level para mapear choreography.
- Compensating events nominados explicitly.
- Distributed tracing mandatorio (OpenTelemetry).
- Event versioning critico.
- Cycle detection em event chains.

---

### Arquetipo H — Property-Based + FP Heavy

**Combinacao base:**
- BDD coverage: amostral
- Cenario format: Property-based specs
- State machine formality: Algebraic Data Types + sealed unions
- State management pattern: Immutable + functional
- Idempotency strategy: sistemica (pure functions)
- Exception handling: Result type sistemico (Wlaschin Railway)
- Side effects isolation: Effect Systems (Algebraic Effects, ZIO, Cats Effect)
- Property-based testing: sistemico (QuickCheck/Hypothesis/fast-check/ScalaCheck)
- Stateful property testing: para state machines
- Compensation pattern: pure functions (no side effects to compensate)

**Quando aplica:**
- Stack tipado e FP-friendly (Scala, F#, Haskell, OCaml, Rust)
- Time confortavel com FP
- Domain com invariants criticos
- Verification > examples

**Tradeoffs:**
- Invariants enforced em type system.
- Property-based catches edge cases.
- Shrinking minimiza counter-examples.
- Curva de aprendizado FP.
- Effect Systems adicionam complexidade.

**Praticas:**
- Make Illegal States Unrepresentable (Minsky).
- Algebraic Data Types canonicos.
- Property-based specs > example-based para invariants.
- Stateful Property Testing para state machines.
- Effect-tracked errors.

---

### Arquetipo I — Workflow Engine + Reactive

**Combinacao base:**
- BDD coverage: sistemico em business flows
- Cenario format: Gherkin + BPMN
- State machine formality: BPMN-based + reactive consumers
- State management pattern: Workflow engine + reactive streams
- Idempotency strategy: sistemica (workflow-managed)
- Exception handling: Result type + compensation
- Workflow engine: Camunda/Zeebe + reactive sidecar
- Saga orchestration: orchestrated via workflow engine
- Reactive: streams para data flow + workflow para coordination
- DMN tables: para decisions

**Quando aplica:**
- Business processes heavy + high throughput
- Stakeholders compreendem BPMN
- Reactive + workflow engine combinados

**Tradeoffs:**
- BPMN visibility para stakeholders.
- Reactive throughput para event processing.
- DMN tables para decision auditability.
- Operational complexity workflow engine + reactive stack.

**Praticas:**
- Workflow engine como orchestrator.
- Reactive streams entre workflow steps.
- DMN tables per decision criticidade.
- Compensation via workflow engine.

---

## Anti-padroes cruzados

### BDD-Implementation mismatch

- **BDD escrito sem executar em CI.** Vira documentation stale.
- **Gherkin acoplado a UI selectors.** Cenarios quebram em UI change. Pertence a integration layer.
- **Cenarios CRUD-trivial.** "Given user, When click, Then redirect" sem invariant real.

### State-Idempotency mismatch

- **State machine implicita + retries.** Race conditions + state drift.
- **Idempotency claim sem dedup verification.** False sense of security.
- **Idempotency key sem TTL.** Storage explosion.

### Exception-Recovery mismatch

- **Exceptions para business errors + claim de Result type.** Inconsistencia.
- **DLQ sem monitoring.** Failures invisible.
- **Compensation parcial.** State inconsistente em failure.

### Side-effect-Test mismatch

- **God function misturando pure + IO.** Untestable.
- **Side effects em getters.** Surprise behavior.

### Workflow-Architecture mismatch

- **Long-running flow em HTTP controller.** Timeout + lost state.
- **State em memoria entre HTTP calls.** Lost em restart.
- **Workflow engine para flow curto trivial.** Overkill.

### Saga-Compensation mismatch

- **Saga sem compensation defined.** Failure = inconsistent state.
- **Choreographed saga em flow que requer audit trail.** Audit difficult.
- **Orchestrated saga em flow simples 2 passos.** Overkill.
- **Saga sem recovery log.** Crash = state inconsistente.
- **Cycles em choreographed sagas.** Infinite event loops.
- **Two-Phase Commit (2PC) em microservices.** Bloqueia.
- **Compensation strategy inconsistente (parcial backward + forward).** State inconsistente.

### Property-Based mismatch

- **Property-based sem Shrinking.** Counter-examples gigantes.
- **Stateful Property Testing claimed sem model.** Coverage incompleta.
- **Properties sem invariants reais.** Test theater.

### Reactive mismatch

- **Reactive sem backpressure strategy.** Memory explosion.
- **Cold/Hot streams confundidos.** Subscriber comportamento surpresa.
- **Reactive operators ad-hoc.** Code hard to read.
- **Actor Model em low-concurrency.** Overkill.

### AI behavior mismatch

- **LLM call sem cache idempotente.** Cost + latency.
- **Eval suites ausentes em production.** Quality drift.
- **Guardrails ausentes em LLM output.** Unsafe.
- **Memory pattern unico sem distincao.** Lacks granularity.
- **Tool Use sem schema validation.** Hallucinated tool calls.

### Distributed tracing mismatch

- **Sagas distribuidas sem distributed tracing.** Debug impossivel.
- **Correlation IDs ausentes.** Tracing impossivel.

### Causal-Distributed mismatch

- **Distributed system sem causal awareness.** Anomalias em production.
- **Vector clocks em system local.** Overkill.

### AI-Idempotency mismatch

- **LLM call sem cache idempotente.** Cost explosion + latency.
- **Eval suites ausentes em production AI flows.** Quality drift.

---

## Heuristicas de calibracao

### BDD calibracao

- **BDD em features com business value visible.**
- **Three Amigos > engineering-only.**
- **Living documentation que nao executa = stale.**

### State machines

- **>4 estados → state machine explicita.**
- **>10 estados → hierarchical.**
- **Visual statechart para review com stakeholders.**

### Idempotency

- **Mandatoria em event-driven.**
- **TTL explicita.**
- **Client-provided key em APIs externas.**

### Exception handling

- **Result type > exceptions para business errors.**
- **Exceptions para programming errors (assert, panic).**
- **DLQ com monitoring + alerting + replay.**

### Side effects

- **Functional Core Imperative Shell.**
- **Side effects isolados em adapters.**
- **Effect system enforces invariants.**

### Workflow

- **Long-running → workflow engine.**
- **Engine overkill em flow curto.**
- **BPMN para stakeholders.**

### Sagas

- **Choreographed = decoupled mas audit difficult.**
- **Orchestrated = audit trail mas single point of orchestration.**

### Causal

- **Vector clocks quando causal ordering importa.**
- **Lamport clocks em ordering total ja distribuido.**

---

## Regras de combinacao invalida (R1-R10)

### R1 — At-least-once delivery + Idempotency ausente
- **Padrao:** `delivery_guarantee == "at_least_once" AND idempotency_strategy == "nao"`
- **Acao:** PAUSAR. Sem idempotency, retries quebram. Mandatorio.

### R2 — Long-running flow em HTTP controller
- **Padrao:** `flow_duration > "5_minutos" AND workflow_engine == "nao"`
- **Acao:** PAUSAR. Timeout + lost state.

### R3 — Saga sem compensation
- **Padrao:** `saga_pattern == true AND compensation == "nao"`
- **Acao:** PAUSAR. Failure = inconsistent state.

### R4 — State machine implicita + flow complexo
- **Padrao:** `state_count > 4 AND state_machine_formality == "implicito"`
- **Acao:** AVISAR. State Hell risk.

### R5 — Idempotency key sem TTL
- **Padrao:** `idempotency_key == true AND ttl == "forever"`
- **Acao:** AVISAR. Storage explosion.

### R6 — BDD claimed sem executar em CI
- **Padrao:** `bdd_coverage != "nenhum" AND living_documentation_in_ci == false`
- **Acao:** AVISAR. Stale documentation risk.

### R7 — Compensation parcial
- **Padrao:** `compensation_pattern == "parcial" AND saga_used == true`
- **Acao:** AVISAR. State inconsistente em failure.

### R8 — Exceptions para business errors + Result type claimed
- **Padrao:** `exception_for_business == true AND result_type_claimed == true`
- **Acao:** AVISAR. Inconsistencia de pattern.

### R9 — DLQ sem monitoring
- **Padrao:** `dlq_used == true AND monitoring == false`
- **Acao:** AVISAR. Failures invisible.

### R10 — Choreographed saga + audit trail mandatorio
- **Padrao:** `saga_orchestration == "choreographed" AND audit_trail == "mandatorio"`
- **Acao:** AVISAR. Audit difficult com choreographed.

### R11 — Two-Phase Commit (2PC) em microservices
- **Padrao:** `microservices == true AND 2pc_used == true`
- **Acao:** PAUSAR. 2PC bloqueia. Use sagas.

### R12 — Effect System claimed sem type-tracked errors
- **Padrao:** `effect_system_claim == true AND effect_tracking_in_types == false`
- **Acao:** AVISAR. Effect system requires type-tracking.

### R13 — Reactive sem backpressure strategy
- **Padrao:** `reactive_streams == true AND backpressure_strategy == "ad_hoc"`
- **Acao:** PAUSAR. Memory explosion risk.

### R14 — LLM call sem cache idempotente
- **Padrao:** `ai_native == true AND llm_idempotency_cache == false`
- **Acao:** PAUSAR. Cost + latency.

### R15 — Eval suites ausentes em production AI flow
- **Padrao:** `ai_production == true AND eval_suites == false`
- **Acao:** PAUSAR. Quality drift inevitavel.

### R16 — Guardrails ausentes em LLM flow
- **Padrao:** `ai_production == true AND guardrails == false`
- **Acao:** AVISAR. Output unsafe risk.

### R17 — Cycle detected em choreographed sagas
- **Padrao:** `saga_style == "choreographed" AND cycle_detected == true`
- **Acao:** PAUSAR. Infinite event loop.

### R18 — State machine implicita + production
- **Padrao:** `state_machine_formality == "implicito" AND production == true AND state_count > 4`
- **Acao:** AVISAR. State Hell silent.

### R19 — Distributed tracing ausente em sagas distribuidas
- **Padrao:** `saga_style != "nao" AND distributed_tracing == false`
- **Acao:** PAUSAR. Debug impossivel.

### R20 — Compensation strategy inconsistente (parcial backward + parcial forward)
- **Padrao:** `compensation_strategies includes ["backward", "forward"] AND consistency == "mixto"`
- **Acao:** AVISAR. State inconsistente em failure.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-04-behavior/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 4)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-04/`
- **Agente da lente:** `agents/modeling/wave-2/lens-04-behavior.md`
- **Protocolo do portal:** `_core/MODELING_PORTAL/README.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial. |
| 1.1.0 | 2026-05-28 | Re-materializacao com riqueza completa (axis-cross 22kB+). 6 arquetipos (A=Ad-Hoc CRUD, B=BDD Pragmatico Mainstream, C=BDD Completo Compliance-Heavy, D=Long-Running Workflows, E=Event-Driven CQRS+ES, F=AI-Native LLM-Driven Flows) cada um com combinacao base + quando aplica + tradeoffs + praticas + quando desviar. 18 anti-padroes cruzados em 8 categorias. 8 categorias heuristicas. 10 regras invalidas R1-R10. |
