---
core_artifact_id: "security-posture-decisions"
canonical_topic: "security"
security_doc_kind: "posture_decisions"
domain_id: null
enrichment_status: "{fully_enriched | canonized}"
archetype_identified: "{arquetipo de postura}"
created_at: "{ISO-8601}"
last_updated_at: "2026-07-13T22:41:56+00:00"
briefing_version_at_creation: "{X.Y.Z}"
briefing_version_at_last_update: "0.3.0"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
related_lenses: ["lens-16-risks", "lens-28-privacy", "lens-20-governance"]
canonical_description: "Postura de seguranca declarada pelo operador (S1-S3) — jurisdicoes/regimes, authn, apetite de risco."
---

# Postura de Seguranca Declarada (S1-S3)

> Registro do **pre-gate leve** de postura de seguranca — 3 decisoes capturadas do operador antes do enrich. **Nao-bloqueante** (o enrich prossegue com defaults + recomendacao "captura, nao pergunta"). Alimenta `_threat-model.md` + Domain 11 (`privacy-compliance`) + a intensidade dos dominios. Consumido pela Lente 20 (Governance) + Lente 16 (Risks) + Lente 28 (Privacy) apos `/canonize`.

## S1 — Jurisdicoes e regimes de compliance

**Pergunta:** quais jurisdicoes e regimes regulatorios incidem sobre o produto?

- **Jurisdicoes / locales:** {ex: BR (LGPD), UE (GDPR), US-CA (CCPA/CPRA) — minerado de `metadata.yaml#product_locales`}.
- **Regimes setoriais:** {ex: HIPAA (saude), PCI-DSS (pagamento com cartao), SOC 2 / ISO-27001 (B2B enterprise), nenhum}.
- **Escolha:** {resumo}. **Quem decidiu:** {operador | agente-default}. **Racional:** {...}.

## S2 — Postura de authenticacao

**Pergunta:** de onde vem a identidade dos usuarios?

| Opcao | Descricao |
|-------|-----------|
| (a) own-auth | authn proprio (password/passwordless), o produto opera credenciais |
| (b) managed IdP | Clerk/Auth0/Cognito/Firebase Auth — provedor gerenciado |
| (c) platform auth | RLS-style do PaaS (ex: Supabase Auth), authn embutido na plataforma |

**Escolha:** {a|b|c}. **Quem decidiu:** {operador | agente-default}. **Racional:** {...}.

## S3 — Apetite de risco / intensidade

**Pergunta:** qual a intensidade de hardening proporcional ao risco do produto?

| Opcao | Descricao |
|-------|-----------|
| (a) minima | MVP/interno/baixo dado sensivel — controles fundamentais |
| (b) media | produto publico com PII — hardening padrao + foresight P0/P1 |
| (c) alta | dados sensiveis/pagamentos/regulado — defesa em profundidade + P2 |

**Escolha:** {a|b|c}. **Quem decidiu:** {operador | agente-default}. **Racional:** {...}.

---

> Estas decisoes orientam a intensidade dos 12 Security Domains e a profundidade do threat model. Nao-vinculantes de stack; a decisao de produto e sempre do operador (Principio 1).
