<div align="center">

# Dimmy Dev

![Dimmy Dev](assets/hero.png)

**Briefing em linguagem natural → projeto modelado, especificado, implementado e evoluível.**
Sistema operacional de documentação, evolução arquitetural e implementação de código — agente *schema-driven* e *spec-driven*, multi-provider.

[![Versão](https://img.shields.io/badge/versão-1.155.0-green.svg)](.claude-plugin/plugin.json)
[![Providers](https://img.shields.io/badge/providers-Claude%20Code%20·%20OpenCode%20·%20Codex%20·%20Antigravity-blue.svg)](#instalação)
[![Licença](https://img.shields.io/badge/licença-Proprietary-lightgrey.svg)](LICENSE)

</div>

---

## O que é

Dimmy Dev conduz um produto do briefing à evolução incremental, mantendo uma **fonte da verdade documental (Brain)** pareada com o código executável. Opera como harness completo — *feedforward*, *feedback*, separação de papéis e autorregulação — com aprovação humana como autoridade final.

**Multi-provider:** roda nativamente em **Claude Code, OpenCode, Codex CLI e Antigravity**. O substrato gerado é universal — o mesmo projeto é lido por qualquer provider, em qualquer ordem, sem reconversão.

## Pipeline

```
Briefing → Modeling (9 ondas + 2 gates) → SDD → Implementing → Evolving
                                                                    ↕
                                                            (loops aninhados)
```

> Antes do briefing, a capacidade transversal opt-in **`/product-vision`** pode ser a primeira etapa: a partir de um briefing bruto, materializa um documento de visão de produto ponta a ponta em `core/product-vision/`, que o `/ingest` (ou `/canonize`) então destila no briefing estruturado.

### Fases

| Fase | O que faz | Agentes |
|------|-----------|---------|
| **Briefing** | Captura a visão do produto + auditoria de profundidade (`/deepen`) + capacidades transversais (Product/Architecture Vision, **Solution Design**, **Component Orchestration**, Harness, System Planes, Data Vision, DevOps, **Compliance**, Security, grupo de Design) + loops de crítica/completude (Product/Architecture Tribunal, Completeness Audit) + deliberação sob medida (Council). | 24 |
| **Modeling** | 32 lentes em 9 ondas + 2 decision gates. | 37 |
| **SDD** | Spec-Driven Development: specs, planos, tasks. | 4 |
| **Implementing** | Execução test-first (TDD) + Eval-Driven Development (EDD) + materialização de entrega (DevOps). | 7 |
| **Quality** | Revisão de ondas e specs + ciclo de QA estruturado. | 5 |
| **Evolving** | Features, fixes e ajustes com propagação controlada. | 3 |
| **Transversal** | Brain, Git, grafo, init, migração e auto-melhoria. | 12 |

### Estágios da pipeline (visão macro)

| # | Fase | Conteúdo macro |
|---|------|----------------|
| 1 | **Briefing** | Product/Architecture Vision · Harness · System Planes · Data · DevOps · Security · grupo Design · Tribunais · Completeness · Solution Design · Component Orchestration · Council · `/deepen` → `/canonize` → **`/readiness`** (portão para a modelagem) |
| 2 | **Modeling** | 9 ondas (wave-0..wave-8) · 32 lentes · cada onda: DAG → lentes → Wave Review · Phase 2 = 15 lentes. Gates internos: **Architecture Gate** após Onda 1 (congela a forma) · **Stack Gate** após Onda 7 (congela a matéria) |
| 3 | **SDD** | Spec-Driven Development: Spec → Plan → Task + Spec Review |
| 4 | **Implementation** | orchestrator → enrich (frontend/backend) → TDD/EDD/DevOps → reviewer (fidelity gaps) → QA |
| 5 | **Evolution** | branches · propagação controlada · `/evolve-briefing` |

> **Canonize 360 (v1.69.0+):** canonizar dentro de uma evolution branch é legítimo. O substrato `core/` permanece **global** (não há cópia por branch), mas o **apontamento** passa a resolver pela track ativa: em branch ele é gravado no `branch-briefing.md`, e só chega ao trunk na **promoção human-gated do merge** (a segunda escrita autorizada no briefing do trunk após o congelamento, ao lado do `iteration_log`); no abandono, é revertido. Caso canônico: um `/brand refresh` numa branch que depois canoniza ali mesmo.

### Pipeline de modelagem

Cada onda é cercada por um **Decision Axes Gate (DAG)** antes (trava os eixos de decisão das lentes) e um **Wave Review** depois (revisão semântica consultiva):

```
Onda 0 — Enquadramento:        Posicionamento · Requisitos · Oportunidades
Onda 1 — Risco:                Governança · Privacy · Riscos
  ═══ ARCHITECTURE DECISION GATE ═══
Onda 2 — Núcleo Semântico:     Domínio · Comportamento · Eventos
Onda 3 — Forma Macro:          Sistemas · Acoplamento · Dados · Times
Onda 4 — Limites e Conexões:   Estrutural · Integrações · Variabilidade
Onda 5 — Superfícies:          Experiência · Superfícies · UI Macro · Componentes · Conteúdo
Onda 6 — Motor de Execução:    Orquestração · Harness AI · Observabilidade
Onda 7 — Infraestrutura:       Plataforma · Release · Custo
  ═══ STACK DECISION GATE ═══
Onda 8 + Fase 2:               Testes · Evolução · Dados · Suporte · Static Code Quality
```

### Capacidades transversais no briefing

Antes da modelagem, capacidades **transversais opt-in** expandem e definem o produto em camadas que se embrulham — cada uma cai por cima do que a anterior destilou no briefing, com **linguagem ubíqua** e sem congelar stack (o congelamento é dos gates). A modelagem depois **fatia e lapida** essas definições; a implementação as garante.

```
/product-vision      Visão de produto ponta a ponta            -> core/product-vision/
  └─ /architecture-vision   Visão arquitetural (embrulha)       -> core/architecture-vision/
       ├─ /harness          9 Harness Dimensions (fatia)        -> core/harness/
       ├─ /system-planes    14 Integration Planes (fatia)       -> core/system-planes/
       ├─ /data-vision      11 Data Domains (fatia)             -> core/data-vision/
       ├─ /devops           Postura de entrega (embrulha)       -> core/devops/
       ├─ /compliance       12 Compliance Domains (a obrigação)  -> core/compliance/
       └─ /security          Postura de segurança (passada final adversarial) -> core/security/

  Grupo de Design (produtos com front-end, via /design):
    /product-defense  →  /brand  →  /wireframes  →  /art-direction
    tese + léxico        marca       telas           personalidade visual
    -> core/product-defense/ · core/brand/ · core/wireframes/ · core/art-direction/

  As três suítes de Design (v1.150.0+, agregadas por /design):
    /branding  a marca FORA do produto     — o quadro parado
    /uiux      a marca DENTRO do produto   — a superfície que responde
    /content   tudo que é escrito          — o texto
    Regra de pertencimento (_core/DESIGN_SUITE_PROTOCOL.md): pelo OBJETO, nunca pela fase.

  Suite de Content — tudo que é escrito (v1.149.0+, via /content):
    /content inventory → notifications · emails · products · legal · seo · help · onboarding
    o denominador sob gate    o texto real, na voz, ANTES da modelagem
    -> core/content/   (o corpus vira ROTA-0: a implementação materializa em vez de autorar)

  Suite de UI/UX — a marca DENTRO do produto (v1.148.0+, via /uiux):
    /ui-libraries → /wireframes → /interaction-inventory → /art-direction (L0-bis..L4)
    libs com pesquisa   telas       toasts/erros/estados     direção + craft + motion
    -> core/ui-libraries/ · core/wireframes/ · core/interaction-inventory/
       · core/art-direction/{_experience-direction.md, _craft-standards.md, pages/}

  Suite de Branding — a marca FORA do produto (v1.147.0+, via /branding):
    /brand-voice → /brand-direction → /brand-composition → /image-direction
    voz operacional  direção institucional  o sistema de peças  direção de imagem
      → /brand-assets --for=institutional → /brandbook     (+ /offer-design em paralelo)
    -> core/brand/{04-brand-voice.md, direction/, composition/, image-direction.md,
                   assets/institutional/, brand-book/} · core/offer-design/

  Loops de crítica/completude/decomposição (opt-in, sobre a visão/arquitetura antes de /canonize):
    /product-tribunal        autarquia de produto & negócio critica a visão        -> core/product-tribunal/
    /architecture-tribunal   autarquia técnica critica o design agêntico/sistema    -> core/architecture-tribunal/
    /completeness-audit      acha o essencial-mas-ausente + elicita requisitos      -> core/completeness-audit/
    /solution-design         decupa a solução técnica de uma feature (viab→arq→algo→spec) -> core/solution-design/{capability}/
    /component-orchestration mapeia a saga cross-componente de um processo           -> core/component-orchestration/{process}/

  Deliberação sob medida (opt-in, a qualquer momento):
    /council                 projeta um conselho de personas-lente p/ uma entrega   -> core/council/{assunto}-{run-id}/

  ═══ cada uma destilada no briefing via /canonize ═══
                        ↓
                   /readiness  →  modelagem em ondas
```

**Ordem recomendada** (cada capacidade tem human-gate — o Product é decisão do operador):

```
/product-vision → /architecture-vision → /harness → /system-planes
  → /data-vision → /devops → /compliance → /security → /deepen → /readiness
```

- `/deepen` — por último (contexto máximo): audita profundidade e captura decisão de produto ainda aberta. Uma passada leve `/deepen scan` logo após `/product-vision` também vale.
- `/devops` — pré-gate D1-D5 de plataforma (arquétipo obrigatório); sinais de stack viram sugestão ao Stack Gate, não congelam.
- `/data-vision` — pré-gate V1-V3 (não-bloqueante) + 11 Data Domains; `_boundary-map.md` evita duplicar as Lentes 3 (Data) e 26 (Analytics).
- `/compliance` — pré-gate C1-C3 (não-bloqueante) + 12 Compliance Domains; varre TODO `core/` + briefing e registra cada obrigação com **dono downstream** e evidência exigida. Descreve **a obrigação** (o QUE o regime exige); a mecânica de proteção é do `/security` e o lar de modelagem é a Lente 20 (Governance).
- `/security` — passada final adversarial; a partir da v1.68.0 minera as jurisdições e regimes de `core/compliance/` no pré-gate S1.

**Front-end** (grupo de Design, via `/design`): `/product-defense → /brand → /wireframes → /art-direction` — veste marca e experiência antes da modelagem de UI (Lentes 5/6/7/31); `/art-direction` carrega um contrato de fidelidade que a implementação honra.

**Opt-in, fora do espinho linear** (a qualquer momento, não bloqueiam transição):

- **Deliberação:** `/council` — projeta um conselho de personas-lente sob medida para produzir uma entrega (copy, naming, pricing, fluxo, julgar uma ideia) → `core/council/`.
- **Crítica:** `/product-tribunal` (produto & negócio) e `/architecture-tribunal` (técnica) contestam a visão/arquitetura com veredito de prontidão; `/completeness-audit` acha o essencial-mas-ausente + elicita requisitos.
- **Decomposição:** `/solution-design` decupa **uma feature** (viabilidade → arquitetura → algoritmo → spec) → `core/solution-design/{capability}/`; `/component-orchestration` mapeia **um processo** cross-componente (componentes → ordem → dados → guards/retry → estado) → `core/component-orchestration/{process}/`.

> `/solution-design` (per-feature) e `/component-orchestration` (per-processo, product-wide) rodam **contra o briefing** — que a essa altura já tem os bounded contexts e absorveu a visão — **depois de `/architecture-vision`**; ambos alimentam a modelagem após `/canonize` (Lentes 4/10/13 e 13/11/4/1/22), sem congelar. Os tribunais e o `/completeness-audit` rodam sobre a visão/arquitetura, antes de `/canonize`.

### Pipeline de implementação

Na fase de implementação, o **`impl-orchestrator`** coordena por task: enriquece o contexto (frontend/backend), roteia para o executor certo por flag, e sequencia. Três executores **paralelos e complementares**, seguidos de revisão e QA:

```
                    ┌─────────────────── impl-orchestrator ───────────────────┐
                    │  enriquecimento: impl-frontend · impl-backend            │
                    └──────────────────────────┬──────────────────────────────┘
                                                ↓  (por flag da task)
   tests_required ─────► impl-executor       (TDD  — código determinístico)
   evaluation_required ► impl-eval-executor  (EDD  — componentes estocásticos)
   devops_required ────► impl-devops         (DevOps — IaC/CI-CD/config)
                                                ↓  (sequência: TDD → EDD → DevOps)
                    impl-reviewer   verifica fidelidade contra specs/contratos/ADRs
                                    + fidelity gaps: art_direction · frontend_nfr · harness ·
                                      system_planes · architecture_vision · data_vision ·
                                      devops · security · contract · storybook
                                                ↓
                    /review  (impl-reviewer)  ·  /qa  (qa-orchestrator + qa-executor,
                                                  planos derivados da spec, evidências)
```

O `impl-devops` valida os artefatos de entrega via um **validation-gate ladder** (fmt/lint → validate → plan/dry-run → policy) e **nunca aplica em infra real** — o deploy é human-gated fora do agente. O `impl-reviewer` audita fidelidade ao que foi canonizado (findings `*_fidelity_gap`); o ciclo de QA (`/qa`) executa planos derivados da spec e do Definition of Done da fatia, com captura de evidências.

Quando a Lente 25 modela uma **política de gates de deploy** (`deployment_gate_policy` — applicability-gated por dimensão, determinística + estocástica, *pontes não portões*), o `impl-devops` a materializa como **required-check de CI que bloqueia a promoção a produção** (o `apply` real segue human-gated); o `/readiness launch` é o preview consultivo. Na EDD, modelos-candidatos declarados pelo operador disparam um **benchmark** ranqueado por evidência, registrado num **model-playbook** consultável.

Toda verdade que o código será cobrado entra já no tempo de spec — direção de arte, contratos transversais, postura de entrega, prova empírica canonizada, esqueleto de wireframes e a forma de código das lentes (partição/variação/acoplamento/evolução) —, para que a spec aprovada não seja cega ao que o reviewer verifica depois. Na execução, a task carrega ciclo de vida canônico (pendente → em progresso → concluída, ou bloqueada com motivo em disco); o executor **roda** a validação e registra a evidência mais o manifesto de implementação (diff dos arquivos + wiring de produção); o `impl-reviewer` confere cada critério de aceite contra o teste ou a avaliação que o cobre, cataloga divergências em findings `*_fidelity_gap` (incluindo `data_fidelity_gap` e `architecture_gate_fidelity_gap`) e persiste veredito + drift num relatório ancorado; o `gap-radar` sinaliza (advisory) uma lente modelada mas consumida por nada. Um bug crítico bloqueia as tasks do seu subsistema até verificação no QA; a avaliação estocástica vira relatório ancorado; e a ordenação de tasks é topológica sobre o grafo de dependências.

## Componentes

| Tipo | Quantidade | Localização |
|------|-----------|------------|
| Agentes | **103** | `agents/` |
| Skills | **152** | `skills/` |
| Schemas | **104** | `schemas/` |
| Templates | 95 | `templates/` (arquivos `.md`) |
| Migrations | **167** | `migrations/` |
| Core | **50** | `_core/` (arquivos `.md` na raiz) |
| Manifests | 4 | `manifests/` |
| Providers | 4 | `providers/` |

> **Contagens conferidas contra o disco a cada release** (`/plugin-coherence-check --structural` audita a cadeia de migrações desde a v1.120.0; ver `_core/DERIVED_COUNTER_INVARIANT.md`). **Conferidas pela primeira vez em v1.120.0:** Quatro das oito estavam defasadas — migrações **87 → 137**, `_core/` **28 → 37**, schemas **92 → 93**, manifests **2 → 4** —, todas erradas **para menos**, que é a direção que ninguém audita porque não parece exagero. É a mesma classe que o `substrate_count_mismatch` já persegue nos artefatos de projeto, aplicada ao próprio README: *uma contagem declarada e nunca derivada diverge por desenho*.

### Agentes

#### Briefing
| Agente | Descrição |
|--------|-----------|
| `briefing-ingest` | Incorpora texto em linguagem natural ao briefing estruturado. |
| `briefing-foresight` | Sugere expansões cirúrgicas do briefing. |
| `briefing-radar` | Mede cobertura do briefing vs. ondas e detecta brechas. |
| `briefing-resolver` | Resolve contradições detectadas na ingestão. |
| `briefing-harness` | Cognitive Harness Designer — 9 Harness Dimensions. |
| `briefing-system-planes` | System Integration Planes Designer — 14 planes. |
| `briefing-security` | Security Posture Designer — 12 Security Domains. |
| `briefing-devops` | DevOps & Delivery Architect — 12 DevOps Delivery Domains + pré-gate D1-D5 de plataforma em `core/devops/`. |
| `briefing-data-vision` | Data & Analytics Vision Designer — 11 Data Domains + pré-gate V1-V3 + `_boundary-map.md` em `core/data-vision/`; consumido pelas Lentes 3/26 (`data_vision_fidelity_gap`). |
| `briefing-compliance` | Regulatory & Compliance Posture Designer — 12 Compliance Domains + pré-gate C1-C3 + `_regime-map.md` + `_obligation-register.md` (dono downstream obrigatório) em `core/compliance/`; consumido pela Lente 20 Governance como primária (`compliance_fidelity_gap` no impl). |
| `briefing-council` | Council Designer — conselho de personas-lente para deliberar sobre uma solicitação. |
| `product-vision-writer` | Product Vision Writer — documento de visão de produto ponta a ponta em `core/product-vision/`. |
| `architecture-vision-writer` | Architecture Vision Writer — visão arquitetural pré-briefing cruzando 9 Harness Dimensions × 14 Integration Planes em `core/architecture-vision/`. |
| `solution-design-writer` | Solution Design Writer (v1.60.0+) — decupagem técnica construtiva de uma feature/algoritmo (viabilidade → arquitetura → algoritmo → spec) em `core/solution-design/{capability}/`, per-feature, não-vinculante. |
| `product-tribunal` | Product Tribunal — crítica adversarial de um conselho fixo de 7 autoridades sênior de produto & negócio (a autarquia) sobre um substrato materializado, em rodadas datadas em `core/product-tribunal/`. |

#### Briefing — grupo de Design (Brand & Front-end)
| Agente | Descrição |
|--------|-----------|
| `product-defense-writer` | Product Defense Writer — tese do produto, mapa de objeções e léxico canônico multilíngue em `core/product-defense/`. |
| `brand-designer` | Brand Designer — mini-pipeline de identidade de marca em camadas (B0–B7) via arquétipos-lente em `core/brand/`. **(v1.147.0+)** o B4 vira três locks (tipografia, paleta, o resto) e o B7 materializa a **voz operacional**. |
| `content-writer` | **(v1.149.0+)** Content Writer — o **corpus de conteúdo** escrito **antes da modelagem**, na voz da marca: notificações, e-mails, produtos internos, corpus legal (com **human-gate e disclaimer jurídico obrigatórios**), SEO, ajuda e onboarding. O inventário **semeia** o `content_surface_inventory` da Lente 29. |
| `ui-librarian` | **(v1.148.0+)** UI Librarian — descobre **quais bibliotecas de interação** o produto exige, com **pesquisa web real** e fonte datada (manutenção, peso e acessibilidade envelhecem). `non_binding_upstream`: o ADR continua sendo do Stack Gate. |
| `interaction-designer` | **(v1.148.0+)** Interaction Designer — o **universo declarado** de avisos, erros (**enumerados por causa**), dicas, os **seis estados** por região e confirmações, com o texto já rascunhado na voz da marca. Fecha o denominador que faltava à Lente 5. |
| `brand-art-director` | **(v1.147.0+)** Brand Art Director — a direção de arte **institucional** (a marca fora do produto), o **sistema de composição** (uma peça por caso, com escala tipográfica por formato) e a **direção de imagem** (nove eixos em correspondência literal com o prompt-craft) em `core/brand/{direction,composition,image-direction}`. |
| `offer-designer` | **(v1.147.0+)** Offer Designer — a arquitetura da **oferta** em `core/offer-design/`: value stack com pilar de prova por componente, estrutura de preço **sem o número** (que é decisão do operador) e o **guardrail ético** que reprova escassez fabricada e ancoragem sobre preço inexistente. |
| `wireframe-extractor` | Wireframe Extractor — páginas/telas do produto, um arquivo por página, cego à estética em `core/wireframes/`. |
| `art-director` | Art Director — veste os wireframes com a personalidade da marca em camadas L0–L4 (tokens, motion, adaptação responsiva multi-tier) em `core/art-direction/`. |
| `brand-asset-producer` | Brand Asset Producer — gera ativos de imagem intencionais para o brand book e o site (prompt à mão + QA com vision). |

#### Modeling
| Agente | Descrição |
|--------|-----------|
| `decision-axes-gate` | Trava os eixos de decisão das lentes de cada onda (DAG). |
| `abstraction-foresight` | Decide as abstrações estratégicas antes do DAG. |
| `architecture-gate` | Architecture Decision Gate — congela a forma. |
| `stack-gate` | Stack Decision Gate — congela a stack tecnológica. |
| `phase-2-orchestrator` | Reprocessa as lentes pós-Stack Gate. |
| `lens-01-domain` | Lente 01 — domínio. |
| `lens-02-requirements` | Lente 02 — requisitos. |
| `lens-03-data` | Lente 03 — dados. |
| `lens-04-behavior` | Lente 04 — comportamento. |
| `lens-05-experience` | Lente 05 — experiência. |
| `lens-06-ui-macro` | Lente 06 — UI macro. |
| `lens-07-components` | Lente 07 — componentes. |
| `lens-08-tests` | Lente 08 — testes. |
| `lens-09-variability` | Lente 09 — variabilidade. |
| `lens-10-structural` | Lente 10 — estrutural. |
| `lens-11-events` | Lente 11 — eventos. |
| `lens-12-integrations` | Lente 12 — integrações. |
| `lens-13-orchestration` | Lente 13 — orquestração. |
| `lens-14-coupling` | Lente 14 — acoplamento. |
| `lens-15-opportunities` | Lente 15 — oportunidades. |
| `lens-16-risks` | Lente 16 — riscos. |
| `lens-17-observability` | Lente 17 — observabilidade. |
| `lens-18-evolution` | Lente 18 — evolução. |
| `lens-19-cost` | Lente 19 — custo. |
| `lens-20-governance` | Lente 20 — governança. |
| `lens-21-harness` | Lente 21 — harness AI/agentic. |
| `lens-22-systems` | Lente 22 — sistemas. |
| `lens-23-platform` | Lente 23 — plataforma. |
| `lens-24-positioning` | Lente 24 — posicionamento. |
| `lens-25-release` | Lente 25 — release. |
| `lens-26-analytics` | Lente 26 — analytics. |
| `lens-27-teams` | Lente 27 — times. |
| `lens-28-privacy` | Lente 28 — privacy. |
| `lens-29-content` | Lente 29 — conteúdo. |
| `lens-30-support` | Lente 30 — suporte. |
| `lens-31-surfaces` | Lente 31 — superfícies. |
| `lens-32-static-code-quality` | Lente 32 — static code quality. |

#### SDD
| Agente | Descrição |
|--------|-----------|
| `sdd-substrate` | Consolida o substrato base para a spec. |
| `sdd-slice` | Gera a spec de comportamento de uma fatia. |
| `sdd-planner` | Decompõe a fatia em sequência de tasks. |
| `sdd-stochastic` | Especifica componentes estocásticos (LLM, agentes). |

#### Implementing
| Agente | Descrição |
|--------|-----------|
| `impl-orchestrator` | Coordena o ciclo de implementação da task. |
| `impl-frontend` | Enriquece o contexto de frontend/cliente. |
| `impl-backend` | Enriquece o contexto de backend/serviço. |
| `impl-executor` | Executa a implementação test-first (TDD). |
| `impl-eval-executor` | Executa o ciclo Eval-Driven Development (EDD). |
| `impl-devops` | DevOps Engineer — materializa IaC/CI-CD/config/runbooks a partir de `core/devops/`; valida via ladder, nunca aplica em infra real. |
| `impl-reviewer` | Revisa a implementação contra a spec. |

#### Quality
| Agente | Descrição |
|--------|-----------|
| `qa-orchestrator` | Planeja o ciclo de QA a partir da spec. |
| `qa-executor` | Executa os testes e captura evidências. |
| `wave-reviewer` | Revisão semântica de uma onda de modelagem. |
| `spec-reviewer` | Revisão semântica de uma spec SDD. |
| `portal-reviewer` | Auditoria dos portais de lente. |

#### Evolving
| Agente | Descrição |
|--------|-----------|
| `evolving-router` | Decide onde a demanda entra (rota ou branch). |
| `evolving-feature` | Propaga uma nova feature pelas camadas afetadas. |
| `evolving-bugfix` | Corrige defeito e propaga ao Brain. |

#### Transversal
| Agente | Descrição |
|--------|-----------|
| `brain-map` | Regenera o mapa do Brain e o grafo materializado. |
| `claude-md-generator` | Gera os CLAUDE.md contextuais do app. |
| `git-ops` | Executa operações git com human-gate. |
| `gap-radar` | Detecta lacunas e drift entre Brain e código. |
| `self-improve` | Auto-melhoria do plugin com versionamento. |
| `project-init` | Inicializa a estrutura do projeto. |
| `migrate-project` | Aplica a cadeia de migrações entre versões. |
| `project-structure-curator` | Mantém vivo o CLAUDE.md raiz do projeto. |
| `empirical-bootstrap` | Estrutura provas empíricas em `core/`. |
| `strategic-mapper` | Materializa Strategic Mappings em `_strategic/`. |
| `strategic-definer` | Define o vocabulário controlado do mapping. |
| `dag-derive` | Deriva o DAG plano canônico a partir dos `axis-cross.md` do Portal. |

### Skills (slash commands)

#### Briefing
| Comando | O que faz |
|---------|-----------|
| `/ingest` | Ingere conteúdo no briefing estruturado (modo `--from-core` absorve a pasta `core/`). |
| `/foresight` | Sugestões cirúrgicas de expansão do briefing (adiciona o que não existe). |
| `/deepen` | Auditoria de profundidade do briefing — detalha o que já existe e captura decisões de produto implicitamente abertas antes da modelagem. |
| `/radar` | Cobertura do briefing vs. ondas de modelagem. |
| `/readiness` | Avalia prontidão para a próxima transição de fase. |
| `/council` | Projeta um conselho sob medida de personas-lente para responder a uma solicitação (copy, naming, pricing, fluxo, julgar uma ideia) — rodadas datadas em `core/council/{assunto-slug}-{run-id}/` (`heuristics/` estável + entregas em `delivery-{run-id}/`). |
| `/product-vision` | Escreve um documento de visão de produto ponta a ponta em `core/product-vision/` (etapa opcional antes do briefing). |
| `/architecture-vision` | Escreve a visão arquitetural que cobre a visão de produto em `core/architecture-vision/` — cruza 9 Harness Dimensions × 14 Integration Planes por bounded context, no nível de papel ubíquo, sem congelar stack (opcional, após `/product-vision`, antes de `/harness`). |
| `/solution-design` | Decupa a solução técnica de uma feature/algoritmo (S1 viabilidade → S2 arquitetura da solução → S3 algoritmo → S4 spec técnica) em `core/solution-design/{capability}/` — per-feature, cego a stack, não-vinculante (opcional, após `/architecture-vision`). |
| `/component-orchestration` | Mapeia a saga de negócio cross-componente de um processo ponta-a-ponta (O1 componentes → O2 orquestração → O3 dados por edge → O4 guards/retry/erro/HITL → O5 estado + compensações) em `core/component-orchestration/{process}/` — product-wide, per-processo, cego a stack, não-vinculante; consumido pela Lente 13 (opcional, após `/architecture-vision`). |
| `/product-tribunal` | Product Tribunal — conselho canônico fixo de 7 autoridades sênior de produto & negócio (a autarquia) que critica um substrato materializado (default `core/product-vision/`) em rodadas datadas em `core/product-tribunal/`; loop crítico opt-in antes de `/canonize` (v1.55.0+). |
| `/abstraction-foresight` | Decide quais abstrações estratégicas materializar antes do DAG da onda. |
| `/abstraction-protocol` | Consulta a taxonomia canônica de abstração. |

#### Modeling
| Comando | O que faz |
|---------|-----------|
| `/dag` | Decision Axes Gate da onda — trava os eixos de decisão das lentes. |
| `/model` | Avança a modelagem de uma lente ou onda inteira. |
| `/wave-review` | Revisão semântica de uma onda completa. |
| `/portal-review` | Auditoria read-only dos portais de lente. |
| `/derive-dag` | Deriva o DAG plano canônico a partir dos `axis-cross.md` do Portal. |
| `/gate-arch` | Architecture Decision Gate (entre Onda 1 e 2). |
| `/gate-stack` | Stack Decision Gate (entre Onda 7 e 8). |
| `/phase2` | Reprocessamento das lentes pós-Stack Gate. |

#### SDD
| Comando | O que faz |
|---------|-----------|
| `/spec` | Gera a spec de uma fatia. |
| `/spec-review` | Revisão semântica de uma spec SDD. |
| `/plan` | Gera o plano de implementação da fatia. |
| `/task` | Decompõe a fatia em tasks. |

#### Implementing
| Comando | O que faz |
|---------|-----------|
| `/implement` | Executa uma task no ciclo testes → código → verificação. Quando o Stack Gate adota Storybook, a story é co-produzida com cada componente e as páginas montam a partir do catálogo. |
| `/review` | Revisa a implementação contra a spec. |
| `/storybook` | Backfill e auditoria do catálogo de stories (a produção primária acontece no `/implement`). |
| `/qa` | Ciclo de QA estruturado (feature, regression, smoke, task). |
| `/readiness launch` | Gate consultivo de go-live, depois do `/qa` e antes de subir para produção — agrega DoD, segurança, DevOps, eval, QA, reviews e bug-log. |

#### Evolving
| Comando | O que faz |
|---------|-----------|
| `/feature` | Nova feature na pipeline (com evolution branch se exigir modelagem). |
| `/fix` | Fix com propagação ao Brain. |
| `/evolve-briefing` | Nova iteração de briefing num projeto em andamento. |

#### Empirical & Strategic
| Comando | O que faz |
|---------|-----------|
| `/empirical` | Bootstrap de prova empírica em `core/{tema}/` (detecta arquétipo). |
| `/canonize` | Canoniza artefato de `core/` no briefing. |
| `/strategic-map` | Cria um Strategic Mapping em `_strategic/{slug}/`. |
| `/strategic-def` | Cria/atualiza definições no mapping. |

#### Transversais — Harness, DevOps & Security
| Comando | O que faz |
|---------|-----------|
| `/harness` | Cognitive Harness Designer — materializa as 9 Harness Dimensions em `core/harness/`. |
| `/system-planes` | System Integration Planes Designer — 14 Integration Planes em `core/system-planes/`. |
| `/data-vision` | Data & Analytics Vision Designer — 11 Data Domains applicability-gated + pré-gate V1-V3 + `_boundary-map.md` em `core/data-vision/`; protocolo de produção próprio desde a v1.68.0 (`data-vision-production-protocol`); consumido pelas Lentes 3 (Data)/26 (Analytics) e impl agents (`data_vision_fidelity_gap`). |
| `/devops` | DevOps & Delivery Architect — 12 DevOps Delivery Domains + pré-gate D1-D5 de plataforma em `core/devops/`. |
| `/compliance` | Regulatory & Compliance Posture Designer — 12 Compliance Domains applicability-gated + pré-gate C1-C3 + `_regime-map.md` + `_obligation-register.md` em `core/compliance/`; descreve **a obrigação** (o QUE o regime exige), consumida pela Lente 20 (Governance) como primária e pelos impl agents (`compliance_fidelity_gap`). |
| `/security` | Security Posture Designer (360) — 12 Security Domains + threat model + pré-gate S1-S3 + stack bindings em `core/security/`; descreve **a mecânica de proteção** (o COMO); consumido pelos impl agents (`security_fidelity_gap`). |

#### Transversais — grupo de Design (Brand & Front-end)
| Comando | O que faz |
|---------|-----------|
| `/design` | Orquestrador do grupo de Design — percorre a sequência `/product-defense` → `/brand` → `/wireframes` → `/art-direction` com gates (`/design status` mostra o estado). |
| `/product-defense` | Product Defense — tese, mapa de objeções e léxico canônico multilíngue em `core/product-defense/`. |
| `/brand` | Brand Identity — mini-pipeline de marca em camadas B0–B6 (arquétipos-lente) em `core/brand/`. |
| `/wireframes` | Wireframe Extraction — páginas/telas do produto (esqueleto de conteúdo, cego à estética) em `core/wireframes/`. Declara **intenção estrutural** não-vinculante (modal, retrátil, tabs, lista…) + componentização (primitivo/composto), que as Lentes 6/7 triam. |
| `/art-direction` | Front-end Art Direction — veste os wireframes com a personalidade da marca em camadas L0–L4 (tokens, motion, mobile) em `core/art-direction/`. Páginas de marketing decidem o **expression level** (`restrained \| balanced \| authorial`) no gate L0, calibrando o orçamento de motion. |
| `/brand-assets` | Brand Asset Generation — gera ativos de imagem intencionais via OpenRouter (prompt à mão + QA com vision, incluindo passada de harmonia da coleção). Tratamento que o gerador não faz (recorte de fundo, still→vídeo) vira fila human-in-the-loop em `_asset-treatments.md`. |

#### Brain & grafo
| Comando | O que faz |
|---------|-----------|
| `/brain-map` | Regenera o mapa do Brain + o grafo materializado. |
| `/brain-query` | Consulta estruturada ao grafo (read-only). |
| `/brain-graph-export` | Exporta o grafo para Graphviz DOT ou Mermaid. |
| `/brain-trend` | Análise temporal de tendência do grafo. |
| `/sync` | Sincroniza Brain ↔ App e detecta drift. |

#### Git
| Comando | O que faz |
|---------|-----------|
| `/commit` | Commit com human-gate. |
| `/push` | Push com human-gate. |
| `/pr` | Cria Pull Request com human-gate. |
| `/repo-config` | Configura o remoto git do projeto. |

#### Projeto
| Comando | O que faz |
|---------|-----------|
| `/init` | Inicializa o projeto (estrutura, metadata, grafo). |
| `/status` | Status do projeto na pipeline. |
| `/track` | Exibe ou muda a track ativa (trunk ou branch). |
| `/track-cleanup` | Compacta entradas obsoletas de branches. |
| `/quality` | Static Code Quality Report (Lente 32). |
| `/quality-thresholds` | Configura os thresholds de escalada de findings. |
| `/claude-md` | Regenera o CLAUDE.md de uma subpasta do app. |
| `/migrate-project` | Aplica a cadeia de migrações entre versões. |
| `/deprecate` | Aposenta um artefato do Brain (lifecycle terminal). |
| `/lens-evidence-audit` | Audita a evidência canônica das lentes modeladas. |

#### Plugin
| Comando | O que faz |
|---------|-----------|
| `/self-improve` | Auto-melhoria do plugin com versionamento SemVer. |
| `/plugin-coherence-check` | Verifica a coerência documental e estrutural do plugin. |
| `/plugin-status` | Versão e estado do plugin. |

## Instalação

Cada provider tem seu **dotfolder projetado** — gerado a partir da fonte canônica, nunca editado à mão. O substrato gerado é idêntico nos quatro: um projeto iniciado em qualquer um continua nos outros.

> No **OpenCode** e no **Codex**, os comandos são prefixados (`/dimmy-dev-init`, `/dimmy-dev-model`, …). No **Claude Code** e no **Antigravity**, a invocação permanece sem prefixo (`/init`, `/model`, …) — ambos namespaceiam nativamente (Claude por `/plugin:cmd`, Antigravity por bundle próprio).

### Claude Code

```bash
git clone https://github.com/tarsaparajo/dimmy-dev
claude --plugin-dir dimmy-dev
```

### Codex

```bash
git clone https://github.com/tarsaparajo/dimmy-dev
cd dimmy-dev
node scripts/project-dimmy.mjs --apply   # gera .codex/ a partir do canônico
mkdir -p ~/.codex && cp -R .codex/. ~/.codex/
```

> O hook do Codex precisa ser confiado uma vez via `/hooks` dentro do Codex.

### OpenCode

```bash
git clone https://github.com/tarsaparajo/dimmy-dev
cd dimmy-dev
node scripts/project-dimmy.mjs --apply   # gera .opencode/ a partir do canônico
mkdir -p ~/.config/opencode && cp -R .opencode/. ~/.config/opencode/
```

### Antigravity

O Antigravity CLI (AGY CLI) instala plugins como bundles nativos sob `~/.gemini/antigravity-cli/plugins/`. Copie o **conteúdo** do `.antigravity/` gerado para um diretório de bundle por plugin:

```bash
git clone https://github.com/tarsaparajo/dimmy-dev
cd dimmy-dev
node scripts/project-dimmy.mjs --apply   # gera .antigravity/ a partir do canônico
mkdir -p ~/.gemini/antigravity-cli/plugins/dimmy-dev
cp -R .antigravity/. ~/.gemini/antigravity-cli/plugins/dimmy-dev/
```

> O `/.` final mescla o conteúdo da pasta no diretório do bundle. O Antigravity lê o `plugin.json` do bundle mais seus `skills/`, `agents/` e `hooks.json`. Toda a infra não-padrão vive sob `.antigravity/_dimmy-dev/`, então o plugin instala limpo ao lado de qualquer outro. O hook do Antigravity é *best-effort* (degradação graciosa); a superfície de capacidade (agentes/skills) tem paridade plena com os demais providers.

### Re-projetar os dotfolders

Os dotfolders `.codex/`, `.opencode/` e `.antigravity/` são gerados a partir da fonte canônica (`agents/`, `skills/`, `schemas/`, `_core/`, `manifests/`). Para regenerá-los após qualquer mudança:

```bash
node scripts/project-dimmy.mjs --apply
```

## Primeiros passos

```
/init                            # inicializa o projeto
/ingest [descrição do produto]   # ingere o briefing
/readiness                       # verifica prontidão para modelagem
/model onda 0                    # começa a modelar
```

## Estrutura do projeto gerado

```
{projeto}/
├── CLAUDE.md            # mapa raiz do projeto
├── {slug}-app/          # código fonte
├── {slug}-brain/        # fonte da verdade documental (Brain)
│   ├── briefing/        # briefing estruturado (+ branches/)
│   ├── modeling/        # modelagens das 32 lentes (wave-0 a wave-8 + phase-2)
│   ├── gates/           # ADRs dos decision gates
│   ├── reviews/         # relatórios de wave-review e spec-review
│   ├── sdd/             # specs, planos e tasks
│   ├── evolution/       # ADR revisions + bug log
│   └── _graph/          # grafo materializado (edges.yaml + index.yaml)
├── core/                # verdade empírica complementar (Empirical Canonical)
└── _strategic/          # Strategic Mappings (camada paralela, opt-in)
```

## Princípios arquiteturais

- **Aprovação humana como autoridade final** — o plugin propõe; o usuário decide.
- **Brain como fonte da verdade** — código é projeção da verdade modelada.
- **Schema-driven** — todo output segue um schema estruturado.
- **Spec-driven** — implementação obedece specs ancoradas em modelagens.
- **Test-first** — testes antes do código (TDD); EDD para componentes estocásticos.
- **Feedforward + Feedback** — cada fase alimenta a seguinte e pode devolver à anterior.
- **Não preencher lacunas na execução** — lacunas voltam à fase competente.
- **Isolamento por projeto** — a pasta corrente define o escopo; nunca cruza projetos.
- **Graph-first** — todo agente entra pelo grafo materializado antes de varrer o filesystem.
- **Active Track Gating** — uma única track ativa (trunk ou branch) resolve todo path no Brain.
- **Gates imutáveis** — ADRs congelam após a pipeline; branches estendem ou reabrem com human-gate.
- **Operações Git com human-gate** — commit, push, PR e merge exigem aprovação explícita.
- **Autoria humana exclusiva** — sem `Co-Authored-By` de IA nos commits.
- **Substrato em Markdown** — schemas estruturados entram como bloco de código dentro do `.md`.
- **Documentação obrigatória** — toda mudança atualiza CHANGELOG, README, GUIDE, CLAUDE.md e `_core/`.

## Documentação

- [`CHANGELOG.md`](CHANGELOG.md) — histórico de versões (SemVer).
- [`GUIDE.md`](GUIDE.md) — guia de uso, conceitos e fluxos.
- [`AGENTS.md`](AGENTS.md) — instruções operacionais e arquitetura do plugin (`CLAUDE.md` é symlink para ele).

## Licença

**Proprietary — Todos os direitos reservados.** Obra de autoria exclusiva de **Tarsa Parajo** (tarsaparajo@gmail.com).

Uso pessoal não-comercial permitido para aprendizado, experimentação e projetos próprios, sem redistribuição a terceiros e sem monetização. Reprodução, distribuição, comercialização e sublicenciamento exigem autorização prévia e por escrito do autor. Texto integral em [`LICENSE`](LICENSE).

Copyright © 2026 Tarsa Parajo.
