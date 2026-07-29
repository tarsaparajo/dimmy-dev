---
core_artifact_id: "compliance-posture-decisions"
canonical_topic: "compliance"
compliance_doc_kind: "posture_decisions"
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
canonical_description: "Postura regulatória declarada pelo operador (C1-C3) — jurisdições, regime, ambição de evidência."
---

# Postura Regulatória Declarada (C1-C3)

> Registro do **pré-gate leve** de postura regulatória — 3 decisões capturadas antes do enrich. **Não-bloqueante** ("captura, não pergunta": o agente propõe default + recomendação; o que o operador não decidir, o agente decide e destaca). Alimenta `_regime-map.md`, a aplicabilidade dos 12 Compliance Domains e a intensidade do `_obligation-register.md`. Consumido pela Lente 20 (Governance) como fonte primária, e pelas Lentes 28 (Privacy) e 16 (Risks), após `/canonize`.

## C1 — Jurisdições e mercados-alvo

**Pergunta:** sobre quais jurisdições e sobre qual setor de atuação este produto opera?

Minerado de `metadata.yaml#product_locales` + briefing (jurisdições incidentes + setor).

| Jurisdição / mercado candidato | Incide? | Fonte da evidência |
|--------------------------------|---------|--------------------|
| {ex.: BR} | {sim/não} | {`product_locales` \| briefing §{...} \| inferido do público-alvo} |
| {ex.: UE/EEA} | {sim/não} | {...} |
| {ex.: US (federal + estadual)} | {sim/não} | {...} |

- **Setor de atuação:** {genérico \| comércio ao consumidor \| financeiro/pagamentos \| saúde \| educação \| público \| outro}.
- **Escolha:** {resumo em 1 linha}. **Quem decidiu:** {operador | agente-default}. **Racional:** {...}.

## C2 — Postura de regime

**Pergunta:** que nível de conformidade o produto persegue neste momento?

| Opção | Descrição |
|-------|-----------|
| (a) mínimo legal | cumprir o que a lei exige do produto, sem antecipar exigência de mercado |
| (b) padrão de mercado | o que compradores e parceiros esperam de um produto do gênero, além do mínimo |
| (c) indústria regulada | evidence-first — cada obrigação nasce com prova auditável associada |

**Escolha:** {a|b|c}. **Quem decidiu:** {operador | agente-default}. **Racional:** {...}. Esta é a decisão que grava `regime_posture_declared` no frontmatter de todos os docs de `core/compliance/`.

## C3 — Ambição de evidência/auditabilidade

**Pergunta:** que grau de prova o produto precisa conseguir apresentar sobre o que fez?

| Opção | Descrição |
|-------|-----------|
| (a) registro básico | logs operacionais bastam; nenhuma trilha desenhada para auditoria externa |
| (b) trilha auditável dos eventos regulados | eventos regulados registrados com ator, momento e imutabilidade prática |
| (c) certification-ready | trilha desenhada para atestado externo (SOC 2 / ISO 27001) desde já |

**Escolha:** {a|b|c}. **Quem decidiu:** {operador | agente-default}. **Racional:** {...}.

---

## Nota de reciprocidade com `core/security/_posture-decisions.md`

Quando `core/security/_posture-decisions.md` já existe, **C1 é minerado do S1** (jurisdições e regimes de compliance) em vez de recapturado — o operador não responde duas vezes à mesma pergunta; divergência entre S1 e C1 é reconciliada com human-gate e o registro mais recente prevalece. A recíproca também vale: **a partir de v1.68.0, o S1 do `/security` passa a minerar C1** quando `core/compliance/` existe, tratando esta pasta como a fonte da jurisdição e do regime, e reservando ao S1 apenas a leitura de superfície de ameaça.

> Estas decisões orientam a aplicabilidade e a intensidade dos 12 Compliance Domains e a profundidade do foresight regulatório. Não congelam stack nem redigem peça legal; a decisão de produto é sempre do operador (Princípio 1).
