---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 16
lens_slug: "risks"
lens_name: "Modelagem de Riscos e Guardrails"
wave: 1
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 16: Modelagem de Riscos e Guardrails

**Tipo:** Documento canonico — impacto da combinacao dos eixos do DAG.
**Consumidor primario:** agente da lente (passo 4.6 — etapas 4 e 5 do passo).
**Consumidor secundario:** `decision-axes-gate` (pre-validacao opcional), `wave-reviewer` (categoria `lens_portal_compliance`).
**Companheiro:** `_core/MODELING_PORTAL/core/lens-16-risks/taxonomy.md`.

---

## Filosofia

Eixos do DAG da Lente 16 nao existem isoladamente — eles se compoem em combinacoes que sao **coerentes**, **aceitaveis**, **anti-padrao cruzado** OR **invalidas formais**. Este documento mapeia o espaco de combinacao em:

- Arquetipos canonicos (combinacoes recomendadas por contexto).
- Combinacoes de alto risco (anti-padroes cruzados especificos de Risks).
- Conexoes intra-onda com Governance (lens-20) e Privacy (lens-28).
- Sinais de premature detection.
- Regras de combinacao formalmente invalida.

**Fonte canonica das opcoes:** `_core/DECISION_AXES_BY_LENS.md` secao Lente 16.

---

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Threat modeling** | nao / STRIDE em fluxos criticos / STRIDE sistemico + abuse cases + misuse cases / threat modeling continuo com revisao a cada feature / PASTA OR OCTAVE em produtos enterprise (v1.13.0+) / continuo com revisao por feature |
| **Defense in depth** | validacao em uma camada / em duas camadas — cliente + servidor / em tres camadas — cliente + servidor + banco / completa — cliente + servidor + banco + policy engine + monitoramento / Zero Trust Architecture com mTLS + identity-aware proxy (v1.13.0+) / uma camada / cliente + servidor / + banco / + policy engine + monitoramento |
| **Postura sobre acoes irreversiveis** | sem distincao / confirmacao humana sempre / classificacao acao-a-acao com caps por tipo |
| **Guardrails de IA** | nao — agentes sem guardrails / caps de custo apenas / caps + allowlist de tools / completa — caps + allowlist + sandboxing + injection defense + output filters / OWASP LLM Top 10 baseline + AI Red Team continuo (v1.13.0+) / sem guardrails / + sandboxing + injection defense + output filters |
| **Politica de runbooks** | sem runbooks / runbooks como documentacao / runbooks testados em game days / runbooks como codigo com automacao parcial / como documentacao |
| **Modelo de aprovacao humana** | manual via processo / via fluxo no produto / via human-in-the-loop estruturado (liga com Lente 13) |
| **Categorizacao de risco** | informal / por severidade / por severidade + probabilidade / matriz de risco com tratamento por categoria / FAIR quantification ($$$) (v1.13.0+) / + probabilidade |
| **Threat modeling por superficie** | cada superficie tem mapa de ameacas (extensao, plugin, mobile, etc.) — liga com Lente 31 / mapa de ameacas por superficie (extensao, plugin, mobile) — liga com Lente 31 |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Framework de threat modeling predominante (v1.13.0+)** | sem framework formal / STRIDE / PASTA / OCTAVE / Trike / Attack Trees / mistura per fluxo |
| **Framework adversarial (v1.13.0+)** | nao / MITRE ATT&CK como knowledge base / Cyber Kill Chain (Lockheed) / MITRE ATLAS (AI) / multiplos |
| **Risk quantification approach (v1.13.0+)** | qualitativo (low/med/high/critical) / semi-quantitativo (probability × impact matrix) / FAIR quantitativo ($$$) / FMEA (RPN) / mistura |
| **Politica de chaos engineering (v1.13.0+)** | nao aplicavel / game days only (sem chaos production) / chaos staging / chaos production controlado (Netflix-style) |
| **Modelo de risk appetite (v1.13.0+)** | implicito (decisao ad-hoc) / declarado qualitativo / declarado + tolerance bands / quantified em $$ (FAIR-based) |
| **Red team strategy (v1.13.0+)** | sem red team / pentest anual checklist-driven / bug bounty publico / red team interno continuo / purple team / AI red team para AI-Native |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Startup Early-Stage (Security Minima Viavel)

**Contexto tipico:** produto novo, time pequeno, foco em PMF, sem dados sensitive massivos ainda.

**Combinacao base:**
- **Threat modeling:** STRIDE em fluxos criticos (auth + payment + PII).
- **Defense in depth:** duas camadas (cliente + servidor).
- **Acoes irreversiveis:** confirmacao humana sempre (simples).
- **AI guardrails:** caps de custo se ha IA (LLM).
- **Runbooks:** documentacao basica (sem game days).
- **Aprovacao humana:** manual via processo.
- **Categorizacao:** por severidade qualitativo.
- **Por superficie:** ignorado se 1-2 superficies.
- **Framework threat modeling:** STRIDE.
- **Adversarial:** OWASP Top 10 como checklist.
- **Risk quantification:** qualitativo.
- **Chaos:** nao aplicavel ainda.
- **Risk appetite:** implicito.
- **Red team:** sem red team / pentest one-shot pre-launch.

**Racional:** time pequeno nao consegue (nem precisa) maturity de Fortune 500. STRIDE em fluxos criticos + OWASP Top 10 cobre 80% do risco em early-stage.

**Trade-offs:**
- Risco residual aceito conscientemente.
- Migracao para arquetipo B/C exige investimento.

**Praticas recomendadas:**
- "STRIDE por fluxo critico em produtos cedo."
- "Multiplas camadas independentes."
- "Least privilege rigoroso."

**Quando desviar:** primeiro contrato enterprise OR dado sensitive massivo OR primeira auditoria → migrar para B; produto regulado → C.

---

### Arquetipo B — Scale-Up Mature (Security Estruturada)

**Contexto tipico:** PMF estabelecido, 100+ clientes, dados sensitive moderate, alguns contratos enterprise, primeiro SOC 2.

**Combinacao base:**
- **Threat modeling:** STRIDE sistemico + abuse cases + misuse cases.
- **Defense in depth:** tres camadas (cliente + servidor + banco) + policy engine emergente.
- **Acoes irreversiveis:** classificacao acao-a-acao com caps por tipo.
- **AI guardrails:** caps + allowlist de tools + output filters basicos.
- **Runbooks:** testados em game days quarterly.
- **Aprovacao humana:** via fluxo no produto + HITL para criticas.
- **Categorizacao:** por severidade + probabilidade.
- **Por superficie:** mapeamento per surface (web + API + mobile, se aplicavel).
- **Framework threat modeling:** STRIDE + Attack Trees para criticos.
- **Adversarial:** OWASP Top 10 + OWASP API + MITRE ATT&CK como knowledge base.
- **Risk quantification:** semi-quantitativo (probability × impact matrix).
- **Chaos:** game days only.
- **Risk appetite:** declarado qualitativo.
- **Red team:** pentest periodic (bi-annual) + bug bounty privado.

**Racional:** maturidade exige formalismo seletivo. STRIDE sistemico + risk matrix + pentest periodic atendem SOC 2 baseline.

**Trade-offs:**
- Custo de governance aumenta.
- Trade-off velocidade vs rigor.

**Praticas recomendadas:**
- "Threat Modeling Manifesto" como guia filosofico.
- "Abuse + misuse cases por feature."
- "Runbooks como codigo + tested periodicamente."
- "Blameless postmortem para cada incident."

**Quando desviar:** compliance pesada (HIPAA, PCI-DSS, ISO 27001) OR plataforma com altos volumes de dados sensitive → C; produto AI core → D.

---

### Arquetipo C — Produto Regulado / Mission-Critical (Security Formal)

**Contexto tipico:** dominio regulado (saude, financeiro, governo, infra critica). Compliance pesada. Auditoria externa formal.

**Combinacao base:**
- **Threat modeling:** threat modeling continuo com revisao a cada feature + PASTA OR OCTAVE.
- **Defense in depth:** completa (cliente + servidor + banco + policy engine + monitoring) + Zero Trust Architecture.
- **Acoes irreversiveis:** classificacao acao-a-acao com caps + separation of duties + dual control para criticas.
- **AI guardrails:** completa (caps + allowlist + sandboxing + injection defense + output filters) + AI red team continuo.
- **Runbooks:** runbooks como codigo com automacao parcial + game days quarterly + tabletops mensais.
- **Aprovacao humana:** HITL estruturado + dual control regulatorio.
- **Categorizacao:** matriz de risco com tratamento por categoria + FAIR para criticos.
- **Por superficie:** mapeamento sistematico per surface.
- **Framework threat modeling:** PASTA OR OCTAVE.
- **Adversarial:** MITRE ATT&CK + Cyber Kill Chain + (se AI) MITRE ATLAS.
- **Risk quantification:** FAIR quantitativo ($$$).
- **Chaos:** chaos staging + game days production (limited blast radius).
- **Risk appetite:** declarado + tolerance bands + auditado por compliance.
- **Red team:** red team interno continuo + bug bounty publico + AI red team se AI.

**Racional:** dominio regulado exige formalism maximo. Compliance + audit + safety culture viram primary. Custo justificado pelo dominio.

**Trade-offs:**
- Velocidade penalizada significativamente.
- Custo operacional alto.
- Ciclos de approval longos.

**Praticas recomendadas:**
- "PASTA OR OCTAVE em produtos enterprise/regulados."
- "Zero Trust em produtos modernos."
- "Bug bounty paga mais que pentest unico."

**Quando desviar:** raramente — produtos regulados nao saem de regulado.

---

### Arquetipo D — AI-Native Product (Security focada em IA)

**Contexto tipico:** produto onde IA e core (LLM, agentes autonomos, geracao automatizada). Risk landscape inclui dimensoes IA-especificas.

**Combinacao base:**
- **Threat modeling:** STRIDE sistemico + abuse cases especificos de AI (prompt injection, jailbreak, hallucination, excessive agency) + AI red team.
- **Defense in depth:** completa + camadas especificas AI (input filter + LLM + output filter + tool sandbox).
- **Acoes irreversiveis:** HITL obrigatorio para qualquer acao irreversivel disparada por agente AI.
- **AI guardrails:** completa (OWASP LLM Top 10 baseline + caps + allowlist + sandboxing + injection defense + output filters + Constitutional AI constraints).
- **Runbooks:** runbooks como codigo + game days incluindo AI failure modes + AI incident playbook.
- **Aprovacao humana:** HITL estruturado para irreversiveis + audit log per AI action.
- **Categorizacao:** matriz de risco incluindo AI-specific categories (hallucination impact, prompt injection blast radius).
- **Por superficie:** mapa per surface incluindo AI agent surfaces.
- **Framework threat modeling:** STRIDE + MITRE ATLAS (AI-specific).
- **Adversarial:** MITRE ATT&CK + MITRE ATLAS + OWASP LLM Top 10.
- **Risk quantification:** semi-quantitativo + cost cap quantitative ($/dia por agente).
- **Chaos:** game days incluindo AI failure modes (model degradation, vendor downtime).
- **Risk appetite:** declarado + tolerance bands + AI-specific (e.g., max hallucination rate).
- **Red team:** AI red team continuo + jailbreak + adversarial inputs + alignment failures.

**Racional:** AI introduz dimensions novas que outros arquetipos nao tem (cost runaway, hallucination, prompt injection, excessive agency, jailbreak). MITRE ATLAS e OWASP LLM sao essenciais.

**Trade-offs:**
- Volatilidade alta — vulnerabilidades AI evoluem mensalmente.
- AI red team exige expertise especifica.
- Cost caps obrigatorios para evitar runaway.

**Praticas recomendadas:**
- "OWASP LLM Top 10 como checklist baseline."
- "Caps de cost + iteration por agente + tenant."
- "HITL para acoes irreversiveis."
- "AI red team em produtos AI-Native."

**Quando desviar:** se AI virar acessorio (nao core), voltar A/B/C conforme contexto.

---

### Arquetipo E — Internal Tooling (Security Minima Pragmatica)

**Contexto tipico:** ferramenta interna corporativa. Usuarios internos confiaveis. Sem dados massive sensitive.

**Combinacao base:**
- **Threat modeling:** STRIDE leve em fluxos criticos (auth + payment se houver).
- **Defense in depth:** uma OR duas camadas.
- **Acoes irreversiveis:** confirmacao basica.
- **AI guardrails:** minimo se ha IA.
- **Runbooks:** documentacao basica.
- **Aprovacao humana:** manual via processo (pequena audiencia).
- **Categorizacao:** informal.
- **Por superficie:** nao aplicavel (1 superficie tipico).
- **Framework:** STRIDE.
- **Adversarial:** OWASP Top 10 baseline.
- **Risk quantification:** qualitativo.
- **Chaos:** nao aplicavel.
- **Risk appetite:** implicito.
- **Red team:** sem red team.

**Racional:** internal tooling com audiencia pequena tem threat model menor. Disciplina de security minima ainda necessaria mas formalism excessivo e overkill.

**Quando desviar:** se tooling virar producao OR ganhar audiencia externa → A/B.

---

### Hibrido

Operador pode declarar **hibrido**. Ex.: "Scale-Up Mature com componente AI-Native core" = B + D (combinacao base de B + AI guardrails completos de D). "Startup Early-Stage com dado regulado por mercado" = A + C parcial.

Registrar em `decisions[].portal_consultation.archetype_identified` com formato `"B+D"`.

---

## Anti-padroes cruzados

### Anti-padrao cruzado A — Defense in depth single layer

**Combinacao:**
- Defense in depth: validacao em uma camada (cliente OR servidor sozinho)
- Threat modeling: STRIDE em fluxos criticos OR sistemico

**Por que e armadilha:** threat model identifica risks; defense single layer nao mitiga. Bypass via curl em validation client-only.

**Sintoma:** pentest reporta multiple high-severity bypass trivial.

**Correcao:** minimum duas camadas (cliente + servidor) imediato; tres+ em produtos sensitive.

---

### Anti-padrao cruzado B — Agente IA sem caps

**Combinacao:**
- AI guardrails: nao OR caps de custo apenas
- Acoes irreversiveis: sem distincao OR confirmacao humana sempre (sem caps automaticos)

**Por que e armadilha:** runaway agent (loop infinito, prompt injection, excessive agency) consume budget rapidamente. Cost cap + iteration cap obrigatorios.

**Sintoma:** factura LLM 10x esperada em uma noite; agent calling tool desnecessariamente.

**Correcao:** OWASP LLM Top 10 baseline + caps + allowlist + sandboxing.

---

### Anti-padrao cruzado C — Runbook nunca testado

**Combinacao:**
- Politica runbooks: sem runbooks OR runbooks como documentacao
- Aprovacao humana: manual via processo

**Por que e armadilha:** documento nunca executado nao funciona no momento do incident. Em crise, ninguem lembra ou consegue seguir.

**Sintoma:** MTTR multiplas horas em incident simples porque time esta improvisando.

**Correcao:** runbooks testados em game days quarterly OR runbook-as-code com automacao parcial.

---

### Anti-padrao cruzado D — Zero Trust como marketing label

**Combinacao:**
- Defense in depth: "Zero Trust Architecture"
- Sem mTLS + identity-aware proxy + microsegmentation + per-transaction verification

**Por que e armadilha:** "Zero Trust" declarado sem implementacao tecnica e label. Time acredita ter security que nao tem.

**Sintoma:** internal network trust assumido; lateral movement trivial em pentest.

**Correcao:** implementar componentes tecnicos OR declarar honestamente "defense in depth tradicional".

---

### Anti-padrao cruzado E — Postmortem com blame

**Combinacao:**
- Politica runbooks: presente
- Cultura: postmortem com blame em pessoa especifica

**Por que e armadilha:** blame mata transparencia. Em proximos incidents, time esconde detalhes. Aprendizado organizacional zero.

**Sintoma:** incidents repetidos; root causes superficiais nos postmortems.

**Correcao:** Blameless postmortem cultural canonico SRE. Foco em system + process, nao individuo.

---

### Anti-padrao cruzado F — Compliance theater

**Combinacao:**
- Threat modeling: STRIDE checklist
- Red team: pentest anual checklist-driven
- Sem evidencia operacional de incident response real

**Por que e armadilha:** cumprir compliance superficial sem cultura de security. Em incident real, time despreparado.

**Sintoma:** SOC 2 compliant + brecha publica + revelacao de praticas inadequadas.

**Correcao:** bug bounty publico + AI red team continuo + game days + blameless postmortem.

---

### Anti-padrao cruzado G — AI guardrails incompletos em produto AI-Native

**Combinacao:**
- Arquetipo: D (AI-Native)
- AI guardrails: caps + allowlist apenas (sem sandboxing + injection defense + output filters)

**Por que e armadilha:** AI-Native expoe dimensions novas. Caps + allowlist cobrem cost + tools mas nao previnem prompt injection / jailbreak / output leakage. Vulnerable em superficies novas.

**Sintoma:** PII leak via LLM output; agent executando tools via prompt injection indirect.

**Correcao:** OWASP LLM Top 10 completo + AI red team continuo + Constitutional AI constraints.

---

### Anti-padrao cruzado H — Risk register estatico

**Combinacao:**
- Categorizacao de risco: matriz de risco com tratamento por categoria
- Risk register identificado uma vez no inicio + nunca atualizado

**Por que e armadilha:** risk landscape evolui; register estatico vira obsoleto. Compliance teorica.

**Sintoma:** risks identificados ha 2 anos + landscape mudou + register nao reflete.

**Correcao:** risk register vivo + revisao quarterly + ownership claro.

---

### Anti-padrao cruzado I — Categoria de risco informal em produto regulado

**Combinacao:**
- Arquetipo: C (Regulado / Mission-Critical)
- Categorizacao de risco: informal OR por severidade qualitativo apenas

**Por que e armadilha:** regulado exige rigor quantitativo OR semi-quantitativo. Categoria informal nao passa auditoria.

**Sintoma:** auditoria externa identifica gap de risk quantification.

**Correcao:** FAIR OR semi-quantitative matrix obrigatorio em regulado.

---

### Anti-padrao cruzado J — Chaos engineering sem game days

**Combinacao:**
- Politica chaos: chaos production controlado
- Politica runbooks: sem runbooks OR runbooks nunca testados

**Por que e armadilha:** chaos production sem runbooks testados = causar incident sem capacidade de responder. Time apanha em producao.

**Sintoma:** chaos experiment expose vulnerability + MTTR longo + customer impact.

**Correcao:** runbooks tested em game days ANTES de chaos production.

---

## Combinacoes intra-onda

### Conexao com lens-20-governance

**Eixo desta lente:** Categorizacao de risco.
**Eixo da lente irma (lens-20):** Frameworks compliance aplicaveis.

| Esta lente (Categorizacao) | lens-20 (Frameworks) | Coerencia | Racional |
|------------------------------|------------------------|-----------|----------|
| informal | apenas LGPD/GDPR | aceitavel | privacy regs nao exigem quantification rigorosa de risk |
| por severidade + probabilidade | + SOC 2 | recomendada | SOC 2 exige risk matrix documentada |
| matriz de risco com tratamento | + ISO 27001 | recomendada | ISO 27001 exige risk treatment formal |
| FAIR quantification ($$$) | + certificacoes especificas (FedRAMP, etc.) | recomendada | govt + enterprise exigem quantification financeira |

---

### Conexao com lens-28-privacy

**Eixo desta lente:** Threat modeling.
**Eixo da lente irma (lens-28):** Granularidade de consent.

| Esta lente (Threat modeling) | lens-28 (Consent) | Coerencia | Racional |
|--------------------------------|----------------------|-----------|----------|
| nao | binario opt-in geral | anti-padrao | privacy sem threat modeling = high risk PII leak |
| STRIDE em fluxos criticos | por categoria | recomendada | STRIDE Information Disclosure cobre PII threats |
| STRIDE sistemico + abuse cases | por finalidade | recomendada | abuse cases incluem misuse de PII em finalidades nao-consentidas |
| threat modeling continuo | por finalidade + destinatario + tempo | recomendada | maturity matching |

---

## Premature detection

### Sinal A — Briefing sem mention de threats / risks

**Contexto detectavel:** briefing fala sobre produto + features mas nao toca em security / risks.

**Por que e prematuro:** lente de Risks pode ser irrelevante em early discovery se threat surface e minima. Modelar antes de assets identificados produz STRIDE vazio.

**Sugestao:**
- `model_minimum`: aplicar STRIDE em auth + payment + PII (se houver) apenas.
- `deferred`: completar Lente 2 (Requirements) com NFRs de security primeiro.

---

### Sinal B — Briefing menciona "AI" mas sem AI core

**Contexto detectavel:** briefing menciona ferramenta IA opcional, sem produto AI-Native.

**Por que e prematuro:** AI guardrails completos sao overkill se IA e acessorio.

**Sugestao:** `model_minimum` — caps + allowlist basico apenas. Arquetipo D nao se aplica.

---

### Sinal C — Briefing sem dados sensitive identificados

**Contexto detectavel:** briefing sem PII, sem payment, sem credenciais.

**Por que e prematuro:** threat surface limitada. Modelagem pesada nao justificada.

**Sugestao:** Arquetipo A — security minima viavel. STRIDE so em auth.

---

### Sinal D — Eixos do DAG da Onda 1 nao decididos

**Contexto detectavel:** `_dag.md` da Onda 1 ausente OR eixos desta lente com `decided_at: null`.

**Sugestao:** `deferred` (bloqueante — rodar `/dag 1` primeiro).

---

## Heuristicas de calibracao

- **Arquetipo manda em opcoes individuais.** Em duvida, perguntar "qual arquetipo este produto e?".

- **Combinacoes raras merecem suspeita.** Combinacao fora de arquetipos canonicos = `requires_human_validation`.

- **Threat surface dimensiona maturity.** Sem PII / payment / multi-tenant / regulamentacao → A. Com qualquer um → minimum B. Multiplos + regulado → C.

- **AI-Native exige AI guardrails completos.** Sem isso, dimensao AI nao e mitigada.

- **Compliance theater e pior que admitir gap.** Pretender ter security que nao tem cria false confidence.

---

## Regras de combinacao invalida

### Regra invalida 1 — Arquetipo C sem threat modeling continuo

**Combinacao:**
- Arquetipo: C (Regulado / Mission-Critical)
- Threat modeling: nao OR STRIDE em fluxos criticos apenas

**Por que e invalida:** dominios regulados exigem threat modeling sistemico + continuo. Sem isso, compliance theater.

**Acao:**
1. PAUSAR.
2. Opcoes: threat modeling continuo + PASTA/OCTAVE (recomendado), OR confirmar arquetipo (talvez B suffices).

---

### Regra invalida 2 — Arquetipo D sem OWASP LLM Top 10

**Combinacao:**
- Arquetipo: D (AI-Native)
- AI guardrails: caps de custo apenas OR caps + allowlist apenas

**Por que e invalida:** AI-Native expose dimensions especificas. Caps + allowlist nao cobrem prompt injection / output leakage / excessive agency.

**Acao:**
1. PAUSAR.
2. Opcoes: completar OWASP LLM Top 10 baseline (recomendado), OR confirmar AI nao e core (talvez B com componente AI).

---

### Regra invalida 3 — Chaos production sem runbooks testados

**Combinacao:**
- Politica chaos: chaos production controlado
- Politica runbooks: sem runbooks OR runbooks como documentacao (sem game days)

**Por que e invalida:** chaos production cria incident; runbooks nao testados nao respondem.

**Acao:**
1. PAUSAR.
2. Opcoes: runbooks testados em game days primeiro (recomendado), OR limitar a chaos staging apenas.

---

### Regra universal — Reabertura silenciosa de DAG

Output da lente declarar opcao de eixo diferente da decidida no `_dag.md` SEM `append_log[]` correspondente = invalido.

---

## Referencias cruzadas

- **Taxonomy desta lente:** `_core/MODELING_PORTAL/core/lens-16-risks/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 16)
- **DAG agent:** `agents/modeling/decision-axes-gate.md`
- **Agente da lente:** `agents/modeling/wave-1/lens-16-risks.md`
- **Wave-reviewer:** `agents/quality/wave-reviewer.md`
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-16/axis-cross.md`
- **Framework historico (deprecated v1.13.0):** `_core/MODELING_FRAMEWORK/lentes/lens-16-risks.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial em v1.13.0. 5 arquetipos (A=Startup Minima Viavel, B=Scale-Up Estruturada, C=Regulado Formal, D=AI-Native, E=Internal Tooling) + 10 anti-padroes cruzados + 2 conexoes intra-onda + 4 sinais premature detection + 5 heuristicas de combinacao + 3 regras invalidas. Tabela de eixos: 8 originais expandidos + 6 eixos novos (Framework de threat modeling, Framework adversarial, Risk quantification approach, Politica de chaos engineering, Modelo de risk appetite, Red team strategy). |
