---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 2
lens_slug: "requirements"
lens_name: "Modelagem de Requisitos"
wave: 0
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 02: Modelagem de Requisitos

**Tipo:** Documento canonico — impacto da combinacao dos eixos do DAG.
**Consumidor primario:** agente da lente (passo 4.6 — etapas 4 e 5 do passo).
**Consumidor secundario:** `decision-axes-gate` (pre-validacao opcional via gate de combinacao anti-padrao precoce), `wave-reviewer` (categoria `lens_portal_compliance`).
**Companheiro:** `_core/MODELING_PORTAL/core/lens-02-requirements/taxonomy.md`.

---

## Filosofia

Eixos do DAG da Lente 02 nao existem isoladamente — eles se compoem em combinacoes que sao **coerentes**, **aceitaveis**, **anti-padrao cruzado** OR **invalidas formais**. Este documento mapeia o espaco de combinacao em:

- Arquetipos canonicos de produto (combinacoes recomendadas por contexto).
- Combinacoes de alto risco (anti-padroes cruzados especificos de Requirements).
- Conexoes intra-onda com Posicionamento (lens-24) e Oportunidades (lens-15).
- Sinais de premature detection (quando esta lente nao deveria ser modelada ainda).
- Regras de combinacao formalmente invalida.

**Fonte canonica das opcoes:** `_core/DECISION_AXES_BY_LENS.md` secao Lente 2.

---

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Formato predominante de requisito** | user stories com criterios de aceite / use cases formais / job stories / specifications by example / requisitos formais com IDs e rastreabilidade / BDD Given/When/Then como formato primario / Impact Mapping (deliverable como output) / OKR + Key Results / Lean Hypothesis Canvas / User Story Mapping (backbone + slices) / Volere template |
| **Tecnica de priorizacao principal** | MoSCoW / Kano / RICE / WSJF / cost of delay |
| **Tratamento de NFRs** | parte da story ou story dedicada / fitness functions automatizadas no CI / SLOs explicitos com error budget (liga com Lente 17) / trio SLI+SLO+SLA distinto |
| **Profundidade de rastreabilidade** | minima (story → commit) / media (story → testes → release) / completa (story → arquitetura → impl → testes → evidencia → mudanca) |
| **Tratamento de negative scope** | implicito / declarado em cada release / catalogo permanente do que o produto nao faz |
| **Origem dos requisitos** | top-down de produto / discovery continuo / feedback de cliente / regulatorio / tecnico (debito ou plataforma) / OKR / strategic alignment / Outcome-Driven Innovation / Lean validation cycle |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Tecnica de descoberta predominante (v1.13.0+)** | user research direto / Event Storming colaborativo / Impact Mapping / Outcome-Driven Innovation / Opportunity Solution Tree / engenharia reversa de feedback / mistura per dominio |
| **Tratamento de hipoteses (v1.13.0+)** | sem hipoteses formais (requirements tratados como certos) / Lean Hypothesis Canvas com criterio + timeframe / pre-mortem antes de virar requirement / spike + timebox para investigar antes |
| **Granularidade de agrupamento (v1.13.0+)** | apenas stories (sem hierarquia) / stories + epics / themes + epics + stories / portfolio + theme + epic + story (escala plena SAFe) |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — SaaS B2B Early Stage

**Contexto tipico:** produto novo / startup early-stage (1-10 devs, 0-100 clientes pagantes), foco em PMF (product-market fit), risco controlado, discovery continuo.

**Combinacao base:**
- **Formato:** user stories com AC (formato leve, fluente).
- **Priorizacao:** MoSCoW para release planning + RICE para backlog continuo.
- **NFRs:** NFR como SLO informal — numero declarado mas sem error budget formal.
- **Rastreabilidade:** minima (story → commit).
- **Negative scope:** declarado em cada release.
- **Origem:** discovery continuo + feedback de cliente (B2B early tipicamente reativo).
- **Discovery:** user research direto + opportunistic Impact Mapping.
- **Hipoteses:** Lean Hypothesis Canvas com criterio + timeframe.
- **Granularidade:** apenas stories (sem hierarquia ainda).

**Racional:** Onda 0 em early-stage prioriza velocidade de aprendizado. Formalismo pesado mata iteracao; nenhum formalismo deixa time sem disciplina. AC + MoSCoW + RICE + Lean Hypothesis entrega disciplina minima viavel.

**Trade-offs:**
- Velocidade vs cobertura: alguns NFRs ficam implicitos (latencia "razoavel" nao numero).
- Iteracao vs estabilidade: requirement muda entre sprints; rastreabilidade minima aceita esse custo.

**Praticas recomendadas (referencia ao `taxonomy.md`):**
- "Triagem por natureza do requisito" — separa Core de Especifico-de-cliente cedo.
- "DoR e DoD como contratos visiveis" — fundamento minimo de qualidade.
- "Negative scope explicito em cada release" — gerencia expectativa.
- "Lean Hypothesis Canvas para hipoteses" — disciplina early-stage essencial.

**Quando desviar:** se chega contrato enterprise grande, primeira auditoria, OR alvo Series A com due diligence — mover para B ou C.

---

### Arquetipo B — Plataforma B2B Mature

**Contexto tipico:** 100+ clientes pagantes, time 10-50 devs, 1+ contrato enterprise, compliance leve a media (SOC 2, frameworks setoriais).

**Combinacao base:**
- **Formato:** user stories OR use cases (use cases para fluxos criticos / regulatorios) + BDD Given/When/Then em fluxos chave.
- **Priorizacao:** MoSCoW para release + WSJF para roadmap continuo (cost of delay importa em escala).
- **NFRs:** fitness functions automatizadas em CI para NFRs criticos + SLOs com error budget para producao + trio SLI/SLO/SLA distinto.
- **Rastreabilidade:** media (story → testes → release).
- **Negative scope:** declarado em cada release + catalogo permanente para audiencia enterprise recorrente.
- **Origem:** mix balanceado — top-down de produto + discovery + cliente + alguns requirements regulatorios.
- **Discovery:** mistura Impact Mapping + Event Storming em fluxos cross-domain + user research continuo.
- **Hipoteses:** Lean Hypothesis Canvas para incertezas grandes + spike + timebox para investigacao tecnica.
- **Granularidade:** stories + epics (estrutura emergente conforme escala cresce).

**Racional:** maturidade exige formalismo seletivo. Fitness functions automatizam NFRs; rastreabilidade media equilibra rigor e velocidade; trio SLI/SLO/SLA distinto evita confusao contratual.

**Trade-offs:**
- Formalismo vs velocidade: algumas decisoes ganham gates formais (review obrigatorio em mudancas que afetam SLO).
- Multi-tenancy intra-requirement: requirements podem virar specific-tenant — exige triagem cuidadosa.

**Praticas recomendadas:**
- "Acceptance criteria executaveis quando possivel" — fluxos criticos viram contrato de aceitacao automatizado.
- "NFRs como SLOs com error budget" + "Distinguir SLI / SLO / SLA explicitamente" — operacionaliza NFRs sem confusao contratual.
- "Versionar requirements quando contexto muda" — auditavel para compliance leve.
- "Impact Mapping antes de roadmap" — alinha business goals a entregaveis.

**Quando desviar:** compliance pesada (HIPAA, PCI-DSS) ou plataforma extensivel por terceiros → C ou D.

---

### Arquetipo C — Produto Regulado / Mission-Critical

**Contexto tipico:** dominio regulado (saude, financeiro, governo, infra critica). Auditoria formal, rastreabilidade exigida, mudancas com aprovacao formal.

**Combinacao base:**
- **Formato:** use cases formais OR requisitos com IDs + Volere template para artefatos regulatorios + BDD em fluxos criticos como evidencia de validacao.
- **Priorizacao:** MoSCoW (Must-have NAO-negociaveis sao requirements regulatorios — fora de RICE/WSJF).
- **NFRs:** SLOs com error budget contratual + trio SLI/SLO/SLA contratual distinto + fitness functions em CI para todos os NFRs criticos.
- **Rastreabilidade:** completa (story → ADR → impl → test → evidence → audit log → mudanca).
- **Negative scope:** catalogo permanente do que o produto NAO faz (clarissimo para compliance).
- **Origem:** regulatorio + top-down + cliente, com triagem regulatoria explicita.
- **Discovery:** Event Storming colaborativo com domain experts + regulatory analysis estruturada + impact mapping com regulador como stakeholder.
- **Hipoteses:** pre-mortem antes de virar requirement (em dominios criticos) + Lean Hypothesis Canvas apenas em capabilities nao-regulatorias.
- **Granularidade:** themes + epics + stories (alinhamento com governance formal).

**Racional:** lente opera como artefato de evidencia auditavel. Output da lente vai para auditoria externa — qualidade do output e auditavel ela mesma. Volere template fornece estrutura canonica reconhecida em auditorias.

**Trade-offs:**
- Velocidade penalizada: discovery curto e raro; ciclo de aprovacao formal.
- Custo de mudanca alto: cada requirement tem custo de governanca.

**Praticas recomendadas:**
- "Triagem regulatoria desde discovery" — identifica Must-have nao-negociaveis cedo.
- "Rastreabilidade proporcional ao risco" → completa.
- "Versionar requirements" — auditoria longitudinal.
- "Distinguir SLI / SLO / SLA explicitamente" — contrato externo importa juridicamente.

**Quando desviar:** se produto sair do regulado (raro), voltar A/B.

---

### Arquetipo D — Produto AI-Native

**Contexto tipico:** IA core do diferencial (LLM, agentes, geracao automatizada de conteudo, decisao automatizada).

**Combinacao base:**
- **Formato:** user stories + jobs-to-be-done (JTBD captura contexto motivacional importante em UX de IA) + BDD com golden examples como AC.
- **Priorizacao:** RICE (impacto incerto, confidence baixo, mistura util) + WSJF (cost of delay alto em janela competitiva).
- **NFRs:** SLOs classicos (latencia, disponibilidade) + NFRs de qualidade-de-modelo (eval scores, hallucination rate, jailbreak resistance) + Cost Controls (LLM custa por token) + trio SLI/SLO/SLA com SLAs especificos sobre qualidade-de-IA.
- **Rastreabilidade:** media a completa — dependendo se modelo serve dominio regulado.
- **Negative scope:** catalogo permanente — IA atrai expectativa magica; explicitar o que NAO faz e existencial.
- **Origem:** discovery rapido + tecnico (modelo X liberou capability nova) + feedback de cliente + Lean validation cycle (modelos quebram em casos reais imprevistos).
- **Discovery:** Outcome-Driven Innovation (outcomes mensuraveis sao chave em UX de IA) + Opportunity Solution Tree para mapear hipoteses de uso.
- **Hipoteses:** Lean Hypothesis Canvas obrigatorio (IA tem alta incerteza) + spike + timebox para validar capability de modelo.
- **Granularidade:** stories + epics (capabilities de IA tendem a agrupar em epics).

**Racional:** IA introduz dimensoes novas (custo de modelo, qualidade variavel, latencia variavel) que outros arquetipos nao tem. Rastreabilidade ajuda investigar regressoes de modelo. Outcome-Driven Innovation lida bem com produtos onde feature ↔ outcome e indireto.

**Trade-offs:**
- Volatilidade alta: modelos mudam mensalmente; requirement ligado a modelo especifico vira debt rapido.
- Eval-driven: requirements de qualidade-de-IA precisam de dataset golden + ciclo de eval continuo (Lente 21).

**Praticas recomendadas:**
- "Acceptance criteria executaveis quando possivel" — AC como golden examples + eval threshold.
- "NFRs como SLOs com error budget" — incluindo Cost Controls.
- "Versionar requirements" — modelo muda, requirement evolui, versao auditavel.
- "Lean Hypothesis Canvas para hipoteses" — IA tem hipoteses por toda parte.

**Quando desviar:** se IA virar acessorio (nao core), voltar A/B/C conforme contexto.

---

### Arquetipo E — Internal Tooling / Productivity

**Contexto tipico:** ferramenta interna para time / empresa. Usuarios internos, sem SLA contratual, iteracao rapida.

**Combinacao base:**
- **Formato:** user stories simples (formal demais perde adocao).
- **Priorizacao:** MoSCoW relaxado + cost of delay informal.
- **NFRs:** best-effort — sem SLO formal.
- **Rastreabilidade:** minima.
- **Negative scope:** implicito (audiencia interna, comunicacao direta).
- **Origem:** discovery interno + feedback de colegas.
- **Discovery:** user research direto com colegas (eles sao os usuarios).
- **Hipoteses:** sem hipoteses formais (ciclo curto valida rapido).
- **Granularidade:** apenas stories.

**Racional:** ferramentas internas precisam de disciplina menor mas ainda alguma. INVEST informal evita stories quebradas.

**Trade-offs:**
- Velocidade vs sustentabilidade: ferramentas internas podem virar producao de fato — momento que arquetipo precisa mover para A/B.

---

### Arquetipo F — OKR-Driven Enterprise (v1.13.0+)

**Contexto tipico:** empresa madura com OKRs trimestrais alinhados topo-base. Produto inserido em portfolio organizacional. Roadmap deriva de OKRs.

**Combinacao base:**
- **Formato:** OKR + Key Results no topo, decomposto em Impact Mapping → epics → stories com AC.
- **Priorizacao:** WSJF + cost of delay (OKRs com timeframe impoe sequenciamento).
- **NFRs:** SLOs com error budget alinhados a Key Results de qualidade (ex.: "99.9% uptime" e KR ao mesmo tempo).
- **Rastreabilidade:** media a completa (story → KR → Objective → strategic goal).
- **Negative scope:** declarado em cada release + catalogo permanente.
- **Origem:** **OKR / strategic alignment** primaria + discovery secundario.
- **Discovery:** Impact Mapping como ferramenta principal (Why=Objective; What=story).
- **Hipoteses:** pre-mortem para Key Results aspiracionais + Lean Hypothesis para opcoes.
- **Granularidade:** portfolio + theme + epic + story (escala SAFe-like).

**Racional:** OKR-driven exige rastreabilidade vertical (story → KR → Objective). Impact Mapping faz a ponte; epics agrupam stories per impacto desejado.

**Trade-offs:**
- Alinhamento forte vs autonomia: time perde alguma autonomia para servir Objective compartilhado.
- Cadencia OKR (trimestral) impacta planejamento: descoberta mid-quarter precisa caber em proximo ciclo OKR.

**Praticas recomendadas:**
- "Impact Mapping antes de roadmap" — fundacional para arquetipo OKR.
- "DoR, DoD e DoS como contratos visiveis" — DoS amarra com KR.

**Quando desviar:** se cultura OKR nao funciona (time pequeno demais OR sem governance), voltar A/B.

---

### Arquetipo G — Outcome-Led Consumer (v1.13.0+)

**Contexto tipico:** produto consumer (B2C) com foco em outcomes mensuraveis de usuario (engagement, retention, conversion, satisfaction). North Star Metric clara.

**Combinacao base:**
- **Formato:** job stories (JTBD captura motivacao de usuario consumer) + AC com metricas de outcome.
- **Priorizacao:** RICE (consumer scale exige Reach + Impact mensurados).
- **NFRs:** SLOs alinhados a UX (p95 latencia critica para conversion; downtime impacta NSM).
- **Rastreabilidade:** media (story → AB test → metric impact).
- **Negative scope:** declarado em cada release.
- **Origem:** **Outcome-Driven Innovation** primaria + Lean validation cycle + analytics-driven.
- **Discovery:** Outcome-Driven Innovation + Opportunity Solution Tree.
- **Hipoteses:** Lean Hypothesis Canvas obrigatorio (cada feature consumer e hipotese de outcome) + A/B testing como validation.
- **Granularidade:** stories + epics (epics agrupam stories que atacam mesmo outcome).

**Racional:** consumer e dirigido por outcomes mensuraveis (NSM + counter-metrics). Discovery e outcome-led, nao feature-led.

**Trade-offs:**
- Outcome-led vs intuition-led: forca disciplina mas penaliza criatividade audaciosa.
- A/B testing requer escala (10k+ users tipicamente) para significancia.

**Praticas recomendadas:**
- "DoR, DoD e DoS como contratos visiveis" — DoS e KR-aligned aqui.
- "Lean Hypothesis Canvas para hipoteses" — fundacional.

**Quando desviar:** se produto for B2B (audiencia menor) OR enterprise (decision-maker diferente do user), voltar A/B/C/F.

---

### Hibrido

Operador pode declarar **hibrido entre arquetipos**. Ex.: "B2B SaaS Early com componente AI-Native" = A + D parcial (combinacao base de A + NFRs de IA do D); "OKR-Driven com Outcome-Led em produto B2C" = F + G (estrutura de F + discovery de G). Agente apresenta combinacao base do arquetipo dominante + delta do secundario, e pergunta ao operador qual opcao adotar em cada eixo conflitante.

Registrar em `decisions[].portal_consultation.archetype_identified` com formato `"A+D"` ou `"F+G"`.

---

## Anti-padroes cruzados

### Anti-padrao cruzado A — Maximalismo em early-stage

**Combinacao:**
- Formato: requisitos formais com IDs e rastreabilidade + Volere template
- Priorizacao: WSJF (exige effort estimado preciso — utopico em early)
- NFRs: SLOs com error budget contratual
- Rastreabilidade: completa
- Granularidade: portfolio + theme + epic + story

**Por que e armadilha:** time small/early sem deal flow ainda, gasta 40% do tempo em formalismo, entrega 60% do que entregaria com arquetipo A. Sintoma: ciclo de release > 4 semanas, backlog crescendo, time stressed.

**Correcao:** Mover para arquetipo A; arquetipo C/B/F vira meta para 18 meses futuros.

---

### Anti-padrao cruzado B — Minimalismo em produto regulado

**Combinacao:**
- Formato: user stories com AC (informal)
- Rastreabilidade: minima
- NFRs: parte da story
- Negative scope: implicito
- Sem distincao SLI/SLO/SLA

**Por que e armadilha:** auditoria externa pede evidence; minima nao fornece. Retrofit de rastreabilidade depois custa 3-5× mais que fazer junto. Confusao SLO/SLA pode gerar quebra contratual.

**Correcao:** Arquetipo C obrigatorio em domains regulados. Migracao gradual de A para C nao funciona — precisa ser C desde discovery do produto regulatorio.

---

### Anti-padrao cruzado C — Rastreabilidade completa + Discovery continuo sem versionamento

**Combinacao:**
- Rastreabilidade: completa
- Origem: discovery continuo
- Sem versionamento explicito de requirements (delecao silenciosa)

**Por que e armadilha:** discovery muda requirements; rastros apontam para requirements deletados; auditoria mostra rastros quebrados; trust em rastreabilidade desaba.

**Sintoma observavel:** `consumers[]` de requirement apontando para arquivo deletado / story arquivada sem sunset.

**Correcao:** versionar requirements; sunset policy explicito; rastros migram com versao.

---

### Anti-padrao cruzado D — Spec by example sem AC textual

**Combinacao:**
- Formato: specifications by example OR BDD Given/When/Then
- AC nao escritos antes (so exemplos)

**Por que e armadilha:** spec by example pressupoe AC implicito; sem AC explicito, exemplos viram folclore — cada dev interpreta exemplo de jeito diferente. Inversao do "Specification by Example" original (Adzic).

**Correcao:** AC textual primeiro como invariante; exemplos depois como ilustracao. AC e contrato; exemplos sao testes.

---

### Anti-padrao cruzado E — Origem regulatoria + Priorizacao por RICE

**Combinacao:**
- Origem: regulatoria
- Priorizacao: RICE (Reach × Impact × Confidence / Effort)

**Por que e armadilha:** regulatorio nao e priorizavel — e obrigatorio. RICE leva a "esse requirement so atinge 10% dos clientes, vamos para depois" — risco de fine ou suspensao. Sintoma: requirement regulatorio em "Could-have" do backlog.

**Correcao:** requirements regulatorios FORA do RICE; tratados como Must-have nao-negociavel; classificacao MoSCoW separada para regulatorio.

---

### Anti-padrao cruzado F — NFR como SLO contratual sem fitness function

**Combinacao:**
- NFRs: SLOs com error budget (declarado contratualmente)
- Sem fitness function em CI

**Por que e armadilha:** SLO contratual sem teste continuo = surpresa em producao. Sintoma: error budget queimado em <50% do periodo SLA; cliente reclamando antes de instrumentacao detectar.

**Correcao:** SLOs contratuais SEMPRE com fitness function correspondente em CI. Ligacao com lens-08-tests + lens-17-observability.

---

### Anti-padrao cruzado G — Confusao SLO=SLA (v1.13.0+)

**Combinacao:**
- Tratamento de NFRs: SLOs com error budget
- SLO interno = SLA externo (mesmo numero)

**Por que e armadilha:** SLO interno deve ser mais agressivo que SLA externo. Error budget = margem para incidente. Se SLO=SLA, qualquer violacao interna ja viola contrato com cliente. Time vive em panic mode.

**Sintoma:** equipe SRE pagina toda semana; cliente recebe credits por SLA constantemente; trust com cliente desabando.

**Correcao:** SLO interno mais agressivo (ex.: SLO 99.95% interno, SLA 99.9% externo). Error budget de 0.05% absorve incidentes pequenos sem violar SLA.

---

### Anti-padrao cruzado H — OKR sem KRs mensuraveis (v1.13.0+)

**Combinacao:**
- Origem: OKR / strategic alignment
- KRs sem baseline + target + timeframe

**Por que e armadilha:** OKRs aspiracionais sem KRs mensuraveis viram fluffy ("ser amado pelos clientes"). Time alegre, sem direcao real, requirements desconectados de KRs.

**Sintoma:** KR atingido tecnicamente mas Objective subjacente nao foi movido; OR KR impossivel de medir.

**Correcao:** KR = numero observavel + baseline + target + timeframe. Sem isso, nao e KR — e wishful thinking.

---

### Anti-padrao cruzado I — Outcome-Driven sem A/B testing infra (v1.13.0+)

**Combinacao:**
- Origem: Outcome-Driven Innovation
- Tecnica de descoberta: Outcome-Driven OR Opportunity Solution Tree
- Sem infra de A/B testing OR sample size insuficiente

**Por que e armadilha:** outcome-driven exige medir outcome; sem A/B testing, time "acredita" que feature moveu metric mas pode ser ruido. Confirmation bias amplifica wishful belief.

**Correcao:** Outcome-Driven em scale insuficiente para A/B testing requer triangulacao (qualitative + quantitative) OR mover para arquetipo B/C onde discovery e mais conservadora.

---

### Anti-padrao cruzado J — Event Storming sem persistencia (v1.13.0+)

**Combinacao:**
- Tecnica de descoberta: Event Storming colaborativo
- Output do workshop nao alimenta lens-01-domain nem lens-11-events

**Por que e armadilha:** Event Storming produz vocabulario ubiquo + bounded contexts emergentes; sem persistencia, workshop vira evento isolado e knowledge se perde. Time replica workshop varias vezes redescobrindo o mesmo.

**Correcao:** Event Storming **DEVE** ter follow-through em lens-01 (bounded contexts) e lens-11 (eventos). Photos do board, transcricao, parking lot de questoes — tudo viaja para Brain.

---

## Combinacoes intra-onda

### Conexao com lens-24-positioning

**Eixo desta lente:** Origem dos requisitos.
**Eixo da lente irma (lens-24):** Estrategia go-to-market.

| Esta lente (Origem) | lens-24 (GTM) | Coerencia | Racional |
|---------------------|-----------------|-----------|----------|
| top-down de produto | product-led | recomendada | produto valida hipoteses em campo via uso; requirements emergem do uso real |
| top-down de produto | sales-led | aceitavel | requirements vem de roadmap; sales valida em pitch |
| feedback de cliente | sales-led | recomendada | sales-led traz cliente como source primario; feedback estrutura backlog |
| feedback de cliente | product-led | aceitavel | risco de feedback ser viciado por power users; balancear com analytics (lens-26) |
| regulatorio | qualquer GTM | recomendada (regulatorio passa por cima de GTM) | regulatorio e infra-estrutural; nao afetado pelo modelo comercial |
| discovery continuo | community-led | recomendada | comunidade alimenta discovery; ciclo virtuoso |
| **OKR / strategic** | **sales-led OR product-led** | **recomendada** | **OKRs sao mais comuns em produtos com governance maduro; product-led + OKR forma arquetipo F** |
| **Outcome-Driven** | **product-led OR community-led** | **recomendada** | **Outcome-Driven exige medir outcome — produtos product-led tem instrumentacao natural** |

---

### Conexao com lens-15-opportunities

**Eixo desta lente:** Formato predominante de requisito.
**Eixo da lente irma (lens-15):** Tipos de oportunidade catalogados (feature plays / platform plays / adjacent / ecosystem).

| Esta lente (Formato) | lens-15 (Tipos) | Coerencia | Racional |
|----------------------|-------------------|-----------|----------|
| user stories | feature plays | recomendada | feature pequena fica natural em story |
| use cases formais | platform plays | recomendada | plataforma exige rigor formal — multiplos consumers |
| job stories | adjacent possibles | recomendada | adjacencia exige entender motivacao de persona em contexto novo |
| specifications by example | ecosystem plays | recomendada | ecossistema tem contratos complexos — exemplos comunicam melhor |
| requirements formais com IDs | platform plays / ecosystem | recomendada | escala exige rastreabilidade |
| **Impact Mapping** | **adjacent possibles** | **recomendada** | **adjacencia exige conectar business goal a entregavel atraves de impactos novos** |
| **BDD Given/When/Then** | **feature plays / platform plays** | **recomendada** | **BDD documenta comportamento como contrato — util em feature e platform** |
| **Lean Hypothesis** | **opportunity-level (qualquer tipo)** | **recomendada** | **hipoteses precedem oportunidade ser convertida em requirement** |

---

## Premature detection

### Sinal A — Briefing menciona apenas visao macro sem nenhum requirement nominado

**Contexto detectavel:** briefing tem proposito, persona, value proposition mas nenhum "produto deve fazer X / precisa de Y / NFR Z".

**Por que e prematuro:** discovery ainda nao chegou em formato estruturado. Modelagem de requirements aqui produz lista artificial — operador acaba inventando.

**Sugestao ao operador:**
- `model_minimum`: extrair requirements implicitos do value proposition (capabilities macro), sem AC.
- `deferred`: pedir ao operador para rodar `/foresight` para expandir briefing, depois voltar.
- `forced_with_override`: forcar modelagem com placeholders + flag "preliminary" — exige racional do operador.

**Onda em que tipicamente faz sentido voltar:** quando briefing tem 10+ capabilities nominadas com persona associada.

---

### Sinal B — Briefing menciona target market mas sem persona concreta

**Contexto detectavel:** briefing fala "produto para empresas" / "para devs" / "para creators" sem persona com goal/job/context.

**Por que e prematuro:** AC genericos sem persona viram desejo vago. "Usuario faz login" sem saber se e admin de empresa, dev solo, ou consumer.

**Sugestao:**
- `deferred`: completar Lente 24 (Posicionamento) primeiro.
- `forced_with_override`: modelar com persona placeholder marcada para refinement.

---

### Sinal C — Briefing menciona "fazemos tudo" sem priorizacao

**Contexto detectavel:** briefing lista 30+ capabilities sem hierarquia, sem MVP, sem out-of-scope.

**Por que e prematuro:** escopo aberto = MoSCoW inutil. Modelagem fica pesada e nada serve como roadmap.

**Sugestao:**
- `forced_with_override`: forcar priorizacao explicita via human-gate (operador define MVP scope) antes de modelar.
- `deferred`: rodar foresight para identificar core capabilities; depois modelar.

---

### Sinal D — Eixos do DAG da Onda 0 nao decididos

**Contexto detectavel:** `_dag.md` da Onda 0 ausente OR eixos desta lente com `decided_at: null`.

**Por que e prematuro:** lente opera DENTRO das decisoes do DAG. Sem DAG, lente reabre eixos arbitrariamente.

**Sugestao:** `deferred` (bloqueante — rodar `/dag 0` primeiro).

---

### Sinal E — OKR declarado mas KRs ausentes (v1.13.0+)

**Contexto detectavel:** briefing menciona "OKR Q1" ou "objetivo do trimestre" sem Key Results mensuraveis.

**Por que e prematuro:** OKR-driven exige KRs antes de requirements. Sem KRs, requirements nao se ancoram em outcome mensuravel.

**Sugestao:**
- `deferred`: completar OKR + KRs formais primeiro.
- `forced_with_override`: usar Objective como proxy + flag para refinement.

---

### Sinal F — Outcome mencionado sem instrumentacao prevista (v1.13.0+)

**Contexto detectavel:** briefing menciona "queremos aumentar engagement" / "melhorar retention" sem mencionar como medir.

**Por que e prematuro:** Outcome-Driven precisa de instrumentacao. Sem ela, time entrega features que "deveriam" mover metric mas nao se sabe se moveram.

**Sugestao:**
- `deferred`: alinhar com lens-26-analytics primeiro (definir como medir).
- `model_minimum`: declarar Outcome como hypothesis + criterio de validacao + flag para instrumentacao subsequente.

---

## Heuristicas de calibracao

- **Arquetipo manda em opcoes individuais.** Em duvida entre duas opcoes, perguntar "qual arquetipo este produto e?" — resposta orienta. Override exige racional forte.

- **Combinacoes raras merecem suspeita.** Combinacao que nao aparece em arquetipos canonicos e potencialmente nova OR equivocada. Apresentar como `requires_human_validation` no passo 4.6.

- **Anti-padrao + Origem regulatoria = elevacao para `critical`.** Anti-padrao cruzado em produto regulado nao pode aceitar override leve. Exige racional em ADR + aprovacao explicita.

- **Combinacao que economiza tempo em early hoje custa caro em escala.** Tradeoff classico: arquetipo A entrega rapido; arquetipo C entrega auditavel. Migracao A → C tarde custa 3-5× — antecipar baseado em sinal claro de escala vindo (contrato enterprise, regulado, alvo de funding).

- **Premature detection economiza retrabalho.** Sinal de prematuridade detectado cedo evita modelagem que vai virar lixo. Vale o human-gate.

- **OKR + Outcome-Driven sao reforco mutuo (NOVO).** Quando combinados (arquetipo F + G hibrido), KR torna-se o outcome operacionalizado. Coerencia natural.

- **Granularidade de agrupamento segue tamanho do time (NOVO).** Time <10 devs: stories apenas. 10-30: stories + epics. 30+: themes + epics + stories. Portfolio: 50+ devs ou multi-produto. Aplicar granularidade alem do tamanho do time gera overhead.

---

## Regras de combinacao invalida (R1-R5)

### Regra invalida 1 — MoSCoW tudo Must + WSJF

**Combinacao:**
- MoSCoW com Must-have > 70%
- WSJF como tecnica de priorizacao

**Por que e invalida:** WSJF pressupoe diferenciacao de cost-of-delay e effort. Tudo-Must aplaina cost-of-delay → WSJF perde funcao discriminadora.

**Acao do agente:**
1. PAUSAR antes de modelar.
2. Apresentar conflito ao operador.
3. Opcoes: reduzir Must-have para <=50% (recomendado) OR mudar priorizacao para MoSCoW + cost of delay informal.
4. Override exige racional explicito + finding `high` no wave-reviewer.

---

### Regra invalida 2 — Rastreabilidade minima + Origem regulatoria

**Combinacao:**
- Rastreabilidade: minima (story → commit)
- Origem: regulatoria

**Por que e invalida:** regulamentacao exige rastreabilidade auditavel. Minima viola compliance por design.

**Acao do agente:**
1. PAUSAR antes de modelar.
2. Apresentar conflito + risco regulatorio.
3. Opcoes: rastreabilidade completa obrigatoria (recomendado) OR ADR documentando aceite de risco regulatorio (alta severidade — exige aprovacao em audit committee em organizacoes reguladas).

---

### Regra invalida 3 — Spec by example sem AC textual nem job/use case formal

**Combinacao:**
- Formato: specifications by example
- AC nao escritos
- Sem job story OR use case formal cobrindo o mesmo escopo

**Por que e invalida:** spec by example sem contrato textual nem JTBD/use case = exemplos viram folclore.

**Acao:** adicionar AC textual OR formato formal antes; exemplos viram suporte.

---

### Regra invalida 4 — OKR como formato primario sem KRs mensuraveis (v1.13.0+)

**Combinacao:**
- Formato: OKR + Key Results
- KRs sem baseline + target + timeframe

**Por que e invalida:** OKR sem KR observavel e wishful thinking. Formato pressupoe componente mensuravel.

**Acao:**
1. PAUSAR antes de modelar.
2. Apresentar conflito (Objective sem KRs validos).
3. Opcoes: completar KRs (recomendado) OR mudar formato para user stories tradicional + alinhamento informal a Objective.

---

### Regra invalida 5 — Volere template em arquetipo A early-stage (v1.13.0+)

**Combinacao:**
- Formato: Volere template (27+ secoes formais)
- Arquetipo: A — SaaS B2B Early Stage

**Por que e invalida:** Volere e overhead massivo para early-stage. Time gasta mais tempo preenchendo template que descobrindo produto.

**Acao:**
1. PAUSAR.
2. Apresentar contradicao arquetipo vs formato.
3. Opcoes: user stories (recomendado para A) OR confirmar arquetipo B/C (que justifica Volere) OR override com racional muito forte (raro).

---

### Regra universal — Reabertura silenciosa de DAG

Output da lente declarar opcao de eixo diferente da decidida no `_dag.md` SEM `append_log[]` correspondente = invalido. Agente sempre alinha output com DAG.

---

## Referencias cruzadas

- **Taxonomy desta lente:** `_core/MODELING_PORTAL/core/lens-02-requirements/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 2)
- **DAG agent:** `agents/modeling/decision-axes-gate.md`
- **Agente da lente:** `agents/modeling/wave-0/lens-02-requirements.md`
- **Wave-reviewer:** `agents/quality/wave-reviewer.md`
- **Skill de auditoria:** `skills/portal-review/SKILL.md`
- **Refinamentos por plataforma (quando materializados em v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-02/axis-cross.md`
- **Framework historico (deprecated v1.13.0):** `_core/MODELING_FRAMEWORK/lentes/lens-02-requirements.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial materializada em v1.13.0. 5 arquetipos + 6 anti-padroes cruzados + 4 sinais premature + 3 regras invalidas. |
| 1.1.0 | 2026-05-28 | Cascata da expansao do taxonomy v1.1.0: tabela de eixos expandida (3 eixos novos + opcoes adicionadas em 3 eixos existentes), 2 arquetipos novos (F=OKR-Driven Enterprise, G=Outcome-Led Consumer), 4 anti-padroes cruzados novos (G=Confusao SLO=SLA, H=OKR sem KRs, I=Outcome-Driven sem A/B infra, J=Event Storming sem persistencia), 2 sinais premature novos (E=OKR sem KRs, F=Outcome sem instrumentacao), 1 heuristica nova de combinacao, 2 regras invalidas novas (4=OKR sem KRs validos, 5=Volere em arquetipo A). Tabelas de combinacao intra-onda expandidas. |
