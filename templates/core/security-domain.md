---
core_artifact_id: "security-domain-{domain_id}-{nanoid}"
canonical_topic: "security"
security_doc_kind: "domain"
domain_id: "{domain_id}"
applicability_status: "active"
enrichment_status: "{status}"
archetype_identified: "{archetype}"
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: [{lenses}]
file_kind: "security_domain"
---

# Security — {domain_title}

> **Materializado por:** `briefing-security` ({list_only_mode | enrich_mode}).
> **Skill protocolar canonica fonte:** `security-domains`.
> **Briefing fonte:** v{briefing_version}.
> **Dominio:** `{domain_id}` — status `{applicability_status}`.

## Funcao no projeto

{2-4 linhas densas sobre como este dominio de seguranca se manifesta no projeto especifico — o que ele protege, contra qual classe de ameaca, e por que e aplicavel a este arquetipo.}

## Medidas

Formato canonico: `- **{Controle}** — {ameaca + contexto} — {superficie} — [declarado|foresight, P0/P1/P2]`

- **{Controle_1}** — {1-3 linhas descrevendo a ameaca que mitiga e o contexto deste projeto} — {superficie afetada} — [declarado, P0]
- **{Controle_2}** — {1-3 linhas descrevendo a ameaca que mitiga e o contexto deste projeto} — {superficie afetada} — [foresight, P1]
- **{Controle_3}** — {1-3 linhas descrevendo a ameaca que mitiga e o contexto deste projeto} — {superficie afetada} — [foresight, P2]

## Anti-padroes possiveis neste projeto

{Anti-padroes concretos deste dominio que o projeto pode incorrer — ex.: segredo hardcoded, validacao apenas no client, trust boundary implicito, fail-open em erro de auth. Cada um com 1 linha de contexto.}

## Cross-references com outras lentes

{Lentes consumidoras deste dominio + pontos de cruzamento — ex.: Lente 28 para retencao de PII, Lente 20 para fluxo de sessao, Lente 17 para trilha de auditoria.}

> Para detalhamento na modelagem (Lente {N}): {pontos a destrinchar — controles a especificar, decisoes adversariais a travar, foresight-gaps a resolver}.
