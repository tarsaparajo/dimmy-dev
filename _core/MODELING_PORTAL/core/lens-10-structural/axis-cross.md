---
type: lens_portal_axis_cross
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

# Portal Axis-Cross — Lente 10: Modelagem Estrutural e Semantica

**Companheiro:** `_core/MODELING_PORTAL/core/lens-10-structural/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 10). Arquetipos representam combinacoes coerentes. Decisoes sobre **Adocao MDA + Fonte da verdade + Fronteira gerado/manual + DSL posture + Postura T2M + Boundary AI + Versionamento de contratos** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Adocao de MDA** | nao (ad hoc) / parcial / completa |
| **Fonte da verdade do modelo** | codigo manual / schema files versionados / DSL propria com gerador / banco de modelo em ferramenta MDA |
| **Fronteira gerado vs manual** | sem geracao / tipos+validadores / + clients+servers / amplo + partial files |
| **Posicao em DSL** | nao / internal Ruby/Kotlin / external com parser / external com tooling LSP / DSL embarcada / DSL externa com parser proprio / + tooling (LSP, syntax highlight) |
| **Postura T2M** | nao / parsing legado / extracao via LLM com validacao rigorosa |
| **Fronteira estocastico/deterministico em IA** | sem fronteira / fronteira presente / presente (IA produz modelo, codigo deterministico renderiza) |
| **Versionamento de contratos** | sem / SemVer / + breaking + deprecation / + dual-write/read |
| **CIM technique** | BPMN+DMN / UML Use Cases / Event Storming / Business Capability Maps / Concept Maps |
| **T2M LLM-based** | Instructor / TypeChat / Outlines / Guidance |
| **DSL tooling** | no LSP / syntax highlight only / LSP + linter |
| **Escape detection** | nao / opt-in / sistemico (lint freeform fields em PIM) |
| **Adocao de MDA explicita** | nao (modelagem ad hoc) / parcial / completa (CIM/PIM/PSM) |
| **Versionamento de contratos estruturais** | sem / SemVer / + breaking change policy + deprecation / + dual-write/dual-read durante migracao |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **MDA tooling product (v1.13.0+)** | nenhum / EMF+Sirius (Eclipse) / Acceleo / ATL / Xtext+Xtend / JetBrains MPS / Sparx Enterprise Architect / MetaEdit+ / Xtext / MPS / Sparx EA |
| **CIM technique primaria (v1.13.0+)** | BPMN 2.0 + DMN / UML Use Cases / Event Storming outputs / Business Capability Maps / Concept Maps |
| **PIM notation (v1.13.0+)** | UML Class Diagrams / + UML Sequence/State/Component / + OCL constraints / + Algebraic Data Types (FP) / + Type Theory / UML / OCL |
| **PSM coverage (v1.13.0+)** | REST only / + async (AsyncAPI) / + GraphQL SDL / + multi-protocol (REST + GraphQL + async + gRPC) / + GraphQL |
| **M2T tool primary (v1.13.0+)** | OpenAPI Generator / protoc / graphql-codegen / JOOQ / Hasura / PostgREST / Prisma generate / JHipster / Yeoman / Cookiecutter / Plop / Hygen / NSwag / swagger-typescript-api / Quicktype / Prisma |
| **M2M tool (v1.13.0+)** | nao / ATL (Atlas Transformation Language) / QVT (Queries/Views/Transformations OMG) / Acceleo / Epsilon Transformation Language (ETL) / Henshin (graph-based) / ETL |
| **T2M tool legacy (v1.13.0+)** | nao / TreeSitter / JavaParser / Roslyn (.NET) / Babel (JS) / ESLint custom rules / Stanford CoreNLP / spaCy |
| **T2M LLM-based modern (v1.13.0+)** | nao / Instructor (Python+Pydantic) / TypeChat (Microsoft TS) / Outlines (constrained generation) / Guidance |
| **LLM Structured Output strategy (v1.13.0+)** | nao / Function Calling (OpenAI) / JSON mode / Tool Use (Anthropic) / Constrained Generation |
| **DSL internal variant (v1.13.0+)** | nao / Ruby DSL (Rails routes/RSpec/Capistrano) / Kotlin DSL (Gradle/Ktor/Anko) / Scala DSL (Spark/Akka HTTP/slick) / Groovy DSL (Gradle/Spock) / Python DSL (SQLAlchemy) / Ruby / Kotlin / Scala / Groovy / Python |
| **DSL external tool (v1.13.0+)** | nao / ANTLR / PEG.js / Peggy / Lark / Xtext+Xtend / JetBrains MPS (projectional) / Spoofax / MontiCore / Xtext / MPS |
| **DSL tooling maturity (v1.13.0+)** | no LSP / syntax highlight only / LSP + linter + validation |
| **Workflows DSL (v1.13.0+)** | nao / BPMN 2.0 + DMN / GitHub Actions YAML / Terraform HCL / proprio / none |
| **Rules DSL (v1.13.0+)** | nao / Drools / OPA Rego / Cedar (AWS) / proprio |
| **Schema DSL (v1.13.0+)** | GraphQL SDL / Protocol Buffers / Avro IDL / Cap'n Proto / ProtoBuf |
| **MOF compliance level (v1.13.0+)** | no MOF awareness / EMOF (Essential) / CMOF (Complete) |
| **Ecore adoption (v1.13.0+)** | nao / opt-in / sistemico (EMF-based) |
| **Schema Registry product (v1.13.0+)** | none / Confluent Schema Registry / Apicurio / AWS Glue Schema Registry / Azure Schema Registry / IBM Event Streams Schema Registry / Confluent / AWS Glue |
| **TypeScript-first stack (v1.13.0+)** | nao / tRPC / Zod / ts-rest / Effect-TS / Drizzle / Kysely / Encore.dev / Wasp / Encore |
| **Type-safe SQL stack (v1.13.0+)** | nao / Drizzle ORM / Kysely / sqlc (Go) / SQLAlchemy 2.0 typed |
| **Schema-first stack (v1.13.0+)** | nao / Hasura / PostgREST / Supabase |
| **Escape detection em PIM (v1.13.0+)** | nao / opt-in / sistemico (lint freeform fields como `additional_notes`, `freeform_text`) |
| **Eval suite para T2M LLM (v1.13.0+)** | nao / opt-in / sistemico (golden datasets + regression suites per transformation) |
| **Multi-PSM strategy (v1.13.0+)** | single PSM / multiple PSMs per surface (web + mobile + API) / canonical model + PSM per vendor (Salesforce/HubSpot/SAP/webhooks/filas) |
| **Stochastic/Deterministic Layer canonical (v1.13.0+)** | sem fronteira (IA produz output final) / fronteira parcial / sistemica (Stochastic produces validated PIM; Deterministic transforms to PSM + materializes M2T) |
| **Schema Validation as Gate (v1.13.0+)** | nao / JSON Schema / Pydantic (Python) / Zod (TS) / proprio |
| **Generative Programming adoption (v1.13.0+)** | nao / Czarnecki-Eisenecker 2000 principles aplicados |
| **Software Factories adoption (v1.13.0+)** | nao / Greenfield-Short 2004 Microsoft |
| **Feature-Oriented Programming (FOP) (v1.13.0+)** | nao / opt-in |
| **Aspect-Oriented Programming (AspectJ) (v1.13.0+)** | nao / opt-in / sistemico em cross-cutting |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Code-First / Ad-Hoc (No MDA)

**Combinacao:**
- Adocao de MDA: nao
- Fonte da verdade: codigo manual
- Fronteira gerado/manual: sem geracao
- DSL: nao
- T2M: nao
- Boundary AI: sem fronteira (IA produz output final)
- Versionamento: sem ou SemVer informal
- MDA tooling: nenhum
- Schema Registry: none

**Quando aplica:**
- MVP early stage
- Single platform
- Time pequeno
- Sem multi-surface

**Tradeoffs:**
- Simplicity maxima.
- Refactor caro ao adicionar segunda surface.
- Schema drift inevitavel ao crescer.

---

### Arquetipo B — Schema-First Pragmatic (Mainstream)

**Combinacao:**
- Adocao de MDA: parcial
- Fonte da verdade: schema files versionados (OpenAPI/GraphQL/ProtoBuf)
- Fronteira gerado/manual: tipos + validadores + clients gerados
- DSL: nao OR internal DSL (Kotlin/Ruby) light
- T2M: nao OR parsing legado opt-in
- Boundary AI: fronteira presente (LLM produces validated JSON)
- Versionamento: SemVer + breaking change documented
- MDA tooling: nenhum (schema-first via OpenAPI/GraphQL Codegen)
- CIM technique: Event Storming + UML Use Cases
- PIM notation: UML class + Algebraic Data Types
- PSM coverage: REST + async
- M2T tool: OpenAPI Generator + graphql-codegen + Prisma
- T2M LLM-based: Instructor OR TypeChat opt-in
- LLM Structured Output: Function Calling
- DSL internal: Kotlin DSL OR Ruby DSL
- Schema Registry: Confluent OR AWS Glue
- TypeScript-first: tRPC + Zod
- Escape detection: opt-in
- Eval suite T2M: opt-in
- Multi-PSM: multiple PSMs per surface (REST + GraphQL)

**Quando aplica:**
- B2B SaaS mainstream
- Multi-surface (web + mobile)
- Multi-language API consumers
- AI-augmented features (not AI-native)

**Tradeoffs:**
- Investment proporcional.
- Schema-first previne drift.
- LLM com schema validation = AI rigor + flexibility.

---

### Arquetipo C — Full MDA / Enterprise

**Combinacao:**
- Adocao de MDA: completa (CIM/PIM/PSM disciplina sistemica)
- Fonte da verdade: DSL propria com gerador OR banco de modelo MDA
- Fronteira gerado/manual: amplo + partial files
- DSL: external com tooling LSP
- T2M: parsing legado + LLM extraction com validacao
- Boundary AI: sistemico (Stochastic produces validated model; Deterministic materializes)
- Versionamento: SemVer + breaking + deprecation + dual-write/read
- MDA tooling: EMF + Sirius + Acceleo + ATL OR Sparx EA
- CIM: BPMN 2.0 + DMN + Event Storming + Business Capability Maps
- PIM: UML + OCL + Algebraic Data Types
- PSM coverage: multi-protocol (REST + GraphQL + async + gRPC)
- M2T: OpenAPI Generator + protoc + graphql-codegen + JHipster
- M2M: ATL OR QVT
- T2M legacy: TreeSitter + JavaParser + Roslyn
- T2M LLM: Instructor + TypeChat + Outlines + Guidance
- LLM Structured Output: Tool Use + Constrained Generation
- DSL internal: Kotlin DSL para infra config
- DSL external: Xtext OR MPS
- DSL tooling: LSP + linter + syntax highlight
- Workflows DSL: BPMN + DMN
- Rules DSL: Drools OR OPA Rego
- Schema DSL: ProtoBuf + Avro IDL
- MOF compliance: CMOF
- Ecore adoption: sistemico
- Schema Registry: Confluent enterprise
- TypeScript-first: full stack (tRPC + Zod + Drizzle + Encore)
- Escape detection: sistemico (lint policy)
- Eval suite T2M: sistemico (golden datasets)
- Multi-PSM: canonical model + PSM per vendor

**Quando aplica:**
- Enterprise large-scale
- Multi-team multi-domain
- Compliance heavy
- Multi-vendor integration
- AI-Native production

**Tradeoffs:**
- Disciplina sistemica garantida.
- Onboarding longo.
- Tooling investment alto.

---

### Arquetipo D — AI-Native (Stochastic/Deterministic Boundary Heavy)

**Combinacao:**
- Adocao de MDA: parcial (PIM-centered)
- Fonte da verdade: schema files (Pydantic / Zod / JSON Schema)
- Fronteira gerado/manual: tipos + validadores + LLM structured outputs
- DSL: nao OR DSL para prompt templates
- T2M: LLM extraction sistemica com validacao rigorosa
- Boundary AI: sistemico canonical (Stochastic produces validated PIM; Deterministic materializes)
- Versionamento: SemVer per schema + dual-write durante migration
- T2M LLM tools: Instructor (Pydantic) OR TypeChat (TS) OR Outlines (constrained)
- LLM Structured Output: Function Calling + Constrained Generation
- Schema validation gate: mandatory pre e pos LLM call
- Eval suite T2M: sistemico (Ragas + DeepEval + custom golden datasets)
- Escape detection: sistemica (lint freeform fields)
- Multi-PSM: PSM per output type (PDF, HTML, app nativo, EPUB)

**Quando aplica:**
- Produtos AI-Native onde IA produz outputs estruturados
- Sistemas com regeneracao barata de saidas (book generation, report generation)
- Branding consistency mandatory

**Tradeoffs:**
- Boundary garante rigor + flexibilidade criativa.
- Schema validation overhead em latency.
- Eval suites mandatorias.

---

### Arquetipo E — DSL-Heavy Platform (Workflow / Rules Platform)

**Combinacao:**
- Adocao de MDA: completa
- Fonte da verdade: DSL propria com gerador
- DSL: external com tooling LSP completo
- DSL external tool: Xtext OR MPS OR MontiCore
- DSL tooling: LSP + linter + syntax highlight
- Workflows DSL: BPMN + DMN custom extensions
- Rules DSL: Drools OR OPA Rego OR proprio
- Schema DSL: GraphQL SDL + ProtoBuf
- M2T: heavy code generation
- Versionamento: DSL versioning + governance

**Quando aplica:**
- Workflow platforms (Camunda-like, n8n, Zapier-like)
- Rule engines (commercial)
- Low-code/No-code platforms
- Domain-specific platforms

**Tradeoffs:**
- DSL maximiza expressividade no dominio.
- DSL governance + evolution overhead.
- LSP tooling investment significativo.

---

### Arquetipo F — Headless / Multi-Surface (Core Unico)

**Combinacao:**
- Adocao de MDA: parcial focada em multi-surface
- Fonte da verdade: schema files (OpenAPI + GraphQL)
- Multi-PSM: canonical model + PSM per surface
- PSM coverage: REST + GraphQL + mobile-optimized
- M2T tool: OpenAPI Generator + GraphQL Code Gen + per-platform clients
- DSL: nao OR light internal
- Schema-first stack: Hasura OR PostgREST
- TypeScript-first: tRPC + Zod
- Versionamento: SemVer per schema

**Quando aplica:**
- Headless commerce (MACH)
- Multi-surface products (web + mobile + extension)
- API-first products

**Tradeoffs:**
- Core unico evita drift.
- PSM per surface permite otimizacao.
- Coordination overhead entre surfaces.

---

### Arquetipo G — Integration-Heavy / Canonical Model

**Combinacao:**
- Adocao de MDA: parcial
- Multi-PSM: canonical model + PSM per vendor (Salesforce, HubSpot, SAP, etc)
- ACL aplicado em cada vendor boundary
- M2M: ATL OR QVT para vendor transformations
- Schema Registry: Confluent
- T2M legacy: parsing vendor schemas

**Quando aplica:**
- B2B com multi-vendor integration
- Middleware platforms
- iPaaS (integration platform as service)

**Tradeoffs:**
- Canonical model evita vendor lock-in.
- ACL maintenance per vendor.

---

## Anti-padroes cruzados

### MDA mismatch

- **Ad-hoc em projeto complexo.** CIM/PIM/PSM confundidos.
- **PIM tied to platform.** Vaza PSM concerns.
- **PSM sem PIM precedente.**

### Code generation mismatch

- **Manual API clients.** Sem codegen OpenAPI/gRPC.
- **Schema retroativo.** Code first + schema generated apenas para docs.
- **Generator sem partial files.** Regenerate destroys customizations.

### DSL mismatch

- **DSL sem tooling.** Bad developer experience.
- **DSL evolution sem versioning.** Breaking changes silenciosos.
- **External DSL sem clear value-add.** Reinvention.

### T2M mismatch

- **LLM-based T2M sem schema validation.** Stochastic contamina structured side.
- **LLM extraction sem eval suite.** Quality drift.
- **T2M como source of truth.** Confused authority.

### Stochastic/Deterministic boundary mismatch

- **Stochastic output direto como artefato final.** No rigor.
- **Escapes em PIM.** Campos livres permitem vazamento de apresentacao.
- **Branding inconsistente.** Deterministic layer ausente.
- **Regeneration custosa.** Boundary undefined.

### Versionamento mismatch

- **Schema sem semver.** Breaking changes invisible.
- **Breaking change sem deprecation.** Consumers quebram em prod.
- **Dual-write/read ausente em migration grande.**

### Multi-surface mismatch

- **Domain logic duplicado per surface.** Drift inevitavel.
- **Ad-hoc DTO per surface.** Sem PSM disciplina.

### Integration mismatch

- **Sem canonical model em multi-vendor.** Coupling alto a vendor schemas.
- **ACL ausente em vendor boundary.** Vendor model contamina dominio.

---

## Heuristicas de calibracao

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

## Regras de combinacao invalida (R1-R15)

### R1 — Stochastic output direto como artefato final
- **Padrao:** `ai_produces_output == "direct_final" AND boundary_estocastico_deterministico == "sem"`
- **Acao:** PAUSAR. Sem boundary = no rigor.

### R2 — Escapes em PIM
- **Padrao:** `pim_has_freeform_fields == true AND escape_detection == "nao"`
- **Acao:** AVISAR. Apresentacao vazara para conteudo. Extend metamodel.

### R3 — LLM-based T2M sem schema validation
- **Padrao:** `t2m_llm_based == true AND schema_validation_gate == "nao"`
- **Acao:** PAUSAR. Stochastic contamina structured side.

### R4 — Schema sem semver
- **Padrao:** `production == true AND schema_versioning == "sem"`
- **Acao:** AVISAR. Breaking changes invisiveis.

### R5 — Breaking change sem deprecation
- **Padrao:** `schema_change_type == "breaking" AND deprecation_period == "nao"`
- **Acao:** PAUSAR. Consumers quebram em prod.

### R6 — Manual API clients
- **Padrao:** `api_consumers_count >= 3 AND api_clients == "manual"`
- **Acao:** AVISAR. Use OpenAPI/gRPC Generator.

### R7 — DSL sem tooling
- **Padrao:** `dsl_external == true AND dsl_tooling == "no_lsp"`
- **Acao:** AVISAR. Bad developer experience.

### R8 — PSM sem PIM
- **Padrao:** `mda_adoption == "parcial" AND psm_first == true`
- **Acao:** AVISAR. Direct platform modeling.

### R9 — Domain logic duplicado per surface
- **Padrao:** `multi_surface == true AND single_domain_core == false`
- **Acao:** PAUSAR. Drift inevitavel.

### R10 — Sem canonical model em multi-vendor
- **Padrao:** `vendor_count >= 3 AND canonical_data_model == "nao"`
- **Acao:** AVISAR. Vendor coupling alto.

### R11 — Eval suite ausente em T2M LLM production
- **Padrao:** `t2m_llm == "production" AND eval_suite == "nao"`
- **Acao:** PAUSAR. Quality drift.

### R12 — Generator sem partial files
- **Padrao:** `code_generation == true AND extension_points == "nao"`
- **Acao:** AVISAR. Regenerate destroys customizations.

### R13 — Dual-write/read ausente em migration grande
- **Padrao:** `schema_migration == "major" AND dual_write_read == "nao"`
- **Acao:** PAUSAR. Breaking transition.

### R14 — External DSL sem clear value-add
- **Padrao:** `external_dsl == true AND value_over_internal == "unclear"`
- **Acao:** AVISAR. Reinvention.

### R15 — MDA tooling sem schema-first stack moderno
- **Padrao:** `enterprise_mda_tooling == true AND modern_schema_first == "nao"`
- **Acao:** AVISAR. Heavyweight without benefit.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-10-structural/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 10)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-10/`
- **Agente da lente:** `agents/modeling/wave-4/lens-10-structural.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross 22kB+). 7 arquetipos (A=Code-First Ad-Hoc, B=Schema-First Pragmatic Mainstream, C=Full MDA Enterprise, D=AI-Native Boundary Heavy, E=DSL-Heavy Platform, F=Headless Multi-Surface Core Unico, G=Integration-Heavy Canonical Model). 7 categorias anti-padroes cruzados. 7 categorias heuristicas. 15 regras invalidas R1-R15. |
