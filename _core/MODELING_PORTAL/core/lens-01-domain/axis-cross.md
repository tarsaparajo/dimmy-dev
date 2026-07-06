---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 1
lens_slug: "domain"
lens_name: "Modelagem de Dominio"
wave: 2
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 01: Modelagem de Dominio

**Tipo:** Documento canonico de lente — eixos de decisao cruzados, arquetipos canonicos, anti-padroes cruzados, regras invalidas.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-01-domain/taxonomy.md`.

## Filosofia

Os **eixos de decisao** em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 1) sao **opcoes ortogonais**. Os arquetipos abaixo representam **combinacoes coerentes** observadas em sistemas reais. Decisoes nao sao tomadas em isolamento — a combinacao de **profundidade DDD + boundary discipline + ubiquitous language enforcement + tactical patterns + context map maturity** produz invariantes proprias que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Profundidade DDD** | leve / pragmatico / completo |
| **Discovery technique** | nenhum / Event Storming / Domain Storytelling / Example Mapping / mix |
| **Subdomain classification** | nao classificado / Core/Supporting/Generic |
| **Ubiquitous language enforcement** | implicito / glossario / linter |
| **Aggregate size** | grande / medio / pequeno (1-2 entities) |
| **Aggregate Root rule** | implicito / explicito documentado / linter-enforced |
| **Value Object usage** | minimo (so basicos) / extenso / sistemico |
| **Domain Service vs Application Service** | confundidos / separados |
| **Specifications usage** | nao / casuais / composicionais sistemicas |
| **Context Map maturity** | implicito / desenhado one-shot / mantido vivo |
| **Context integration patterns** | ad-hoc / Shared Kernel / Customer-Supplier / ACL / OHS / Published Language |
| **Inverse Conway Maneuver** | nao aplicado / aplicado parcialmente / consciente sistemico |
| **Team Topology alignment** | desalinhado / parcial / Stream-aligned per BC |
| **Evolution strategy** | big bang refactor / continuous refactoring / Strangler Fig |
| **Discovery cadence** | one-shot inicial / quarterly / continuous |
| **Modeling collaboration** | engineering-only / mixed workshop / business-led |
| **DSL usage** | nenhuma / embedded / external com LSP |
| **Repository Pattern** | Generic anti / Per-aggregate / Read Model separate / Async / Reactive |
| **Factory Pattern** | Constructor only / Static Factory Method / Builder / Abstract Factory |
| **Adocao de DDD** | integral / leve apenas onde justifica / sem DDD para CRUD-simples |
| **Granularidade de bounded contexts** | poucos coarse-grained / muitos fine-grained / por dominio de negocio / por capability |
| **Padrao de relacionamento entre contextos** | shared kernel / customer-supplier / conformist / partnership / anti-corruption layer obrigatorio em todas as fronteiras |
| **Tecnica de descoberta predominante** | Event Storming colaborativo / Domain Storytelling / analise de documentacao / engenharia reversa via T2M (liga com Lente 10) / Example Mapping (v1.13.0+) / Bounded Context Canvas (v1.13.0+) |
| **Materializacao da linguagem ubiqua** | glossario vivo / convencao de nomenclatura imposta por linter / DSL formal por contexto (liga com Lente 10) |
| **Estrategia de evolucao do modelo** | refatoracao continua / versionamento explicito / branching de contexto durante migracao / Strangler Fig pattern (v1.13.0+) |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Aggregate sizing strategy (v1.13.0+)** | aggregates grandes (multi-entity) / Vernon heuristic (1-2 entities tipico) / single-entity strict + eventual consistency cross-aggregate |
| **EventStorming variant (v1.13.0+)** | nao usa ES / Big Picture apenas / + Process Modeling / + Design-Level com aggregates |
| **Conway's Law posture (v1.13.0+)** | ignorada / reconhecida ad-hoc / Inverse Conway Maneuver deliberada / Team Topologies aligned (lens-27) |
| **Subdomain investment strategy (v1.13.0+)** | sem classification / Core/Supporting/Generic informal / + Core Domain Charts + budget aligned per category |
| **Aggregate Composition (v1.13.0+)** | Embedded / Referenced (by ID) / Tree (hierarchical) / Network (lateral references mediated by Domain Service) |
| **Aggregate Identifier Strategy (v1.13.0+)** | UUID v4 (random) / Snowflake ID (Twitter) / KSUID / ULID / Database sequence / Composite ID / Sequence |
| **Repository Pattern variant (v1.13.0+)** | Generic anti-pattern / Per-aggregate canonical / Read Model separate (CQRS) / Async / Reactive |
| **Factory Pattern variant (v1.13.0+)** | Constructor only / Static Factory Method (named constructor) / Builder pattern (step-by-step) / Abstract Factory (family) / Domain Factory |
| **Specification usage style (v1.13.0+)** | Validation only (boolean check) / Query (translatable SQL) / Composite (AND/OR/NOT) / Parametrized / Linq-translatable |
| **Domain Event style (v1.13.0+)** | Notification Event (read original) / Event-Carried State Transfer (full state) / Mixto |
| **Domain Event versioning (v1.13.0+)** | Sem versionamento / Semver per event type / Upcasting strategy (in-place vs lazy migration) |
| **Process Manager adoption (v1.13.0+)** | nao / em sagas longas / sistemico em domain processes / sistemico |
| **DDD em ES + CQRS (v1.13.0+)** | nao / read models separados / Event Sourcing sistemico com aggregate event stream / Event Sourcing sistemico |
| **DDD em Multi-Tenant (v1.13.0+)** | tenant_id em aggregate / aggregate per tenant / hybrid |
| **DDD em AI-Native (v1.13.0+)** | nao aplicavel / contexts AI identificados (Conversation/Agent/Prompt/Embedding) / contexts AI canonizados + ACL com LLM provider / contexts AI canonizados |
| **Reactive DDD (v1.13.0+)** | nao / parcial em hot paths / sistemico (Akka/Vert.x/Reactor) |
| **Object Calisthenics (v1.13.0+)** | nao / opt-in / sistemico (9 rules Jeff Bay) |
| **Workflow Engine + DDD (v1.13.0+)** | nao / opt-in / sistemico (Camunda/Zeebe + BPMN + DMN) |
| **T2M Tool (v1.13.0+)** | nenhum / JArchitect / Structure101 / Lattix / CodeScene / NDepend / LLM-assisted Claude/ChatGPT |
| **T2M Pattern (v1.13.0+)** | nao usado / Extract→Cluster→Validate→Materialize→Strangle canonical |
| **Event Storming Variant primaria (v1.13.0+)** | nao usa / Big Picture / Process Modeling / Design-Level / Software Design ES (Vernon) |
| **Event Storming workshop steps (v1.13.0+)** | ad-hoc / 9-step canonical Brandolini (Chaotic Exploration → Walkthrough) |
| **Legacy Refactoring approach (v1.13.0+)** | ad-hoc / Working Effectively (Feathers) / Mikado Method (Brolund-Ellnestam) / Boy Scout Rule (Martin) / Refactoring Catalog (Fowler) / Characterization Tests (Feathers) |
| **Hotspot Resolution Protocol (v1.13.0+)** | ad-hoc / Brandolini orange post-it parking + owner+due-date |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos (combinacoes coerentes)

### Arquetipo A — DDD Leve / CRUD Pragmatico

**Combinacao base:**
- Profundidade DDD: leve
- Discovery: nenhum ou Example Mapping casual
- Subdomain classification: nao classificado
- Ubiquitous language enforcement: implicito
- Aggregate size: grande aceito
- Aggregate Root rule: implicito
- Value Object usage: minimo (primitives aceitos)
- Domain Service vs Application Service: confundidos
- Specifications: nao
- Context Map maturity: implicito
- Context integration patterns: ad-hoc
- Inverse Conway: nao aplicado
- Evolution strategy: ad-hoc

**Quando aplica:**
- Produto CRUD-simples
- Dominio commodity (Generic subdomain)
- Time pequeno (1-3 devs)
- MVP early stage, validar product-market fit

**Tradeoffs:**
- Velocity inicial alta. Setup ceremony zero. Tempo focado em delivery.
- Onboarding trivial — sem vocabulario especializado.
- Refactoring caro quando dominio crescer.
- Traducao silenciosa entre termos → bugs por interpretacao divergente.
- Anemic domain model emerge naturalmente. Logica spalha em controllers.

**Praticas recomendadas:**
- Aceitar anemic model sem culpa em CRUD-simples.
- Manter pasta `domain/` separada mesmo que magra — facilita refactor depois.
- Glossario informal (Notion page) para termos centrais.
- Sem aggregate roots formais; consistency via transactions diretas.

**Quando desviar:**
- Briefing menciona "regras complexas", "logica de negocio elaborada" → Arquetipo B ou C.
- Time cresce >5 devs → necessario subir investment em DDD.

---

### Arquetipo B — DDD Pragmatico / Mainstream

**Combinacao base:**
- Profundidade DDD: pragmatico
- Discovery: Event Storming Big Picture inicial + Example Mapping para regras complexas
- Subdomain classification: Core/Supporting/Generic identificado
- Ubiquitous language enforcement: glossario vivo per BC
- Aggregate size: medio
- Aggregate Root rule: explicito documentado
- Value Object usage: extenso (Money, Email, Address)
- Domain Service vs Application Service: separados
- Specifications: casuais (regras complexas)
- Context Map maturity: desenhado e revisado quarterly
- Context integration patterns: ACL em fronteira externa + Customer-Supplier interno
- Inverse Conway: aplicado parcialmente
- Team Topology alignment: parcial
- Evolution strategy: continuous refactoring

**Quando aplica:**
- Produto B2B mainstream
- SaaS com dominio nao-trivial
- Time 5-20 devs
- 2-5 bounded contexts

**Tradeoffs:**
- Investment proporcional a complexidade. Sem overkill.
- Vocabulario emerge naturalmente. Time alinhado.
- ACL protege contra vendor changes.
- Discovery cadence quarterly exige disciplina.
- Ubiquitous language enforcement manual — drift sem linter.

**Praticas recomendadas:**
- Event Storming Big Picture trimestral.
- Bounded Context Canvas per context (atualizado quarterly).
- Living glossary per BC (Notion/Confluence).
- ACL em integracao com vendor externo (Stripe, SendGrid).
- Aggregate Root explicito (controller chama Root, nao entities aninhadas).
- Value Objects para conceitos com regras (Money, Email).

**Quando desviar:**
- Dominio explode em complexidade → Arquetipo C (DDD Completo).
- Multiple teams → necessario formalizar Team Topology + Inverse Conway.

---

### Arquetipo C — DDD Completo / Strategic + Tactical Full

**Combinacao base:**
- Profundidade DDD: completo
- Discovery: Big Picture + Process Modeling + Design-Level Event Storming + Domain Storytelling
- Subdomain classification: rigorosa com Core Domain Chart + investment alignment
- Ubiquitous language enforcement: linter automatizado
- Aggregate size: pequeno (1-2 entities) consistente
- Aggregate Root rule: linter-enforced
- Value Object usage: sistemico (zero primitive obsession)
- Domain Service vs Application Service: separacao clara + naming convention
- Specifications: composicionais sistemicas
- Context Map maturity: mantido vivo + atualizado continuamente
- Context integration patterns: ACL + OHS + Published Language explicitos
- Inverse Conway: consciente e sistemico
- Team Topology alignment: Stream-aligned team per BC
- Evolution strategy: Strangler Fig para refactoring grandes + Context Versioning
- Discovery cadence: continuous (Event Storming sessions monthly)
- Modeling collaboration: business-led com engineering canonization
- DSL usage: embedded ou external com LSP

**Quando aplica:**
- Produto Core Domain (diferencial competitivo)
- Sistemas large-scale (>20 devs, multiple teams)
- Multiple bounded contexts (5+)
- Dominio complexo (financeiro, healthcare, logistica)
- Compliance + auditoria + dominio regulado

**Tradeoffs:**
- Maximum investment em area de maximum return.
- Vocabulario rigoroso + linter previne drift.
- ACL em todas fronteiras = blast radius minimo a vendor changes.
- Conway alignment intencional = teams produzem architecture target.
- Ceremony e setup cost alto.
- Onboarding longo (semanas) — vocabulario especializado.
- DSL custom adiciona maintenance burden.

**Praticas recomendadas:**
- Event Storming continuous (sessions monthly).
- Bounded Context Canvas vivo per BC.
- ESLint custom rules + AST checks para ubiquitous language.
- Aggregate size linter (deny aggregates with >2 entities).
- Specifications composicionais sistematicas.
- ACL em todas fronteiras (vendor + cross-context).
- Stream-aligned team per BC (Team Topologies).
- Inverse Conway Maneuver consciente em reorgs.
- Strangler Fig para refactoring grandes.
- Context Versioning explicito.

**Quando desviar:**
- Investment desproporcional ao valor estrategico → reduzir para Arquetipo B.
- Time nao maturo para DDD pesado → comecar com B e evoluir.

---

### Arquetipo D — Functional Domain Modeling

**Combinacao base:**
- Profundidade DDD: pragmatico mas typed
- Discovery: Event Storming + types-as-design
- Subdomain classification: Core/Supporting/Generic
- Ubiquitous language enforcement: type system enforced
- Aggregate size: pequeno (immutable)
- Value Object usage: sistemico (types)
- Domain Service vs Application Service: pure functions vs effectful functions
- Specifications: composicionais via types
- Context Map maturity: types em fronteira (compile-time enforcement)
- Inverse Conway: aplicado
- Evolution strategy: refactoring guiado por compiler

**Quando aplica:**
- Stack tipado (TypeScript, Rust, F#, Kotlin, Scala, Haskell)
- Time confortavel com FP
- Dominio com regras complexas que beneficiam de type safety

**Tradeoffs:**
- Type system enforces invariants em compile-time.
- Refactoring guiado por compiler — confianca alta.
- Algebraic data types + pattern matching expressam dominio.
- Curva de aprendizado para times nao-FP.
- Vocabulario depende de comprehension de types.

**Praticas recomendadas:**
- Make Illegal States Unrepresentable (Yaron Minsky).
- Discriminated unions / Algebraic data types.
- Phantom types para invariants.
- Pure domain core + effectful application layer.
- Property-based testing para invariants.

**Referencia:** Scott Wlaschin — "Domain Modeling Made Functional".

---

### Arquetipo E — AI-Native Domain (LLM-Enhanced)

**Combinacao base:**
- Profundidade DDD: pragmatico
- Discovery: Event Storming + LLM-assisted exploration
- Subdomain classification: Core (modelo IA) + Supporting (orquestracao) + Generic (infra)
- Ubiquitous language enforcement: glossario vivo + LLM checks
- Aggregate size: medio (containing AI artifacts: prompts, embeddings, contexts)
- Aggregate Root rule: explicito (Document/Conversation/Agent)
- Value Object usage: extenso (Prompt, Embedding, Token, ContextWindow)
- Domain Service vs Application Service: separados + AI invocation orchestration
- Specifications: composicionais (eval criteria)
- Context Map: ACL com modelo provider (OpenAI, Anthropic) sistemico
- Inverse Conway: aplicado (AI team vs domain team)
- Evolution strategy: continuous (modelo upgrades constantes)

**Quando aplica:**
- Produto AI-native (chatbot, agent, RAG, vertical AI)
- LLMs como componente do dominio (nao so feature)
- Ciclo de evolucao rapida (modelos atualizam frequentemente)

**Tradeoffs:**
- Vocabulario AI-specific (Prompt, Embedding, RAG, Agent) emerge limpo.
- ACL com provider isola vendor-lock.
- Specifications encodam eval criteria.
- Aggregate size tensiona com AI artifacts grandes (embeddings).
- Context Window como first-class concept ainda emergente — vocabulario nao estabilizado.

**Praticas recomendadas:**
- Vocabulario AI canonizado (Prompt, ContextWindow, Embedding, Token, Vector, Eval).
- ACL com OpenAI/Anthropic SDK sistemica.
- Domain events: PromptExecuted, EvalCompleted, FeedbackReceived.
- Specifications para eval criteria composicionais.

---

### Arquetipo F — Legacy Modernization / Strangler Fig

**Combinacao base:**
- Profundidade DDD: heterogenea (legacy = leve / new BCs = completo)
- Discovery: Event Storming archeology (do legacy) + Big Picture (do target)
- Subdomain classification: identificada para target architecture
- Ubiquitous language enforcement: glossario emerge per BC novo
- Aggregate size: legacy = grande / new BCs = pequeno
- Context Map maturity: ACL massivo entre legacy e new BCs
- Context integration patterns: ACL + Anti-Corruption Layer em todas fronteiras com legacy
- Evolution strategy: Strangler Fig + Branch by Abstraction
- Discovery cadence: continuous (descoberta progressiva)

**Quando aplica:**
- Modernizacao de sistema legacy
- Reescrita gradual
- Big Ball of Mud sendo strangled

**Tradeoffs:**
- Strangler Fig reduz risk de big-bang rewrite.
- ACL massivo isola new BCs de legacy.
- Aprendizado progressivo do dominio.
- Estado intermediario complexo (legacy + new coexistindo).
- ACL maintenance burden alto durante migration.
- Migration pode estender por anos.

**Praticas recomendadas:**
- Event Storming archeology — entender legacy antes de strangle.
- ACL entre cada new BC e legacy.
- Branch by Abstraction (Jez Humble) para refactoring incremental.
- Feature toggles para gradual rollout.
- Context Versioning explicito.
- Snapshot tests do legacy comportamento.
- Strangler Fig em rotas (router-based) ou em data (CDC-based).

**Referencia:** Martin Fowler — "StranglerFigApplication" pattern.

---

### Arquetipo G — Event-Driven Domain (Event-First)

**Combinacao base:**
- Profundidade DDD: pragmatico ou completo
- Discovery: Event Storming Design-Level (com aggregates + commands + invariants)
- Subdomain classification: identificada
- Ubiquitous language enforcement: glossario vivo + linter
- Aggregate size: pequeno
- Value Object usage: extenso
- Specifications: composicionais
- Context Map maturity: vivo + Open Host Service via events
- Context integration patterns: OHS + Published Language (event schemas) + ACL
- Inverse Conway: aplicado
- Evolution strategy: continuous + Event Versioning

**Quando aplica:**
- Sistemas event-driven nativos (cross-reference lens-11)
- Microservices com event-first integration
- CQRS + Event Sourcing arquitetura

**Tradeoffs:**
- Domain events sao first-class.
- Open Host Service via events bem definido.
- Context decoupling alto.
- Event versioning critico (cross-reference lens-11).
- Eventual consistency boundaries devem ser claras.

**Praticas recomendadas:**
- Event Storming Design-Level com aggregates explicitos.
- Domain events com naming convention rigorosa (past tense + bounded context prefix).
- Event schemas em Published Language (JSON Schema, Avro, ProtoBuf).
- Event Versioning explicito (semver per event).
- Outbox pattern (cross-reference lens-11).
- ACL em consumers que conformam OR Published Language entre BCs.

---

### Arquetipo H — DDD + Microservices Reactive

**Combinacao base:**
- Profundidade DDD: completo
- Discovery: Big Picture + Design-Level Event Storming
- Subdomain classification: rigorosa
- Ubiquitous language enforcement: linter + Service Mesh observability
- Aggregate size: pequeno + immutable
- Aggregate Composition: Referenced (by ID, cross-service)
- Aggregate Identifier Strategy: UUID v7 + Snowflake (per service)
- Value Object usage: sistemico
- Specifications: composicionais
- Context Map maturity: vivo + Service Mesh
- Context integration patterns: ACL + OHS + Published Language sistemico
- Reactive DDD: sistemico (Akka, Vert.x, Reactor)
- Inverse Conway: consciente
- Team Topology: Stream-aligned team per BC + Platform team
- Evolution strategy: Strangler Fig + Context Versioning
- Process Manager: sistemico em sagas

**Quando aplica:**
- Microservices reactive (async + non-blocking)
- High-throughput
- Time 30+ devs multi-team
- Domain complexity high

**Tradeoffs:**
- Reactive DDD reduces blocking.
- Service Mesh adds observability + mTLS.
- Process Manager handles long-running sagas.
- Operational complexity alta.
- Onboarding longo (reactive + DDD).

**Praticas:**
- Event Storming Design-Level com Process Managers explicitos.
- Akka Actors per Aggregate (atomic per actor).
- Aggregate event stream per aggregate.
- Service Mesh (Istio/Linkerd) sistemica.
- ACL com OHS publicado per BC.

---

### Arquetipo I — DDD + Workflow-First (BPMN-Heavy)

**Combinacao base:**
- Profundidade DDD: pragmatico
- Discovery: Process Modeling Event Storming + BPMN modeling
- Subdomain classification: Core / Supporting / Generic identificada
- Ubiquitous language enforcement: glossario + BPMN labels alinhados
- Aggregate size: medio (workflow state)
- Value Object usage: extenso
- Specifications: declaradas via DMN tables
- Context Map maturity: vivo
- Workflow Engine: Camunda OR Zeebe (cross-reference lens-13)
- Process Manager: workflow engine-managed
- DMN tables: sistemicas para decision logic
- Evolution strategy: continuous

**Quando aplica:**
- Business processes heavy (approval workflows, multi-step procedures)
- Stakeholders compreendem BPMN
- Time mixed (devs + business analysts)
- Compliance + audit trail mandatory

**Tradeoffs:**
- BPMN diagrams = stakeholders alinhados.
- DMN tables = decision logic auditable.
- Workflow engine = state persistence + retry.
- Vendor lock-in moderado (Camunda OR Zeebe).
- Process Manager via workflow engine, nao codigo proprio.

**Praticas:**
- Process Modeling Event Storming + BPMN modeling alinhados.
- DMN tables per decision criticality.
- Aggregate boundaries seguem workflow boundaries.
- ACL em workflow engine API.

---

## Anti-padroes cruzados (combinacoes invalidas)

### Strategic-Tactical mismatch

- **Core domain com DDD leve.** Underinvestimento em area diferencial. Sintoma: dominio sai do controle conforme escalar.
- **Generic subdomain com DDD completo.** Sobreinvestimento em commodity. Sintoma: time gasta semanas modelando processo de envio de email que deveria comprar SendGrid.
- **Subdomain classification ausente + multiple teams.** Time aloca capital igual em todos features. Sem orientacao estrategica.

### Boundary-Language mismatch

- **Bounded contexts identificados sem ubiquitous language propria.** Diagramas vazios. Vocabulario flutua entre contexts.
- **Ubiquitous language enforcement sem bounded contexts identificados.** Vocabulario "geral" que tenta servir todos. Vira lowest common denominator + perde precisao.
- **Multiple BCs com vocabulario sobreposto sem ACL.** "Customer" em BC A != "Customer" em BC B, mas same word + same model = bugs.

### Aggregate-Transaction mismatch

- **Aggregate gigante (10+ entities) + claim de microservices.** Transaction lock em DB. Microservices ilusorios.
- **Multi-aggregate transaction + claim de scalability.** Scalability impossivel com transactions transversais.
- **Aggregate Root rule informal + multiple devs.** Bypass do Root via shortcut. Invariants quebram silenciosamente.

### Discovery-Implementation mismatch

- **Event Storming brilhante sem follow-through.** Workshop produtivo, output nao chega em codigo. Conhecimento se perde.
- **Discovery one-shot inicial + dominio evolucionario.** Modelo desatualizado em 6 meses.
- **Modeling em isolamento engineering-only.** Engineer modela; stakeholders nao reconhecem produto.

### Context Map-Integration mismatch

- **Context Map desenhado uma vez + relacionamentos evoluem.** Mapa irrelevante apos 6 meses.
- **Multiple BCs sem Context Map.** Big Ball of Mud emergente. Coupling implicito.
- **Vendor externo sem ACL.** Vendor model contamina dominio. Vendor change = refactor massivo.

### Team Topology-BC mismatch

- **Conway's Law ignorada.** Team boundaries != BC boundaries. Fricoes sistemicas.
- **Multiple teams em mesmo BC.** Vocabulario flutua. Ownership ambigua.
- **Multiple BCs em mesmo team.** Cognitive load alto. Quality cai.

### Evolution-Refactoring mismatch

- **Big bang refactoring de contexto + production usage.** Risk de regressao alto.
- **"Funcionou em prod, nao mexer" + dominio evoluindo.** Technical debt acumula.
- **Continuous refactoring sem invariants/tests.** Refactor quebra silenciosamente.

### CUPID-DDD mismatch

- **CUPID adoptado por evitar DDD ceremony + dominio complexo.** Underinvestimento mascarado.
- **DDD completo + dominio simples + time pequeno.** Sobreinvestimento.

### Aggregate Composition mismatch

- **Aggregate Network sem Domain Service mediating.** Coupling alto.
- **Aggregate Tree em estrutura nao-hierarchical.** Forced hierarchy.
- **Cross-aggregate object reference (vs ID).** Vernon anti-pattern.

### Repository-Factory mismatch

- **Generic Repository (sem domain language).** Vira DAO disfarçado.
- **Factory ausente em construcao complexa.** Anemic Aggregate Root + scattered new() calls.
- **Repository com queries complexas retornando DTOs.** Read model leak.

### Domain Event mismatch

- **Domain Events mutaveis.** Events sao facts, never edit.
- **Domain Events sem versionamento.** Breaking changes silenciosos em consumers.
- **Notification Event + consumer needs full state.** N+1 round-trips.

### Process Manager mismatch

- **Long-running saga em controller HTTP.** Timeout + lost state.
- **Process Manager ausente em saga >3 steps.** State management ad-hoc.

### Event Sourcing + DDD mismatch

- **Event Sourcing sem aggregate event stream per aggregate.** Replay inconsistente.
- **Event Sourcing claimed sem Snapshot strategy.** Replay explode.
- **Mutable events em Event Sourced aggregate.** Catastrofico.

### Multi-Tenant + DDD mismatch

- **Tenant como dimension sem isolation strategy.** Data leak risk.
- **Aggregate per tenant em SaaS B2B mainstream.** Operational explosion.
- **Tenant-specific subclasses sem behavior real diverging.** Premature generalization.

### AI-Native + DDD mismatch

- **AI bounded contexts ausentes em AI-Native product.** Vocabulario flutuante.
- **Sem ACL com LLM provider.** Vendor lock-in.
- **Conversation aggregate gigante.** State persistence problem.

### Reactive DDD mismatch

- **Reactive claimed sem immutable aggregates.** Race conditions.
- **Reactive em hot paths sem stack maturity.** Debugging hell.

### Workflow Engine + DDD mismatch

- **Workflow engine usado para tudo (incluindo flows curtos).** Overkill.
- **BPMN diagrams sem alignment com Aggregate boundaries.** Friction.

---

## Heuristicas de calibracao

### DDD investment proportional

- **Core domain merece DDD completo.** Diferencial competitivo justifica investment.
- **Supporting subdomain merece DDD pragmatico.** Suficiente para servir Core sem fricoes.
- **Generic subdomain merece DDD leve OR compra externa.** Commodity.

### Aggregate sizing

- **Aggregate pequeno > aggregate grande. Sempre.** Vernon heuristic. Cross-aggregate via eventual consistency.
- **Multi-aggregate transaction = design smell.** Eventual consistency cross-aggregate via events.
- **Aggregate Root como gatekeeper.** Toda mutacao via Root. Linter enforces.

### Vocabulary enforcement

- **Glossario implicito → drift garantido em 6 meses.**
- **Glossario vivo + linter → vocabulario estavel.**
- **Vocabulario emerge de stakeholders, nao engineering.** Engineering canoniza.

### ACL investment

- **ACL em fronteira com vendor = paga dividendos quando vendor muda.**
- **ACL em todas fronteiras BC = paga dividendos quando BC evolui.**
- **ACL ausente em fronteira critica = vendor lock-in.**

### Conway

- **Conway's Law e bidirecional.** Architecture forma teams; teams formam architecture.
- **Inverse Conway = aplicar conscientemente.** Desenhar team para target architecture.
- **Stream-aligned team per BC tipicamente.**

### Evolution

- **Continuous refactoring > big bang. Sempre.**
- **Strangler Fig para refactoring grandes.** Reduz risk.
- **Context Versioning explicito.** Sem versionamento, breaking changes silenciosos.

### Discovery cadence

- **One-shot discovery + dominio evolucionario = modelo desatualizado em 6 meses.**
- **Continuous discovery + commitment time = vocabulario estavel.**
- **Discovery sem stakeholders = output desconectado.**

---

## Regras de combinacao invalida (R1-R10)

Estas regras representam **combinacoes que o agente da lente DEVE detectar e bloquear/avisar**:

### R1 — Core domain com DDD leve
- **Padrao:** `core_domain_identified == true AND ddd_depth == "leve"`
- **Acao:** PAUSAR. Pedir confirmacao explicita ao operador. Core domain merece investment proportional ao strategic value.

### R2 — Generic subdomain com DDD completo
- **Padrao:** `generic_subdomain == true AND ddd_depth == "completo"`
- **Acao:** AVISAR. Sobreinvestimento provavel. Sugerir DDD leve OR compra externa.

### R3 — Aggregate gigante com microservices claim
- **Padrao:** `aggregate_size == "grande" AND architecture_style == "microservices"`
- **Acao:** PAUSAR. Microservices ilusorios com aggregates grandes.

### R4 — Multi-aggregate transaction
- **Padrao:** `transaction_spans_aggregates == true`
- **Acao:** PAUSAR. Sinal forte de design errado. Eventual consistency cross-aggregate.

### R5 — Bounded context sem ubiquitous language
- **Padrao:** `bc_identified == true AND ubiquitous_language_per_bc == false`
- **Acao:** AVISAR. Diagrama vazio. Vocabulario flutuara.

### R6 — Multiple BCs sem Context Map
- **Padrao:** `bc_count >= 2 AND context_map == "implicito"`
- **Acao:** AVISAR. Big Ball of Mud risk.

### R7 — Vendor externo sem ACL
- **Padrao:** `vendor_integration == true AND acl == false`
- **Acao:** PAUSAR. Vendor model contaminara dominio.

### R8 — Conway's Law ignorada
- **Padrao:** `team_count >= 2 AND team_bc_alignment == "desalinhado"`
- **Acao:** AVISAR. Fricoes sistemicas inevitaveis.

### R9 — Discovery one-shot em dominio evolucionario
- **Padrao:** `discovery_cadence == "one-shot" AND domain_evolution == "active"`
- **Acao:** AVISAR. Modelo desatualizado em 6 meses.

### R10 — Modeling engineering-only em dominio nao-trivial
- **Padrao:** `modeling_collaboration == "engineering-only" AND domain_complexity != "low"`
- **Acao:** AVISAR. Output desconectado da realidade.

### R11 — Big Ball of Mud detectado + aceito
- **Padrao:** `big_ball_of_mud_detected == true AND remediation_plan == "nao"`
- **Acao:** AVISAR. Refactoring inevitavel. Cost compound ao longo do tempo.

### R12 — Aggregate Anemic + complexity escalando
- **Padrao:** `anemic_aggregate_root == true AND domain_complexity == "escalating"`
- **Acao:** AVISAR. Refactor para rich aggregates antes que complexity explode.

### R13 — Strategic design ausente em multi-domain
- **Padrao:** `domain_count >= 3 AND subdomain_classification == "ausente"`
- **Acao:** PAUSAR. Investment proportional impossivel sem classification.

### R14 — Discovery one-shot em organizacao crescendo
- **Padrao:** `discovery_cadence == "one_shot" AND org_growth_rate == "high"`
- **Acao:** AVISAR. Modelo desatualizado em 6 meses.

### R15 — Cross-aggregate object reference (vs ID)
- **Padrao:** `cross_aggregate_object_reference == true`
- **Acao:** PAUSAR. Vernon anti-pattern. Forces transactional spanning.

### R16 — Generic Repository (sem domain language)
- **Padrao:** `repository_pattern == "generic" AND domain_complexity != "low"`
- **Acao:** AVISAR. Vira DAO disfarçado.

### R17 — Domain Service Bloat detectado
- **Padrao:** `domain_service_avg_loc > 200 AND entities_avg_methods < 5`
- **Acao:** AVISAR. Logica que deveria estar em entity vira service.

### R18 — Repository Leak (DTOs em write Repository)
- **Padrao:** `repository_returns_dtos == true`
- **Acao:** AVISAR. Use read models CQRS.

### R19 — Database-Driven OR UI-Driven Design
- **Padrao:** `design_drivers includes ["database_schema", "ui_mockups"] AND ddd_depth != "leve"`
- **Acao:** AVISAR. Modelo deve emergir do dominio.

### R20 — Aggregate Composition mismatch (Network sem Domain Service)
- **Padrao:** `aggregate_composition == "network" AND domain_service_mediating == false`
- **Acao:** AVISAR. Network references sem mediation = coupling alto.

---

## Referencias cruzadas

- **Taxonomy desta lente:** `_core/MODELING_PORTAL/core/lens-01-domain/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 1)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-01/`
- **Agente da lente:** `agents/modeling/wave-2/lens-01-domain.md`
- **Protocolo do portal:** `_core/MODELING_PORTAL/README.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial. |
| 1.1.0 | 2026-05-28 | Re-materializacao com riqueza completa (axis-cross 25-30kB). 7 arquetipos (A=DDD Leve/CRUD Pragmatico, B=DDD Pragmatico/Mainstream, C=DDD Completo/Strategic+Tactical Full, D=Functional Domain Modeling Wlaschin, E=AI-Native Domain, F=Legacy Modernization/Strangler Fig, G=Event-Driven Domain/Event-First) cada um com combinacao base + quando aplica + tradeoffs + praticas recomendadas + quando desviar. 21 anti-padroes cruzados em 7 categorias (Strategic-Tactical / Boundary-Language / Aggregate-Transaction / Discovery-Implementation / Context Map-Integration / Team Topology-BC / Evolution-Refactoring / CUPID-DDD). 7 categorias de heuristicas de calibracao. 10 regras invalidas R1-R10 com padrao + acao explicita. |
