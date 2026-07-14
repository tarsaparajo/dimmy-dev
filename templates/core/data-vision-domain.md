---
core_artifact_id: "data-vision-{domain-id}"
canonical_topic: "data_vision"
data_vision_doc_kind: "domain"
domain_id: "{um dos 11 domain_id canonicos}"
applicability_status: "{active | not_applicable}"
enrichment_status: "{listed_only | fully_enriched | canonized}"
analytics_posture_declared: "{basic_telemetry | product_analytics | data_driven_experimentation | null}"
created_at: "{ISO-8601}"
last_updated_at: "2026-07-14T04:26:11+00:00"
briefing_version_at_creation: "{X.Y.Z}"
briefing_version_at_last_update: "0.3.0"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
related_lenses: ["lens-03-data", "lens-26-analytics"]
canonical_description: "{1-2 linhas: superficie de dados coberta por este dominio}"
---

# Data Vision — {Titulo do dominio}

**Status de enriquecimento:** {listed_only | fully_enriched | canonized}.
**Postura analitica neste projeto:** {basic_telemetry | product_analytics | data_driven_experimentation}.
**Briefing:** v{X.Y.Z}.

## Funcao no projeto

{2-4 paragrafos densos sobre como este dominio de dados se manifesta no sistema real. Tecnico, denso, ancora cada medida num dataset/fluxo/fronteira concreto.}

## Medidas

- **{Pratica}** — {1-3 linhas: risco de dados mitigado + contexto real} — {dataset/fluxo/fronteira} — [declarado|foresight, P0/P1/P2]
- **{Pratica}** — {...} — {dataset/fluxo/fronteira} — [declarado|foresight, P0/P1/P2]

## Stack bindings

> Preencher SO quando a stack foi declarada. Senao, omitir (medidas ficam agnosticas).

- **{ferramenta declarada}** — {como instancia; artefato concreto resolvido na modelagem (Lente 3/26)}.

## Fronteira / dono downstream

> Do `_boundary-map.md`: o que este dominio decide (postura) vs o que a lente/capacidade downstream materializa.

- {lente/capacidade que materializa} — {o que ela owna e este dominio NAO}.

## Anti-padroes possiveis neste projeto

- **{anti-padrao}:** {risco contextualizado}. Mitigacao geral: {linha}.

## Cross-references com outras lentes

- **Lente {N1}:** {ponto de cruzamento}.

> Para detalhamento na modelagem (Lente {N}):
> - {ponto 1 a destrinchar}.
