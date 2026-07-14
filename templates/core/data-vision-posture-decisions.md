---
core_artifact_id: "data-vision-posture-decisions"
canonical_topic: "data_vision"
data_vision_doc_kind: "posture_decisions"
domain_id: null
enrichment_status: "{fully_enriched | canonized}"
analytics_posture_declared: "{basic_telemetry | product_analytics | data_driven_experimentation}"
created_at: "{ISO-8601}"
last_updated_at: "2026-07-14T04:26:30+00:00"
briefing_version_at_creation: "{X.Y.Z}"
briefing_version_at_last_update: "0.3.0"
pointed_from_briefing: false
pointed_from_anchors: []
related_lenses: ["lens-03-data", "lens-26-analytics"]
canonical_description: "Postura de dados & analytics declarada pelo operador (V1-V3) — nao-bloqueante."
---

# Postura de Dados & Analytics Declarada (V1-V3)

> Registro do **pre-gate leve** — 3 decisoes capturadas antes do enrich. **Nao-bloqueante** ("captura, nao pergunta": defaults + recomendacao; o que o operador nao decidir, o agente decide e destaca). Alimenta a aplicabilidade e a intensidade dos 11 Data Domains. Consumido pelas Lentes 3 (Data) + 26 (Analytics) apos `/canonize`.

## V1 — Postura analitica

**Pergunta:** que nivel de analytics o produto persegue?

| Opcao | Descricao |
|-------|-----------|
| (a) telemetria basica | logs + metricas operacionais; sem analytics de produto |
| (b) analytics de produto formal | tracking plan + product analytics (Amplitude/Mixpanel/PostHog) |
| (c) data-driven com experimentacao | analytics + A/B + warehouse + semantic layer |

**Escolha:** {a|b|c}. **Quem decidiu:** {operador | agente-default}. **Racional:** {minerado do briefing + architecture-vision}.

## V2 — Separacao OLTP/OLAP

| Opcao | Descricao |
|-------|-----------|
| (a) unificado | o banco transacional serve os relatorios por enquanto |
| (b) separar ao escalar | plano analitico previsto, mas nao agora |
| (c) plano analitico desde ja | warehouse/lakehouse separado do OLTP |

**Escolha:** {a|b|c}. **Quem decidiu:** {operador | agente-default}. **Racional:** {...}.

## V3 — Ambicao data-as-product

| Opcao | Descricao |
|-------|-----------|
| (a) nenhuma | dados sao subproduto interno |
| (b) contratos em fronteiras-chave | data products pontuais com ownership |
| (c) data mesh | dados como produto de primeira classe, federado por dominio |

**Escolha:** {a|b|c}. **Quem decidiu:** {operador | agente-default}. **Racional:** {...}.

---

> Estas decisoes orientam a intensidade dos 11 Data Domains e a profundidade do foresight. Nao congelam stack; a decisao de produto e sempre do operador (Principio 1).
