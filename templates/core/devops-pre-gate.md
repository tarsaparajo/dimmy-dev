---
core_artifact_id: "devops-decisions-pre-gate"
canonical_topic: "devops_architecture"
devops_doc_kind: "pre_gate_decisions"
domain_id: null
binding_status: "non_binding_signal"
enrichment_status: "{fully_enriched | canonized}"
platform_archetype_declared: "{cloud_primitives | managed_paas | hybrid | container_platform}"
created_at: "{ISO-8601}"
last_updated_at: "2026-07-13T22:05:32+00:00"
briefing_version_at_creation: "{X.Y.Z}"
briefing_version_at_last_update: "0.3.0"
pointed_from_briefing: false
pointed_from_anchors: []
related_lenses: ["lens-23-platform", "lens-25-release"]
canonical_description: "Registro do pre-gate D1-D5 de postura de plataforma (nao-vinculante; D1 obrigatorio)."
---

# Pre-gate de Postura de Plataforma (D1-D5)

> **Nao-vinculante.** Estas decisoes orientam a escrita firme da postura de entrega, mas **nenhuma congela stack** — o Stack Gate (Onda 7-8) e o freeze. D1 (arquetipo de plataforma) e **obrigatoria**: sem ela, o `/devops enrich` bloqueia.

## D1 — Arquetipo de plataforma  `[OBRIGATORIA]`

**Pergunta:** onde e como as cargas executam em producao?

| Opcao | Descricao |
|-------|-----------|
| (a) cloud primitives | AWS/GCP/Azure + IaC completo; o time opera a infra |
| (b) managed PaaS | Vercel/Railway/Fly/Supabase; a plataforma opera a infra |
| (c) hibrido | PaaS para frontend/db + cloud primitives para workers |
| (d) container platform | K8s/ECS/Fargate |

**Escolha:** {a|b|c|d}. **Quem decidiu:** operador. **Racional:** {minerado do briefing + architecture-vision + observacao do operador}.

## D2 — Topologia de ambientes e promocao

**Pergunta:** quantos ambientes e como a mudanca sobe?

| Opcao | Descricao |
|-------|-----------|
| (a) dev/prod minimo | dois ambientes |
| (b) dev/staging/prod | tres ambientes |
| (c) + ephemeral/preview | preview efemero por PR |

**Escolha:** {a|b|c}. **Quem decidiu:** {operador | agente-default}. **Racional:** {...}.

## D3 — Postura de entrega

| Opcao | Descricao |
|-------|-----------|
| (a) continuous deployment | trunk-based, deploy automatico apos gates verdes |
| (b) continuous delivery | com approval gate antes de prod |
| (c) release train | cadencia fixa de release |

**Escolha:** {a|b|c}. **Quem decidiu:** {operador | agente-default}. **Racional:** {...}.

## D4 — Postura de IaC/GitOps

| Opcao | Descricao |
|-------|-----------|
| (a) IaC completo + GitOps | toda infra em codigo + estado reconciliado |
| (b) IaC parcial | com excecao documentada |
| (c) plataforma gerencia | config-as-code minimo (tipico de PaaS) |

**Escolha:** {a|b|c}. **Quem decidiu:** {operador | agente-default}. **Racional:** {...}.

## D5 — Postura de operacao

| Opcao | Descricao |
|-------|-----------|
| (a) time dedicado/on-call | rotacao formal, paging |
| (b) solo/dev-operado | automacao maxima, superficie operacional minima |
| (c) managed/terceirizado | SLA do provedor + escalacao |

**Escolha:** {a|b|c}. **Quem decidiu:** {operador | agente-default}. **Racional:** {...}.

---

> Sinais concretos de stack citados durante o pre-gate foram capturados em `_platform-signals.md` (nao-vinculantes, com `signal_class`).
