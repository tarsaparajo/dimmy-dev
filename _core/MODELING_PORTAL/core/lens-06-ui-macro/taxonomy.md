---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 6
lens_slug: "ui-macro"
lens_name: "Modelagem de UI Macro (Fase 1)"
wave: 5
portal_version: "1.2.0"
last_updated_at: "2026-07-16"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 06: Modelagem de UI Macro

**Tipo:** Documento canonico de lente.
**Consumidor primario:** agente `lens-06-ui-macro`.
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-06-ui-macro/axis-cross.md`.

---

## Filosofia

Esta lente modela a **arquitetura visual e navegacional do produto em visao panoramica** — wireframes de cada pagina, hierarquia macro de composicao (paginas → secoes → componentes compostos → componentes → primitivos), mapa de rotas, fluxos de navegacao, pontos de entrada/saida, fluxo de dados macro (auth, sessao, rotas autenticadas, redirecionamentos, guards, server state vs client state, cache cliente, invalidacao), estrutura de layout compartilhado (shell, sidebar, header, areas de conteudo), regioes responsivas de alto nivel, densidade informacional por pagina e relacao entre paginas e bounded contexts.

**Conceitos canonicos do framework:**

- **Information Architecture** (taxonomia de conteudo, agrupamento, nomenclatura de navegacao, breadcrumbs, busca global, filtros persistentes).
- **Progressive Disclosure** como estrategia macro de reducao de carga cognitiva.
- **Estado em URL e deep linking** (URL como fonte de verdade vs cliente state).
- **Estrategia de renderizacao** (SSR / SSG / ISR / CSR / streaming / islands) — impacto direto em SEO (lens-24), tempo para primeiro pixel, custo operacional (lens-19).
- **Code splitting por rota** + consequencias para latencia percebida + orcamento de bundle.
- **Fronteira app shell persistente vs conteudo transiente** (SPAs / apps simulando nativo).

**Headless como decisao macro de arquitetura do front-end:**
- Front consome back exclusivamente via API contratada (REST, GraphQL, RPC).
- **Multiplas cabecas** podem consumir o mesmo back — site, app mobile, totens, smart TVs, wearables, white-label, experiencias embedadas em parceiros.
- Cada cabeca tem estrategia de renderizacao + framework + release cadence proprias.
- Impoe disciplina a lens-12 (Integracoes) — contrato entre cabecas e back vira contrato publico interno (versionamento, deprecation policy, sandbox parity como APIs externas).

**Omnichannel genuino:** "UI Macro" deixa de ser singular — **ha uma UI Macro por cabeca**. Coerencia cross-cabecas e problema de lens-24 (identidade) + lens-29 (single source of truth).

**Objetivo geral:** ter a visao aerea do front-end **antes de descer para o componente** (cross lens-07).

**Posicao na Pipeline:**
- **Onda:** 5 (Surfaces + Interaction)
- **Predecessoras:** Lente 5 (Experience — UX), Lente 9 (Variability — entitlements + roles)
- **Sucessoras:** Lente 7 (Components — micro), Lente 29 (Content — single source), Lente 31 (Surfaces — cross-device)
- **Fase 2 pos-Stack Gate:** Sim — meta-framework choice + Headless CMS + Edge Rendering platform sao stack-specific.

---

## Metodos e frameworks aplicaveis

### Atomic Design + Composition Hierarchy

- **Atomic Design (Brad Frost, 2013).** Foundational. Atoms / Molecules / Organisms / Templates / Pages.
- **Composition Hierarchy macro:** Pages → Sections → Composite Components → Components → Primitives.
- **Page-as-Composition vs Page-as-Container.** Distincao arquitetural.

### Information Architecture

- **Information Architecture (Rosenfeld-Morville Polar Bear Book 1998).** Foundational.
- **Card Sorting (OptimalSort, UXMetrics).** Bottom-up taxonomy.
- **Tree Testing (TreeJack).** Top-down validation.
- **Sitemap + Navigation Hierarchy.**
- **Breadcrumbs + Global Search + Persistent Filters.**

### Progressive Disclosure

- **Progressive Disclosure (Jakob Nielsen).** Reveal capabilities as user advances.
- **Disclosure Triangle / Accordion / Stepper / Wizard / Modal flow patterns.**

### URL State + Deep Linking

- **URL as Single Source of Truth.** Filters + selection + state expressable em URL.
- **URL-driven UI.** Patterns canonical.
- **Bookmarkable / shareable / back-forward predictable / debug-friendly URLs.**

### Rendering strategies (meta-framework era)

- **SPA (Single Page Application).** Client-side rendering only.
- **SSR (Server-Side Rendering).** HTML rendered on server per request.
- **SSG (Static Site Generation).** HTML pre-rendered at build time.
- **ISR (Incremental Static Regeneration — Next.js).** SSG + per-page revalidation.
- **CSR (Client-Side Rendering).** Same as SPA.
- **Streaming SSR.** Progressive HTML delivery.
- **Islands Architecture (Astro / Fresh).** Static HTML + interactive islands.
- **RSC (React Server Components).** Server-rendered React components.
- **Resumability (Qwik).** Zero-hydration approach.

### Meta-frameworks (modern)

- **React ecosystem.** Next.js, Remix, Gatsby, Astro, Eleventy.
- **Vue ecosystem.** Nuxt, VitePress, Quasar.
- **Svelte ecosystem.** SvelteKit.
- **Solid ecosystem.** SolidStart.
- **Qwik ecosystem.** Qwik / QwikCity.
- **Deno-native.** Fresh, Hono.
- **MPA Revival.** HTMX, Hotwire (Rails 7 / Turbo / Stimulus), Phoenix LiveView, Blazor.

### Hydration patterns

- **Full Hydration.** Traditional SPA / Next.js Pages Router.
- **Selective Hydration (React 18).** Components hydrate independently.
- **Progressive Hydration.** Hydrate based on priority.
- **Lazy Hydration.** Hydrate on interaction (Astro Client Directives — client:load / client:idle / client:visible / client:media / client:only).
- **Resumability (Qwik).** No hydration — resume serialized state.

### Routing patterns

- **File-based routing.** Next.js App Router / Pages Router, Nuxt, SvelteKit, Remix.
- **Config-based routing.** React Router v6 routes config.
- **Type-safe routing.** TanStack Router.
- **Nested routes (Remix-style).** Nested layouts + nested data loading.
- **Layout routes.** Remix, Next.js App Router 13+.
- **Parallel routes / Intercepting routes.** Next.js App Router 13+.
- **Protected routes.** Auth-guarded.
- **Role-based routing.** Cross lens-09.
- **Dynamic segments.** [id], [...slug], [[catchall]].

### State Management (client-side)

- **Redux + Redux Toolkit.** Predictable state container (Dan Abramov / Andrew Clark).
- **Zustand.** Lightweight (Poimandres).
- **Jotai.** Atomic state (Daishi Kato).
- **Recoil (Facebook).** Atomic state (Dave McCabe).
- **MobX.** Reactive (Michel Weststrate).
- **Pinia (Vue official).** Replaced Vuex.
- **Effector.** Effects-based.
- **XState.** State machines (David Khourshid).
- **Valtio.** Proxy-based (Poimandres).
- **Signals (Preact / Solid / Vue 3.4+).** Fine-grained reactivity.

### Server State Management

- **TanStack Query (React Query v5).** Server state management standard (Tanner Linsley).
- **SWR (Vercel).** stale-while-revalidate (Shu Ding).
- **Apollo Client.** GraphQL state.
- **urql.** GraphQL lightweight (Formidable).
- **Relay (Meta).** GraphQL strict + compile-time.

### Form State Management

- **React Hook Form.** Performance-focused.
- **Formik.** Mature but heavier.
- **TanStack Form.** Type-safe.
- **Final Form.** Subscription-based.
- **VeeValidate (Vue).**

### URL State Libraries

- **nuqs (Next.js).** Type-safe URL state.
- **TanStack Router search params.**
- **use-query-params (React Router).**

### Bundling + Code Splitting

- **Webpack code splitting.** dynamic import().
- **Vite dynamic imports.** ESM-based.
- **Module Federation (Webpack 5).** Microfrontends runtime composition.
- **Bundle Analyzer.** webpack-bundle-analyzer, rollup-plugin-visualizer, vite-bundle-visualizer.
- **Route-based code splitting.** Per-route chunks.
- **Component-based code splitting.** React.lazy + Suspense.

### App Shell + Service Workers

- **App Shell Pattern (Google).** Cached shell + dynamic content.
- **Service Worker.** Background script.
- **Workbox (Google).** Service Worker library.
- **PWA tooling.** vite-plugin-pwa, next-pwa, @pwa-builder.

### Cache Client

- **HTTP Cache.** Standard headers (Cache-Control, ETag).
- **Service Worker Cache.** Workbox strategies (CacheFirst / NetworkFirst / StaleWhileRevalidate / NetworkOnly / CacheOnly).
- **TanStack Query cache.** Query cache + mutation cache.
- **Apollo Cache.** Normalized client cache.
- **IndexedDB libs.** Dexie, idb, RxDB.
- **localStorage / sessionStorage.**

### Headless CMS

- **Strapi (open source).** Node.js + JSON.
- **Sanity (real-time).** GROQ query language.
- **Contentful (enterprise).** Cloud-native.
- **Storyblok (visual editing).** Block-based.
- **Hygraph (GraphQL CMS).** Formerly GraphCMS.
- **Payload (TypeScript-first).** Headless CMS + admin.
- **Directus (open source).** Database-first.
- **Ghost (publishing).** Headless blog.
- **Prismic (visual).** Slice-based.
- **DatoCMS.** Enterprise headless.
- **WordPress Headless.** WP REST API / WPGraphQL.

### Headless Commerce

- **commercetools (MACH).** Enterprise.
- **BigCommerce Headless.** Enterprise.
- **Saleor (open source).** Python + GraphQL.
- **Medusa (open source).** Node.js.
- **Shopify Hydrogen + Oxygen.** React-based headless.
- **Vendure (open source).** Node.js + TypeScript.

### Microfrontends

- **Module Federation (Webpack 5 — Zack Jackson).** Runtime composition.
- **Single-SPA.** Multi-framework MFE.
- **Piral.** Modular MFE.
- **qiankun (Ant Design).** Chinese ecosystem.
- **Native Federation.** Webpack-independent.

### Edge Rendering

- **Edge Compute Providers.** Cloudflare Workers, Vercel Edge Functions, Netlify Edge Functions, Fastly Compute@Edge, AWS Lambda@Edge.
- **Edge SSR.** Cloudflare Pages Functions / Vercel Edge SSR.
- **Edge KV / Edge Databases.** Cloudflare D1, Cloudflare Durable Objects, Fastly KV.

### Layout Shell Libraries

- **Mantine AppShell.**
- **Chakra UI Layout.**
- **Tailwind layout patterns.**
- **shadcn/ui layouts.**
- **MUI Drawer + AppBar.**

### Resource Hints + Performance

- **preload.** Critical resources.
- **prefetch.** Future navigation.
- **dns-prefetch.** DNS resolution.
- **preconnect.** Early connection.
- **modulepreload.** ES modules preload.
- **fetchpriority="high".** Resource priority hint.
- **Critical CSS extraction.** Above-the-fold CSS inlined.
- **Performance budget per route.** Kadlec.

### MPA Revival / HTML-over-the-wire

- **HTMX (Carson Gross).** HTML-over-the-wire.
- **Hotwire (DHH).** Rails 7 + Turbo + Stimulus + Strada.
- **Phoenix LiveView (Elixir).** Server-rendered reactive.
- **Blazor (Microsoft).** Server-rendered C#.
- **Unpoly.** Unobtrusive JS.

---

## Vocabulario canonico

### Macro Architecture

- **Composition Hierarchy (Pages → Sections → Composite Components → Components → Primitives).**
- **Atomic Design (Brad Frost).** Atoms / Molecules / Organisms / Templates / Pages.
- **Page-as-Composition vs Page-as-Container.**
- **App Shell vs Content Transiente.**

### Routing

- **Route Map (publicas / autenticadas / protegidas).**
- **File-based / Config-based / Type-safe routing.**
- **Nested routes / Layout routes / Parallel routes / Intercepting routes.**
- **Protected routes / Role-based routing.**
- **Dynamic segments / Catch-all routes.**

### Rendering

- **SPA / SSR / SSG / ISR / CSR / Streaming SSR / Islands Architecture / RSC / Resumability.**
- **Meta-framework.**
- **Edge Rendering.**

### Hydration

- **Full Hydration / Selective Hydration / Progressive Hydration / Lazy Hydration / Resumability.**
- **Astro Client Directives** (client:load / client:idle / client:visible / client:media / client:only).

### Information Architecture

- **Sitemap / Navigation Hierarchy / Breadcrumbs / Global Search / Persistent Filters.**
- **Card Sorting / Tree Testing.**

### State Management

- **Redux / Redux Toolkit / Zustand / Jotai / Recoil / MobX / Pinia / Effector / XState / Valtio / Signals.**
- **TanStack Query / SWR / Apollo Client / urql / Relay.**
- **React Hook Form / Formik / TanStack Form / Final Form / VeeValidate.**
- **nuqs / TanStack Router search params / use-query-params.**

### Cache

- **HTTP Cache / Service Worker Cache / Workbox Strategies (CacheFirst / NetworkFirst / StaleWhileRevalidate).**
- **TanStack Query cache / Apollo Cache.**
- **IndexedDB (Dexie / idb / RxDB).**

### Bundling

- **Webpack / Vite / Bundle Analyzer.**
- **Route-based / Component-based code splitting.**
- **Module Federation.**

### Microfrontends

- **Module Federation / Single-SPA / Piral / qiankun / Native Federation.**

### Headless

- **Headless CMS (Strapi / Sanity / Contentful / Storyblok / Hygraph / Payload / Directus / Ghost / Prismic / DatoCMS / WordPress Headless).**
- **Headless Commerce (commercetools / BigCommerce / Saleor / Medusa / Shopify Hydrogen / Vendure).**
- **MACH Alliance.**
- **Single-head vs Multi-head.**
- **Omnichannel.**

### MPA Revival

- **HTMX / Hotwire (Turbo + Stimulus) / Phoenix LiveView / Blazor / Unpoly.**
- **HTML-over-the-wire.**

### Performance

- **Resource Hints (preload / prefetch / dns-prefetch / preconnect / modulepreload).**
- **Critical CSS extraction.**
- **Performance budget per route (Kadlec).**

### Layout Shell

- **Mantine AppShell / Chakra UI Layout / Tailwind layout / shadcn/ui / MUI Drawer+AppBar.**

### Edge

- **Edge Compute Providers (Cloudflare Workers / Vercel Edge / Netlify Edge / Fastly Compute@Edge / Lambda@Edge).**
- **Edge SSR / Edge KV / Edge Databases (D1 / Durable Objects / Fastly KV).**

### Anti-padroes nomeados

- **SPA puro em produto SEO-critical.** Bad SEO.
- **SSR sem cache em high-traffic.** Server load explosion.
- **State management ad-hoc.** Drift inevitavel.
- **Cliente state vs URL state confusion.** Deep linking quebrado.
- **Bundle sem code splitting em scale.** TTI alto.
- **Headless multi-head sem contract discipline.** Drift entre cabecas.

---

## Praticas recomendadas

### Composition Hierarchy

- **Atomic Design 5-level hierarchy explicit.**
- **Pages → Sections → Composite Components → Components → Primitives mapping documented.**
- **Componentes mapeados para bounded contexts (cross lens-01).**

### Rendering

- **SSG / SSR / ISR / CSR escolha consciente per route.**
- **SSG for marketing / blog / docs.**
- **ISR for dynamic but cacheable.**
- **SSR for personalized authenticated.**
- **CSR for highly interactive dashboards (after auth).**
- **Streaming SSR for above-the-fold prioritization.**

### Hydration

- **Selective hydration (React 18) default em CSR.**
- **Lazy hydration (Astro Client Directives) em static-heavy.**
- **Resumability (Qwik) em large apps com cold-start critico.**

### Routing

- **File-based routing default em meta-frameworks modernos.**
- **Type-safe routing (TanStack Router) em apps complexas.**
- **Protected routes per role (cross lens-09).**
- **Nested layouts (Remix-style).**

### State Management

- **Server state via TanStack Query OR SWR (nao Redux para server data).**
- **Client state via Zustand OR Jotai (lightweight).**
- **Form state via React Hook Form (performance).**
- **URL state via nuqs OR TanStack Router search params (type-safe).**
- **State machines via XState em flows complexos (cross lens-04).**

### Cache

- **TanStack Query cache para server data.**
- **Workbox + Service Worker para PWA.**
- **HTTP cache headers corretos.**

### Bundling

- **Route-based code splitting default.**
- **Component-based code splitting para components heavy.**
- **Bundle Analyzer em CI.**
- **Performance budget per route.**

### Headless

- **Headless CMS para content separado de presentation.**
- **MACH adoption como conjunto (cross lens-14, lens-22).**
- **Contract discipline entre cabecas (cross lens-12).**

### Edge

- **Edge rendering para latency-critical content.**
- **Edge KV / Edge DBs para per-region data.**

### Microfrontends

- **Module Federation em multi-team apps.**
- **Avoid microfrontends para apps small.**

### MPA Revival

- **HTMX / Hotwire em apps server-rendered cm interactividade.**
- **MPA pode ser melhor que SPA para muitos casos.**

---

## Anti-padroes

### Rendering

- **SPA puro em produto SEO-critical.** Bad SEO.
- **SSR sem cache em high-traffic.** Server load explosion.
- **SSG em conteudo realmente dinamico.** Stale data.
- **CSR em conteudo publico discoverable.** SEO penalty.

### Hydration

- **Full hydration em apps large.** Slow TTI.
- **Hydration mismatch.** Hidratacao quebra renders.
- **Lazy hydration sem priority.** Wrong components hidratam primeiro.

### Routing

- **Routing config ad-hoc.** Drift entre rotas.
- **Protected routes implicit.** Bypass facil.
- **Catch-all routes para tudo.** Loses type safety.

### State Management

- **Server state via Redux.** Wrong tool — use TanStack Query.
- **Client state global desnecessario.** Prop drilling alternativa.
- **State management ad-hoc.** Drift inevitavel.
- **URL state vs cliente state confusion.** Deep linking quebrado.

### Cache

- **No HTTP cache headers.** Re-fetch desnecessario.
- **Service Worker cache aggressivo.** Stale UX.
- **Cache invalidation ad-hoc.** Drift.

### Bundling

- **Single bundle em scale.** TTI alto.
- **Sem performance budget.** Bloat acumulado.
- **Module Federation sem governance.** Runtime breaking changes.

### Headless

- **Multi-head sem contract discipline.** Drift entre cabecas.
- **CMS choice sem fit (Sanity para blog, WordPress para complex commerce).**

### Microfrontends

- **MFE em app small.** Overkill.
- **Module Federation sem versioning.** Runtime breaking.
- **MFE sem design system shared.** UI inconsistente.

---

## Gatilhos de deteccao

### Explicita

- **Rendering termos:** "SPA", "SSR", "SSG", "ISR", "CSR", "RSC", "React Server Components", "Streaming SSR", "Islands Architecture", "Astro", "Qwik", "Resumability".
- **Meta-framework:** "Next.js", "Remix", "Nuxt", "SvelteKit", "SolidStart", "Astro", "Eleventy", "QwikCity", "Fresh".
- **Routing:** "File-based routing", "Type-safe routing", "TanStack Router", "Nested routes", "Layout routes", "Parallel routes", "Intercepting routes".
- **State management:** "Redux", "Redux Toolkit", "Zustand", "Jotai", "Recoil", "MobX", "Pinia", "Effector", "XState", "Valtio", "Signals".
- **Server state:** "TanStack Query", "React Query", "SWR", "Apollo Client", "urql", "Relay".
- **Form state:** "React Hook Form", "Formik", "TanStack Form".
- **URL state:** "nuqs", "TanStack Router search params".
- **Hydration:** "Selective hydration", "Progressive hydration", "Lazy hydration", "Resumability", "Astro Client Directives".
- **Bundling:** "Module Federation", "Webpack 5", "Vite", "Bundle Analyzer", "Code splitting".
- **PWA:** "PWA", "Service Worker", "Workbox", "App Shell".
- **Headless CMS:** "Strapi", "Sanity", "Contentful", "Storyblok", "Hygraph", "Payload", "Directus", "Ghost", "Prismic", "DatoCMS", "WordPress Headless".
- **Headless Commerce:** "commercetools", "Saleor", "Medusa", "Shopify Hydrogen".
- **MACH:** "MACH Alliance".
- **MPA Revival:** "HTMX", "Hotwire", "Turbo", "Stimulus", "Phoenix LiveView", "Blazor", "Unpoly".
- **Edge:** "Cloudflare Workers", "Vercel Edge", "Netlify Edge", "Lambda@Edge", "Edge SSR".
- **Atomic Design:** "Atomic Design", "Brad Frost", "Atoms/Molecules/Organisms".
- **Resource hints:** "preload", "prefetch", "dns-prefetch", "preconnect", "modulepreload", "fetchpriority".

### Implicita

- **Briefing menciona "SEO":** SSR / SSG / ISR.
- **Briefing menciona "tempo real":** WebSocket + CSR / Streaming SSR.
- **Briefing menciona "performance":** Code splitting + Resource Hints + Critical CSS.
- **Briefing menciona "multi-cabeca" / "omnichannel":** Headless multi-head.
- **Briefing menciona "white-label":** Headless + theming.
- **Briefing menciona "offline":** PWA + Service Worker + IndexedDB.
- **Briefing menciona "multi-team":** Microfrontends + Module Federation.
- **Briefing menciona "low latency global":** Edge rendering.

---

## Heuristicas finais

### Rendering

- **SSG marketing / blog / docs.**
- **ISR dynamic but cacheable.**
- **SSR personalized authenticated.**
- **CSR interactive dashboards.**
- **Streaming SSR above-the-fold.**

### Hydration

- **Selective default em React 18.**
- **Lazy em static-heavy.**
- **Resumability em large apps.**

### State Management

- **Server state via TanStack Query (nao Redux).**
- **Client state via Zustand OR Jotai.**
- **Form state via React Hook Form.**
- **URL state via nuqs.**

### Bundling

- **Route-based default.**
- **Bundle Analyzer em CI.**
- **Performance budget per route.**

### Headless

- **MACH adoption como conjunto.**
- **Contract discipline entre cabecas.**

### MPA Revival

- **HTMX/Hotwire para muitos casos server-rendered.**

---

## Conexao com lentes irmas

### Upstream

- **Lente 5 — Experience.** UX → UI architecture. **Termos:** Persona, Customer Journey, Information Architecture.
- **Lente 9 — Variability.** Entitlements + roles → protected routes. **Termos:** Role-based routing, Tier.

### Downstream

- **Lente 7 — Components.** UI macro → component library. **Termos:** Component, Atomic Design, Design Tokens.
- **Lente 12 — Integrations.** Contract entre cabecas → API contracts. **Termos:** OpenAPI, GraphQL, Schema.
- **Lente 29 — Content.** Single source para multi-head. **Termos:** Content, Headless CMS.
- **Lente 31 — Surfaces.** Cross-device + Multi-head. **Termos:** Surface, PWA, Cross-device.
- **Lente 24 — Positioning.** Identidade visual cross-cabecas. **Termos:** Brand consistency.
- **Lente 19 — Cost.** Edge rendering cost. **Termos:** Cost per render.
- **Lente 17 — Observability.** RUM Web Vitals. **Termos:** Core Web Vitals, RUM.

### Irmas Onda 5

- **Lente 5 — Experience** (`lens-05-experience`)
- **Lente 7 — Components** (`lens-07-components`)
- **Lente 29 — Content** (`lens-29-content`)
- **Lente 31 — Surfaces** (`lens-31-surfaces`)

### Vocabulario compartilhado

- **Atomic Design** — lens-06 (canonical hierarchy), lens-07 (component impl). Convencao: pattern aqui.
- **Information Architecture** — lens-05 (UX foundation), lens-06 (canonical structural). Convencao: canonical aqui.
- **Progressive Disclosure** — lens-05 (UX principle), lens-06 (macro impl). Convencao: pattern aqui.
- **Rendering strategy (SSR/SSG/ISR/CSR/RSC)** — lens-06 (canonical), lens-24 (SEO impact), lens-19 (cost impact). Convencao: canonical aqui.
- **Headless / MACH** — lens-06 (front-end perspective), lens-14 (coupling), lens-22 (topology). Convencao: front-end aqui.
- **Service Worker / PWA** — lens-06 (UI macro), lens-31 (surface). Convencao: pattern aqui.
- **Microfrontends / Module Federation** — lens-06 (UI architecture), lens-14 (coupling). Convencao: front-end aqui.
- **Edge Rendering** — lens-06 (UI strategy), lens-22 (system topology), lens-23 (platform). Convencao: pattern aqui.
- **TanStack Query / SWR (server state)** — lens-06 (UI state), lens-12 (integration impl). Convencao: pattern aqui.
- **Core Web Vitals** — lens-05 (UX metric), lens-06 (UI perf), lens-17 (observability). Convencao: declared em lens-05.

### Anti-padroes de fronteira

- **Modelar componente individual aqui.** Pertence a lens-07.
- **Modelar UX patterns aqui.** Pertence a lens-05.
- **Modelar API contract aqui.** Pertence a lens-12.
- **Modelar content strings aqui.** Pertence a lens-29.

---

## Adaptacao responsiva macro (v1.51.0+)

Esta lente formaliza a POSTURA de layout responsivo — a peca estrutural macro da "adaptacao responsiva" narrada na art-direction L4 (DESIGN_TAXONOMY secao 8b) e detalhada nos eixos novos v1.51.0+ do axis-cross. Vocabulario capability-level:

- **Tiers semanticos** (`wide`/`medium`/`compact`) espelham os tiers da art-direction — decidir aqui a **Breakpoint strategy** ancora o que o implementador traduz em media/container queries. A alternativa content-driven (breakpoints onde o conteudo pede, nao onde o device esta) e o default sofisticado quando a narrativa nao mapeia device-classes.
- **Fluid vs adaptive layout** decide se a transicao entre tiers e discreta (saltos), fluida (clamp/fluid type continuo) ou hibrida (fluido dentro do tier + salto na fronteira estrutural).
- **Layout reflow per tier** e o contrato que carrega a narrativa L4 ate a modelagem: colapsar / reordenar / substituir / escalar / ocultar-e-revelar declarados por regiao. Sem esse contrato, a responsividade vira afterthought do implementador (anti-padrao).
- **Navigation transformation** — a decisao adaptativa mais estrutural: nav persistente vs menu recolhido (hamburger) vs bottom-bar por tier. Liga com lens-05 (experiencia) e lens-07 (componente de navegacao + container-level adaptivity).

A adaptatividade no nivel do CONTAINER (container queries, resize observer) e a fronteira grafica (rendering technology) vivem em lens-07. A estrategia de alto nivel (mobile-first Wroblewski vs desktop-first) permanece em lens-05.

---

## Limites

- **Componente individual** — lens-07.
- **UX patterns** — lens-05.
- **API contract** — lens-12.
- **Content strings + i18n** — lens-29.
- **Stack meta-framework choice** — Stack Gate.
- **Stack Headless CMS** — Stack Gate.
- **Stack Edge platform** — Stack Gate.
- **Container-level adaptivity + rendering technology** — lens-07 (eixos novos v1.51.0+).
- **Responsive strategy de alto nivel (mobile-first vs desktop-first)** — lens-05.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-06-ui-macro/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 6)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-06/`
- **Agente da lente:** `agents/modeling/wave-5/lens-06-ui-macro.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa partindo do framework canonical (taxonomy 30kB+). Termos taxonomicos canonicos em ingles. ~100 termos + 70 metodos/frameworks (Atomic Design Brad Frost 2013 + Composition Hierarchy, Information Architecture Rosenfeld-Morville Polar Bear Book 1998 + Card Sorting + Tree Testing, Progressive Disclosure Nielsen + Disclosure Triangle + Accordion + Stepper + Wizard, URL as Single Source of Truth + deep linking, Rendering strategies SPA/SSR/SSG/ISR/CSR/Streaming SSR/Islands Architecture/RSC/Resumability, Meta-frameworks React Next.js+Remix+Gatsby+Astro+Eleventy + Vue Nuxt+VitePress+Quasar + Svelte SvelteKit + Solid SolidStart + Qwik+QwikCity + Deno Fresh+Hono + MPA Revival HTMX+Hotwire+Phoenix LiveView+Blazor+Unpoly, Hydration patterns Full+Selective React 18+Progressive+Lazy+Resumability Qwik + Astro Client Directives client:load/idle/visible/media/only, Routing File-based+Config-based+Type-safe TanStack Router+Nested Remix+Layout+Parallel+Intercepting Next.js 13+Protected+Role-based+Dynamic segments, State Management Redux+Redux Toolkit+Zustand+Jotai+Recoil+MobX+Pinia+Effector+XState+Valtio+Signals Preact/Solid/Vue 3.4+, Server State TanStack Query v5+SWR Vercel+Apollo Client+urql Formidable+Relay Meta, Form State React Hook Form+Formik+TanStack Form+Final Form+VeeValidate, URL State nuqs+TanStack Router search params+use-query-params, Bundling Webpack+Vite+Module Federation Webpack 5 Zack Jackson+Bundle Analyzer, App Shell Pattern Google+Service Worker+Workbox+vite-plugin-pwa+next-pwa+@pwa-builder, Cache HTTP+Service Worker Workbox CacheFirst/NetworkFirst/StaleWhileRevalidate+TanStack Query cache+Apollo Cache+IndexedDB Dexie/idb/RxDB, Headless CMS Strapi+Sanity+Contentful+Storyblok+Hygraph+Payload+Directus+Ghost+Prismic+DatoCMS+WordPress Headless, Headless Commerce commercetools+BigCommerce+Saleor+Medusa+Shopify Hydrogen+Vendure, Microfrontends Module Federation+Single-SPA+Piral+qiankun+Native Federation, Edge Cloudflare Workers+Vercel Edge+Netlify Edge+Fastly Compute@Edge+Lambda@Edge+Edge SSR+Edge KV+D1+Durable Objects+Fastly KV, Layout Shell Mantine AppShell+Chakra UI Layout+Tailwind+shadcn/ui+MUI Drawer+AppBar, Resource Hints preload+prefetch+dns-prefetch+preconnect+modulepreload+fetchpriority+Critical CSS extraction+Performance budget per route Kadlec). 19 praticas + 19 anti-padroes + 7 categorias heuristicas + 7 lentes downstream + 10 termos compartilhados + 4 anti-padroes de fronteira + 7 limites. |
| 1.2.0 | 2026-07-16 | Adaptacao responsiva macro (v1.51.0+) — secao nova pareando os 4 eixos novos do axis-cross (Breakpoint strategy, Fluid vs adaptive, Layout reflow per tier, Navigation transformation). Formaliza a postura de layout responsivo narrada na art-direction L4 (DESIGN_TAXONOMY 8b). Limites atualizados (container-level + rendering -> lens-07; responsive strategy alto nivel -> lens-05). |
