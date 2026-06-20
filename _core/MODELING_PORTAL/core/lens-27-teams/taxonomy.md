---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 27
lens_slug: "teams"
lens_name: "Modelagem de Times e Topologia Organizacional"
wave: 3
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 27: Modelagem de Times e Topologia Organizacional

**Tipo:** Documento canonico de lente — vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente.
**Consumidor primario:** agente `lens-27-teams` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-27-teams/axis-cross.md`.

---

## Filosofia

Esta lente modela **a arquitetura humana do sistema** — reconhecendo que **a estrutura de times e a maior variavel arquitetural nao-tecnica** e, pela **Lei de Conway**, uma das mais determinantes.

**Base teorica:** **Team Topologies (Skelton & Pais, 2019)** + **Lei de Conway (Mel Conway, 1968)** + **Cognitive Load Theory (Sweller, 1988)** + **Sociotechnical Systems Theory (Trist-Bamforth, Tavistock Institute)**.

**4 tipos canonicos de times (Team Topologies):**

1. **Stream-Aligned Teams.** Times responsaveis por um fluxo de valor end-to-end, com autonomia sobre um bounded context ou produto.
2. **Platform Teams.** Times que constroem plataforma interna consumida por stream-aligned teams, tratando-a como **produto com usuarios, SLA, roadmap e DX deliberada** (Platform-as-Product mindset).
3. **Enabling Teams.** Times especialistas **transitorios** que transferem capacidade para stream-aligned teams (ex.: time de SRE ajudando squad a adotar observabilidade) e se retiram quando capacidade esta internalizada.
4. **Complicated-Subsystem Teams.** Times dedicados a subsistemas que exigem **expertise profunda e rara** (motor de ML, engine de calculo fiscal, infraestrutura criptografica).

**3 Modalidades de Interacao Canonicas:**

1. **Collaboration.** Dois times trabalham juntos em problema ambiguo por **periodo definido**.
2. **X-as-a-Service.** Um time consome output de outro via contrato bem definido **sem ficar acoplado a implementacao**.
3. **Facilitating.** Um time ajuda outro a aprender, **sem produzir codigo em conjunto**.

Modalidade e **decisao consciente que evolui** conforme o problema amadurece.

**Cognitive Load por Time** (Sweller, 1988) — restricao de capacidade explicita:

- **Intrinsic.** Inerente ao dominio (complexidade essencial).
- **Extraneous.** Causado por contexto/tooling (deve ser **minimizado**).
- **Germane.** Aprendizado deliberado (investimento).

Um time **nao deve** ser responsavel por mais dominios, tecnologias e sistemas do que **seu tamanho e composicao suportam**. Senao: gargalo, erros, queima de pessoas.

**Ownership Maps Explicitos:**

- Qual time e dono de qual servico, repositorio, bounded context, on-call.
- **Politica contra zonas cinzentas e orfas.**
- API contracts entre times **como contratos sociais** (SLA, deprecation policy, canais de comunicacao, processo de breaking change) **tao importantes quanto contratos tecnicos**.

**Inner Source.** Praticas de open source dentro da empresa — PRs entre times, ownership compartilhado de ferramentas comuns.

**RFC Process.** Propostas arquiteturais discutidas **por escrito antes de implementacao**, com carimbo de ADR quando aprovadas (cross lens-18).

**Deliberate Reorg como Intervencao Arquitetural.** Mudancas na estrutura de times **alteram o que e facil e o que e dificil construir**:
- Fusoes consolidam.
- Divisoes especializam.
- Criacao de platform team extrai responsabilidade.

**Inverse Conway Maneuver.** Desenhar org para target architecture.

**Posicao na Pipeline:**
- **Onda:** 3 (Estrutura)
- **Predecessoras:** Lente 1 (Domain — bounded contexts), Lente 22 (Systems — decomposicao)
- **Sucessoras:** Lente 14 (Coupling — deploy independence), Lente 20 (Governance — RACI + ownership), Lente 18 (Evolution — ADRs + RFCs)
- **Fase 2 pos-Stack Gate:** Sim — IDP product + service catalog product sao stack-specific.

---

## Metodos e frameworks aplicaveis

### Team Topologies foundational

- **Team Topologies (Matthew Skelton & Manuel Pais, 2019).** Book canonical.
- **Team Topologies Academy.** Training organization.
- **Team Topologies Patterns.** Catalog of patterns.
- **Team API Canvas.** Template for team interface (purpose, consumers, services provided, dependencies, communication channels).

### Lei de Conway + Inverse Conway

- **Lei de Conway (Mel Conway, 1968 — "How Do Committees Invent?").** Foundational paper. "Organizations design systems that mirror their communication structure."
- **Inverse Conway Maneuver (James Lewis + Manuel Pais).** Design org for desired architecture.
- **Reverse Conway Architecture.** Architecture reflects existing org (often unintentional).
- **Sociotechnical Systems Theory (Trist-Bamforth, Tavistock Institute 1951).** Foundational.

### Cognitive Load Theory

- **Cognitive Load Theory (John Sweller, 1988).** Foundational paper.
- **3 types of cognitive load.** Intrinsic / Extraneous / Germane.
- **Working Memory limits (Miller's 7±2).** George Miller 1956.
- **Cognitive Load Sweet Spot.** Team can handle ~1 domain + 2-3 technologies effectively.
- **Cognitive Load Assessment Techniques.** Team self-assessment surveys + Mental Demand metrics.

### Team Sizing canonical

- **Two-Pizza Team Rule (Amazon).** Max team size that 2 pizzas can feed (5-8 people).
- **Dunbar Number (Robin Dunbar).** 150 stable social relationships cognitive limit.
- **Tribe size limit (Spotify).** ~150 (Dunbar-based).
- **Team size (Team Topologies).** 5-9 people typical.
- **Tuckman Stages (Bruce Tuckman, 1965).** Forming → Storming → Norming → Performing → Adjourning (team lifecycle).
- **Team Performance Curve (Katzenbach-Smith).** Working Group → Pseudo-team → Potential Team → Real Team → High-Performance Team.

### Spotify Model (heavily cited but use carefully)

- **Squad.** Equivalent to stream-aligned team.
- **Tribe.** Grouping of squads (~150 max).
- **Chapter.** Cross-squad discipline community (engineering managers).
- **Guild.** Cross-tribe interest community.
- **Spotify Engineering Model Failed (per Spotify own admission, 2016).** Use as inspiration, not blueprint.

### Platform Engineering + IDP

- **Platform Engineering (CNCF / Gartner / ThoughtWorks).** Emerging discipline.
- **Internal Developer Platform (IDP).** Self-service platform consumed by stream-aligned teams.
- **Platform-as-Product mindset (Evan Bottcher, Pini Reznik).** Treat platform as product with users/SLA/roadmap.
- **IDP products:**
  - **Backstage (Spotify, CNCF).** Open source IDP framework.
  - **Port.** SaaS IDP.
  - **Cortex.** SaaS IDP + Service Catalog.
  - **Humanitec.** Platform orchestrator.
  - **Mia-Platform.** Italian IDP.
  - **Roadie.** Managed Backstage.
  - **Quortex.** Backstage commercial.
  - **OpsLevel.** Service ownership + catalog.
- **DX (Developer Experience) Engineering.** Emerging discipline.
- **GitOps for Team Topology.** Backstage Catalog em git.

### DORA Metrics (cross lens-25)

- **DORA (DevOps Research and Assessment).** Acquired by Google.
- **DORA 4 Key Metrics.** Lead Time for Changes / Deployment Frequency / Mean Time to Restore (MTTR) / Change Failure Rate.
- **DORA Reports anual.** State of DevOps.
- **Accelerate (Forsgren-Humble-Kim, 2018).** Book canonical.
- **DORA Quick Check.** Self-assessment.
- **DORA per team measurement.** Team-level metrics.

### SPACE Framework (developer productivity)

- **SPACE (Nicole Forsgren, Margaret-Anne Storey, Chandra Maddila et al, 2021).** Microsoft Research paper.
- **5 dimensions:**
  - **Satisfaction & Well-being.**
  - **Performance.**
  - **Activity.**
  - **Communication & Collaboration.**
  - **Efficiency & Flow.**
- **Holistic alternative to single-metric productivity.**

### DevEx Framework

- **DevEx (Forsgren-Maddila-Smith-Storey, 2023).** ACM paper.
- **3 dimensions:**
  - **Feedback Loops.**
  - **Cognitive Load.**
  - **Flow State.**
- **Newer framework focused on Developer Experience.**

### Inner Source

- **InnerSource Commons.** Foundation + patterns.
- **InnerSource Patterns book (Capraro-Riehle-Sims).**
- **InnerSource Maturity Model.** Levels 1-5.
- **Microsoft Inner Source.** Enterprise model.
- **PayPal Open Innovation.** Original inner source case study.
- **Spotify Inner Source.** Variant.
- **Practices.** Cross-team PRs / Shared ownership of common tools / Documentation-first / Open communication channels.

### RFC Process

- **Python PEPs (Python Enhancement Proposals).** Foundational PEP-style.
- **IETF RFCs.** Original (Request for Comments).
- **Rust RFCs.** Modern RFC process.
- **Microsoft RFC template.** Enterprise template.
- **Square Engineering RFCs.** Public examples.
- **Hashicorp RFCs.** Public examples.
- **Linkedin RFC process.**
- **RFC template canonical:** Status / Motivation / Detailed Design / Drawbacks / Alternatives / Adoption Strategy / Unresolved Questions.

### ADRs (Architecture Decision Records) — cross lens-18

- **ADRs (Michael Nygard, 2011).** Foundational.
- **MADR (Markdown ADR template).** Modern variant.
- **Y-statement (Olaf Zimmermann).** Compact ADR.
- **ADR-Tools.** CLI tools.
- **Connection to RFCs.** RFC approved → ADR carimbado.

### Communities of Practice (CoP)

- **Etienne Wenger (1998).** Foundational.
- **CoP structure.** Domain / Community / Practice.
- **Guild model (Spotify-inspired).** Cross-team interest groups.
- **Internal Tech Talks / Brown Bag Sessions.**

### Tech Radar

- **Tech Radar (ThoughtWorks).** Public reference.
- **Quadrants.** Languages & Frameworks / Tools / Platforms / Techniques.
- **Rings.** Adopt / Trial / Assess / Hold.
- **Internal Tech Radar.** Company-specific.

### Self-organization patterns

- **Holacracy (Brian Robertson, HolacracyOne).** Self-management system.
- **Sociocracy 3.0.** Modern variant.
- **Teal Organizations (Frederic Laloux, "Reinventing Organizations").**
- **Liberating Structures.** Facilitation patterns (Henri Lipmanowicz, Keith McCandless).
- **Open Space Technology.** Harrison Owen.

### Cross-team coordination

- **OKRs (John Doerr — "Measure What Matters").** Foundational. Originally from Andy Grove (Intel) / John Doerr.
- **OKR cadence.** Annual + Quarterly.
- **Cross-team OKR alignment.** Top-down + bottom-up.
- **EOS (Entrepreneurial Operating System — Gino Wickman).** Alternative to OKRs.
- **V2MOM (Vision/Values/Methods/Obstacles/Measures — Salesforce/Marc Benioff).**

### Service Catalog + Ownership

- **Backstage Catalog (Spotify, CNCF).** Open source.
- **OpsLevel.** SaaS service catalog.
- **Cortex.** Service catalog + ownership.
- **OwnerOps.** Ownership tracking.
- **Service Catalog YAML schema.** Standard format.
- **Ownership-as-Code.** GitOps for ownership.
- **CODEOWNERS file (GitHub native).** Per-path ownership.

### Reorg patterns

- **Deliberate Reorg (Team Topologies).** Intervention.
- **Inverse Conway Maneuver.** Design org for target architecture.
- **Reverse Conway detection.** Audit existing reflection.
- **Reorg Strategy (Allen-Henn).** Patterns for org change.

### Team API Canvas (Team Topologies)

- **Sections:**
  - Team Name + Purpose
  - Team Type (Stream-aligned / Platform / Enabling / Complicated-subsystem)
  - Services Provided (with SLA)
  - Services Consumed
  - Interaction Modes per partner team
  - Communication Channels
  - Time / Cognitive Capacity

---

## Vocabulario canonico

### Team Topologies

- **Stream-Aligned Team / Platform Team / Enabling Team / Complicated-Subsystem Team.**
- **Collaboration / X-as-a-Service / Facilitating.**
- **Team API Canvas / Team API.**
- **Team Topologies Academy / Patterns.**

### Conway

- **Lei de Conway (1968).**
- **Inverse Conway Maneuver.**
- **Reverse Conway Architecture.**
- **Conway bidirecional.**

### Cognitive Load

- **Cognitive Load Theory (Sweller 1988).**
- **Intrinsic / Extraneous / Germane.**
- **Working Memory Limits (Miller 7±2).**
- **Team Sizing (3-9 / 2-Pizza / Dunbar 150).**

### Team Lifecycle

- **Tuckman Stages** (Forming / Storming / Norming / Performing / Adjourning).
- **Team Performance Curve** (Working Group / Pseudo-team / Potential / Real / High-Performance).

### Platform Engineering

- **Platform Engineering / IDP (Internal Developer Platform).**
- **Platform-as-Product mindset.**
- **DX (Developer Experience) Engineering.**
- **Backstage / Port / Cortex / Humanitec / Mia-Platform / Roadie / Quortex / OpsLevel.**
- **GitOps for Team Topology.**

### Metrics

- **DORA 4 Metrics** (Lead Time / Deploy Frequency / MTTR / Change Failure Rate).
- **SPACE Framework 5 dimensions.**
- **DevEx 3 dimensions** (Feedback Loops / Cognitive Load / Flow State).

### Inner Source

- **InnerSource Commons / Patterns.**
- **InnerSource Maturity Model.**
- **Cross-team PRs.**
- **Shared ownership of common tools.**

### RFC + ADR

- **RFC (Request for Comments).**
- **PEP-style / IETF / Rust RFCs / Microsoft RFC / Square RFCs.**
- **ADRs (Nygard 2011) / MADR / Y-statement.**
- **RFC → ADR carimbado.**

### CoP + Guilds

- **Communities of Practice (Wenger 1998).**
- **Domain / Community / Practice.**
- **Guild model (Spotify-inspired).**

### Tech Radar

- **Tech Radar (ThoughtWorks).**
- **Quadrants / Rings** (Adopt / Trial / Assess / Hold).

### Self-organization

- **Holacracy / Sociocracy 3.0 / Teal Organizations / Liberating Structures / Open Space.**

### Cross-team coordination

- **OKRs (Andy Grove / John Doerr).**
- **EOS (Gino Wickman).**
- **V2MOM (Salesforce / Benioff).**

### Service Catalog + Ownership

- **Backstage Catalog YAML / OpsLevel / Cortex / OwnerOps.**
- **Ownership-as-Code.**
- **CODEOWNERS file.**

### Spotify Model (use with care)

- **Squad / Tribe / Chapter / Guild.**
- **Spotify Engineering Model Failed (per Spotify 2016).** Use as inspiration only.

### Anti-padroes nomeados

- **Zonas Cinzentas (gray zones).** Ownership ambiguo.
- **Orfas (orphaned services).** Sem owner.
- **Reverse Conway nao-deliberada.** Architecture reflete org acidental.
- **Spotify Model copy-paste.** Sem adaptacao.
- **Platform team sem product mindset.** Apenas shared services.
- **Inner Source claimed sem cross-team PRs.** Cosmetic.
- **RFC sem aprovadores nomeados.** Bikeshedding eterno.
- **Cognitive load nao gerenciado.** Burnout silent.
- **Stream-aligned team com 3+ bounded contexts.** Overload.

---

## Praticas recomendadas

### Team Topologies

- **4 tipos de times explicit + revisao periodica.**
- **Team API Canvas per team mantido vivo.**
- **3 modalidades de interacao declaradas por par de times.**
- **Revisao de modalidade por evolucao do problema.**

### Conway

- **Inverse Conway Maneuver consciente em reorgs.**
- **Reverse Conway detection em audits arquiteturais.**
- **Bounded contexts alinhados com team boundaries (cross lens-01).**

### Cognitive Load

- **Cap formal por numero de dominios/tecnologias per team.**
- **Cognitive load monitorado em retros.**
- **Team Sizing 5-9 people canonical.**
- **Reduce extraneous load via DX investments.**

### Platform Engineering

- **Platform team com Platform-as-Product mindset.**
- **IDP (Backstage / Port / Cortex) em organizacao >100 devs.**
- **DX Engineering em organizacao >50 devs.**
- **GitOps for Team Topology (Backstage Catalog em git).**

### Inner Source

- **InnerSource Commons patterns adoption.**
- **Cross-team PRs encorajados + processo formal.**
- **Shared ownership of common tools.**
- **InnerSource Maturity Model assessment anual.**

### RFC Process

- **RFC formal com aprovadores nomeados.**
- **RFC template canonical (Status/Motivation/Design/Drawbacks/Alternatives/Adoption/Unresolved).**
- **RFC aprovado → ADR carimbado (cross lens-18).**
- **RFC public archive.**

### Service Catalog

- **Backstage Catalog OR alternativa em organizacao multi-team.**
- **Ownership-as-Code via CODEOWNERS + service catalog YAML.**
- **On-call rotation per component.**

### DORA + SPACE + DevEx

- **DORA Metrics tracked per team.**
- **SPACE Framework em developer productivity studies.**
- **DevEx Framework em DX investments.**

### CoP + Guilds

- **Communities of Practice em domains compartilhados.**
- **Guild model para cross-team interest groups.**
- **Internal Tech Talks regulares.**

### Tech Radar

- **Tech Radar interno mantido vivo.**
- **Quadrants + Rings revisited quarterly.**

### OKRs + Cross-team coordination

- **OKRs annual + quarterly alignment.**
- **Top-down vision + bottom-up team OKRs.**

### Reorgs

- **Deliberate Reorg como intervention arquitetural.**
- **Avoid reactive reorgs.**
- **Communicate "why" antes de "what".**

---

## Anti-padroes

### Team Topologies mismatch

- **Sem classificacao explicita de tipos.** Tudo vira "feature team" generico.
- **Platform team sem product mindset.** Apenas shared services.
- **Enabling team permanente.** Deveria ser transitorio.
- **Stream-aligned com 3+ bounded contexts.** Cognitive overload.

### Conway mismatch

- **Reverse Conway nao-detectada.** Architecture acidental reflete org.
- **Conway ignorada em reorgs.** Architecture sofre.
- **Inverse Conway sem buy-in.** Reorg imposto.

### Cognitive Load mismatch

- **Cognitive load nao gerenciado.** Burnout silent.
- **Team responsavel por demais.** Gargalo + erros.
- **Extraneous load nao minimizado.** DX pobre.

### Spotify Model mismatch

- **Copy-paste sem adaptacao.** Spotify own admitted failure.
- **Squads sem domain ownership real.** Apenas reorg cosmetico.
- **Tribes sem alignment claro.** Confusion.

### Ownership mismatch

- **Zonas cinzentas.** Ambiguous ownership.
- **Orfas.** Services sem owner.
- **Ownership informal.** No source of truth.
- **No CODEOWNERS file.** GitHub PR review sem clarity.

### Inner Source mismatch

- **Inner Source claimed sem cross-team PRs.** Cosmetic.
- **Sem InnerSource Maturity Model.** No assessment.
- **Shared ownership sem governance.** Drift.

### RFC mismatch

- **RFC sem aprovadores nomeados.** Bikeshedding eterno.
- **RFC sem template.** Inconsistent.
- **RFC nao linked a ADRs.** Decisions lost.
- **Sem RFC process em decisoes arquiteturais.** Tribal knowledge.

### Platform Engineering mismatch

- **Platform team sem SLA + roadmap + DX.** Apenas shared services.
- **IDP sem usuarios reais (vanity project).**
- **Backstage adopted sem governance.** Catalog drift.

### DORA mismatch

- **DORA Metrics nao tracked.** Engineering effectiveness invisible.
- **DORA per team sem context.** Wrong incentives.
- **Single metric obsession.** Use SPACE.

### Reorg mismatch

- **Reactive reorgs.** Constant churn.
- **Reorg sem communicating "why".** Resistance.
- **Reorg sem Inverse Conway awareness.** Architecture sofre.

---

## Gatilhos de deteccao

### Explicita

- **Team Topologies termos:** "Team Topologies", "Skelton", "Pais", "stream-aligned", "platform team", "enabling team", "complicated-subsystem", "Team API Canvas".
- **Interaction modes:** "collaboration", "X-as-a-Service", "facilitating".
- **Conway termos:** "Conway's Law", "Inverse Conway", "Inverse Conway Maneuver", "Reverse Conway".
- **Cognitive Load termos:** "cognitive load", "Sweller", "intrinsic load", "extraneous load", "germane load", "Two-Pizza", "Dunbar".
- **Spotify termos:** "Squad", "Tribe", "Chapter", "Guild", "Spotify Model".
- **Platform Engineering:** "Platform Engineering", "IDP", "Internal Developer Platform", "Backstage", "Port", "Cortex", "Humanitec", "Mia-Platform", "Roadie", "Quortex", "OpsLevel", "DX Engineering", "Platform-as-Product".
- **Metrics:** "DORA", "Lead Time", "Deploy Frequency", "MTTR", "Change Failure Rate", "Accelerate book", "SPACE Framework", "DevEx Framework".
- **Inner Source:** "Inner Source", "InnerSource Commons", "InnerSource Patterns", "Microsoft Inner Source", "cross-team PR".
- **RFC + ADR:** "RFC process", "PEP-style", "ADRs", "MADR", "Y-statement".
- **CoP + Guilds:** "Communities of Practice", "CoP", "Guild", "Wenger".
- **Tech Radar:** "Tech Radar", "ThoughtWorks", "Adopt/Trial/Assess/Hold".
- **Self-organization:** "Holacracy", "Sociocracy 3.0", "Teal Organizations", "Liberating Structures".
- **Cross-team coord:** "OKRs", "Andy Grove", "John Doerr", "EOS Wickman", "V2MOM".
- **Service Catalog:** "Backstage Catalog", "OpsLevel", "OwnerOps", "CODEOWNERS", "ownership-as-code".

### Implicita

- **Briefing menciona "estrutura de times":** Team Topologies + tipos explicit.
- **Briefing menciona "platform":** Platform team + Platform-as-Product mindset.
- **Briefing menciona "scale":** Cognitive load + team sizing.
- **Briefing menciona "developer experience":** DX Engineering + DevEx Framework + IDP.
- **Briefing menciona "ownership":** Service Catalog + ownership-as-code + CODEOWNERS.
- **Briefing menciona "decisoes arquiteturais":** RFC + ADR process.
- **Briefing menciona "reorganizacao":** Inverse Conway Maneuver + deliberate reorg.
- **Briefing menciona "multi-team":** Inner Source + CoP + Guilds.
- **Briefing menciona "engineering effectiveness":** DORA + SPACE.

---

## Heuristicas finais

### Team Topologies

- **4 tipos explicit per team.**
- **3 interaction modes declared.**
- **Team API Canvas per team.**

### Conway

- **Inverse Conway Maneuver consciente.**
- **Conway awareness em reorgs.**

### Cognitive Load

- **5-9 people canonical.**
- **1 domain + 2-3 tech per team max.**
- **Cap formal monitorado.**

### Platform Engineering

- **Platform-as-Product mindset.**
- **IDP em scale (>100 devs).**
- **DX Engineering em scale (>50 devs).**

### Inner Source

- **Cross-team PRs formal.**
- **InnerSource Maturity Model assessment.**

### RFC + ADR

- **RFC formal com aprovadores.**
- **RFC template canonical.**
- **RFC → ADR carimbado.**

### Service Catalog

- **Backstage OR alternativa em multi-team.**
- **Ownership-as-Code.**

### DORA + SPACE + DevEx

- **DORA per team.**
- **SPACE para holistic productivity.**
- **DevEx Framework para DX investments.**

### Reorgs

- **Deliberate como intervention.**
- **Avoid reactive.**

---

## Conexao com lentes irmas

### Upstream

- **Lente 1 — Domain.** Bounded contexts → team boundaries. **Termos:** Bounded Context, Conway's Law.
- **Lente 22 — Systems.** Decomposicao → team decomposition. **Termos:** Topology, Conway's Law, Inverse Conway Maneuver.

### Downstream

- **Lente 14 — Coupling.** Deploy independence como propriedade. **Termos:** Deploy independence, Service Mesh, BFF.
- **Lente 20 — Governance.** RACI + ownership formalizado. **Termos:** RACI, Ownership, Audit.
- **Lente 18 — Evolution.** ADRs + RFCs. **Termos:** ADR, RFC, Y-statement.
- **Lente 25 — Release Engineering.** DORA Metrics per team. **Termos:** DORA, Lead Time, Deploy Frequency.

### Irmas Onda 3

- **Lente 3 — Data** (`lens-03-data`)
- **Lente 14 — Coupling** (`lens-14-coupling`)
- **Lente 22 — Systems** (`lens-22-systems`)

### Vocabulario compartilhado

- **Conway's Law / Inverse Conway Maneuver** — lens-22 (architecture impact), lens-27 (canonical). Convencao: canonical aqui.
- **Bounded Context** — lens-01 (canonical), lens-27 (team boundary alignment). Convencao: canonizado em lens-01.
- **Team Topologies (Stream-aligned/Platform/Enabling/Complicated)** — lens-27 (canonical), lens-22 (architecture impact). Convencao: canonical aqui.
- **Cognitive Load** — lens-27 (canonical), lens-22 (system-level). Convencao: canonical aqui.
- **DORA Metrics** — lens-27 (per team), lens-25 (release engineering). Convencao: canonical em lens-25; per team aqui.
- **SPACE Framework / DevEx Framework** — lens-27 (canonical). Convencao: canonical aqui.
- **ADR / RFC** — lens-27 (process), lens-18 (artifacts). Convencao: process aqui; artifacts em lens-18.
- **Service Catalog / Backstage / IDP** — lens-27 (organizational), lens-23 (platform impl), lens-25 (release tooling). Convencao: organizational aqui.
- **Inner Source** — lens-27 (canonical). Convencao: canonical aqui.
- **OKRs** — lens-27 (organizational), lens-02 (requirements alignment), lens-24 (positioning North Star). Convencao: organizational aqui.

### Anti-padroes de fronteira

- **Modelar architecture topology aqui.** Pertence a lens-22.
- **Modelar coupling impl aqui.** Pertence a lens-14.
- **Modelar release engineering aqui.** Pertence a lens-25.
- **Modelar compliance/audit aqui.** Pertence a lens-20.

---

## Limites

- **Architecture topology** — lens-22.
- **Coupling impl** — lens-14.
- **Release engineering + CI/CD** — lens-25.
- **Compliance + audit + RACI formal** — lens-20.
- **ADR storage** — lens-18.
- **Stack IDP product** — Stack Gate.
- **Stack service catalog product** — Stack Gate.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-27-teams/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 27)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-27/`
- **Agente da lente:** `agents/modeling/wave-3/lens-27-teams.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa partindo do framework canonical (taxonomy 30kB+). ~100 termos + 60 metodos/frameworks (Team Topologies Skelton-Pais 2019 + Academy + Patterns + Team API Canvas, Lei de Conway 1968 paper + Inverse Conway Lewis-Pais + Reverse Conway + Sociotechnical Systems Trist-Bamforth Tavistock 1951, Cognitive Load Theory Sweller 1988 + 3 tipos Intrinsic/Extraneous/Germane + Working Memory Miller 7±2 + Cognitive Load Sweet Spot, Team Sizing Two-Pizza Amazon + Dunbar 150 + Tribe limit Spotify + 5-9 people canonical + Tuckman 1965 + Team Performance Curve Katzenbach-Smith, Spotify Model Squad/Tribe/Chapter/Guild + Spotify Failed 2016 admission, Platform Engineering CNCF/Gartner/ThoughtWorks + IDP + Platform-as-Product Bottcher-Reznik + Backstage CNCF + Port + Cortex + Humanitec + Mia-Platform + Roadie + Quortex + OpsLevel + DX Engineering + GitOps Team Topology, DORA 4 Metrics Forsgren-Humble-Kim Accelerate 2018 + Lead Time + Deploy Frequency + MTTR + Change Failure Rate + DORA Quick Check + per team measurement, SPACE Framework Forsgren-Storey-Maddila 2021 5 dimensions, DevEx Framework Forsgren-Maddila-Smith-Storey 2023 3 dimensions, InnerSource Commons + Patterns Capraro-Riehle-Sims + Maturity Model levels 1-5 + Microsoft Inner Source + PayPal Open Innovation + Spotify, Python PEPs + IETF RFCs + Rust RFCs + Microsoft RFC template + Square Engineering RFCs + Hashicorp + Linkedin + canonical template, ADRs Nygard 2011 + MADR + Y-statement Zimmermann + ADR-Tools, Communities of Practice Wenger 1998 + Domain/Community/Practice + Guild model Spotify-inspired, Tech Radar ThoughtWorks + Quadrants + Rings Adopt/Trial/Assess/Hold, Holacracy Robertson + Sociocracy 3.0 + Teal Laloux + Liberating Structures Lipmanowicz-McCandless + Open Space Owen, OKRs Andy Grove Intel + John Doerr Measure What Matters + EOS Wickman + V2MOM Salesforce Benioff, Backstage Catalog YAML + OpsLevel + Cortex + OwnerOps + CODEOWNERS GitHub + Service Catalog YAML schema + Ownership-as-Code GitOps, Deliberate Reorg + Inverse Conway Maneuver + Reverse Conway detection + Reorg Strategy Allen-Henn, Team API Canvas template). 16 praticas + 16 anti-padroes + 8 categorias heuristicas + 4 lentes downstream + 10 termos compartilhados + 4 anti-padroes de fronteira + 7 limites. |
