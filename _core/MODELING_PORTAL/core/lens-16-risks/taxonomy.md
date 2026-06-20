---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 16
lens_slug: "risks"
lens_name: "Modelagem de Riscos e Guardrails"
wave: 1
portal_version: "1.0.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 16: Modelagem de Riscos e Guardrails

**Tipo:** Documento canonico de lente — vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente.
**Consumidor primario:** agente `lens-16-risks` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer` (categoria `lens_portal_compliance`), `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-16-risks/axis-cross.md`.

---

## Filosofia

Esta lente modela **o que pode dar errado, como prevenir, detectar e responder**. Risco e dimensao inerente de qualquer sistema; modelar riscos explicitamente transforma incertezas latentes em controles auditaveis. Sistemas sem modelagem de risco operam por sorte ate o primeiro incidente caro.

**Distincao fundamental vs Lente 20 (Governance):** Lente 16 modela **ameacas tecnicas + comportamentais** (STRIDE, abuse cases, AI guardrails, runbooks). Lente 20 modela **compliance + frameworks regulatorios + RACI + auditoria** (LGPD, GDPR, SOC 2). As duas se complementam — Risks gera controles tecnicos; Governance certifica que controles atendem frameworks externos.

**Posicao na Pipeline:**
- **Onda:** 1 (Restricoes Externas — limites impostos antes da modelagem semantica)
- **Predecessoras:** Lente 28 (Privacy), Lente 20 (Governance)
- **Sucessoras:** todas as lentes downstream consomem guardrails como restricao
- **Fase 2 pos-Stack Gate:** Sim — tecnologias concretas mudam ameacas especificas

---

## Metodos e frameworks aplicaveis

### Threat modeling — frameworks fundacionais

- **STRIDE (Microsoft).** Spoofing / Tampering / Repudiation / Information Disclosure / Denial of Service / Elevation of Privilege. Categorias canonicas aplicadas por componente OR fluxo. Vocabulario universal de threat modeling.
- **PASTA (Process for Attack Simulation and Threat Analysis).** 7 etapas: define objectives + define technical scope + decompose app + analyze threats + vulnerability analysis + attack analysis + risk analysis. Aplica em produtos enterprise / regulados.
- **Trike.** Threat modeling com foco em **risk-based** vs threat-based. Aplica em ambientes onde risk appetite e formalizado.
- **OCTAVE (Operationally Critical Threat, Asset, Vulnerability Evaluation) — Carnegie Mellon.** Org-level threat modeling. Aplica em enterprise com multiple business units.
- **Attack Trees (Bruce Schneier).** Decomposicao arvore de ataques desde goal raiz ate steps especificos. Aplica como ferramenta de exploration estruturada.
- **Threat Modeling Manifesto (2020 — Shostack et al).** Principios canonicos modernos — value statements + principles + patterns + anti-patterns. Aplica como guia filosofico.

### Frameworks de risk management

- **ISO 31000 (Risk Management — Principles and Guidelines).** Framework geral internacional — context + assessment (identification + analysis + evaluation) + treatment + monitoring + communication. Aplica como structure de program organizacional.
- **ISO 27005 (Information Security Risk Management).** Aplicacao especifica de ISO 31000 a security. Aplica em SOC 2 / ISO 27001 environments.
- **NIST Risk Management Framework (RMF) — SP 800-37.** 7-step process: prepare + categorize + select + implement + assess + authorize + monitor. Aplica em US federal + contracts gov.
- **NIST Cybersecurity Framework (CSF).** Identify / Protect / Detect / Respond / Recover. Aplica como function-based framework — mais acessivel que RMF.
- **FAIR (Factor Analysis of Information Risk).** Quantificacao de risco em $$ — Loss Event Frequency × Loss Magnitude. Aplica em risk appetite quantitativo enterprise.

### Adversarial frameworks (ataque)

- **MITRE ATT&CK.** Knowledge base de tactics, techniques, procedures (TTPs) de adversaries reais. 14 tactics + ~600 techniques. Aplica como linguagem comum + checklist de defense. Cross-domain: Enterprise / Mobile / ICS / Cloud / Container.
- **Cyber Kill Chain (Lockheed Martin).** 7 estagios: Reconnaissance / Weaponization / Delivery / Exploitation / Installation / Command & Control / Actions on Objectives. Aplica em SOC + incident response design.
- **MITRE D3FEND.** Counterpart de ATT&CK — defensive techniques. Aplica em planejamento de controles.

### Standards de aplicacao

- **OWASP Top 10 (Web Application Security).** Top 10 vulnerabilidades web atualizado periodicamente. Aplica como checklist baseline em web apps.
- **OWASP API Security Top 10.** Top 10 vulnerabilidades de APIs (Broken Object Level Authorization, Broken Authentication, etc.). Aplica em backend APIs.
- **OWASP ASVS (Application Security Verification Standard).** Standard com 3 niveis (basic / standard / advanced) de controles verificaveis. Aplica como gate de release.
- **OWASP SAMM (Software Assurance Maturity Model).** Maturity model de pratica de security ao longo do SDLC. Aplica como roadmap.

### Frameworks especificos de IA

- **OWASP Top 10 for LLM Applications (LLM01-LLM10).** LLM01 Prompt Injection / LLM02 Insecure Output Handling / LLM03 Training Data Poisoning / LLM04 Model Denial of Service / LLM05 Supply Chain / LLM06 Sensitive Information Disclosure / LLM07 Insecure Plugin Design / LLM08 Excessive Agency / LLM09 Overreliance / LLM10 Model Theft. Aplica como checklist em produtos AI-Native.
- **NIST AI Risk Management Framework (AI RMF 1.0).** Govern / Map / Measure / Manage. Aplica em produtos AI servindo dominio regulado.
- **MITRE ATLAS (Adversarial Threat Landscape for AI Systems).** ATT&CK-like para AI/ML systems. Aplica como adversarial framework AI.
- **Constitutional AI (Anthropic).** Frameworks de constraints declarativos para LLM agents. Aplica em design de agentes.
- **Microsoft Responsible AI Standard.** Framework operacional de responsibility em IA. Aplica em produtos enterprise.

### Frameworks de safety engineering classico

- **FMEA (Failure Mode and Effects Analysis).** Identificacao de failure modes + severity × occurrence × detection = RPN (Risk Priority Number). Aplica em sistemas mission-critical / automotive / medical.
- **HAZOP (Hazard and Operability Study).** Guideword-based analysis em processos. Aplica em ICS / chemical / aerospace.
- **FTA (Fault Tree Analysis).** Arvore top-down de falhas desde event raiz ate root causes. Cross-domain com Attack Trees.
- **Bowtie Analysis.** Visual: causes (esquerda) → hazardous event (centro) → consequences (direita), com preventive + mitigating barriers. Aplica em safety-critical communication com non-tech stakeholders.

### Arquiteturas de defense

- **Defense in Depth (NSA / classico).** Multiplas camadas de controle — falha de uma camada nao compromete o sistema. Aplica como principio universal.
- **Zero Trust Architecture (NIST SP 800-207).** "Never trust, always verify" — assume breach + verify each transaction. Aplica em modern enterprise security.
- **Principle of Least Privilege (Saltzer & Schroeder, 1975).** Cada entidade tem so privileges minimos necessarios. Aplica em IAM + ACL + RBAC.
- **Separation of Duties.** Acao critica exige multiple actors distintos. Aplica em financial / regulated workflows.

### Operacional — response + recovery

- **Incident Response Lifecycle (NIST SP 800-61).** Preparation / Detection & Analysis / Containment / Eradication / Recovery / Post-Incident Activity. Aplica como protocol canonico.
- **Postmortem (Google SRE Workbook).** Blameless postmortem com timeline + root causes + lessons learned + action items. Aplica apos incidentes.
- **Five Whys (Toyota).** Tecnica de root cause analysis por iteracao de "por que?". Aplica em postmortems + retrospectives.
- **Runbook / Playbook.** Documento executavel de resposta a cenarios conhecidos. Runbook = procedural; Playbook = strategic. Aplica em SOC + on-call.
- **Tabletop Exercise.** Discussion-based simulation de incidente. Aplica como training low-cost.
- **Game Day (Netflix / Chaos Engineering).** Live simulation de falha em producao com observers. Aplica como teste de runbooks.
- **Chaos Engineering (Netflix Principles).** Injecao deliberada de falhas em producao para testar resilience. Aplica em sistemas distribuidos maduros. Cross-reference lens-22-systems.
- **Premortem (Gary Klein).** Imaginar falha futura + identificar causas antes de comprometer. Aplica antes de release / arquitetura mudanca.

### Red / Blue / Purple Team

- **Red Team.** Time ofensivo que simula adversary. Aplica em testing de defenses.
- **Blue Team.** Time defensivo que opera SOC + incident response.
- **Purple Team.** Hybrid — Red + Blue colaborando em real-time para aprendizado mutuo.
- **AI Red Team (Anthropic / OpenAI / Microsoft AI Red Team).** Especifico para AI — jailbreak + adversarial inputs + alignment failures. Aplica em produtos AI-Native.

---

## Vocabulario canonico (ubiquitous language da lente)

### Conceitos base de risco

- **Threat** — potencial causa de incidente. Distinto de **Vulnerability** (fraqueza do sistema) e **Risk** (probabilidade × impacto de threat explorar vulnerability).
- **Vulnerability** — fraqueza explorable. Pode ser tecnica (CVE), de design, de processo, de pessoa.
- **Asset** — recurso a proteger (data, system, service, reputation, money). Threat modeling comeca por mapear assets.
- **Threat Actor** — entidade que pode realizar threat. Categorias: insider (intentional/unintentional), outsider (script kiddie / cybercriminal / nation-state / hacktivist).
- **Threat Vector / Attack Vector** — caminho que threat actor usa para chegar ao asset.
- **Attack Surface** — superficie exposta a ataque (endpoints, APIs, UI surfaces, third-party integrations).
- **Risk** — probabilidade × impacto de threat materializar. Tipicamente Inherent (sem controles) e Residual (apos controles).
- **Inherent Risk** — risk sem controles aplicados.
- **Residual Risk** — risk apos controles aplicados.
- **Risk Appetite** — quanto risk a organizacao aceita conscientemente. Declarado em policy.
- **Risk Tolerance** — variacao aceitavel em torno do appetite.
- **Risk Treatment** — opcoes de tratamento: Accept / Mitigate / Transfer / Avoid (canonico ISO 31000).

### Threat modeling — STRIDE

- **STRIDE** — acronimo de 6 threat categories da Microsoft. Cada letra:
- **Spoofing** — autenticacao falsa (fingir ser outro user/system).
- **Tampering** — modificacao nao autorizada de data/code.
- **Repudiation** — negar acao executada (lack of audit trail).
- **Information Disclosure** — vazamento de data confidencial.
- **Denial of Service (DoS)** — tornar service indisponivel.
- **Elevation of Privilege** — ganhar privileges alem do autorizado.
- **Abuse Case** — como ator malicioso subverte fluxo legitimo. Complementa user cases.
- **Misuse Case** — como user legitimo causa dano por engano OR sobrecarga.

### Arquitetura de defense

- **Defense in Depth** — multiplas camadas de controle. Cada camada independente da outra.
- **Zero Trust** — "never trust, always verify". Cada transacao validada.
- **Least Privilege** — minimum privileges necessarios. Aplica a users + services + processes.
- **Separation of Duties (SoD)** — acoes criticas exigem actors distintos.
- **Allowlist** (canonico moderno, antes "whitelist") — lista do que e permitido; default deny.
- **Denylist** (canonico moderno, antes "blacklist") — lista do que e bloqueado; default allow.
- **Kill Switch** — mecanismo de emergencia para desligar sistema/feature rapidamente.
- **Circuit Breaker** — pattern que abre quando downstream falha (cross-reference lens-17).

### Controles operacionais

- **Cap** — limite de consumo (cost, iteration, rate, frequency). Disparado para prevenir runaway.
- **Rate Limit** — cap em frequencia de requests.
- **Cost Cap** — cap em gasto (especialmente LLM / SMS / geocoding / outros pay-per-use).
- **Iteration Cap** — cap em loops (especialmente AI agents).
- **Frequency Window** — janela de tempo em que cap aplica.
- **Guardrail** — controle que previne comportamento indevido. Pode ser hard (block) OR soft (warn + log).

### IA-specific

- **Prompt Injection** — manipulacao maliciosa de prompt para subverter intent. Tipos: **Direct** (atacante envia prompt diretamente) e **Indirect** (atacante planta payload em dados que LLM consume — webpages, emails, docs).
- **Jailbreak** — tecnica para fazer LLM bypass guardrails. Subconjunto de prompt injection.
- **Hallucination** — output factualmente incorreto gerado por LLM. Tratado como risk de overreliance (OWASP LLM09).
- **Excessive Agency** — LLM com permissions/tools alem do necessario (OWASP LLM08).
- **Output Filter** — controle no output do LLM (PII redaction, tox filter, prompt injection detection).
- **Allowlist de Tools** — agente AI tem acesso so a subset de tools, nao catalogo inteiro.
- **Sandboxing de Codigo Gerado** — execucao de codigo gerado por LLM em ambiente isolado.
- **HITL (Human-in-the-Loop)** — humano no fluxo para aprovacao de acoes irreversiveis. Cross-reference lens-13-orchestration.

### Acoes e reversibilidade

- **Reversible Action** — pode ser undone (read, summarize, suggest). Automation com supervisao leve.
- **Irreversible Action** — nao pode ser undone (send email to customer, charge payment, publish content, call paid API, delete data). Exige confirmation OR caps.
- **Idempotent Action** — pode ser executed multiple times com mesmo resultado.

### Operacional — response

- **Incident** — evento adverso com impacto a CIA triad (Confidentiality, Integrity, Availability) OR business.
- **MTTD (Mean Time to Detection)** — tempo medio para detectar incident.
- **MTTR (Mean Time to Recovery / Resolution)** — tempo medio para recuperar.
- **Blast Radius** — escopo afetado por incident. Cross-reference lens-14.
- **Postmortem** — analise post-incident.
- **Blameless Postmortem** — postmortem que foca em system + process, nao blame em pessoa. Cultural canonico SRE.
- **Runbook** — procedure documentada para responder a cenario conhecido.
- **Playbook** — strategic guide cobrindo multiple scenarios.
- **Tabletop Exercise** — discussion-based simulation.
- **Game Day** — live simulation em ambiente real.
- **Chaos Experiment** — injecao deliberada de falha. Vocabulario Netflix.

### Quantificacao

- **FAIR Framework** — quantificacao financeira de risk.
- **Loss Event Frequency (LEF) × Loss Magnitude (LM)** — formula FAIR.
- **RPN (Risk Priority Number)** — Severity × Occurrence × Detection — vocabulario FMEA.
- **Qualitative Risk Matrix** — Probability × Impact em escala (low/medium/high/critical).
- **CVSS (Common Vulnerability Scoring System)** — score 0-10 para CVE-level vulnerabilities.

### Frameworks adversariais

- **TTP (Tactics, Techniques, Procedures)** — vocabulario MITRE ATT&CK.
- **Tactic** — objetivo do adversary (initial access, persistence, exfiltration).
- **Technique** — como tactic e alcancada.
- **Procedure** — implementacao especifica de technique.
- **Kill Chain Stage** — vocabulario Lockheed Martin Cyber Kill Chain.

### Red / Blue / Purple

- **Red Team** — time ofensivo.
- **Blue Team** — time defensivo / SOC.
- **Purple Team** — hybrid colaborativo.
- **AI Red Team** — especifico para AI.

---

## Praticas recomendadas

### Threat modeling

- **STRIDE por fluxo critico em produtos cedo.** Aplicar STRIDE em fluxos onde Confidentiality / Integrity / Availability importam. Catalogar threats + mitigations. Iterar em cada release significativa.
- **PASTA OR OCTAVE em produtos enterprise/regulados.** Frameworks mais pesados quando compliance exige formalismo.
- **Threat Modeling Manifesto** como guia filosofico cross-framework.
- **Abuse + Misuse cases por feature.** Para cada user case, escrever abuse case (intentional malicious) + misuse case (unintentional damage).
- **Attack Trees para explorar profundo.** Para asset critico, decomposicao top-down de attack goal.

### Defense in depth

- **Multiplas camadas independentes.** Validation no client + server + db + policy engine + monitoring. Falha de uma nao compromete sistema.
- **Zero Trust em produtos modernos.** "Never trust, always verify" — cada request autenticada + autorizada.
- **Least privilege rigoroso.** Default deny. Privileges concedidos explicitamente + revisados periodicamente.

### IA guardrails

- **OWASP LLM Top 10 como checklist baseline.** Cada item avaliado em design + implementacao.
- **Caps de cost + iteration por agente + tenant.** Sem isso, runaway = incidente.
- **Allowlist de tools por agente.** Agente nao tem acesso a catalogo inteiro.
- **Prompt injection defense em pre-processamento.** Inputs de terceiros (web, email, docs) tratados como untrusted.
- **Output filters: PII redaction + tox filter + injection detection.**
- **HITL para acoes irreversiveis.** Confirmation OR human review para send email, charge, publish, delete.
- **Sandboxing de codigo gerado.** Execucao em ambiente isolado.

### Operacional

- **Runbooks como codigo + tested periodicamente.** Sem teste, runbook vira documentacao morta no momento do incident.
- **Game days quarterly.** Simulation periodic.
- **Tabletop exercises monthly.** Low-cost training.
- **Blameless postmortem para cada incident.** Cultural canonico SRE.
- **Five Whys em postmortem.** Root cause real, nao symptom.
- **Premortem antes de major release / arquitetura mudanca.** Imaginar falha + identificar causas.

### Quantificacao + governance

- **Risk appetite + tolerance declarados em policy.** Sem isso, decisoes ad-hoc.
- **Risk register vivo.** Mapeamento de risks identificados + treatment + owner.
- **Triage por probability × impact OR FAIR quantification em enterprise.**

### Red teaming

- **Red team interno OR contratado periodicamente.** Penetration testing + bug bounty.
- **AI red team em produtos AI-Native.** Jailbreak + adversarial inputs + alignment failures.
- **Purple team em organizations maduras.** Red + Blue colaborando em real-time.

---

## Anti-padroes

### Threat modeling

- **Threat modeling como evento, nao habit.** STRIDE workshop unico no inicio + nunca mais. Threats evoluem; modeling tambem.
- **Threat modeling sem catalogar mitigations.** Threats listados sem acoes = exercicio teorico.
- **STRIDE de white paper sem contexto.** STRIDE aplicado abstratamente sem fluxo concreto = checklist vazio.

### Defense in depth

- **Single layer defense.** Validation so no client (bypassable via curl). Sintoma: bypass trivial em pentest.
- **Defense in breadth, nao depth.** Muitas camadas similares (5 firewalls) vs camadas diferentes (firewall + IAM + WAF + monitoring + IDS). Camadas precisam ser **independentes**.
- **Zero Trust como marketing label.** Declarar Zero Trust sem mTLS + identity-aware proxy + microsegmentation = label vazio.

### IA guardrails

- **Agentes IA sem caps.** Runaway = incidente. Cost cap + iteration cap obrigatorios.
- **Tools allowlist ausente.** Agente com acesso a catalogo inteiro = excessive agency (OWASP LLM08).
- **Output sem filter em LLM.** PII leak via response = compliance violation.
- **Prompt injection ignorada.** Indirect prompt injection via webpages/emails/docs = vetor moderno.
- **HITL bypass em acoes irreversiveis.** Agente envia email/charge/publish sem confirmation = incidente caro.

### Operacional

- **Runbook como documentacao morta.** Nunca executado = nao funciona no momento do incident.
- **Postmortem com blame.** Cultura blame = pessoas escondem incidents. Anti-padrao SRE classico.
- **Sem premortem antes de release critico.** Surpresa em producao previsivel.

### Quantificacao

- **Risk appetite implicito.** Decisoes ad-hoc + inconsistentes.
- **Risk register estatico.** Identificado uma vez, nunca atualizado = obsoleto rapido.

### Acoes

- **Sem distincao reversible vs irreversible.** Tudo automation OR tudo manual approval = ineficiencia OR risco.
- **Cap sem alarme.** Cap dispara mas ninguem sabe = silencioso.

### Red teaming

- **Pentest anual checklist-driven.** Cumpre compliance + nao testa real adversary.
- **AI sem red team em produto AI-Native.** Vulnerabilidades obvias em producao.

---

## Gatilhos de deteccao

### Modalidade explicita (palavras-chave no briefing)

- **Threat modeling:** "threat model", "STRIDE", "PASTA", "OCTAVE", "Trike", "attack tree", "abuse case", "misuse case", "ATT&CK", "MITRE", "kill chain", "OWASP".
- **Risk:** "risk appetite", "risk tolerance", "risk register", "FAIR", "ISO 31000", "NIST RMF", "FMEA", "HAZOP", "bowtie".
- **Defense:** "defense in depth", "zero trust", "least privilege", "separation of duties", "allowlist", "denylist", "kill switch", "circuit breaker".
- **IA:** "prompt injection", "jailbreak", "hallucination", "excessive agency", "OWASP LLM", "AI red team", "ATLAS", "constitutional AI", "AI guardrails", "AI safety".
- **Operacional:** "runbook", "playbook", "tabletop", "game day", "chaos engineering", "postmortem", "blameless", "five whys", "MTTR", "MTTD", "incident response".
- **Red/Blue:** "red team", "blue team", "purple team", "pentest", "bug bounty".

### Modalidade implicita (padroes semanticos)

- **Briefing menciona "dados sensiveis" / "PII" / "credenciais":** STRIDE Information Disclosure + threat modeling formal + Privacy (cross lens-28).
- **Briefing menciona "agentes IA" / "LLM" / "autonomy":** OWASP LLM Top 10 + AI guardrails + HITL para irreversiveis.
- **Briefing menciona "rollback" / "desfazer":** distincao reversible vs irreversible + idempotent actions.
- **Briefing menciona "compliance" / "auditoria":** ISO 31000 / NIST RMF + risk register + rastreabilidade.
- **Briefing menciona "ataque" / "adversario" / "seguranca":** threat modeling formal + Red/Blue team + defense in depth.
- **Briefing menciona "downtime" / "disponibilidade" / "SLA":** STRIDE DoS + chaos engineering + runbooks + MTTR target.
- **Briefing menciona "alto custo" / "gastos imprevisiveis" (especialmente LLM):** cost caps + kill switch + budget alerts.

---

## Heuristicas finais

### Threat modeling

- **Threats evoluem; modeling tambem.** STRIDE periodic > STRIDE unico inicial. Each new feature OR major change reabre threat model.
- **Catalogo de threats sem mitigations e ficcao.** Cada threat com mitigation explicit OR aceito como residual com racional.
- **Abuse + misuse cases sao baseline.** Para cada user case.

### Defense

- **Defense in depth >>> defense in breadth.** Multiplas camadas independentes > muitas camadas redundantes.
- **Zero Trust e mindset, nao produto.** Substituir "trust internal network" por "verify each transaction".
- **Least privilege exige revisao periodica.** Privileges acumulam ao longo do tempo (privilege creep).

### IA

- **Agentes IA sem caps sao incidente esperado.** Cost cap + iteration cap obrigatorios. Override exige racional MUITO forte.
- **OWASP LLM Top 10 e baseline minimo em produto AI-Native.** Below = unprofessional.
- **Prompt injection indirect (via dados de terceiros) e o novo vetor.** Inputs de webpages/emails/docs sao untrusted.
- **HITL para irreversiveis e nao-negociavel.** Send email / charge / publish / delete sem confirmation = incidente caro previsivel.

### Operacional

- **Runbook nunca testado nao existe.** Game days + tabletops mantem runbook vivo.
- **Postmortem com blame mata aprendizado.** Blameless > blame, sempre.
- **MTTR > MTTP (Mean Time to Prevention).** Prevencao 100% impossivel; resposta rapida e o que importa.

### Risk appetite

- **Risk appetite implicito = decisoes inconsistentes.** Declarar formalmente.
- **Residual risk > 0 sempre.** Aceitar conscientemente OR mitigar mais. Pretender zero risk e self-deception.

### Cultura

- **Cultura de seguranca > tooling de seguranca.** Tooling sem cultura vira theater. Cultura sem tooling e fraca.
- **Bug bounty paga mais que pentest unico.** Continuous testing > snapshot annual.

---

## Conexao com lentes irmas (F1)

### Lentes que alimentam esta (upstream)

- **Lente 28 — Privacy.** Privacy threats (PII leak, consent violation) entram em threat model. **Termos compartilhados:** PII, Information Disclosure (STRIDE).
- **Lente 20 — Governance.** Compliance frameworks (LGPD, GDPR, SOC 2) definem controles obrigatorios. **Termos compartilhados:** Risk register, Audit trail.

### Lentes que esta alimenta (downstream)

- **Lente 13 — Orchestration.** HITL para acoes irreversiveis materializa em workflow steps. **Termos compartilhados:** HITL, Approval gate.
- **Lente 17 — Observability.** MTTD + MTTR + alarmes derivam de threat model. **Termos compartilhados:** MTTD, MTTR, Incident, SLI/SLO/SLA.
- **Lente 22 — Systems.** Chaos engineering + blast radius modelados sistemicamente. **Termos compartilhados:** Chaos Experiment, Blast Radius, Resilience.
- **Lente 21 — Harness (AI).** AI guardrails materializam em harness/agent design. **Termos compartilhados:** Guardrail, Output Filter, Allowlist, Sandbox.
- **Lente 23 — Platform.** Zero Trust + least privilege materializam em IAM + network policy. **Termos compartilhados:** Zero Trust, Least Privilege, IAM.
- **Lente 31 — Surfaces.** Cada superficie tem threat map proprio (extension via prompt injection de pagina; mobile via reverse engineering). **Termos compartilhados:** Attack Surface, Threat Vector per surface.

### Lentes irmas intra-onda (Onda 1)

- **Lente 20 — Governance** (`lens-20-governance`)
- **Lente 28 — Privacy** (`lens-28-privacy`)

### Vocabulario compartilhado

- **Risk / Threat / Vulnerability** — aparece em lens-16 (canonico), lens-20 (risk register de compliance), lens-28 (privacy risk via DPIA). Convencao: canonico aqui; aplicacao em lens-20/lens-28.
- **HITL** — aparece em lens-16 (guardrail para irreversiveis), lens-13 (workflow step), lens-21 (agent design AI). Convencao: declarado aqui; materializa em lens-13/lens-21.
- **MTTR / MTTD / Incident** — aparece em lens-16 (incident response), lens-17 (observability operationalization). Convencao: declarado aqui; instrumentado em lens-17.
- **Chaos Experiment / Blast Radius** — aparece em lens-16 (testar resilience), lens-22 (system design). Convencao: pratica aqui; system design em lens-22.
- **AI Guardrail / Output Filter / Allowlist** — aparece em lens-16 (controles), lens-21 (harness design). Convencao: declarado aqui; materializa em lens-21.
- **Zero Trust / Least Privilege** — aparece em lens-16 (principio), lens-23 (platform implementation), lens-20 (governance audit). Convencao: declarado aqui; materializa em lens-23.
- **Attack Surface** — aparece em lens-16 (canonico), lens-31 (per surface threat map). Convencao: catalogo aqui; per surface em lens-31.
- **Audit Trail / Repudiation** — aparece em lens-16 (STRIDE R), lens-20 (compliance audit log). Convencao: tecnico aqui; compliance em lens-20.

### Anti-padroes de fronteira

- **Modelar compliance framework aqui.** Pertence a lens-20-governance. Aqui modelamos threats tecnicos; framework compliance em lens-20.
- **Modelar privacy controls aqui.** Pertence a lens-28-privacy. Aqui modelamos threats; privacy engineering em lens-28.
- **Modelar workflow HITL aqui.** Pertence a lens-13-orchestration. Aqui declaramos politica reversible/irreversible; workflow em lens-13.
- **Modelar SLO operacional aqui.** Pertence a lens-17-observability. Aqui declaramos MTTR/MTTD target; instrumentacao em lens-17.
- **Modelar agent design aqui.** Pertence a lens-21-harness. Aqui declaramos AI guardrails policy; agent design em lens-21.

---

## Limites

- **Modelar compliance framework (LGPD, GDPR, SOC 2)** — pertence a lens-20.
- **Modelar privacy by design + DPIA** — pertence a lens-28.
- **Modelar workflow HITL operacional** — pertence a lens-13.
- **Modelar SLO operacional + observability** — pertence a lens-17.
- **Modelar agent design + harness** — pertence a lens-21.
- **Modelar zero trust implementation tecnica** — pertence a lens-23-platform.
- **Modelar chaos engineering design** — pertence a lens-22-systems.
- **Definir tecnologias concretas de security tooling** — pertence a Stack Gate.

---

## Referencias cruzadas

- **Axis-cross desta lente:** `_core/MODELING_PORTAL/core/lens-16-risks/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 16)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-16/`
- **Agente da lente:** `agents/modeling/wave-1/lens-16-risks.md`
- **Schema de output:** `schemas/modeling/per-lens/lens-16-schema.md`
- **Protocolo do portal:** `_core/MODELING_PORTAL/README.md`
- **Framework historico (deprecated v1.13.0):** `_core/MODELING_FRAMEWORK/lentes/lens-16-risks.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial em v1.13.0. Doutrina migrada de framework e enriquecida com vocabulario canonico (~60 termos) + 30 metodos/frameworks (STRIDE, PASTA, Trike, OCTAVE, Attack Trees, Threat Modeling Manifesto, ISO 31000, ISO 27005, NIST RMF, NIST CSF, FAIR, MITRE ATT&CK, Cyber Kill Chain, MITRE D3FEND, OWASP Top 10 + API + ASVS + SAMM, OWASP LLM Top 10, NIST AI RMF, MITRE ATLAS, Constitutional AI, Microsoft Responsible AI, FMEA, HAZOP, FTA, Bowtie, Defense in Depth, Zero Trust, Least Privilege, Separation of Duties, Incident Response NIST, Postmortem, Five Whys, Runbook/Playbook, Tabletop, Game Day, Chaos Engineering, Premortem, Red/Blue/Purple Team, AI Red Team) + 19 praticas + 16 anti-padroes + 14 heuristicas + gatilhos explicitos + implicitos + conexao com 6 lentes downstream + 2 upstream + 8 termos compartilhados + 5 anti-padroes de fronteira. |
