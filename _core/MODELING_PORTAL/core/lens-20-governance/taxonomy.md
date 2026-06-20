---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 20
lens_slug: "governance"
lens_name: "Modelagem de Governanca e Compliance"
wave: 1
portal_version: "1.0.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 20: Modelagem de Governanca e Compliance

**Tipo:** Documento canonico de lente — vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente.
**Consumidor primario:** agente `lens-20-governance` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-20-governance/axis-cross.md`.

---

## Filosofia

Esta lente modela **como o produto se conforma com regulamentacao + politicas internas + obrigacoes contratuais** e **como prova essa conformidade auditavelmente**. Compliance e dimensao externa imposta (regulador, cliente, certificador); governance e disciplina interna que materializa compliance em pratica.

**Distincao fundamental vs Lente 16 (Risks):** Lente 16 modela **ameacas tecnicas + comportamentais** (STRIDE, AI guardrails, runbooks). Lente 20 modela **frameworks externos + RACI + audit trails + certificacoes**. As duas se complementam — Risks gera controles tecnicos; Governance certifica que controles atendem frameworks externos e os mapeia para evidencia auditavel.

**Distincao vs Lente 28 (Privacy):** Privacy e subcategoria de compliance (LGPD/GDPR foco em dados pessoais); Governance e amplo (LGPD + setoriais + financial + healthcare + ISO + SOC + certificacoes). Lens-28 modela engineering of privacy; lens-20 modela como provar compliance auditavelmente.

**Posicao na Pipeline:**
- **Onda:** 1 (Restricoes Externas)
- **Predecessoras:** Lente 28 (Privacy)
- **Sucessoras:** Lente 16 (Risks — controles tecnicos), Lente 17 (Observability — audit trails operacionais), Lente 27 (Teams — RACI), Lente 23 (Platform — data residency, segregation)
- **Fase 2 pos-Stack Gate:** Sim — tecnologias concretas mudam capacidades de compliance

---

## Metodos e frameworks aplicaveis

### Frameworks regulatorios horizontais

- **LGPD (Lei 13.709/2018 — Brasil).** Lei Geral de Protecao de Dados. Bases legais (Art. 7-11), direitos do titular (Art. 17-22), DPO (Art. 41), incident notification (Art. 48). Aplica em produtos com dados pessoais de brasileiros.
- **GDPR (Regulation EU 2016/679).** General Data Protection Regulation. Bases legais (Art. 6), direitos (Art. 12-22), DPO (Art. 37-39), DPIA (Art. 35), incident notification 72h (Art. 33). Aplica em produtos com dados de residentes UE.
- **CCPA / CPRA (California).** Consumer privacy + California Privacy Rights Act. Aplica em produtos com California consumers.
- **PIPEDA (Canada), POPIA (South Africa), APPI (Japan), PDPA (Singapore).** Privacy regs jurisdicionais. Aplica conforme presence geografica.

### Frameworks regulatorios verticais

- **HIPAA + HITECH (US Healthcare).** Health Insurance Portability and Accountability Act. PHI (Protected Health Information) handling. Aplica em healthcare products.
- **PCI-DSS v4.0 (Payment Card Industry).** Standard para handling de payment card data. Aplica em produtos que tocam payment.
- **GLBA (Gramm-Leach-Bliley — US Financial).** Safeguards Rule + Privacy Rule. Aplica em financial services US.
- **FERPA (US Education).** Student data privacy. Aplica em edtech US.
- **COPPA (US Children).** Children's Online Privacy Protection Act. Aplica em produtos com users <13.
- **NIS2 Directive (EU).** Network and Information Systems v2 — cybersecurity em essential entities. Aplica em entidades criticas EU.
- **DORA (Digital Operational Resilience Act — EU Financial).** Resilience requirements para financial entities EU. Aplica em fintech EU.
- **MiCA (Markets in Crypto-Assets — EU).** Crypto regulation. Aplica em produtos crypto EU.

### Frameworks de certificacao

- **SOC 1 / SOC 2 / SOC 3 (AICPA).** Service Organization Control reports. SOC 1 = financial reporting; SOC 2 = Trust Services Criteria (Security, Availability, Processing Integrity, Confidentiality, Privacy); SOC 3 = SOC 2 publico. Type I = ponto no tempo; Type II = periodo. Aplica em B2B SaaS enterprise.
- **ISO 27001 (Information Security Management Systems).** Standard internacional. ISMS framework. Aplica em organizations sistemicas.
- **ISO 27017 (Cloud Security).** Extension de 27001 para cloud. Aplica em cloud providers + cloud-heavy.
- **ISO 27018 (Cloud Privacy / PII Processors).** Cloud PII processor controls. Aplica em SaaS processadores de PII.
- **ISO 27701 (Privacy Information Management).** Privacy extension de 27001. Aplica em orgs com privacy program formal.
- **ISO 9001 (Quality Management Systems).** General quality framework. Aplica em manufactured / regulated quality.
- **ISO 22301 (Business Continuity).** BCM framework. Aplica em orgs com continuity requirements.
- **FedRAMP (US Federal).** Federal Risk and Authorization Management Program. Aplica em vendors selling para US fed.
- **StateRAMP.** State equivalent. Aplica em US state contracts.
- **CMMC (Cybersecurity Maturity Model Certification — DoD).** Aplica em DoD contractors.
- **FISMA (Federal Information Security Management Act).** US federal info systems. Aplica em federal info systems.
- **HITRUST CSF.** Healthcare-focused unified framework. Aplica em US healthcare.
- **TISAX (Trusted Information Security Assessment Exchange — automotive).** German automotive industry. Aplica em automotive supply chain.

### Frameworks de controle

- **NIST SP 800-53.** Catalog of security and privacy controls. 1000+ controls. Aplica em US federal.
- **NIST SP 800-171.** CUI (Controlled Unclassified Information) controls. Aplica em DoD contractors.
- **CIS Controls (Center for Internet Security).** 18 critical security controls. Aplica como pragmatic baseline.
- **COBIT (Control Objectives for Information and Related Technologies).** IT governance framework. Aplica em IT governance enterprise.
- **CSA CCM (Cloud Security Alliance — Cloud Controls Matrix).** Cloud-specific controls. Aplica em cloud orgs.

### Frameworks de governance

- **Three Lines of Defense (IIA — Institute of Internal Auditors).** Linha 1 = operational management (controls owners); Linha 2 = risk + compliance functions (oversight); Linha 3 = internal audit (independent assurance). Aplica em orgs maduras.
- **COSO ERM (Enterprise Risk Management).** Governance + strategy + performance + review framework. Aplica em enterprise risk integration.
- **GRC (Governance, Risk, Compliance) Platforms.** Vocabulario para plataformas integradas (OneTrust, ServiceNow GRC, Hyperproof, Drata, Vanta, Secureframe).

### Frameworks de RACI / decision rights

- **RACI Matrix.** Responsible / Accountable / Consulted / Informed. Aplica como ferramenta canonica de ownership.
- **DACI (Atlassian variant).** Driver / Approver / Contributor / Informed. Alternativa moderna.
- **RAPID (Bain).** Recommend / Agree / Perform / Input / Decide. Para decisoes complexas com multiple stakeholders.
- **MOCHA.** Manager / Owner / Consulted / Helper / Approver. Variante non-profit.

### Frameworks de change management

- **ITIL Change Management.** Standard / Normal / Emergency change types. Aplica em IT operations matures.
- **CAB (Change Advisory Board).** Body que aprova changes. Vocabulario ITIL.
- **Dual Control.** Two-person rule para acoes criticas. Aplica em financial + critical infra.

### Frameworks de data governance

- **DAMA-DMBOK (Data Management Body of Knowledge).** Data governance framework completo (11 knowledge areas). Aplica em data orgs maduras.
- **DCAM (Data Management Capability Assessment Model).** Maturity model de data governance.
- **Information Lifecycle Management (ILM).** Lifecycle de dado desde creation ate disposal. Aplica em data-heavy orgs.

### Frameworks de access governance

- **IGA (Identity Governance and Administration).** Lifecycle de identity + access. Aplica em enterprise IAM.
- **PAM (Privileged Access Management).** Gestao de privileged accounts. Aplica em enterprise security.
- **SCIM (System for Cross-domain Identity Management).** Standard para identity provisioning. Aplica em automated user lifecycle.
- **Just-in-Time Access.** Access concedido por janela curta + auto-revoga. Aplica em modern security.

### Frameworks emergentes

- **AI Act (EU).** EU regulation de AI. Aplica em produtos AI servindo UE.
- **Executive Order on AI (US).** EO 14110. Aplica em fed contractors com AI.
- **ESG / Sustainability Frameworks (GRI, SASB, TCFD).** Environmental/Social/Governance reporting. Aplica em public + large enterprise.

---

## Vocabulario canonico (ubiquitous language da lente)

### Compliance fundamental

- **Compliance** (canonico) — conformidade com obrigacoes externas (regulamentacao, contratual, certificacao). Sinonimo aceito: "conformidade".
- **Regulatory Framework** — framework externo imposto (LGPD, GDPR, SOC 2, ISO 27001, HIPAA).
- **Certification** — credenciamento formal por organismo externo (SOC 2 Type II report, ISO 27001 certificate).
- **Attestation** — declaracao formal de conformidade (mais leve que certification, ex.: SOC reports). Vocabulario AICPA.
- **Audit** — exame formal de evidencia de compliance. Distinto de **Assessment** (informal).
- **Internal Audit** — audit conduzido por equipe interna (third line of defense).
- **External Audit** — audit conduzido por external auditor.
- **Auditor** — pessoa/firma que conduz audit.

### Controles

- **Control** (canonico) — acao especifica que mitiga risk + provides evidence. Tipicamente categorizada em **preventive / detective / corrective**.
- **Compensating Control** — control alternativo quando primary control nao e viavel. Vocabulario PCI-DSS.
- **Control Owner** — pessoa accountable pela operacao do control.
- **Control Evidence** — artefato que prova control esta operando (log, screenshot, attestation, automated test result).
- **Continuous Control Monitoring (CCM)** — control evidence coletada continuamente vs snapshot.

### Audit trails

- **Audit Trail** — registro cronologico de eventos auditavel. Sinonimo aceito: "trilha de auditoria".
- **Audit Log** — log especifico para audit purposes. Distinto de application log.
- **Immutable Log** — log que nao pode ser editado apos write. Aplica em compliance critical (HIPAA, PCI, financial).
- **Tamper-Evident** — modificacao deixa evidencia detectavel. Tipicamente via hash chain ou signature.
- **Cryptographic Signature** — signature digital que prova autenticidade + integridade.
- **Correlation ID** — identificador que conecta eventos relacionados across services. Aplica em distributed systems audit.

### RACI / Decision rights

- **RACI Matrix** — Responsible (executa) / Accountable (ultimately responsible) / Consulted (input) / Informed (notified). Cada activity tem 1 A + N R + N C + N I.
- **Responsible** — quem executa a tarefa.
- **Accountable** — quem responde pelo resultado. Exatamente 1 por activity (anti-padrao: 0 OR 2+).
- **Consulted** — fornece input antes da decisao (two-way).
- **Informed** — notificado depois (one-way).
- **DACI** — Driver / Approver / Contributor / Informed (Atlassian variant).
- **RAPID** — Recommend / Agree / Perform / Input / Decide (Bain — complex decisions).

### Three Lines of Defense (IIA)

- **First Line** — operational management. Controls owners. Executam controls dia-a-dia.
- **Second Line** — risk + compliance functions. Oversight + framework + reporting. Indepedente do First Line.
- **Third Line** — internal audit. Independent assurance da efetividade das lines 1 e 2.

### Data subject + roles (GDPR/LGPD vocabulary)

- **Data Subject** — pessoa fisica cujos dados sao processados. Vocabulario GDPR/LGPD canonico.
- **Data Controller** — entidade que determina purpose + means do processing. Decisor.
- **Data Processor** — entidade que processa em behalf do controller. Executor.
- **Sub-processor** — terceiro contratado pelo processor.
- **DPO (Data Protection Officer)** — papel formal exigido em certos contextos (GDPR Art. 37, LGPD Art. 41).
- **CISO (Chief Information Security Officer)** — accountable por security program.

### Data residency + cross-border

- **Data Residency** — restricao geografica de armazenamento. Ex.: dados de UE em UE, BR em BR.
- **Data Localization** — sinonimo de residency em contextos legais.
- **Cross-Border Data Transfer** — transferencia para fora da jurisdicao original.
- **SCC (Standard Contractual Clauses)** — clauses canonicas UE para transferencia internacional. Vocabulario GDPR.
- **BCR (Binding Corporate Rules)** — internal rules aprovadas por DPA para multinational. Vocabulario GDPR.
- **Adequacy Decision** — decisao UE de que jurisdicao destino tem protecao adequada.
- **DPA (Data Processing Agreement)** — contrato controller-processor. Obrigatorio GDPR Art. 28.

### Direitos do titular (GDPR/LGPD)

- **Right to Access** — direito de acessar seus dados.
- **Right to Erasure (Right to be Forgotten)** — direito de delecao.
- **Right to Rectification** — direito de correcao.
- **Right to Portability** — direito de receber em formato estruturado.
- **Right to Object** — direito de objetar processing.
- **Right to Restriction** — direito de limitar processing.

### Retencao

- **Retention Period** — periodo legal de retencao de dado. Categorias variam (fiscal, contractual, regulatory, business need).
- **Disposal / Deletion** — disposicao final apos retention period.
- **Legal Hold** — preservacao obrigatoria por litigation OR investigation.
- **Records Management** — disciplina de gestao de records.

### Change management

- **Change Management** — disciplina de mudanca controlada.
- **Standard Change** — pre-aprovada, baixo risco, sem CAB.
- **Normal Change** — exige aprovacao via CAB.
- **Emergency Change** — fast-track approval com post-review.
- **CAB (Change Advisory Board)** — body que aprova changes.
- **Dual Control** — two-person rule.
- **Maker-Checker** — maker propoe + checker aprova (banking term).

### Access governance

- **Access Review** — revisao periodica de privilegios.
- **Privileged Access Management (PAM)** — gestao de privileged accounts (admin, root).
- **Just-in-Time (JIT) Access** — concessao temporaria + auto-revoga.
- **SCIM Provisioning** — standard de automated identity provisioning.
- **IGA (Identity Governance and Administration)** — disciplina de identity lifecycle.

### Ambientes

- **Segregation of Environments** — separacao dev / staging / prod.
- **Sandbox-Cliente** — ambiente isolado para cliente especifico.
- **Compliance-Dedicated Environment** — ambiente isolado para compliance (FedRAMP High, etc.).

### Politica + standards

- **Policy** — high-level statement de intent (Information Security Policy).
- **Standard** — required implementation (Password Standard).
- **Procedure** — step-by-step how-to (Incident Response Procedure).
- **Guideline** — recommended best practice (Coding Guideline).
- **Baseline** — minimum configuration mandatoria.

### GRC platforms

- **GRC (Governance, Risk, Compliance)** — disciplina integrada.
- **GRC Platform** — tooling (OneTrust, ServiceNow GRC, Hyperproof, Drata, Vanta, Secureframe).
- **Compliance Automation** — automated evidence collection.

---

## Praticas recomendadas

### Framework + scope

- **Triagem de frameworks aplicaveis logo no inicio.** Identify regulatory + contractual + voluntary frameworks. Sem isso, scope creep tardio caro.
- **SOC 2 como baseline B2B SaaS.** Type I cedo, Type II quando maduro.
- **ISO 27001 quando SOC 2 nao basta.** Internacional + sistemico.
- **Setoriais quando dominio exige.** HIPAA healthcare, PCI-DSS payment, FedRAMP US fed.

### Controles + evidencia

- **Cada control com owner + evidence + cadencia explicita.** Sem owner, control orfao; sem evidence, auditor rejeita; sem cadencia, control esquecido.
- **Compensating control quando primary nao viavel.** Documentar racional + risk acceptance.
- **Continuous Control Monitoring (CCM) > snapshot annual.** Evidence coletada continuamente; reduz audit prep + detecta issues mais cedo.
- **GRC platform em scale.** Quando >50 controls + multi-framework, GRC platform paga-se via reducao de manual evidence.

### Audit trail

- **Audit log distinto de application log.** Different retention + immutability + access.
- **Immutable audit log em domains criticos.** HIPAA, financial, healthcare = obrigatorio.
- **Correlation IDs end-to-end.** Distributed systems exigem correlation para audit.
- **Cryptographic signature de logs em compliance critical.** Tamper-evident.

### RACI

- **RACI explicito por bounded context + activity critica.** Sem isso, ownership ambiguo.
- **Accountable unico por activity.** 2+ A = ninguem responsavel; 0 A = vacuum.
- **Revisao periodica de RACI.** Pessoas mudam roles; RACI vira stale.
- **DACI ou RAPID para decisoes complexas.** RACI simples nem sempre captura.

### Three Lines of Defense

- **Three Lines em orgs maduras.** Operational + Risk/Compliance + Internal Audit distintos.
- **Internal Audit independente.** Nao reporta para functions que audita.

### Data governance

- **DPO formal em orgs com GDPR/LGPD obrigatorio.** GDPR Art. 37 / LGPD Art. 41 lista criterios.
- **Data Processing Agreement (DPA) com cada processor.** GDPR Art. 28 obrigatorio.
- **Data inventory + classification.** Sem inventory, scope de protection impossivel.
- **Retention schedule por categoria de dado.** Compliance + custo + risk reduction.
- **Right-to-erasure operationalized.** Processo + SLA + audit trail.

### Cross-border

- **SCC OR BCR para transferencia UE→fora.** Adequacy decision raras.
- **Data residency per market quando exigido.** UE em UE, BR em BR, China em China.

### Access

- **Access review trimestral em domains critical.** SOC 2 + ISO 27001 exigem.
- **SCIM provisioning quando >100 users.** Manual provisioning vira gargalo + erro.
- **Just-in-Time access para privileged.** Reduz attack surface.

### Change management

- **Standard / Normal / Emergency separados.** Standard pre-aprovado acelera; Normal via CAB; Emergency post-review.
- **Dual Control em acoes criticas.** Financial, prod-deploy critical, key rotation.

### Politica

- **Policy + Standard + Procedure distintos.** Policy = what + why; Standard = how; Procedure = step-by-step.
- **Policies revisadas annually.**

---

## Anti-padroes

### Framework + scope

- **Compliance theater.** Cumprir compliance superficial (preencher checklist) sem cultura. Auditor competente detecta.
- **Frameworks sem priorizacao.** Tentar SOC 2 + ISO 27001 + HIPAA + PCI simultaneamente sem maturity → nenhum bem feito.
- **Compliance retroativa.** Esperar primeiro contrato enterprise para comecar SOC 2 = 9-12 meses de bloqueio.

### Controles

- **Control sem owner.** Compliance documentado sem accountable. Audit reprova.
- **Control sem evidence.** "We have a policy" sem evidence operacional. Auditor rejeita.
- **Evidence ad-hoc no momento da auditoria.** Manual evidence collection 1× ano = caro + erro-prone.

### Audit trail

- **Audit log misturado com application log.** Mesmo store + mesma retention + same access. Anti-padrao classico.
- **Audit log mutavel.** Anti-padrao critico em compliance. Tamper-evident obrigatorio.
- **Logs sem correlation ID em distributed system.** Investigation impossivel.

### RACI

- **RACI com 2+ Accountables.** Ninguem accountable na pratica.
- **RACI com 0 Accountable.** Vacuum.
- **RACI estatico.** Pessoas mudam; RACI nao atualiza.

### Data governance

- **DPO ausente em GDPR obrigatorio.** Violacao formal.
- **DPA ausente com processors.** GDPR Art. 28 violation.
- **Data inventory ausente.** Scope de protection impossivel.
- **Right-to-erasure manual ad-hoc.** Risco de miss + sem audit trail.

### Cross-border

- **Cross-border sem SCC/BCR/adequacy.** GDPR violation direta.
- **Data residency declarada mas nao verificada.** Cloud config errado pode replicar.

### Access

- **Access review anual em domain critico.** Drift significativo entre reviews.
- **Privileged accounts sem PAM.** Shared admin = audit nightmare.
- **Provisioning manual em scale.** Erro + offboarding incompleto = ex-employee com access.

### Change management

- **Todo change como Normal.** CAB overload, slow delivery.
- **Emergency change sem post-review.** Bypass torna-se norma.
- **Sem dual control em critical.** Single point of failure + insider threat.

### Politica

- **Politicas sem revisao annual.** Stale + irrelevante.
- **Policy + Standard + Procedure misturados.** Confusao de what / how / step-by-step.

### Audit prep

- **Audit prep mode (corre-corre antes da audit).** Sintoma de compliance theater.

---

## Gatilhos de deteccao

### Modalidade explicita (palavras-chave no briefing)

- **Frameworks:** "LGPD", "GDPR", "PCI-DSS", "HIPAA", "SOC 2", "ISO 27001", "FedRAMP", "CMMC", "HITRUST", "NIS2", "DORA", "compliance", "regulamentacao", "certificacao", "auditoria".
- **Controles:** "control", "controle", "evidence", "evidencia", "audit trail", "trilha de auditoria", "immutable log".
- **RACI:** "RACI", "DACI", "RAPID", "accountable", "responsavel", "ownership", "owner".
- **Data governance:** "data residency", "data localization", "data subject", "DPO", "data controller", "data processor", "SCC", "BCR", "DPA".
- **Direitos do titular:** "direito de acesso", "direito ao esquecimento", "portabilidade", "right to access", "right to erasure", "right to portability".
- **Change management:** "change management", "CAB", "dual control", "maker-checker".
- **Access:** "access review", "SCIM", "PAM", "privileged access", "just-in-time access".
- **Three Lines:** "three lines of defense", "internal audit", "compliance function".

### Modalidade implicita (padroes semanticos)

- **Briefing menciona dados pessoais:** triagem regulatoria privacy (LGPD/GDPR) obrigatoria + DPO + DPA + cross-border.
- **Briefing menciona "saude" / "medical":** HIPAA + setorial healthcare.
- **Briefing menciona "pagamento" / "cartao":** PCI-DSS obrigatorio.
- **Briefing menciona "governo" / "federal":** FedRAMP / FISMA / CMMC conforme.
- **Briefing menciona "enterprise client":** SOC 2 baseline esperado.
- **Briefing menciona "multi-pais" / "internacional":** cross-border + SCC/BCR + adequacy.
- **Briefing menciona "auditoria" / "audit":** controls + evidence + audit trail formal.
- **Briefing menciona "compliance" sem framework especifico:** triagem completa.

---

## Heuristicas finais

### Framework

- **Compliance retroativa custa 5-10x mais que built-in.** Identify frameworks cedo.
- **Frameworks sao subset uns dos outros.** SOC 2 + ISO 27001 grande overlap. Identify mapping cedo.
- **Compliance theater detectado por auditor competente.** Cultura > checklist.

### Controles

- **Sem owner + evidence + cadencia, control nao existe.** Documentar policy sem operacionalizar = compliance theater.
- **CCM (Continuous Control Monitoring) > snapshot.** Tempo entre incident e detection.

### Audit trail

- **Audit log mutavel = audit failure.** Immutability obrigatoria em compliance critical.
- **Correlation IDs sao a unica forma de investigar distributed system.**

### RACI

- **Accountable unico ou e nao funciona.** 0 OR 2+ = anti-padrao.
- **RACI estatico = RACI obsoleto.** Revisao periodic.

### Data

- **DPO ausente em GDPR obrigatorio = violation cara.** Nao economizar.
- **DPA ausente com processors = supply chain risk + violation.**
- **Right-to-erasure manual = risk de miss.** Operationalize.

### Cross-border

- **Cross-border sem SCC/BCR/adequacy = GDPR fine ate 4% revenue.** Nao subestimar.

### Cultura

- **Compliance cultural > tooling compliance.** GRC platform sem cultura = theater.
- **Three Lines of Defense efetivo so com independence real do third line.**

---

## Conexao com lentes irmas (F1)

### Lentes que alimentam esta (upstream)

- **Lente 28 — Privacy.** Privacy engineering vira controls compliance (LGPD/GDPR Art. 32). **Termos compartilhados:** Data Subject, Right to Erasure, DPIA.

### Lentes que esta alimenta (downstream)

- **Lente 16 — Risks.** Risk register + controls compliance materializam threats. **Termos compartilhados:** Control, Risk register, Audit trail.
- **Lente 17 — Observability.** Audit trails operacionais + correlation IDs vivem aqui. **Termos compartilhados:** Audit log, Correlation ID, Immutable log.
- **Lente 27 — Teams.** RACI + ownership materializam em team structure. **Termos compartilhados:** RACI, Owner, Accountable.
- **Lente 23 — Platform.** Data residency + segregation + IAM materializam em platform. **Termos compartilhados:** Data Residency, Segregation, PAM.
- **Lente 3 — Data.** Data inventory + retention + classification materializam em data modeling. **Termos compartilhados:** Data Subject, Retention Period, Classification.
- **Lente 19 — Cost.** Custo de compliance (audit, GRC platform, DPO, FTE) materializa em unit economics. **Termos compartilhados:** Compliance Cost.

### Lentes irmas intra-onda (Onda 1)

- **Lente 16 — Risks** (`lens-16-risks`)
- **Lente 28 — Privacy** (`lens-28-privacy`)

### Vocabulario compartilhado

- **Control** — aparece em lens-20 (canonico compliance), lens-16 (risk mitigation), lens-23 (platform IAM). Convencao: declarado aqui; tecnico em lens-16/lens-23.
- **Audit Trail / Immutable Log** — aparece em lens-20 (compliance requirement), lens-17 (observability operationalization). Convencao: declarado aqui; instrumentado em lens-17.
- **RACI / Ownership** — aparece em lens-20 (compliance ownership), lens-27 (team structure). Convencao: declarado aqui; materializado em lens-27.
- **Data Subject / Right to Erasure** — aparece em lens-20 (compliance), lens-28 (privacy engineering). Convencao: declarado aqui via regulatory; engineered em lens-28.
- **Data Residency** — aparece em lens-20 (requirement), lens-23 (platform implementation), lens-3 (data layer). Convencao: declarado aqui; materializado em lens-23/lens-3.
- **Risk Register** — aparece em lens-20 (compliance), lens-16 (technical). Convencao: governance + treatment aqui; technical risks em lens-16.
- **Change Management** — aparece em lens-20 (canonical), lens-25 (release engineering operationalization). Convencao: declarado aqui; operacionalizado em lens-25.
- **PAM / Access Review** — aparece em lens-20 (governance requirement), lens-23 (platform IAM). Convencao: declarado aqui; materializado em lens-23.

### Anti-padroes de fronteira

- **Modelar threats tecnicos aqui.** Pertence a lens-16. Aqui modelamos compliance frameworks; STRIDE em lens-16.
- **Modelar privacy engineering aqui.** Pertence a lens-28. Aqui declaramos GDPR/LGPD compliance; engineering em lens-28.
- **Modelar IAM tecnico aqui.** Pertence a lens-23. Aqui declaramos access review policy; IAM em lens-23.
- **Modelar release pipeline aqui.** Pertence a lens-25. Aqui declaramos change management policy; pipeline em lens-25.

---

## Limites

- **Modelar threats tecnicos (STRIDE, AI guardrails)** — pertence a lens-16.
- **Modelar privacy engineering (DPIA, consent, anonimizacao)** — pertence a lens-28.
- **Modelar IAM tecnico + PAM implementation** — pertence a lens-23.
- **Modelar release pipeline + CI/CD** — pertence a lens-25.
- **Modelar data schema + classification tecnica** — pertence a lens-3.
- **Definir tecnologias concretas (GRC platform)** — pertence a Stack Gate.

---

## Referencias cruzadas

- **Axis-cross desta lente:** `_core/MODELING_PORTAL/core/lens-20-governance/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 20)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-20/`
- **Agente da lente:** `agents/modeling/wave-1/lens-20-governance.md`
- **Schema de output:** `schemas/modeling/per-lens/lens-20-schema.md`
- **Protocolo do portal:** `_core/MODELING_PORTAL/README.md`
- **Framework historico (deprecated v1.13.0):** `_core/MODELING_FRAMEWORK/lentes/lens-20-governance.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial em v1.13.0. Doutrina migrada de framework e enriquecida com vocabulario canonico (~80 termos) + 35 metodos/frameworks (LGPD, GDPR, CCPA/CPRA, PIPEDA, POPIA, APPI, PDPA, HIPAA+HITECH, PCI-DSS v4, GLBA, FERPA, COPPA, NIS2, DORA, MiCA, SOC 1/2/3 AICPA, ISO 27001, ISO 27017, ISO 27018, ISO 27701, ISO 9001, ISO 22301, FedRAMP, StateRAMP, CMMC, FISMA, HITRUST, TISAX, NIST 800-53, NIST 800-171, CIS Controls, COBIT, CSA CCM, Three Lines of Defense, COSO ERM, GRC Platforms, RACI/DACI/RAPID/MOCHA, ITIL Change Management, CAB, Dual Control, DAMA-DMBOK, DCAM, ILM, IGA, PAM, SCIM, JIT Access, AI Act, EO 14110, ESG/GRI/SASB/TCFD) + 21 praticas + 16 anti-padroes + 14 heuristicas + gatilhos explicitos + implicitos + conexao com 6 lentes downstream + 1 upstream + 8 termos compartilhados + 4 anti-padroes de fronteira. |
