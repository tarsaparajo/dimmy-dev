---
core_artifact_id: component-orchestration-{process}-{run_id}-stack-signals-{nanoid}
canonical_topic: "component_orchestration"
type: core_artifact
core_kind: freeform
file_kind: component_orchestration_stack_signals
orchestration_run_id: "{run_id}"
process_target:
  process_slug: "{process}"
  process_statement: "{o processo em uma frase}"
  source_anchor: "{briefing/parts/...#processo | core/product-vision/...#processo}"
non_binding_upstream: true
immutable_run: true
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Stack Signals — {process_statement} (`{process}`)

> **Sinais de stack, NÃO-VINCULANTES.** Os brokers/workflow-engines/produtos citados durante o mapeamento da orquestração vivem aqui, fora do corpo do `_component-orchestration.md` (que nomeia só padrões de orquestração — vocabulário de mercado, P4: saga orquestrada/coreografada, outbox, circuit breaker, compensating transaction). Isto isola o "candidato de engine" do mapa cego a stack. **O Stack Gate é quem decide** — estes são insumos, nunca congelamento.

## Sinais por passo/aspecto

| Passo / aspecto | Necessidade | Broker/engine candidato | Racional (não-vinculante) |
|-----------------|-------------|-------------------------|---------------------------|
| S3 {orquestração} | {coordenação central da saga} | {Temporal / Step Functions / Camunda} | {maturidade, fit, custo} |
| {mensageria} | {evento entre componentes} | {Kafka / RabbitMQ / SQS} | {...} |
| {outbox} | {entrega confiável de evento} | {outbox + CDC} | {...} |

## Nota de fronteira

- Estes sinais **não** substituem o Stack Gate. Quando a modelagem chegar ao Stack Gate (entre Onda 7 e Onda 8), as escolhas concretas de broker/engine são decididas lá, com ADR, dentro das restrições da arquitetura já travada.
- Um sinal citado aqui é "entrada, não decisão" — o gate pondera junto com as modelagens (Lente 13/11 sobretudo) e pode divergir com racional próprio (mesma doutrina do `mentioned` no Stack Gate).
