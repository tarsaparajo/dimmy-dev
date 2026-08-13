---
name: data-vision-domains
description: "Skill protocolar canonica dos 11 Data Domains + frameworks transversais que estruturam a postura de dados e analytics de um projeto na altitude do briefing. Par taxonomico de skills/data-vision-production-protocol/SKILL.md (v1.68.0+), que carrega o repertorio de producao impl-time da mesma capacidade. Consumida por briefing-data-vision, lens-03-data, lens-26-analytics, lentes secundarias (11/19/21/28/31/09/12), wave/spec-reviewers e a camada de implementacao. NAO invocavel diretamente. Preserva: 11 dominios applicability-gated, escalas P0/P1/P2 + status declarado/foresight, mapa de fronteiras canonico, anti-padroes, foresight prompts, doutrina foresight-gap-nao-silenciado."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — 11 Data Domains

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Introduzida em:** v1.46.0.
**Consumidores primarios:** `briefing-data-vision` (agente de briefing da feature `/data-vision`), `lens-03-data` (Wave 3) + `lens-26-analytics` (Wave 8).
**Consumidores secundarios:** `lens-11-events`, `lens-19-cost`, `lens-21-harness`, `lens-28-privacy`, `lens-31-surfaces`, `lens-09-variability`, `lens-12-integrations`, `wave-reviewer`, `spec-reviewer`, `impl-backend`/`impl-executor`/`impl-reviewer`, `briefing-foresight` (quando foresight toca dados).
**Companheira:** `skills/data-vision-production-protocol/SKILL.md` (v1.68.0+ — o **par de producao** desta skill: aqui vive a taxonomia dos dominios, la vive o repertorio impl-time que os concretiza), `skills/harness-integration-planes/SKILL.md` (planes Persistence ⑬ + Context Assembly ⑥ que viram fronteira), `skills/harness-9-dimensions/SKILL.md` (dimensao Memory que vira fronteira), `skills/devops-delivery-domains/SKILL.md` (dominio data-lifecycle-operations — fronteira semantica x operacional), `skills/security-domains/SKILL.md` (Domains 1/11 — fronteira arquitetura x protecao), `skills/compliance-domains/SKILL.md` (v1.68.0+ — a obrigacao regulatoria sobre o dado, distinta da mecanica de protecao).

---

## 1. Filosofia canonica

A **postura de dados e analytics** de um projeto nao e mais uma lente isolada nem um schema de banco — e a **sintese acionavel transversal** sobre como o dado de PRODUTO nasce, flui, e vira sinal, decidida na altitude do briefing antes que as lentes de modelagem cortem fundo. Ela cai por cima de territorios que ja sao endereçados parcialmente, mas que sem um centro de gravidade proprio ficam orfaos: o **substrato de persistencia** (Lente 3, que decide o *como fisico*), a **disciplina analitica** (Lente 26, que decide o *tracking plan e metodo concreto*), e o **tecido de dados runtime** (planes de persistencia + memoria do harness). Sem `/data-vision`, a decisao estrategica — *precisa de um plano analitico separado? de contratos de dados? de experimentacao?* — fica implicita ate a Wave 3 (lens-03) e a Wave 8 (lens-26), tarde demais para orientar o briefing e a modelagem inicial.

A postura canonica do agente que consome esta skill e a de um **senior data & analytics architect**: nao um DBA que escolhe indice, nem um analista que escreve query — mas um arquiteto que decide *quais planos de dados existem e por que*, *quais fluxos sao produtos*, *onde contratos protegem consumidores*, e — crucialmente — **descobre gaps de dados especificos do projeto que nenhum catalogo generico preve**.

**Fronteira canonica com as Lentes 3 e 26.** As lentes de modelagem carregam eixos de decisao de **artefato concreto** (qual paradigma de banco, qual formato de open table, qual plataforma de analytics, qual metodo estatistico) que fecham na modelagem (lens-03 Wave 3, lens-26 Wave 8 pos-Stack-Gate). Esta skill sintetiza a **postura de dados acionavel na altitude do briefing** — o *que* deve ser verdade sobre a arquitetura de dados, antes de a modelagem decidir o *com qual ferramenta*. E exatamente a relacao que `security-domains` tem com a `lens-16-risks`: sintese transversal upstream, nunca substituindo o aprofundamento da modelagem.

Por isso esta skill e, por construcao, uma **LENTE DE RECOMENDACAO — nunca de imposicao**. Ela tem duas metades inseparaveis:

- **Catalogo-ancora** (Secoes 2-5): 11 Data Domains + frameworks transversais + escalas + anti-padroes. Vocabulario canonico, fundamental — mas explicitamente incompleto por design.
- **Foresight prompts** (Secao 7 + por-dominio): perguntas que **forcam o agente a sair do catalogo** e procurar o gap de dados proprio daquele projeto.

---

## 2. Os 11 Data Domains canonicos (applicability-gated)

Cada dominio carrega: **Funcao**, **Por que e dominio separado**, **Categorias de medidas canonicas**, **Applicability heuristic**, **Anti-padroes canonicos**, **Foresight prompts**, **Para detalhamento na modelagem (Lente N)**.

Convencao de aplicabilidade: dominios `(1)`-`(2)` sao quase universais para produtos com usuarios; os demais variam com a ambicao analitica declarada (V1-V3) e a superficie de dados.

**IDs canonicos** (vocabulario compartilhado por `/data-vision enrich --domain=<id>`, pelo campo `domain_id` do `schemas/core/data-vision-artifact-schema.md`, e como nome de arquivo `core/data-vision/{id}.md`):

| # | Dominio | `domain_id` canonico |
|---|---------|----------------------|
| 1 | Data Plane Topology | `data-plane-topology` |
| 2 | Product Signal Strategy | `product-signal-strategy` |
| 3 | Data Product Catalog | `data-product-catalog` |
| 4 | Data Contract Posture | `data-contract-posture` |
| 5 | Data Quality Doctrine | `data-quality-doctrine` |
| 6 | Lineage & Provenance Scope | `lineage-provenance-scope` |
| 7 | Experimentation Readiness | `experimentation-readiness` |
| 8 | Analytical Activation Loop | `analytical-activation-loop` |
| 9 | Data Retention & Tiering Intent | `data-retention-tiering-intent` |
| 10 | AI Data Provenance | `ai-data-provenance` |
| 11 | Cross-Surface Data Consistency | `cross-surface-data-consistency` |

> IDs **canonicos e nao-renomeaveis localmente**. Projetos PODEM adicionar dominios proprios (non-limiting), mas os 11 sao preservados.

---

### 2.1 Domain (1) — Data Plane Topology

**Funcao:** Decidir, na altitude do briefing, quais planos de dados o produto tem — transacional (OLTP), analitico (OLAP), archival — e onde fica a linha entre eles, antes de a Lente 3 desenhar o substrato fisico e a Lente 26 a disciplina analitica.

**Por que e dominio separado:** a decisao "o banco transacional serve os relatorios OU existe um plano analitico separado" e estrategica e precede tudo: define se ha ELT, warehouse, semantic layer. Tomada implicitamente, produz o anti-padrao classico do OLTP sufocado por queries analiticas.

**Categorias de medidas canonicas:**
- **Linha OLTP vs OLAP** — o produto precisa de um plano analitico distinto do transacional? Quando (agora / ao escalar / nunca)?
- **Camada archival / cold** — dado historico que sai do plano quente para armazenamento frio.
- **Postura de streaming vs batch** — o dado analitico chega em lote (ELT noturno) ou em fluxo (near-real-time)? (decisao de postura; a arquitetura de transporte e da Lente 11.)
- **Fronteira de agregacao** — onde os dados de multiplas fontes se juntam (por dominio? num warehouse central? mesh federado?).

**Applicability heuristic:** aplica a qualquer produto com dados de usuario e intencao de relatorio/analytics. `not_applicable` so para ferramentas stateless ou single-user sem analytics.

**Anti-padroes canonicos:**
- **OLTP servindo dashboards** — queries analiticas competindo com trafego transacional. Mitigacao: plano analitico separado ao escalar.
- **Plano analitico prematuro** — warehouse montado num MVP sem volume. Mitigacao: heuristica de gatilho (volume/ARR/times).

**Foresight prompts:**
- Qual relatorio/dashboard vai eventualmente rodar contra o banco de producao e degrada-lo?
- Existe fonte de dado externa (terceiro, evento, arquivo) que precisa se juntar aos dados internos — e onde essa juncao acontece?

> Para detalhamento na modelagem (Lente 3 — Data + Lente 26 — Analytics): warehouse vs lakehouse fisico, medallion, formato de tabela, separacao transacional/analitica concreta.

---

### 2.2 Domain (2) — Product Signal Strategy

**Funcao:** Decidir se o produto precisa de uma taxonomia de eventos / tracking plan formal, em que nivel de governanca, e qual a metrica North Star candidata.

**Por que e dominio separado:** o comportamento do usuario como sinal acionavel exige uma taxonomia versionada ANTES de instrumentar — sem ela, cada dev nomeia eventos ad-hoc e a analitica vira lixo. A decisao "vamos ter tracking plan formal" e de postura, distinta do tracking plan concreto (Lente 26).

**Categorias de medidas canonicas:**
- **Tracking plan formal sim/nao + maturidade** — informal / schema versionado / schema + governanca (multi-time).
- **North Star candidata** — a metrica-mae que o produto persegue (input para o metric tree da Lente 26).
- **Convencao de nomeacao de eventos** — Object-Action ou equivalente (postura; o dicionario concreto e da Lente 26).
- **Coleta client vs server vs CDP** — postura de onde o sinal e capturado (decisao; a plataforma e da Lente 26).
- **PII-free por design nos eventos** — propriedades de evento nao carregam PII sem base (cruza Security D11 + Lente 28).

**Applicability heuristic:** aplica a qualquer produto que queira entender uso. `not_applicable` para ferramentas internas sem necessidade de analytics de produto.

**Anti-padroes canonicos:**
- **Tracking plan implicito** — eventos nomeados ad-hoc por dev. Mitigacao: taxonomia versionada como codigo.
- **PII em propriedade de evento** — email/nome cru na telemetria. Mitigacao: PII-free por design (cross-ref security).
- **North Star ausente** — metricas de vaidade sem metrica-mae. Mitigacao: definir candidata.

**Foresight prompts:**
- Qual comportamento de usuario, se medido, mudaria uma decisao de produto — e ele esta instrumentado?
- Alguma propriedade de evento carrega (ou carregaria) PII sem base legal?

> Para detalhamento na modelagem (Lente 26 — Analytics): tracking plan concreto, North Star metric tree, plataforma de product analytics, convencao Object-Action.

---

### 2.3 Domain (3) — Data Product Catalog

**Funcao:** Decidir quais datasets sao tratados como **data products** de primeira classe — com dono, discoverability e SLA — versus dados subproduto interno.

**Por que e dominio separado:** a ambicao data-as-product (V3) determina se ha mesh, ownership formal e SLAs de dados. E uma decisao organizacional/arquitetural que a Lente 3 (data mesh) e a Lente 26 (data products) modelam, mas cuja *intencao* nasce aqui.

**Categorias de medidas canonicas:**
- **Datasets promovidos a produto** — quais conjuntos tem dono nomeado, contrato, discoverability.
- **Ownership e SLA de dados** — quem responde pela frescura/qualidade de cada data product.
- **Mesh vs monolito de dados** — federado por dominio ou centralizado.
- **Discoverability / catalogo** — postura de catalogo de dados (nenhum / catalogo interno / catalogo governado).

**Applicability heuristic:** aplica quando ha multiplos consumidores de dados (times, produtos, parceiros). `not_applicable` para produto single-team sem consumidores de dados externos.

**Anti-padroes canonicos:**
- **Dataset sem dono** — ninguem responde quando quebra. Mitigacao: ownership por data product.
- **Mesh prematuro** — federacao de dados num time so. Mitigacao: monolito ate a organizacao pedir mesh.

**Foresight prompts:**
- Qual dataset outros times/produtos ja consomem (ou vao consumir) sem contrato nem dono?
- Se um pipeline quebrar as 3h, quem e acionado — e isso esta definido?

> Para detalhamento na modelagem (Lente 3 — Data + Lente 26 — Analytics): data mesh, data products, catalog services concretos.

---

### 2.4 Domain (4) — Data Contract Posture

**Funcao:** Decidir onde contratos produtor↔consumidor de dados sao obrigatorios (fronteiras analiticas e de integracao) e em que nivel de enforcement.

**Por que e dominio separado:** contratos de dados (analogos a contratos de API, mas para fluxos de dados/eventos) protegem consumidores de mudancas silenciosas de schema. A decisao "onde exigir contrato" e de postura; a spec do contrato (ODCS) e da Lente 3/12.

**Categorias de medidas canonicas:**
- **Fronteiras com contrato obrigatorio** — quais fluxos (evento analitico, export para terceiro, feed entre times) exigem contrato.
- **Nivel de enforcement** — ad-hoc / schema validado / contrato versionado (ODCS) com CI gate.
- **Versionamento e deprecation de contrato de dados** — janela de coexistencia (cruza expand-contract do devops + Lente 18).

**Applicability heuristic:** aplica quando ha fronteiras de dados entre produtores e consumidores distintos. `not_applicable` para produto sem consumidores de dados externos ao time.

**Anti-padroes canonicos:**
- **Fronteira analitica sem contrato** — mudanca de schema quebra dashboards silenciosamente. Mitigacao: contrato + CI gate.
- **Breaking change sem janela** — produtor muma schema, consumidor quebra. Mitigacao: versionamento + coexistencia.

**Foresight prompts:**
- Qual mudanca de schema de um produtor quebraria um consumidor de dados sem aviso hoje?
- Existe export/feed de dados para terceiro que depende de um formato nao-contratado?

> Para detalhamento na modelagem (Lente 3 — Data + Lente 12 — Integrations + Lente 26 — Analytics): data contracts ODCS, esquema de evento versionado, contract testing de dados. Fronteira com `api-contract-protocol` (v1.47.0+) para contratos de API sincronos.

---

### 2.5 Domain (5) — Data Quality Doctrine

**Funcao:** Decidir quais dimensoes de qualidade de dados importam ao produto e se observabilidade/teste de dados e warranted.

**Por que e dominio separado:** qualidade de dados (completude, acuracia, consistencia, timeliness, validade, unicidade — 6 + 4 ISO 8000) e uma disciplina propria; a decisao de *quais dimensoes vigiar e com que rigor* precede a escolha da ferramenta (Lente 3/26).

**Categorias de medidas canonicas:**
- **Dimensoes de qualidade priorizadas** — quais das dimensoes canonicas sao criticas para este produto.
- **Data observability / testes de dados** — postura (nenhuma / testes no pipeline / observability continua).
- **Contratos de qualidade** — thresholds de frescura/completude que, violados, alertam ou bloqueiam.

**Applicability heuristic:** aplica quando decisoes de negocio/produto dependem de dados. Intensidade cresce com criticidade (financeiro, saude) e com a ambicao analitica (V3).

**Anti-padroes canonicos:**
- **Dado silenciosamente errado** — dashboard confiante sobre dado quebrado. Mitigacao: data observability + testes.
- **Qualidade so no consumo** — descobre-se o erro no relatorio final. Mitigacao: testes na origem/pipeline.

**Foresight prompts:**
- Qual decisao de produto/negocio seria tomada errada se um dado especifico estivesse silenciosamente incorreto?
- Ha algum dado cuja frescura importa (staleness quebra o produto) sem alerta hoje?

> Para detalhamento na modelagem (Lente 3 — Data + Lente 26 — Analytics): dimensoes de qualidade concretas, ferramentas de data observability, thresholds.

---

### 2.6 Domain (6) — Lineage & Provenance Scope

**Funcao:** Decidir ate onde a rastreabilidade end-to-end do dado (lineage/provenance) deve alcancar.

**Por que e dominio separado:** lineage (de onde veio, por onde passou, quem transformou) e distinto de qualidade; sua *profundidade* e uma decisao de postura (nenhuma / pipelines analiticos / regulatory-grade). Referencia — nao re-owna — a trilha de auditoria de compliance (Security D11).

**Categorias de medidas canonicas:**
- **Alcance de lineage** — nenhum / dentro do pipeline analitico / end-to-end regulatory-grade.
- **Provenance de dado sensivel** — rastreio de dado regulado para prova de conformidade (referencia Security D11/Lente 20).
- **Impacto de mudanca** — capacidade de responder "o que quebra se eu mudar esta coluna".

**Applicability heuristic:** aplica quando ha pipelines de transformacao multi-etapa ou requisito regulatorio de rastreabilidade. `not_applicable` para produto sem transformacao de dados.

**Anti-padroes canonicos:**
- **Lineage cego** — ninguem sabe de onde um numero de relatorio veio. Mitigacao: lineage no pipeline.
- **Provenance regulatoria ausente** — nao ha como provar a origem de um dado auditado. Mitigacao: provenance rastreavel (cross-ref security/gov).

**Foresight prompts:**
- Quando um numero de dashboard estiver errado, quanto tempo para rastrear a coluna-origem?
- Ha dado regulado cuja origem/transformacao precisa ser provavel a um auditor?

> Para detalhamento na modelagem (Lente 3 — Data + Lente 26 — Analytics): OpenLineage, DataHub, catalog. Requisito de audit-trail de compliance -> `core/security/` D11 + Lente 20.

---

### 2.7 Domain (7) — Experimentation Readiness

**Funcao:** Decidir se o produto rodara experimentacao controlada e em que tier de rigor estatistico.

**Por que e dominio separado:** experimentacao (A/B, sequential, causal) exige infraestrutura (feature flags, assignment, coleta) e disciplina estatistica que precede a escolha da plataforma (Lente 26). Cruza variabilidade (Lente 9 — flags).

**Categorias de medidas canonicas:**
- **Experimentacao sim/nao + tier** — nenhuma / A/B basico / sequential+CUPED / causal inference.
- **Guardrail e SRM** — postura de metricas de guarda e deteccao de sample-ratio-mismatch.
- **Infra de assignment** — feature-flag/experiment platform como pre-requisito (cruza Lente 9).

**Applicability heuristic:** aplica a produtos com trafego suficiente e cultura data-driven (V1=c). `not_applicable` para produtos sem volume ou B2B de baixa cadencia.

**Anti-padroes canonicos:**
- **Peeking sem correcao** — parar o teste ao ver significancia. Mitigacao: sequential testing / rigor estatistico.
- **Experimento sem guardrail** — ganha na metrica-alvo, quebra outra. Mitigacao: guardrail metrics.

**Foresight prompts:**
- Qual decisao de produto seria melhor validada por experimento do que por opiniao — e ha infra para isso?
- Se rodar A/B, ha risco de peeking / SRM que invalidaria o resultado?

> Para detalhamento na modelagem (Lente 26 — Analytics + Lente 9 — Variability): plataforma de experimentacao, metodo estatistico, feature flags concretos.

---

### 2.8 Domain (8) — Analytical Activation Loop

**Funcao:** Decidir se as metricas do warehouse voltam para operar o produto/marketing/CRM/IA (reverse-ETL, loop analitico-operacional).

**Por que e dominio separado:** fechar o loop (do insight de volta a acao) e uma ambicao distinta de apenas medir; define reverse-ETL, activation, personalizacao. Cruza integracoes (Lente 12 — destinos).

**Categorias de medidas canonicas:**
- **Reverse-ETL sim/nao** — o dado analitico ativa ferramentas operacionais (CRM, marketing, in-app).
- **Segmentos/audiencias como produto** — cohorts computados no warehouse e sincronizados de volta.
- **Personalizacao dirigida por dado** — postura de usar sinal analitico para personalizar a experiencia.

**Applicability heuristic:** aplica a produtos com marketing/CRM/growth data-driven. `not_applicable` para produtos sem ativacao operacional de dados.

**Anti-padroes canonicos:**
- **Insight que morre no dashboard** — mede mas nao age. Mitigacao: reverse-ETL onde ha acao clara.
- **Sync sem contrato** — reverse-ETL quebra ferramenta destino. Mitigacao: contrato (cruza dominio 4).

**Foresight prompts:**
- Qual insight analitico, se voltasse automaticamente para uma ferramenta operacional, mudaria um resultado?

> Para detalhamento na modelagem (Lente 26 — Analytics + Lente 12 — Integrations): reverse-ETL (Hightouch/Census), audiencias, destinos concretos.

---

### 2.9 Domain (9) — Data Retention & Tiering Intent

**Funcao:** Decidir a intencao de retencao por categoria de dado (e base legal) e a postura de tiering hot/warm/cold — a decisao estrategica entregue a Lente 3 (design fisico), ao devops D11 (enforcement) e a Lente 28 (base legal).

**Por que e dominio separado:** retencao e tiering tem tres donos operacionais distintos; a *intencao* (quanto tempo, por que, em que tier) e uma decisao unica de postura que precede os tres. Referencia Security D1/D11 + devops D11 — nunca re-owna o enforcement.

**Categorias de medidas canonicas:**
- **Politica de retencao por categoria** — quanto tempo cada classe de dado vive e por que (produto/legal).
- **Tiering hot/warm/cold** — postura de mover dado frio para armazenamento barato.
- **Base legal da retencao** — referencia Lente 28 (a base legal e la); aqui e a intencao.

**Applicability heuristic:** aplica a qualquer produto com dado persistente e crescimento. Intensidade cresce com PII/regulacao.

**Anti-padroes canonicos:**
- **Retencao infinita** — tudo guardado para sempre (custo + risco legal). Mitigacao: politica por categoria.
- **Tiering ausente** — dado frio pagando preco de quente. Mitigacao: tiering (cruza Lente 19 custo + devops D11).

**Foresight prompts:**
- Qual dado esta sendo guardado alem do necessario (custo ou risco legal)?
- Que categoria de dado tem obrigacao legal de retencao/apagamento que a arquitetura precisa suportar?

> Para detalhamento na modelagem (Lente 3 — Data + Lente 19 — Cost): tiering/retention fisico, custo de storage. Enforcement -> devops D11. Base legal -> Lente 28. Protecao/RTBF -> `core/security/` D1/D11.

---

### 2.10 Domain (10) — AI Data Provenance

**Funcao:** Para produtos com IA, decidir a postura de PRODUTO-DADO sobre o que alimenta corpora de treino/eval/RAG: lineage da fonte, qualidade, PII no ingest — entregando chunking/embedding/golden-sets a Lente 21.

**Por que e dominio separado:** o angulo de PRODUTO-DADO da IA (que dado de produto vira corpus, sua origem e qualidade) e distinto da mecanica de RAG (Lente 21 + harness-production-protocol) e do vector store fisico (Lente 3). Deliberadamente estreito.

**Categorias de medidas canonicas:**
- **Fontes do corpus** — quais dados de produto alimentam treino/eval/RAG e sua proveniencia.
- **Qualidade e PII no ingest** — o dado que entra no corpus e limpo de PII sem base? tem qualidade? (cruza Lente 28 + dominio 5).
- **Lineage do dado de IA** — rastreio de qual dado de produto influenciou uma saida (cruza dominio 6).

**Applicability heuristic:** aplica so a produtos com componente de IA que consome dados de produto. `not_applicable` para produtos sem IA ou com IA sem corpus proprio.

**Anti-padroes canonicos:**
- **Corpus sem lineage** — nao se sabe que dado treinou/alimentou o modelo. Mitigacao: proveniencia do corpus.
- **PII no corpus** — dado pessoal entra no embedding sem base. Mitigacao: PII-free no ingest (cross-ref security/privacy).

**Foresight prompts:**
- Que dado de produto alimenta o RAG/treino — e ele pode conter PII ou dado de baixa qualidade?
- Se um dado precisar ser apagado (RTBF), ele ja entrou num corpus/embedding de onde nao sai?

> Para detalhamento na modelagem (Lente 21 — Harness + Lente 3 — Data + Lente 28 — Privacy): chunking/embedding/refresh e golden-sets -> Lente 21 + harness-production-protocol; vector store fisico -> Lente 3; base legal -> Lente 28.

---

### 2.11 Domain (11) — Cross-Surface Data Consistency

**Funcao:** Decidir se o mesmo ato do produto deve ser representado identicamente entre superficies (web/mobile/API/services) — consistencia de evento e de entidade cross-surface.

**Por que e dominio separado:** produtos multi-superficie tendem a instrumentar/modelar o mesmo ato de forma divergente, quebrando analytics e entidades. A decisao de canonizar cross-surface e de postura, distinta do modelo por superficie (Lente 31).

**Categorias de medidas canonicas:**
- **Evento canonico cross-surface** — o mesmo ato dispara o mesmo evento com o mesmo schema em toda superficie.
- **Entidade canonica cross-surface** — a mesma entidade de dominio tem representacao consistente entre superficies.
- **Identity resolution** — postura de unificar o usuario/entidade entre superficies (referencia Lente 26 identity resolution).

**Applicability heuristic:** aplica a produtos multi-superficie (web + mobile + API). `not_applicable` para produto de superficie unica.

**Anti-padroes canonicos:**
- **Evento divergente por superficie** — "signup" nomeado/estruturado diferente no web e no mobile. Mitigacao: taxonomia canonica cross-surface.
- **Entidade fragmentada** — o mesmo usuario com IDs irreconciliaveis entre superficies. Mitigacao: identity resolution.

**Foresight prompts:**
- Qual ato do usuario acontece em mais de uma superficie — e ele e medido/modelado identicamente?
- O mesmo usuario e reconciliavel entre web/mobile/API, ou vira registros separados?

> Para detalhamento na modelagem (Lente 26 — Analytics + Lente 31 — Surfaces + Lente 3 — Data): taxonomia cross-surface, identity resolution, entidades canonicas.

---

## 3. Frameworks transversais globais

Alem dos 11 dominios, `core/data-vision/` materializa docs globais transversais.

### 3.1 `_posture-decisions` (V1-V3)

Registro do pre-gate leve de postura analitica (nao-bloqueante, "captura nao pergunta"):
- **V1 — Postura analitica:** telemetria basica | analytics de produto formal | data-driven com experimentacao.
- **V2 — Separacao OLTP/OLAP:** unificado | separar ao escalar | plano analitico desde ja.
- **V3 — Ambicao data-as-product:** nenhuma | contratos em fronteiras-chave | data mesh.

Cada decisao: pergunta, opcoes, escolha, racional, quem decidiu (`operador` | `agente-default`). Alimenta a aplicabilidade e a intensidade dos 11 dominios.

### 3.2 `_boundary-map` (o contrato de fronteira)

Doc canonico que fixa **qual preocupacao de dados pertence a qual dono downstream** — o antidoto contra duplicacao. Mapeia: substrato fisico -> Lente 3; disciplina analitica concreta -> Lente 26; transporte de evento -> Lente 11 + system-planes; memoria de agente + RAG assembly -> harness Memory + planes ⑥/⑬; mecanica de migracao/backup/DR -> devops D11; protecao/RTBF/residency/DSR -> security D1/D11 + Lente 28; custo de storage -> Lente 19; chunking/embedding/golden-sets -> Lente 21 + harness-production-protocol. Cada dominio de data-vision aponta seu(s) consumidor(es) e o que ele NAO owna.

### 3.3 `_data-flow-map` (Mermaid LAZY)

Mapa macro dos fluxos de dados de produto: fontes -> ingestao -> plano transacional -> (ELT/streaming) -> plano analitico -> ativacao (reverse-ETL) + corpora de IA. Mostra onde cada dominio aplicavel se materializa no fluxo. Materializado LAZY (so quando denso).

---

## 4. Escalas canonicas

Identicas as de `security-domains`/`devops-delivery-domains` (vocabulario canonico compartilhado).

### 4.1 Prioridade
- **P0 — critico.** Sem a medida o produto perde/corrompe dado de forma irreversivel, viola dado (PII em evento/corpus), ou toma decisao sobre dado silenciosamente errado. Bloqueante.
- **P1 — alto.** Lacuna seria de dados sem catastrofe imediata (tracking plan implicito, contrato ausente em fronteira analitica). Resolver antes de escala.
- **P2 — medio / hardening.** Robustez incremental (lineage parcial, tiering nao-otimizado, catalogo de dados ausente).

### 4.2 Status
- **declarado** — cravado no briefing/core.
- **foresight** — descoberto pelo agente. Um P0 `foresight` e o achado de maior valor — dispara a doutrina da Secao 6.

---

## 5. Anti-padroes transversais canonicos

1. **OLTP servindo analytics** — banco transacional sufocado por queries de dashboard. Mitigacao: plano analitico separado.
2. **Tracking plan implicito** — eventos ad-hoc; analitica vira lixo. Mitigacao: taxonomia versionada.
3. **PII em evento/corpus de analytics ou IA** — dado pessoal na telemetria/embedding sem base. Mitigacao: PII-free por design (cross-ref security D1/D11 + Lente 28).
4. **Dataset sem dono** — ninguem responde quando o dado quebra. Mitigacao: ownership de data product.
5. **Fronteira analitica sem contrato** — mudanca de schema quebra consumidores silenciosamente. Mitigacao: data contract + CI gate.
6. **Dado silenciosamente errado** — decisao tomada sobre dado quebrado. Mitigacao: data quality/observability.
7. **Lineage cego** — impossivel rastrear a origem de um numero. Mitigacao: lineage no pipeline.
8. **Retencao infinita** — tudo guardado para sempre (custo + risco). Mitigacao: politica por categoria.
9. **Evento divergente cross-surface** — o mesmo ato medido diferente por superficie. Mitigacao: taxonomia canonica.
10. **Corpus de IA sem proveniencia** — nao se sabe que dado alimentou o modelo. Mitigacao: lineage de corpus.

---

## 6. Doutrina foresight-gap-nao-silenciado

Herdada verbatim de `security-domains` §6. Um gap **P0 com status `foresight`** de dados NAO e marcado como resolvido por `/canonize core/data-vision/`. Ciclo de fechamento: descoberta (foresight) -> modelagem (Lente 3 / Lente 26) -> propagacao ao briefing -> so entao re-stamp. Enquanto nao coberto, `silence_canonization_alert: false`.

---

## 7. Foresight prompts canonicos (a parte NAO-limitante)

1. **OLTP sob analytics:** qual query analitica vai eventualmente degradar o banco de producao?
2. **Sinal nao-instrumentado:** qual comportamento de usuario mudaria uma decisao de produto mas nao esta medido?
3. **PII vazando em dado:** onde PII entra (ou entraria) num evento de analytics, num corpus de IA, ou num export?
4. **Contrato ausente:** qual mudanca de schema quebraria um consumidor de dados sem aviso?
5. **Dado errado silencioso:** qual decisao seria tomada errada se um dado especifico estivesse silenciosamente incorreto?
6. **Corpus opaco:** que dado de produto alimenta o RAG/treino, e sua origem/qualidade/PII sao conhecidas?
7. **Divergencia cross-surface:** qual ato acontece em mais de uma superficie e e medido/modelado de forma inconsistente?
8. **Retencao/apagamento:** que dado precisa ser apagado (RTBF) mas ja entrou num lugar (backup/embedding/warehouse) de onde nao sai facil?

---

## 8. Matriz Domain x Lente consumidora
### `related_lenses[]` e DERIVADO da matriz — nunca preenchido com o minimo (v1.94.0+)

O schema de cada catalogo declara um **minimo** de `related_lenses[]` (as consumidoras primarias), e o minimo virou, na pratica, **o valor**: preenche-se as duas lentes exigidas e pronto.

**O problema e que o proprio catalogo ja diz outra coisa.** A secao *"Matriz Domain x Lente consumidora"* deste documento lista, por dominio, **todas** as lentes que o consomem — e frequentemente sao cinco, seis, sete. Cumprir o minimo, portanto, **afirma um consumo que a propria taxonomia nega**: o artefato declara que duas lentes o consomem enquanto a matriz, no mesmo repositorio, lista sete.

A consequencia e a que o campo existia para evitar: `briefing-ingest` le `related_lenses[]` para dizer **quais lentes sao afetadas** por uma canonizacao, e passa a listar duas onde deveria listar sete. **As cinco restantes nao sao avisadas de que ha substrato novo** — e nenhuma delas sabe que perdeu alguma coisa.

**A regra:** `related_lenses[]` de um doc de dominio e a **linha daquele dominio na matriz** — todas as lentes com marca de consumo (`●` primaria ou `◐` parcial). O minimo do schema continua sendo minimo: **piso, nunca alvo**.

### O executor: derivar no ATO da materializacao (v1.100.0+)

A regra da v1.94.0 e normativa e o verificador existe — **e nada no caminho automatico o executa**. A Categoria AD vive no `plugin-coherence-check`, que e **skill**, nao hook: ela roda quando um humano a invoca, e **nenhuma capacidade transversal a invoca ao encerrar**.

Medido: **12 artefatos escritos sob a v1.94.0 sairam TODOS com o minimo do schema** (3 lentes), enquanto as linhas corretas da matriz vao de **4 a 8** — um dominio manda 8, outro 7, outro 5, outro 4. **Nada avisou**: rebuild limpo, `broken: 0`, gate de frontmatter mudo, agente escritor sem passo que conferisse. **Teriam sido canonizados assim.**

**Duas metades, e as duas usam dado que ja esta no repositorio:**

1. **No agente escritor** — passo de materializacao que deriva `related_lenses[]` da **linha da matriz**, que esta **no mesmo documento que o agente ja le integralmente**.
2. **No motor** — para artefato com `domain_id`, comparar com a linha da matriz e emitir **`related_lenses_below_matrix`** quando divergir sem `related_lenses_exceptions`.


**Excecao declarada, nunca silenciosa.** Quando o autor conscientemente omite uma lente que a matriz marca, a omissao entra no proprio artefato:

```yaml
related_lenses_exceptions:
  - lens: "lens-NN-{slug}"
    reason: string        # POR QUE esta lente nao e avisada, apesar da matriz
```

Sem a excecao explicita, a divergencia entre `related_lenses[]` e a matriz e **erro**, e nao escolha — e e assim que o `plugin-coherence-check` a trata.


**Lente 3 (Data)** e **Lente 26 (Analytics)** sao as consumidoras **PRIMARIAS**.

| Domain | 3 Data | 26 Analytics | 11 Events | 19 Cost | 21 Harness | 28 Privacy | 31 Surfaces | 9 Variab | 12 Integ |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| (1) Data Plane Topology | ● | ● | ◐ | ◐ | | | | | |
| (2) Product Signal Strategy | | ● | ◐ | | | ◐ | | | |
| (3) Data Product Catalog | ● | ● | | | | | | | ◐ |
| (4) Data Contract Posture | ● | ● | ◐ | | | | | | ● |
| (5) Data Quality Doctrine | ● | ● | | | | | | | |
| (6) Lineage & Provenance Scope | ● | ● | | | | ◐ | | | |
| (7) Experimentation Readiness | | ● | | | | | | ● | |
| (8) Analytical Activation Loop | | ● | | | | | | | ● |
| (9) Data Retention & Tiering Intent | ● | | | ● | | ◐ | | | |
| (10) AI Data Provenance | ◐ | | | | ● | ◐ | | | |
| (11) Cross-Surface Data Consistency | ◐ | ● | | | | | ● | | |

`●` consumidor forte, `◐` parcial/contextual.

---

## 9. Como esta skill e consumida

### 9.1 Pelo `briefing-data-vision` (feature `/data-vision`)

1. Le esta skill **integralmente**.
2. Roda o pre-gate leve V1-V3 (nao-bloqueante).
3. Detecta dominios aplicaveis via applicability heuristics contra a postura + superficie de dados + insumos (architecture-vision, system-planes ⑥/⑬ como fronteira, harness Memory como fronteira).
4. Materializa `core/data-vision/{domain}.md` (medidas `[declarado|foresight, P0/P1/P2]` + Stack bindings quando stack declarada) + globais (`_posture-decisions`, `_boundary-map`, `_data-flow-map`).
5. Sistematizacao Preview (human-gate). Sugere `/canonize core/data-vision/`.

### 9.2 Pelas `lens-03-data` e `lens-26-analytics`

1. Consultam esta skill no passo de Portal.
2. Quando `core/data-vision/` canonizado, leem **integralmente** como input empirico prioritario.
3. Modelam os dominios com artefato concreto (lens-03 substrato; lens-26 disciplina analitica; Fase 2 pos-Stack Gate).
4. **Finding `data_vision_canonical_not_consulted` severidade `critical`** quando canonizado e ignorado.

### 9.3 Pelas lentes secundarias, reviewers e impl-side

- `lens-11-events` consome (1)(2)(4); `lens-19-cost` consome (1)(9); `lens-21-harness` consome (10); `lens-28-privacy` consome (2)(6)(9)(10); `lens-31-surfaces` consome (11); `lens-09-variability` consome (7); `lens-12-integrations` consome (4)(8).
- `wave-reviewer`/`spec-reviewer`: dominio aplicavel ausente sem justificativa = `data_vision_domain_gap` (medium); anti-padrao declarado que reaparece = `unmitigated_data_antipattern` (high); gap P0-foresight silenciado = `foresight_gap_silenced` (critical).
- `impl-backend`/`impl-executor` consomem os dominios quando a task toca superficie de dados; `impl-reviewer` verifica `data_vision_fidelity_gap`.

---

## 10. Invariantes desta skill

- **11 dominios + globais preservados na integra.** Nao renomeaveis localmente.
- **Dominios EXTENSIVEIS por projeto (NON-LIMITING).**
- **Dominios podem ser `not_applicable` com justificativa — nunca removidos.**
- **Escalas P0/P1/P2 + declarado/foresight fixos.**
- **Doutrina foresight-gap-nao-silenciado invariante.**
- **Fronteiras rigidas invariantes.** data-vision owna a arquitetura de dados de PRODUTO na altitude do briefing; os donos downstream (Lente 3/26/11, harness Memory + planes ⑥⑬, devops D11, security D1/D11, Lente 19/21/28) sao referenciados, nunca duplicados. O `_boundary-map.md` e o contrato.

---

## 11. Referencias cruzadas canonicas

- **Lentes consumidoras primarias:** Lente 3 (Data) + Lente 26 (Analytics).
- **Skill companheira (planes de dados runtime — fronteira):** `skills/harness-integration-planes/SKILL.md` (Persistence ⑬, Context Assembly ⑥).
- **Skill companheira (memoria de agente — fronteira):** `skills/harness-9-dimensions/SKILL.md` (dimensao Memory).
- **Skill companheira (repertorio de producao desta capacidade, v1.68.0+):** `skills/data-vision-production-protocol/SKILL.md` — conjunto coeso de 5 partes com o *como* impl-time (enforcement de contrato no CI, quality gates de pipeline, tracking plan tipado, retencao/lineage operacional, experimentacao).
- **Skill irma (fronteira semantica x operacional):** `skills/devops-delivery-domains/SKILL.md` (dominio data-lifecycle-operations).
- **Skill irma (fronteira arquitetura x protecao):** `skills/security-domains/SKILL.md` (Domains 1/11).
- **Skill irma (fronteira obrigacao x mecanica, v1.68.0+):** `skills/compliance-domains/SKILL.md` — o QUE o regime exige sobre o dado; a mecanica que cumpre e do security D1/D11.
- **Agente escritor:** `agents/briefing/briefing-data-vision.md`.
- **Empirical Canonical:** `core/data-vision/` — apontado pelo briefing via `/canonize`; header declara `canonical_topic: data_vision`.
