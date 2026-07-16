---
type: lens_portal_axis_cross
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

# Portal Axis-Cross — Lente 06: Modelagem de UI Macro

**Companheiro:** `_core/MODELING_PORTAL/core/lens-06-ui-macro/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 6). Arquetipos representam combinacoes coerentes. Decisoes sobre **Rendering strategy + Headless posture + Routing + Bundling + State management + Cache + PWA + Deep linking + Microfrontends** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Modelo de renderizacao** | SPA puro / SSR / SSG / ISR / RSC / Streaming SSR / Islands Architecture |
| **Postura headless** | acoplado / single-head / multi-head |
| **Modelo de roteamento** | client-side puro / server-side / hibrido / hibrido com hidratacao seletiva |
| **Estrategia de bundling** | single bundle / route-based / component-based / module federation / route-based code splitting / module federation para microfrontends |
| **Modelo de estado** | Redux centralizado / atomic Recoil-Jotai / reactive MobX-Vue / server-state via TanStack Query/SWR / RSC implicito |
| **Cache cliente** | sem / HTTP cache / Service Worker PWA / camada propria query cache |
| **Postura PWA** | nao / instalavel basica / completa com offline |
| **Modelo de deep linking** | sem URL state / URL como reflexo / URL como fonte de verdade UI |
| **Postura microfrontends** | nao / por rota / por feature / Module Federation runtime composition / via module federation |
| **Modelo de estado da aplicacao** | Redux-style / atomic (Recoil/Jotai) / reactive (MobX/Vue) / server-state via React Query/SWR / RSC com server-state implicito |
| **Estrategia de cache cliente** | sem cache explicito / HTTP cache padrao / service worker para PWA / camada propria de cache de query |
| **UI Macro por superficie** | quando ha multiplas superficies (liga com Lente 31) |
| **Sub-design-systems por client (v0.14.0+)** | unico DS por client / dois DS por client (`public-routes-ds` + `interface-ds`, conforme natureza distinta entre rotas publicas — landing, marketing, auth — e interface autenticada — dashboard, app interno) / DS hibrido (`hybrid-ds`, quando rotas publicas e interface compartilham linguagem visual integral). Decidido por client (web, mobile, extension, desktop) — cada um pode ter postura diferente. Tokens compartilhados na raiz do client; tokens especificos em cada sub-DS. Componentes em hierarquia: primitivos compartilhados → compostos por sub-DS → templates por sub-DS → paginas por sub-DS. Liga com Lente 7 (componentes) e Lente 31 (superficies) |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Atomic Design adoption (v1.13.0+)** | nao / opt-in / 5-level hierarchy explicit (Atoms/Molecules/Organisms/Templates/Pages) / Molecules / Organisms / Templates / Pages) (Brad Frost 2013) |
| **Composition Hierarchy macro (v1.13.0+)** | informal / Pages → Components / Pages → Sections → Composite Components → Components → Primitives canonical |
| **Meta-framework choice (v1.13.0+)** | nenhum (vanilla) / Next.js / Remix / Nuxt / SvelteKit / SolidStart / Qwik / Astro / Eleventy / Qwik+QwikCity / Gatsby / Fresh (Deno) / Hono |
| **React Server Components adoption (v1.13.0+)** | nao aplicavel / opt-in / sistemic em Next.js App Router |
| **Streaming SSR adoption (v1.13.0+)** | nao / opt-in above-the-fold / sistemic |
| **Server Actions adoption (v1.13.0+)** | nao / opt-in / sistemic em Next.js 13+ |
| **Hydration strategy (v1.13.0+)** | Full / Selective React 18 / Progressive / Lazy Astro Client Directives / Resumability Qwik / Full hydration / Selective hydration React 18 / Progressive hydration / Lazy hydration (Astro Client Directives client:load/idle/visible/media/only) |
| **Islands Architecture adoption (v1.13.0+)** | nao / Astro static-first / Fresh Deno |
| **Routing approach (v1.13.0+)** | File-based (Next.js/Nuxt/SvelteKit/Remix) / Config-based (React Router v6) / Type-safe (TanStack Router) |
| **Routing features (v1.13.0+)** | basic / + Nested routes Remix / + Layout routes / + Parallel routes Next.js 13+ / + Intercepting routes Next.js 13+ |
| **Protected routes pattern (v1.13.0+)** | nao / opt-in / sistemic (auth-guarded + role-based) |
| **Client State library (v1.13.0+)** | nenhum / Redux Toolkit / Zustand / Jotai / Recoil / MobX / Pinia Vue / Effector / XState / Valtio / Signals Preact/Solid/Vue 3.4+ / Pinia (Vue) / Signals (Preact / Solid / Vue 3.4+) |
| **Server State library (v1.13.0+)** | nenhum / TanStack Query v5 (React Query) / SWR Vercel / Apollo Client / urql Formidable / Relay Meta / SWR (Vercel) / urql (Formidable) / Relay (Meta) |
| **Form State library (v1.13.0+)** | nenhum / React Hook Form / Formik / TanStack Form / Final Form / VeeValidate Vue |
| **URL State library (v1.13.0+)** | nenhum / nuqs Next.js / TanStack Router search params / use-query-params / nuqs (Next.js) |
| **Cache strategy Workbox (v1.13.0+)** | nenhum / CacheFirst / NetworkFirst / StaleWhileRevalidate / NetworkOnly / CacheOnly / hybrid |
| **IndexedDB library (v1.13.0+)** | nao / Dexie / idb / RxDB |
| **Headless CMS product (v1.13.0+)** | nao / Strapi (open source) / Sanity / Contentful / Storyblok / Hygraph / Payload TypeScript-first / Directus / Ghost / Prismic / DatoCMS / WordPress Headless / Payload (TypeScript-first) |
| **Headless Commerce product (v1.13.0+)** | nao / commercetools (MACH) / BigCommerce Headless / Saleor (open source) / Medusa / Shopify Hydrogen+Oxygen / Vendure |
| **MACH adoption (v1.13.0+)** | nao / partial / sistemic MACH Alliance certified |
| **HTML-over-the-wire adoption (v1.13.0+)** | nao / HTMX (Carson Gross) / Hotwire (DHH Rails 7 Turbo+Stimulus+Strada) / Phoenix LiveView Elixir / Blazor Microsoft / Unpoly / Blazor (Microsoft) |
| **MPA Revival approach (v1.13.0+)** | nao / Astro static-first / Hotwire / HTMX |
| **Edge Rendering platform (v1.13.0+)** | nao / Cloudflare Workers / Vercel Edge / Netlify Edge / Fastly Compute@Edge / Lambda@Edge / Vercel Edge Functions / Netlify Edge Functions |
| **Edge KV / Edge Databases (v1.13.0+)** | nao / Cloudflare D1 / Durable Objects / Fastly KV |
| **Resource Hints adoption (v1.13.0+)** | nenhum / preload only / + prefetch + dns-prefetch + preconnect + modulepreload + fetchpriority |
| **Critical CSS extraction (v1.13.0+)** | nao / opt-in / sistemic above-the-fold inlined |
| **Performance budget per route (v1.13.0+)** | nao / byte budget / + JS budget + image budget Kadlec |
| **Bundle Analyzer adoption (v1.13.0+)** | nao / opt-in / em CI (webpack-bundle-analyzer / rollup-plugin-visualizer / vite-bundle-visualizer) |
| **Module Federation (Webpack 5) (v1.13.0+)** | nao / opt-in / sistemic em multi-team |
| **Service Worker pattern (v1.13.0+)** | nao / Workbox Google / sw-toolbox / custom / Workbox (Google) |
| **App Shell Pattern adoption (v1.13.0+)** | nao / opt-in / sistemic (Google pattern) |
| **Layout Shell library (v1.13.0+)** | custom / Mantine AppShell / Chakra UI Layout / Tailwind patterns / shadcn/ui / MUI Drawer+AppBar |
| **Routing features advanced (v1.13.0+)** | basic / + Nested routes Remix / + Layout routes / + Parallel routes Next.js 13+ / + Intercepting routes Next.js 13+ |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Eixos novos v1.51.0+

Formalizacao macro da adaptacao responsiva narrada na art-direction L4 (DESIGN_TAXONOMY secao 8b). A lente 06 decide a POSTURA estrutural de layout que se readequa entre tiers; a lente 05 mantem a estrategia de alto nivel (mobile-first vs desktop-first) e a lente 07 desce ao nivel de container. Termos capability-level; literais de framework resolvidos em runtime via Context7.

| Eixo | Opcoes | Nota |
|------|--------|------|
| **Breakpoint strategy (v1.51.0+)** | tiers semanticos wide/medium/compact / breakpoints por conteudo (content-driven) / breakpoints por device-class / escala hibrida (device-class ancora + content-driven refina) | espelha os tiers da art-direction L4; a escolha aqui e a base que o implementador traduz em media/container queries |
| **Fluid vs adaptive layout (v1.51.0+)** | fixo por tier (saltos discretos) / fluido continuo (clamp/fluid type entre tiers) / hibrido (fluido dentro do tier + salto estrutural na fronteira) | fluido continuo evita saltos bruscos mas exige disciplina de min/max; hibrido e o default sofisticado |
| **Layout reflow per tier (v1.51.0+)** | sem reflow declarado (implementador improvisa) / reflow por regiao (colapsar/reordenar/substituir/escalar declarados por secao) / reflow por regiao + ocultar-e-revelar de conteudo secundario | reflow por regiao e o contrato que carrega a narrativa L4 ate a modelagem; sem ele a responsividade vira afterthought |
| **Navigation transformation (v1.51.0+)** | nav persistente em todos os tiers / persistente -> menu recolhido (hamburger) no compact / persistente -> bottom-bar no compact / hibrido por superficie (marketing vs interface autenticada) | a decisao adaptativa mais estrutural; sempre explicita, liga com Lente 5 (experiencia) e Lente 7 (componente de navegacao) |

## Arquetipos canonicos

### Arquetipo A — CSR Pure SPA (Internal Tool / Dashboard)

**Combinacao:**
- Renderizacao: SPA puro CSR
- Headless: acoplado (front + back mesmo deployable) OR single-head
- Roteamento: client-side puro (React Router v6 config-based)
- Bundling: route-based code splitting
- Estado: Zustand + TanStack Query
- Cache: TanStack Query cache
- PWA: nao
- Deep linking: URL como reflexo
- Microfrontends: nao
- Atomic Design: opt-in 3-level
- Meta-framework: nenhum (Vite + React)
- Form State: React Hook Form
- URL State: TanStack Router search params
- Layout Shell: Mantine AppShell

**Quando aplica:**
- Internal admin dashboards
- Authenticated-only B2B tools
- Sem requisitos SEO
- Time pequeno

**Tradeoffs:**
- Simplicity maxima.
- Sem SEO.
- Fast iteration.

---

### Arquetipo B — Next.js Mainstream Universal

**Combinacao:**
- Renderizacao: SSR + ISR + RSC (Next.js App Router)
- Headless: single-head
- Roteamento: file-based (Next.js App Router)
- Routing features: + Nested + Layout routes
- Bundling: route-based + component-based
- Estado: Zustand + TanStack Query v5
- Cache: + HTTP cache + TanStack Query
- PWA: instalavel basica (next-pwa)
- Deep linking: URL como fonte de verdade (nuqs)
- Microfrontends: nao
- Atomic Design: 5-level hierarchy
- Meta-framework: Next.js
- React Server Components: sistemic
- Streaming SSR: opt-in
- Server Actions: opt-in
- Hydration: Selective React 18
- Protected routes: sistemic
- Client State: Zustand
- Server State: TanStack Query v5
- Form State: React Hook Form
- URL State: nuqs
- Cache strategy: StaleWhileRevalidate
- Headless CMS: opt-in (Sanity OR Contentful)
- Resource Hints: prefetch + dns-prefetch
- Critical CSS: opt-in
- Performance budget per route: + JS budget
- Bundle Analyzer: em CI
- Layout Shell: Tailwind patterns

**Quando aplica:**
- B2B SaaS mainstream
- SEO + Internal app combinado
- Multi-locale opt-in
- Time medio

**Tradeoffs:**
- Stack canonical moderno.
- Server + client cohesive.
- Vendor coupling (Vercel optimal).

---

### Arquetipo C — Edge-First Streaming

**Combinacao:**
- Renderizacao: Streaming SSR + RSC
- Edge Rendering: Cloudflare Workers OR Vercel Edge
- Edge KV: Cloudflare D1 + Durable Objects
- Routing: file-based + edge functions
- Cache: HTTP cache (Cloudflare) + TanStack Query
- Deep linking: URL como fonte de verdade
- Resource Hints: completo
- Critical CSS: sistemic
- Performance budget per route: agressivo
- Meta-framework: Next.js OR Remix (edge-compatible)
- Layout Shell: Tailwind

**Quando aplica:**
- Latency-critical global products
- Multi-region by default
- High-traffic public sites

**Tradeoffs:**
- Latency global minimizada.
- Vendor lock-in (Cloudflare / Vercel).
- Edge runtime constraints (no Node.js full).

---

### Arquetipo D — Headless Multi-Head Omnichannel

**Combinacao:**
- Headless: multi-head sistemic
- MACH adoption: sistemic (MACH Alliance)
- Cada cabeca: estrategia de renderizacao + framework propria
- Headless CMS: Contentful OR Storyblok (visual editing)
- Headless Commerce: commercetools OR Saleor
- API contracts entre cabecas e back: sistemic (cross lens-12)
- Cabecas: Web Next.js + Mobile React Native + TVs Smart + Wearables + Totens
- Microfrontends: opt-in por cabeca
- Edge Rendering: per cabeca
- State Management: per cabeca

**Quando aplica:**
- Omnichannel genuine
- Multi-surface (web + mobile + TV + watch + kiosk + white-label)
- Enterprise commerce
- Multi-team (per cabeca)

**Tradeoffs:**
- Independencia entre cabecas.
- Contract discipline mandatoria.
- Coerencia visual problem (cross lens-24).
- Single source of truth content (cross lens-29).

---

### Arquetipo E — Islands Architecture (Astro)

**Combinacao:**
- Meta-framework: Astro
- Islands Architecture: sistemic
- Renderizacao: static-first com client islands
- Hydration: Lazy (Astro Client Directives client:load/idle/visible/media/only)
- Bundling: per-island
- State Management: minimal (per-island)
- Cache: HTTP cache
- PWA: opt-in
- Headless CMS: + Storyblok / Sanity (visual editing)
- Resource Hints: sistemic
- Layout Shell: Tailwind

**Quando aplica:**
- Content-heavy sites
- Marketing + blog + docs
- Performance-critical
- Mostly static com interatividade pontual

**Tradeoffs:**
- Performance maxima.
- Limited interactivity per island.
- Mental model diferente do SPA.

---

### Arquetipo F — Resumable (Qwik)

**Combinacao:**
- Meta-framework: QwikCity
- Renderizacao: SSR + Resumability
- Hydration: zero-hydration (Resumability)
- Bundling: fine-grained automatic
- State Management: Qwik Signals
- Cache: HTTP cache
- Routing: file-based
- Performance budget: agressivo

**Quando aplica:**
- Large apps com cold-start critico
- Multi-screen complex apps
- Mobile-first com slow networks

**Tradeoffs:**
- Cold-start optimal.
- Hydration evitada (zero).
- Ecosystem menor que Next.js / Remix.

---

### Arquetipo G — HTML-over-the-wire (Hotwire/HTMX)

**Combinacao:**
- MPA Revival approach: Hotwire OR HTMX
- Renderizacao: server-rendered (Rails 7 / Phoenix / Django + HTMX / Go + Templ + HTMX)
- Hydration: minimal (server returns HTML)
- State Management: server-side
- Cache: HTTP cache
- Form State: server-side
- Bundling: minimal JS
- Routing: server-side
- Performance budget: muito conservador

**Quando aplica:**
- Server-rendered apps com interactividade pontual
- Rails / Phoenix / Django apps modernos
- Times preferindo server-side
- Apps internas

**Tradeoffs:**
- Simplicity recuperada.
- JS bundle minimo.
- Real-time via Turbo Streams / SSE.
- Limited offline.

---

## Anti-padroes cruzados

### Rendering mismatch

- **SPA puro em produto SEO-critical.** Bad SEO.
- **SSR sem cache em high-traffic.** Server load explosion.
- **SSG em conteudo realmente dinamico.** Stale data.
- **CSR em conteudo publico discoverable.** SEO penalty.

### Hydration mismatch

- **Full hydration em apps large.** Slow TTI.
- **Hydration mismatch.** Hidratacao quebra renders.
- **Lazy hydration sem priority.** Wrong components hidratam primeiro.

### Routing mismatch

- **Routing config ad-hoc.** Drift.
- **Protected routes implicit.** Bypass facil.
- **Catch-all routes para tudo.** Loses type safety.

### State Management mismatch

- **Server state via Redux.** Wrong tool — use TanStack Query.
- **Client state global desnecessario.** Prop drilling alternativa.
- **State management ad-hoc.** Drift.
- **URL state vs cliente state confusion.** Deep linking quebrado.

### Cache mismatch

- **No HTTP cache headers.** Re-fetch desnecessario.
- **Service Worker cache aggressivo.** Stale UX.
- **Cache invalidation ad-hoc.** Drift.

### Bundling mismatch

- **Single bundle em scale.** TTI alto.
- **Sem performance budget.** Bloat acumulado.
- **Module Federation sem governance.** Runtime breaking.

### Headless mismatch

- **Multi-head sem contract discipline.** Drift entre cabecas.
- **CMS choice sem fit.** Wrong tool.

### Microfrontends mismatch

- **MFE em app small.** Overkill.
- **Module Federation sem versioning.** Runtime breaking.
- **MFE sem design system shared.** UI inconsistente.

---

## Heuristicas de calibracao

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

## Regras de combinacao invalida (R1-R18)

### R1 — SPA puro em produto SEO-critical
- **Padrao:** `seo_critical == true AND rendering == "spa_puro_csr"`
- **Acao:** PAUSAR. Bad SEO.

### R2 — SSR sem cache em high-traffic
- **Padrao:** `rendering == "ssr" AND traffic_tier == "high" AND cache_strategy == "nao"`
- **Acao:** AVISAR. Server load explosion risk.

### R3 — Server state via Redux
- **Padrao:** `server_state_lib == "redux"`
- **Acao:** AVISAR. Wrong tool. Use TanStack Query OR SWR.

### R4 — Multi-head sem contract discipline
- **Padrao:** `headless_posture == "multi_head" AND contract_discipline == "nao"`
- **Acao:** PAUSAR. Drift entre cabecas.

### R5 — Module Federation sem versioning
- **Padrao:** `module_federation == true AND versioning == "nao"`
- **Acao:** PAUSAR. Runtime breaking inevitavel.

### R6 — MFE em app small
- **Padrao:** `team_count <= 2 AND microfrontends == "sistemic"`
- **Acao:** AVISAR. Overkill.

### R7 — Hydration mismatch
- **Padrao:** `hydration_mismatch_detected == true`
- **Acao:** PAUSAR. Hidratacao quebra.

### R8 — URL state ausente em deep-linkable feature
- **Padrao:** `feature_deep_linkable == true AND url_state == "nao"`
- **Acao:** AVISAR. Deep linking quebrado.

### R9 — Service Worker cache agressivo
- **Padrao:** `service_worker == true AND strategy == "CacheFirst" AND content_type == "dynamic"`
- **Acao:** AVISAR. Stale UX.

### R10 — Sem performance budget per route
- **Padrao:** `production == true AND performance_budget_per_route == "nao"`
- **Acao:** AVISAR. Bloat acumulado.

### R11 — Catch-all routes para tudo
- **Padrao:** `catch_all_routes_ratio > 0.5`
- **Acao:** AVISAR. Loses type safety.

### R12 — Protected routes implicit
- **Padrao:** `auth_required == true AND protected_routes_pattern == "implicit"`
- **Acao:** PAUSAR. Bypass facil.

### R13 — Atomic Design ad-hoc em scale
- **Padrao:** `component_count > 50 AND atomic_design == "ad_hoc"`
- **Acao:** AVISAR. Component sprawl.

### R14 — Headless CMS choice sem fit
- **Padrao:** `cms_choice_validation == "no_fit"`
- **Acao:** AVISAR. Wrong tool.

### R15 — Edge rendering em conteudo server-state-heavy
- **Padrao:** `edge_rendering == true AND server_state_heavy == true AND edge_kv == "nao"`
- **Acao:** AVISAR. Edge constraints conflict com server state needs.

### R16 — Resource Hints ausentes em production
- **Padrao:** `production_web == true AND resource_hints == "nenhum"`
- **Acao:** AVISAR. Perf loss.

### R17 — Critical CSS ausente em above-the-fold critico
- **Padrao:** `lcp_target_strict == true AND critical_css == "nao"`
- **Acao:** AVISAR. LCP penalty.

### R18 — Bundle Analyzer ausente em CI
- **Padrao:** `production == true AND bundle_analyzer_ci == "nao"`
- **Acao:** AVISAR. Bloat invisible.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-06-ui-macro/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 6)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-06/`
- **Agente da lente:** `agents/modeling/wave-5/lens-06-ui-macro.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross 22kB+). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=CSR Pure SPA Internal Tool, B=Next.js Mainstream Universal, C=Edge-First Streaming, D=Headless Multi-Head Omnichannel, E=Islands Architecture Astro, F=Resumable Qwik, G=HTML-over-the-wire Hotwire/HTMX). 8 categorias anti-padroes cruzados. 7 categorias heuristicas. 18 regras invalidas R1-R18. |
| 1.2.0 | 2026-07-16 | Eixos novos v1.51.0+ — formalizacao macro da adaptacao responsiva (Breakpoint strategy, Fluid vs adaptive layout, Layout reflow per tier, Navigation transformation). Fecha a lacuna estrutural: a narrativa multi-tier da art-direction L4 (DESIGN_TAXONOMY 8b) agora tem contrato de decisao na modelagem de UI Macro. |
