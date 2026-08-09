---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 27
lens_slug: "teams"
lens_name: "Modelagem de Times e Topologia Organizacional"
wave: 3
portal_version: "1.2.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 27: Modelagem de Times e Topologia Organizacional

**Companheiro:** `_core/MODELING_PORTAL/core/lens-27-teams/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 27). Arquetipos representam combinacoes coerentes. Decisoes sobre **Team Topologies adoption + Interaction Modes + Cognitive Load mgmt + Ownership maps + Inner Source + RFC process + Platform Engineering + Reorg posture** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Adocao de Team Topologies** | informal / vocabulario adotado / + classificacao explicita / + revisao periodica |
| **Modalidades de interacao** | informal / declaradas por par de times / + revisao por evolucao / + revisao por evolucao do problema |
| **Cognitive load** | nao gerenciado / monitorado em retros / + cap formal / + cap formal por dominios/tecnologias |
| **Ownership maps** | informal / wiki / arquivo versionado / + on-call rotation / + on-call rotation por componente |
| **Inner source** | nao / encorajado / + processo formal PR cross-team / + ownership compartilhado de ferramentas / + ownership compartilhado |
| **RFC process** | nao / informal / formal com aprovadores / + linkado a ADRs |
| **Postura sobre reorgs** | reativa / proativa / como intervencao deliberada |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **4 team types explicit (v1.13.0+)** | nao classificado / 1-2 tipos / 4 tipos canonical (Stream/Platform/Enabling/Complicated) / 4 tipos canonical (Stream-aligned / Platform / Enabling / Complicated-Subsystem) per Skelton-Pais 2019 |
| **Platform team maturity (v1.13.0+)** | nao / shared services / internal product com SLA + roadmap + DX |
| **IDP product (v1.13.0+)** | nenhum / Backstage / Port / Cortex / Humanitec / Mia-Platform / Roadie / Quortex / OpsLevel |
| **Team Sizing canonical (v1.13.0+)** | informal / 3-9 people / 2-Pizza Amazon (5-8) / Dunbar 150 hybrid / Dunbar 150 (Tribe limit) / hybrid |
| **Service Catalog (v1.13.0+)** | nenhum / Backstage Catalog YAML / OpsLevel / Cortex / OwnerOps / custom |
| **API contracts entre times (v1.13.0+)** | informal / Pact CDC / + OpenAPI as social contract / Pact CDC between teams |
| **Inner Source product framework (v1.13.0+)** | nenhum / Microsoft Inner Source / InnerSource Commons / Spotify / PayPal |
| **RFC template (v1.13.0+)** | nenhum / Python PEP-style / Rust RFC-style / Microsoft / Square / Hashicorp / custom / Microsoft RFC template / Square Engineering RFCs |
| **Spotify model adoption (v1.13.0+)** | nao / partial Squads / + Tribes/Chapters/Guilds / Spotify Failed 2016 awareness |
| **Communities of Practice (CoP) (v1.13.0+)** | nenhum / opt-in / sistemic + Guilds |
| **Tech Radar (v1.13.0+)** | nao / one-shot / vivo per quarter |
| **Platform Engineering as discipline (v1.13.0+)** | nao / emerging / sistemic team / sistemic team dedicated |
| **Platform-as-Product mindset (v1.13.0+)** | nao / partial / sistemic |
| **DX Engineering discipline (v1.13.0+)** | nao / emerging / dedicated DX team |
| **DORA Metrics adoption per team (v1.13.0+)** | nao / opt-in / + analytics platform |
| **SPACE Framework adoption (v1.13.0+)** | nao / opt-in / sistemic / sistemic (Forsgren-Storey-Maddila 2021 5 dimensions: Satisfaction / Performance / Activity / Communication / Efficiency) |
| **DevEx Framework adoption (v1.13.0+)** | nao / opt-in / sistemic / sistemic (Forsgren-Maddila-Smith-Storey 2023 3 dimensions: Feedback Loops / Cognitive Load / Flow State) |
| **OKRs cross-team (v1.13.0+)** | nenhum / annual / quarterly + alignment |
| **Cross-team coord framework (v1.13.0+)** | informal / OKRs / EOS Wickman / V2MOM Salesforce / OKRs (Andy Grove Intel / John Doerr "Measure What Matters") / EOS (Gino Wickman) / Benioff) |
| **Reverse Conway detection (v1.13.0+)** | nao / opt-in / continuous monitoring |
| **Team lifecycle (Tuckman) awareness (v1.13.0+)** | nao / opt-in / sistemic team coaching |
| **Sociotechnical Systems Theory (v1.13.0+)** | nao / opt-in / sistemic |
| **Self-organization framework (v1.13.0+)** | nao / Holacracy / Sociocracy 3.0 / Teal Organizations / Liberating Structures / Open Space Technology (Harrison Owen) |
| **Liberating Structures usage (v1.13.0+)** | nao / opt-in / sistemic facilitation |
| **Ownership policy contra zonas cinzentas/orfas (v1.13.0+)** | nao / informal / formal + audit / formal + audit + automated checks |
| **On-call rotation per component (v1.13.0+)** | nao / per service / per BC |
| **Team API Canvas adoption (v1.13.0+)** | nao / opt-in / sistemic per team / sistemic per team (purpose / type / services provided / consumed / interaction modes / channels / cognitive capacity) |
| **Enabling team posture (v1.13.0+)** | nao / permanente (anti) / transitorio canonical |
| **Inner Source framework (v1.13.0+)** | nenhum / Microsoft Inner Source / InnerSource Commons + Patterns book (Capraro-Riehle-Sims) / Spotify Inner Source / PayPal Open Innovation |
| **InnerSource Maturity Model (v1.13.0+)** | nao assessment / opt-in / sistemic levels 1-5 anual |
| **RFC canonical sections (v1.13.0+)** | ad-hoc / standard (Status / Motivation / Detailed Design / Drawbacks / Alternatives / Adoption Strategy / Unresolved Questions) |
| **Communities of Practice (CoP) — Wenger 1998 (v1.13.0+)** | nenhum / opt-in / sistemic + Guilds |
| **Tech Radar adoption (v1.13.0+)** | nao / one-shot / vivo per quarter (ThoughtWorks Adopt/Trial/Assess/Hold) |
| **DORA 4 metrics tracked (v1.13.0+)** | nenhum / Lead Time / + Deploy Frequency / + MTTR / + Change Failure Rate (all 4) |
| **OKR cadence (v1.13.0+)** | nenhum / annual / quarterly + annual alignment (top-down + bottom-up) |
| **Inverse Conway Maneuver awareness (v1.13.0+)** | nao / opt-in / sistemic em reorgs |
| **Team Performance Curve (Katzenbach-Smith) awareness (v1.13.0+)** | nao / opt-in / sistemic |
| **CODEOWNERS file GitHub (v1.13.0+)** | nao / parcial / sistemic per-path |
| **Cognitive Load Theory (Sweller 1988) explicit (v1.13.0+)** | nao / opt-in / sistemic (Intrinsic / Extraneous / Germane tracking) |
| **GitOps for Team Topology (v1.13.0+)** | nao / opt-in / sistemic (Backstage Catalog em git + ownership-as-code) |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Upstream / Downstream

### Upstream

| Fonte | O que esta lente precisa dela | Se faltar |
|-------|-------------------------------|-----------|
| `lens-01-domain` (Onda 2) | os bounded contexts — Conway opera sobre eles, e sao a unidade de ownership | **adiar**: sem fronteira de dominio nao ha o que atribuir a um dono |
| `lens-14-coupling` (Onda 3, irma) | o mapa de acoplamento (Conway vale nos dois sentidos) | modelar em conjunto — ver as conexoes F3 |
| `lens-22-systems` (Onda 3, irma) | a topologia que o organograma vai espelhar | modelar em conjunto |
| `gate:architecture` | a organizacao de codigo congelada (dimensao canonica do gate) | bloqueado por gate |

### Downstream

| Consumidor | O que consome | Efeito de mudanca aqui |
|------------|---------------|------------------------|
| `lens-23-platform` (Onda 7) | a existencia (ou nao) de platform team — decide se ha IDP a construir | revisar postura de plataforma |
| `lens-25-release` (Onda 7) | quem tem autonomia de deploy | revisar estrategia de release |
| `lens-30-support` (Onda 8) | on-call e ownership operacional | re-modelar a operacao humana |
| `lens-19-cost` (Onda 7) | o custo de coordenacao e a alocacao por time | revisar unit economics |

---

## Arquetipos canonicos

### Arquetipo S — Operador Solo / Dupla pre-time (Cardinalidade 1-2)

**Escala assumida:** `solo | duo`

**Combinacao:**
- Adocao de Team Topologies: **nao aplicavel** (nao ha times a tipificar; o vocabulario entra so quando existe mais de um time)
- Modalidades de interacao: **nao aplicavel** (interacao entre times pressupoe dois times)
- Cognitive load: **gerenciado por cadencia**, nunca por cap de dominio — a carga nao se distribui, entao se controla no tempo (o que se faz nesta semana), nao no organograma
- Ownership maps: arquivo versionado com **dono unico declarado**; o mapa continua existindo porque seu leitor real e o operador de daqui a seis meses
- Inner source: **nao aplicavel**
- RFC process: **nao**; a decisao vira **ADR** direto — o RFC existe para construir consenso entre pessoas, e nao ha consenso a construir
- Postura sobre reorgs: **nao aplicavel**
- 4 team types: **nao classificado**
- Platform team: nao
- Team Sizing: **1-2**
- Service Catalog: **inventario minimo versionado** (uma tabela) — vira catalogo quando entrar a terceira pessoa
- DORA Metrics: **lead time e change failure rate apenas**, medidos pela ferramenta, nunca reportados a ninguem
- OKRs: informal

**Quando aplica:**
- Operador solo, dupla fundadora, side project que pode virar produto
- Consultor unico entregando para um cliente
- **A fase em que a maioria dos produtos comeca** — e o porte em que o arquetipo A ja e grande demais

**As tres substituicoes canonicas.** Este arquetipo nao e "o A com menos gente": tres praticas que o restante da lente pressupoe **nao tem substrato aqui**, e cada uma tem um substituto proprio:

| Pratica que pressupoe time | Por que nao cabe | O que ocupa o lugar |
|---|---|---|
| Revisao por par (PR review) | nao existe o par | **a maquina como segunda linha de defesa** — lint, type-check, teste e gate de CI deixam de ser higiene e passam a ser o unico revisor que existe |
| Segregacao de deveres | nao existe entre quem separar | **trilha auditavel** — o mesmo ator faz e aprova, entao o controle migra do *quem* para o *registro*: o que foi feito, quando, e sob qual decisao |
| Cadencia de cerimonia (retro, planning) | nao ha com quem cadenciar | **cadencia com o registro** — revisao periodica do proprio ownership map e do backlog de decisoes adiadas, no lugar da reuniao |

**Tradeoffs:**
- Velocidade maxima; zero custo de coordenacao.
- **O unico ponto de falha e uma pessoa** — e o risco nao e de sobrecarga, e de **bus factor 1**. A trilha auditavel e o que torna o trabalho recuperavel por outro.
- Toda pratica adiada aqui volta como divida no primeiro dia em que entra a terceira pessoa. Adiar e legitimo; **nao registrar o que foi adiado, nao**.

**Quando desviar (o gatilho de saida):** a terceira pessoa. E ela que cria a **primeira fronteira de ownership real** e faz o arquetipo A passar a caber.

---

### Arquetipo A — Startup Informal (Pre-Scaling)

**Escala assumida:** `small-team` (o proprio texto diz `<20 devs`, `3-9 people`)

**Combinacao:**
- Adocao de Team Topologies: informal
- Interaction modes: informal
- Cognitive load: nao gerenciado
- Ownership maps: informal (everyone knows everything)
- Inner source: nao
- RFC process: nao
- Reorgs: reativa
- 4 team types: nao classificado
- Platform team: nao (everyone on product)
- Team Sizing: 3-9 people
- Service Catalog: nenhum
- DORA Metrics: nao
- OKRs: informal

**Quando aplica:**
- Startup early stage (<20 devs)
- Single product team
- Pre-product-market-fit
- Founders + early engineers

**Tradeoffs:**
- Speed maxima.
- Refactor inevitavel ao crescer.
- Burnout risk se nao escalar processo.

---

### Arquetipo B — Mainstream Team Topologies (Scale-Up)

**Escala assumida:** `scale-up` (20-100 devs)

**Combinacao:**
- Adocao de Team Topologies: vocabulario adotado + classificacao explicita
- Interaction modes: declaradas por par de times
- Cognitive load: monitorado em retros + cap formal
- Ownership maps: arquivo versionado + on-call rotation
- Inner source: encorajado + processo formal PR cross-team
- RFC process: formal com aprovadores nomeados
- Reorgs: proativa (alinhamento periodico com dominio)
- 4 team types: 4 tipos canonical (Stream/Platform/Enabling/Complicated)
- Platform team: shared services + roadmap basico
- IDP product: Backstage OR Cortex
- Team Sizing: 5-9 people (Team Topologies canonical)
- Service Catalog: Backstage Catalog YAML
- API contracts entre times: OpenAPI as social contract
- Inner Source framework: InnerSource Commons
- RFC template: PEP-style OR Rust RFC-style
- Spotify model: partial Squads
- CoP: opt-in
- Tech Radar: vivo per quarter
- Platform Engineering: emerging
- Platform-as-Product mindset: partial
- DORA Metrics: opt-in per team
- OKRs: annual + quarterly
- Ownership policy: formal + audit
- Team API Canvas: opt-in
- Enabling team: transitorio canonical

**Quando aplica:**
- Scale-up (20-100 devs)
- Multi-team multi-domain
- B2B SaaS scaling
- Multi-bounded-context

**Tradeoffs:**
- Investment proporcional.
- Team Topologies + Backstage stack canonico.
- Operational complexity moderada.

---

### Arquetipo C — Enterprise Platform Engineering

**Escala assumida:** `enterprise` (100+ devs)

**Combinacao:**
- Adocao de Team Topologies: + revisao periodica
- Interaction modes: + revisao por evolucao do problema
- Cognitive load: + cap formal por numero de dominios/tecnologias
- Ownership maps: + on-call rotation per component + audit
- Inner source: + ownership compartilhado de ferramentas + InnerSource Maturity Model
- RFC process: + linkado a ADRs (cross lens-18)
- Reorgs: deliberate Inverse Conway Maneuver
- 4 team types: 4 tipos canonical sistemic
- Platform team: internal product com SLA + roadmap + DX deliberate
- IDP product: Backstage com plugins customizados OR Port enterprise
- Team Sizing: 5-9 people enforced
- Service Catalog: Backstage Catalog + OpsLevel hybrid
- API contracts entre times: Pact CDC + OpenAPI sistemic
- Inner Source framework: Microsoft Inner Source enterprise
- RFC template: Rust RFC-style adapted
- Spotify model: partial (apenas vocabulario)
- CoP: sistemic + Guilds
- Tech Radar: internal mantido vivo
- Platform Engineering: sistemic team dedicated
- Platform-as-Product mindset: sistemic
- DX Engineering: dedicated DX team
- DORA Metrics: + analytics platform (Sleuth, LinearB, Faros AI)
- SPACE Framework: sistemic
- DevEx Framework: sistemic
- OKRs: quarterly + alignment top-down + bottom-up
- Cross-team coord: OKRs canonical
- Reverse Conway detection: continuous monitoring
- Sociotechnical Systems Theory: sistemic awareness
- Liberating Structures: sistemic facilitation
- Ownership policy: formal + audit + automated checks
- On-call rotation: per BC
- Team API Canvas: sistemic per team
- Enabling team: transitorio canonical + multiple per quarter

**Quando aplica:**
- Enterprise (100+ devs)
- Multi-team multi-domain
- Multi-product
- Compliance heavy

**Tradeoffs:**
- Capability maxima.
- Operational complexity alta.
- Onboarding longo.

---

### Arquetipo D — Spotify-Inspired Squad Model (Pragmatic)

**Escala assumida:** `scale-up` (50-200 devs)

**Combinacao:**
- Adocao de Team Topologies: vocabulario adotado
- Spotify model: + Tribes/Chapters/Guilds
- Squad = Stream-aligned team mapping
- Tribe = grouping com clear alignment
- Chapter = engineering managers cross-squad
- Guild = cross-tribe interest community
- Cognitive load: monitorado em retros
- Ownership maps: per Squad
- Inner source: encorajado
- RFC process: informal OR formal
- Platform team: basic (shared services)
- Team Sizing: ~7 (Spotify canonical)
- CoP: sistemic via Chapters + Guilds
- Spotify Failed 2016 awareness explicit

**Quando aplica:**
- Mid-scale (50-200 devs)
- Multi-product
- Time familiar com Spotify model

**Tradeoffs:**
- Squad model = autonomia.
- Spotify Failed warning explicit.
- Adaptar ao contexto, nao copy-paste.

---

### Arquetipo E — Two-Pizza Autonomous Teams (Amazon-Style)

**Escala assumida:** `scale-up`

**Combinacao:**
- Adocao de Team Topologies: classificacao explicita
- Team Sizing: 2-Pizza Amazon (5-8 people)
- 4 team types: stream-aligned predominante
- Cognitive load: cap formal
- Ownership maps: + on-call (DevOps you build it, you run it)
- "You build it, you run it" (Werner Vogels Amazon).
- API contracts entre times: sistemic mandatory (Bezos API mandate 2002)
- Inner source: encorajado
- RFC process: formal (Amazon 6-pager culture)
- Platform team: AWS-style platform mindset
- IDP: custom internal OR Backstage
- Reorgs: deliberate
- 2-Pizza Team Rule canonical
- Service Catalog: per service ownership

**Quando aplica:**
- Cloud-native organizations
- Microservices-heavy
- DevOps mature culture

**Tradeoffs:**
- Autonomia maxima.
- Ownership clear.
- Operational burden distribuido (you run it).

---

### Arquetipo F — Distributed Open Source-like (Inner Source Heavy)

**Escala assumida:** `scale-up`

**Combinacao:**
- Inner source: + ownership compartilhado de ferramentas + InnerSource Maturity Model levels 4-5
- Inner Source framework: InnerSource Commons + Patterns book
- Cross-team PRs: sistemic + processo formal
- RFC process: formal public-archive
- ADRs sistemic
- CODEOWNERS file canonical
- Communities of Practice: sistemic
- Guild model: cross-team
- Documentation-first culture
- Asynchronous communication preferred
- Open communication channels

**Quando aplica:**
- Distributed teams (multi-timezone)
- Async-first companies (GitLab, Automattic)
- Open culture organizations
- Multi-product com many shared tools

**Tradeoffs:**
- Async-first scales globally.
- Documentation overhead.
- Slower decisions (offset by async).

---

### Arquetipo G — AI-Native Specialist Teams (Complicated-Subsystem)

**Escala assumida:** `small-team | scale-up`

**Combinacao:**
- 4 team types: + Complicated-Subsystem teams (ML/AI/Data Science)
- Platform team: ML Platform team
- IDP: ML Platform (MLflow, Kubeflow, Vertex AI Pipelines)
- Cognitive load: ML team isolada com expertise rara
- Inner source: parcial (ML team menos cross-team)
- Enabling team: ML SRE para ajudar product teams adotar ML
- RFC process: formal para architectural decisions
- Service Catalog: + ML model catalog
- Eval suites como social contract (cross lens-21)
- DORA Metrics adapted para ML (model deploy frequency, model rollback rate)

**Quando aplica:**
- AI-Native products
- ML/AI heavy product
- Data Science specialist needs

**Tradeoffs:**
- Specialist expertise concentrada.
- Cross-team coordination complex.
- ML SRE enabling team transitorio importante.

---

## Anti-padroes cruzados

### Team Topologies mismatch

- **Sem classificacao explicita.** Tudo vira "feature team" generico.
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
- **Squads sem domain ownership real.** Reorg cosmetico.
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

### Spotify Failed mismatch

- **Spotify Model adopted sem 2016 admission awareness.** Mesmo Spotify nao usa mais.

### AI specialist mismatch

- **Complicated-Subsystem team sem clear handover plan.** Knowledge silos.
- **Enabling team de ML virou permanente.** Nao transitorio.

---

## Heuristicas de calibracao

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

---

## Regras de combinacao invalida (R1-R18)

> **`guard_scale` e o veredito (v1.82.0+).** Esta e a lente em que o problema morde mais forte: **quinze das dezoito regras tem cardinalidade, organograma ou papel dedicado no antecedente**. Aplicadas a um operador solo, as quinze devolvem "sem violacao" **sem ter medido nada** — e o relatorio fica indistinguivel de uma organizacao saudavel. Regra `proportional` avaliada abaixo do seu piso devolve **`not_evaluable(causa: cardinalidade)`**, nunca `no_violation`. Vereditos: `violation | no_violation | not_evaluable(causa: cardinalidade | fase | instrumento)`.

### R1 — Stream-aligned com 3+ bounded contexts
- **Padrao:** `team_type == "stream_aligned" AND bounded_contexts_count >= 3`
- **`guard_scale`:** `proportional (piso: small-team — `stream_aligned` pressupoe um time tipificado)`
- **Acao:** PAUSAR. Cognitive overload. Split team.

### R2 — Platform team sem Platform-as-Product mindset
- **Padrao:** `platform_team == true AND platform_as_product_mindset == false`
- **`guard_scale`:** `proportional (piso: scale-up — pressupoe platform team)`
- **Acao:** AVISAR. Apenas shared services.

### R3 — Enabling team permanente
- **Padrao:** `team_type == "enabling" AND lifecycle == "permanente"`
- **`guard_scale`:** `proportional (piso: scale-up — pressupoe enabling team)`
- **Acao:** AVISAR. Deveria ser transitorio.

### R4 — Team >9 people
- **Padrao:** `team_size > 9`
- **`guard_scale`:** `proportional (piso: small-team — `team_size > 9` E a cardinalidade; abaixo do piso o antecedente e falso por construcao)`
- **Acao:** AVISAR. Cognitive overload. Split team.

### R5 — Zonas cinzentas / orfas detectadas
- **Padrao:** `services_orphan > 0 OR services_gray_zone > 0`
- **`guard_scale`:** `absolute`
- **Acao:** PAUSAR. Compliance + on-call gap.

### R6 — Reverse Conway nao-detectada
- **Padrao:** `team_count >= 5 AND reverse_conway_audit == "nao"`
- **`guard_scale`:** `proportional (piso: scale-up — `team_count >= 5`)`
- **Acao:** AVISAR. Architecture acidental.

### R7 — Inverse Conway sem buy-in
- **Padrao:** `inverse_conway_maneuver == true AND team_buy_in == "nao"`
- **`guard_scale`:** `proportional (piso: small-team — reorg pressupoe organograma a inverter)`
- **Acao:** PAUSAR. Reorg imposto = resistance.

### R8 — Spotify Model copy-paste sem 2016 awareness
- **Padrao:** `spotify_model_adopted == true AND failed_2016_awareness == false`
- **`guard_scale`:** `proportional (piso: scale-up — o Spotify Model pressupoe squads)`
- **Acao:** AVISAR. Same trap.

### R9 — Cognitive load nao gerenciado
- **Padrao:** `team_count >= 3 AND cognitive_load_management == "nao"`
- **`guard_scale`:** `proportional (piso: small-team — `team_count >= 3`)`
- **Acao:** AVISAR. Burnout silent.

### R10 — RFC sem aprovadores
- **Padrao:** `rfc_process == "formal" AND approvers_named == false`
- **`guard_scale`:** `absolute`
- **Acao:** AVISAR. Bikeshedding.

### R11 — RFC nao linked a ADRs
- **Padrao:** `rfc_process == "formal" AND adr_linkage == false`
- **`guard_scale`:** `absolute`
- **Acao:** AVISAR. Decisions lost.

### R12 — Inner Source claimed sem cross-team PRs
- **Padrao:** `inner_source_claimed == true AND cross_team_pr_count_monthly == 0`
- **`guard_scale`:** `proportional (piso: small-team — `cross_team_pr` pressupoe dois times)`
- **Acao:** AVISAR. Cosmetic.

### R13 — IDP sem usuarios reais
- **Padrao:** `idp_adopted == true AND idp_active_users == 0`
- **`guard_scale`:** `proportional (piso: scale-up — IDP pressupoe usuarios internos)`
- **Acao:** AVISAR. Vanity project.

### R14 — DORA per team sem context
- **Padrao:** `dora_per_team == true AND psychological_safety_context == false`
- **`guard_scale`:** `proportional (piso: small-team — `dora_per_team`)`
- **Acao:** AVISAR. Wrong incentives.

### R15 — Reactive reorgs constantes
- **Padrao:** `reorg_count_yearly > 2 AND reorg_posture == "reactive"`
- **`guard_scale`:** `proportional (piso: small-team — reorg pressupoe organograma)`
- **Acao:** AVISAR. Constant churn.

### R16 — Platform team sem SLA + roadmap + DX
- **Padrao:** `platform_team == true AND (sla == false OR roadmap == false OR dx_investment == false)`
- **`guard_scale`:** `proportional (piso: scale-up — pressupoe platform team)`
- **Acao:** AVISAR. Falha do Platform-as-Product mindset.

### R17 — Backstage adopted sem governance
- **Padrao:** `backstage_adopted == true AND catalog_governance == "nao"`
- **`guard_scale`:** `proportional (piso: scale-up — Backstage pressupoe catalogo com varios donos)`
- **Acao:** AVISAR. Catalog drift.

### R18 — Single DORA metric obsession
- **Padrao:** `dora_metrics_tracked > 0 AND space_or_devex_framework == false`
- **`guard_scale`:** `absolute`
- **Acao:** AVISAR. Use SPACE for holistic view.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-27-teams/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 27)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-27/`
- **Agente da lente:** `agents/modeling/wave-3/lens-27-teams.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross 22kB+). 7 arquetipos (A=Startup Informal, B=Mainstream Team Topologies Scale-Up, C=Enterprise Platform Engineering, D=Spotify-Inspired Squad Model, E=Two-Pizza Autonomous Teams Amazon-style, F=Distributed Open Source-like Inner Source Heavy, G=AI-Native Specialist Teams). 11 categorias anti-padroes cruzados. 8 categorias heuristicas. 18 regras invalidas R1-R18. |
| 1.2.0 | 2026-08-09 | MINOR (aditivo, escada F5): **Arquetipo S — Operador Solo / Dupla pre-time**, o piso que faltava (o menor arquetipo do conjunto era `<20 devs` / `3-9 people`, entao **o espaco inteiro comecava em time** e o operador solo caia no A, que pede papeis que ele nao tem), com as tres substituicoes canonicas — maquina como segunda linha de defesa, trilha auditavel, cadencia com o registro. `**Escala assumida:**` nos oito arquetipos. `guard_scale` nas 18 regras (**quinze sao `proportional`**) + veredito `not_evaluable(causa)`. Secao `## Upstream / Downstream`. |
