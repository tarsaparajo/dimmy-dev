---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 29
lens_slug: "content"
lens_name: "Modelagem de Knowledge Management e Conteudo"
wave: 5
portal_version: "1.3.0"
last_updated_at: "2026-07-17"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 29: Modelagem de Knowledge Management e Conteudo

**Companheiro:** `_core/MODELING_PORTAL/core/lens-29-content/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 29). Arquetipos representam combinacoes coerentes. Decisoes sobre **CMS + Content Model + Workflow + i18n + SSOT + RAG content + Knowledge Capture + Multi-channel delivery** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **CMS** | sem (conteudo no codigo) / tradicional acoplado / headless / + multi-tenant white-label / sem CMS / + multi-tenant para branco-rotulado |
| **Content model** | informal / objetos com schema / + relacoes / + variantes persona/locale / objetos editoriais com schema |
| **Workflow publicacao** | sem / draft → published / + revisao / + aprovacao legal |
| **i18n** | single / multi com fallback / + adaptacao cultural |
| **SSOT (Single Source of Truth)** | nao duplicado / parcial / sistemico |
| **RAG content** | nao / + tags chunking / + reindexacao programada / + qualidade editorial verified por evals |
| **Conhecimento tacito** | nao / wiki / + processo captura offboarding / + ritual captura continua |
| **Entrega por superficie** | mesmo conteudo cross-surface (liga lens-31) |
| **Internacionalizacao** | single-locale / multi-locale com fallback / + adaptacao cultural (liga com Lente 5). **Pre-decidido por `metadata.yaml#product_locales` — ver nota canonica acima da onda.** |
| **Fonte unica de verdade** | nao / parcial / sistemica |
| **Governanca de conhecimento tacito** | vive em cabecas / wiki / + processo de captura em offboarding / + ritual de captura continua |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Content Strategy framework (v1.13.0+)** | ad-hoc / Halvorson 2009 / + Content Design GDS / + Content Operations (ContentOps) / Content Strategy (Halvorson 2009) / + Content Design GDS UK Sarah Richards / + Content Engineering (Cruce-Howell-Atherton) |
| **Documentation framework (v1.13.0+)** | ad-hoc / Diataxis Procida 4-category (Tutorials / How-to / Reference / Explanation) / + The Good Docs Project / How-to Guides problem-oriented / Reference information-oriented / Explanation understanding-oriented) / + Write the Docs / + Docs-as-Code |
| **Documentation hosting (v1.13.0+)** | ad-hoc / ReadMe / Mintlify / GitBook / Docusaurus / VitePress / MkDocs / Sphinx / Nextra / Document360 / Astro Starlight |
| **Static Site Generator for docs (v1.13.0+)** | nao / Docusaurus (Meta) / VitePress (Vue) / Astro Starlight / Nextra (Next.js) / MkDocs (Python) / Sphinx (Python RST) / Hugo (Go fast) / Jekyll (Ruby) / Eleventy 11ty / Hexo Node.js / Hexo |
| **Markdown extension (v1.13.0+)** | CommonMark / GFM (GitHub Flavored) / MDX (Markdown+JSX component-embeddable) / Markdoc (Stripe schema-driven) / Markdown basico |
| **Technical content markup (v1.13.0+)** | Markdown / + DITA XML / DocBook XML / AsciiDoc / reStructuredText (Python) |
| **Headless CMS product (v1.13.0+)** | nao / Strapi (open source) / Sanity GROQ / Contentful enterprise / Storyblok visual editing / Hygraph GraphQL / Payload TypeScript-first / Directus open source / Ghost publishing / Prismic slice-based / DatoCMS enterprise / Builder.io visual+AI / Tina CMS git-based / Decap CMS formerly Netlify CMS / Webiny serverless / KeystoneJS / Sanity (GROQ query language) / Contentful (enterprise cloud-native) / Storyblok (visual editing block-based) / Hygraph (GraphQL CMS formerly GraphCMS) / Payload (TypeScript-first self-hosted) / Directus (open source database-first) / Ghost (publishing-focused) / Prismic (slice-based visual) / DatoCMS (enterprise) / Builder.io (visual + AI) / Tina CMS (git-based) / Decap CMS (formerly Netlify CMS git-based) / Webiny (serverless) / Sveltia CMS |
| **Help Center product (v1.13.0+)** | nao / Zendesk Guide / Help Scout Docs / Intercom Articles / Document360 / HelpJuice / Front Knowledge Base |
| **Style Guide adoption (v1.13.0+)** | ad-hoc / Microsoft Style Guide / Google Developer Documentation / Apple Style / 18F US Government / AP Style / Chicago Manual / MailChimp Content / Atlassian Design / GitLab / Apple Style Guide / 18F Content Guide (US Government) / Chicago Manual of Style / MailChimp Content Style Guide / Atlassian Design System Writing / GitLab Style Guide |
| **Tone of Voice framework (v1.13.0+)** | nao / 4 dimensions Nielsen Norman (Funny/Formal/Respectful/Enthusiastic) / custom / custom enterprise |
| **Prose linter (v1.13.0+)** | nao / Vale (CI-friendly) / Textlint / Hemingway Editor / Grammarly / ProWritingAid / write-good / alex (inclusive language) |
| **Readability targets (v1.13.0+)** | nao / Flesch-Kincaid / + Gunning Fog / SMOG / Coleman-Liau / Dale-Chall / Flesch-Kincaid Grade Level / + Gunning Fog Index / + SMOG Index / + Dale-Chall Readability Score |
| **i18n library (v1.13.0+)** | nao / i18next foundational / react-intl FormatJS / next-intl Next.js-focused / vue-i18n / angular i18n / Mozilla Fluent advanced / ICU MessageFormat plural+gender+select / Polyglot Airbnb / LinguiJS / react-intl (FormatJS Yahoo/Meta) / next-intl (Next.js focused) / Mozilla Fluent (advanced) / ICU MessageFormat (plural+gender+select) / Polyglot (Airbnb) |
| **Translation file format (v1.13.0+)** | gettext (.po/.mo) / XLIFF (XML OASIS) / JSON i18n modern / YAML i18n Rails / TMX Translation Memory eXchange / CSV / JSON i18n (modern) / YAML i18n (Rails-style) / TMX (Translation Memory eXchange) |
| **TMS product (v1.13.0+)** | nao / Lokalise modern / Crowdin open source friendly / Phrase (Memsource) enterprise / Smartling enterprise / Transifex open source / POEditor lightweight / Weblate open source self-hosted / Tolgee developer-focused / Lokalise (modern) / Crowdin (open source friendly) / Phrase (formerly PhraseApp/Memsource enterprise) / Smartling (enterprise) / Transifex (open source) / POEditor (lightweight) / Localize (modern) / Weblate (open source self-hosted) / Tolgee (developer-focused) |
| **RAG chunking strategy (v1.13.0+)** | nao / Fixed-size / Semantic / Recursive / Document-level / Sentence-level / Sliding window / Hierarchical / Fixed-size chunking (N tokens) / Semantic chunking (meaning boundaries) / Recursive chunking (hierarchical) / Document-level chunking (whole document) / Sentence-level chunking (per sentence) / Hierarchical chunking (parent+children) |
| **RAG embedding model (v1.13.0+)** | nao / OpenAI text-embedding-3-large / text-embedding-3-small / ada-002 legacy / Cohere embed-v3 / BGE Beijing Academy / Sentence Transformers / Voyage AI / JinaAI / Nomic Embed / ada-002 (legacy) / BGE (Beijing Academy of AI) / Voyage AI embeddings / JinaAI embeddings |
| **RAG vector store (v1.13.0+)** | nao / Pinecone managed / Weaviate open source / Qdrant / Chroma / Milvus / Vespa / pgvector Postgres / Vald CNCF / Pinecone (managed) / Weaviate (open source + managed) / pgvector (Postgres extension) / Vald (CNCF) |
| **RAG hybrid search (v1.13.0+)** | nao / vector only / + BM25 keyword combined |
| **RAG re-ranking (v1.13.0+)** | nao / Cohere Rerank / Cross-encoder models / ColBERT |
| **Retrieval framework (v1.13.0+)** | nao / LangChain Retrievers / LlamaIndex / Haystack deepset / Haystack (deepset) |
| **Knowledge graph product (v1.13.0+)** | nao / Neo4j property graph / TigerGraph distributed / Amazon Neptune managed / ArangoDB multi-model / Neo4j (property graph) / TigerGraph (distributed) / Amazon Neptune (managed) / ArangoDB (multi-model) |
| **Schema.org / JSON-LD adoption (v1.13.0+)** | nao / opt-in landing pages / sistemic em product+landing+blog |
| **DAM product (v1.13.0+)** | nao / Cloudinary modern + transformations / Bynder / Brandfolder / Adobe Experience Manager Assets / Frontify / CELUM / Cloudinary (modern DAM + transformations) |
| **CDN for content (v1.13.0+)** | nao / Cloudflare / Fastly / Akamai / AWS CloudFront / Bunny CDN |
| **Content versioning (v1.13.0+)** | nao / Git-based CMS (Tina CMS / Decap formerly Netlify CMS / Sveltia) / Headless CMS versioning (Contentful, Storyblok) |
| **Content personalization (v1.13.0+)** | nao / persona-based / locale-based / context-aware / Optimizely Content Recommendations / Adobe Target / persona-based delivery / locale-based delivery / context-aware delivery |
| **Editorial Calendar (v1.13.0+)** | nao / CoSchedule marketing / Airtable custom workflows / Asana / Trello generic / Editorial Workflows in CMS (Storyblok Flows, Sanity Workflows, Contentful Workflows) / CoSchedule (marketing) / Airtable (custom workflows) / Trello (generic) / ContentSnare (content collection) |
| **Content Analytics (v1.13.0+)** | nao / Google Analytics GA4 / Plausible privacy-first / Fathom / PostHog product / Hotjar heatmaps / Microsoft Clarity free heatmaps / Plausible (privacy-first) / PostHog (product analytics) / Hotjar (heatmaps) / Microsoft Clarity (free heatmaps) |
| **AI Content tooling (v1.13.0+)** | nao / Jasper.ai / Copy.ai / Notion AI / Lex.page / Sudowrite fiction / Writer.com enterprise / Sudowrite (fiction) / Writer.com (enterprise AI) |
| **AI Content Detection (v1.13.0+)** | nao / GPTZero / Originality.ai / Copyleaks / Turnitin / Copyleaks AI Detector / Turnitin AI Detection |
| **Content Modeling principles (v1.13.0+)** | ad-hoc / Designing Connected Content (Hane-Atherton 2017 10 principles) / + Channel-Agnostic Content |
| **Knowledge graph for content (v1.13.0+)** | nao / Schema.org / Wikidata IDs canonical entity linking / Entity Linking |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Eixos novos v1.53.0+

Dois territorios que a arquitetura de conteudo atravessa mas que os eixos web-centricos v1.13.0+ (i18n library, Translation file format, TMS) nao cobriam: (a) a **localizacao nativa por plataforma** — apps iOS/Android/desktop tem sistemas de recurso proprios (`.strings`/stringsdict, resource values/quantity strings, resource bundles), que ate v1.52.0 viviam so no `_core/ABSTRACTION/{mobile,desktop-native}/AXES_CATALOG.md` e nunca chegavam a esta lente; e (b) a **postura de chaves de i18n desde o dia 1** — quando o produto planeja locales futuros (mesmo comecando monolingue), o conteudo nasce externalizado em chaves + tokens do locale primario, para que a futura branch `i18n-*` apenas traduza, sem refatorar strings hardcoded. Termos capability-level; literais de plataforma permitidos como opcoes.

| Eixo | Opcoes | Nota |
|------|--------|------|
| **Native-platform localization (v1.53.0+)** | web message catalog (arquivos de locale por chave) / iOS .strings + stringsdict (quantity strings) / Android resource values + quantity strings / desktop resource bundles / fallback chain por plataforma | complementa os eixos web-centricos v1.13.0+ (i18n library / Translation file format / TMS); produto multi-superficie decide por superficie; congelado na Fase 2 da stack e resolvido em runtime via Context7 |
| **Chaves de i18n desde o dia 1 (v1.53.0+)** | nao (single-locale para sempre) / quando multi-locale hoje (len(supported) > 1) / quando multi-locale hoje OU expansao planejada (expansion_strategy == i18n_via_branches) | Pre-decidido por `metadata.yaml#product_locales` — ver nota canonica acima da onda. O conteudo nasce externalizado (chaves + tokens do locale primario nos arquivos de locale) para que a futura branch i18n-* apenas traduza. Enforced na implementacao via a clausula §9 do AGENTS.md gerado + finding `i18n_externalization_gap` |

## Eixos novos v1.54.0+

O conteudo escrito de um produto vai muito alem do CMS e da copy on-page que os eixos anteriores cobrem. Todo artefato cujo valor primario e o TEXTO — lido por um humano ou por um modelo — precisa de autor: e-mails e notificacoes, mensagens de erro, system prompts e descricoes de tools dos agentes-do-produto, prompts de guardrails estocasticos, rubricas de judge, itens de golden dataset, descricoes de campos de schema e textos de erro de API, termos de uso e politica de privacidade, macros de suporte e help center, alem do que for especifico daquele projeto e nao cabe em nenhuma categoria previa. As familias canonicas dessa taxonomia aberta (F1 transacional/UX, F2 model-facing, F3 schema-como-conteudo, F4 legal/institucional, F5 suporte/ajuda, F6 projeto-especifico) vivem em `skills/content-writing-protocol/SKILL.md`. Estes dois eixos decidem (a) se o projeto ENUMERA essas superficies antes da implementacao e (b) quem autora o conteudo legal.

| Eixo | Opcoes | Nota |
|------|--------|------|
| **Content surface inventory 360 (v1.54.0+)** | nao inventariar / inventario das superficies obvias (F1 transacional-UX) / inventario 360 por familia F1-F6 com gate do operador | Familias canonicas em `skills/content-writing-protocol/SKILL.md`. O inventario ENUMERA (nao escreve) as pecas de conteudo com fonte de substancia + dono de autoria + sensibilidade; espelha o inventario de paginas do wireframe-method (o operador aprova a lista antes do detalhamento; idempotente na reentrada). Consumido pelo `sdd-slice` ao derivar o content_profile (§14 da slice-spec); a autoria acontece na implementacao |
| **Legal & institutional content authorship (v1.54.0+)** | operador fornece texto pronto / plugin rascunha com revisao juridica humana obrigatoria / hibrido por artefato | Cobre termos de uso, politica de privacidade e consent copy. O rascunho ancora nas Lentes 20 (governance) e 28 (privacy) modeladas — nunca em invencao. Todo texto legal carrega human-gate obrigatorio + disclaimer explicito de que nao e aconselhamento juridico. A pagina `page_kind: legal` do inventario de wireframes ganha autor de TEXTO por esta rota |

## Arquetipos canonicos

### Arquetipo A — No CMS Content-in-Code

**Combinacao:**
- CMS: sem (conteudo no codigo)
- Content model: informal
- Workflow publicacao: sem (commit do dev)
- i18n: single-locale
- SSOT: nao duplicado (apenas em codigo)
- RAG content: nao
- Conhecimento tacito: nao captured
- Content Strategy: ad-hoc
- Markdown extension: Markdown basico
- Static Site Generator: opt-in (Hugo / Jekyll simple)

**Quando aplica:**
- MVP / Pre-PMF
- Internal tools sem conteudo publico
- Single dev / Time pequeno
- Conteudo estatico minimo

**Tradeoffs:**
- Velocity inicial.
- Refactor inevitavel ao crescer.
- Sem content team enabled.

---

### Arquetipo B — Mainstream Headless CMS Multi-Locale

**Combinacao:**
- CMS: headless
- Content model: objetos com schema + variantes persona/locale
- Workflow publicacao: + revisao
- i18n: multi-locale com fallback + adaptacao cultural
- SSOT: sistemico
- RAG content: + tags para chunking + reindexacao programada
- Conhecimento tacito: wiki
- Entrega por superficie: cross-surface (web + app + email)
- Content Strategy: Halvorson 2009
- Documentation framework: Diataxis
- Documentation hosting: Docusaurus OR Mintlify
- Static Site Generator: Docusaurus
- Markdown extension: MDX
- Headless CMS product: Sanity OR Storyblok (visual editing)
- Style Guide adoption: Microsoft + 4 dimensions Tone of Voice
- Prose linter: Vale em CI
- Readability targets: Flesch-Kincaid
- i18n library: next-intl + ICU MessageFormat
- Translation file format: JSON i18n
- TMS product: Lokalise OR Crowdin
- RAG chunking: Recursive + Semantic
- RAG embedding model: OpenAI text-embedding-3-large
- RAG vector store: Pinecone OR pgvector
- RAG hybrid search: vector + BM25
- RAG re-ranking: opt-in Cohere Rerank
- Schema.org / JSON-LD: opt-in landing pages
- DAM product: Cloudinary
- CDN for content: Cloudflare
- Content versioning: Headless CMS versioning
- Content Analytics: GA4 + PostHog
- Editorial Calendar: Airtable

**Quando aplica:**
- B2B SaaS mainstream
- Multi-locale 3-5
- Content team enabled
- AI features moderadas (RAG basico)

**Tradeoffs:**
- Investment proporcional.
- Stack canonical moderno.
- Sanity / Storyblok visual editing.

---

### Arquetipo C — Enterprise Multi-Tenant White-Label CMS

**Combinacao:**
- CMS: + multi-tenant white-label
- Content model: + relacoes + variantes persona/locale + tenant-specific
- Workflow publicacao: + aprovacao legal + SLA editorial
- i18n: + adaptacao cultural por mercado (10+ locales + RTL)
- SSOT: sistemico cross-tenant
- RAG content: + qualidade editorial verified por evals
- Conhecimento tacito: + ritual captura continua + Decision Records
- Entrega por superficie: cross-surface multi-tenant
- Content Strategy: Halvorson + Content Operations
- Documentation framework: Diataxis + The Good Docs
- Documentation hosting: Mintlify + zeroheight DS docs
- Static Site Generator: Astro Starlight enterprise
- Markdown extension: MDX + Markdoc
- Technical content markup: + DITA para technical heavy
- Headless CMS product: Contentful enterprise OR Sanity
- Help Center product: Zendesk Guide enterprise
- Style Guide adoption: Microsoft + custom enterprise
- Tone of Voice: 4 dimensions + per-tenant adaptation
- Prose linter: Vale + alex (inclusive language) em CI
- Readability targets: Flesch-Kincaid + Gunning Fog
- i18n library: Mozilla Fluent advanced + ICU
- Translation file format: XLIFF (enterprise standard)
- TMS product: Smartling enterprise OR Phrase
- RAG chunking: Recursive + Semantic + Hierarchical
- RAG embedding model: OpenAI + Cohere dual
- RAG vector store: Pinecone enterprise + pgvector hybrid
- RAG hybrid search: sistemic + BM25
- RAG re-ranking: Cohere Rerank sistemic
- Retrieval framework: LangChain Retrievers
- Knowledge graph: Neo4j + Schema.org canonical entities
- Schema.org / JSON-LD: sistemic em product+landing+blog
- DAM product: Adobe AEM Assets OR Cloudinary enterprise
- CDN for content: Cloudflare + Akamai dual
- Content versioning: Contentful versioning
- Content personalization: Adobe Target sistemic
- Editorial Calendar: CoSchedule + Editorial Workflows in CMS
- Content Analytics: GA4 + PostHog + Hotjar + Microsoft Clarity
- AI Content tooling: Writer.com enterprise

**Quando aplica:**
- Enterprise multi-brand / white-label
- Multi-tenant content delivery
- Compliance heavy (regulated content)
- Multi-locale 10+

**Tradeoffs:**
- Operational complexity alta.
- Investment significativo.
- Multi-tenant content governance.

---

### Arquetipo D — Documentation-Heavy Diataxis

**Combinacao:**
- Content model: Diataxis 4-category schema explicit
- Documentation framework: Diataxis Procida + The Good Docs
- Documentation hosting: Docusaurus OR Mintlify
- Static Site Generator: Docusaurus
- Markdown extension: MDX
- Technical content markup: Markdown primarily
- Headless CMS: opt-in (Tina CMS for git-based docs)
- Style Guide: Google Developer Documentation
- Prose linter: Vale em CI
- Readability targets: Flesch-Kincaid
- Docs-as-Code: sistemic (Markdown em git)
- Content versioning: Git-based (semver per release)

**Quando aplica:**
- Developer-focused products
- Open source projects
- API-first products
- Docs como produto

**Tradeoffs:**
- Docs como produto = investment.
- Docs-as-Code velocity.
- Diataxis discipline.

---

### Arquetipo E — RAG Content Infrastructure (AI-Native)

**Combinacao:**
- RAG content: + qualidade editorial verified por evals
- Headless CMS: Sanity OR Payload (structured for RAG)
- Content model: optimized para chunking + metadata rica
- RAG chunking: Recursive + Semantic + Hierarchical
- RAG embedding model: OpenAI text-embedding-3-large + Cohere fallback
- RAG vector store: Pinecone primary + pgvector secondary
- RAG hybrid search: vector + BM25 sistemic
- RAG re-ranking: Cohere Rerank + Cross-encoder
- Retrieval framework: LangChain Retrievers OR LlamaIndex
- Knowledge graph: opt-in Neo4j
- Content Analytics: + content quality metrics
- AI Content Detection: GPTZero + Originality.ai (proprio conteudo verified human)

**Quando aplica:**
- AI-Native products (chatbot, agent, RAG)
- Knowledge-base-driven products
- LLM training data engineering

**Tradeoffs:**
- Quality editorial critical (GIGO).
- Re-indexation overhead.
- Embedding versioning discipline.

---

### Arquetipo F — Multi-Channel Single Source of Truth

**Combinacao:**
- CMS: headless
- SSOT: sistemico cross-channel
- Entrega por superficie: cross-surface sistemic (web + app + email + chatbot + RAG + sales materials)
- Content model: channel-agnostic + relacoes
- i18n: multi-locale com fallback
- Conteudo unico alimenta: help center publico + in-app hints + email + chatbot + RAG agente + materiais vendas + training
- Content Strategy: Channel-agnostic content
- Headless CMS product: Contentful OR Sanity (canonical SSOT)
- Documentation hosting: docs gerado do CMS
- Help Center product: docs gerado do CMS
- Schema.org / JSON-LD: structured data per channel

**Quando aplica:**
- Multi-surface products
- Content reuse cross-channel mandatory
- Maintenance reduction priority

**Tradeoffs:**
- SSOT maxima.
- Channel-agnostic model overhead inicial.
- Maintenance reduzida long-term.

---

### Arquetipo G — Knowledge Graph Content

**Combinacao:**
- Knowledge graph product: Neo4j OR TigerGraph
- Content model: entities + relations em KG
- Schema.org / JSON-LD: sistemic canonical entities
- Entity Linking: Wikidata IDs canonical
- RAG content: + KG augmentation (GraphRAG)
- Retrieval framework: + KG retrieval
- Headless CMS: opt-in (content stored em KG)
- Documentation hosting: gerado do KG

**Quando aplica:**
- Knowledge-intensive products
- Semantic web products
- Healthcare / Legal / Scientific
- Multi-entity relacionamentos complexos

**Tradeoffs:**
- Knowledge graph maintenance.
- KG expertise required.
- Semantic queries powerful.

---

## Anti-padroes cruzados

### CMS mismatch

- **Content em codigo hardcoded em scale.** Refactor caro.
- **CMS tradicional acoplado em headless claim.** Confusao.
- **Multiple CMSs em silos.** Drift.

### Content Modeling mismatch

- **Sem schema editorial.** Drift entre objetos.
- **Content sem relacoes.** Cross-reference impossivel.
- **Content sem variantes locale/persona.** Channel duplication.

### Documentation mismatch

- **Sem Diataxis framework em docs.** Inconsistent.
- **Tudo Reference docs.** Tutorial gap.

### i18n mismatch

- **i18n afterthought.** Hardcoded strings.
- **i18n so traducao sem cultural adaptation.** Superficial.
- **Sem TMS em multi-locale.** Workflow caos.

### SSOT mismatch

- **Multiple versoes da mesma explicacao.** Drift inevitavel.
- **Conteudo duplicado em silos (help + in-app + email).** Maintenance caro.

### RAG mismatch

- **RAG sem qualidade editorial.** Lixo dentro = lixo fora.
- **Sem embedding versioning.** Re-embed unclear.
- **Sem hybrid search.** Recall pobre.
- **Sem re-ranking em retrieval-critical.** Quality drop.

### Knowledge Capture mismatch

- **Conhecimento tacito nao capturado.** Lost em offboarding.
- **Sem Decision Records.** Tribal knowledge.

### Style mismatch

- **Sem style guide em multi-author.** Inconsistent voice.
- **Sem prose linter (Vale).** Drift.

### Knowledge Graph mismatch

- **KG sem entity linking canonical (Schema.org/Wikidata).** Silo.
- **KG sem maintenance team.** Decay.

---

## Heuristicas de calibracao

### Content Strategy

- **Content Strategy (Halvorson) baseline.**

### Content Modeling

- **Schema editorial explicit + variantes locale/persona.**

### Documentation

- **Diataxis 4-category framework.**
- **Docs-as-code (Markdown em git).**

### CMS

- **Headless CMS para SSOT.**
- **Sanity / Storyblok em visual editing.**

### Style + Tone

- **Microsoft / Google Style Guide.**
- **Vale linter em CI.**

### i18n

- **Mozilla Fluent OR ICU MessageFormat em complex.**
- **TMS em multi-locale.**

### RAG

- **Recursive + Semantic chunking hybrid.**
- **Hybrid search (vector + BM25).**
- **Re-ranking em retrieval-critical.**

### Knowledge Capture

- **Offboarding capture process.**
- **Decision Records sistemic.**

---

## Regras de combinacao invalida (R1-R18)

### R1 — Content em codigo em scale
- **Padrao:** `content_count > 100 AND cms == "sem"`
- **Acao:** AVISAR. Refactor inevitavel.

### R2 — SSOT claimed sem CMS canonical
- **Padrao:** `ssot_claim == true AND cms == "sem"`
- **Acao:** PAUSAR. Drift inevitavel.

### R3 — Multi-locale sem TMS
- **Padrao:** `locales >= 3 AND tms == "nao"`
- **Acao:** AVISAR. Workflow caos.

### R4 — RAG sem qualidade editorial
- **Padrao:** `rag_content == true AND editorial_quality_verified == "nao"`
- **Acao:** PAUSAR. GIGO.

### R5 — i18n so traducao sem cultural adaptation
- **Padrao:** `locales >= 3 AND cultural_adaptation == "nao"`
- **Acao:** AVISAR. Superficial.

### R6 — Conhecimento tacito nao capturado em offboarding
- **Padrao:** `offboarding_count > 0 AND knowledge_capture_process == "nao"`
- **Acao:** AVISAR. Lost forever.

### R7 — Documentation sem framework
- **Padrao:** `docs_count > 30 AND documentation_framework == "ad_hoc"`
- **Acao:** AVISAR. Inconsistent.

### R8 — Conteudo duplicado em silos
- **Padrao:** `same_content_in_channels >= 3 AND ssot == "parcial"`
- **Acao:** AVISAR. Drift inevitavel.

### R9 — Sem hybrid search em RAG
- **Padrao:** `rag_content == true AND hybrid_search == "nao"`
- **Acao:** AVISAR. Recall pobre.

### R10 — Sem re-ranking em retrieval-critical
- **Padrao:** `rag_retrieval_critical == true AND re_ranking == "nao"`
- **Acao:** AVISAR. Quality drop.

### R11 — Embedding model upgrade sem reembed plan
- **Padrao:** `embedding_model_upgrade == true AND reembed_strategy == "nao"`
- **Acao:** PAUSAR. Cross lens-3 R15.

### R12 — Sem style guide em multi-author
- **Padrao:** `authors_count > 3 AND style_guide == "nao"`
- **Acao:** AVISAR. Inconsistent voice.

### R13 — Sem prose linter em CI
- **Padrao:** `content_publishing_velocity > "weekly" AND prose_linter_ci == "nao"`
- **Acao:** AVISAR. Drift.

### R14 — Headless CMS choice sem fit
- **Padrao:** `cms_choice_validation == "no_fit"`
- **Acao:** AVISAR. Wrong tool.

### R15 — KG sem entity linking canonical
- **Padrao:** `knowledge_graph == true AND entity_linking_canonical == "nao"`
- **Acao:** AVISAR. Silo.

### R16 — DAM ausente em image-heavy product
- **Padrao:** `assets_count > 500 AND dam == "nenhum"`
- **Acao:** AVISAR. Maintenance caro.

### R17 — Schema.org / JSON-LD ausente em landing SEO
- **Padrao:** `seo_critical == true AND schema_org == "nao"`
- **Acao:** AVISAR. SEO miss.

### R18 — AI content tooling sem AI detection
- **Padrao:** `ai_content_generation == true AND ai_content_detection == "nao"`
- **Acao:** AVISAR. Quality verification gap.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-29-content/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 29)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-29/`
- **Agente da lente:** `agents/modeling/wave-5/lens-29-content.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross 22kB+). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=No CMS Content-in-Code, B=Mainstream Headless CMS Multi-Locale, C=Enterprise Multi-Tenant White-Label CMS, D=Documentation-Heavy Diataxis, E=RAG Content Infrastructure AI-Native, F=Multi-Channel Single Source of Truth, G=Knowledge Graph Content). 9 categorias anti-padroes cruzados. 8 categorias heuristicas. 18 regras invalidas R1-R18. |
| 1.2.0 | 2026-07-16 | Eixos novos v1.53.0+ — Native-platform localization (iOS/Android/desktop resource systems, fallback por plataforma) + Chaves de i18n desde o dia 1 (externalizacao quando expansao planejada, nao so multi-locale hoje). Fecha a lacuna de localizacao nativa (antes so em ABSTRACTION) e o gap keys-from-day-one. |
| 1.3.0 | 2026-07-17 | Eixos novos v1.54.0+ — Content surface inventory 360 (enumeracao das superficies de conteudo escrito por familia F1-F6 com gate do operador, consumida pelo content_profile do SDD) + Legal & institutional content authorship (quem autora termos/privacidade/consent; rascunho com human-gate e revisao juridica obrigatoria). Fecha a lacuna de decupagem: ate v1.53.0 nenhuma lente enumerava o conteudo escrito que o produto demanda. |
