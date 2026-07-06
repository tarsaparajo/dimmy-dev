---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 20
lens_slug: "governance"
lens_name: "Modelagem de Governanca e Compliance"
wave: 1
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 20: Modelagem de Governanca e Compliance

**Tipo:** Documento canonico — impacto da combinacao dos eixos do DAG.
**Consumidor primario:** agente da lente (passo 4.6 — etapas 4 e 5 do passo).
**Consumidor secundario:** `decision-axes-gate` (pre-validacao opcional), `wave-reviewer` (categoria `lens_portal_compliance`).
**Companheiro:** `_core/MODELING_PORTAL/core/lens-20-governance/taxonomy.md`.

---

## Filosofia

Eixos do DAG da Lente 20 nao existem isoladamente — eles se compoem em combinacoes que sao **coerentes**, **aceitaveis**, **anti-padrao cruzado** OR **invalidas formais**. Este documento mapeia o espaco de combinacao em:

- Arquetipos canonicos (combinacoes recomendadas por contexto).
- Combinacoes de alto risco (anti-padroes cruzados especificos de Governance).
- Conexoes intra-onda com Risks (lens-16) e Privacy (lens-28).
- Sinais de premature detection.
- Regras de combinacao formalmente invalida.

**Fonte canonica das opcoes:** `_core/DECISION_AXES_BY_LENS.md` secao Lente 20.

---

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Frameworks aplicaveis** | apenas LGPD/GDPR / + setoriais (HIPAA, PCI-DSS) / + SOC 2 / + ISO 27001 / + certificacoes especificas (FedRAMP, CMMC, HITRUST) (v1.13.0+) |
| **Postura compliance** | reativa (quando cliente exige) / proativa parcial / compliance-first em todo desenvolvimento |
| **Modelo RACI** | informal / RACI por bounded context / RACI por bounded context + revisao periodica / DACI OR RAPID para decisoes complexas (v1.13.0+) |
| **Trilhas de auditoria** | logs gerais / logs de acoes sensiveis / logs imutaveis com correlation IDs / + assinatura criptografica |
| **Postura sobre data residency** | sem restricao / por mercado (UE em UE, BR em BR) / + isolamento fisico para tier enterprise |
| **Change management** | informal / com revisao por pares / com aprovacao formal por tipo / + dual control para criticas / ITIL Standard+Normal+Emergency (v1.13.0+) |
| **Access review** | nao / anual / trimestral / continua via SCIM provisioning / + Just-in-Time access para privileged (v1.13.0+) |
| **Segregacao de ambientes** | apenas dev/prod / dev/staging/prod / + sandbox-cliente / + ambientes de compliance dedicados |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Framework GRC predominante (v1.13.0+)** | sem framework formal / Three Lines of Defense (IIA) / COSO ERM / COBIT / GRC platform (Drata/Vanta/Hyperproof/etc.) / mistura |
| **Modelo de controles (v1.13.0+)** | implicito (sem catalogo) / por framework (SOC 2 TSC, ISO 27001 Annex A) / NIST 800-53 baseline / CIS Controls / multi-framework com mapeamento |
| **Continuous Control Monitoring (CCM) (v1.13.0+)** | nao (snapshot annual) / parcial em controles automatizaveis / sistemica via GRC platform |
| **DPO + CISO presence (v1.13.0+)** | nenhum formal / CISO apenas / DPO apenas / ambos / + advisory board compliance |
| **Politica de retention (v1.13.0+)** | informal / por categoria de dado / + legal hold capability / Information Lifecycle Management formal |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Startup Early-Stage (Compliance Reativa)

**Contexto tipico:** produto novo, time pequeno, sem clientes enterprise ainda, sem dados regulados massivos.

**Combinacao base:**
- **Frameworks:** apenas LGPD/GDPR (se aplicavel por presence geografica de users).
- **Postura compliance:** reativa.
- **RACI:** informal.
- **Trilhas:** logs gerais.
- **Data residency:** sem restricao.
- **Change management:** informal.
- **Access review:** nao.
- **Segregacao:** dev/staging/prod.
- **GRC framework:** sem framework formal.
- **Modelo de controles:** implicito.
- **CCM:** nao.
- **DPO/CISO:** nenhum formal.
- **Retention:** informal.

**Racional:** time pequeno sem clientes enterprise nao justifica investimento em SOC 2 ainda. LGPD/GDPR ja obrigatorio se presence em UE/BR — mas implementacao minima viavel.

**Trade-offs:**
- Compliance retroativa custara 5-10x quando primeiro contrato enterprise vier.
- Risco regulatorio aceito.

**Praticas recomendadas:**
- "Triagem de frameworks aplicaveis logo no inicio" — pelo menos identificar quais virao.
- "Data inventory + classification" — minimo viavel ja agora.

**Quando desviar:** primeiro contrato enterprise OR primeiro dado regulado massive OR alvo Series A → B; produto regulado → C.

---

### Arquetipo B — Scale-Up Enterprise-Ready (Compliance Proativa)

**Contexto tipico:** PMF estabelecido, 100+ clientes, primeiro contrato enterprise no horizonte, target SOC 2 Type II.

**Combinacao base:**
- **Frameworks:** LGPD/GDPR + SOC 2.
- **Postura compliance:** proativa parcial.
- **RACI:** RACI por bounded context.
- **Trilhas:** logs de acoes sensiveis.
- **Data residency:** por mercado.
- **Change management:** com revisao por pares.
- **Access review:** trimestral.
- **Segregacao:** dev/staging/prod + sandbox-cliente.
- **GRC framework:** GRC platform (Drata/Vanta/Secureframe).
- **Modelo de controles:** por framework (SOC 2 TSC).
- **CCM:** parcial em controles automatizaveis.
- **DPO/CISO:** CISO apenas (DPO se GDPR/LGPD obriga).
- **Retention:** por categoria de dado.

**Racional:** maturidade exige SOC 2 baseline. GRC platform paga-se via reducao de manual evidence. CCM parcial captura controls automatizaveis cedo.

**Trade-offs:**
- Custo de governance aumenta significativamente.
- DPO/CISO sao FTE substantial.

**Praticas recomendadas:**
- "SOC 2 como baseline B2B SaaS."
- "Cada control com owner + evidence + cadencia explicita."
- "CCM parcial em controles automatizaveis."
- "GRC platform em scale."

**Quando desviar:** compliance pesada (HIPAA, PCI-DSS, FedRAMP) → C; multi-jurisdiction sistemica → D.

---

### Arquetipo C — Produto Regulado / Mission-Critical (Compliance-First)

**Contexto tipico:** dominio regulado (saude, financeiro, governo, infra critica). Multiple compliance frameworks obrigatorios.

**Combinacao base:**
- **Frameworks:** LGPD/GDPR + setoriais (HIPAA OR PCI-DSS OR FedRAMP OR CMMC) + SOC 2 + ISO 27001.
- **Postura compliance:** compliance-first em todo desenvolvimento.
- **RACI:** RACI por bounded context + revisao periodica + DACI/RAPID para decisoes complexas.
- **Trilhas:** logs imutaveis com correlation IDs + assinatura criptografica.
- **Data residency:** + isolamento fisico para tier enterprise.
- **Change management:** + dual control para criticas + ITIL Standard/Normal/Emergency.
- **Access review:** continua via SCIM provisioning + Just-in-Time access para privileged.
- **Segregacao:** + ambientes de compliance dedicados (FedRAMP High, etc.).
- **GRC framework:** Three Lines of Defense + COSO ERM + GRC platform.
- **Modelo de controles:** multi-framework com mapeamento (NIST 800-53 + ISO 27001 Annex A + SOC 2 TSC).
- **CCM:** sistemica via GRC platform.
- **DPO/CISO:** ambos + advisory board compliance.
- **Retention:** Information Lifecycle Management formal + legal hold capability.

**Racional:** dominio regulado exige formalism maximo. Three Lines independencia real. Custo justificado pelo dominio + custo do incumbente nao-conforme.

**Trade-offs:**
- Velocidade penalizada significativamente.
- Custo FTE + tooling alto.
- Ciclos de approval longos.

**Praticas recomendadas:**
- "Setoriais quando dominio exige."
- "Three Lines em orgs maduras."
- "DPO formal em orgs com GDPR/LGPD obrigatorio."
- "Audit log distinto de application log."

**Quando desviar:** raramente — regulados ficam regulados.

---

### Arquetipo D — Multi-Jurisdiction Enterprise (Compliance Global)

**Contexto tipico:** enterprise multi-pais com presence em UE + US + APAC + LATAM. Compliance horizontal complexo.

**Combinacao base:**
- **Frameworks:** GDPR + LGPD + CCPA/CPRA + PIPEDA + setoriais conforme + SOC 2 + ISO 27001 + ISO 27701.
- **Postura compliance:** compliance-first.
- **RACI:** RACI por bounded context + jurisdiction + DACI para cross-border decisions.
- **Trilhas:** logs imutaveis + correlation IDs + assinatura cripto.
- **Data residency:** isolamento fisico per jurisdiction.
- **Change management:** + dual control + ITIL + per-jurisdiction CAB se relevante.
- **Access review:** continua + JIT + segregation per jurisdiction.
- **Segregacao:** ambientes per jurisdiction (UE-only, US-only, etc.).
- **GRC framework:** Three Lines + COSO ERM + GRC platform multi-jurisdiction.
- **Modelo de controles:** multi-framework com mapping cross-jurisdiction.
- **CCM:** sistemica.
- **DPO/CISO:** DPO per jurisdiction (UE DPO mandatory) + CISO global.
- **Retention:** ILM formal + per-jurisdiction retention schedules + legal hold.

**Racional:** multi-jurisdiction exige isolamento juridico-tecnico + DPOs locais. ISO 27701 (Privacy Information Management) capture mapeamento privacy multi-jurisdiction.

**Trade-offs:**
- Complexidade operacional alta.
- DPOs per jurisdiction custosos.
- Data residency duplica infrastructure.

**Praticas recomendadas:**
- "Data residency per market quando exigido."
- "SCC OR BCR para transferencia UE→fora."
- "DPA com cada processor."

**Quando desviar:** se simplificar para single-jurisdiction → B.

---

### Arquetipo E — Internal Tooling (Compliance Minima)

**Contexto tipico:** ferramenta interna corporativa. Usuarios internos. Pode ter dados pessoais de employees apenas.

**Combinacao base:**
- **Frameworks:** politica interna corporativa apenas (alinhada com corp compliance pai).
- **Postura compliance:** alinhada com pai.
- **RACI:** informal OR herdado de IT corp.
- **Trilhas:** logs gerais (compliance corp se aplica).
- **Data residency:** segue pai.
- **Change management:** segue IT corp.
- **Access review:** segue IT corp.
- **Segregacao:** dev/prod.
- **GRC framework:** herdado de pai.
- **Modelo de controles:** herdado.
- **CCM:** nao.
- **DPO/CISO:** herdado de pai.
- **Retention:** segue pai.

**Racional:** internal tooling herda compliance de IT corp. Disciplina propria desnecessaria.

**Quando desviar:** se tooling virar customer-facing → A/B.

---

### Hibrido

Operador pode declarar **hibrido**. Ex.: "Scale-Up Enterprise-Ready com componente healthcare" = B + parte de C (HIPAA-specific controls + SOC 2 baseline). "Multi-Jurisdiction Enterprise com componente fintech EU" = D + DORA.

Registrar em `decisions[].portal_consultation.archetype_identified` com formato `"B+C"`.

---

## Anti-padroes cruzados

### Anti-padrao cruzado A — Compliance reativa em produto B2B enterprise

**Combinacao:**
- Postura: reativa (quando cliente exige)
- Briefing menciona clientes enterprise alvo

**Por que e armadilha:** primeiro contrato enterprise bloqueia 9-12 meses esperando SOC 2 Type II. Pipeline travada.

**Sintoma:** "podemos comecar ao mesmo tempo que voce faz SOC 2" → contrato perdido para competitor compliant.

**Correcao:** mover para postura proativa parcial + SOC 2 Type I ja agora.

---

### Anti-padrao cruzado B — Frameworks multiplos sem GRC platform

**Combinacao:**
- Frameworks: SOC 2 + ISO 27001 + setorial (HIPAA OR PCI)
- GRC framework: sem framework formal
- Manual evidence collection

**Por que e armadilha:** 200+ controls multi-framework manual = compliance team queimado + erro-prone + audit prep mode constante.

**Sintoma:** time gasta 30%+ do tempo em evidence collection.

**Correcao:** GRC platform obrigatoria em multi-framework. Drata/Vanta/Secureframe/Hyperproof.

---

### Anti-padrao cruzado C — DPO ausente em GDPR obrigatorio

**Combinacao:**
- Frameworks: GDPR
- DPO/CISO: nenhum formal OR CISO apenas
- Criterios GDPR Art. 37 atendidos (processing on large scale OR special categories OR public authority)

**Por que e armadilha:** violacao formal direta. Fine ate 4% global revenue + reputational damage.

**Sintoma:** primeira solicitacao Data Subject Right vira incidente regulatorio.

**Correcao:** DPO formal nomeado (interno OR externo as-a-service).

---

### Anti-padrao cruzado D — Cross-border sem SCC/BCR

**Combinacao:**
- Data residency: por mercado (UE em UE)
- Mas transferencia para US OR outros para processing
- Sem SCC OR BCR documented

**Por que e armadilha:** GDPR violation direta. Schrems II decision torna explicit que adequacy nao basta sem SCC.

**Correcao:** SCC obrigatorias com processors fora da UE. BCR para multinationals.

---

### Anti-padrao cruzado E — Audit log mutavel em healthcare/financial

**Combinacao:**
- Frameworks: HIPAA OR financial regulations
- Trilhas: logs de acoes sensiveis (mas mutavel)

**Por que e armadilha:** HIPAA + financial exigem tamper-evident. Audit failure direta.

**Sintoma:** auditor encontra evidencia de log modification.

**Correcao:** immutable logs com cryptographic signature obrigatorios.

---

### Anti-padrao cruzado F — RACI estatico em scale-up

**Combinacao:**
- Modelo RACI: RACI por bounded context (definido uma vez)
- Sem revisao periodica
- Time crescendo rapido (10+ contratacoes/quarter)

**Por que e armadilha:** pessoas mudam roles; RACI vira stale; ownership real diverge do documentado.

**Sintoma:** incidente + ninguem accountable real apesar de RACI documentar.

**Correcao:** revisao trimestral de RACI + DACI para decisoes que mudam frequente.

---

### Anti-padrao cruzado G — Access review anual em SOC 2 / ISO 27001

**Combinacao:**
- Frameworks: SOC 2 OR ISO 27001
- Access review: anual

**Por que e armadilha:** SOC 2 + ISO 27001 esperam quarterly access review. Annual = audit finding.

**Sintoma:** auditor reporta gap em access management control.

**Correcao:** trimestral baseline. Continuous via SCIM em maturity.

---

### Anti-padrao cruzado H — Three Lines sem independencia real

**Combinacao:**
- GRC framework: Three Lines of Defense
- Internal Audit (third line) reporta para CFO/CEO (functions que audita)

**Por que e armadilha:** independencia comprometida. Third line cosmetico.

**Correcao:** internal audit reporta para audit committee (board level) OR external service. Independencia real = principio fundamental IIA.

---

### Anti-padrao cruzado I — Policy + Standard + Procedure misturados

**Combinacao:**
- Politica de governance documentada
- Document confunde policy (intent) + standard (required impl) + procedure (steps)

**Por que e armadilha:** time nao sabe o que e exigencia vs guideline vs how-to. Compliance ambiguo.

**Correcao:** separar 3 niveis explicitamente. Policy = what + why; Standard = how (required); Procedure = step-by-step.

---

### Anti-padrao cruzado J — Compliance theater (frameworks declarados sem cultura)

**Combinacao:**
- Frameworks: SOC 2 + ISO 27001 declarados
- Postura compliance: declarada proativa
- Mas: audit log mutavel, RACI estatico, evidence ad-hoc, sem CCM

**Por que e armadilha:** auditor competente detecta. Brecha publica revela praticas inadequadas. Trust desabado.

**Sintoma:** SOC 2 compliant + brecha publica.

**Correcao:** cultura > checklist. Three Lines real + CCM + immutable logs + RACI revisado.

---

## Combinacoes intra-onda

### Conexao com lens-16-risks

**Eixo desta lente:** Frameworks aplicaveis.
**Eixo da lente irma (lens-16):** Risk quantification approach.

| Esta lente (Frameworks) | lens-16 (Risk quantification) | Coerencia | Racional |
|---------------------------|---------------------------------|-----------|----------|
| apenas LGPD/GDPR | qualitativo | recomendada | privacy regs nao exigem quantification rigorosa |
| + SOC 2 | semi-quantitativo (matrix) | recomendada | SOC 2 exige risk matrix documentada |
| + ISO 27001 | semi-quantitativo OR FAIR | recomendada | ISO 27001 exige risk treatment formal |
| + setoriais (FedRAMP, HIPAA) | FAIR quantification ($$$) | recomendada | regulados exigem rigor quantitativo |

---

### Conexao com lens-28-privacy

**Eixo desta lente:** Postura sobre data residency.
**Eixo da lente irma (lens-28):** Granularidade de consent.

| Esta lente (Data residency) | lens-28 (Consent) | Coerencia | Racional |
|-------------------------------|----------------------|-----------|----------|
| sem restricao | binario opt-in geral | aceitavel | consistencia minimum viavel |
| por mercado (UE em UE) | por categoria | recomendada | GDPR multi-jurisdiction + categories |
| + isolamento fisico | por finalidade + destinatario + tempo | recomendada | maturity matching para enterprise regulated |

---

## Premature detection

### Sinal A — Briefing sem mention de regulamentacao OR compliance

**Contexto detectavel:** briefing fala sobre produto sem tocar compliance / regulamentacao.

**Por que e prematuro:** lens-20 pode ser overkill em early-stage sem audiencia regulada.

**Sugestao:**
- `model_minimum`: aplicar LGPD/GDPR baseline apenas (se presence aplicavel).
- `deferred`: completar Lente 2 + Lente 28 primeiro.

---

### Sinal B — Briefing sem dados sensitive

**Contexto detectavel:** briefing sem PII, sem payment, sem credenciais.

**Por que e prematuro:** compliance pesada nao justificada.

**Sugestao:** Arquetipo A baseline minimum.

---

### Sinal C — Eixos do DAG da Onda 1 nao decididos

**Contexto detectavel:** `_dag.md` da Onda 1 ausente.

**Sugestao:** `deferred` (rodar `/dag 1`).

---

### Sinal D — Briefing menciona "enterprise" mas sem ICP definido

**Contexto detectavel:** briefing alvo enterprise mas sem firmographics.

**Por que e prematuro:** SOC 2 scope depende de ICP. Sem ICP, scope ambiguo.

**Sugestao:** completar lens-24 (Positioning) com ICP antes.

---

## Heuristicas de calibracao

- **Arquetipo manda em opcoes individuais.**

- **Combinacoes raras merecem suspeita.**

- **Framework escala = controles + RACI + CCM + audit trail proporcionais.** Sem isso, compliance theater.

- **Multi-jurisdiction sem isolamento e GDPR violation aguardando descoberta.**

- **DPO/CISO presence segue scale + jurisdiction + framework.** Toy startup nao precisa; multi-jurisdiction enterprise precisa de ambos + advisory board.

---

## Regras de combinacao invalida

### Regra invalida 1 — GDPR sem DPO em criterios obrigatorios

**Combinacao:**
- Frameworks: GDPR
- DPO/CISO: nenhum
- Criterios GDPR Art. 37 atendidos (processing on large scale OR special categories OR public authority)

**Por que e invalida:** GDPR Art. 37 violation formal.

**Acao:**
1. PAUSAR.
2. Opcoes: nomear DPO (interno OR DPO-as-a-service), OR confirmar que criterios nao se aplicam.

---

### Regra invalida 2 — Cross-border sem SCC/BCR/adequacy

**Combinacao:**
- Frameworks: GDPR
- Data residency: por mercado declarada
- Transferencia para US (sem adequacy decision pos-Schrems II) sem SCC OR BCR

**Por que e invalida:** GDPR violation direta. Fine potential 4% global revenue.

**Acao:**
1. PAUSAR.
2. Opcoes: SCC obrigatorias (recomendado) OR BCR para multinational OR confirmar adequacy decision aplicavel (raro).

---

### Regra invalida 3 — Healthcare/Financial sem immutable audit log

**Combinacao:**
- Frameworks: HIPAA OR PCI-DSS OR financial regs
- Trilhas: logs mutaveis OR sem assinatura criptografica

**Por que e invalida:** regulated domains exigem tamper-evident. Audit failure direta.

**Acao:**
1. PAUSAR.
2. Opcoes: immutable logs + cryptographic signature obrigatorios. Sem override leve.

---

### Regra universal — Reabertura silenciosa de DAG

Output da lente declarar opcao de eixo diferente da decidida no `_dag.md` SEM `append_log[]` = invalido.

---

## Referencias cruzadas

- **Taxonomy desta lente:** `_core/MODELING_PORTAL/core/lens-20-governance/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 20)
- **DAG agent:** `agents/modeling/decision-axes-gate.md`
- **Agente da lente:** `agents/modeling/wave-1/lens-20-governance.md`
- **Wave-reviewer:** `agents/quality/wave-reviewer.md`
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-20/axis-cross.md`
- **Framework historico (deprecated v1.13.0):** `_core/MODELING_FRAMEWORK/lentes/lens-20-governance.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial em v1.13.0. 5 arquetipos (A=Startup Reativa, B=Scale-Up Enterprise-Ready, C=Regulado Compliance-First, D=Multi-Jurisdiction Enterprise, E=Internal Tooling) + 10 anti-padroes cruzados + 2 conexoes intra-onda + 4 sinais premature detection + 5 heuristicas + 3 regras invalidas. Tabela de eixos: 8 originais expandidos + 5 eixos novos (Framework GRC, Modelo de controles, CCM, DPO+CISO presence, Politica de retention). |
