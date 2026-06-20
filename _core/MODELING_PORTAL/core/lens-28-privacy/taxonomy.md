---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 28
lens_slug: "privacy"
lens_name: "Modelagem de Privacy Engineering"
wave: 1
portal_version: "1.0.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 28: Modelagem de Privacy Engineering

**Tipo:** Documento canonico de lente — vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente.
**Consumidor primario:** agente `lens-28-privacy` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-28-privacy/axis-cross.md`.

---

## Filosofia

Esta lente modela **o COMO TECNICO de protecao de dados pessoais** — disciplina de engenharia que materializa principios de Privacy by Design em arquitetura, codigo, dados, fluxo, IA. Complementa Lente 20 (Governance — **o que** de compliance: frameworks, controles, auditoria) com **o como** (data minimization, consent architecture, anonimizacao, DPIA, right-to-erasure technique, model cards).

**Conceitos canonicos do framework adicionados (v1.13.0+) — expansao H+V:**

### Data Minimization principio operacional

- **"Se um campo nao e usado hoje, a pergunta e por que esta sendo coletado."** Engineering question canonica.
- **Pratica.** Per-field justification em data inventory:
  - **Field.** customer.phone_number
  - **Purpose.** SMS notifications.
  - **Legal basis.** Consent.
  - **Used by:** Notification service.
  - **Retention.** Until consent revoked.
  - **If purpose unclear → remove field.**
- **Schema discipline.** Add field = explicit justification needed (em PR review).
- **Audit cadence.** Quarterly data minimization audit.
- **Tool support.** Data inventory tools (BigID, Securiti, OneTrust) tracked per-field justification.
- **Anti-pattern.** "Just in case" fields — collect everything mentality.

### Revogacao "tao facil quanto conceder"

- **Principio canonico.** UX de revogar consent deve ser **tao simples** quanto UX de conceder.
- **Regulamentado em GDPR Art. 7(3)** + **LGPD Art. 8(5)**.
- **Anti-patterns explicitos:**
  - **Opt-in 1-click + Opt-out via email do CEO.** Asymmetry classico.
  - **Opt-in checkbox + Opt-out telephone call.** Friction artificial.
  - **Opt-in formulario simples + Opt-out via account deletion forced.** Excessive consequence.
- **Patterns canonicos:**
  - **Consent dashboard.** Single page com toggle per consent category.
  - **One-click revocation.** Mesmo numero de cliques que opt-in.
  - **Confirmation but no friction.** Yes/no confirmation OK; not 5-step verification.
  - **Immediate effect.** Revocation propaga imediatamente downstream.
- **Propagacao downstream.** Revogacao alimenta policy engine (lens-09) que atualiza tenant config.
- **Audit trail.** Revocation event logged + timestamp + channel.

### Data Flow Mapping como Artefato Vivo

- **Nao snapshot one-time.** Atualizado continuamente com data flow real.
- **Componentes do data flow map:**
  - **De onde o dado vem.** Source (collection point: signup form, API integration, file upload, etc).
  - **Que transformacoes sofre.** Aggregations, derivations, joins.
  - **Onde e armazenado.** Database systems + retention per system.
  - **Quem acessa.** Roles + services + integrations.
  - **Com quem e compartilhado.** Sub-processors + parceiros downstream.
  - **Por quanto tempo fica.** Retention policy per data type.
  - **Onde cruza fronteiras geograficas.** Region transfers + Schrems II implications.
- **Update triggers:**
  - **New feature deploys** que toca PII.
  - **New vendor integration.**
  - **Regulatory change** (e.g., new state privacy law).
  - **Quarterly review minimum.**
- **Tools.** BigID, Securiti, OneTrust DataMapping, Microsoft Purview, Atlan, Collibra. Manual fallback: Notion/Confluence database.
- **DPIA recurrente.** Data Flow Map alimenta DPIA per high-risk feature.

### AI Privacy — 4 categorias canonicas

- **Categoria 1: Dados de Treinamento.**
  - **Risk.** Modelo memoriza dados de treinamento (Carlini et al "Extracting Training Data from LLMs").
  - **Mitigation.** Pre-process: PII redaction antes de treinar; Differential Privacy training (DP-SGD); deduplicate to reduce memorization.
  - **Compliance.** Legal basis explicit para uso de dados de cliente em training.
- **Categoria 2: Dados de Fine-tuning.**
  - **Risk.** Fine-tuning com dados sensitivos = same memorization risk + cross-tenant leakage if shared model.
  - **Mitigation.** Per-tenant fine-tuning OR adapters (LoRA) per tenant; explicit consent para fine-tune com customer data.
- **Categoria 3: Dados em Prompt.**
  - **Risk.** Sent ao LLM provider; pode ser logged; subject to data residency rules.
  - **Mitigation.** PII redaction pre-prompt (Microsoft Presidio, Google DLP API, Amazon Comprehend). Contractual protections com provider (no training claim). Self-hosted LLMs para max control.
- **Categoria 4: Dados em Output.**
  - **Risk.** Hallucinated PII; reflected training data; toxicity.
  - **Mitigation.** Output filters (NeMo Guardrails, Llama Guard). PII detection on output. Watermarking for traceability.

### Memorization Risk deep

- **Original paper.** Carlini, Tramer, Wallace et al. (2021) "Extracting Training Data from Large Language Models."
- **Findings.** GPT-2 memorized + reproduced training data including PII (phone numbers, addresses, social security numbers).
- **Replicate vulnerability.** All large LLMs share memorization risk.
- **Detection.** Canary token insertion in training data + check if model reproduces.
- **Mitigation strategies:**
  - **DP-SGD.** Differentially Private SGD bounds memorization.
  - **Deduplication.** Reduce training data repetition (Lee et al "Deduplicating Training Data Makes Language Models Better").
  - **Forgetting / Machine Unlearning.** Active research area.
- **Production AI risk profile.** Always non-zero memorization risk.

### Separacao tenant data vs prompt context

- **Multi-tenant AI architecture pattern.**
- **Anti-pattern.** Shared prompt context across tenants (e.g., system prompt referencia other tenant's data).
- **Pattern.** Isolated context per tenant:
  - Per-tenant system prompt.
  - Per-tenant knowledge base (RAG isolated per tenant).
  - Per-tenant memory (no cross-tenant leakage).
  - Tenant ID propagated em prompt + verified em output.
- **Cross-tenant retrieval bypass.** Risk = RAG retrieves docs de outro tenant. Mitigation: tenant_id filter on every retrieve.

### Proibicao ou controle de uso de dados de cliente para training

- **Contractual layer.**
  - **B2B contract clauses.** "Customer data shall not be used for training without explicit consent."
  - **Vendor agreements.** Verify LLM provider terms (OpenAI Enterprise: no training default; Anthropic Commercial: no training; Google: tier-dependent).
- **Technical layer.** Self-hosted LLMs (Llama, Mistral) eliminate vendor training risk.
- **Operational layer.** Audit logs of all data sent to vendors. Consent receipt per inference.

### Sub-processadores e parceiros tracking

- **Mandatory under GDPR Art. 28 (DPA — Data Processing Agreement).**
- **Components:**
  - **Sub-processor list maintained.** Public OR available on request.
  - **DPA per sub-processor.** Contract obligations cascade.
  - **Notification of changes.** Customers notified of new sub-processors.
  - **Right to object.** Customer can object to new sub-processor.
- **Schrems II implications.** Each sub-processor evaluated for cross-border transfer adequacy.
- **Vendor due diligence.** ISO 27001, SOC 2, GDPR compliance verification per sub-processor.
- **Data Flow Mapping inclui sub-processors.** Crucial for accountability.

**Distincao fundamental vs Lente 20 (Governance):** Lente 20 declara LGPD/GDPR compliance como framework + RACI + audit trail. Lente 28 materializa essa compliance em **engenharia tecnica** — pseudonimizacao em pipelines, consent revocation propagation, data flow mapping, redacao PII pre-LLM, k-anonymity em publicacao, model cards. Sem lens-28, compliance de lens-20 vira teatro tecnico.

**Distincao vs Lente 16 (Risks):** Lente 16 modela threats genericos (STRIDE, abuse cases, AI guardrails). Lente 28 modela threats **especificos de privacidade** (re-identification, memorization em LLM, consent bypass) + tecnicas defensivas privacy-specific.

**Posicao na Pipeline:**
- **Onda:** 1 (Restricoes Externas)
- **Predecessoras:** nenhuma na onda 1 (lente independente que alimenta as outras)
- **Sucessoras:** Lente 20 (Governance), Lente 16 (Risks), Lente 3 (Data — classificacao + retention), Lente 5 (Experience — consent flows), Lente 9 (Variability — policy engine), Lente 21 (Harness — privacy em IA)
- **Fase 2 pos-Stack Gate:** Sim — tecnologias concretas mudam capacidades de privacy engineering

---

## Metodos e frameworks aplicaveis

### Frameworks fundacionais

- **Privacy by Design (Ann Cavoukian, 1995).** 7 principios: Proactive not Reactive / Privacy as Default / Embedded in Design / Full Functionality (positive-sum) / End-to-End Security / Visibility and Transparency / Respect for User Privacy. Citada em GDPR Art. 25.
- **Privacy by Default (GDPR Art. 25).** Configuracoes iniciais sao as mais privativas.
- **Privacy Engineering (NIST Privacy Framework + IPC standards).** Disciplina formal de engineering of privacy.
- **FIPP (Fair Information Practice Principles — OECD 1980).** Foundational 8 principles: Collection Limitation / Data Quality / Purpose Specification / Use Limitation / Security Safeguards / Openness / Individual Participation / Accountability.
- **OECD Privacy Guidelines (1980, revised 2013).** International influential.
- **NIST Privacy Framework (2020).** Identify / Govern / Control / Communicate / Protect categories.
- **NIST SP 800-53 / 800-171.** Security + privacy controls.
- **ISO/IEC 27701 (2019).** Privacy Information Management System (PIMS) extending ISO 27001.
- **ISO/IEC 29100.** Privacy framework.
- **ISO/IEC 29134.** Privacy Impact Assessment.
- **Generally Accepted Privacy Principles (GAPP — AICPA/CICA).** Public accounting framework.
- **Fair Credit Reporting Act (FCRA — US 1970).** Foundational US privacy law.
- **HIPAA Privacy Rule (US healthcare).**

### Privacy Patterns (catalogs)

- **PETs (Privacy Enhancing Technologies) — ENISA + NIST.**
- **Privacy Patterns (privacypatterns.org).** Catalog of design patterns.
- **Privacy Design Strategies (Hoepman 2014).** 8 strategies: Minimize / Hide / Separate / Aggregate / Inform / Control / Enforce / Demonstrate.
- **PRACTITIONER Patterns.** Solove Information Privacy categorization (Information Collection / Information Processing / Information Dissemination / Invasion).
- **Solove Taxonomy of Privacy (2006).** 16 sub-categories de privacy harms.

### Frameworks de assessment

- **DPIA (Data Protection Impact Assessment).** GDPR Art. 35 obrigatorio para processing de alto risco.
- **PIA (Privacy Impact Assessment).** Versao generica internacional. Aplica fora UE.
- **LIA (Legitimate Interests Assessment).** Documenta legitimate interest balancing GDPR Art. 6(1)(f).
- **TIA (Transfer Impact Assessment).** Pos-Schrems II — assessment de transferencia internacional.

### Bases legais (GDPR Art. 6 + LGPD Art. 7)

- **Consent (Consentimento).** Base mais frequente em consumer. Exige granular + revogavel + auditavel.
- **Contract (Execucao de contrato).** Necessario para cumprir contrato.
- **Legal Obligation (Obrigacao legal).** Compliance com lei.
- **Vital Interests (Interesse vital).** Salvar vida.
- **Public Task (Interesse publico).** Restrito a entidades publicas.
- **Legitimate Interests (Interesse legitimo).** Catch-all com LIA obrigatorio. NUNCA aplicavel a children.

### Tecnicas de protecao — irreversiveis

- **Anonimizacao.** Irreversivel, fora do escopo de GDPR/LGPD QUANDO genuina. Re-identification via fusion e risk subestimado.
- **Differential Privacy (Dwork et al. 2006).** Ruido estatistico que preserva utilidade agregada sem expor individuos. Vocabulario formal (epsilon-delta privacy). Aplica em analytics + ML training (Apple, Google).
- **Local Differential Privacy.** Noise adicionado client-side antes de enviar (RAPPOR Google, Apple).
- **Global Differential Privacy.** Noise adicionado server-side em agregacao.
- **Epsilon-Delta Privacy.** Formal definition. Epsilon = privacy budget (low = more privacy, less utility). Delta = probability of catastrophic failure.
- **Privacy Budget Calculus.** Compose epsilon across queries. Sequential composition theorem.
- **k-Anonymity (Sweeney 2002).** Cada record indistinguivel de pelo menos k-1 outros em quasi-identifiers.
- **l-Diversity (Machanavajjhala et al. 2007).** Extension de k-anonymity — cada equivalence class tem l diversos sensitive attributes.
- **t-Closeness (Li et al. 2007).** Refinamento — distribution de sensitive attribute em equivalence class proxima da distribution global.
- **m-Invariance (Xiao-Tao 2007).** Para republished datasets.
- **Synthetic Data.** Dados sinteticos preservando propriedades estatisticas. Aplica em training ML sem expor PII.
- **GAN-based Synthetic Data.** Generative Adversarial Networks gerando synthetic.
- **Differentially Private Synthetic Data.** Combina DP + GAN.
- **k-Anonymity Tools.** ARX (open source), sdcMicro (R), Anonimatron.

### Tecnicas privacy-preserving ML

- **Federated Learning (McMahan et al. 2017 — Google).** Train no edge sem centralizar data.
- **Federated Averaging (FedAvg).** Canonical algorithm.
- **Secure Multi-Party Computation (SMPC).** Compute over distributed inputs sem expor.
- **Homomorphic Encryption.** Compute on encrypted (Paillier additive, BGV/BFV/CKKS fully).
- **TFHE (Fast Fully Homomorphic Encryption over the Torus).**
- **Trusted Execution Environments (TEE).** Intel SGX, AMD SEV, Arm TrustZone, AWS Nitro Enclaves.
- **Confidential Computing.** TEE-based isolation.
- **Privacy-Preserving Machine Learning (PPML).**
- **DP-SGD (Differentially Private SGD).** Add noise to gradients.
- **Membership Inference Attacks.** Determine if record was in training set.
- **Model Inversion Attacks.** Reconstruct training data from model.
- **Data Poisoning Attacks.**

### Zero-Knowledge Proofs

- **Zero-Knowledge Proofs (ZKP).** Prove statement sem reveal underlying.
- **zk-SNARKs.** Succinct Non-interactive Arguments of Knowledge.
- **zk-STARKs.** Scalable Transparent Arguments of Knowledge.
- **Bulletproofs.** Range proofs.
- **ZKP applications.** Identity verification (ZKID), age verification, balance proofs.

### Tecnicas de protecao — reversiveis

- **Pseudonimizacao.** Reversivel sob chave controlada. Continua sendo dado pessoal sob GDPR (recital 26).
- **Tokenizacao.** Substituicao por token em vault separado. Aplica em payment data (PCI-DSS).
- **Encryption at Rest.** Dados armazenados criptografados. AES-256 padrao.
- **Encryption in Transit.** TLS 1.2+ obrigatorio modern.
- **End-to-End Encryption (E2EE).** Apenas endpoints podem decrypt (Signal, WhatsApp).
- **Format-Preserving Encryption (FPE).** Encryption preservando formato.

### Key management

- **KMS (Key Management Service).** AWS KMS, Azure Key Vault, GCP KMS, HashiCorp Vault.
- **HSM (Hardware Security Module).** Hardware-based key storage.
- **Key Rotation.** Periodicidade (annual standard, quarterly para sensitive).
- **BYOK / HYOK (Bring/Hold Your Own Key).** Cliente fornece/mantem chave.
- **Envelope Encryption.** DEK (Data Encryption Key) encrypted por KEK (Key Encryption Key). AWS KMS pattern.

### Architectures de consent

- **Consent Management Platform (CMP).** OneTrust, Cookiebot, Usercentrics, Iubenda, TrustArc, Didomi, Cookieyes.
- **Granularidade de consent.** Binario / categoria / finalidade / finalidade+destinatario+tempo.
- **Consent Receipt Standard (Kantara Initiative ISO/IEC 27560).** Standard de receipt auditavel.
- **Consent propagation.** Sincronizacao downstream (warehouses, analytics, ML training).
- **IAB TCF (Transparency and Consent Framework).** Industry standard ad tech.
- **Global Privacy Control (GPC).** Signal universal de opt-out.
- **DPC (Do Not Sell or Share).** California CCPA/CPRA signal.

### Data flow + mapping

- **Data Flow Diagrams (DFDs).** Visualizacao de PII flows.
- **Records of Processing Activities (RoPA — GDPR Art. 30).** Inventory mandatorio.
- **Data Inventory.**
- **PII Discovery Tools.** BigID, Securiti, OneTrust DataDiscovery, Microsoft Purview, AWS Macie, Google DLP API.
- **Data Lineage Tracking.** Cross-reference lens-03.
- **Schrems II Mapping.** Cross-border transfers tracking.
- **SCC (Standard Contractual Clauses).** Mecanismo de transferencia internacional.
- **BCR (Binding Corporate Rules).** Grupo empresarial.
- **Adequacy Decisions.** Decision EU sobre paises com adequate protection.
- **EU-US Data Privacy Framework (2023).** Post-Privacy Shield successor.

### Direitos do titular — tecnico

- **Data Subject Access Request (DSAR / SAR).** Right to access materializado em export. SLA tipico 30 dias.
- **Right to Erasure technical.** Hard delete vs Tombstone vs Crypto-shredding (deletar chave torna dado inutil).
- **Right to Rectification propagation.** Correcao propagada a backups, warehouses, indices, vector stores.
- **Right to Data Portability (GDPR Art. 20).** Export em machine-readable.
- **Right to Object (GDPR Art. 21).** Stop processing.
- **Right Not to Be Subject to Automated Decision-Making (GDPR Art. 22).** AI-specific.
- **Right to Data Portability (GDPR Art. 20).** Export em machine-readable.
- **Right to Object (GDPR Art. 21).** Stop processing.
- **Right Not to Be Subject to Automated Decision-Making (GDPR Art. 22).** AI-specific.
- **DSAR Automation Tools.** OneTrust, Securiti, TrustArc.
- **Right to Erasure em Event Sourcing.** Crypto-shredding (key per tenant). Cross-reference lens-11.
- **Right to Erasure em Backups.** Reasonable effort under GDPR (case-by-case).
- **Right to Erasure em Vector Stores.** Re-index sem PII.
- **Right to Erasure em ML Models.** Machine Unlearning (active research area).

### AI Privacy specifics

- **LLM Memorization Risk.** Training data leak via prompts. Cross-reference Carlini et al. (Extracting Training Data from LLMs).
- **PII Redaction Pre-LLM.** Microsoft Presidio, Google DLP API, Amazon Comprehend, custom regex.
- **PII Detection.** NER (Named Entity Recognition) + pattern matching.
- **Model Cards (Mitchell et al. 2018 — Google).** Documentation card per ML model.
- **Datasheets for Datasets (Gebru et al. 2018).** Documentation card per dataset.
- **AI Bill of Materials (AIBOM).** Inventory of model components.
- **Differential Privacy em ML training.** DP-SGD para preserve privacy.
- **Privacy Attacks em ML.** Membership Inference, Model Inversion, Data Poisoning, Backdoor Attacks.
- **Watermarking LLM Outputs.** Detect AI-generated content.

### Compliance specifics

- **GDPR (EU 2018).** General Data Protection Regulation.
- **LGPD (Brazil 2020).** Lei Geral de Protecao de Dados.
- **CCPA / CPRA (California).** California Consumer Privacy Act + Privacy Rights Act.
- **VCDPA (Virginia).**
- **CPA (Colorado).**
- **CTDPA (Connecticut).**
- **PIPEDA (Canada).**
- **POPIA (South Africa).**
- **PDPA (Singapore / Thailand).**
- **APPI (Japan).**
- **PIPL (China).**
- **GDPR vs LGPD diferenças.** ANPD vs DPA. Bases legais quase identicas + ANPD enforcement mais flexivel.
- **HIPAA (US healthcare).** Privacy Rule + Security Rule.
- **FERPA (US education).**
- **COPPA (US children).**
- **PCI-DSS (payment).**
- **Right to Portability.** Export em formato estruturado (JSON, CSV) machine-readable.
- **Right to Object.** Opt-out de processing especifico.

### Data flow + DPIA

- **Data Flow Mapping.** Diagrama de fluxo: source → transformations → storage → consumers → sub-processors → cross-border crossings → retention.
- **Data Lineage.** Track of data lifecycle technical (DataHub, Atlan, Collibra).
- **Data Inventory + Catalog.** Catalogo de PII em todos os stores. Pre-requisito de DPIA + DSAR.
- **Data Classification.** Public / Internal / Confidential / Restricted / Sensitive PII.

### Privacy em IA

- **PII Redaction Pre-LLM.** Microsoft Presidio, AWS Comprehend, custom NER.
- **Model Cards (Google — Mitchell et al.).** Documentacao standard de model.
- **Data Cards (Google — Pushkarna et al.).** Documentacao de dataset.
- **Memorization Attack Defense.** LLM pode memorize training data verbatim. Defense: deduplication, differential privacy, RLHF tuning.
- **Membership Inference Attack Defense.** Attack: identifica se record especifico foi em training data.
- **Prompt Privacy.** Separacao entre tenant data e prompt context shared.
- **No-Train Clause Contratual.** Contratualmente proibir vendor LLM de treinar em customer data.
- **Federated Learning.** Training sem centralizar dados (Google Gboard).
- **Homomorphic Encryption.** Computacao em dados criptografados sem decrypt.
- **Secure Multi-Party Computation (SMPC).** Computation conjunta sem revelar inputs.

### Frameworks regulatorios + standards

- **NIST Privacy Framework.** Identify-P / Govern-P / Control-P / Communicate-P / Protect-P.
- **ISO 27701 (Privacy Information Management).** Extension de ISO 27001 para privacy.
- **IAPP (International Association of Privacy Professionals).** CIPP/E, CIPP/US, CIPM certifications.
- **OECD Privacy Guidelines.** 8 principles foundational.

---

## Vocabulario canonico (ubiquitous language da lente)

### Principios

- **Privacy by Design** (canonico) — privacy embedded desde design. 7 principios Cavoukian.
- **Privacy by Default** — settings iniciais mais privativas. GDPR Art. 25.
- **Data Minimization** — coletar so necessario para finalidade declarada. GDPR Art. 5(1)(c).
- **Purpose Limitation** — dados para finalidade X nao reusados para Y. GDPR Art. 5(1)(b).
- **Storage Limitation** — retencao alinhada a finalidade. GDPR Art. 5(1)(e).
- **Integrity and Confidentiality** — protection appropriate. GDPR Art. 5(1)(f).
- **Lawfulness, Fairness, Transparency** — GDPR Art. 5(1)(a).
- **Accountability** — controller demonstravel cumprimento. GDPR Art. 5(2).

### Bases legais

- **Consent / Contract / Legal Obligation / Vital Interests / Public Task / Legitimate Interests.**
- **Sensitive Categories (GDPR Art. 9).** Health, biometric, racial, religious, sexual orientation, political, union, criminal.

### Roles + sujeitos

- **Data Subject** — pessoa fisica.
- **Data Controller** — determina purpose + means.
- **Data Processor** — processa em behalf do controller.
- **Sub-processor** — terceiro contratado pelo processor.
- **DPO (Data Protection Officer)** — GDPR Art. 37 / LGPD Art. 41.

### Direitos

- **Right to Information / Access / Rectification / Erasure / Restriction / Portability / Object.**
- **Right not to be Subject to Automated Decision Making** — GDPR Art. 22.

### Tecnicas de protecao

- **Anonimization** — irreversivel, fora de GDPR scope quando genuina.
- **Pseudonymization** — reversivel sob chave.
- **Tokenization** — substituicao por token em vault.
- **Crypto-shredding** — deletar chave torna dado inutil.
- **Differential Privacy** — ruido com epsilon-delta budget.
- **k-Anonymity / l-Diversity / t-Closeness.**
- **Synthetic Data.**
- **Federated Learning.**
- **Homomorphic Encryption.**
- **SMPC (Secure Multi-Party Computation).**
- **Encryption at Rest / in Transit / End-to-End.**
- **Format-Preserving Encryption (FPE).**

### Key management

- **KMS / HSM / Key Rotation / BYOK / HYOK.**
- **DEK / KEK** — Data / Key Encryption Key. Envelope encryption.

### Consent

- **Consent Receipt** — registro auditavel.
- **Consent Granularity** — binary / category / purpose / purpose+recipient+time.
- **Consent Management Platform (CMP).**
- **Consent Propagation** — sincronizacao downstream.

### Data flow + assessment

- **Data Flow Mapping / Data Lineage / Data Inventory / Data Classification.**
- **DPIA / PIA / LIA / TIA.**
- **ROPA (Records of Processing Activities)** — GDPR Art. 30 obrigatorio.

### Cross-border

- **Cross-Border Transfer / SCC / BCR / Adequacy Decision.**
- **Schrems II** — caso CJEU 2020 invalidou Privacy Shield.

### Privacy em IA

- **PII Redaction Pre-LLM.**
- **Memorization Attack / Membership Inference Attack.**
- **Model Card / Data Card.**
- **No-Train Clause.**
- **Prompt Privacy.**

### Right to Erasure tecnico

- **Hard Delete / Tombstone / Backup Reconciliation / Warehouse Reconciliation / Vector Store Reconciliation.**

---

## Praticas recomendadas

### Principios

- **Privacy by Design desde architecture, nao retrofit.** Custo de retrofit 5-10x.
- **Privacy by Default em todos os toggles user-facing.**
- **Data minimization rigoroso.** Campo sem uso ativo = pergunta "por que esta sendo coletado?".

### Bases legais

- **Triagem de base legal por feature.**
- **Consent so quando outras bases nao cabem.** Frequentemente abusado.
- **LIA documentado para Legitimate Interests.** Balancing test auditavel.

### Architecture

- **Encryption at rest + in transit baseline.** AES-256 at rest, TLS 1.2+ in transit.
- **E2EE quando dados nao precisam ser legiveis por vendor.**
- **KMS + envelope encryption.** DEK encrypted por KEK em KMS managed.
- **Key rotation annual baseline.** Quarterly em sensitive.
- **BYOK/HYOK para enterprise high-trust.**

### Consent

- **CMP para consumer web.**
- **Granularidade minima por finalidade.**
- **Consent receipt auditavel obrigatorio.**
- **Revocacao em 1-click.** GDPR Art. 7(3).
- **Consent propagation downstream automatica.**

### Direitos

- **DSAR/SAR em <30 dias com SLA monitorado.**
- **Right to erasure operationalized + tested.** Backup, warehouse, indices, vector stores.
- **Right to portability em formato structured (JSON).**
- **Crypto-shredding como hard-delete logico em sistemas com immutable storage.**

### Data flow + assessment

- **DPIA obrigatorio em features de alto risco.**
- **Data flow mapping vivo.**
- **Data inventory + catalog automatizado.**
- **Data classification per field.**
- **ROPA atualizado.**

### Privacy em IA

- **PII redaction pre-LLM obrigatorio em customer-facing.**
- **No-train clause contratual com vendor LLM.**
- **Model cards + Data cards para modelos production.**
- **Differential privacy em training quando possivel.**
- **Cross-tenant isolation em prompt context.**
- **Federated learning quando dados nao podem sair de device.**

### Cross-border

- **SCC OR BCR para transferencia UE→fora.**
- **TIA documented para cada cross-border flow.**
- **Data residency per market + isolamento fisico para regulated.**

### Anonymization

- **Anonimization genuina exige avaliacao formal.**
- **k-Anonymity + l-Diversity + t-Closeness em publicacao de datasets.**
- **Differential privacy >> anonymization para analytics agregado.**

---

## Anti-padroes

### Principios

- **Privacy retrofit.** Custo 5-10x build-in.
- **Data hoarding.** GDPR violation direta.
- **Privacy as marketing.** "We respect your privacy" sem engineering.

### Bases legais

- **Consent para tudo.** Consent abusado. Fatigue + lower opt-in rates.
- **Consent for children sem parental consent.** COPPA OR GDPR Art. 8 violation.
- **Legitimate Interests sem LIA.** Violation formal.

### Architecture

- **Encryption ausente em sensitive data.** Anti-padrao critico.
- **Key management trivial.** Chave em config plain text.
- **E2EE marketing sem implementacao.**

### Consent

- **Consent banner cookie-walled.** GDPR violation.
- **Granularidade binaria em scope amplo.**
- **Revocacao mais dificil que concessao.**
- **Consent propagation manual.** Drift garantido.

### Direitos

- **DSAR SLA >30 dias.** GDPR violation.
- **Right to erasure soft (apenas tombstone visible).**
- **Erasure sem reconciliacao com vector stores.**
- **Right to portability em formato proprietario.**

### Data flow + assessment

- **DPIA ausente em high-risk processing.** GDPR Art. 35 violation.
- **Data flow mapping estatico.**
- **Data inventory manual em scale.**
- **Sub-processors sem DPA.** GDPR Art. 28 violation.

### Privacy em IA

- **Customer data em LLM training sem consent + base legal.** Severa.
- **PII em prompt sem redaction.** Memorization + leak risk.
- **Cross-tenant prompt context shared.**
- **Sem model card + data card em production ML.**

### Cross-border

- **Cross-border sem SCC/BCR.** GDPR violation.
- **Data residency claimed mas cloud config errado.**

### Anonymization

- **Anonymization claimed sem evaluation.** k=2 nao serve.
- **Pseudonymization claimed como anonymization.** GDPR ainda aplica.

---

## Gatilhos de deteccao

### Modalidade explicita (palavras-chave no briefing)

- **Principios:** "Privacy by Design", "data minimization", "purpose limitation".
- **Tecnicas:** "anonymization", "pseudonymization", "tokenization", "differential privacy", "k-anonymity", "synthetic data", "homomorphic encryption", "federated learning".
- **Consent:** "consent management", "CMP", "consent receipt", "OneTrust", "Cookiebot".
- **Direitos:** "right to access", "DSAR", "right to erasure", "right to portability".
- **Data flow:** "data flow mapping", "DPIA", "PIA", "ROPA", "data lineage".
- **Privacy em IA:** "PII redaction", "model card", "data card", "no-train clause", "memorization attack", "prompt privacy".
- **Cross-border:** "data residency", "SCC", "BCR", "Schrems II".

### Modalidade implicita

- **Briefing menciona dados pessoais:** Privacy by Design obrigatorio + GDPR/LGPD triagem + base legal triagem.
- **Briefing menciona "dados de pagamento":** PCI-DSS + tokenizacao obrigatoria.
- **Briefing menciona "dados de saude":** HIPAA + categorias sensitive GDPR Art. 9.
- **Briefing menciona "crianca" / "menor":** COPPA OR GDPR Art. 8 + parental consent.
- **Briefing menciona "IA" / "LLM":** PII redaction + model cards + no-train clause + prompt privacy.
- **Briefing menciona "internacional":** cross-border + SCC/BCR + TIA + data residency.
- **Briefing menciona "delete account":** right to erasure technical + backup reconciliation.

---

## Heuristicas finais

### Principios

- **Privacy by Design e investment, nao custo.** Custo retrofit 5-10x.
- **Data minimization e o ROI mais alto.** Menos data = menos breach impact + menos compliance.
- **Privacy as marketing detectavel por DPIA competente.**

### Bases legais

- **Consent so quando outras bases nao cabem.**
- **LIA documented = legitimate interests defensavel.**

### Architecture

- **Encryption obrigatoria; key management e onde se erra.**
- **KMS + envelope encryption = baseline moderno.**
- **BYOK/HYOK e diferencial em enterprise.**

### Consent

- **Consent granular > consent amplo.**
- **Revocacao tao facil quanto concessao = GDPR baseline.**

### Direitos

- **Right to erasure technical e dificil.** Backup + warehouse + vector store reconciliation.
- **Crypto-shredding e shortcut elegante.** Deletar chave torna dado inutil.

### IA

- **PII redaction pre-LLM obrigatoria.**
- **No-train clause contratual e baseline enterprise.**
- **Model card + data card sao transparency baseline.**

### Anonymization

- **Anonimization genuina e dificil.** Re-identification via fusion subestimado.
- **Differential privacy > k-anonymity para analytics modern.**

### Cross-border

- **Cross-border sem SCC/BCR = GDPR fine ate 4% revenue.**

---

## Conexao com lentes irmas (F1)

### Lentes que esta alimenta (downstream)

- **Lente 20 — Governance.** Privacy engineering vira evidence + control. **Termos:** Data Subject, DPO, DPA, SCC, BCR.
- **Lente 16 — Risks.** Privacy threats em threat model. **Termos:** PII, Memorization Attack.
- **Lente 3 — Data.** Data classification + retention + lineage. **Termos:** Data Classification, Retention, Lineage.
- **Lente 5 — Experience.** Consent flows + transparency UX. **Termos:** Consent UX.
- **Lente 9 — Variability.** Policy engine alimentado por consent + classification. **Termos:** Policy as Data.
- **Lente 21 — Harness.** Privacy em IA. **Termos:** Model Card, PII Redaction, Prompt Privacy.

### Lentes irmas intra-onda (Onda 1)

- **Lente 16 — Risks** (`lens-16-risks`)
- **Lente 20 — Governance** (`lens-20-governance`)

### Vocabulario compartilhado

- **Data Subject** — lens-28 (privacy eng), lens-20 (governance). Tecnico aqui; compliance em lens-20.
- **PII / Sensitive Data** — lens-28 (technical handling), lens-3 (data layer), lens-20. Classification aqui; storage em lens-3.
- **Consent** — lens-28 (architecture), lens-5 (UX flow), lens-9 (policy engine). Architecture aqui.
- **Right to Erasure** — lens-28 (technical), lens-20 (compliance), lens-3 (impl). Tecnica aqui.
- **DPIA / DPA / SCC / BCR** — lens-28 (tecnico), lens-20 (compliance evidence).
- **Model Card / PII Redaction** — lens-28 (privacy em IA), lens-21 (harness).
- **Encryption / KMS / HSM** — lens-28 (driven by privacy), lens-23 (platform impl), lens-16 (security).
- **Data Flow Mapping** — lens-28 (privacy artifact), lens-3 (data engineering).

### Anti-padroes de fronteira

- **Modelar compliance framework aqui.** lens-20.
- **Modelar STRIDE threats aqui.** lens-16.
- **Modelar data schema aqui.** lens-3.
- **Modelar consent UX aqui.** lens-5.
- **Modelar policy engine aqui.** lens-9.
- **Modelar harness AI aqui.** lens-21.

---

## Limites

- Compliance framework — lens-20.
- STRIDE threats — lens-16.
- Data schema + storage — lens-3.
- Consent UX flow — lens-5.
- Policy engine — lens-9.
- AI harness implementation — lens-21.
- Platform encryption + KMS impl — lens-23.
- Tecnologias concretas (CMP vendor) — Stack Gate.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-28-privacy/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 28)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-28/`
- **Agente da lente:** `agents/modeling/wave-1/lens-28-privacy.md`
- **Framework historico (deprecated v1.13.0):** `_core/MODELING_FRAMEWORK/lentes/lens-28-privacy.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial em v1.13.0. ~70 termos canonicos + 30 metodos/frameworks (Privacy by Design Cavoukian, DPIA/PIA/LIA/TIA, 6 Bases Legais, Anonimization/Pseudonymization/Tokenization/Crypto-shredding/Differential Privacy/k-Anonymity/l-Diversity/t-Closeness/Synthetic Data/FPE/E2EE, KMS/HSM/BYOK/HYOK/Envelope Encryption, CMP Platforms, Consent Receipt Kantara, 8 Direitos tecnicos, Data Flow Mapping/Lineage/Inventory/Classification, ROPA, PII Redaction/Presidio, Model Cards/Data Cards, Memorization/Membership Inference defense, No-Train Clause, Federated Learning, Homomorphic, SMPC, NIST Privacy Framework, ISO 27701, IAPP, OECD, Schrems II/SCC/BCR/Adequacy) + 18 praticas + 18 anti-padroes + 13 heuristicas + conexao com 6 downstream + 8 termos compartilhados + 6 anti-padroes de fronteira. |
