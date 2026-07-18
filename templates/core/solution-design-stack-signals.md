---
core_artifact_id: solution-design-{capability}-{run_id}-stack-signals-{nanoid}
canonical_topic: "solution_design"
type: core_artifact
core_kind: freeform
file_kind: solution_design_stack_signals
design_run_id: "{run_id}"
design_target:
  capability_slug: "{capability}"
  feature_statement: "{feature em uma frase}"
  source_anchor: "{core/product-vision/...#feature | briefing/parts/...#feature}"
non_binding_upstream: true
immutable_run: true
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Stack Signals — {feature} ({capability})

> **Sinais de stack, NAO-VINCULANTES.** As bibliotecas/frameworks/produtos citados durante o desenho de algoritmo vivem aqui, fora do corpo do `_solution-design.md` (que nomeia so tecnicas/algoritmos — vocabulario de mercado, P4). Isto isola o "candidato de biblioteca" da decupagem cega a stack. **O Stack Gate e quem decide** — estes sao insumos, nunca congelamento.

## Sinais por stage

| Stage | Sub-problema | Biblioteca/produto candidato | Racional (nao-vinculante) |
|-------|--------------|------------------------------|---------------------------|
| S2.1 {nome} | {sub-problema} | {biblioteca/produto} | {por que e candidato — maturidade, fit, custo} |

## Nota de fronteira

- Estes sinais **nao** substituem o Stack Gate. Quando a modelagem chegar ao Stack Gate (entre Onda 7 e Onda 8), as escolhas concretas sao decididas la, com ADR, dentro das restricoes da arquitetura ja travada.
- Um sinal citado aqui e "entrada, nao decisao" — o gate pondera junto com as modelagens e pode divergir com racional proprio (mesma doutrina do `mentioned` no Stack Gate).
