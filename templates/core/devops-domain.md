---
core_artifact_id: "devops-{domain-id}"
canonical_topic: "devops_architecture"
devops_doc_kind: "domain"
domain_id: "{um dos 12 domain_id canonicos}"
applicability_status: "{active | not_applicable}"
enrichment_status: "{listed_only | fully_enriched | canonized}"
platform_archetype_declared: "{cloud_primitives | managed_paas | hybrid | container_platform | null}"
created_at: "{ISO-8601}"
last_updated_at: "2026-07-13T22:04:56+00:00"
briefing_version_at_creation: "{X.Y.Z}"
briefing_version_at_last_update: "0.3.0"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
related_lenses: ["lens-23-platform", "lens-25-release"]
canonical_description: "{1-2 linhas: superficie de entrega coberta por este dominio}"
---

# DevOps — {Titulo do dominio}

**Status de enriquecimento:** {listed_only | fully_enriched | canonized}.
**Arquetipo de plataforma neste projeto:** {cloud primitives | managed PaaS | hybrid | container platform}.
**Briefing:** v{X.Y.Z}.

## Funcao no projeto

{2-4 paragrafos densos sobre como este dominio de entrega se manifesta no sistema real. Tecnico, denso, ancora cada medida numa superficie/ambiente concreto.}

## Medidas

- **{Pratica}** — {1-3 linhas: risco de entrega mitigado + contexto real} — {superficie/ambiente} — [declarado|foresight, P0/P1/P2]
- **{Pratica}** — {...} — {superficie/ambiente} — [declarado|foresight, P0/P1/P2]

## Stack bindings

> Preencher SO quando a plataforma foi declarada nos sinais. Senao, omitir (medidas ficam agnosticas).

- **{ferramenta declarada}** — {como instancia as medidas deste dominio; sintaxe literal resolvida via Context7 na implementacao pelo impl-devops}.

## Anti-padroes possiveis neste projeto

{Recombinacao cirurgica do catalogo canonico (skill `devops-delivery-domains`) com o contexto — linhas gerais para o operador se atentar na modelagem (Lente 23/25).}

- **{anti-padrao}:** {risco contextualizado}. Mitigacao geral: {linha}.

## Cross-references com outras lentes

- **Lente {N1}:** {ponto de cruzamento}.

> Para detalhamento na modelagem (Lente {N}):
> - {ponto 1 a destrinchar}.
> - {ponto 2 a destrinchar}.
