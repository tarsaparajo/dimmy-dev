---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 28
lens_slug: "privacy"
lens_name: "Modelagem de Privacy Engineering"
wave: 1
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 28: Modelagem de Privacy Engineering

**Companheiro:** `_core/MODELING_PORTAL/core/lens-28-privacy/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 28). Arquetipos representam combinacoes coerentes. Decisoes sobre **Privacy by Design + Consent + Tecnicas de Protecao + Direito ao Esquecimento + Data Flow + Privacidade em IA + Fronteiras + Bases Legais + KMS + DPIA + AI Privacy + ML Privacy + DP/HE/FL/TEE + CMP + Cross-Border + Compliance Regimes** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Adocao de Privacy by Design** | reativa / proativa parcial / sistemica |
| **Granularidade de consent** | binario opt-in geral / por categoria / por finalidade / por finalidade + destinatario + tempo |
| **Tecnicas de protecao predominantes** | apenas criptografia / + pseudonimizacao / + tokenizacao para pagamento / + differential privacy / + k-anonymity / + crypto-shredding / + k-anonymity em publicacao / + crypto-shredding para hard-delete logico (v1.13.0+) |
| **Direito ao esquecimento** | hard delete simples / + reconciliacao backup / + warehouse + indices + vector stores |
| **Data flow mapping** | nao / mapeamento estatico / DPIA por feature de alto risco / mapeamento continuo automatizado |
| **Privacidade em IA** | nao considerada / redacao de PII em prompt / + separacao tenant data vs prompt context / + model cards + data cards / + proibicao contratual de treino |
| **Postura sobre fronteiras geograficas** | sem restricao / por mercado / + isolamento fisico / + soberania de dados regulamentada |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Bases legais predominantes (v1.13.0+)** | apenas consent / consent + contract / mix completo (6 bases conforme contexto) / + LIA documentado |
| **Key management strategy (v1.13.0+)** | encryption sem KMS / KMS gerenciado vendor / KMS + envelope encryption / + BYOK enterprise / + HYOK + HSM |
| **Consent management approach (v1.13.0+)** | manual / CMP basico / CMP + propagation automatica / + Kantara Consent Receipt Standard |
| **DPIA frequency (v1.13.0+)** | nao / ad-hoc / por feature de alto risco / sistemico por release |
| **Privacy AI maturity (v1.13.0+)** | nao aplicavel / PII redaction basica / + model/data cards / + differential privacy training / + federated learning OR SMPC OR homomorphic encryption |
| **Privacy framework adoption (v1.13.0+)** | ad-hoc / Cavoukian Privacy by Design 7 principles / + NIST Privacy Framework / + FIPP OECD 1980 / + ISO/IEC 27701 PIMS / + ISO/IEC 29100 + 29134 |
| **Privacy Design Strategies Hoepman (v1.13.0+)** | nao / parcial / 8 strategies completas (Minimize+Hide+Separate+Aggregate+Inform+Control+Enforce+Demonstrate) |
| **Solove Taxonomy of Privacy (v1.13.0+)** | nao usada / opt-in / sistemica 16 sub-categories / sistemica (16 sub-categories) |
| **Differential Privacy mode (v1.13.0+)** | nao / Local DP client-side RAPPOR / Global DP server-side / hybrid / Local DP (client-side RAPPOR) |
| **Privacy Budget Calculus (v1.13.0+)** | nao / per query / composed across queries (sequential composition theorem) |
| **Privacy-preserving ML technique (v1.13.0+)** | nenhuma / DP-SGD / Federated Learning FedAvg / Homomorphic Encryption / SMPC / TEE-based confidential ML |
| **Federated Learning algorithm (v1.13.0+)** | nao / FedAvg McMahan 2017 / FedProx / SCAFFOLD / per-application variants / FedAvg (McMahan 2017) |
| **Homomorphic Encryption scheme (v1.13.0+)** | nao / Paillier additive / BGV / BFV / CKKS fully homomorphic / TFHE / Paillier (additive) / CKKS (fully homomorphic) |
| **Zero-Knowledge Proofs (v1.13.0+)** | nao / zk-SNARKs / Bulletproofs |
| **TEE adoption (v1.13.0+)** | nao / Intel SGX / AMD SEV / Arm TrustZone / AWS Nitro Enclaves / Azure Confidential Computing |
| **Synthetic Data approach (v1.13.0+)** | nao / statistical synthesis / GAN-based / Differentially Private Synthetic |
| **Privacy Attack Defense (v1.13.0+)** | nao / Membership Inference defense / + Model Inversion defense / + Data Poisoning defense / + Backdoor Attack defense |
| **Cross-border Transfers (v1.13.0+)** | N/A / Adequacy Decisions only / + SCC Standard Contractual Clauses / + BCR Binding Corporate Rules / + EU-US Data Privacy Framework 2023 / + SCC (Standard Contractual Clauses) / + BCR (Binding Corporate Rules) |
| **Schrems II Compliance (v1.13.0+)** | nao / TIA Transfer Impact Assessment opt-in / sistemica / TIA (Transfer Impact Assessment) opt-in |
| **CMP product (v1.13.0+)** | nao / OneTrust / Cookiebot / Usercentrics / Iubenda / TrustArc / Didomi / Cookieyes |
| **IAB TCF adoption (v1.13.0+)** | nao / opt-in / sistemica em ad tech |
| **Global Privacy Control (GPC) (v1.13.0+)** | nao / opt-in / sistemica universal signal |
| **Data Discovery Tool (v1.13.0+)** | nao / BigID / Securiti / OneTrust DataDiscovery / Microsoft Purview / AWS Macie / Google DLP API |
| **DSAR Automation (v1.13.0+)** | manual / OneTrust / Securiti / TrustArc |
| **AI Privacy specifics (v1.13.0+)** | nao aplicavel / PII Redaction Pre-LLM Presidio+Google DLP+Amazon Comprehend / + Model Cards Mitchell 2018 / + Datasheets for Datasets Gebru 2018 / + AIBOM / + Machine Unlearning / PII Redaction Pre-LLM (Presidio/Google DLP/Amazon Comprehend) / + Model Cards (Mitchell 2018) |
| **LLM Memorization Defense (v1.13.0+)** | nao / output filtering / + canary tokens / + differentially private fine-tuning |
| **Watermarking LLM Outputs (v1.13.0+)** | nao / opt-in / sistemica para AI-generated detection |
| **Compliance regime coverage (v1.13.0+)** | GDPR-only / + LGPD / + CCPA/CPRA / + VCDPA/CPA/CTDPA / + PIPEDA/POPIA/PDPA/APPI/PIPL global multi-regime / + PIPEDA/POPIA/PDPA/APPI/PIPL (global multi-regime) |
| **Data Minimization audit cadence (v1.13.0+)** | nao / annual / quarterly / per-field justification mandatory em PR review |
| **Revogacao parity (v1.13.0+)** | asymmetric anti opt-in easy+opt-out hard / equal effort canonical 1-click opt-in+1-click opt-out / asymmetric anti (opt-in easy + opt-out hard) / equal effort canonical (1-click opt-in + 1-click opt-out) |
| **Consent dashboard pattern (v1.13.0+)** | nao / per-feature opt-out / sistemic consent dashboard com toggles per category |
| **Data Flow Mapping cadence (v1.13.0+)** | snapshot one-time / annual review / continuous live update + DPIA per high-risk feature |
| **AI Privacy 4 categorias tracked (v1.13.0+)** | nao / 1-2 categorias training-only OR prompt-only / 3 categorias / 4 categorias completas training + fine-tuning + prompt + output / 4 categorias completas (training + fine-tuning + prompt + output) |
| **Memorization mitigation (v1.13.0+)** | nao / PII redaction pre-training / DP-SGD / Deduplication Lee et al / Machine Unlearning research / multiple combined / Deduplication (Lee et al) |
| **Canary token detection (v1.13.0+)** | nao / opt-in / sistemica para measure memorization risk |
| **Tenant data vs prompt context isolation (v1.13.0+)** | shared anti-pattern / per-tenant system prompt / + per-tenant knowledge base + per-tenant memory + tenant_id verified em output / shared (anti-pattern) |
| **Cross-tenant retrieval bypass detection (v1.13.0+)** | nao / opt-in tests / sistemica tenant_id filter mandatory em every retrieve + audit / sistemica (tenant_id filter mandatory em every retrieve + audit) |
| **Vendor training prohibition (v1.13.0+)** | vendor default applies / contractual no-training clause / self-hosted LLMs eliminates risk |
| **Sub-processor management (v1.13.0+)** | ad-hoc / list maintained / + DPA per sub-processor + notification of changes + right-to-object completo |
| **Schrems II per-sub-processor evaluation (v1.13.0+)** | nao / opt-in para criticos / sistemico cross-border transfer adequacy |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Startup Early-Stage Privacy Minima

**Combinacao:**
- Privacy by Design: reativa
- Granularidade consent: binario opt-in geral
- Tecnicas protecao: apenas criptografia em repouso e transito
- Direito ao esquecimento: hard delete simples
- Data flow mapping: nao OR mapeamento estatico minimo
- Privacidade em IA: nao considerada OR PII redaction se LLM usado
- Fronteiras: sem restricao
- Bases legais: consent + contract
- Key management: KMS gerenciado vendor
- Consent management: manual
- DPIA frequency: nao
- Privacy AI maturity: PII redaction basica
- Privacy framework: ad-hoc OR Cavoukian baseline
- Compliance regime: GDPR-only OR LGPD-only
- CMP product: nao OR Cookiebot basico
- Data Discovery Tool: nao
- DSAR Automation: manual
- Revogacao parity: equal effort baseline
- Sub-processor management: ad-hoc

**Quando aplica:**
- MVP early stage
- Time < 10 engineers
- Sem dados sensitive massivos
- Presence regional unica

**Tradeoffs:**
- Privacy baseline LGPD/GDPR minimo viavel.
- Risk acumulado para enterprise customers.
- Debt previsivel.

---

### Arquetipo B — Scale-Up SaaS Privacy Estruturada

**Combinacao:**
- Privacy by Design: proativa parcial
- Granularidade consent: por categoria
- Tecnicas protecao: + pseudonimizacao em pipelines + tokenizacao
- Direito ao esquecimento: + reconciliacao backup
- Data flow mapping: mapeamento estatico + DPIA features alto risco
- Privacidade em IA: redacao PII prompt + separacao tenant data
- Fronteiras: por mercado
- Bases legais: mix consent + contract + legitimate interest
- Key management: KMS + envelope encryption
- Consent management: CMP basico OneTrust OR Cookiebot
- DPIA frequency: por feature de alto risco
- Privacy AI maturity: + model cards + data cards
- Privacy framework: Cavoukian + NIST Privacy Framework
- Privacy Design Strategies Hoepman: parcial (Minimize + Hide + Inform + Control baseline)
- Compliance regime: GDPR + LGPD + CCPA
- CMP product: OneTrust OR Cookiebot OR Usercentrics
- IAB TCF: opt-in se ad tech
- Data Discovery Tool: opt-in BigID OR Securiti
- DSAR Automation: OneTrust DSAR module
- Revogacao parity: equal effort sistemic
- Consent dashboard pattern: per-feature opt-out
- Cross-border Transfers: SCC + Adequacy Decisions
- AI Privacy specifics: PII Redaction Pre-LLM (Presidio)
- Vendor training prohibition: contractual no-training clause baseline
- Sub-processor management: list maintained + DPA per sub-processor

**Quando aplica:**
- PMF estabelecido
- 100+ clientes enterprise
- SOC 2 baseline target
- Multi-regime compliance emergindo

**Tradeoffs:**
- Privacy posture solida para B2B SaaS.
- Investment privacy team moderado.
- Velocity privacy-aware sustentavel.

---

### Arquetipo C — Mature Enterprise Privacy Comprehensive

**Combinacao:**
- Privacy by Design: sistemica
- Granularidade consent: por finalidade + destinatario + tempo
- Tecnicas protecao: completo (criptografia + pseudonimizacao + tokenizacao + differential privacy + k-anonymity + crypto-shredding)
- Direito ao esquecimento: + warehouse + indices + vector stores reconciliacao
- Data flow mapping: + mapeamento continuo automatizado
- Privacidade em IA: + model cards + data cards + proibicao contratual de treino
- Fronteiras: + isolamento fisico + soberania de dados regulamentada
- Bases legais: mix completo 6 bases + LIA documentado
- Key management: + BYOK enterprise + HYOK + HSM
- Consent management: CMP + propagation automatica + Kantara Consent Receipt Standard
- DPIA frequency: sistemico por release
- Privacy AI maturity: + differential privacy training + federated learning OR SMPC OR homomorphic encryption
- Privacy framework adoption: + ISO/IEC 27701 PIMS + ISO/IEC 29100 + 29134 + NIST + FIPP OECD
- Privacy Design Strategies Hoepman: 8 strategies completas (Minimize+Hide+Separate+Aggregate+Inform+Control+Enforce+Demonstrate)
- Solove Taxonomy of Privacy: sistemica 16 sub-categories
- Compliance regime coverage: global multi-regime (GDPR+LGPD+CCPA/CPRA+VCDPA+PIPEDA+POPIA+PDPA+APPI+PIPL)
- Data Minimization audit cadence: per-field justification mandatory em PR review
- Cross-border Transfers: + SCC + BCR + EU-US Data Privacy Framework 2023
- Schrems II Compliance: sistemica TIA
- CMP product: OneTrust enterprise OR TrustArc
- Data Discovery Tool: BigID OR Securiti OR Microsoft Purview enterprise
- DSAR Automation: OneTrust + Securiti dual
- AI Privacy specifics: completo (PII Redaction + Model Cards + Datasheets for Datasets + AIBOM + Machine Unlearning)
- Revogacao parity: sistemic + dashboard
- Consent dashboard pattern: sistemic com toggles per category
- Vendor training prohibition: self-hosted LLMs eliminates risk
- Sub-processor management: + notification of changes + right-to-object completo
- Schrems II per-sub-processor evaluation: sistemico

**Quando aplica:**
- Enterprise ($500M+ ARR) multi-jurisdictional
- Regulated industries (healthcare, financial, gov)
- Multi-tenant SaaS B2B com customers Fortune 500
- Dedicated privacy team (DPO + Privacy Engineers)

**Tradeoffs:**
- Privacy maturity maxima.
- Investment massive em privacy infra + team.
- Compliance audit-ready cross-regime.

---

### Arquetipo D — AI-Native Privacy Engineering

**Combinacao:**
- Privacy by Design: sistemica
- Privacidade em IA: completo (todas camadas)
- Privacy AI maturity: + differential privacy training + federated learning + SMPC + homomorphic encryption
- Privacy framework: Cavoukian + NIST + ISO/IEC 27701 + Hoepman 8 strategies + Solove 16 sub-categories
- AI Privacy specifics: completo (PII Redaction Pre-LLM + Model Cards + Datasheets + AIBOM + Machine Unlearning)
- AI Privacy 4 categorias tracked: 4 categorias completas (training + fine-tuning + prompt + output)
- LLM Memorization Defense: + canary tokens + differentially private fine-tuning
- Memorization mitigation: multiple combined (PII redaction + DP-SGD + Deduplication + Machine Unlearning)
- Canary token detection: sistemica
- Watermarking LLM Outputs: sistemica AI-generated detection
- Tenant data vs prompt context isolation: + per-tenant knowledge base + per-tenant memory + tenant_id verified em output
- Cross-tenant retrieval bypass detection: sistemica tenant_id filter mandatory + audit
- Vendor training prohibition: self-hosted LLMs eliminates risk
- Privacy-preserving ML technique: DP-SGD + Federated Learning FedAvg + Homomorphic Encryption + TEE-based confidential ML
- Federated Learning algorithm: FedAvg + FedProx em fine-tuning
- Differential Privacy mode: Global DP + Local DP em data collection
- Privacy Budget Calculus: composed across queries (sequential composition theorem)
- TEE adoption: AWS Nitro Enclaves OR Azure Confidential Computing
- Synthetic Data approach: Differentially Private Synthetic
- Privacy Attack Defense: completo (Membership Inference + Model Inversion + Data Poisoning + Backdoor)
- Compliance regime: global multi-regime (AI Act EU + GDPR + LGPD + state laws)

**Quando aplica:**
- AI-native products processing personal data (chatbots + copilots + agentic)
- Multi-tenant LLM-as-a-service
- Healthcare AI / Financial AI
- High-stakes AI

**Tradeoffs:**
- AI Privacy posture state-of-the-art.
- Investment AI privacy research significativo.
- Complexity operacional alta.

---

### Arquetipo E — Privacy-First Cookieless Cross-Border Strict

**Combinacao:**
- Privacy by Design: sistemica
- Fronteiras: + isolamento fisico + soberania de dados regulamentada
- Bases legais: mix completo 6 bases (heavy em legitimate interest justificado via LIA)
- Cross-border Transfers: SCC + BCR + EU-US DPF + Schrems II TIA sistemica
- Schrems II Compliance: sistemica
- Schrems II per-sub-processor evaluation: sistemico
- CMP product: Cookiebot privacy-friendly OR Iubenda OR Didomi
- Consent management approach: + Kantara Consent Receipt Standard
- IAB TCF adoption: nao (ad tech alternativa privacy-first)
- Global Privacy Control (GPC): sistemica universal signal
- Granularidade consent: por finalidade + destinatario + tempo
- Revogacao parity: equal effort canonical 1-click opt-in + 1-click opt-out
- Data Minimization audit cadence: per-field justification mandatory
- Consent dashboard pattern: sistemic + transparency by design
- Vendor training prohibition: contractual no-training clause obrigatoria + self-hosted preferred
- Sub-processor management: + DPA + notification + right-to-object completo
- Compliance regime: GDPR + LGPD + global comprehensive
- DSAR Automation: sistemica + 30-day SLA
- Data Flow Mapping cadence: continuous live update + DPIA per high-risk feature
- Privacy framework adoption: Cavoukian + ISO/IEC 27701 + NIST

**Quando aplica:**
- EU-focused B2B/B2C
- Privacy-first positioning
- Post-Schrems II compliance
- Cookieless tracking strategic

**Tradeoffs:**
- Compliance maxima EU.
- Investment privacy team alto.
- Insights tradeoff (less granular tracking).

---

### Arquetipo F — Healthcare/Financial Regulated Privacy

**Combinacao:**
- Privacy by Design: sistemica + Cavoukian 7 principles + NIST + ISO/IEC 27701 PIMS
- Granularidade consent: por finalidade + destinatario + tempo + audit trail mandatory
- Tecnicas protecao: completo + HSM mandatory em criptografia
- Key management strategy: + HYOK + HSM enterprise (FIPS 140-2 Level 3+)
- Direito ao esquecimento: + warehouse + indices + vector stores + medical/financial retention obligations
- Data flow mapping: + mapeamento continuo automatizado + per-feature DPIA mandatory
- Privacidade em IA: + proibicao contratual de treino + self-hosted LLMs preferidos
- Fronteiras: + isolamento fisico mandatory + soberania de dados estrita
- Bases legais: mix completo (heavy contract + legal obligation + vital interests)
- Privacy AI maturity: + differential privacy training + federated learning OR SMPC
- DPIA frequency: sistemico por release + pre-deployment review
- Compliance regime: HIPAA + GDPR + LGPD + state laws + sector-specific (PCI-DSS para financial, HITECH para healthcare)
- Privacy framework: ISO/IEC 27701 + NIST Privacy Framework + Cavoukian
- Hoepman 8 strategies: completas
- Solove Taxonomy: sistemica 16 sub-categories
- AI Privacy specifics: + AIBOM + Model Cards mandatorios
- CMP product: OneTrust enterprise + TrustArc
- Data Discovery Tool: BigID + Microsoft Purview
- Sub-processor management: BAA mandatory para healthcare + DPA + audit per sub-processor
- Vendor training prohibition: self-hosted LLMs eliminates risk obrigatorio
- Watermarking LLM Outputs: sistemica + provenance tracking

**Quando aplica:**
- Healthcare (HIPAA mandatory)
- Financial (PCI-DSS + SOX + financial regulators)
- Government (FedRAMP + FISMA)
- Insurance regulated

**Tradeoffs:**
- Compliance regulamentado obrigatorio.
- Operational ceremony heavy.
- Customer trust maxima.

---

### Arquetipo G — Cross-Border Multi-Region SaaS

**Combinacao:**
- Privacy by Design: sistemica
- Fronteiras geograficas: + isolamento fisico per-region + soberania
- Bases legais: mix completo 6 bases + per-region justifications
- Cross-border Transfers: SCC + BCR + per-region Adequacy Decisions evaluation
- Schrems II Compliance: sistemica + TIA per-transfer
- Schrems II per-sub-processor evaluation: sistemico
- Compliance regime coverage: global multi-regime sistemic (GDPR + LGPD + CCPA + VCDPA + CPA + CTDPA + PIPEDA + POPIA + PDPA + APPI + PIPL)
- Data Discovery Tool: BigID enterprise multi-region
- DSAR Automation: OneTrust + Securiti per-region routing
- Sub-processor management: + DPA + notification + right-to-object + per-region sub-processor list
- CMP product: OneTrust enterprise + per-region custom banners
- IAB TCF adoption: sistemica em ad tech multi-region
- Global Privacy Control (GPC): sistemica universal signal
- Consent dashboard pattern: sistemic + per-region customizations
- Data Flow Mapping cadence: continuous + per-region DPIAs
- Privacy framework: ISO/IEC 27701 PIMS + per-region certifications (GDPR + LGPD + Privacy Shield successor)
- Tenant data isolation: per-tenant + per-region segregation
- Cross-tenant retrieval bypass detection: sistemica + per-region audit

**Quando aplica:**
- Multi-region SaaS ($500M+ ARR global)
- Multi-jurisdictional compliance
- Enterprise customers globais
- Strategic data residency mandates

**Tradeoffs:**
- Global compliance comprehensive.
- Operational complexity multi-region.
- Investment global privacy team.

---

## Anti-padroes cruzados

### Privacy by Design mismatch

- **Reativa em processamento de dados sensitive.** GDPR/LGPD fail.
- **Sistemica claimed sem framework adoption.** Privacy theatre.
- **Hoepman parcial em data minimization context.** Compliance gap.

### Consent mismatch

- **Binario opt-in geral em multi-purpose processing.** GDPR Art 7 violation.
- **Consent sem audit trail.** Demonstrabilidade impossivel.
- **Revogacao asymmetric (easy in, hard out).** ANTI-pattern + dark pattern.
- **Sem GPC support em California users.** CCPA fail.

### Tecnicas mismatch

- **Sem pseudonimizacao em data sharing.** GDPR Art 4(5) gap.
- **Crypto sem HSM em high-security.** FIPS compliance fail.
- **Differential privacy sem privacy budget tracking.** Privacy guarantee broken.
- **Tokenizacao com mapping table acessivel.** Pseudonimizacao falsa.

### Direito ao esquecimento mismatch

- **Hard delete sem reconciliacao backup.** Right to be forgotten parcial.
- **Sem reconciliacao warehouse/vector stores em IA.** AI memorization risk.
- **Crypto-shredding sem key destruction audit.** Compliance soft.

### Data flow mismatch

- **Sem mapeamento em multi-processor.** GDPR Art 30 fail.
- **Snapshot one-time em sistema vivo.** Drift inevitavel.
- **DPIA ad-hoc em high-risk processing.** GDPR Art 35 fail.

### Privacidade em IA mismatch

- **AI processing PII sem redaction.** Risk maxima.
- **Multi-tenant LLM sem isolation.** Cross-tenant leakage.
- **Sem vendor training prohibition em OpenAI/Anthropic.** Model training risk.
- **Sem model cards em production AI.** Transparency fail.
- **Sem canary tokens em LLM training.** Memorization measurement impossivel.

### Cross-border mismatch

- **Transfer EU -> US sem SCC + TIA.** Schrems II violation.
- **BCR claimed sem documentacao.** Audit fail.
- **EU-US DPF sem registration.** Inadequate basis.

### Compliance regime mismatch

- **GDPR-only em US presence (>10k California users).** CCPA fail.
- **GDPR-only em Brazil presence.** LGPD fail.
- **Sem state laws coverage em US multi-state.** Patchwork fail.

### KMS mismatch

- **KMS gerenciado vendor em high-trust.** Vendor lock-in privacy risk.
- **BYOK sem key rotation.** Compliance audit gap.
- **HYOK sem HSM.** Defense in depth incomplete.

### CMP/Consent infra mismatch

- **CMP sem propagation automatica.** Manual consent management.
- **Consent receipt sem Kantara standard.** Portability impossivel.

### Sub-processor mismatch

- **Sub-processor list sem DPA.** GDPR Art 28 fail.
- **Sem notification of changes.** Customer right-to-object impossivel.
- **Sem Schrems II per-sub-processor evaluation em US-based sub-processors.** Transfer compliance fail.

### Privacy AI maturity mismatch

- **Differential privacy claim sem mathematical proof.** False security claim.
- **Federated learning sem secure aggregation.** Membership inference vulnerability.
- **Homomorphic encryption sem semantic security audit.** Cryptographic risk.

---

## Heuristicas de calibracao

### Privacy by Design

- **Sistemica em B2B SaaS enterprise.**
- **Cavoukian + NIST baseline em mid-market+.**

### Consent

- **Por categoria baseline.**
- **Por finalidade + destinatario em multi-purpose.**

### Tecnicas

- **Criptografia + pseudonimizacao baseline.**
- **Differential privacy em analytics quando volume alto.**

### Direito ao esquecimento

- **Reconciliacao warehouse + vector stores sistemic em AI.**

### KMS

- **BYOK em enterprise customers.**
- **HSM em healthcare/financial.**

### DPIA

- **Per feature alto risco baseline.**
- **Sistemico por release em mature SaaS.**

### Privacy AI

- **Per-tenant isolation sistemica em multi-tenant LLM.**
- **PII redaction pre-LLM mandatory.**

### Cross-border

- **Schrems II TIA sistemica em EU -> non-EU.**

### Compliance regime

- **GDPR + LGPD + CCPA baseline em global SaaS.**

---

## Regras de combinacao invalida (R1-R25)

### R1 — Reativa em processamento sensitive
- **Padrao:** `personal_data_sensitive == true AND privacy_by_design == "reativa"`
- **Acao:** PAUSAR. GDPR/LGPD compliance fail.

### R2 — Binario opt-in em multi-purpose
- **Padrao:** `processing_purposes > 1 AND consent_granularity == "binario"`
- **Acao:** PAUSAR. GDPR Art 7 violation.

### R3 — Sem pseudonimizacao em data sharing
- **Padrao:** `data_sharing_active == true AND pseudonimizacao == "nao"`
- **Acao:** AVISAR. GDPR Art 4(5) gap.

### R4 — Hard delete sem reconciliacao em IA training
- **Padrao:** `ai_training_used_user_data == true AND erasure == "hard_delete_only"`
- **Acao:** PAUSAR. Right to be forgotten incompleto.

### R5 — Multi-tenant LLM sem isolation
- **Padrao:** `multi_tenant_llm == true AND tenant_isolation == "shared"`
- **Acao:** PAUSAR. Cross-tenant leakage risk.

### R6 — Sem vendor training prohibition em commercial LLM
- **Padrao:** `commercial_llm_used == true AND no_training_clause == "nao"`
- **Acao:** AVISAR. Model training risk.

### R7 — Transfer EU -> US sem SCC + TIA
- **Padrao:** `cross_border_eu_to_us == true AND (scc == "nao" OR tia == "nao")`
- **Acao:** PAUSAR. Schrems II violation.

### R8 — GDPR-only em multi-region SaaS
- **Padrao:** `multi_region_users == true AND compliance_regime == "GDPR_only"`
- **Acao:** AVISAR. State laws + LGPD + CCPA fail.

### R9 — Revogacao asymmetric
- **Padrao:** `consent_revocation_complexity > opt_in_complexity`
- **Acao:** PAUSAR. Dark pattern + GDPR Art 7 violation.

### R10 — DPIA ad-hoc em high-risk
- **Padrao:** `high_risk_processing == true AND dpia_frequency == "ad_hoc"`
- **Acao:** PAUSAR. GDPR Art 35 fail.

### R11 — Sem model cards em production AI
- **Padrao:** `production_ai == true AND model_cards == "nao"`
- **Acao:** AVISAR. Transparency fail.

### R12 — Canary tokens ausentes em LLM training proprio
- **Padrao:** `llm_training_with_user_data == true AND canary_tokens == "nao"`
- **Acao:** AVISAR. Memorization risk unmonitored.

### R13 — Privacy budget tracking ausente em DP
- **Padrao:** `differential_privacy_used == true AND privacy_budget_tracking == "nao"`
- **Acao:** PAUSAR. Privacy guarantee broken.

### R14 — Sub-processor sem DPA
- **Padrao:** `sub_processors_active == true AND dpa_per_sub_processor == "nao"`
- **Acao:** PAUSAR. GDPR Art 28 fail.

### R15 — Sem notification of changes em sub-processors
- **Padrao:** `sub_processors_active == true AND change_notification == "nao"`
- **Acao:** AVISAR. Customer right-to-object impossivel.

### R16 — KMS gerenciado vendor em healthcare/financial
- **Padrao:** `regulated_industry == true AND kms == "vendor_managed"`
- **Acao:** AVISAR. Compliance audit risk.

### R17 — Tenant_id filter ausente em retrieve
- **Padrao:** `multi_tenant_retrieval == true AND tenant_id_filter == "nao"`
- **Acao:** PAUSAR. Cross-tenant leakage.

### R18 — DSAR manual em > 100 requests/year
- **Padrao:** `dsar_volume > 100_per_year AND dsar_automation == "manual"`
- **Acao:** AVISAR. 30-day SLA compromise.

### R19 — Sem GPC em California users
- **Padrao:** `california_users == true AND gpc_signal == "nao"`
- **Acao:** PAUSAR. CCPA fail.

### R20 — Data Discovery ausente em multi-source PII
- **Padrao:** `pii_sources > 10 AND data_discovery_tool == "nao"`
- **Acao:** AVISAR. Inventory gap.

### R21 — Privacy by Design "sistemica" sem framework adoption
- **Padrao:** `privacy_design == "sistemica" AND framework_adoption == "ad_hoc"`
- **Acao:** AVISAR. Privacy theatre.

### R22 — Watermarking ausente em LLM AI-generated content
- **Padrao:** `ai_generated_content == true AND watermarking == "nao"`
- **Acao:** AVISAR. Provenance tracking gap.

### R23 — Federated Learning sem secure aggregation
- **Padrao:** `federated_learning_used == true AND secure_aggregation == "nao"`
- **Acao:** AVISAR. Membership inference risk.

### R24 — Sem Schrems II evaluation em US-based sub-processors
- **Padrao:** `eu_users == true AND us_sub_processors > 0 AND schrems_evaluation == "nao"`
- **Acao:** PAUSAR. Transfer compliance fail.

### R25 — Per-field justification ausente em data minimization audit
- **Padrao:** `data_minimization_claim == true AND per_field_justification == "nao"`
- **Acao:** AVISAR. Audit fail.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-28-privacy/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 28)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-28/`
- **Agente da lente:** `agents/modeling/wave-1/lens-28-privacy.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (Padrao C antigo — Eixos consumidos + Arquetipos F2/F3/F4). |
| 1.1.0 | 2026-05-28 | Normalizacao para padrao canonico v1.13.0+ (Padrao A — 2 tabelas explicitas). Eixos canonicos extraidos do DAG (7) + Eixos novos v1.13.0+ (40) = 47 eixos completos sincronizados. 7 arquetipos canonicos A-G (Startup Privacy Minima, Scale-Up Estruturada, Mature Enterprise Comprehensive, AI-Native, Privacy-First Cookieless Cross-Border, Healthcare/Financial Regulated, Cross-Border Multi-Region). 12 categorias anti-padroes cruzados. 9 categorias heuristicas. 25 regras invalidas R1-R25. |
