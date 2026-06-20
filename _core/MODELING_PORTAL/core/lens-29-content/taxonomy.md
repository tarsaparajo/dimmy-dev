---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 29
lens_slug: "content"
lens_name: "Modelagem de Knowledge Management e Conteudo"
wave: 5
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 29: Modelagem de Knowledge Management e Conteudo

**Tipo:** Documento canonico de lente.
**Consumidor primario:** agente `lens-29-content`.
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-29-content/axis-cross.md`.

---

## Filosofia

Esta lente modela **conteudo como ativo arquitetural** (nao como arquivo Word no Drive de alguem) — documentacao, help center, base de conhecimento, conteudo editorial, conteudo de marketing, conteudo educacional, dados de treinamento de agentes.

**Distincao canonical Content Modeling vs Data Modeling:**
- **Data Modeling (lens-3).** Descreve entidades de negocio (User, Order, Subscription).
- **Content Modeling.** Descreve **objetos editoriais** (Article, Tutorial, FAQ, Use Case, Glossary, Release Note, Feature Tour) com campos, relacoes, estados editoriais, ciclo de publicacao, variantes por idioma + persona.

**Separacao Conteudo vs Apresentacao.** Mesma logica estrutural do **MDA (lens-10)** aplicada a conteudo:
- **Conteudo** (o que se diz) - PIM-equivalent
- **Apresentacao** (como aparece em landing / app / email / PDF / RAG agente) - PSM-equivalent

**Taxonomia Editorial.** Categorias / tags / hierarquias / sinonimos / termos-chave por segmento de publico / alinhamento com SEO (lens-24) + linguagem ubiqua (lens-1).

**Workflow de Publicacao.** Estados (rascunho / revisao / aprovacao legal / publicado / revisao agendada / arquivado) + papeis (autor / revisor / aprovador / tradutor / SEO) + SLA editorial + cross lens-27.

**i18n Estrutural.** Nao so traducao — adaptacao cultural / formatacao / variantes regionais / fallback para idioma-mae quando uma versao atrasa.

**Fonte Unica de Verdade (SSOT) alimentando multiplos consumidores:**
- Help center publico
- In-app hints
- Email transacional
- Chatbot de suporte
- RAG agente interno/externo (lens-21)
- Materiais de vendas
- Training de time interno

**Evita que a mesma explicacao exista em quatro versoes ligeiramente diferentes que envelhecem em ritmos diferentes.**

**Conteudo como Infraestrutura de RAG** (em produtos AI):
- Chunks bem estruturados
- Metadata rica
- Reindexacao programada
- **Qualidade editorial como fator direto da qualidade do agente** (lixo dentro = lixo fora — GIGO)

**Governanca de Conhecimento Tacito.** Conhecimento que vive na cabeca de pessoas (decisoes informais, historico de excecoes comerciais, conhecimento operacional de clientes) capturado + estruturado + preservado contra saida de pessoas.

**Posicao na Pipeline:**
- **Onda:** 5 (Surfaces + Interaction)
- **Predecessoras:** Lente 5 (Experience — microcopy + onboarding), Lente 1 (Domain — linguagem ubiqua)
- **Sucessoras:** Lente 24 (Positioning — SEO + content marketing + thought leadership), Lente 21 (Harness AI — RAG), Lente 30 (Support — KB suporte), Lente 31 (Surfaces — multi-channel delivery)
- **Fase 2 pos-Stack Gate:** Sim — Headless CMS choice + TMS product + RAG vector store sao stack-specific.

---

## Metodos e frameworks aplicaveis

### Content Strategy + Operations

- **Content Strategy (Kristina Halvorson, 2009 "Content Strategy for the Web").** Foundational.
- **Content Strategy for Mobile (Karen McGrane, 2012).** Mobile-first content.
- **Content Design (Sarah Richards GDS UK).** Plain Language Movement.
- **Content Operations (ContentOps).** Emerging discipline.
- **Content Engineering (Cruce-Howell-Atherton).**
- **Designing Connected Content (Carrie Hane + Mike Atherton, 2017).** 10 principles for content modeling.

### Content Modeling principles

- **Content Modeling (Mike Atherton + Carrie Hane).** Top-down approach.
- **Domain-Driven Content (Stephanie Lemieux).**
- **Content Type Patterns.**
- **Content Reference Models.**
- **Channel-Agnostic Content.**

### Documentation Framework

- **Diataxis (Daniele Procida, 2017+).** 4-category framework:
  - **Tutorials.** Learning-oriented (hand-holding).
  - **How-to Guides.** Problem-oriented (specific tasks).
  - **Reference.** Information-oriented (API docs).
  - **Explanation.** Understanding-oriented (concepts).
- **The Good Docs Project.** Templates + best practices.
- **Write the Docs Community.**
- **Docs-as-Code.** Treat docs como software.

### Technical Content Markup

- **DITA (Darwin Information Typing Architecture).** XML-based.
- **DocBook.** XML technical docs.
- **AsciiDoc.** Modern alternative.
- **reStructuredText (RST).** Python ecosystem.
- **Markdown.** Foundational.
- **CommonMark.** Markdown spec.
- **GFM (GitHub Flavored Markdown).** GitHub extension.
- **MDX (Markdown + JSX).** Component-embeddable.
- **Markdoc (Stripe).** Schema-driven markdown.

### Static Site Generators for Docs

- **Docusaurus (Meta).** React-based.
- **VitePress.** Vue-based.
- **Astro Starlight.** Modern docs.
- **Nextra (Next.js).** Modern docs.
- **MkDocs.** Python-based.
- **Sphinx.** Python-based (RST native).
- **Hugo.** Go-based, fast.
- **Jekyll (Ruby).** Foundational.
- **Eleventy (11ty).** Flexible.
- **GitBook.** Hosted.
- **Hexo.** Node.js.

### Headless CMS

- **Strapi (open source).** Node.js + JSON.
- **Sanity.** GROQ query language.
- **Contentful (enterprise).** Cloud-native.
- **Storyblok.** Visual editing.
- **Hygraph (formerly GraphCMS).** GraphQL.
- **Payload (TypeScript-first).** Self-hosted.
- **Directus (open source).** Database-first.
- **Ghost.** Publishing-focused.
- **Prismic.** Slice-based.
- **DatoCMS.** Enterprise.
- **Builder.io.** Visual + AI.
- **Tina CMS.** Git-based.
- **Decap CMS (formerly Netlify CMS).** Git-based.
- **Webiny.** Serverless.
- **KeystoneJS.** Node.js.

### Documentation Hosting

- **ReadMe.** Developer hub.
- **Mintlify.** Modern docs.
- **GitBook.** Wiki-style.
- **Notion (informal).**
- **Confluence (enterprise).**
- **Document360.** Help center + docs.

### Help Center Products

- **Zendesk Guide.** Customer help center.
- **Help Scout Docs.**
- **Intercom Articles.**
- **Document360.**
- **HelpJuice.**
- **Front Knowledge Base.**

### Style Guides + Tone of Voice

- **Microsoft Style Guide.**
- **Google Developer Documentation Style Guide.**
- **Apple Style Guide.**
- **18F Content Guide (US Government).**
- **AP Style Guide (Associated Press).** Newsroom standard.
- **Chicago Manual of Style.**
- **MailChimp Content Style Guide.**
- **Atlassian Design System Writing Style Guide.**
- **GitLab Style Guide.**
- **Tone of Voice 4 dimensions (Nielsen Norman Group).** Funny / Formal / Respectful / Enthusiastic.

### Content Optimization (Prose)

- **Readability Scores.** Flesch-Kincaid Grade Level, Gunning Fog Index, SMOG Index, Coleman-Liau Index, Dale-Chall Readability Score.
- **Hemingway Editor.** Readability tool.
- **Grammarly.** Style + grammar.
- **ProWritingAid.** Style analysis.
- **Vale (linter for prose).** CI-friendly.
- **Textlint.** JS linter for prose.
- **write-good.** JS prose linter.
- **alex.** Inclusive language linter.

### i18n Libraries

- **i18next.** React/Vue/Angular foundational.
- **react-intl (FormatJS).** Yahoo/Meta.
- **next-intl.** Next.js-focused.
- **vue-i18n.** Vue official.
- **angular i18n.** Angular built-in.
- **Mozilla Fluent.** Advanced i18n.
- **ICU MessageFormat.** Plural + gender + select.
- **Polyglot (Airbnb).**
- **LinguiJS.**

### Translation File Formats

- **gettext (.po / .mo).** Foundational POSIX.
- **XLIFF (XML Localization Interchange File Format).** OASIS standard.
- **JSON i18n.** Modern (i18next, react-intl).
- **YAML i18n.** Rails-style.
- **TMX (Translation Memory eXchange).**
- **CSV.** Lightweight.

### Translation Management Systems (TMS)

- **Lokalise.** Modern TMS.
- **Crowdin.** Open source friendly.
- **Phrase (PhraseApp / Memsource).** Enterprise.
- **Smartling.** Enterprise.
- **Transifex.** Open source.
- **POEditor.** Lightweight.
- **Localize.** Modern.
- **Weblate.** Open source self-hosted.
- **Translate.com.**
- **Tolgee (open source).** Developer-focused.

### Cultural Adaptation + l10n

- **Adaptacao cultural por mercado** (not just translation).
- **Number formatting (1,000.00 vs 1.000,00).**
- **Date formatting (MM/DD/YYYY vs DD/MM/YYYY).**
- **Currency formatting + symbols.**
- **Time zones.**
- **RTL (Right-to-Left) text direction.**
- **CJK (Chinese-Japanese-Korean) typography.**
- **Pluralization rules per language (Unicode CLDR).**

### RAG Content Infrastructure (cross lens-21)

- **Chunking Strategies:**
  - **Fixed-size chunking.** N tokens.
  - **Semantic chunking.** Based on meaning boundaries.
  - **Recursive chunking.** Hierarchical.
  - **Document-level chunking.** Whole document.
  - **Sentence-level chunking.** Per sentence.
  - **Sliding window.** Overlapping chunks.
  - **Hierarchical chunking.** Parent + children chunks.
- **Embedding Models:**
  - **OpenAI text-embedding-3-large / text-embedding-3-small / ada-002 (legacy).**
  - **Cohere embed-v3.**
  - **BGE (Beijing Academy of AI).**
  - **Sentence Transformers.**
  - **Voyage AI embeddings.**
  - **JinaAI embeddings.**
  - **Nomic Embed.**
- **Vector Stores:**
  - **Pinecone.** Managed.
  - **Weaviate.** Open source + managed.
  - **Qdrant.** Open source.
  - **Chroma.** Open source.
  - **Milvus.** Open source.
  - **Vespa.** Open source.
  - **pgvector.** Postgres extension.
  - **Vald.** CNCF.
- **Hybrid Search.** Vector + keyword (BM25) combined.
- **Re-ranking:**
  - **Cohere Rerank.**
  - **Cross-encoder models.**
  - **ColBERT.**
- **Retrieval frameworks:**
  - **LangChain Retrievers.**
  - **LlamaIndex.**
  - **Haystack (deepset).**

### Knowledge Graphs

- **Neo4j.** Property graph.
- **TigerGraph.** Distributed.
- **Amazon Neptune.** Managed.
- **ArangoDB.** Multi-model.
- **Knowledge graph for content.** Schema.org / Wikidata.
- **Entity Linking.** Wikidata IDs.

### Structured Data + Schema.org

- **Schema.org.** Microdata vocabulary.
- **JSON-LD.** Linked data format.
- **RDF (Resource Description Framework).** W3C.
- **OWL (Web Ontology Language).** W3C.

### Digital Asset Management (DAM)

- **Cloudinary.** Modern DAM + transformations.
- **Bynder.**
- **Brandfolder (now Smartsheet).**
- **Adobe Experience Manager Assets.**
- **Frontify.**
- **CELUM.**

### CDN for Content Delivery

- **Cloudflare.**
- **Fastly.**
- **Akamai.**
- **AWS CloudFront.**
- **Bunny CDN.**

### Content Versioning

- **Git-based CMS.** Tina CMS, Decap CMS (formerly Netlify CMS), Sveltia CMS.
- **Headless CMS versioning.** Contentful, Storyblok.

### Content Personalization

- **Persona-based delivery.**
- **Locale-based delivery.**
- **Context-aware delivery.**
- **Optimizely Content Recommendations.**
- **Adobe Target.**
- **Personalization patterns.**

### Editorial Calendar + Workflow

- **CoSchedule.** Marketing calendar.
- **Airtable.** Custom workflows.
- **Asana / Trello.** Generic.
- **ContentSnare.** Content collection.
- **Editorial Workflows in CMS.** Storyblok Flows, Sanity Workflows, Contentful Workflows.

### Content Analytics

- **Google Analytics (GA4).**
- **Plausible.** Privacy-first.
- **Fathom.** Privacy-first.
- **PostHog.** Product analytics.
- **Hotjar.** Heatmaps.
- **Microsoft Clarity.** Free heatmaps.

### AI Content Tooling

- **Jasper.ai.** AI content generation.
- **Copy.ai.**
- **Notion AI.**
- **Lex.page.**
- **Sudowrite (fiction).**
- **Writer.com.** Enterprise AI.

### AI Content Detection

- **GPTZero.**
- **Originality.ai.**
- **Copyleaks AI Detector.**
- **Turnitin AI Detection.**

### Knowledge Capture (Conhecimento Tacito)

- **Offboarding Knowledge Capture.** Documented process.
- **Decision Records (DR / ADR / RFC).** Cross lens-27.
- **Story-based Knowledge.** Narrative capture.
- **Knowledge Graphs for tacit knowledge.**
- **Working Out Loud (John Stepper).**
- **Communities of Practice (Wenger).** Cross lens-27.
- **Mentoring + Apprenticeship patterns.**

---

## Vocabulario canonico

### Content Strategy + Operations

- **Content Strategy (Halvorson 2009).**
- **Content Design (GDS UK).**
- **Content Operations (ContentOps).**
- **Content Engineering.**
- **Designing Connected Content (Hane-Atherton).**

### Content Modeling

- **Content Modeling vs Data Modeling.**
- **Editorial Objects.**
- **Content Type Patterns.**
- **Channel-Agnostic Content.**
- **Content Reference Models.**

### Documentation Framework

- **Diataxis (Procida 4-category).**
- **Tutorials / How-to Guides / Reference / Explanation.**
- **The Good Docs Project.**
- **Docs-as-Code.**

### Technical Markup

- **DITA / DocBook / AsciiDoc / RST / Markdown / CommonMark / GFM / MDX / Markdoc.**

### Static Site Generators

- **Docusaurus / VitePress / Astro Starlight / Nextra / MkDocs / Sphinx / Hugo / Jekyll / Eleventy / GitBook / Hexo.**

### Headless CMS

- **Strapi / Sanity / Contentful / Storyblok / Hygraph / Payload / Directus / Ghost / Prismic / DatoCMS / Builder.io / Tina CMS / Decap CMS / Webiny / KeystoneJS.**

### Documentation Hosting

- **ReadMe / Mintlify / GitBook / Notion / Confluence / Document360.**

### Help Center

- **Zendesk Guide / Help Scout Docs / Intercom Articles / Document360 / HelpJuice / Front Knowledge Base.**

### Style Guides

- **Microsoft / Google / Apple / 18F US Gov / AP / Chicago / MailChimp / Atlassian / GitLab.**

### Prose Optimization

- **Readability Scores (Flesch-Kincaid / Gunning Fog / SMOG / Coleman-Liau / Dale-Chall).**
- **Hemingway Editor / Grammarly / ProWritingAid.**
- **Vale (CI linter) / Textlint / write-good / alex (inclusive language).**

### i18n Libraries

- **i18next / react-intl FormatJS / next-intl / vue-i18n / angular i18n / Mozilla Fluent / ICU MessageFormat / Polyglot / LinguiJS.**

### Translation File Formats

- **gettext (.po/.mo) / XLIFF / JSON i18n / YAML i18n / TMX / CSV.**

### TMS

- **Lokalise / Crowdin / Phrase / Smartling / Transifex / POEditor / Localize / Weblate / Tolgee.**

### l10n + Cultural Adaptation

- **Number / Date / Currency formatting.**
- **Time zones.**
- **RTL / CJK.**
- **Pluralization rules (Unicode CLDR).**

### RAG Content Infrastructure

- **Chunking strategies (Fixed-size / Semantic / Recursive / Document-level / Sentence-level / Sliding window / Hierarchical).**
- **Embedding models (OpenAI text-embedding-3 / Cohere embed-v3 / BGE / Sentence Transformers / Voyage / JinaAI / Nomic).**
- **Vector stores (Pinecone / Weaviate / Qdrant / Chroma / Milvus / Vespa / pgvector / Vald).**
- **Hybrid search (vector + BM25).**
- **Re-ranking (Cohere Rerank / Cross-encoder / ColBERT).**
- **Retrieval frameworks (LangChain Retrievers / LlamaIndex / Haystack).**

### Knowledge Graphs

- **Neo4j / TigerGraph / Amazon Neptune / ArangoDB.**
- **Schema.org / Wikidata.**
- **Entity Linking.**

### Structured Data

- **Schema.org / JSON-LD / RDF / OWL.**

### DAM

- **Cloudinary / Bynder / Brandfolder / Adobe AEM Assets / Frontify / CELUM.**

### CDN

- **Cloudflare / Fastly / Akamai / AWS CloudFront / Bunny CDN.**

### Content Versioning

- **Git-based CMS (Tina / Decap / Sveltia).**

### Content Personalization

- **Persona / Locale / Context-aware delivery.**
- **Optimizely Content Recommendations / Adobe Target.**

### Content Analytics

- **GA4 / Plausible / Fathom / PostHog / Hotjar / Microsoft Clarity.**

### AI Content Tooling

- **Jasper.ai / Copy.ai / Notion AI / Lex.page / Sudowrite / Writer.com.**

### AI Content Detection

- **GPTZero / Originality.ai / Copyleaks / Turnitin.**

### Knowledge Capture

- **Offboarding Capture / Decision Records / Story-based / Knowledge Graphs.**
- **Working Out Loud (Stepper).**

### Anti-padroes nomeados

- **Content em codigo hardcoded.** Sem CMS.
- **Multiple versoes da mesma explicacao.** Sem SSOT.
- **i18n apenas traducao sem adaptacao cultural.** Superficial.
- **RAG sem qualidade editorial.** Lixo dentro = lixo fora.
- **Conhecimento tacito nao capturado em offboarding.** Lost forever.
- **Documentacao sem framework Diataxis.** Inconsistent.

---

## Praticas recomendadas

### Content Strategy

- **Content Strategy (Halvorson) baseline.**
- **Content Design (GDS) em mercados publicos.**

### Content Modeling

- **Content Modeling com schema explicit (Hane-Atherton 10 principles).**
- **Channel-agnostic content design.**

### Documentation

- **Diataxis 4-category framework.**
- **Docs-as-code (Markdown em git).**
- **Docusaurus / Mintlify para developer docs.**

### Headless CMS

- **Sanity / Storyblok para visual editing.**
- **Strapi / Payload self-hosted.**
- **Contentful enterprise.**
- **Tina CMS / Decap para git-based.**

### Style + Tone

- **Microsoft / Google Style Guide adoption.**
- **Tone of Voice 4 dimensions (Nielsen Norman).**
- **Vale linter em CI.**

### i18n + l10n

- **Mozilla Fluent OR ICU MessageFormat em complex i18n.**
- **next-intl / i18next em modern stacks.**
- **TMS (Lokalise / Crowdin / Phrase) em multi-locale.**
- **Pseudo-localization em CI.**

### RAG Content

- **Recursive chunking + Semantic chunking hybrid.**
- **Embedding model versioning explicit.**
- **Hybrid search (vector + BM25) sistemic.**
- **Re-ranking (Cohere Rerank / Cross-encoder) em retrieval-critical.**
- **Eval suites integration (cross lens-21).**

### Knowledge Capture

- **Offboarding Knowledge Capture documented process.**
- **Decision Records sistemic.**
- **Working Out Loud encouraged.**

### Structured Data

- **Schema.org markup em landing + product pages.**
- **JSON-LD format.**

---

## Anti-padroes

### CMS mismatch

- **Content em codigo hardcoded.** Sem CMS.
- **CMS tradicional acoplado em scale.** Refactor caro.
- **Multiple CMSs em silos.** Drift.

### Content Modeling mismatch

- **Sem schema editorial.** Drift entre objetos.
- **Content sem relacoes.** Cross-reference impossivel.
- **Content sem variantes locale/persona.** Channel duplication.

### Documentation mismatch

- **Sem Diataxis framework.** Inconsistent.
- **Tudo Reference docs.** Tutorial gap.
- **Tutorial gigante (vs Diataxis 4 categories).** Wrong type.

### i18n mismatch

- **i18n afterthought.** Hardcoded strings.
- **i18n so traducao sem cultural adaptation.** Superficial.
- **Sem TMS em multi-locale.** Workflow caos.

### SSOT mismatch

- **Multiple versoes da mesma explicacao.** Drift inevitavel.
- **Conteudo duplicado em silos.** Maintenance caro.

### RAG mismatch

- **RAG sem qualidade editorial.** Lixo dentro = lixo fora.
- **Sem embedding versioning.** Re-embed unclear.
- **Sem hybrid search.** Recall pobre.
- **Sem re-ranking em retrieval-critical.** Quality drop.

### Knowledge Capture mismatch

- **Conhecimento tacito nao capturado.** Lost em offboarding.
- **Sem Decision Records.** Tribal knowledge.
- **Sem ritual de captura continua.** Decay.

### Style mismatch

- **Sem style guide.** Inconsistent voice.
- **Sem prose linter (Vale).** Drift.

---

## Gatilhos de deteccao

### Explicita

- **Content Strategy:** "Content Strategy", "Halvorson", "Content Design", "GDS", "Content Operations".
- **Content Modeling:** "Content Modeling", "Hane-Atherton", "Designing Connected Content", "Channel-agnostic".
- **Documentation:** "Diataxis", "Procida", "Tutorials", "How-to Guides", "Reference", "Explanation", "Docs-as-Code".
- **Markdown:** "MDX", "GFM", "CommonMark", "Markdoc", "AsciiDoc", "DITA", "DocBook", "RST".
- **SSG:** "Docusaurus", "VitePress", "Astro Starlight", "Nextra", "MkDocs", "Sphinx", "Hugo", "Jekyll", "Eleventy".
- **Headless CMS:** "Strapi", "Sanity", "Contentful", "Storyblok", "Hygraph", "Payload", "Directus", "Ghost", "Prismic", "DatoCMS", "Builder.io", "Tina", "Decap".
- **Docs hosting:** "ReadMe", "Mintlify", "GitBook", "Document360".
- **Help Center:** "Zendesk Guide", "Help Scout", "Intercom Articles", "HelpJuice".
- **Style Guides:** "Microsoft Style Guide", "Google Developer", "Apple Style", "18F", "AP Style", "Chicago Manual", "MailChimp".
- **Prose tools:** "Vale", "Textlint", "Hemingway", "Grammarly", "ProWritingAid", "alex".
- **i18n libs:** "i18next", "react-intl", "next-intl", "vue-i18n", "Mozilla Fluent", "ICU MessageFormat".
- **TMS:** "Lokalise", "Crowdin", "Phrase", "Smartling", "Transifex", "Tolgee", "Weblate".
- **Translation formats:** "gettext", "XLIFF", "TMX", "PO files".
- **RAG:** "chunking", "embedding models", "vector store", "Pinecone", "Weaviate", "Qdrant", "Chroma", "pgvector", "hybrid search", "Cohere Rerank", "ColBERT".
- **Retrieval frameworks:** "LangChain Retrievers", "LlamaIndex", "Haystack".
- **Knowledge Graphs:** "Neo4j", "TigerGraph", "Schema.org", "Wikidata", "JSON-LD", "RDF".
- **DAM:** "Cloudinary", "Bynder", "Brandfolder", "Adobe AEM".
- **Content versioning:** "Tina CMS", "Decap CMS", "Git-based CMS".
- **Personalization:** "Optimizely Content Recommendations", "Adobe Target".

### Implicita

- **Briefing menciona "conteudo":** Content Strategy + CMS + Diataxis.
- **Briefing menciona "documentacao":** Diataxis + Docusaurus / Mintlify.
- **Briefing menciona "help center":** Zendesk / Intercom.
- **Briefing menciona "multi-locale":** TMS + i18n libs + cultural adaptation.
- **Briefing menciona "RAG" OR "AI agent":** Chunking + Embedding + Vector store + Hybrid search.
- **Briefing menciona "knowledge management":** Knowledge capture + Decision Records + KG.

---

## Heuristicas finais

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

## Conexao com lentes irmas

### Upstream

- **Lente 5 — Experience.** Microcopy + onboarding context. **Termos:** Microcopy, Voice + Tone.
- **Lente 1 — Domain.** Linguagem ubiqua → taxonomy. **Termos:** Ubiquitous Language.

### Downstream

- **Lente 24 — Positioning.** SEO + content marketing + thought leadership. **Termos:** SEO, Content Marketing.
- **Lente 21 — Harness AI.** RAG content. **Termos:** RAG, Chunking, Vector Store.
- **Lente 30 — Support.** KB suporte. **Termos:** Knowledge Base, Help Center.
- **Lente 31 — Surfaces.** Multi-channel delivery. **Termos:** Channel-agnostic content.
- **Lente 9 — Variability.** Multi-locale + persona variants. **Termos:** Locale, Persona variant.
- **Lente 10 — Structural.** Content as MDA equivalent (CIM/PIM/PSM for content). **Termos:** PIM, PSM.
- **Lente 17 — Observability.** Content analytics. **Termos:** Content Analytics.

### Irmas Onda 5

- **Lente 5 — Experience** (`lens-05-experience`)
- **Lente 6 — UI Macro** (`lens-06-ui-macro`)
- **Lente 7 — Components** (`lens-07-components`)
- **Lente 31 — Surfaces** (`lens-31-surfaces`)

### Vocabulario compartilhado

- **Headless CMS** — lens-06 (UI macro perspective), lens-29 (canonical content). Convencao: canonical aqui.
- **Microcopy / Voice + Tone** — lens-5 (UX principles), lens-29 (content impl). Convencao: principles em lens-5; impl aqui.
- **i18n / l10n / Locale / RTL** — lens-9 (variability), lens-5 (UX), lens-29 (content). Convencao: strategy em lens-9; content impl aqui.
- **TMS (Translation Management System)** — lens-9 (variability strategy), lens-29 (content workflow). Convencao: TMS choice em lens-9; workflow aqui.
- **Content Modeling** — lens-29 (canonical), lens-10 (MDA equivalence). Convencao: canonical aqui.
- **Diataxis** — lens-29 (canonical). Convencao: canonical aqui.
- **RAG Chunking / Embedding / Vector store** — lens-29 (content infrastructure), lens-21 (Harness AI), lens-3 (vector store data). Convencao: content config aqui; AI orchestration em lens-21; vector store choice em lens-3.
- **Schema.org / JSON-LD** — lens-29 (canonical structured data), lens-24 (SEO). Convencao: canonical aqui.
- **Knowledge Graph** — lens-29 (content perspective), lens-21 (AI agent reasoning). Convencao: canonical aqui.
- **Style Guide** — lens-29 (canonical), lens-7 (component microcopy). Convencao: canonical aqui.

### Anti-padroes de fronteira

- **Modelar UI components aqui.** Pertence a lens-07.
- **Modelar API contracts aqui.** Pertence a lens-12.
- **Modelar SEO + marketing aqui.** Pertence a lens-24.
- **Modelar RAG orchestration aqui.** Pertence a lens-21.

---

## Limites

- **UI components** — lens-07.
- **API contracts** — lens-12.
- **SEO + marketing** — lens-24.
- **RAG orchestration** — lens-21.
- **Vector store choice** — lens-3.
- **Stack Headless CMS** — Stack Gate.
- **Stack TMS product** — Stack Gate.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-29-content/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 29)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-29/`
- **Agente da lente:** `agents/modeling/wave-5/lens-29-content.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa partindo do framework canonical (taxonomy 30kB+). Termos taxonomicos canonicos em ingles. ~120 termos + 70 metodos/frameworks (Content Strategy Halvorson 2009 + Content Strategy Mobile McGrane 2012 + Content Design Sarah Richards GDS UK + Content Operations + Content Engineering + Designing Connected Content Hane-Atherton 2017 10 principles, Diataxis Daniele Procida 4-category Tutorials/How-to/Reference/Explanation + The Good Docs Project + Write the Docs + Docs-as-Code, DITA Darwin Information Typing Architecture XML + DocBook + AsciiDoc + reStructuredText + Markdown + CommonMark + GFM GitHub Flavored + MDX Markdown+JSX + Markdoc Stripe, Docusaurus Meta + VitePress Vue + Astro Starlight + Nextra + MkDocs + Sphinx + Hugo + Jekyll + Eleventy + GitBook + Hexo, Headless CMS Strapi+Sanity+Contentful+Storyblok+Hygraph+Payload+Directus+Ghost+Prismic+DatoCMS+Builder.io+Tina CMS+Decap CMS+Webiny+KeystoneJS, ReadMe+Mintlify+GitBook+Notion+Confluence+Document360, Zendesk Guide+Help Scout Docs+Intercom Articles+HelpJuice+Front Knowledge Base, Microsoft Style Guide+Google Developer+Apple Style+18F US Gov+AP Style+Chicago Manual+MailChimp+Atlassian+GitLab+Tone of Voice 4 dimensions Nielsen Norman, Readability Scores Flesch-Kincaid+Gunning Fog+SMOG+Coleman-Liau+Dale-Chall+Hemingway+Grammarly+ProWritingAid+Vale CI+Textlint+write-good+alex inclusive language, i18next+react-intl FormatJS+next-intl+vue-i18n+angular i18n+Mozilla Fluent+ICU MessageFormat+Polyglot Airbnb+LinguiJS, gettext PO+XLIFF OASIS+JSON i18n+YAML i18n+TMX+CSV, Lokalise+Crowdin+Phrase Memsource+Smartling+Transifex+POEditor+Localize+Weblate+Tolgee, Cultural Adaptation+Number/Date/Currency formatting+RTL+CJK+Unicode CLDR pluralization, RAG Chunking strategies Fixed-size/Semantic/Recursive/Document-level/Sentence-level/Sliding window/Hierarchical, Embedding models OpenAI text-embedding-3+Cohere embed-v3+BGE Beijing Academy+Sentence Transformers+Voyage AI+JinaAI+Nomic Embed, Vector Stores Pinecone+Weaviate+Qdrant+Chroma+Milvus+Vespa+pgvector+Vald CNCF, Hybrid Search vector+BM25+Re-ranking Cohere Rerank+Cross-encoder+ColBERT, Retrieval frameworks LangChain Retrievers+LlamaIndex+Haystack deepset, Knowledge Graphs Neo4j+TigerGraph+Amazon Neptune+ArangoDB+Schema.org+Wikidata+Entity Linking, Schema.org+JSON-LD+RDF+OWL, DAM Cloudinary+Bynder+Brandfolder+Adobe AEM Assets+Frontify+CELUM, CDN Cloudflare+Fastly+Akamai+AWS CloudFront+Bunny CDN, Content versioning Git-based CMS Tina+Decap+Sveltia, Content personalization persona/locale/context-aware+Optimizely Content Recommendations+Adobe Target, Editorial Calendar CoSchedule+Airtable+ContentSnare+Editorial Workflows in CMS, GA4+Plausible+Fathom+PostHog+Hotjar+Microsoft Clarity, Jasper.ai+Copy.ai+Notion AI+Lex.page+Sudowrite+Writer.com, GPTZero+Originality.ai+Copyleaks+Turnitin AI Detection, Knowledge Capture Offboarding+Decision Records+Story-based+Knowledge Graphs+Working Out Loud Stepper+Communities of Practice Wenger). 17 praticas + 17 anti-padroes + 8 categorias heuristicas + 7 lentes downstream + 10 termos compartilhados + 4 anti-padroes de fronteira + 7 limites. |
