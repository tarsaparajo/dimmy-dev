---
core_artifact_id: "devops-readme"
canonical_topic: "devops_architecture"
devops_doc_kind: "readme"
domain_id: null
enrichment_status: "{listed_only | fully_enriched | canonized}"
platform_archetype_declared: "{cloud_primitives | managed_paas | hybrid | container_platform | null}"
created_at: "{ISO-8601}"
last_updated_at: "2026-07-13T22:04:39+00:00"
briefing_version_at_creation: "{X.Y.Z}"
briefing_version_at_last_update: "0.3.0"
pointed_from_briefing: false
pointed_from_anchors: []
related_lenses: ["lens-23-platform", "lens-25-release"]
canonical_description: "{1-2 linhas: postura de entrega transversal do projeto}"
---

# DevOps & Delivery — {Nome do Projeto}

> {Banner de modo: `Modo: list-only ...` OU `Modo: enrich (fully_enriched) ...` OU `Canonizado no briefing v{X.Y.Z}`}

## Arquetipo de plataforma

**{cloud primitives | managed PaaS | hibrido | container platform}** — {1-2 linhas do porque, minerado do pre-gate D1 + insumos}.

## Resumo das decisoes de postura (pre-gate D1-D5)

| Decisao | Escolha | Quem decidiu |
|---------|---------|--------------|
| D1 — Arquetipo de plataforma | {...} | operador |
| D2 — Topologia de ambientes | {...} | {operador \| agente-default} |
| D3 — Postura de entrega | {...} | {operador \| agente-default} |
| D4 — Postura IaC/GitOps | {...} | {operador \| agente-default} |
| D5 — Postura de operacao | {...} | {operador \| agente-default} |

> Registro completo em `_decisions-pre-gate.md`.

## Insumos transversais consumidos

- **core/architecture-vision/** — {tecido de infra + espinha de execucao consumidos}.
- **core/system-planes/** — {planes Operations/Cross-Cutting/Observability consumidos}.
- **core/harness/** — {Cross-Cutting CI/CD para artefatos de harness}.

## Dominios de entrega aplicaveis

| # | Dominio | Aplicavel? | Evidencia / Justificativa |
|---|---------|-----------|---------------------------|
| 1 | environment-topology-promotion | {sim/nao} | {citacao do briefing/core OU justificativa} |
| 2 | source-control-delivery-workflow | {sim/nao} | {...} |
| 3 | build-artifacts-registry | {sim/nao} | {...} |
| 4 | ci-quality-gates | {sim/nao} | {...} |
| 5 | cd-gitops-progressive-delivery | {sim/nao} | {...} |
| 6 | iac-provisioning-drift | {sim/nao} | {...} |
| 7 | runtime-platform-scaling | {sim/nao} | {...} |
| 8 | config-secrets-supply-chain | {sim/nao} | {...} |
| 9 | release-observability-incident | {sim/nao} | {...} |
| 10 | developer-experience-golden-paths | {sim/nao} | {...} |
| 11 | data-lifecycle-operations | {sim/nao} | {...} |
| 12 | cost-guardrails-finops | {sim/nao} | {...} |

## Invariantes de entrega

> Detalhe em `_delivery-invariants.md`.

- Build-once-promote-many · Zero ClickOps · OIDC > chaves long-lived · Rollback-first · Environment parity · Promotion auditavel · Segredo nunca em claro.

## Mapa de pipeline

> Diagrama macro em `_pipeline-map.md` (provisionamento -> build -> CI -> promotion -> CD -> operacao).

## Sinais de plataforma (nao-vinculantes)

> Detalhe em `_platform-signals.md`. Consumidos pelo Stack Gate (`operator_selected` = sugestao primaria; `mentioned` = entrada ponderada). **Nenhum congela stack.**

## Foresight-gaps abertos (P0 nao-cravados)

- {gap P0 foresight — permanece rastreavel ate a modelagem fecha-lo (doutrina foresight-gap-nao-silenciado)}.
