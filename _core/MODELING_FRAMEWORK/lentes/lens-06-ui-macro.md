---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-06-ui-macro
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-06-ui-macro`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-NN-ui-macro/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-NN-ui-macro/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 6) Modelagem de UI — Fase 1 (Macro)
Modela a arquitetura visual e navegacional do produto em visão panorâmica. Define wireframes de cada página, hierarquia macro de composição (páginas → seções → componentes compostos → componentes → primitivos) ainda no nível esquelético, mapa de rotas (públicas, autenticadas, protegidas por permissão), fluxos de navegação entre páginas, pontos de entrada e saída do produto, fluxo de dados macro da aplicação (autenticação, sessão, rotas autenticadas, redirecionamentos, guards, server state vs client state, cache cliente, invalidação), estrutura de layout compartilhado (shell, sidebar, header, áreas de conteúdo), regiões responsivas de alto nível, densidade informacional por página e relação entre páginas e bounded contexts de domínio. Inclui **information architecture** (taxonomia de conteúdo, agrupamento, nomenclatura de navegação, breadcrumbs, busca global, filtros persistentes), **progressive disclosure** como estratégia macro de redução de carga cognitiva (revelar capacidades conforme o usuário avança), **estado em URL e deep linking** (o que deve ser expressável por URL para compartilhamento, bookmark, back/forward previsível e debugging operacional vs o que fica apenas em estado de cliente), **estratégia de renderização** como decisão macro (SSR, SSG, ISR, CSR, streaming, ilhas) com impacto direto em SEO (ligação com item 24), tempo para primeiro pixel e custo operacional (ligação com item 19), e **code splitting por rota** e suas consequências para latência percebida e orçamento de bundle. Considera também a **fronteira entre app shell persistente e conteúdo transiente**, essencial para SPAs e apps que simulam experiência nativa. Trata **Headless como decisão macro de arquitetura do front-end**: quando o front consome o back exclusivamente via API contratada (REST, GraphQL, RPC), múltiplas cabeças podem consumir o mesmo back — site, app mobile, totens, smart TVs, wearables, superfícies white-label, experiências embedadas em parceiros — com cada cabeça tendo sua própria estratégia de renderização, framework e release cadence. Essa decisão impõe disciplina ao item 12 (Integrações) porque o contrato entre cabeças e back vira contrato público interno com as mesmas exigências de versionamento, deprecation policy e sandbox parity que APIs externas. Em produtos omnichannel genuínos, o framework reconhece que "UI Macro" deixa de ser singular — há uma UI Macro por cabeça — e que a coerência da experiência através das cabeças passa a ser problema de Posicionamento (item 24, identidade verbal e visual consistente) e de Conteúdo (item 29, fonte única de verdade alimentando múltiplas apresentações). O objetivo geral é ter a visão aérea do front-end antes de descer para o componente.

**Eixos de Decisão.** Modelo de renderização web (SPA puro / SSR / SSG / ISR / RSC / streaming SSR / islands architecture). Postura headless (acoplado — front e back em mesmo deployable / headless single-head / headless multi-head). Modelo de roteamento (client-side puro / server-side / híbrido com hidratação seletiva). Estratégia de bundling (single bundle / route-based code splitting / component-based code splitting / module federation para microfrontends, ligação com posição em microfrontends). Modelo de estado da aplicação (Redux-style centralizado / atomic — Recoil/Jotai / reactive — MobX/Vue / server-state via React Query/SWR sem store global / RSC com server-state implícito). Estratégia de cache cliente (sem cache explícito / HTTP cache padrão / service worker para PWA / camada própria de cache de query). Postura PWA (não / instalável básica / PWA completa com offline). Modelo de deep linking (sem URL state / URL como reflexo de filtros e seleção / URL como fonte de verdade do estado de UI). Postura microfrontends (não / por rota / por feature / via module federation com runtime composition). modelagem de UI Macro **por superfície** quando há múltiplas superfícies (web, mobile, extensão, desktop) — cada superfície tem sua própria UI Macro coerente com a estratégia de mapa de superfícies modelada na Lente 31.

**Cruzada com Lente 31.** Quando o produto tem múltiplas superfícies, esta lente é instanciada por superfície, e a coerência entre as instâncias é responsabilidade da Lente 31 (decisões transversais — autenticação unificada, design tokens compartilhados, deep linking cross-superfície, identidade visual coerente).
