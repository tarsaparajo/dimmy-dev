---
core_artifact_id: "compliance-regime-map"
canonical_topic: "compliance"
compliance_doc_kind: "regime_map"
domain_id: null
enrichment_status: "{fully_enriched | canonized}"
regime_posture_declared: "{minimo_legal | padrao_mercado | industria_regulada}"
created_at: "{ISO-8601}"
last_updated_at: "{ISO-8601}"
briefing_version_at_creation: "{X.Y.Z}"
briefing_version_at_last_update: "{X.Y.Z}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-20-governance", "lens-28-privacy", "lens-16-risks"]
canonical_description: "Matriz canônica regime × jurisdição × aplicabilidade × domínios afetados × gatilho no produto."
---

# Mapa de Regimes (matriz canônica)

> {Banner de modo: `Modo: enrich (fully_enriched) — materializado a partir do briefing v{X.Y.Z}.` OU `Canonizado no briefing v{X.Y.Z}.`}

> **Este é o mapa de incidência.** Cada linha responde a uma pergunta só: *por que este regime alcança este produto?* O **gatilho** é a resposta — um fato concreto do produto (um dado coletado, um mercado servido, um fluxo de dinheiro, uma decisão automatizada), nunca "porque é boa prática". Regime sem gatilho identificável não entra na matriz de incidentes: vai para a seção de avaliados e não incidentes.

## Regimes incidentes

| Regime | Jurisdição | Aplicabilidade | Domínios afetados | Gatilho no produto |
|--------|-----------|----------------|-------------------|--------------------|
| {ex.: LGPD} | {BR} | {integral \| parcial} | {privacy-data-protection-regimes, records-evidence-audit-trail} | {ex.: cadastro com CPF e e-mail de titulares no Brasil} |
| {ex.: GDPR} | {UE/EEA} | {integral \| parcial} | {privacy-data-protection-regimes, cross-border-transfer-residency} | {ex.: locale `pt-PT` ativo + oferta de bens a titulares na UE} |
| {ex.: WCAG 2.2 AA (via LBI/EAA)} | {BR / UE} | {integral} | {accessibility-inclusion} | {ex.: superfície web pública de uso obrigatório para contratar} |
| {ex.: PCI-DSS SAQ-A} | {global} | {parcial} | {sector-financial-payments} | {ex.: checkout redirecionado ao PSP, sem tocar PAN} |
| {...} | {...} | {integral \| parcial \| condicional} | {...} | {...} |

> **Aplicabilidade parcial** exige dizer *qual recorte* incide (ex.: SAQ-A e não SAQ-D porque o cartão nunca transita pelo produto). Recorte não declarado vira foresight-gap P0.

## Regimes avaliados e NÃO incidentes

> Nunca omitidos. Um regime avaliado e descartado é informação de mesma qualidade que um regime incidente — impede que a modelagem reabra a discussão do zero e documenta a fronteira que, se o produto cruzar, faz o regime passar a incidir.

| Regime | Jurisdição | Por que não incide | O que faria passar a incidir |
|--------|-----------|--------------------|------------------------------|
| {ex.: HIPAA} | {US} | {não há PHI nem relação com covered entity} | {ex.: integrar prontuário ou atender operadora de saúde nos EUA} |
| {ex.: CCPA/CPRA} | {US-CA} | {abaixo dos limiares de receita/volume de titulares} | {ex.: ultrapassar o limiar de titulares residentes na Califórnia} |
| {...} | {...} | {...} | {...} |

## Regimes em horizonte

> Regimes que **entram em vigor** dentro do horizonte de vida do produto, ou que se tornam **prováveis** quando ele crescer na direção já declarada no briefing. Entram aqui para que a modelagem decida antecipar ou aceitar o débito conscientemente — não para virar escopo silencioso.

| Regime | Jurisdição | Quando / sob que condição | Domínios que passariam a ser afetados | Custo de antecipar agora |
|--------|-----------|---------------------------|---------------------------------------|--------------------------|
| {ex.: EU AI Act — obrigações de sistema de alto risco} | {UE} | {ex.: vigência escalonada + classificação do caso de uso} | {ai-governance-algorithmic-accountability} | {baixo \| médio \| alto — 1 linha} |
| {ex.: SOC 2 Type II} | {contratual} | {ex.: primeiro cliente enterprise exigir atestado} | {certifications-attestations, records-evidence-audit-trail} | {...} |
| {...} | {...} | {...} | {...} | {...} |

---

> Esta matriz é a fonte da aplicabilidade dos 12 Compliance Domains e da coluna `Regime` do `_obligation-register.md`. A **modelagem** da conformidade (controle → requisito, RACI, cadência, prova) é da **Lente 20 (Governance)**, que consome este mapa como fonte primária.
