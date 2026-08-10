# Template: Task de Implementacao
# Localização (trunk): {project-slug}-brain/sdd/deliveries/{delivery-id}/tasks/task-{id}.md
# Localização (branch, v1.7.0+): {project-slug}-brain/sdd/branches/{NNN}-{branch-slug}/deliveries/{delivery-id}/tasks/task-{id}.md (NNN = indice cronologico zero-padded — ver _core/BRANCH_FOLDER_NAMING.md)
# Schema: schemas/sdd/task-schema.md
# Schemas do grafo: schemas/_graph/edge-schema.md, schemas/_graph/graph-snapshot-schema.md
# Anchor format: paths em sources[]/anchor_refs[]/manual_edges[] sao SEMPRE relativos ao Brain root (sem prefixo {slug}-brain/).

---
id: "task-{sequential-id}"
version: "0.1.0"
project_slug: "{project-slug}"
delivery_ref: "delivery-{id}"
slice_ref: "slice-{id}"
spec_ref: "slice-spec-{delivery-id}"
impl_plan_ref: "impl-plan-{delivery-id}"
date: "{ISO-8601}"
status: pending
# Terminais (v1.92.0+): `done` = o trabalho FOI feito; `superseded` = o trabalho
# NAO deve ser feito (fatia rescoped, irma absorveu, premissa caiu). Os dois
# fecham a delivery; nenhum outro fecha. `blocked` NAO e terminal — significa
# "parou e precisa de acao", que e o oposto de "deixou de ser necessario".
superseded_by: null               # obrigatorio quando status: superseded
superseded_reason: null           # absorbed_by_sibling | slice_rescoped | premise_refuted | duplicate | obsolete_by_decision | other
superseded_note: null

# Saida do bloqueio (v1.92.0+) — a metade que faltava. A ENTRADA exigia
# `blocked_reason` desde a v1.58.0; a saida nao exigia nada, e a task voltava
# a `in_progress` com registro identico ao de quem nunca bloqueou.
unblocked_at: null
unblocked_by: []                  # [{resolution, evidence, note}] — `evidence` SUSTENTA a
                                  #   resolucao (ancora/commit/run), nunca so a afirma

# history[] (v1.92.0+) — append-only; preserva o episodio que a limpeza
# obrigatoria do `blocked_reason` apagava. NUNCA e lido para decidir o estado
# atual: o estado atual e, e so, o campo `status` (regra 17 — uma fonte, um escritor).
history: []                       # [{at, from_status, to_status, reason, note, by}]

executor_type: human | ai_agent

# Ambiente da verificacao (v1.92.0+). Um teste que NAO ENCONTRA o ambiente que
# exige PASSA — o skip por dependencia ausente e a forma mais barata de verde
# falso que existe, e nao deixa rastro nenhum.
environment_required: []          # lista VAZIA e uma afirmacao ("nao exige nada"), nao um default
verification_environment: null    # local | ci | both — `both` exige evidencia DOS DOIS

# Active Track (Princípio 11 — resolucao de path antes da escrita)
active_track:
  type: "{trunk | branch}"
  branch_slug: "{branch-slug-or-null}"

# Fontes (artefatos do Brain que alimentaram esta task — alimenta o grafo)
sources:
  - path: "sdd/deliveries/{delivery-id}/slice-spec.md"
    type: spec
    description: "Spec de comportamento da fatia que esta task realiza"
  - path: "sdd/deliveries/{delivery-id}/impl-plan.md"
    type: sdd
    description: "Plano de implementacao da fatia"
  # adicione aqui ancoras especificas a esta task (lentes, ADRs, contratos)

# Anchor refs tipados (10 famílias canonicas — ver schemas/_graph/edge-schema.md)
# Preencher conforme aplicavel. Cada path eh relativo ao Brain root.
domain_refs: []      # lens-01-domain (conceitos de dominio tocados pela task)
behavior_refs: []    # lens-04-behavior (cenarios BDD cobertos pela task)
event_refs: []       # lens-11-events (eventos consumidos/emitidos)
data_refs: []        # lens-03-data (entidades/schemas tocados)
nfr_refs: []         # lens-17-observability / 21-harness / 19-cost (SLOs, observability hooks)
contract_refs: []    # sdd/contracts/ (contratos versionados consumidos)
adr_refs: []         # gates/{architecture|stack}/ (ADRs aplicaveis)
component_refs: []   # lens-07-components (componentes UI tocados)
privacy_refs: []     # lens-28-privacy (dados sensiveis tocados)
threat_refs: []      # lens-16-risks (ameacas e mitigacoes aplicaveis)

# Consumidores (codigo, testes, PRs — back-filled quando outros artefatos referenciarem)
consumers: []

# Edges manuais (depends_on outras tasks, invalidates, supersedes, derived_from, covers, tested_by)
# Tipos seguem catalogo canonico: schemas/_graph/edge-schema.md
manual_edges: []

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id de _graph/index.yaml consultado pela skill produtora ANTES do write.
# Sem evidence, impl-reviewer bloqueia (categoria graph_evidence_missing, severidade critical).
evidence:
  graph_snapshot:
    run_id: "{ULID|UUID do run_id de _graph/index.yaml}"
    consulted_at: "{ISO-8601}"
    stale_at_read: false                       # true se /brain-map check reportou diff e usuario optou prosseguir
---

## Nome

<!-- Nome imperativo: "Implementar...", "Criar...", "Testar..." -->

## Descricao

<!-- O que fazer -->

## Tipo

<!-- test | implementation | contract | spike | documentation | config -->

## Criterios de Aceitacao

<!-- Criterios locais com mapeamento para teste -->

## Ancoras na Spec

### Cenarios BDD
<!-- scenario_ids da slice-spec -->

### Invariantes
<!-- invariant_ids -->

### SLOs
<!-- slo_ids -->

## Referencias ao Brain

<!-- Paths ancora para leitura aprofundada -->

## Dependencias

<!-- Tasks anteriores, contratos necessarios, dependencias externas -->

## Definition of Done

### Universais
- [ ] Testes derivados da spec passam
- [ ] Spec atualizada se algo mudou
- [ ] ADRs locais escritos e linkados aos globais
- [ ] Telemetria conforme Lente 17
- [ ] Plano de rollback conforme Lente 25
- [ ] Rastreabilidade de cenarios BDD da Lente 4

### Condicionais (marcar quando aplicavel)
- [ ] PII: Lente 28 ativada
- [ ] Release nao-instantaneo: janela de coexistencia
- [ ] Componente estocastico: evals + golden dataset + guardrails + degradacao
- [ ] Cross-subsistema: politica de fluxo + testes de contrato
- [ ] Superficie frontend (v1.51.0+): fidelidade de art-direction + adaptacao responsiva multi-tier + motion/graphics conforme protocolo

## Secoes Condicionais

### AI Agent Contract (quando executor_type = ai_agent)

<!-- Contrato do agente: tools permitidas, guardrails, supervisao humana, limites de autonomia -->

### Design System (quando task toca componentes UI)

<!-- Sub-design-system ativo, tokens necessarios, hierarquia de componentes, Storybook -->

### Frontend Profile (v1.51.0+, quando task toca superficie com motion/graphics/responsividade)

<!-- Derivado de slice-spec#frontend_profile: motion_class (none/micro/narrative/immersive),
     graphics_class (dom_css/canvas_2d/webgl_shader/scene_3d), smooth_scroll, tiers_in_scope
     (wide/medium/compact), protocol_refs (animation-implementation-protocol / shader-implementation-protocol),
     stack_adr_ref (ADR de Stack Gate que congelou a lib de rendering-tech/motion — lens-07 Fase 2). -->

### Stochastic Boundary (quando task toca componentes estocasticos)

<!-- Referencia a stochastic-spec: contrato de saida, golden dataset, evals, guardrails, plano de degradacao -->
