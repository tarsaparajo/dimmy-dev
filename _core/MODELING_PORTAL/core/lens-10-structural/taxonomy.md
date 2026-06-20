---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 10
lens_slug: "structural"
lens_name: "Modelagem Estrutural e Semantica (MDA)"
wave: 4
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 10: Modelagem Estrutural e Semantica

**Tipo:** Documento canonico de lente — vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente.
**Consumidor primario:** agente `lens-10-structural` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-10-structural/axis-cross.md`.

---

## Filosofia

Esta lente modela **como representacoes formais viram codigo, APIs, tipos, contratos, componentes e modulos** via Model-Driven Architecture (MDA) da OMG. Organizada em 3 niveis canonicos (CIM/PIM/PSM) e 3 transformacoes (M2M/M2T/T2M).

**Base teorica:** **Model-Driven Architecture (MDA) — OMG**. Foundational framework para model-driven engineering.

**3 niveis canonicos:**
- **CIM (Computation Independent Model).** Dominio de negocio sem qualquer decisao computacional. Pure business modeling.
- **PIM (Platform Independent Model).** Funcionalidade + comportamento agnostico de tecnologia.
- **PSM (Platform Specific Model).** Materializacao do PIM em implementacoes concretas per plataforma (API REST, contratos assincronos, classes, schemas, DTOs, validacoes, docs).

**3 transformacoes canonicas:**
- **M2M (Model-to-Model).** Transforma um modelo em outro dentro do pipeline. Ex: PIM → PSM especifico.
- **M2T (Model-to-Text).** Materializa modelo em codigo, documentacao, IaC, artefato final.
- **T2M (Text-to-Model).** Extrai modelo a partir de texto:
  - Recuperacao de modelo a partir de codigo legado via parsing + engenharia reversa.
  - Ingestao de documentacao OR especificacoes em linguagem natural em metamodelos estruturados.
  - **LLMs como extratores de modelo** (modern v1.13.0+) — requisitos, transcricoes Event Storming, contratos legais, artefatos textuais → metamodelo. **Sempre com validacao contra metamodelo** para evitar contaminacao estocastica do lado estruturado.

**Distincao critica em sistemas com IA — Fronteira Estocastico/Deterministico:**
- **Camada Estocastica.** Agentes produzem **modelos estruturados validados por schema**, NAO artefatos finais. T2M inclusive.
- **Camada Deterministica.** Transformacoes M2M + M2T puras, testaveis, versionadas, materializam o modelo em saidas concretas (EPUB, PDF, HTML, app nativo).
- **Por que essa fronteira?** Permite branding consistente, regeneracao barata de saidas, testes de snapshot, separacao entre criatividade e rigor.

**Anti-pattern explicito: "Escapes".** Campos livres no PIM (tipo `freeform_text`, `additional_notes`) permitem **apresentacao vazar para o conteudo** = debito arquitetural a ser **resistido**. Estende o metamodelo ao inves de permitir vazamento.

**Core de Dominio Unico Servindo Multiplas Superficies:** single domain core servindo web + mobile + backoffice + APIs publicas + integracoes B2B + paineis operacionais. Cada superficie recebe seu PSM derivado do PIM unico.

**Modelo Canonico de Integracao:** preserva semantica propria + transforma em PSMs per vendor (Salesforce, HubSpot, SAP, webhooks, filas) reduzindo coupling a provedores especificos.

**Posicao na Pipeline:**
- **Onda:** 4 (Estrutura + Composicao)
- **Predecessoras:** Lente 1 (Domain — fornece bounded contexts), Lente 12 (Integrations — contratos externos)
- **Sucessoras:** Todas as lentes downstream que dependem de tipos/contratos/schemas — lens-3 (Data), lens-12 (Integrations), lens-7 (Components), lens-21 (Harness AI), lens-31 (Surfaces)
- **Fase 2 pos-Stack Gate:** Sim — PSM e per-stack; M2T toolchain depende de stack.

---

## Metodos e frameworks aplicaveis

### MDA + OMG foundational

- **Model-Driven Architecture (MDA — OMG 2001).** Foundational framework.
- **OMG Standards.** MOF (Meta-Object Facility), UML, OCL (Object Constraint Language), XMI (XML Metadata Interchange), QVT (Queries/Views/Transformations).
- **Eclipse Modeling Framework (EMF).** Industry-standard MDA tooling.
- **Eclipse Sirius.** Graphical modeling tools.
- **Acceleo.** M2T transformation language (Eclipse).
- **ATL (Atlas Transformation Language).** M2M language.
- **Xtend / Xtext.** DSL development (Eclipse).
- **Sparx Enterprise Architect.** Commercial MDA tool.
- **MetaEdit+.** Domain-specific modeling tool.
- **EuGENia.** EMF-based.

### Model-Driven Engineering (MDE) — variantes

- **Domain-Specific Modeling (DSM).** Variante focada em domain.
- **DDD + MDA.** DDD ubiquitous language → metamodelo.
- **Generative Programming (Czarnecki-Eisenecker, 2000).** Foundational generative book.
- **Software Factories (Greenfield-Short, 2004).** Microsoft variant.
- **Feature-Oriented Programming (FOP).** Composing features.
- **Aspect-Oriented Programming (AspectJ).** Cross-cutting via aspects.

### CIM (Computation Independent Model)

- **Business Process Modeling.** BPMN 2.0 + DMN.
- **Use Case Diagrams.** UML.
- **Domain Models.** DDD outputs.
- **Event Storming outputs.** Cross lens-01.
- **Concept Maps.**
- **Business Capability Maps.** Cross lens-22.

### PIM (Platform Independent Model)

- **UML Class Diagrams.** Canonical.
- **UML Sequence Diagrams.**
- **UML State Diagrams.** Cross lens-04.
- **Component Diagrams.** UML.
- **OCL Constraints.** Formal constraints sobre PIM.
- **Type Theory.** Strong typing como PIM.
- **Algebraic Data Types.** Functional approach.

### PSM (Platform Specific Model) per platform

- **OpenAPI / Swagger.** REST API specs.
- **gRPC + Protobuf.** RPC + serialization.
- **GraphQL SDL.** Query language.
- **AsyncAPI.** Async messaging.
- **JSON Schema.** Validation.
- **TypeScript types.** Compile-time.
- **Database Schema (DDL).** Persistence.
- **Avro/ProtoBuf Schemas.** Cross lens-11.
- **TLA+ / Alloy.** Formal specifications.

### M2T (Model-to-Text) — code generation tools

- **OpenAPI Generator.** OAS → code clients/servers em 50+ languages.
- **gRPC code generators.** protoc per language.
- **GraphQL Code Generators.** graphql-codegen.
- **JOOQ.** SQL → Java DSL.
- **Hasura / PostgREST.** DB → API auto-generation.
- **Prisma generate.** Schema → TypeScript client.
- **Swagger Codegen.**
- **NSwag.** .NET-focused.
- **swagger-typescript-api.** TS-focused.
- **Quicktype.** Multi-format → multi-language.
- **JHipster.** Application generator.
- **Yeoman.** Project scaffolding.
- **Cookiecutter (Python).** Template-based scaffolding.
- **Plop.js.** Lightweight code generators.
- **Hygen.** Modern scaffolding.

### M2M (Model-to-Model)

- **ATL (Atlas Transformation Language).** OMG standard.
- **QVT (Queries/Views/Transformations).** OMG standard.
- **Epsilon Transformation Language (ETL).** Eclipse.
- **Henshin.** Graph-based transformations.

### T2M (Text-to-Model)

- **Code parsers / ASTs.** Babel, ESLint, TreeSitter, JavaParser, Roslyn.
- **NLP-based extraction (legacy).** Stanford CoreNLP, spaCy.
- **LLM-based T2M (modern v1.13.0+).** GPT-4 / Claude / Gemini extracting structured models from text.
- **Function Calling / Structured Outputs.** OpenAI JSON mode, Claude tool use, schema-enforced.
- **Instructor (Python).** Pydantic + LLM structured outputs.
- **TypeChat (Microsoft).** TS + LLM structured outputs.
- **Outlines.** Constrained generation library.
- **Guidance.** LLM control library.

### DSLs (Domain-Specific Languages)

- **Internal DSL.** Embedded em host language.
  - **Ruby DSLs.** Rails routes, RSpec, Capistrano.
  - **Kotlin DSLs.** Gradle Kotlin DSL, Ktor routing, Anko UI.
  - **Scala DSLs.** Spark, Akka HTTP, slick.
  - **Groovy DSLs.** Gradle Groovy DSL, Spock.
  - **Python DSLs.** SQLAlchemy ORM queries.
- **External DSL.** Standalone parser.
  - **ANTLR.** Parser generator.
  - **PEG.js, Peggy, Lark.** Parser libs.
  - **Xtext / Xtend.** Eclipse DSL framework.
  - **JetBrains MPS.** Projectional editor.
  - **Spoofax.** Language workbench.
  - **MontiCore.** German academic DSL framework.
- **Workflows DSLs.** BPMN / DMN / GitHub Actions YAML / Terraform HCL.
- **Rules DSLs.** Drools / OPA Rego.
- **Schema DSLs.** GraphQL SDL / Protocol Buffers / Avro IDL / Cap'n Proto.

### Meta-Modeling

- **Metamodel.** Definicao de estrutura valida.
- **Modelo.** Instancia conforme metamodelo.
- **Instancia em Runtime.** Objeto vivo conforme modelo.
- **OMG MOF 4 levels.** M0 (instances) / M1 (models) / M2 (metamodels) / M3 (meta-metamodel = MOF itself).
- **Ecore (EMF metamodel).** Industry standard.
- **MOF Compliance Levels.** EMOF (Essential) / CMOF (Complete).

### Camada Estocastica/Deterministica Boundary

- **Stochastic Layer (AI).** LLMs producing structured outputs (JSON, XML) validated by schema.
- **Deterministic Layer.** Pure transformations from validated model → final artifact.
- **Schema Validation as Gate.** JSON Schema, Pydantic, Zod validating LLM outputs.
- **Eval-driven boundary maintenance.** Cross lens-21.
- **Boundary anti-pattern: "escapes".** Campos livres no PIM permitindo apresentacao vazar.

### Versionamento de Contratos Estruturais

- **SemVer per schema.** MAJOR.MINOR.PATCH.
- **Breaking Change Policy.** Documented + enforced.
- **Deprecation Period.** Sunset dates.
- **Dual-write / Dual-read durante migracao.** Coexistencia transitoria.
- **Schema Registry.** Cross lens-11.
- **Compatibility levels.** Backward / Forward / Full.

### Modern code generation tools

- **TypeScript-first.** tRPC, Zod, ts-rest, Effect-TS.
- **Schema-first.** Hasura, PostgREST, Supabase.
- **Type-safe SQL.** Drizzle, Kysely, sqlc.
- **Type-safe APIs.** Encore.dev, Wasp.
- **Codegen pipelines.** Buf for ProtoBuf, GraphQL Code Generator com plugins.

---

## Vocabulario canonico

### MDA core

- **CIM / PIM / PSM** — 3 levels canonicos.
- **M2M / M2T / T2M** — 3 transformations.
- **Metamodel / Modelo / Instancia em Runtime.**
- **MOF (Meta-Object Facility).**
- **Ecore / EMF.**

### Transformations

- **Model-to-Model (M2M).**
- **Model-to-Text (M2T).**
- **Text-to-Model (T2M).**
- **LLM-based T2M (modern).**
- **ATL / QVT / Acceleo / ETL.**

### PIM elements

- **Class diagram / Sequence diagram / State diagram / Component diagram.**
- **OCL constraint.**
- **Algebraic Data Type.**

### PSM elements

- **OpenAPI / Swagger / gRPC / Protobuf / GraphQL SDL / AsyncAPI / JSON Schema / Avro / TypeScript types / DDL.**

### DSLs

- **Internal DSL / External DSL.**
- **Domain-Specific Modeling (DSM).**
- **Language Workbench** (Xtext / MPS / Spoofax / MontiCore).
- **Parser generators** (ANTLR / PEG.js / Peggy / Lark).

### Generation

- **Code Generation.**
- **Scaffolding.**
- **Generator vs Template.**
- **Codegen pipeline.**
- **Generator + Partial files** (extension points).

### Stochastic/Deterministic Boundary

- **Stochastic Layer.**
- **Deterministic Layer.**
- **Schema Validation as Gate.**
- **Escapes (anti-pattern).**
- **Eval-driven boundary.**

### Versioning

- **Schema versioning / SemVer per contract.**
- **Breaking Change Policy.**
- **Deprecation Period.**
- **Dual-write / Dual-read.**
- **Compatibility levels** (Backward / Forward / Full).

### Architecture

- **Core de Dominio Unico.**
- **Modelo Canonico de Integracao.**
- **Multi-PSM materialization.**

### Anti-padroes nomeados

- **Escapes (fields livres vazando apresentacao).**
- **Modelo gerado sem versionamento.**
- **Code generation sem extension points.**
- **DSL sem tooling (no LSP, no syntax highlight).**
- **T2M LLM sem schema validation.**
- **Stochastic output direto sem boundary deterministica.**

---

## Praticas recomendadas

### MDA disciplina

- **CIM/PIM/PSM separation explicit em projetos complexos.**
- **PIM unico → multiple PSMs** (web, mobile, B2B, etc).
- **Metamodelo declarado + validacao automatica.**
- **Transformacoes versionadas + testaveis (regression suites per transformation).**

### Code generation

- **OpenAPI/gRPC/GraphQL → generated clients/servers.** Avoid manual API client coding.
- **Schema-first preferred.** Schema → code, nao code → schema retroativo.
- **Generator + Partial files.** Permite extension sem breaking regenerate.
- **Codegen em CI.** Re-generate on schema change.
- **Version generators alongside schemas.**

### DSLs

- **Internal DSL para light-weight cases.** Ruby/Kotlin DSL.
- **External DSL com tooling (LSP, syntax highlight) para production.** Xtext, MPS.
- **DSL governance.** Quem define grammar + breaking change policy.
- **DSL evolution via versioning.**

### T2M

- **Code parsing para legacy migration.** TreeSitter, JavaParser, Roslyn.
- **LLM-based T2M com schema validation mandatory.** Pydantic, Zod, JSON Schema.
- **Instructor / TypeChat / Outlines** para structured outputs.
- **Eval suites para T2M output quality.**

### Boundary Estocastico/Deterministico (AI systems)

- **LLM produces validated structured output (PIM-level).**
- **Deterministic transformations materialize PSM.**
- **Schema validation as gate.**
- **Escapes resistidos como debito arquitetural.** Extend metamodel instead.
- **Eval-driven boundary maintenance.**

### Versionamento

- **SemVer per schema.**
- **Breaking change documented.**
- **Deprecation period enforced.**
- **Dual-write/dual-read durante migration.**
- **Schema Registry em production.**

### Multi-surface

- **Core de dominio unico.**
- **PSM per surface.**
- **Avoid duplicate domain logic per surface.**

### Integration

- **Canonical data model.**
- **PSM per vendor.**
- **ACL aplicado em cada vendor boundary.**

---

## Anti-padroes

### MDA mismatch

- **Modelagem ad-hoc em projeto complexo.** CIM/PIM/PSM confundidos.
- **PIM tied to specific platform.** Vaza PSM concerns.
- **PSM sem PIM precedente.** Direct platform modeling.

### Code generation

- **Manual API clients.** Manual coding de cliente OpenAPI/gRPC.
- **Schema retroativo.** Code first + schema generated apenas para docs.
- **Generator sem partial files / extension points.** Regenerate destroys customizations.
- **No version alignment** entre generator + schema.

### DSL

- **DSL sem tooling.** No syntax highlight, no LSP, no validation = developer experience pobre.
- **DSL evolution without versioning.** Breaking changes silenciosos.
- **DSL implementation sem governance.** Grammar drift.
- **External DSL sem clear value-add over internal DSL.** Reinvention.

### T2M

- **LLM-based T2M sem schema validation.** Stochastic output contamina structured side.
- **LLM extraction sem eval suite.** Quality drift.
- **T2M usado como source of truth (vs derived view).** Confused authority.

### Stochastic/Deterministic boundary

- **Stochastic output direto como artefato final.** Sem boundary deterministica = no rigor.
- **Escapes em PIM.** Campos livres tipo "freeform_text" permitem vazamento.
- **Branding inconsistente** porque deterministic layer ausente.
- **Regeneration de saidas custosa** porque boundary undefined.

### Versionamento

- **Schema sem semver.** Breaking changes invisible.
- **Breaking change sem deprecation period.** Consumers quebram em prod.
- **Dual-write/read ausente em migration grande.**

### Multi-surface

- **Domain logic duplicado per surface.** Drift inevitavel.
- **Each surface has own ad-hoc DTO.** Sem PSM disciplina.

---

## Gatilhos de deteccao

### Explicita

- **MDA termos:** "MDA", "Model-Driven Architecture", "CIM", "PIM", "PSM", "metamodel", "M2M", "M2T", "T2M", "OMG", "MOF", "Ecore", "EMF", "QVT", "ATL", "Acceleo".
- **DSL termos:** "DSL", "Domain-Specific Language", "internal DSL", "external DSL", "Xtext", "MPS", "ANTLR", "language workbench", "parser generator".
- **Code generation termos:** "OpenAPI Generator", "grpc-tools", "graphql-codegen", "JOOQ", "Hasura", "PostgREST", "Prisma generate", "JHipster", "Yeoman", "Cookiecutter", "Plop", "Hygen".
- **T2M termos:** "TreeSitter", "JavaParser", "Roslyn", "AST", "Babel", "ESLint custom", "Instructor", "TypeChat", "Outlines", "Function Calling".
- **AI/Stochastic-Deterministic boundary:** "stochastic layer", "deterministic layer", "structured outputs", "schema validation as gate", "escapes", "freeform".
- **Versioning termos:** "schema versioning", "Schema Registry", "SemVer per schema", "dual-write", "dual-read".
- **Multi-surface termos:** "core unico", "single domain core", "PSM per surface", "modelo canonico de integracao".

### Implicita

- **Briefing menciona "geracao de codigo":** code generation + M2T.
- **Briefing menciona "API contract":** OpenAPI/gRPC/GraphQL PSM.
- **Briefing menciona "legado" / "migration":** T2M legacy parsing.
- **Briefing menciona "IA gerando outputs":** Stochastic/Deterministic boundary.
- **Briefing menciona "multiplas superficies":** Core unico + PSM per surface.
- **Briefing menciona "integracoes B2B":** Canonical data model + PSM per vendor.
- **Briefing menciona "regeneracao barata":** Boundary + M2T disciplina.

---

## Heuristicas finais

### MDA

- **CIM/PIM/PSM em projetos complexos.**
- **PIM unico → multiplos PSMs.**
- **Metamodelo + validacao mandatory.**

### Code generation

- **Schema-first > code-first.**
- **Generator + Partial files.**
- **Codegen em CI.**

### DSL

- **Internal DSL light cases / External DSL production.**
- **Tooling mandatory (LSP, syntax highlight).**
- **Versioning + governance.**

### T2M

- **Schema validation mandatory em LLM-based T2M.**
- **Eval suites para quality.**

### Boundary AI

- **Stochastic produces validated model. Deterministic materializes.**
- **Schema as gate.**
- **Escapes resistidos.**

### Versionamento

- **SemVer per schema.**
- **Breaking + deprecation policy.**
- **Schema Registry em production.**

### Multi-surface

- **Core unico + PSM per surface.**
- **Canonical data model em integration.**

---

## Conexao com lentes irmas

### Upstream

- **Lente 1 — Domain.** Bounded contexts + ubiquitous language → CIM/PIM. T2M usa output de Event Storming.
- **Lente 12 — Integrations.** Contratos externos → PSM per vendor.

### Downstream

- **Lente 3 — Data.** PIM entities → DDL schemas. **Termos:** Entity, Aggregate, Value Object.
- **Lente 11 — Events.** PIM events → Avro/ProtoBuf schemas. **Termos:** Event Schema, Schema Registry.
- **Lente 7 — Components.** PSM → component types. **Termos:** Component, Type.
- **Lente 21 — Harness AI.** Stochastic/Deterministic boundary impl. **Termos:** Structured Outputs, Schema Validation.
- **Lente 31 — Surfaces.** Core unico → PSM per surface. **Termos:** PSM, Surface.

### Irmas Onda 4

- **Lente 9 — Variability** (`lens-09-variability`)
- **Lente 12 — Integrations** (`lens-12-integrations`)

### Vocabulario compartilhado

- **PIM / PSM** — lens-10 (canonical), lens-12 (API impl), lens-3 (data impl), lens-7 (component impl). Convencao: canonical aqui.
- **Metamodel / Schema** — lens-10 (canonical), lens-11 (event schemas), lens-3 (data schemas), lens-12 (API schemas). Convencao: canonical aqui.
- **DSL** — lens-10 (canonical), lens-01 (domain DSL), lens-09 (workflow/rules DSL). Convencao: canonical aqui.
- **T2M** — lens-10 (canonical), lens-01 (Event Storming reverso + LLM extraction). Convencao: canonical aqui.
- **Schema Registry** — lens-10 (PSM versioning), lens-11 (event schemas). Convencao: pattern aqui.
- **Stochastic/Deterministic Layer** — lens-10 (canonical), lens-21 (AI harness impl). Convencao: canonical aqui.
- **Structured Outputs / Function Calling** — lens-10 (T2M pattern), lens-21 (LLM impl). Convencao: pattern aqui.

### Anti-padroes de fronteira

- **Modelar API impl tecnica aqui.** Pertence a lens-12.
- **Modelar persistencia tecnica aqui.** Pertence a lens-3.
- **Modelar workflows tecnicos aqui.** Pertence a lens-13.
- **Modelar bounded context aqui.** Pertence a lens-01.

---

## Limites

- **API impl tecnica** — lens-12.
- **Persistencia tecnica** — lens-3.
- **Workflows tecnicos** — lens-13.
- **Domain modeling** — lens-01.
- **Event broker impl** — lens-11.
- **AI evals + RAG** — lens-21.
- **Stack code generator tools** — Stack Gate.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-10-structural/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 10)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-10/`
- **Agente da lente:** `agents/modeling/wave-4/lens-10-structural.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa partindo do framework canonical (taxonomy 30kB+). ~100 termos + 60 metodos/frameworks (MDA OMG 2001, MOF/UML/OCL/XMI/QVT, EMF + Sirius + Acceleo + ATL + Xtend/Xtext, Sparx EA, MetaEdit+, Generative Programming Czarnecki-Eisenecker 2000, Software Factories Greenfield-Short 2004, FOP, AspectJ, BPMN+DMN CIM, UML diagrams PIM, OpenAPI/gRPC/GraphQL/AsyncAPI/JSON Schema/Avro/Protobuf/TypeScript types/DDL PSM, OpenAPI Generator + protoc + graphql-codegen + JOOQ + Hasura + PostgREST + Prisma + JHipster + Yeoman + Cookiecutter + Plop + Hygen + Quicktype + NSwag + swagger-typescript-api M2T, ATL+QVT+Acceleo+ETL+Henshin M2M, TreeSitter+JavaParser+Roslyn+Babel+ESLint+spaCy T2M, Instructor+TypeChat+Outlines+Guidance LLM-T2M, Internal DSL Ruby/Kotlin/Scala/Groovy/Python + External DSL ANTLR/PEG.js/Peggy/Lark/Xtext/MPS/Spoofax/MontiCore, BPMN+DMN+GitHub Actions+Terraform HCL+Drools+OPA Rego+GraphQL SDL+Avro IDL+Cap'n Proto, MOF M0-M3, Ecore, Stochastic/Deterministic Boundary canonical, Schema Validation Gate, Escapes anti-pattern, Core Dominio Unico + Multi-PSM, Canonical Data Model EIP, ACL per vendor, SemVer per schema + Breaking Change Policy + Deprecation Period + Dual-write/read, TypeScript-first tRPC+Zod+ts-rest+Effect-TS, Schema-first Hasura+PostgREST+Supabase, Type-safe SQL Drizzle+Kysely+sqlc, Type-safe APIs Encore+Wasp, Codegen pipelines Buf+GraphQL Code Generator). 17 praticas + 18 anti-padroes + 7 categorias heuristicas + 5 lentes downstream + 7 termos compartilhados + 4 anti-padroes de fronteira + 7 limites. |
