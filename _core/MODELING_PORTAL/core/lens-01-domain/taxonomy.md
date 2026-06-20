---
type: lens_portal_taxonomy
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

# Portal Taxonomico — Lente 01: Modelagem de Dominio

**Tipo:** Documento canonico de lente — vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente.
**Consumidor primario:** agente `lens-01-domain` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-01-domain/axis-cross.md`.

---

## Filosofia

Esta lente modela **o nucleo semantico do negocio** — entidades, value objects, agregados, bounded contexts, linguagem ubiqua. E a lente que decide como o software representa o **dominio do problema** vs apenas **dominio tecnico**. Sem modelagem de dominio explicita, software acaba refletindo estrutura de banco OR estrutura de UI, nao a logica do negocio.

**Distincao fundamental:** lens-01 modela **conceitos do negocio + suas regras invariantes**, nao processos (lens-04) nem dados persistidos (lens-03) nem eventos operacionais (lens-11). Bounded contexts emergentes aqui sao input estrutural para lens-22 (Systems) e lens-14 (Coupling).

**Posicao na Pipeline:**
- **Onda:** 2 (Nucleo semantico do produto)
- **Predecessoras:** Lente 16 (Risks — restricoes que afetam dominio)
- **Sucessoras:** Lente 4 (Behavior), Lente 11 (Events), Lente 22 (Systems), Lente 14 (Coupling), Lente 27 (Teams), Lente 3 (Data)
- **Fase 2 pos-Stack Gate:** Nao — esta lente permanece agnostica de stack

---

## Metodos e frameworks aplicaveis

### DDD fundacional

- **Domain-Driven Design (Eric Evans, 2003 — "blue book").** Modelar dominio do negocio em codigo via linguagem ubiqua + bounded contexts + agregados + domain services. Fundacional.
- **Implementing Domain-Driven Design (Vaughn Vernon, 2013 — "red book").** Operacionalizacao pratica de DDD com exemplos modernos.
- **Domain-Driven Design Distilled (Vaughn Vernon, 2016).** Versao destilada para newcomers + sumario operacional.
- **Patterns, Principles, and Practices of Domain-Driven Design (Scott Millett & Nick Tune).** Aplicacao em produtos reais de varios dominios.
- **DDD Reference (Eric Evans, 2015).** Sumario oficial do "blue book" + atualizacoes ate 2015.
- **Learning Domain-Driven Design (Vlad Khononov, 2021).** DDD moderno com heuristicas para escolha de patterns + CRUD vs DDD heuristic + modeling business logic complexity.
- **What is Domain-Driven Design? (Vladik Khononov, 2019 — short report).** Sumario operacional 50 paginas para introducao rapida.
- **Domain Storytelling (Stefan Hofer, Henning Schwentner, 2021).** Livro completo de Domain Storytelling — workshops + pictogramas + integration com DDD.
- **Strategic Monoliths and Microservices (Vaughn Vernon, Tomasz Jaskula, 2021).** DDD aplicado a decisao monolith vs microservices.
- **Architecting Modern Java EE Applications (Sebastian Daschner).** DDD em ecossistema Java moderno.
- **Domain Modeling Made Functional (Scott Wlaschin, 2018).** DDD com F#/FP — types-as-design + make illegal states unrepresentable.

### Strategic Design (DDD estrategico)

- **Subdomain Classification (Evans).** Core domain (diferencial competitivo) / Supporting domain (necessario mas nao diferenciador) / Generic domain (commodity comprable). Investment differencial per categoria — Core merece engenharia propria; Generic merece compra; Supporting merece o suficiente para servir Core.
- **Bounded Context (Evans).** Fronteira semantica onde modelo e internamente consistente. Vocabulario canonico do DDD. Tres tipos de fronteira: linguistica (vocabulario consistente), organizacional (1 team owner), tecnica (1 deployable).
- **Context Map (Evans).** Mapeamento de relacionamentos entre bounded contexts com poder + comunicacao + traducao.
- **Big Picture EventStorming (Alberto Brandolini).** Workshop colaborativo macro — descobrir bounded contexts + hotspots de duvida + atores principais ao longo de timeline. Output completo: **eventos de negocio + comandos + atores + policies + read models + hotspots de duvida** ao longo de uma **linha do tempo** (timeline). Output alimenta lens-11 (Eventos), lens-22 (Sistemas via bounded contexts como subsistemas), lens-04 (Comportamento via policies), lens-20 (Governanca via ownership por contexto).

### Event Storming canonical elements

- **Domain Event** (laranja). Algo que aconteceu (past tense).
- **Command** (azul). Acao iniciada por ator.
- **Actor / Persona** (amarelo pequeno). Quem inicia ou e afetado.
- **Policy** (lavanda). Quando X acontece, faz Y.
- **External System** (rosa). Sistema externo que dispara ou recebe.
- **Read Model / View** (verde). Visao otimizada para leitura.
- **Aggregate** (amarelo grande). Entidade que aplica comando + emite evento.
- **Hotspot** (vermelho/laranja brilhante). Ponto de duvida ou conflict.
- **Pivotal Event** (laranja com borda). Evento que marca transicao de fase.
- **Bounded Context** (caixa pontilhada). Fronteira semantica emergente.
- **Opportunity** (verde lima). Ideia para futuro (vs status quo).

### Event Storming canonical workshop steps

1. **Chaotic Exploration.** Participantes spam post-its laranja com eventos. Sem ordem.
2. **Timeline Enforcement.** Organizar eventos esquerda-para-direita por tempo.
3. **Dependencies Identification.** Marcar dependencies entre eventos.
4. **Pivotal Events Identification.** Identificar eventos de transicao de fase.
5. **Bounded Context Emergence.** Cluster eventos por linguagem ubiqua + responsabilidade.
6. **Commands + Actors + Policies.** Adicionar elementos remanescentes.
7. **Hotspots Marking.** Marcar duvidas para resolution pos-workshop.
8. **Read Models.** Identificar visoes necessarias.
9. **Walkthrough.** Sequential walkthrough do timeline para verificar coerencia.

### Event Storming variants

- **Big Picture.** Macro discovery — todos eventos + actors + hotspots.
- **Process Modeling.** Foco em fluxo especifico — adiciona swimlanes.
- **Design-Level.** Profundo per aggregate — adiciona aggregates + commands + invariants.
- **Software Design ES.** Variante mais formal Vernon-style.
- **Process Modeling EventStorming.** Variante focada em fluxos especificos com swimlanes.
- **Design-Level EventStorming.** Variante mais profunda com aggregates + commands + invariants modelados.
- **Domain Storytelling (Stefan Hofer, Henning Schwentner).** Tecnica colaborativa de discovery via storytelling com pictogramas. Aplica em workshops com stakeholders nao-tecnicos.
- **Bounded Context Canvas (DDD Crew).** Template visual canonico para bounded context — name + classification + strategic classification + ubiquitous language + business decisions + obligations + role + inbound communication + outbound communication. Output operacional de discovery.
- **Core Domain Charts (Nick Tune).** Visualizacao 2D de subdomain classification (Core/Supporting/Generic) × investment level. Orienta decisoes de capital.
- **Wardley Mapping aplicado a Domain (cross lens-15).** Componentes do dominio em evolution genesis→commodity.

### Tactical Design (DDD tatico)

- **Entity (Evans).** Identidade durante ciclo de vida + atributos mutaveis. Exemplos: Order, Customer, Subscription.
- **Value Object (Evans).** Sem identidade, imutavel, definido pelos atributos. Exemplos: Money, Address, DateRange, Email, PhoneNumber. Sempre prefira VO sobre primitive obsession.
- **Aggregate (Evans).** Cluster de entities + value objects tratado como unidade transacional + consistency boundary. Tem **Aggregate Root** como entry point unico para mutacoes.
- **Aggregate Root Rule.** Toda operacao em aggregate passa pelo Root. Garante consistency boundary + invariant enforcement.
- **Aggregate Size Heuristics (Vernon).** Aggregates **pequenos** (1 entity tipica). Multiplos aggregates compoem operacao via eventual consistency. Anti-pattern: aggregate gigante = transaction lock + scalability problem.
- **One Aggregate Per Transaction Rule (Vernon).** Heuristica forte. Transaction abrangendo multiplos aggregates = sinal de design errado.
- **Aggregate Composition Patterns.** Embedded aggregate (within), Referenced aggregate (by ID), Aggregate Tree (hierarchical), Aggregate Network (lateral references). Vernon documenta tradeoffs.
- **Aggregate Identifier Generation Strategies.** UUID v4 (random) / UUID v7 (sortable) / Snowflake ID (Twitter) / KSUID / ULID / Database sequence / Composite ID. Decisao impacta DB performance + distribution.
- **Aggregate Reconstruction (Event Sourcing tactical pattern).** Replay events para reconstruir state. Snapshot strategy. Cross-reference lens-11.
- **Aggregate Reference (by ID vs embedded).** Vernon heuristic: cross-aggregate references via ID only, never via object reference. Avoids transactional spanning.
- **Domain Service (Evans).** Logica de dominio que nao pertence a entity/VO especifica. Stateless. Ex.: TransferMoney(from, to, amount).
- **Application Service.** Orquestra use case (Domain Services + Repositories + Events). **Distinto de Domain Service:** Application Service e IO + orquestracao; Domain Service e logica de negocio pura.
- **Repository (Evans pattern).** Abstracao de persistencia que parece collection. Esconde DB. Ex.: orderRepository.findById(id), orderRepository.save(order).
- **Repository Pattern Variants.** Read Models (CQRS separate from write Repository), Generic Repository (anti-pattern — no domain language), Specification-based Repository (queries via Specifications), Async Repository (Future/Task/Promise-returning), Reactive Repository (Flowable/Observable).
- **Factory (Evans).** Cria entities/aggregates complexos consistentemente. Aplica quando construcao envolve regras nao-triviais.
- **Factory Pattern Variants.** Static Factory Method (named constructor), Abstract Factory (family of related aggregates), Builder pattern (step-by-step construction with validation per step), Factory Function (functional style), Domain Factory (within domain layer, no IO).
- **Specification (Evans).** Encapsula regra de selecao/validacao como objeto first-class. Composavel (AND/OR/NOT). Ex.: OverdueOrderSpec, PremiumCustomerSpec.
- **Specification Variants.** Validation Specification (boolean check), Query Specification (translatable to SQL/filter), Composite Specification (AND/OR/NOT), Parametrized Specification (with parameters), Domain Specification (within domain), Linq-translatable Specification (.NET).
- **Domain Event (Evans).** Algo que aconteceu no dominio (past tense). Cross-reference lens-11. Ex.: OrderPlaced, PaymentReceived.
- **Domain Event Patterns.** Event Carried State Transfer (full state) vs Notification Event (read original). Event Versioning (semver per event type). Event Upcasting (migrate old events).
- **Invariant.** Regra que deve ser sempre verdadeira. Aggregate garante invariant transactional. Ex.: "OrderTotal == sum(LineItems)".
- **Invariant Types.** Aggregate Invariants (transactional), Domain Invariants (cross-aggregate, eventually consistent), Application Invariants (use case level), Constraint Invariants (DB-level).
- **Command.** Intent de mudar estado. Imperative + present tense. Ex.: PlaceOrder, RefundPayment.
- **Command Handler Pattern.** Handler dedicado per command. Cross-reference CQRS (lens-11).
- **Query.** Leitura sem efeito colateral. Cross-reference CQRS (lens-11).
- **Query Handler Pattern.** Handler dedicado per query.
- **Policy (Vernon).** Regra reativa (evento → acao). Ex.: "Quando OrderPlaced, send confirmation email". Cross-reference lens-04 + lens-09.
- **Saga (DDD tactical).** Long-running process spanning aggregates. Cross-reference lens-11, lens-13.
- **Process Manager.** Stateful coordination of long-running domain process. Variant de saga.

### Context Map patterns (canonical 9)

- **Shared Kernel.** Pequeno modelo compartilhado entre contexts. Manutencao coordenada. Aplica quando dois contexts compartilham conceitos fundamentais.
- **Customer-Supplier.** Upstream serve downstream. Downstream prioriza upstream em planning. Aplica quando ha relacionamento de poder estabelecido.
- **Conformist.** Downstream aceita modelo upstream sem traducao. Risk de coupling alto — usar so quando custo de ACL > custo de conformity.
- **Anti-Corruption Layer (ACL) — Evans.** Traducao + isolation entre contexts. Aplica quando upstream tem modelo incompativel. Pattern mais subestimado — paga dividendos quando vendor muda.
- **Open Host Service (OHS).** Upstream publica modelo bem definido para multiple downstreams. Aplica quando upstream serve >2 consumers.
- **Published Language.** Linguagem standardizada (XML schema, JSON schema, ProtoBuf, Avro). Aplica em Open Host Service como contrato formal.
- **Partnership.** Contexts coordenam mutual evolution. Aplica quando ambos contexts evoluem juntos por business need.
- **Separate Ways.** Sem integration — duplicar e aceitar. Aplica quando integration cost > duplication cost.
- **Big Ball of Mud.** Anti-pattern — context sem clear boundary. Reconhecer + isolar + nao crescer.

### Ubiquitous language

- **Ubiquitous Language (Evans).** Linguagem compartilhada entre dominio + tecnico. Vocabulario consistente em codigo + documentation + UI + conversation. Cross-reference lens-24, lens-29.
- **Living Glossary per Context.** Glossario vivo per bounded context. Tooling: Confluence, Notion, custom wiki, Backstage TechDocs, DocSpace.
- **Convention Linter.** Forcar vocabulario via linter (ESLint custom rule, custom AST checks, Spectral para OpenAPI).
- **Domain Specific Language (DSL).** Linguagem formal embedded (Ruby DSL, Kotlin DSL) OR external (parser proprio com LSP) que representa dominio. Cross-reference lens-10.
- **Glossary-Driven Development.** Vocabulario emerge antes do codigo.

### Discovery + collaborative modeling

- **Event Storming Big Picture / Process Modeling / Design-Level.** Tres niveis canonicos.
- **Domain Storytelling Hofer & Schwentner.** Fluxo narrativo com pictogramas. Acessivel a non-tech.
- **Example Mapping (Matt Wynne).** Discovery via examples — rules + examples + questions + colored cards.
- **User Story Mapping (Patton).** Cross-reference lens-02.
- **Bounded Context Canvas (DDD Crew).** Template visual operacional.
- **Context Modeling Cards (DDD Crew).** Card-based facilitation.
- **T2M (Text-to-Model).** Engenharia reversa de sistema legado para descoberta de modelo. Inputs: codigo + documentacao + DB schemas + logs + interview notes. Outputs: bounded contexts emergentes + entities + value objects + aggregates. Cross-reference lens-10 (Structural/MDA).
- **T2M Tools.** **JArchitect / Structure101 / Lattix** (codebase analysis para identificar bounded contexts via package dependencies + naming clusters). **ChatGPT / Claude / Codex** (LLM-assisted reverse engineering — alimentar codigo + docs e pedir bounded context map). **CodeScene** (behavioral code analysis para identificar hotspots). **NDepend** (.NET-specific).
- **T2M com LLM (modern v1.13.0+).** Tres tecnicas: (1) **Code chunking + summary** — split codebase por modulo, LLM resume cada modulo; (2) **Cluster com embeddings** — embed nomes de classes/funcoes, cluster semanticamente; (3) **Event Storming reverso** — extrair eventos de dominio dos logs de producao + alimentar workshop.
- **Documentation Analysis.** Discovery via analise de documentacao existente. Tecnicas: (1) **Term extraction** — NLP para identificar vocabulario; (2) **Cross-reference analysis** — qual documento referencia qual; (3) **Aging analysis** — quao stale e a documentacao (sinal de drift).
- **Reverse Engineering de Legacy via T2M.** Tecnica para Greenfield-on-Legacy. Pattern canonico:
  - **Step 1:** Extract — pull source code + schemas + docs + interview legacy maintainers.
  - **Step 2:** Cluster — agrupar por capability (manual OR LLM-assisted).
  - **Step 3:** Validate — confrontar clustering com domain experts.
  - **Step 4:** Materialize — declarar bounded contexts emergentes + Context Map.
  - **Step 5:** Strangle — refactor incremental com Strangler Fig + ACL.
- **Hotspots de Duvida.** Pontos no Event Storming onde participantes nao sabem responder — **sinalizam discovery necessario**, ownership ambiguo OR drift entre stakeholders. Tipos:
  - **Knowledge Hotspot.** Ninguem sabe a resposta — discovery research needed.
  - **Authority Hotspot.** Multiplos owners conflitam — governance needed.
  - **Memory Hotspot.** Sabia mas perdeu o conhecimento (saida de pessoas) — documentation rescue needed.
  - **Definitional Hotspot.** Termos com significados diferentes per stakeholder — ubiquitous language workshop needed.
- **Hotspot Resolution Protocol.** Brandolini canonical: (1) Park o hotspot com **post-it laranja**; (2) Continuar workshop; (3) Pos-workshop, atribuir owner + due date para resolution; (4) Re-converge workshop apos resolution.

### Evolution

- **Modeler's Continuous Refactoring (Evans).** Refactoring continuo do modelo conforme aprendizado.
- **Context Versioning.** Versionamento explicito de modelo durante evolution.
- **Context Branching During Migration.** Branch de contexto durante refactoring grande.
- **Strangler Fig (Martin Fowler).** Aplicado a refactoring de contexto — gradual replacement. Cross-reference lens-18.
- **Refactoring Toward Deeper Insight (Evans).** Heuristica — refactoring expoe insights novos do dominio.
- **Aggregate Refactoring Patterns (Vernon).** Split aggregate / merge aggregates / extract value object / extract domain service.
- **Working Effectively with Legacy Code (Michael Feathers, 2004).** Foundational book sobre legacy refactoring.
- **Characterization Tests (Feathers).** Tests para capturar behavior atual antes de refactor. Aplica em T2M migration.
- **Mikado Method (Daniel Brolund + Ola Ellnestam).** Refactoring iterativo via dependency graph + parking lot.
- **Mikado Graph.** Visual representation of refactoring dependencies.
- **Strangler Fig Integration Patterns.** (1) Router-based (route by URL); (2) CDC-based (sync data); (3) Branch by Abstraction.
- **Anti-Corruption Layer for Legacy.** ACL pattern especifico para migrar legacy.
- **Boy Scout Rule (Robert Martin).** "Leave code better than found." Pattern de refactoring continuo.
- **Refactoring Catalog (Fowler).** Original 1999 + 2018 2nd ed catalog of refactorings.
- **Domain-Specific Refactoring.** Refactoring patterns derivados do dominio (vs technical).

### Conway's Law + Team Topologies

- **Conway's Law (Mel Conway, 1968).** "Organizations design systems that mirror their communication structure." Sistemas refletem estrutura comunicacional das organizacoes.
- **Inverse Conway Maneuver.** Desenhar team structure deliberadamente para target architecture.
- **Team Topologies (Skelton & Pais, 2019).** Stream-aligned / Enabling / Complicated Subsystem / Platform team patterns + interaction modes (Collaboration / X-as-a-Service / Facilitating). Cross-reference lens-27.

### Variantes modernas + alternativas

- **CUPID (Dan North).** Composable / Unix Philosophy / Predictable / Idiomatic / Domain-based. Alternativa moderna a SOLID + DDD heavy.
- **Workflow-based Modeling (Camunda BPMN).** Modelar dominio via workflows declaratives. Cross-reference lens-13.
- **Functional Domain Modeling (Scott Wlaschin — "Domain Modeling Made Functional").** F#/typed approach.
- **Property-Based Domain Modeling.** Invariants verificadas via property-based tests. Cross-reference lens-08.
- **Object Calisthenics (Jeff Bay, 2008).** 9 regras (1 indentation level, no else, wrap primitives, first-class collections, one dot per line, dont abbreviate, keep entities small, no classes with more than 2 instance variables, no getters/setters/properties). Pratica DDD-adjacent.
- **Hexagonal Modeling (Cockburn DDD-adjacent).** DDD + Ports and Adapters. Cross-reference lens-14.
- **Algebraic Modeling.** Algebraic data types + invariants em type system.
- **Crud-vs-DDD Heuristic (Khononov).** Decisao binaria: e dominio complexo o suficiente para DDD ceremony? Complexity dimensions: invariants count, rules complexity, evolution rate.
- **DDD em GraphQL.** Schema-first vs code-first + DDD aggregates mapping para GraphQL types.
- **DDD em NoSQL (Sadalage & Fowler — "NoSQL Distilled").** Aggregate-orientation natural em document stores. Aggregate boundary = document boundary.
- **DDD em Microservices.** Service-per-Bounded-Context. Cross-reference lens-22.
- **DDD em Event Sourcing + CQRS.** Aggregate event stream per aggregate. Cross-reference lens-11.
- **DDD em AI-Native Products.** Bounded contexts AI-specific (Conversation, Agent, Prompt, Embedding, Evaluation). ACL com LLM provider.
- **DDD em Multi-Tenant SaaS.** Tenant como bounded context dimension. Cross-reference lens-03 (data isolation).
- **Big Picture Discovery via User Story Mapping (Patton) integrado.** Cross-reference lens-02.
- **Visual Collaboration Tooling.** Miro DDD templates, Mural, FigJam, Excalidraw — discovery distribuido.
- **Reactive DDD (Pure Functional Reactive).** Pure DDD em Akka/Vert.x/RxJava — async + immutable + event-driven.

---

## Vocabulario canonico (ubiquitous language da lente)

### DDD core concepts

- **Domain** — area de negocio que software modela.
- **Subdomain** — sub-divisao de domain.
- **Core Domain** — diferencial competitivo. Investimento maximo.
- **Supporting Subdomain** — necessario mas nao diferenciador.
- **Generic Subdomain** — commodity. Compra/adopt.
- **Bounded Context** — fronteira semantica onde modelo e consistente.
- **Context Map** — mapeamento de relacionamentos entre contexts.
- **Ubiquitous Language** — linguagem compartilhada negocio + tecnico.

### Tactical patterns

- **Entity** — identidade + lifecycle + atributos.
- **Value Object (VO)** — sem identidade, imutavel.
- **Aggregate** — cluster transacional + consistency boundary.
- **Aggregate Root** — entry point unico para mutacoes.
- **Domain Service** — logica stateless cross-entity.
- **Application Service** — orquestra use case (IO + coordination).
- **Repository** — persistence abstraction (collection-like).
- **Factory** — criacao consistente.
- **Specification** — regra encapsulada + composavel.
- **Domain Event** — algo que aconteceu (past tense).
- **Invariant** — regra sempre verdadeira no aggregate.
- **Command** — intent imperativo.
- **Query** — leitura sem efeito colateral.
- **Policy** — regra reativa (evento → acao).

### Context Map patterns

- **Shared Kernel / Customer-Supplier / Conformist / Anti-Corruption Layer (ACL) / Open Host Service (OHS) / Published Language / Partnership / Separate Ways / Big Ball of Mud.**

### Discovery techniques

- **EventStorming (Big Picture / Process Modeling / Design-Level).**
- **Domain Storytelling.**
- **Example Mapping (rules + examples + questions).**
- **Bounded Context Canvas.**
- **Core Domain Chart.**

### Evolution

- **Continuous Refactoring.**
- **Context Versioning.**
- **Context Branching.**
- **Strangler Fig.**
- **Refactoring Toward Deeper Insight.**
- **Aggregate Refactoring Patterns** (split / merge / extract VO / extract service).

### Strategic

- **Inverse Conway Maneuver.**
- **Team Topology Patterns** (Stream-aligned / Enabling / Complicated Subsystem / Platform).
- **Interaction Modes** (Collaboration / X-as-a-Service / Facilitating).

### Tactical extended

- **Aggregate Composition** (Embedded / Referenced / Tree / Network).
- **Aggregate Identifier Strategy** (UUID v4/v7 / Snowflake / KSUID / ULID / Sequence / Composite).
- **Aggregate Reconstruction.**
- **Aggregate Snapshot.**
- **Repository Variants** (Read Model / Generic anti / Specification-based / Async / Reactive).
- **Factory Variants** (Static Factory Method / Abstract Factory / Builder / Factory Function).
- **Specification Variants** (Validation / Query / Composite / Parametrized / Linq-translatable).
- **Domain Event Patterns** (Event-Carried State Transfer / Notification / Versioning / Upcasting).
- **Invariant Types** (Aggregate / Domain / Application / Constraint).
- **Command Handler / Query Handler / Process Manager.**

### Modern variants

- **CUPID (Dan North).**
- **Object Calisthenics (Jeff Bay).**
- **Crud-vs-DDD Heuristic (Khononov).**
- **Functional Domain Modeling (Wlaschin).**
- **DDD em NoSQL** (Sadalage & Fowler).
- **DDD em Microservices.**
- **DDD em Event Sourcing + CQRS.**
- **DDD em AI-Native Products.**
- **DDD em Multi-Tenant SaaS.**
- **Reactive DDD.**

### Anti-padroes nomeados

- **Anemic Domain Model (Fowler).** Entities so getters/setters; logica em service.
- **Anemic Aggregate Root.** Root sem invariants reais — vira pass-through para entities.
- **Smart UI.** Logica em UI direto.
- **Big Ball of Mud (Foote & Yoder).** Sistema sem clear architecture.
- **Domain Service Bloat.** Logica que deveria estar em entity vira Domain Service.
- **Specification Underuse.** Regras complexas em ifs em vez de Specifications.
- **Repository Leak.** Queries de read model em Repository de write — vira ad-hoc SQL builder.
- **Generic Repository (anti-pattern).** Repository sem domain language — vira DAO disfarçado.
- **Database-Driven Design.** Modelo emerge de schema DB.
- **UI-Driven Design.** Modelo emerge de UI mockups.
- **Transaction Script (Fowler).** Procedural style — sem objects rich em comportamento.

---

## Praticas recomendadas

### Strategic design

- **Subdomain classification rigorosa.** Core vs Supporting vs Generic decide investment. Sem isso, time gasta igual em features diferentes em valor estrategico.
- **Bounded Context Canvas per context.** Template visual obrigatorio. Inputs + outputs + ubiquitous language + obligations declaradas.
- **Context Map vivo.** Atualizado conforme contexts emergem/evoluem. Sem isso, relacoes implicitas → Big Ball of Mud risk.
- **Core Domain Chart para budget alignment.** Investment proporcional a strategic value.
- **ACL em fronteira com vendor externo.** Sempre que dominio externo tem semantica diferente. Pattern mais subestimado em DDD — paga dividendos quando vendor muda.

### Tactical design

- **Aggregate pequeno (1-2 entities).** Vernon heuristic. Cross-aggregate via eventual consistency.
- **Aggregate Root como single entry point.** Toda operacao via Root.
- **Cross-aggregate reference via ID, never via object.** Vernon heuristic. Avoids transactional spanning.
- **Aggregate Identifier Strategy explicita.** UUID v7 para sortable+random. Snowflake para distributed. KSUID/ULID para sortable+url-safe. Database sequence apenas em single-DB.
- **Value Objects sobre primitives.** Money, Email, PhoneNumber > string/number. Reduz primitive obsession + adiciona validation no constructor.
- **Domain Service para logica cross-entity stateless.** Application Service para orquestracao IO + coordination.
- **Specifications para regras complexas reusaveis.** Composavel (AND/OR/NOT).
- **Specification per use case** (Validation / Query / Composite / Parametrized).
- **Repository por aggregate.** Nao por table. Nao por entity.
- **Repository nao retorna DTOs.** Returns aggregates. Read models via CQRS query side.
- **Read Models separados em CQRS.** Optimized para read patterns specifics.
- **Factory para construcao complexa.** Quando new() tem >3 parameters OR exige validation cross-field.
- **Factory Variants escolha consciente** (Static Factory Method vs Builder vs Abstract Factory).
- **Domain Event Carried State Transfer vs Notification escolha consciente.** State Transfer reduz round-trips; Notification reduz coupling.
- **Domain Event Versioning explicito.** Semver per event type. Upcasting strategy.
- **Process Manager para long-running domain processes.** Stateful coordination cross-aggregate.

### Discovery

- **EventStorming Big Picture inicialmente.** Macro understanding com stakeholders.
- **Process Modeling / Design-Level depois.** Refinement per process critico.
- **Domain Storytelling em workshops com stakeholders nao-tecnicos.** Pictograma > UML.
- **Example Mapping para regras complexas.** Examples >>> abstract rules.
- **Bounded Context Canvas como artefato final do workshop.**

### Ubiquitous language

- **Living glossary per bounded context.** Atualizacao continua. Stale glossary = useless.
- **Vocabulario em codigo + UI + docs + conversation.** Sem traducao silenciosa.
- **Convention linter quando possivel.** Enforcement automatizado.
- **Cross-reference com lens-24 (verbal identity) + lens-29 (content vocabulary).**
- **Refactoring quando vocabulary drifta.** Sinal de aprendizado novo.

### Evolution

- **Continuous refactoring do modelo.** Aprendizado contínuo refletido em codigo.
- **Context versioning explicito.** Sem versionamento, breaking changes silenciosos.
- **Strangler Fig para refactoring grandes.** Gradual replacement.
- **Refactoring toward deeper insight (Evans).** Quando refactoring expoe insight novo, abracar.

### Conway's Law

- **Inverse Conway Maneuver consciente.** Team structure desenhada para target architecture.
- **Team Topologies (lens-27) coerente com bounded contexts.** Stream-aligned team per BC tipicamente.

### DDD + Event Sourcing tactical

- **Aggregate event stream per aggregate.** Cross-reference lens-11.
- **Domain Events nominados em past tense.** OrderPlaced, PaymentReceived.
- **Event Sourcing tactical patterns** (Snapshot strategy, Event Upcasting, Aggregate Reconstruction).
- **Versioning events com semver per event type.**
- **Schema Registry para domain events em production.**

### DDD em Multi-Tenant SaaS specifics

- **Tenant como dimension cross-bounded context.** Cross-reference lens-03.
- **Aggregate per tenant** vs **shared aggregate com tenant_id**. Tradeoff isolation vs ceremony.
- **Cross-tenant operations** via Domain Service explicito.
- **Tenant-specific subclasses** apenas quando behavior real diverge.

### DDD em AI-Native Products specifics

- **Bounded contexts AI-specific:** Conversation, Agent, Prompt, Embedding, Evaluation, Knowledge Base.
- **Aggregate AI artifacts:** PromptTemplate, ConversationThread, AgentExecution, EvalResult.
- **Value Objects AI:** Prompt, Embedding, Token, ContextWindow, ModelInvocation.
- **ACL com LLM provider sistemica.** Vendor-agnostic domain.
- **Domain Events AI:** PromptExecuted, EvalCompleted, FeedbackReceived, KnowledgeBaseUpdated.

### DDD para migration (Strangler Fig)

- **Event Storming archeology** — entender legacy antes de strangle.
- **ACL massivo entre legacy + new BCs.**
- **Context Versioning explicito durante migration.**
- **Context Branching** quando refactoring grande.
- **Aggregate refactoring patterns** (split / merge / extract VO / extract Domain Service) aplicados.

### Aggregate composition

- **Aggregate Composition Patterns escolha consciente** (Embedded / Referenced / Tree / Network).
- **Aggregate Tree em hierarchies naturais** (Organization → Department → Employee).
- **Aggregate Network apenas com Domain Service mediating.**

---

## Anti-padroes

### Strategic

- **Bounded Context anemico.** Context sem clear boundary, sem ubiquitous language propria. Sintoma: termos confusos cross-context.
- **Big Ball of Mud aceito como inevitavel.** Sem strategic design. Custos de manutencao explodem ao longo do tempo.
- **Core domain commodifiicado.** Investir igual em Core e Generic = desperdicio. Investir pouco em Core = perder competitive advantage.
- **Anti-Corruption Layer ausente em fronteira critica.** Vendor model contamina dominio. Anti-padrao classico Evans.
- **Subdomain classification ausente.** Sem isso, time aloca igual capital em Core (diferencial) e Generic (commodity).

### Tactical

- **Aggregate gigante (10+ entities).** Transaction lock + scalability problem. Sintoma: locks frequentes em prod.
- **Multi-aggregate transaction.** Sinal de design errado. Correcao: eventual consistency cross-aggregate via events.
- **Cross-aggregate object reference (vs ID).** Vernon anti-pattern. Forces transactional spanning.
- **Anemic Domain Model (Fowler).** Entities so getters/setters; logica em service. Anti-pattern classico. Sintoma: services com 1000+ linhas + entities vazias.
- **Anemic Aggregate Root.** Root sem invariants reais — vira pass-through para entities.
- **Domain Service Bloat.** Logica que deveria estar em entity vira Domain Service. Sintoma: Domain Services com 500+ linhas + entities vazias.
- **Domain logic em controllers / UI (Smart UI).** Smearing of concerns. Sintoma: copy-paste de business rule across surfaces.
- **Primitive Obsession.** string para email, int para money. Sem validation + sem type-safety. Usar Value Objects.
- **Repository per entity (vs per aggregate).** Bypass do aggregate root.
- **Repository com queries complexas que retornam DTOs.** Vira ad-hoc SQL builder. Use read models (CQRS).
- **Generic Repository (anti-pattern).** Repository sem domain language. Vira DAO disfarçado.
- **Repository Leak.** Queries de read model em Repository de write.
- **Specification Underuse.** Regras complexas em ifs em vez de Specifications composaveis.
- **Database-Driven Design.** Modelo emerge de schema DB ao inves do dominio.
- **UI-Driven Design.** Modelo emerge de UI mockups ao inves do dominio.
- **Transaction Script (Fowler).** Procedural style — sem objects rich em comportamento.

### Ubiquitous language

- **Tradução silenciosa.** "Cliente" em UI, "User" em DB, "Customer" em service. Confusao. Bugs por interpretacao divergente.
- **Vocabulario tecnico em conversation com negocio.** Stakeholders desconectados.
- **Glossario estatico.** Stale + irrelevante apos 6 meses.
- **Vocabulario imposto verticalmente.** Engineering decide; negocio ignora. UL real e bidirecional.

### Discovery

- **Modeling em isolamento.** Engineer sozinho modelando sem stakeholders. Output desconectado da realidade.
- **EventStorming sem follow-through.** Workshop produtivo, output nao chega em codigo. Conhecimento se perde.
- **Discovery one-shot.** Workshop inicial, sem revisitar. Domain evolui; modelo nao.

### Evolution

- **Context sem versionamento.** Breaking changes silenciosos. Consumers quebram em prod.
- **Big bang refactoring de contexto.** Risk de regressao alto. Use Strangler Fig.
- **Refactoring resistance.** "Funcionou em prod, nao mexer." Vira technical debt.

### Conway

- **Conway's Law ignorada.** Team structure conflita com architecture. Fricoes sistemicas.
- **Inverse Conway aplicado sem team buy-in.** Reorg imposto + team resistance.

---

## Gatilhos de deteccao

### Modalidade explicita (palavras-chave no briefing)

- **DDD termos:** "DDD", "Domain-Driven Design", "bounded context", "ubiquitous language", "linguagem ubiqua", "aggregate", "domain service", "value object", "entity", "domain event", "context map".
- **Strategic patterns:** "core domain", "supporting subdomain", "generic subdomain", "Anti-Corruption Layer", "ACL", "Open Host Service", "OHS", "Published Language", "Shared Kernel".
- **Discovery techniques:** "Event Storming", "EventStorming", "Domain Storytelling", "Example Mapping", "Bounded Context Canvas", "Core Domain Chart".
- **Tactical patterns:** "Aggregate Root", "Specification", "Factory", "Repository", "invariant", "command", "query", "policy".
- **Conway:** "Conway's Law", "Inverse Conway", "Team Topologies".

### Modalidade implicita (padroes semanticos)

- **Briefing menciona "negocio complexo" / "regras de dominio" / "logica complicada":** DDD justificavel.
- **Briefing menciona "diferenciacao competitiva":** identificar Core Domain.
- **Briefing menciona "integracoes externas" / "vendor":** ACL provavel + Context Map.
- **Briefing menciona "vocabulario do cliente" / "termos do negocio":** Ubiquitous Language emerge naturalmente.
- **Briefing menciona "varios times" / "team-per-feature":** Conway's Law + bounded contexts per team.
- **Briefing menciona "workshops" / "discovery":** Event Storming / Domain Storytelling provaveis.
- **Briefing menciona "regras complexas" / "muitas condicionalidades":** Specifications pattern.
- **Briefing menciona "sistema legado" / "modernizacao":** Strangler Fig + Context Branching.

---

## Heuristicas finais

### DDD aplicabilidade

- **DDD pesado em CRUD-simples = overkill.** Calibrar maturity do dominio com investment em DDD.
- **Core Domain merece engenharia propria; Generic merece compra.** Decisao estrategica de capital.
- **Bounded Context sem ubiquitous language = diagrama vazio.** Sem vocabulario, context nao existe na pratica.

### Aggregates

- **Aggregate pequeno > aggregate grande. Sempre.** Vernon heuristic > Evans original em sistemas modernos.
- **Multi-aggregate transaction = design smell.** Eventual consistency cross-aggregate via events.
- **Aggregate Root como gatekeeper.** Toda mutacao via Root. Sem isso, invariants quebram.

### Vocabulario

- **Tradução silenciosa entre termos = bugs aguardando.**
- **Living glossary > stale glossary.** Atualizacao continua.
- **Vocabulario emerge de stakeholders, nao de engineering.** Engineering canoniza + linter enforces.

### ACL

- **ACL e o investimento mais subestimado.** Paga dividendos quando vendor muda OR contexto upstream evolui.

### Conway's Law

- **Conway's Law e bidirecional.** Architecture forma teams; teams formam architecture. Inverse Conway = aplicar conscientemente.
- **Team Topologies coerente com Bounded Contexts.** Stream-aligned team per BC tipicamente.

### Evolution

- **Continuous refactoring > big bang.** Sempre.
- **Strangler Fig para refactoring grandes.** Gradual replacement reduz risk.
- **Refactoring expoe insight.** Aprendizado novo emerge durante refactor.

### Discovery

- **EventStorming sem follow-through = workshop perdido.** Output **DEVE** alimentar codigo + lens-11.
- **Discovery continua > discovery one-shot.** Domain evolui; modelo precisa evoluir.

---

## Conexao com lentes irmas (F1)

### Lentes que esta alimenta (downstream)

- **Lente 4 — Behavior.** Domain events + policies + invariants viram state machines + cenarios. **Termos compartilhados:** Event, Policy, Invariant, Command, Query.
- **Lente 11 — Events.** Domain events emergem aqui; operacional em lens-11. **Termos compartilhados:** Domain Event.
- **Lente 22 — Systems.** Bounded contexts viram subsystems. **Termos compartilhados:** Bounded Context.
- **Lente 14 — Coupling.** Context Map patterns materializam coupling decisions. **Termos compartilhados:** ACL, Shared Kernel, Customer-Supplier, OHS, Published Language.
- **Lente 27 — Teams.** Bounded contexts mapeiam para teams (Conway). **Termos compartilhados:** Bounded Context, Team Topology.
- **Lente 3 — Data.** Entities/Value Objects + Aggregates materializam em data model. **Termos compartilhados:** Entity, Value Object, Aggregate.
- **Lente 10 — Structural.** DSL formal per context. **Termos compartilhados:** DSL.
- **Lente 24 — Positioning.** Ubiquitous language alinhada com verbal identity. **Termos compartilhados:** Vocabulary.

### Lentes irmas intra-onda (Onda 2)

- **Lente 4 — Behavior** (`lens-04-behavior`)
- **Lente 11 — Events** (`lens-11-events`)

### Vocabulario compartilhado

- **Bounded Context** — lens-01 (canonico), lens-22 (subsystem), lens-27 (team boundary), lens-14 (coupling fronteira). Convencao: canonizado aqui.
- **Domain Event** — lens-01 (catalogado), lens-11 (operationalized). Convencao: descoberto em ES aqui; operacional em lens-11 com broker/outbox.
- **Aggregate / Entity / Value Object** — lens-01 (canonical), lens-3 (data layer impl). Convencao: design aqui; impl em lens-3.
- **Invariant** — lens-01 (domain invariants), lens-04 (state machine constraint), lens-08 (assertion testavel). Convencao: declarado aqui; verificado em lens-04 + lens-08.
- **Ubiquitous Language** — lens-01 (canonical), lens-24 (brand voice cross-ref), lens-29 (content vocabulary). Convencao: canonizado aqui.
- **ACL / Shared Kernel / Customer-Supplier / OHS / Published Language** — lens-01 (Context Map), lens-14 (coupling impl), lens-12 (integration impl). Convencao: pattern aqui; impl em lens-12/14.
- **Policy** — lens-01 (domain reactive rule), lens-04 (behavior trigger), lens-09 (policy engine externalized). Convencao: declarada aqui; engine impl em lens-09.

### Anti-padroes de fronteira

- **Modelar processos workflow aqui.** Pertence a lens-13 (orchestration). Aqui apenas policies (reactive rules curtas).
- **Modelar UI strings aqui.** Pertence a lens-29 (content) — mas vocabulario nasce aqui.
- **Modelar persistencia tecnica aqui.** Pertence a lens-3 (data). Aqui apenas conceptual model.
- **Modelar fluxos de UX aqui.** Pertence a lens-05 (experience).
- **Modelar team structure detalhada aqui.** Pertence a lens-27 (teams). Aqui apenas bounded context-team mapping.
- **Modelar event brokers + delivery aqui.** Pertence a lens-11.

---

## Limites

- **Processos + workflows operacionais** — pertence a lens-13.
- **UI / UX flows** — pertence a lens-05.
- **Persistencia + storage concreto** — pertence a lens-3.
- **Team structure detalhada** — pertence a lens-27.
- **Integration impl tecnica** — pertence a lens-12.
- **Event broker + delivery guarantees** — pertence a lens-11.
- **DSL impl tecnica** — pertence a lens-10.
- **Stack tech concreta** — pertence a Stack Gate.

---

## Referencias cruzadas

- **Axis-cross desta lente:** `_core/MODELING_PORTAL/core/lens-01-domain/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 1)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-01/`
- **Agente da lente:** `agents/modeling/wave-2/lens-01-domain.md`
- **Schema de output:** `schemas/modeling/per-lens/lens-01-schema.md`
- **Protocolo do portal:** `_core/MODELING_PORTAL/README.md`
- **Framework historico (deprecated v1.13.0):** `_core/MODELING_FRAMEWORK/lentes/lens-01-domain.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial. |
| 1.1.0 | 2026-05-28 | Re-materializacao com riqueza completa (taxonomy 30kB+). ~50 termos canonicos + 30 metodos/frameworks (DDD Evans, IDDD Vernon, DDD Distilled, Millett & Tune, DDD Reference, Subdomain Classification Core/Supporting/Generic, Bounded Context tres tipos de fronteira, Context Map, Big Picture/Process Modeling/Design-Level EventStorming Brandolini, Domain Storytelling Hofer-Schwentner, Bounded Context Canvas DDD Crew, Core Domain Charts Nick Tune, Wardley aplicado a Domain, 14 tactical patterns Entity/VO/Aggregate/Root/Aggregate Size Heuristics/One Aggregate Per Transaction/Domain Service/Application Service/Repository/Factory/Specification/Domain Event/Invariant/Command/Query/Policy, 9 Context Map patterns Shared Kernel/Customer-Supplier/Conformist/ACL/OHS/Published Language/Partnership/Separate Ways/Big Ball of Mud, Living Glossary per Context, Convention Linter, DSL, Glossary-Driven Development, Example Mapping Wynne, Continuous Refactoring, Context Versioning, Context Branching, Strangler Fig, Refactoring Toward Deeper Insight, Aggregate Refactoring Patterns, Conway's Law, Inverse Conway Maneuver, Team Topologies Skelton-Pais + Interaction Modes, CUPID Dan North, Workflow-based BPMN, Functional Domain Modeling Wlaschin, Property-Based Domain Modeling) + 17 praticas + 16 anti-padroes + 13 heuristicas + 8 conexoes downstream + 7 termos compartilhados + 6 anti-padroes de fronteira + 8 limites. |
