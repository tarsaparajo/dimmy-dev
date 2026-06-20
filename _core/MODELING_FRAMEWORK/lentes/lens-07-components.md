---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-07-components
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-modeling-framework
must_read_together_with:
  - _core/MODELING_FRAMEWORK/preambulo/fluxo-de-dados-e-particao.md
  - _core/MODELING_FRAMEWORK/lentes/lens-01-domain.md
  - _core/MODELING_FRAMEWORK/lentes/lens-02-requirements.md
  - _core/MODELING_FRAMEWORK/lentes/lens-03-data.md
  - _core/MODELING_FRAMEWORK/lentes/lens-04-behavior.md
  - _core/MODELING_FRAMEWORK/lentes/lens-05-experience.md
  - _core/MODELING_FRAMEWORK/lentes/lens-06-ui-macro.md
  - _core/MODELING_FRAMEWORK/lentes/lens-07-components.md
  - _core/MODELING_FRAMEWORK/lentes/lens-08-tests.md
  - _core/MODELING_FRAMEWORK/lentes/lens-09-variability.md
  - _core/MODELING_FRAMEWORK/lentes/lens-10-structural.md
  - _core/MODELING_FRAMEWORK/lentes/lens-11-events.md
  - _core/MODELING_FRAMEWORK/lentes/lens-12-integrations.md
  - _core/MODELING_FRAMEWORK/lentes/lens-13-orchestration.md
  - _core/MODELING_FRAMEWORK/lentes/lens-14-coupling.md
  - _core/MODELING_FRAMEWORK/lentes/lens-15-opportunities.md
  - _core/MODELING_FRAMEWORK/lentes/lens-16-risks.md
  - _core/MODELING_FRAMEWORK/lentes/lens-17-observability.md
  - _core/MODELING_FRAMEWORK/lentes/lens-18-evolution.md
  - _core/MODELING_FRAMEWORK/lentes/lens-19-cost.md
  - _core/MODELING_FRAMEWORK/lentes/lens-20-governance.md
  - _core/MODELING_FRAMEWORK/lentes/lens-21-harness.md
  - _core/MODELING_FRAMEWORK/lentes/lens-22-systems.md
  - _core/MODELING_FRAMEWORK/lentes/lens-23-platform.md
  - _core/MODELING_FRAMEWORK/lentes/lens-24-positioning.md
  - _core/MODELING_FRAMEWORK/lentes/lens-25-release.md
  - _core/MODELING_FRAMEWORK/lentes/lens-26-analytics.md
  - _core/MODELING_FRAMEWORK/lentes/lens-27-teams.md
  - _core/MODELING_FRAMEWORK/lentes/lens-28-privacy.md
  - _core/MODELING_FRAMEWORK/lentes/lens-29-content.md
  - _core/MODELING_FRAMEWORK/lentes/lens-30-support.md
  - _core/MODELING_FRAMEWORK/lentes/lens-31-surfaces.md
  - _core/MODELING_FRAMEWORK/posfacio-camada-meta.md
  - _core/MODELING_FRAMEWORK/posfacio-gates.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-07-components`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-07-components/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-07-components/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 7) Modelagem de Componentes — Fase 2 (Componentização Extrema)
Baseada em **Component-Driven Development**. Modela a construção do front-end a partir de unidades recombinantes: primitivos (átomos visuais como botão, input, ícone, tipografia) → componentes (moléculas funcionais como form field, card, menu item) → componentes compostos (organismos como formulário completo, tabela paginada, modal fluxo) → templates → páginas. Para cada nível define API de props, eventos emitidos, slots e composição, padrões de composição avançados (**compound components** que colaboram via contexto compartilhado; **headless components** separando lógica/estado/acessibilidade da apresentação; **render props** e **hooks** como mecanismos de inversão de controle; **controlled vs uncontrolled** para campos e widgets, com a escolha explicitada por componente), estado local vs estado elevado vs estado global, fluxo de dados end-to-end da interação até a persistência, variantes visuais, estados do componente (default, hover, focus, active, disabled, loading, error, success, empty), características de animação descritas em linguagem natural (entrada, saída, transições, micro-interações, timing e easing conceitual), comportamento responsivo, acessibilidade por componente (roles ARIA, foco, navegação por teclado), isolamento em design system / storybook, **design tokens** como fonte da verdade de aparência (cores, tipografia, espaçamento, raios, sombras, durações, easings — expressos em camadas global, semântica e de componente, com temas e modos claros/escuros/alto-contraste derivados por transformação) e versionamento da biblioteca de componentes. Trata a **API do componente como contrato público**, com política de depreciação e migração equivalente à de APIs externas quando o design system serve múltiplos produtos ou equipes.

**Eixos de Decisão.** Hierarquia de composição (Atomic Design clássico / sem hierarquia formal — componentes ad hoc / hierarquia própria adaptada). Padrões de composição privilegiados (props drilling tradicional / compound components com context / headless components com lógica separada da apresentação / hooks como inversão de controle predominante / render props). Política de design tokens (sem tokens — valores hard-coded / tokens em CSS variables / tokens via Style Dictionary com transformações por superfície / tokens semânticos em camadas global → semântica → componente). Modelo de tema (tema único / dual light/dark / múltiplos temas por marca/tenant — ligação com item 9, Variabilidade). Estratégia de variantes (sem variantes / variantes por prop / CVA — Class Variance Authority / cva equivalente). Política de acessibilidade por componente (best effort / role + aria mínimo / WCAG AA verificado em CI / AAA em primitivos críticos). Storybook ou equivalente (não / sim sem disciplina / sim com snapshots / sim com testes de interação + visual regression). Versionamento da biblioteca (mesmo da app / SemVer próprio com changelog / SemVer + breaking change policy formal). estratégia cross-runtime (componentes apenas web / componentes web + mobile via React Native ou similar / componentes em camadas — design tokens compartilhados, componentes específicos por superfície / KMP/MAUI com componentes verdadeiramente compartilhados entre runtimes nativos).

**Cruzada com Lente 31.** Em produto multi-superfície, esta lente decide o que é compartilhado entre runtimes (tokens, lógica de validação, hooks puros) e o que é específico (componentes visuais por superfície). A política de compartilhamento é decidida na Lente 31 (eixo 4 — estratégia de reuso de código entre superfícies) e materializada aqui.
