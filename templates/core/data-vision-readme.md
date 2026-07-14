---
core_artifact_id: "data-vision-readme"
canonical_topic: "data_vision"
data_vision_doc_kind: "readme"
domain_id: null
enrichment_status: "{listed_only | fully_enriched | canonized}"
analytics_posture_declared: "{basic_telemetry | product_analytics | data_driven_experimentation | null}"
created_at: "{ISO-8601}"
last_updated_at: "2026-07-14T04:25:50+00:00"
briefing_version_at_creation: "{X.Y.Z}"
briefing_version_at_last_update: "0.3.0"
pointed_from_briefing: false
pointed_from_anchors: []
related_lenses: ["lens-03-data", "lens-26-analytics"]
canonical_description: "{1-2 linhas: postura de dados & analytics transversal do projeto}"
---

# Data & Analytics Vision — {Nome do Projeto}

> {Banner de modo: `Modo: list-only ...` OU `Modo: enrich (fully_enriched) ...` OU `Canonizado no briefing v{X.Y.Z}`}

## Postura analitica (pre-gate V1-V3)

| Decisao | Escolha | Quem decidiu |
|---------|---------|--------------|
| V1 — Postura analitica | {telemetria basica \| analytics de produto \| data-driven com experimentacao} | {operador \| agente-default} |
| V2 — Separacao OLTP/OLAP | {unificado \| separar ao escalar \| plano analitico desde ja} | {operador \| agente-default} |
| V3 — Ambicao data-as-product | {nenhuma \| contratos em fronteiras-chave \| data mesh} | {operador \| agente-default} |

> Registro completo em `_posture-decisions.md`.

## Fronteiras consumidas (insumos)

- **core/architecture-vision/** — {tecido de dados macro}.
- **core/system-planes/** — {planes Persistence ⑬ + Context Assembly ⑥ como fronteira runtime}.
- **core/harness/** — {dimensao Memory — memoria de agente, fronteira}.

> O contrato de fronteira completo (quem owna o que downstream) esta em `_boundary-map.md`.

## Dominios de dados aplicaveis

| # | Dominio | Aplicavel? | Evidencia / Justificativa |
|---|---------|-----------|---------------------------|
| 1 | data-plane-topology | {sim/nao} | {...} |
| 2 | product-signal-strategy | {sim/nao} | {...} |
| 3 | data-product-catalog | {sim/nao} | {...} |
| 4 | data-contract-posture | {sim/nao} | {...} |
| 5 | data-quality-doctrine | {sim/nao} | {...} |
| 6 | lineage-provenance-scope | {sim/nao} | {...} |
| 7 | experimentation-readiness | {sim/nao} | {...} |
| 8 | analytical-activation-loop | {sim/nao} | {...} |
| 9 | data-retention-tiering-intent | {sim/nao} | {...} |
| 10 | ai-data-provenance | {sim/nao} | {...} |
| 11 | cross-surface-data-consistency | {sim/nao} | {...} |

## Mapa de fluxo de dados

> Diagrama macro em `_data-flow-map.md` (fontes -> ingestao -> plano transacional -> ELT/streaming -> plano analitico -> ativacao + corpora de IA).

## Foresight-gaps abertos (P0 nao-cravados)

- {gap P0 foresight — permanece rastreavel ate a modelagem (Lente 3/26) fecha-lo (doutrina foresight-gap-nao-silenciado)}.
