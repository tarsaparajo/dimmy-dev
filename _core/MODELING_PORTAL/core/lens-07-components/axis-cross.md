---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 7
lens_slug: "components"
lens_name: "Modelagem de Componentes (Fase 2 - Componentizacao Extrema)"
wave: 5
portal_version: "1.3.0"
last_updated_at: "2026-07-16"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 07: Modelagem de Componentes

**Companheiro:** `_core/MODELING_PORTAL/core/lens-07-components/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 7). Arquetipos representam combinacoes coerentes. Decisoes sobre **Hierarchy + Composition patterns + Design tokens + Theme + Variants + A11y + Storybook + Versioning + Cross-runtime** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Hierarquia de composicao** | Atomic Design classico / sem hierarquia formal / propria adaptada |
| **Padroes de composicao privilegiados** | props drilling / compound components com context / headless components / hooks / render props / hooks como inversao de controle |
| **Politica de design tokens** | sem tokens / CSS variables / Style Dictionary / semanticos em camadas global → semantica → componente |
| **Modelo de tema** | unico / dual light/dark / multiplos por marca/tenant |
| **Estrategia de variantes** | sem / por prop / CVA Class Variance Authority / sem variantes / CVA (Class Variance Authority) |
| **Politica de acessibilidade per componente** | best effort / role+aria minimo / WCAG AA verified em CI / AAA em primitivos criticos |
| **Storybook ou equivalente** | nao / sem disciplina / + snapshots / + interaction tests + visual regression / + testes de interacao + visual regression |
| **Versionamento da biblioteca** | mesmo da app / SemVer proprio com changelog / SemVer + breaking change policy formal |
| **Estrategia cross-runtime** | apenas web / web + mobile via React Native / em camadas tokens compartilhados + components per surface / KMP/MAUI nativos compartilhados / em camadas (tokens compartilhados, componentes especificos por superficie) / KMP/MAUI verdadeiramente compartilhados (liga com Lente 31) |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Headless UI library (v1.13.0+)** | nenhum / Radix UI WorkOS / Headless UI Tailwind / React Aria Adobe / Ariakit / Floating UI / Downshift / Ark UI Chakra / react-spectrum Adobe / Radix UI (WorkOS) / Headless UI (Tailwind Labs) / React Aria + React Aria Components (Adobe) / Ark UI (Chakra) |
| **Component library choice (v1.13.0+)** | nenhum / shadcn/ui (Radix+Tailwind) / MUI Material UI / Chakra UI / Mantine / Ant Design / NextUI/HeroUI / Park UI / Tremor / DaisyUI / MUI (Material UI Google) / NextUI / HeroUI / Bootstrap (legacy) / Semantic UI (legacy) |
| **Styling library (v1.13.0+)** | Tailwind CSS / + CVA Class Variance Authority / + tailwind-variants / vanilla-extract / styled-components / Emotion / PandaCSS / StyleX Meta / CSS Modules / StyleX (Meta static CSS) / Stitches (deprecated 2023) |
| **Animation library (v1.13.0+)** | nenhuma / Framer Motion / React Spring / Motion One / Auto-Animate FormKit / GSAP GreenSock / Anime.js / Lottie Airbnb / Rive / Auto-Animate (FormKit FLIP) / GSAP (GreenSock industry-standard) / Lottie (Airbnb After Effects) |
| **Design Tokens spec adoption (v1.13.0+)** | nao / W3C DTCG draft / + Style Dictionary multi-platform / + Tokens Studio Figma plugin / W3C Design Tokens Community Group (DTCG) draft / + Tokens Studio (Figma plugin) |
| **Token transformation tool (v1.13.0+)** | nao / Style Dictionary Amazon / Tokens Studio Figma / Knapsack / Specify Design |
| **Token architecture layers (v1.13.0+)** | flat / 2-layer Reference + Component / 3-layer canonical Reference → System/Semantic → Component / 2-layer (Reference + Component) / 3-layer canonical (Reference tokens raw → System/Semantic tokens purpose → Component tokens specific) |
| **Form library (v1.13.0+)** | nenhum / React Hook Form (performance) / TanStack Form (type-safe) / Formik (mature) / Final Form / VeeValidate Vue |
| **Validation schema (v1.13.0+)** | nenhum / Zod / Yup / Joi / Valibot / TypeBox / Ajv |
| **Storybook version (v1.13.0+)** | 6.x / 7.x / 8.x latest / 8.x (latest) |
| **Component Story Format (v1.13.0+)** | CSF2 / CSF3 modern / CSF3 (modern) |
| **Storybook alternative (v1.13.0+)** | Storybook / Ladle Vite-based / Histoire Vue-Svelte-focused / react-cosmos / Ladle (Vite-based) / Histoire (Vue/Svelte-focused) |
| **Storybook testing (v1.13.0+)** | nao / snapshot / + interaction tests Storybook play function / + visual regression / + interaction tests (Storybook play function + Vitest) |
| **Visual Regression tool (v1.13.0+)** | nenhum / Chromatic (Storybook official) / Percy BrowserStack / Applitools AI / BackstopJS / Playwright Screenshots / Reg-suit / Lost Pixel / Percy (BrowserStack) |
| **Component documentation platform (v1.13.0+)** | nao / Storybook Docs MDX / zeroheight / Knapsack / Backlight.io / Specify Design |
| **Component testing approach (v1.13.0+)** | nao / Storybook Interaction Tests / Vitest Browser Mode / Playwright Component / Cypress Component / Jest+RTL traditional / Jest + React Testing Library (traditional) |
| **Universal cross-platform stack (v1.13.0+)** | nenhum / Tamagui RN+Web universal / NativeWind Tailwind RN / Solito BAS RN+Web routing / Expo Router / react-native-paper / React Native Reusables shadcn-style RN / Tamagui (RN+Web universal) / NativeWind (Tailwind for RN) / Solito BAS (RN+Web routing) / React Native Reusables (shadcn-style RN) |
| **KMP/MAUI/Flutter cross-platform (v1.13.0+)** | nao / opt-in para 1-2 platforms / sistemic nativo / sistemic nativo (KMP Kotlin Multiplatform / MAUI Microsoft .NET / Flutter Dart) |
| **Component packaging (v1.13.0+)** | nao / Bit.dev Bit Cloud / Lerna monorepo / Changesets / semantic-release / npm scoped @org/component / GitHub Packages / JSR / Bit.dev (Bit Cloud) / npm scoped packages (@org/component) |
| **Component generators (v1.13.0+)** | nao / Plop.js scaffolding / Hygen templates / Nx generators / Turborepo generators / Plop.js / Hygen |
| **WAI-ARIA APG adoption (v1.13.0+)** | nenhum / opt-in para componentes criticos / sistemic 30+ patterns reference / Alert / Alert Dialog / Breadcrumb / Button / Carousel / Checkbox / Combobox / Dialog / Disclosure / Feed / Grid / Link / Listbox / Menu / Menu Bar / Menu Button / Meter / Radio / Range / Scrollbar / Searchbox / Slider / Spinbutton / Switch / Tabs / Toolbar / Tooltip / Tree / Tree Grid / Window Splitter) |
| **react-aria/react-spectrum Adobe (v1.13.0+)** | nao / opt-in / sistemic full a11y suite |
| **Theme switcher library (v1.13.0+)** | nao / next-themes (Next.js) / use-theme / theme-context custom / CSS Variables + theme attribute native |
| **Compound Components pattern (v1.13.0+)** | nao / opt-in / sistemic Kent C. Dodds pattern / sistemic |
| **Headless Components pattern (v1.13.0+)** | nao / opt-in / sistemic via Radix UI / Headless UI / React Aria |
| **Component variants strategy (v1.13.0+)** | nenhum / per-prop / CVA Class Variance Authority / tailwind-variants / vanilla-extract recipes |
| **Controlled vs Uncontrolled discipline (v1.13.0+)** | ad-hoc / explicit per component / sistemic policy documented |
| **Component states canonical (v1.13.0+)** | 3 (default/hover/focus) / 6 / 10 canonicos (default+hover+focus+active+disabled+loading+error+success+empty+selected) |
| **Animation patterns canonical (v1.13.0+)** | nenhum / entrada+saida apenas / + transitions + micro-interactions / + timing+easing como tokens |
| **ARIA per component (v1.13.0+)** | best effort / role+aria minimo / + WCAG AA verified em CI / + AAA em primitivos criticos |
| **Token categories canonical (v1.13.0+)** | ad-hoc / Color+Typography+Dimension / + Duration+Number+Boolean+Cubic Bezier+Asset+Composite (W3C DTCG categories) |
| **Capacitor/Cordova Web→Mobile bridge (v1.13.0+)** | nao / Capacitor (Ionic) / Cordova (legacy) |
| **ARIA per component verified (v1.13.0+)** | best effort / role+aria minimo / + WCAG AA verified em CI (Storybook a11y axe-core) / + AAA em primitivos criticos |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Eixos novos v1.51.0+

Dois territorios que a narrativa criativa (art-direction L3 motion + secao 8 do DESIGN_TAXONOMY: shader effect, canvas texture, smooth-scroll, pinned scene) atravessa mas que, ate v1.50.0, nenhuma lente classificava: (a) a **tecnologia de renderizacao** que uma secao exige (o "isso aqui e DOM/CSS vs Canvas vs WebGL vs cena 3D") e (b) a **adaptatividade no nivel do container** (a peca companheira da adaptacao macro da lente 06). O eixo "Animation library" pre-existente (v1.13.0+) cobre animadores 2D/DOM (GSAP, Framer, Lottie, Rive); estes eixos novos cobrem a fronteira grafica/3D/smooth-scroll que os protocolos `shader-implementation-protocol` e `animation-implementation-protocol` implementam. Termos capability-level; a lib concreta (a escolha entre um wrapper WebGL vs uma cena 3D vs um motor de smooth-scroll) e congelada como ADR no Stack Gate (Fase 2 desta lente) e os literais de API sao resolvidos em runtime via Context7.

| Eixo | Opcoes | Nota |
|------|--------|------|
| **Container-level adaptivity (v1.51.0+)** | media queries apenas / container queries (componente se adapta ao proprio container, nao ao viewport) / JS-driven resize observer / hibrido (container queries + resize observer para casos alem de CSS) | a peca micro da adaptacao responsiva; container queries permitem o mesmo componente responder em contextos de largura diferentes sem conhecer o viewport |
| **Rendering technology (v1.51.0+)** | DOM/CSS apenas / Canvas 2D (pos-processamento, texturas 2D) / WebGL raw (shaders standalone, sem cena) / 3D scene library (objetos, camera, luz, materiais) / hibrido por secao (a home tem cena 3D, o resto e DOM/CSS) | classifica a exigencia de renderizacao de cada secao narrada no L3; a escolha determina se `shader-implementation-protocol` entra em jogo e qual lib e congelada no Stack Gate |
| **Smooth-scroll engine (v1.51.0+)** | nenhum (scroll nativo) / native CSS scroll-behavior + scroll-driven animations / library-driven (inercia interpolada) / library + scroll-timeline sync (smooth-scroll acoplado a timelines de scrubbing) | o "smooth-scroll engine" e a "scroll-driven timeline" da secao 8 do DESIGN_TAXONOMY; a escolha aqui e o que `animation-implementation-protocol` implementa e o que o Stack Gate congela |
| **Shader authoring approach (v1.51.0+)** | nenhum / fragment shaders standalone (efeito GPU sem cena 3D) / full 3D scene (geometria + materiais + shaders) / pre-baked video/imagem como fallback do efeito | a fronteira mais cara em performance e capability; declara se ha autoria de shader (GLSL/WGSL) real e qual o fallback estatico obrigatorio para device-capability gating |

## Eixos novos v1.52.0+

**Bibliotecas de padroes de interacao (Experience Stack).** Um territorio que a visao de produto e a direcao de arte atravessam mas que nenhuma lente classificava ate v1.51.0: os recursos de interacao ricos que potencializam a UX — arrastar-soltar, editor de nos (canvas de fluxo), grade de dados, editor de texto rico, paleta de comandos, listas virtualizadas, graficos, calendarios, upload de arquivos, e a origem dos toasts de notificacao. Cada recurso mapeia 1:1 a um intent estrutural de wireframe (v1.52.0+) e a curadoria cirurgica e feita pela skill `experience-stack-protocol` no Stack Gate: le as entrelinhas do briefing/product-vision/wireframes/art-direction, propoe a lib-fonte de cada recurso com trade-offs, evita bloat (preferir o built-in do component library salvo necessidade de experiencia declarada), so bibliotecas consolidadas e ativamente mantidas. A lib concreta e congelada como ADR no Stack Gate (Fase 2 desta lente) e os literais de API resolvidos em runtime via Context7. Opcoes com nomes concretos, como o eixo "Animation library" (v1.13.0+).

| Eixo | Opcoes | Nota |
|------|--------|------|
| **Drag-and-drop toolkit (v1.52.0+)** | nao / built-in do component library / dnd-kit / react-dnd / SortableJS / Pragmatic drag-and-drop (Atlassian) | quando ha reordenacao, kanban, transferencia entre listas ou paineis rearranjaveis; mapeia ao intent `arrastar-soltar`/`kanban` do wireframe |
| **Node-based canvas library (v1.52.0+)** | nao / React Flow (xyflow) / Rete.js / tldraw / Konva / diagram-js | quando o produto tem editor de fluxo/pipeline, canvas de nos, whiteboard ou automacao visual; mapeia ao intent `canvas-de-nos` |
| **Data grid library (v1.52.0+)** | tabela simples do component library / TanStack Table (headless) / AG Grid / MUI X Data Grid / Glide Data Grid (virtualizada) | quando ha tabela densa com sort/filter/group/pin/edicao inline/virtualizacao; mapeia ao intent `grade-de-dados` |
| **Rich text editor framework (v1.52.0+)** | nao / textarea simples / Tiptap (ProseMirror) / Lexical (Meta) / Slate / BlockNote | quando ha edicao de conteudo rico, comentarios formatados ou editor tipo documento; mapeia ao intent `editor-rico` |
| **Command palette (v1.52.0+)** | nao / cmdk / kbar / built-in do component library | quando navegacao/acoes por teclado (Cmd+K) potencializam a produtividade em app denso; mapeia ao intent `paleta-de-comandos` |
| **Virtualization library (v1.52.0+)** | nao / TanStack Virtual / react-window / react-virtuoso | quando listas/tabelas/feeds longos exigem render de janela para performance; mapeia ao intent `lista-virtualizada` |
| **Charting library (v1.52.0+)** | nao / Recharts / Nivo / visx / ECharts / Chart.js / Tremor (dashboards) | quando ha dashboard, metricas, series temporais ou visualizacao de dados; mapeia ao intent `grafico-area` |
| **Date-calendar library (v1.52.0+)** | input nativo / built-in do component library / react-day-picker / FullCalendar (agenda) / Temporal-based | quando ha selecao de data/intervalo, agenda ou calendario de eventos; mapeia ao intent `calendario` |
| **File upload pipeline (v1.52.0+)** | input nativo / react-dropzone / Uppy (multipart+resumable) / FilePond | quando ha upload rico, drag-to-upload, preview, resumable ou upload direto para storage; mapeia ao intent `upload-arquivos` |
| **Toast-notification sourcing (v1.52.0+)** | built-in do component library / Sonner / react-hot-toast / dedicada por necessidade de experiencia | mapeia CADA recurso de feedback a sua origem; o default e o built-in do component library — lib dedicada so quando a experiencia declarada (ex.: stacking rico, promise-toasts, undo) justifica; anti-bloat cirurgico |

## Arquetipos canonicos

### Arquetipo A — shadcn/ui Copy-Paste Mainstream

**Combinacao:**
- Hierarquia: Atomic Design classico
- Padroes de composicao: hooks + compound components
- Design tokens: Style Dictionary + 3-layer architecture
- Tema: dual light/dark + next-themes
- Variantes: CVA
- A11y: WCAG AA verified em CI (Storybook a11y addon)
- Storybook: 8.x + CSF3 + interaction tests + Chromatic
- Versionamento: mesmo da app (component library copy-pasted)
- Cross-runtime: apenas web
- Headless UI library: Radix UI (via shadcn/ui)
- Component library: shadcn/ui (copy-paste)
- Styling: Tailwind CSS + CVA
- Animation: Framer Motion
- Design Tokens spec: W3C DTCG
- Token architecture: 3-layer
- Form library: React Hook Form + Zod
- Storybook testing: + visual regression
- Visual Regression: Chromatic
- Component testing: Storybook Interaction Tests
- WAI-ARIA APG: opt-in para componentes criticos
- Theme switcher: next-themes
- Compound Components: opt-in
- Headless Components: sistemic via Radix UI
- Component variants: CVA
- Controlled vs Uncontrolled: explicit per component
- Component states: 10 canonicos
- Animation patterns: + transitions + micro-interactions

**Quando aplica:**
- B2B SaaS mainstream
- React + Tailwind + Next.js
- Time medio com control over components

**Tradeoffs:**
- Flexibility maxima (copy-paste).
- Stack canonical moderno.
- shadcn/ui customization local.

---

### Arquetipo B — Headless UI Library Heavy

**Combinacao:**
- Hierarquia: Atomic Design classico
- Padroes de composicao: headless components sistemic
- Headless UI library: React Aria + React Aria Components (Adobe)
- Component library: nenhum (build on top of headless)
- Styling: vanilla-extract OR PandaCSS
- A11y: AAA em primitivos criticos
- WAI-ARIA APG: sistemic 30+ patterns
- react-aria/react-spectrum Adobe: sistemic
- Compound Components: sistemic
- Storybook: + interaction tests + visual regression

**Quando aplica:**
- A11y-critical products
- Enterprise heavy a11y compliance (EAA 2025)
- Healthcare / Banking / Government

**Tradeoffs:**
- A11y maxima.
- More code per component (no library).
- Adobe React Aria ecosystem.

---

### Arquetipo C — Enterprise Design System Multi-Brand

**Combinacao:**
- Hierarquia: 5-level canonical (Primitivos → Componentes → Compostos → Templates → Paginas)
- Tema: multiplos por marca/tenant
- Design Tokens spec: W3C DTCG sistemic
- Token transformation: Style Dictionary multi-platform
- Token architecture: 3-layer + per-tenant overrides
- Component library: build custom OR Carbon IBM / Lightning Salesforce
- Styling: PandaCSS OR vanilla-extract (zero-runtime)
- Storybook: 8.x + Chromatic + interaction tests sistemic
- Component documentation: zeroheight OR Knapsack
- Versionamento: SemVer + breaking change policy formal
- Component packaging: Bit.dev Bit Cloud OR npm scoped + Changesets
- Cross-runtime: em camadas (tokens compartilhados + components per surface)
- Universal cross-platform: Tamagui em Web+RN
- WAI-ARIA APG: sistemic
- Theme switcher: per-tenant brand
- Compound Components: sistemic
- Component variants: CVA + per-brand
- A11y: AAA em primitivos criticos + 3rd party audit

**Quando aplica:**
- Enterprise multi-brand
- Multi-tenant white-label
- DS serving multiplos produtos / equipes
- Compliance heavy

**Tradeoffs:**
- DS-as-product mindset.
- Investment alto.
- Multi-brand theming via tokens.

---

### Arquetipo D — Universal Cross-Platform Tamagui

**Combinacao:**
- Cross-runtime: tokens compartilhados + components universal
- Universal cross-platform stack: Tamagui (RN+Web universal)
- Component library: Tamagui components
- Styling: Tamagui inline style props
- Hierarquia: Atomic Design adaptada para universal
- Storybook: + Universal stories
- Design Tokens: Tamagui themes + 3-layer
- Component testing: Vitest + RN testing

**Quando aplica:**
- Universal products (Web + iOS + Android single codebase)
- Mobile-first multi-platform
- Startup com small team multi-surface

**Tradeoffs:**
- Single codebase universal.
- Tamagui ecosystem dependency.
- Web second-class em alguns aspects.

---

### Arquetipo E — Component Marketplace Bit.dev

**Combinacao:**
- Component packaging: Bit.dev Bit Cloud sistemic
- Versionamento: Bit Harmony versioning
- Component documentation: Bit Cloud docs
- Cross-team consumption: Bit components
- Storybook: + Bit integration
- Hierarquia: Atomic Design + Bit scopes
- Component generators: Bit generators

**Quando aplica:**
- Large org com multiplos produtos
- Component reuse cross-product mandatory
- Component marketplace internal

**Tradeoffs:**
- Maximum component reuse.
- Bit ecosystem lock-in.
- Operational overhead.

---

### Arquetipo F — Custom Design System from Scratch

**Combinacao:**
- Hierarquia: 5-level canonical
- Padroes de composicao: compound + headless + hooks
- Design Tokens: W3C DTCG + Style Dictionary + 3-layer
- Component library: build custom on top of Radix UI + React Aria
- Styling: PandaCSS OR vanilla-extract
- A11y: AAA + react-aria
- WAI-ARIA APG: sistemic 30+ patterns
- Storybook: + interaction tests + visual regression Chromatic
- Versionamento: SemVer + breaking change policy
- Component packaging: npm scoped + Changesets
- Component documentation: Storybook Docs OR zeroheight
- Theme: multiplos brands
- Tema modes: light + dark + high contrast

**Quando aplica:**
- Differentiation visual mandatory
- Brand-critical
- Long-term investment (5+ anos)
- Team com DS expertise

**Tradeoffs:**
- Differentiation maxima.
- Investment alto.
- Maintenance long-term.

---

### Arquetipo G — Minimal Component-Light

**Combinacao:**
- Hierarquia: sem formal
- Padroes de composicao: props drilling + hooks
- Design tokens: CSS variables apenas
- Tema: unico
- Variantes: por prop
- A11y: role+aria minimo
- Storybook: nao
- Versionamento: mesmo da app
- Cross-runtime: apenas web
- Component library: nenhum custom (use existing)
- Styling: Tailwind CSS
- Animation: CSS transitions only
- Form library: nenhum (controlled inputs)
- WAI-ARIA APG: opt-in

**Quando aplica:**
- MVP / Prototype
- Internal admin / dashboards simples
- Single tenant
- Time muito pequeno

**Tradeoffs:**
- Velocity inicial maxima.
- Refactor inevitavel ao crescer.
- Sem DS discipline.

---

## Anti-padroes cruzados

### Hierarchy mismatch

- **Componentes ad-hoc sem hierarquia em scale.** Sprawl inevitavel.
- **Atomic Design teorico sem aplicacao.** Cosmetic.

### Composition mismatch

- **Props drilling em multiple levels.** Use Context / Compound Components.
- **Render Props em projetos modernos.** Use Hooks.
- **Controlled vs Uncontrolled confusion.** Inconsistencia.

### Headless mismatch

- **Componente nao-acessivel.** WCAG violation.
- **Reinventar Radix UI / React Aria.** Wheel reinvention.

### Styling mismatch

- **Inline styles bypassing tokens.** Inconsistency.
- **Tailwind sem CVA em variants.** Class soup.
- **CSS-in-JS legacy em performance-critical.** Runtime overhead.

### Design Tokens mismatch

- **Hardcoded values em CSS.** Sem design tokens.
- **Tokens sem semantic layer.** Reference + Component apenas.
- **Style Dictionary sem multi-platform.** Single-platform tokens.

### Animation mismatch

- **GSAP em React simple.** Overkill.
- **prefers-reduced-motion ignorado.** A11y violation.

### Forms mismatch

- **Formik em performance-critical.** Re-renders caros.
- **Controlled inputs em large forms.** Performance.

### Storybook mismatch

- **Storybook sem disciplina.** Outdated stories.
- **Sem visual regression.** Visual drift.
- **Sem interaction tests.** Component testing gap.

### Versioning mismatch

- **Component library sem SemVer.** Breaking changes silenciosos.
- **Sem breaking change policy quando DS-shared.** Consumers quebram.

### Cross-Platform mismatch

- **React Native sem Tamagui em Universal claim.** Manual duplication.
- **Capacitor / Cordova em new projects.** Modern alternatives better.

---

## Heuristicas de calibracao

### CDD

- **Atomic Design 5-level + Storybook mandatory.**

### Composition

- **Compound Components em flows multi-step.**
- **Headless Components via Radix / React Aria.**

### Styling

- **Tailwind + CVA default moderno.**

### Design Tokens

- **W3C DTCG + 3-layer architecture.**

### A11y

- **react-aria em a11y-critical.**
- **Storybook a11y em CI mandatory.**
- **APG patterns como reference.**

### Storybook

- **Chromatic visual regression.**
- **Interaction Tests para component testing.**

### Cross-Platform

- **Tamagui em Universal.**
- **NativeWind em RN-only.**

---

## Regras de combinacao invalida (R1-R18)

### R1 — Props drilling em multiple levels
- **Padrao:** `props_drilling_depth > 3`
- **Acao:** AVISAR. Use Context / Compound Components.

### R2 — Componente nao-acessivel em production
- **Padrao:** `production == true AND a11y_policy == "best_effort"`
- **Acao:** PAUSAR. WCAG violation risk.

### R3 — Hardcoded values em vez de design tokens
- **Padrao:** `production == true AND design_tokens == "sem"`
- **Acao:** AVISAR. Inconsistencia.

### R4 — Component library sem SemVer quando DS-shared
- **Padrao:** `ds_shared == true AND versioning == "mesmo_app"`
- **Acao:** PAUSAR. Breaking changes silenciosos.

### R5 — Storybook ausente em component-heavy scale
- **Padrao:** `component_count > 30 AND storybook == "nao"`
- **Acao:** AVISAR. Drift inevitavel.

### R6 — Visual regression ausente em DS-shared
- **Padrao:** `ds_shared == true AND visual_regression == "nao"`
- **Acao:** AVISAR. Visual drift.

### R7 — Tailwind sem CVA em variants
- **Padrao:** `styling == "tailwind" AND variants_count > 3 AND cva == "nao"`
- **Acao:** AVISAR. Class soup.

### R8 — prefers-reduced-motion ignorado
- **Padrao:** `animation_library != "nenhuma" AND prefers_reduced_motion == "nao_suportado"`
- **Acao:** AVISAR. A11y violation.

### R9 — Sem Headless UI library em a11y-critical
- **Padrao:** `a11y_critical == true AND headless_ui_library == "nenhum"`
- **Acao:** AVISAR. Reinvention.

### R10 — Reinventar Radix UI / React Aria
- **Padrao:** `custom_components_a11y_critical == true AND headless_ui_choice == "custom"`
- **Acao:** AVISAR. Wheel reinvention.

### R11 — Style Dictionary sem multi-platform em Universal claim
- **Padrao:** `universal_cross_platform == true AND style_dictionary_multi_platform == "nao"`
- **Acao:** AVISAR. Single-platform tokens.

### R12 — Universal claim sem Tamagui/NativeWind
- **Padrao:** `universal_cross_platform == "claim" AND tamagui_or_nativewind == "nao"`
- **Acao:** AVISAR. Manual duplication.

### R13 — Inline styles bypassing tokens
- **Padrao:** `design_tokens == "sistemic" AND inline_styles_count > 10`
- **Acao:** AVISAR. Inconsistency.

### R14 — Formik em large form performance-critical
- **Padrao:** `form_field_count > 20 AND form_library == "formik"`
- **Acao:** AVISAR. Re-renders caros. Use React Hook Form.

### R15 — Storybook sem disciplina
- **Padrao:** `storybook == true AND stories_outdated_ratio > 0.3`
- **Acao:** AVISAR. Outdated drift.

### R16 — Compound Components ad-hoc em DS-shared
- **Padrao:** `ds_shared == true AND compound_components_pattern == "ad_hoc"`
- **Acao:** AVISAR. Inconsistencia patterns.

### R17 — Controlled vs Uncontrolled inconsistente
- **Padrao:** `form_component_count > 10 AND controlled_uncontrolled_discipline == "ad_hoc"`
- **Acao:** AVISAR. Mixed approach.

### R18 — WAI-ARIA APG ausente em DS enterprise
- **Padrao:** `ds_enterprise == true AND wai_aria_apg_adoption == "nenhum"`
- **Acao:** AVISAR. Patterns reinventados.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-07-components/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 7)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-07/`
- **Agente da lente:** `agents/modeling/wave-5/lens-07-components.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross 22kB+). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=shadcn/ui Copy-Paste Mainstream, B=Headless UI Library Heavy, C=Enterprise Design System Multi-Brand, D=Universal Cross-Platform Tamagui, E=Component Marketplace Bit.dev, F=Custom Design System from Scratch, G=Minimal Component-Light). 10 categorias anti-padroes cruzados. 7 categorias heuristicas. 18 regras invalidas R1-R18. |
| 1.2.0 | 2026-07-16 | Eixos novos v1.51.0+ — fronteira grafica/motion classificada (Container-level adaptivity, Rendering technology DOM/Canvas/WebGL/3D, Smooth-scroll engine, Shader authoring approach). Fecha a lacuna concept->library: a narrativa de shader/canvas/smooth-scroll do L3 agora tem eixo de decisao que o Stack Gate congela como ADR e os protocolos anim/shader implementam via Context7. |
| 1.3.0 | 2026-07-16 | Eixos novos v1.52.0+ — Experience Stack (10 eixos de bibliotecas de padroes de interacao: drag-and-drop, node-canvas, data-grid, rich-text, command-palette, virtualizacao, charting, date-calendar, file-upload, toast-sourcing). Curadoria cirurgica pela skill experience-stack-protocol no Stack Gate; congelamento como ADR na Fase 2. |
