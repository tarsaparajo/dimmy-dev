---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 7
lens_slug: "components"
lens_name: "Modelagem de Componentes (Fase 2 - Componentizacao Extrema)"
wave: 5
portal_version: "1.2.0"
last_updated_at: "2026-07-16"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 07: Modelagem de Componentes

**Tipo:** Documento canonico de lente.
**Consumidor primario:** agente `lens-07-components`.
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-07-components/axis-cross.md`.

---

## Filosofia

Esta lente modela **a construcao do front-end a partir de unidades recombinantes** via **Component-Driven Development (CDD)**.

**Hierarquia recombinante canonical:**
- **Primitivos** (atomos visuais — botao, input, icone, tipografia)
- **Componentes** (moleculas funcionais — form field, card, menu item)
- **Componentes Compostos** (organismos — formulario completo, tabela paginada, modal fluxo)
- **Templates**
- **Paginas**

**Para cada nivel define:**
- API de props
- Eventos emitidos
- Slots e composicao

**Padroes de composicao avancados (canonical):**
- **Compound Components.** Colaboram via contexto compartilhado (Kent C. Dodds pattern).
- **Headless Components.** Separando logica/estado/acessibilidade da apresentacao.
- **Render Props** + **Hooks** como mecanismos de inversao de controle.
- **Controlled vs Uncontrolled.** Para campos e widgets, escolha **explicitada por componente**.

**Estado:** local vs elevado vs global.

**Estados do componente canonical (10):** default / hover / focus / active / disabled / loading / error / success / empty / selected.

**Design Tokens como fonte da verdade de aparencia:**
- Cores / tipografia / espacamento / raios / sombras / duracoes / easings.
- Camadas: **global → semantica → componente**.
- Temas e modos (claro/escuro/alto-contraste) derivados por transformacao.

**API do Componente como Contrato Publico.** Politica de deprecation + migration equivalente a APIs externas quando design system serve multiplos produtos ou equipes.

**Posicao na Pipeline:**
- **Onda:** 5 (Surfaces + Interaction)
- **Predecessoras:** Lente 6 (UI Macro — visao panoramica)
- **Sucessoras:** Lente 8 (Tests — component testing), Lente 29 (Content — i18n strings), Lente 24 (Positioning — brand consistency)
- **Fase 2 pos-Stack Gate:** Sim — Component library + Styling library + Animation library + Storybook version sao stack-specific.

---

## Metodos e frameworks aplicaveis

### Component-Driven Development (CDD)

- **Component-Driven Development (CDD).** Build UI bottom-up from components.
- **Storybook (Chromatic / Brad Frost / Arunoda Susiripala).** Industry standard for component dev.
- **Bit.dev (Bit Cloud).** Component cloud distribution.
- **Component Marketplace.** Bit Harmony / npm packages / GitHub Packages.

### Atomic Design hierarchy

- **Atomic Design (Brad Frost, 2013).** 5-level hierarchy.
  - **Atoms.** Buttons / Inputs / Icons / Typography.
  - **Molecules.** Form fields / Cards / Menu items.
  - **Organisms.** Forms / Tables / Modals.
  - **Templates.** Page-level structure (no real data).
  - **Pages.** Specific instances.
- **Page → Section → Composite → Component → Primitive (Brad Frost variant).**

### Composition Patterns

- **Compound Components (Kent C. Dodds).** Components colaborando via React Context.
- **Headless Components.** Logic separado de presentation. Libraries: Radix UI / Headless UI / React Aria.
- **Render Props.** Function-as-children pattern (legacy, mostly replaced by hooks).
- **Hooks (React).** Inversao de controle moderna.
- **Custom Hooks.** Reusable logic.
- **Controlled vs Uncontrolled components.** Form-specific pattern.

### Headless UI Libraries

- **Radix UI (WorkOS).** Unstyled accessible primitives.
- **Headless UI (Tailwind Labs).** Tailwind-focused.
- **React Aria + React Aria Components (Adobe).** Full a11y suite.
- **Ariakit.** Accessible patterns.
- **Floating UI.** Tooltip / Popover positioning.
- **Downshift.** Autocomplete + dropdown.
- **react-spectrum (Adobe).** Full design system on React Aria.
- **Ark UI (Chakra).** Headless framework-agnostic.

### Component Libraries comparison

- **shadcn/ui (Shadcn).** Copy-paste components (Radix + Tailwind).
- **MUI (Material UI).** Google Material Design.
- **Chakra UI.** Themed components.
- **Mantine.** Full-featured.
- **Ant Design.** Enterprise.
- **NextUI / HeroUI.** Tailwind-based.
- **Park UI.** Ark UI-based.
- **Tremor.** Dashboard-focused.
- **DaisyUI.** Tailwind plugin.
- **Bootstrap.** Legacy.
- **Semantic UI.** Legacy.

### CSS-in-JS / Styling Libraries

- **Tailwind CSS.** Utility-first.
- **CVA (Class Variance Authority — Joe Bell).** Component variants.
- **tailwind-variants.** CVA variant.
- **vanilla-extract.** Zero-runtime CSS-in-JS.
- **styled-components.** Tagged template (legacy modern).
- **Emotion.** Performance-focused CSS-in-JS.
- **PandaCSS.** Zero-runtime + design tokens.
- **StyleX (Meta).** Static CSS extraction.
- **CSS Modules.** Scoped CSS standard.
- **Stitches.** Variants + tokens (deprecated 2023).

### Design Tokens

- **W3C Design Tokens Community Group (DTCG).** Draft spec.
- **Token format.** name + value + type + description + extensions.
- **Token categories.** Color / Typography / Dimension / Duration / Number / Boolean / Cubic Bezier / Asset / Composite.
- **Token transformations.** CSS variables / iOS / Android / Web Components / multiple platforms.
- **Style Dictionary (Amazon).** Multi-platform token build.
- **Tokens Studio (Figma plugin).** Token management.
- **Knapsack.** Token + component documentation.
- **Specify Design.** Design tokens management.
- **Token Engineering.** Discipline.
- **3-layer token architecture:**
  - **Reference tokens (raw).** Foundational values.
  - **System tokens (semantic).** Purpose-based.
  - **Component tokens (specific).** Component-level.

### Animation Libraries

- **Framer Motion.** React animation library.
- **React Spring.** Physics-based.
- **Motion One.** Web Animations API wrapper.
- **Auto-Animate (FormKit).** Automatic FLIP animations.
- **GSAP (GreenSock).** Industry-standard pro animation.
- **Anime.js.** Lightweight.
- **Lottie (Airbnb).** After Effects animations.
- **Rive.** Interactive animations.

### Form Patterns

- **Controlled inputs.** React state-driven.
- **Uncontrolled inputs.** Ref-driven.
- **React Hook Form (Bluebill1049).** Performance-focused.
- **TanStack Form (Tanner Linsley).** Type-safe.
- **Formik (formium).** Mature but heavier.
- **Final Form.** Subscription-based.
- **VeeValidate (Vue).**
- **Validation schemas.** Zod / Yup / Joi / Valibot / TypeBox / Ajv.

### Storybook Ecosystem

- **Storybook 8 (latest).** Industry standard.
- **Component Story Format 3 (CSF3).** Modern format.
- **Storybook Docs.** MDX-based.
- **Storybook a11y addon (axe-core).**
- **Storybook design addon (Figma).**
- **Storybook Test (Playwright).** Component testing.
- **Storybook Interaction Tests.** play function.
- **Ladle.** Vite-based Storybook alternative.
- **Histoire.** Vue/Svelte-focused.
- **react-cosmos.** Alternative.

### Visual Regression Testing

- **Chromatic (Storybook official).** Cloud visual regression.
- **Percy (BrowserStack).** Visual testing platform.
- **Applitools.** AI-powered.
- **BackstopJS.** Open source.
- **Playwright Screenshots.** Test framework screenshots.
- **Reg-suit.** Open source.
- **Lost Pixel.** Open source.

### Component Documentation Platforms

- **Storybook Docs.** MDX-based.
- **zeroheight.** Design system docs.
- **Knapsack.** Design system platform.
- **Backlight.io.** Design system platform.
- **Specify Design.**

### Component Testing

- **Storybook Interaction Tests.** play function with Vitest.
- **Vitest Browser Mode.** Component tests in browser.
- **Playwright Component Tests.**
- **Cypress Component Testing.**
- **WebdriverIO Component Testing.**
- **Jest + React Testing Library.** Traditional unit testing.

### Universal / Cross-Platform Component Libraries

- **Tamagui.** React Native + Web universal.
- **NativeWind.** Tailwind for React Native.
- **Solito (BAS).** React Native + Web routing.
- **Expo Router.** Universal routing.
- **react-native-paper.** Material Design RN.
- **React Native Reusables.** shadcn-style RN.
- **Capacitor (Ionic).** Web → Mobile bridge.
- **Cordova (legacy).** Web → Mobile bridge.
- **KMP (Kotlin Multiplatform).** Native cross-platform.
- **MAUI (Microsoft).** .NET cross-platform.
- **Flutter.** Dart cross-platform.

### Component Packaging

- **Bit.dev (Bit Cloud).** Component distribution.
- **Bit Harmony.** Modern Bit.
- **Lerna.** Monorepo packages.
- **Changesets.** Versioning + changelogs.
- **semantic-release.** Automated versioning.
- **npm scoped packages (@org/component).**
- **GitHub Packages.**
- **JSR (JavaScript Registry).** Modern alternative to npm.

### Component Generators

- **Plop.js.** Component scaffolding.
- **Hygen.** Templates.
- **Nx generators.** Nx workspaces.
- **Turborepo generators.**

### Accessibility per Component

- **WAI-ARIA Authoring Practices Guide (APG).** Reference patterns.
- **APG Patterns:** Accordion / Alert / Alert Dialog / Breadcrumb / Button / Carousel / Checkbox / Combobox / Dialog / Disclosure / Feed / Grid / Link / Listbox / Menu / Menu Bar / Menu Button / Meter / Radio / Range / Scrollbar / Searchbox / Slider / Spinbutton / Switch / Tabs / Toolbar / Tooltip / Tree / Tree Grid / Window Splitter.
- **ARIA Roles + States + Properties.**
- **Focus Management.** Focus trap / Focus return / Focus visible.
- **Keyboard Navigation.** Tab order / Arrow keys / Escape / Enter / Space.
- **react-aria + react-spectrum (Adobe).** Full a11y suite implementation.
- **Storybook a11y addon (axe-core).**

### Theme

- **next-themes.** Theme management for Next.js.
- **use-theme.** React theme hook.
- **theme-context.** Custom Context-based.
- **CSS Variables + theme attribute.** Native CSS approach.
- **Dark mode patterns.** System / Manual / Both.
- **High Contrast Mode (Windows).**
- **prefers-color-scheme media query.**
- **prefers-reduced-motion media query.**

---

## Vocabulario canonico

### CDD + Composition Hierarchy

- **Component-Driven Development (CDD).**
- **Atomic Design (Brad Frost).** Atoms / Molecules / Organisms / Templates / Pages.
- **Primitivos / Componentes / Componentes Compostos / Templates / Paginas (5-level canonical do framework).**

### Composition Patterns

- **Compound Components (Kent C. Dodds).**
- **Headless Components.**
- **Render Props.**
- **Hooks (React).**
- **Custom Hooks.**
- **Controlled vs Uncontrolled.**

### Headless UI

- **Radix UI / Headless UI Tailwind / React Aria Adobe / Ariakit / Floating UI / Downshift / react-spectrum / Ark UI.**

### Component Libraries

- **shadcn/ui / MUI / Chakra UI / Mantine / Ant Design / NextUI / Park UI / Tremor / DaisyUI / Bootstrap / Semantic UI.**

### Styling Libraries

- **Tailwind CSS / CVA / tailwind-variants / vanilla-extract / styled-components / Emotion / PandaCSS / StyleX / CSS Modules / Stitches (deprecated).**

### Design Tokens

- **W3C Design Tokens Community Group (DTCG).**
- **Style Dictionary (Amazon) / Tokens Studio Figma / Knapsack / Specify Design.**
- **3-layer architecture (Reference → System/Semantic → Component).**

### Animation

- **Framer Motion / React Spring / Motion One / Auto-Animate / GSAP / Anime.js / Lottie / Rive.**

### Forms

- **React Hook Form / TanStack Form / Formik / Final Form / VeeValidate.**
- **Zod / Yup / Joi / Valibot / TypeBox / Ajv.**

### Storybook

- **Storybook 8 / CSF3 / Storybook Docs / Storybook a11y addon / Storybook Test / Storybook Interaction Tests.**
- **Ladle / Histoire / react-cosmos.**

### Visual Regression

- **Chromatic / Percy / Applitools / BackstopJS / Playwright Screenshots / Reg-suit / Lost Pixel.**

### Component Testing

- **Storybook Interaction Tests / Vitest Browser / Playwright Component / Cypress Component / Jest+RTL.**

### Universal / Cross-Platform

- **Tamagui / NativeWind / Solito / Expo Router / react-native-paper / React Native Reusables.**
- **Capacitor / Cordova / KMP / MAUI / Flutter.**

### Packaging

- **Bit.dev / Lerna / Changesets / semantic-release / npm scoped / GitHub Packages / JSR.**

### Generators

- **Plop.js / Hygen / Nx generators / Turborepo generators.**

### Accessibility

- **WAI-ARIA Authoring Practices Guide (APG).**
- **30+ APG patterns canonical.**
- **ARIA Roles + States + Properties.**
- **Focus Management.**
- **Keyboard Navigation.**

### Theme

- **next-themes / use-theme / CSS Variables / theme attribute.**
- **Dark mode / High Contrast / prefers-color-scheme / prefers-reduced-motion.**

### Component States canonical (10)

- **default / hover / focus / active / disabled / loading / error / success / empty / selected.**

### Anti-padroes nomeados

- **Componentes ad-hoc sem hierarquia.** Sprawl.
- **Props drilling em multiple levels.** Use Context / Compound Components.
- **Componente sem variantes via prop.** Hardcoded.
- **Componente sem a11y baseline.** Cross WCAG violation.
- **Tokens hardcoded.** Sem design tokens.
- **Storybook ausente em scale.** Drift inevitavel.
- **Componente sem versioning quando DS-shared.** Breaking changes silenciosos.

---

## Praticas recomendadas

### CDD

- **Atomic Design 5-level hierarchy.**
- **Storybook como primary dev environment.**
- **Component-First development (vs page-first).**

### Composition Patterns

- **Compound Components em flows multi-step (Kent C. Dodds).**
- **Headless Components via Radix UI / React Aria.**
- **Hooks over Render Props (modern).**
- **Controlled vs Uncontrolled escolha explicita per component.**

### Headless UI

- **Radix UI default em React + Tailwind.**
- **React Aria Adobe em a11y-critical.**
- **Ariakit para patterns adicionais.**

### Component Libraries

- **shadcn/ui em new projects (copy-paste flexibility).**
- **MUI / Chakra UI / Mantine em mature projects.**
- **Build custom DS apenas com investment justificado.**

### Styling

- **Tailwind CSS + CVA default moderno.**
- **vanilla-extract / PandaCSS em performance-critical.**
- **CSS Modules em projects conservadores.**

### Design Tokens

- **W3C DTCG spec adoption.**
- **3-layer architecture (Reference → System → Component).**
- **Style Dictionary para multi-platform.**
- **Tokens Studio em Figma-heavy workflow.**

### Animation

- **Framer Motion default em React.**
- **Lottie para complex pre-designed animations.**
- **Auto-Animate para simple FLIP.**

### Forms

- **React Hook Form + Zod (modern stack).**
- **TanStack Form em type-safe heavy.**

### Storybook

- **Storybook 8 + CSF3.**
- **Storybook a11y addon em CI.**
- **Storybook Interaction Tests para component testing.**
- **Chromatic para visual regression.**

### A11y

- **WAI-ARIA APG patterns como reference.**
- **react-aria em a11y-critical components.**
- **Storybook a11y addon em CI mandatory.**
- **WCAG AA verified em CI.**

### Cross-Platform

- **Tamagui em React Native + Web universal.**
- **NativeWind em RN com Tailwind.**

### Packaging

- **Bit.dev em large component libraries.**
- **Changesets em monorepo.**
- **semantic-release para automated versioning.**

---

## Anti-padroes

### Hierarchy mismatch

- **Componentes ad-hoc sem hierarquia.** Sprawl inevitavel.
- **Atomic Design teorico sem aplicacao.** Cosmetic.

### Composition mismatch

- **Props drilling em multiple levels.** Use Context / Compound Components / Hooks.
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

## Gatilhos de deteccao

### Explicita

- **CDD termos:** "Component-Driven Development", "Storybook", "Bit.dev".
- **Atomic Design:** "Atomic Design", "Brad Frost", "Atoms/Molecules/Organisms/Templates/Pages".
- **Composition:** "Compound Components", "Kent C. Dodds", "Headless Components", "Render Props", "Hooks", "Controlled vs Uncontrolled".
- **Headless UI libs:** "Radix UI", "Headless UI", "React Aria", "Ariakit", "Floating UI", "Downshift", "react-spectrum", "Ark UI".
- **Component libraries:** "shadcn/ui", "MUI", "Chakra UI", "Mantine", "Ant Design", "NextUI", "Park UI", "Tremor", "DaisyUI".
- **Styling:** "Tailwind", "CVA", "tailwind-variants", "vanilla-extract", "styled-components", "Emotion", "PandaCSS", "StyleX", "CSS Modules".
- **Design Tokens:** "Design Tokens", "W3C DTCG", "Style Dictionary", "Tokens Studio", "Knapsack", "Specify Design".
- **Animation:** "Framer Motion", "React Spring", "Motion One", "Auto-Animate", "GSAP", "Anime.js", "Lottie", "Rive".
- **Forms:** "React Hook Form", "TanStack Form", "Formik", "Final Form", "Zod", "Yup", "Valibot".
- **Storybook:** "Storybook 8", "CSF3", "Storybook Docs", "Storybook a11y", "Ladle", "Histoire".
- **Visual Regression:** "Chromatic", "Percy", "Applitools", "BackstopJS", "Playwright Screenshots", "Lost Pixel".
- **Component testing:** "Storybook Interaction Tests", "Vitest Browser", "Playwright Component", "Cypress Component".
- **Cross-platform:** "Tamagui", "NativeWind", "Solito", "Expo Router", "Capacitor", "KMP", "MAUI", "Flutter".
- **Packaging:** "Bit.dev", "Lerna", "Changesets", "semantic-release", "JSR".
- **A11y:** "WAI-ARIA", "APG", "Authoring Practices Guide", "react-aria", "axe-core".

### Implicita

- **Briefing menciona "design system":** Atomic Design + Storybook + Tokens.
- **Briefing menciona "acessibilidade":** Headless UI + react-aria + APG.
- **Briefing menciona "multi-brand":** Design Tokens + theme switching.
- **Briefing menciona "cross-platform":** Tamagui / RN / Flutter.
- **Briefing menciona "consistencia visual":** Design Tokens + Storybook + visual regression.

---

## Heuristicas finais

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

## Conexao com lentes irmas

### Upstream

- **Lente 6 — UI Macro.** Macro architecture → component decisions. **Termos:** Atomic Design hierarchy.

### Downstream

- **Lente 8 — Tests.** Component testing. **Termos:** Storybook Interaction Tests, Visual Regression.
- **Lente 29 — Content.** i18n strings em components. **Termos:** Microcopy.
- **Lente 24 — Positioning.** Brand consistency. **Termos:** Brand voice, Design tokens.
- **Lente 9 — Variability.** Multi-tenant theming + white-label. **Termos:** Theme, Tier-based variants.

### Irmas Onda 5

- **Lente 5 — Experience** (`lens-05-experience`)
- **Lente 6 — UI Macro** (`lens-06-ui-macro`)
- **Lente 29 — Content** (`lens-29-content`)
- **Lente 31 — Surfaces** (`lens-31-surfaces`)

### Vocabulario compartilhado

- **Atomic Design** — lens-06 (macro hierarchy), lens-07 (component impl). Convencao: canonical em ambas.
- **Design Tokens** — lens-07 (canonical), lens-09 (theming + variability), lens-24 (brand). Convencao: canonical aqui.
- **Headless Components** — lens-07 (canonical), lens-06 (architecture impact). Convencao: canonical aqui.
- **Storybook** — lens-07 (component dev), lens-08 (component testing). Convencao: canonical aqui.
- **WCAG / a11y** — lens-05 (UX principles), lens-07 (component impl). Convencao: canonical aqui per component.
- **Theme** — lens-07 (component impl), lens-09 (multi-tenant), lens-24 (brand). Convencao: pattern aqui.
- **Form State (React Hook Form / TanStack Form)** — lens-06 (state management), lens-07 (form components). Convencao: declared em lens-06.
- **Animation patterns** — lens-07 (canonical), lens-05 (UX micro-interactions). Convencao: canonical aqui.
- **CVA (Class Variance Authority)** — lens-07 (component variants). Convencao: canonical aqui.
- **Compound Components** — lens-07 (canonical pattern). Convencao: canonical aqui.

### Anti-padroes de fronteira

- **Modelar macro architecture aqui.** Pertence a lens-06.
- **Modelar i18n string content aqui.** Pertence a lens-29.
- **Modelar UX patterns aqui.** Pertence a lens-05.
- **Modelar test impl tecnica aqui.** Pertence a lens-08.

---

## Fronteira grafica e adaptatividade de container (v1.51.0+)

Esta lente classifica dois territorios que a narrativa criativa da art-direction atravessa mas que nenhuma lente cobria ate v1.50.0 — os eixos novos v1.51.0+ do axis-cross. Vocabulario capability-level; a lib concreta e congelada como ADR no Stack Gate e os literais de API resolvidos em runtime via Context7.

- **Container-level adaptivity** — a peca micro da adaptacao responsiva (a macro vive em lens-06). Container queries permitem que o mesmo componente responda ao proprio container, nao ao viewport — indispensavel para design systems onde um card vive em larguras diferentes. Resize observer cobre o que CSS nao alcanca.
- **Rendering technology** — o eixo que classifica a exigencia de renderizacao de cada secao narrada no L3 (motion) do DESIGN_TAXONOMY (secao 8: shader effect, canvas texture): DOM/CSS vs Canvas 2D vs WebGL raw vs cena 3D vs hibrido por secao. Esta decisao determina se o `shader-implementation-protocol` entra em jogo na implementacao.
- **Smooth-scroll engine** — o "smooth-scroll engine" + "scroll-driven timeline" da secao 8: scroll nativo vs CSS scroll-driven animations vs motor com inercia interpolada vs motor acoplado a timelines de scrubbing. Implementado pelo `animation-implementation-protocol`.
- **Shader authoring approach** — a fronteira mais cara: nenhum vs fragment shaders standalone vs cena 3D completa vs fallback pre-renderizado. Declara se ha autoria real de shader (GLSL/WGSL) e o fallback estatico obrigatorio para device-capability gating.

O eixo pre-existente **Animation library (v1.13.0+)** cobre animadores 2D/DOM (Framer Motion, GSAP, Lottie, Rive); os eixos novos cobrem a fronteira grafica/3D/smooth-scroll — complementares, nao redundantes. A macro-adaptacao (breakpoint strategy, layout reflow, navigation transformation) vive em lens-06.

---

## Limites

- **Macro architecture** — lens-06.
- **UX patterns** — lens-05.
- **i18n strings** — lens-29.
- **Test impl tecnica** — lens-08.
- **Brand voice** — lens-24.
- **Stack component library choice** — Stack Gate.
- **Stack styling library choice** — Stack Gate.
- **Rendering-tech / smooth-scroll / shader library choice** — Stack Gate (Fase 2 desta lente, eixos v1.51.0+).
- **Macro responsive posture (breakpoint strategy, layout reflow, navigation transformation)** — lens-06.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-07-components/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 7)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-07/`
- **Agente da lente:** `agents/modeling/wave-5/lens-07-components.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa partindo do framework canonical (taxonomy 30kB+). Termos taxonomicos canonicos em ingles. ~120 termos + 70 metodos/frameworks (Component-Driven Development + Storybook + Bit.dev, Atomic Design Brad Frost 2013 5-level + 5-level canonical framework Primitivos→Componentes→Compostos→Templates→Paginas, Compound Components Kent C. Dodds + Headless Components + Render Props + Hooks + Controlled vs Uncontrolled, Headless UI Radix UI WorkOS + Headless UI Tailwind + React Aria+Components Adobe + Ariakit + Floating UI + Downshift + react-spectrum + Ark UI, Component Libraries shadcn/ui+MUI+Chakra UI+Mantine+Ant Design+NextUI+Park UI+Tremor+DaisyUI+Bootstrap, Styling Tailwind CSS + CVA Joe Bell + tailwind-variants + vanilla-extract + styled-components + Emotion + PandaCSS + StyleX Meta + CSS Modules + Stitches deprecated, W3C Design Tokens Community Group DTCG + Style Dictionary Amazon + Tokens Studio Figma + Knapsack + Specify Design + 3-layer Reference→System/Semantic→Component, Animation Framer Motion + React Spring + Motion One + Auto-Animate + GSAP + Anime.js + Lottie + Rive, Forms React Hook Form Bluebill1049 + TanStack Form + Formik + Final Form + VeeValidate + Zod/Yup/Joi/Valibot/TypeBox/Ajv, Storybook 8 + CSF3 + Storybook Docs + a11y addon axe-core + design addon Figma + Test Playwright + Interaction Tests + Ladle + Histoire + react-cosmos, Visual Regression Chromatic + Percy BrowserStack + Applitools AI + BackstopJS + Playwright Screenshots + Reg-suit + Lost Pixel, Component Documentation Storybook Docs + zeroheight + Knapsack + Backlight.io + Specify Design, Component Testing Storybook Interaction + Vitest Browser + Playwright Component + Cypress Component + WebdriverIO + Jest+RTL, Cross-platform Tamagui + NativeWind + Solito BAS + Expo Router + react-native-paper + React Native Reusables + Capacitor Ionic + Cordova + KMP Kotlin Multiplatform + MAUI Microsoft + Flutter, Packaging Bit.dev Bit Cloud + Bit Harmony + Lerna + Changesets + semantic-release + npm scoped + GitHub Packages + JSR, Generators Plop.js + Hygen + Nx generators + Turborepo, WAI-ARIA Authoring Practices Guide APG 30+ patterns + ARIA Roles+States+Properties + Focus Management + Keyboard Navigation + react-aria+react-spectrum Adobe, Theme next-themes + use-theme + CSS Variables + dark mode + High Contrast + prefers-color-scheme + prefers-reduced-motion). 18 praticas + 18 anti-padroes + 7 categorias heuristicas + 4 lentes downstream + 10 termos compartilhados + 4 anti-padroes de fronteira + 7 limites. |
| 1.2.0 | 2026-07-16 | Fronteira grafica e adaptatividade de container (v1.51.0+) — secao nova pareando os 4 eixos novos do axis-cross (Container-level adaptivity, Rendering technology DOM/Canvas/WebGL/3D, Smooth-scroll engine, Shader authoring approach). Classifica a exigencia de renderizacao das secoes narradas no L3 e liga aos protocolos anim/shader + Stack Gate. |
