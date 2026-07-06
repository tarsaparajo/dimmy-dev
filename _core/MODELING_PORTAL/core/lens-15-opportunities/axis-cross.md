---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 15
lens_slug: "opportunities"
lens_name: "Modelagem de Oportunidades"
wave: 0
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 15: Modelagem de Oportunidades

**Tipo:** Documento canonico — impacto da combinacao dos eixos do DAG.
**Consumidor primario:** agente da lente (passo 4.6 — etapas 4 e 5 do passo).
**Consumidor secundario:** `decision-axes-gate` (pre-validacao opcional), `wave-reviewer` (categoria `lens_portal_compliance`).
**Companheiro:** `_core/MODELING_PORTAL/core/lens-15-opportunities/taxonomy.md`.

---

## Filosofia

Eixos do DAG da Lente 15 nao existem isoladamente — eles se compoem em combinacoes que sao **coerentes**, **aceitaveis**, **anti-padrao cruzado** OR **invalidas formais**. Este documento mapeia o espaco de combinacao em:

- Arquetipos canonicos (combinacoes recomendadas por contexto).
- Combinacoes de alto risco (anti-padroes cruzados especificos de Opportunities).
- Conexoes intra-onda com Requirements (lens-02) e Positioning (lens-24).
- Sinais de premature detection.
- Regras de combinacao formalmente invalida.

**Fonte canonica das opcoes:** `_core/DECISION_AXES_BY_LENS.md` secao Lente 15.

---

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Horizonte modelado** | apenas curto — proximas 1-2 releases / curto + medio / curto + medio + longo com cenarios / Three Horizons (H1+H2+H3) com investimento ponderado por horizonte (v1.13.0+) |
| **Tipos de oportunidade explicitamente catalogados** | feature plays apenas / + platform plays / + adjacent possibles / + ecosystem plays (produto vira plataforma para terceiros construirem) |
| **Postura sobre optionality** | nao preservada — escolhas otimizam para curto prazo / preservada com custo declarado / preservada por design — arquiteturas Composable e API-first / Real Options com option premium quantificado (v1.13.0+) |
| **Sinais para ativacao** | qualitativos apenas — pedidos de cliente / quantitativos via Analytics, ligacao com item 26 / mistura — sinais ponderados / Activation Signal formal com kill criteria pre-acordada (v1.13.0+) |
| **Disciplina de descarte** | oportunidades viram backlog eterno / lista revisada periodicamente com descarte explicito / kill criteria por oportunidade / pre-mortem + kill criteria como gate de entrada (v1.13.0+) |
| **Mapa de oportunidades por superficie** | sem mapeamento / mapeamento qualitativo / mapeamento sistematico por superficie (liga com Lente 31) |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Framework estrategico predominante (v1.13.0+)** | sem framework formal / Three Horizons / Wardley Mapping / Disruptive Innovation (Christensen) / Blue Ocean Strategy / Playing to Win (Roger Martin) / mistura per dominio |
| **Modo de validacao de oportunidade (v1.13.0+)** | apenas research / Pretotyping (fake door, mechanical turk) / MVP construido / concierge service / wizard-of-oz |
| **Postura sobre platform play (v1.13.0+)** | nao se aplica (produto single-sided) / API publica sem ecosystem / platform play com network effect concreto / multi-sided market com cross-side effects |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Startup Early-Stage (Foco em PMF)

**Contexto tipico:** time pequeno (1-10 devs), buscando product-market fit, runway curto, foco em validar antes de expandir.

**Combinacao base:**
- **Horizonte:** apenas curto (1-2 releases) — H3 e prematuro.
- **Tipos:** feature plays apenas — platform play e arrogancia em early.
- **Optionality:** nao preservada (otimizacao para velocidade) OR preservada com custo declarado em pontos especificos.
- **Sinais:** qualitativos (pedidos repetidos de cliente, uso organico de hack).
- **Descarte:** lista revisada periodicamente; sem kill criteria formal ainda.
- **Mapa por superficie:** sem mapeamento (1-2 superficies maximo).
- **Framework:** sem framework formal — discovery direta.
- **Validacao:** Pretotyping antes de MVP construido.
- **Platform play:** nao se aplica.

**Racional:** early-stage prioriza PMF sobre estrategia formal. Frameworks pesados (Three Horizons, Wardley) sao distracao quando time esta validando se produto deve existir.

**Trade-offs:**
- Sem disciplina estrategica formal — risco de chasing shiny objects.
- Optionality nao preservada — pode pagar caro depois.

**Praticas recomendadas:**
- "Pretotyping antes de MVP."
- "Activation signal precede investimento" (mesmo informal).
- "Job Atlas para descobrir adjacent possibles" — antecipa H2 sem investir ainda.

**Quando desviar:** PMF atingido (NPS positivo, retention saudavel, signal de mercado) → migrar para B; capital significativo levantado → C ou D.

---

### Arquetipo B — Scale-Up Mature (Otimizacao + Expansao Cauta)

**Contexto tipico:** PMF estabelecido, 100+ clientes pagantes, capital levantado, foco em escalar core + explorar adjacent possibles selectivamente.

**Combinacao base:**
- **Horizonte:** curto + medio — H1+H2 explicitos.
- **Tipos:** feature plays + adjacent possibles (selectivos).
- **Optionality:** preservada com custo declarado.
- **Sinais:** mistura — quantitativos via Analytics + qualitativos de customer success.
- **Descarte:** kill criteria por oportunidade.
- **Mapa por superficie:** mapeamento qualitativo.
- **Framework:** Three Horizons OR Job Atlas como discovery formal.
- **Validacao:** mistura — Pretotyping + MVP construido + concierge service per oportunidade.
- **Platform play:** API publica sem ecosystem (pode evoluir).

**Racional:** maturidade habilita disciplina estrategica formal. Capital permite investir em adjacent possibles com kill criteria. Optionality cost passa a ser auditavel.

**Trade-offs:**
- Tradeoff escala vs expansao — recursos limitados.
- Adjacent possibles podem distrair de otimizacao do core.

**Praticas recomendadas:**
- "Three Horizons como portfolio framework."
- "Kill Criteria pre-acordadas" obrigatorio.
- "Optionality declarada explicitamente vs implicit."

**Quando desviar:** se mercado se torna platform-driven (network effects emergentes) → C; se time atinge enterprise scale + multi-product → D.

---

### Arquetipo C — Platform Builder (Multi-sided Market)

**Contexto tipico:** produto desenhado como plataforma desde inicio OR transicionou para platform play. Multi-sided market real com network effects.

**Combinacao base:**
- **Horizonte:** curto + medio + longo com cenarios — plataforma exige visao de longo prazo.
- **Tipos:** + platform plays + ecosystem plays (developer ecosystem, partner integrations).
- **Optionality:** preservada por design (Composable, API-first, MACH).
- **Sinais:** quantitativos via Analytics + qualitativos de developer feedback + network effect metrics (engagement cross-side).
- **Descarte:** kill criteria por oportunidade + ecosystem health metrics.
- **Mapa por superficie:** mapeamento sistematico por superficie (web, mobile, API, partner integrations).
- **Framework:** Platform Strategy (Cusumano/Eisenmann) + Two-Sided Networks + Wardley Mapping.
- **Validacao:** MVP construido + concierge para enterprise + ecosystem pilot programs.
- **Platform play:** platform play com network effect concreto OR multi-sided market com cross-side effects.

**Racional:** plataforma exige disciplina formal. Network effects criam moats mas demandam scale para activate. Wardley Mapping orienta onde investir tipo de oportunidade (commodity vs custom).

**Trade-offs:**
- Chicken-and-egg problem em bootstrapping.
- Optionality cost alto — disciplina de contratos + ACLs + versionamento.
- Network effect tem WTA dynamics — segundo lugar pode ser irrelevante.

**Praticas recomendadas:**
- "Wardley Map antes de roadmap de oportunidades."
- "Validar platform play via network effect real."
- "Composable architecture como optionality tecnica deliberada."

**Quando desviar:** se network effect nao se materializa em 18-24 meses, reavaliar como B (feature play platform-flavored, nao platform real).

---

### Arquetipo D — Enterprise Incumbent (Defensa + Expansao Cauta)

**Contexto tipico:** empresa estabelecida, lider de mercado em core, vulneravel a disruption, foco em defender core + explorar disruption preventiva.

**Combinacao base:**
- **Horizonte:** Three Horizons (H1+H2+H3) com investimento ponderado por horizonte (60-30-10 tipico).
- **Tipos:** + platform plays + adjacent possibles + ecosystem plays.
- **Optionality:** preservada por design + Real Options com option premium quantificado.
- **Sinais:** Activation Signal formal com kill criteria pre-acordada + Wardley Mapping para timing.
- **Descarte:** pre-mortem + kill criteria como gate de entrada.
- **Mapa por superficie:** mapeamento sistematico por superficie.
- **Framework:** Three Horizons + Wardley Mapping + Disruptive Innovation (Christensen) — multiplos frameworks per horizonte.
- **Validacao:** Pretotyping para H3 + MVP para H2 + iteracao para H1.
- **Platform play:** platform play com network effect concreto.

**Racional:** incumbente tem capital + clientes mas vulneravel a disruption. Three Horizons + Christensen sao frameworks fundamentais. Real Options quantifica valor da disciplina de optionality.

**Trade-offs:**
- Inertia organizacional alta — anticorpos contra disruption.
- Tradeoff entre servir clientes atuais (H1) e explorar nao-consumo (H3).
- Sunk cost em legacy capability.

**Praticas recomendadas:**
- "Three Horizons como portfolio framework."
- "Inovacao incumbente otimiza para clientes existentes — reconhecer para nao cair na armadilha."
- "Disruptive innovation parece irrelevante para core business hoje — investir mesmo assim."

**Quando desviar:** raramente — incumbentes que abandonam H3 viram disrupted.

---

### Arquetipo E — Bootstrap / Lifestyle Business (Foco em Lucratividade)

**Contexto tipico:** produto rentavel mantido por time pequeno, sem capital externo, foco em lucratividade + sustentabilidade.

**Combinacao base:**
- **Horizonte:** apenas curto OR curto + medio.
- **Tipos:** feature plays apenas — platform play exige investimento que bootstrap nao tem.
- **Optionality:** nao preservada (otimizacao para velocidade + rentabilidade).
- **Sinais:** qualitativos apenas — pedidos repetidos de clientes pagantes.
- **Descarte:** kill criteria por oportunidade (capital escasso forca disciplina).
- **Mapa por superficie:** sem mapeamento.
- **Framework:** sem framework formal.
- **Validacao:** MVP construido (rapido) + iteracao com clientes.
- **Platform play:** nao se aplica.

**Racional:** bootstrap nao tem capital para platform play OR adjacent possibles especulativos. Disciplina forcada de descarte. Optionality cost e inviavel.

**Trade-offs:**
- Sem investimento em futuro pode commodificar produto.
- Falta de optionality pode bloquear se mercado pivota.

**Quando desviar:** se chega capital (investidor anjo, levantamento) → A ou B.

---

### Hibrido

Operador pode declarar **hibrido entre arquetipos**. Ex.: "Startup early-stage com componente AI-Native" = A + ressalvas de D (AI exige H3 dada volatilidade tecnologica); "Bootstrap evoluindo para Scale-up" = E + transicao para B. Agente apresenta combinacao base do dominante + delta + pergunta opcoes conflitantes.

Registrar em `decisions[].portal_consultation.archetype_identified` com formato `"A+D"`.

---

## Anti-padroes cruzados

### Anti-padrao cruzado A — Maximalismo estrategico em early-stage

**Combinacao:**
- Arquetipo declarado A (early-stage)
- Three Horizons completo com cenarios H3
- Optionality preservada por design (Composable obrigatorio)
- Framework Wardley + Christensen + Blue Ocean simultaneamente

**Por que e armadilha:** time pequeno gasta 40% do tempo em frameworks estrategicos quando deveria estar validando PMF. Frameworks ricos sao distracao quando produto ainda nao tem signal de existir.

**Sintoma:** roadmap impressionante, NPS baixo, churn alto, ciclo de validacao lento.

**Correcao:** mover para A — frameworks formais quando atingir PMF.

---

### Anti-padrao cruzado B — Platform play sem network effect

**Combinacao:**
- Tipos catalogados: + platform plays
- Postura platform: API publica sem ecosystem
- Sem network effect concreto identificado

**Por que e armadilha:** "vamos virar plataforma" sem network effect e API publica de feature, nao platform play. Recursos investidos em developer experience sem retorno proporcional.

**Sintoma:** API publica com poucos consumers; developer portal sem engagement; partner program sem partners.

**Correcao:** validar network effect concreto antes de declarar platform play. Sem network effect, e feature play com API exposta.

---

### Anti-padrao cruzado C — Optionality sem disciplina de contrato

**Combinacao:**
- Optionality: preservada por design (Composable, API-first, MACH)
- Sem disciplina de Lente 14 (Coupling) materializada — ACLs ausentes, contratos sem versao, tight coupling em codigo

**Por que e armadilha:** diagrama mostra Composable; codigo mostra tight coupling. Optionality teorica que nao se materializa quando precisa trocar componente. Custo de manter ilusao de Composable + custo de retrofit quando vier.

**Sintoma:** trocar componente "Composable" exige reescrever 30%+ do produto.

**Correcao:** auditoria de Lente 14 obrigatoria. Composable real exige ACLs + ports + contratos versionados + tests de contrato — sem isso, declarar "nao preservada" e ser honesto.

---

### Anti-padrao cruzado D — H3 sem kill criteria

**Combinacao:**
- Horizonte: Three Horizons com H3
- Disciplina de descarte: lista revisada periodicamente OR sem kill criteria

**Por que e armadilha:** H3 e por definicao especulativo. Sem kill criteria, projetos H3 viram zombies — nem morrem nem geram valor. Sunk cost fallacy amplifica.

**Sintoma:** projetos H3 com 18+ meses de vida sem milestone atingido nem descarte explicito.

**Correcao:** kill criteria obrigatoria para todo projeto H3. Pre-mortem antes de iniciar.

---

### Anti-padrao cruzado E — Adjacent possible sem capability check

**Combinacao:**
- Tipos catalogados: + adjacent possibles
- Sem capability habilitadora identificada
- Sem capability investment plan

**Por que e armadilha:** adjacent possible nao se materializa sem fundacao. Time anuncia entrada em mercado adjacente e descobre 6 meses depois que capability primaria nao existe (search engine, recommendation, identity, etc.).

**Sintoma:** projeto adjacent paralisado em construcao de fundacao inesperada.

**Correcao:** capability check obrigatorio antes de comprometer com adjacent possible. Job Atlas + capability map.

---

### Anti-padrao cruzado F — Disruptive labeled em sustaining

**Combinacao:**
- Framework: Disruptive Innovation (Christensen)
- Oportunidade declarada como "disruptive" mas serve clientes existentes com melhoria incremental

**Por que e armadilha:** Christensen tem definicao especifica — disruptive serve nao-consumo OR low-end overshoot. Sustaining innovation labeled como disruptive distorce alocacao de capital (investimento alto demais para sustaining; risk apetite errado).

**Sintoma:** investimento "disruptive" gera melhoria 20-30% em metrica do core (sustaining real); nao cria mercado novo nem ataca low-end.

**Correcao:** triagem rigorosa Christensen — disruption = nao-consumo OR low-end. Tudo mais e sustaining.

---

### Anti-padrao cruzado G — Network effect imaginado

**Combinacao:**
- Platform play declarado
- "Network effect" mencionado sem mecanismo concreto

**Por que e armadilha:** "mais usuarios = melhor produto" via quality melhoria (mais data → melhor recommendation) NAO e network effect — e data network effect (caso especifico) OR quality improvement via scale. Network effect classico exige **utility especifica** que aumenta com adocao.

**Sintoma:** declaracao de "network effect" sem mecanismo (telefone — utility direta com mais usuarios; marketplace — cross-side utility; rede social — same-side utility; vs SaaS B2B que so beneficia de data scale).

**Correcao:** validar tipo de network effect (direct same-side, indirect cross-side, data network effect). Distincao importa para estrategia.

---

### Anti-padrao cruzado H — Wardley Map decorativo

**Combinacao:**
- Framework: Wardley Mapping
- Map criado mas decisoes nao mudam baseado nele

**Por que e armadilha:** Wardley Map e ferramenta de decisao, nao documentacao. Time cria map, posta na parede, e continua tomando decisoes igual antes. Inertia ganha.

**Sintoma:** componentes mapeados como commodity ainda recebem investimento custom; componentes mapeados como genesis ainda recebem rigor operacional commodity.

**Correcao:** Map deve mudar decisoes concretas — onde investir tipo de oportunidade, onde abandonar custom para adotar product/commodity.

---

## Combinacoes intra-onda

### Conexao com lens-02-requirements

**Eixo desta lente:** Tipos de oportunidade catalogados.
**Eixo da lente irma (lens-02):** Origem dos requisitos.

| Esta lente (Tipos) | lens-02 (Origem) | Coerencia | Racional |
|----------------------|-------------------|-----------|----------|
| feature plays apenas | top-down de produto | recomendada | feature plays alinham com roadmap top-down |
| feature plays apenas | discovery continuo | recomendada | discovery alimenta feature backlog |
| + platform plays | OKR / strategic alignment | recomendada | platform play exige alinhamento estrategico topo-base |
| + adjacent possibles | Outcome-Driven Innovation | recomendada | outcomes em segmentos nao-atendidos abrem adjacent possibles |
| + ecosystem plays | regulatorio | aceitavel | regulamentacao pode criar ecosystem (open banking abre fintechs) |
| + ecosystem plays | OKR / strategic alignment | recomendada | ecosystem play exige multi-year strategic alignment |

---

### Conexao com lens-24-positioning

**Eixo desta lente:** Postura sobre platform play.
**Eixo da lente irma (lens-24):** Estrategia go-to-market.

| Esta lente (Platform) | lens-24 (GTM) | Coerencia | Racional |
|------------------------|-----------------|-----------|----------|
| nao se aplica | sales-led | recomendada | sales-led tipicamente single-sided |
| API publica sem ecosystem | product-led | recomendada | product-led tipicamente abre API para developers self-serve |
| platform play com network effect | community-led | recomendada | community alimenta network effect |
| multi-sided market | community-led | recomendada | multi-sided exige community de ambos os lados |
| multi-sided market | sales-led | anti-padrao | sales-led nao escala multi-sided — exige adocao organica de pelo menos um lado |

---

## Premature detection

### Sinal A — Briefing menciona "expandir para X" sem produto existente

**Contexto detectavel:** briefing fala em oportunidades H2/H3 mas core product nao existe ainda (PMF nao validado).

**Por que e prematuro:** sem PMF, modelar adjacent possibles e wishful thinking. Energia deve ser em validar core.

**Sugestao:**
- `deferred`: completar Lente 2 (requirements minimos para PMF) primeiro.
- `model_minimum`: declarar apenas H1 explicitamente.

---

### Sinal B — Briefing declara "platform play" sem evidencia de demanda

**Contexto detectavel:** briefing menciona "API publica" / "developer ecosystem" / "marketplace" sem mention de developers/partners pedindo OR evidencia de adoption em forma de hack.

**Por que e prematuro:** platform play sem demanda gera infra-estrutura sem usuarios. Custo alto, ROI zero.

**Sugestao:**
- `deferred`: validar demanda via pretotyping (developer portal landing page com waitlist).
- `model_minimum`: declarar como hypothesis em H3.

---

### Sinal C — Eixos do DAG da Onda 0 nao decididos

**Contexto detectavel:** `_dag.md` da Onda 0 ausente OR eixos desta lente com `decided_at: null`.

**Sugestao:** `deferred` (bloqueante — rodar `/dag 0` primeiro).

---

### Sinal D — Briefing nao menciona evolution futura

**Contexto detectavel:** briefing tem apenas escopo presente / requirements imediatos, sem mention de futuro.

**Por que e prematuro (caso especial):** lente de Opportunities pode ser irrelevante para produto especifico (ex.: ferramenta interna estavel sem ambicao de expansao).

**Sugestao:**
- `model_minimum`: modelar apenas H1 com 1-2 feature plays simples + declarar explicitamente "sem H2/H3 modelado conscientemente — produto sem ambicao de expansao".
- Para arquetipo E (Bootstrap/Lifestyle).

---

## Heuristicas de calibracao

- **Arquetipo manda em opcoes individuais.** Em duvida, perguntar "qual arquetipo este produto e?".

- **Combinacoes raras merecem suspeita.** Combinacao fora de arquetipos canonicos = `requires_human_validation`.

- **Framework estrategico segue capital disponivel.** Bootstrap → sem framework formal; early-stage → minimo (JTBD); scale-up → Three Horizons; enterprise → multiplos frameworks orquestrados.

- **Optionality cost segue arquetipo.** Early-stage → optionality custosa demais; scale-up → seletiva; platform → preservada por design; enterprise → Real Options quantificada.

- **Platform play exige paciencia.** Network effects demoram para se materializar (24-36 meses tipico). Decisao de platform play deve ter horizonte coerente.

---

## Regras de combinacao invalida

### Regra invalida 1 — Three Horizons em arquetipo Bootstrap

**Combinacao:**
- Framework: Three Horizons
- Arquetipo: E (Bootstrap / Lifestyle Business)

**Por que e invalida:** Three Horizons exige capital para investir em H2+H3 simultaneamente. Bootstrap nao tem.

**Acao:**
1. PAUSAR.
2. Opcoes: mover para A/B (justificando capital), OR voltar a arquetipo E com framework informal.

---

### Regra invalida 2 — Platform play sem ecosystem strategy

**Combinacao:**
- Tipos: + platform plays
- Postura platform: nao se aplica (declarado contradicao)
- Sem strategy de ecosystem (developer relations, partner program, marketplace)

**Por que e invalida:** declarar platform play sem ecosystem strategy e API publica de feature, nao platform real. Contradicao logica.

**Acao:**
1. PAUSAR.
2. Opcoes: remover platform play dos tipos (recomendado), OR materializar ecosystem strategy explicita.

---

### Regra invalida 3 — H3 sem kill criteria nem pre-mortem

**Combinacao:**
- Horizonte: Three Horizons com H3
- Disciplina de descarte: oportunidades viram backlog eterno OR sem kill criteria

**Por que e invalida:** H3 sem disciplina de descarte vira zombie project. Capital queimado sem retorno nem decisao explicita.

**Acao:**
1. PAUSAR.
2. Opcoes: adicionar kill criteria pre-acordadas (recomendado), OR remover H3 (manter apenas H1+H2).

---

### Regra universal — Reabertura silenciosa de DAG

Output da lente declarar opcao de eixo diferente da decidida no `_dag.md` SEM `append_log[]` correspondente = invalido. Agente sempre alinha output com DAG.

---

## Referencias cruzadas

- **Taxonomy desta lente:** `_core/MODELING_PORTAL/core/lens-15-opportunities/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 15)
- **DAG agent:** `agents/modeling/decision-axes-gate.md`
- **Agente da lente:** `agents/modeling/wave-0/lens-15-opportunities.md`
- **Wave-reviewer:** `agents/quality/wave-reviewer.md`
- **Portal de abstracao (para optionality tecnica via Composable):** `_core/ABSTRACTION/core/`
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-15/axis-cross.md`
- **Framework historico (deprecated v1.13.0):** `_core/MODELING_FRAMEWORK/lentes/lens-15-opportunities.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial em v1.13.0. 5 arquetipos (A=Startup Early-Stage, B=Scale-Up Mature, C=Platform Builder, D=Enterprise Incumbent, E=Bootstrap/Lifestyle) + 8 anti-padroes cruzados (Maximalismo estrategico, Platform play sem network effect, Optionality sem disciplina, H3 sem kill criteria, Adjacent sem capability check, Disruptive labeled em sustaining, Network effect imaginado, Wardley Map decorativo) + 2 conexoes intra-onda (lens-02 + lens-24) + 4 sinais premature detection + 5 heuristicas de combinacao + 3 regras invalidas. Tabela de eixos: 6 originais expandidos + 3 eixos novos (Framework estrategico predominante, Modo de validacao, Postura sobre platform play). |
