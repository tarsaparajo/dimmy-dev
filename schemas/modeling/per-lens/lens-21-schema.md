# Schema: Lente 21 — Harness

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 6
**Agente:** agents/modeling/wave-6/lens-21-harness.md

---

## Cross-Lens Invariants (v1.25.0+)

> Invariantes canonicas de relacao com lentes irmas. Wave-reviewer audita conformidade automaticamente.

```yaml
cross_lens_invariants:
  - related_lens: lens-08-tests
    relationship: sister
    invariant: |
      Lente 21 cobre EDD (Eval-Driven Development: 4 dimensoes de evaluation + golden datasets + judges).
      Lente 8 cobre TDD (metricas dinamicas: coverage, mutation testing, mocks_strategy_for_stochastic).
      Quando projeto declara llm_posture != none OR eval_strategy != none OR agentic_workflows != none aqui,
      Lente 21 e a ÚNICA responsavel por evaluation/testing de componente estocastico.
      Wave-reviewer finding: tdd_edd_duplication severidade high quando detecta sobreposicao.
    canonical_axes:
      - eval_strategy # Pertence exclusivamente aqui (v1.21.0+)
      - golden_dataset_lifecycle # Pertence exclusivamente aqui
      - judge_strategy # Pertence exclusivamente aqui
      - llm_evaluation_dimensions # Pertence exclusivamente aqui
      - user_simulator_strategy # Pertence exclusivamente aqui
    forbidden_axes_overlap:
      - mocks_strategy_for_stochastic # Pertence a Lente 8 (TDD de funcao deterministica que precisa mockar componente estocastico)
      - coverage_minimum # Pertence a Lente 8
      - contract_testing # Pertence a Lente 8

  - related_lens: lens-17-observability
    relationship: collaborator
    invariant: |
      Lente 21 declara dimensoes de evaluation; Lente 17 declara observabilidade IA correspondente
      (telemetria de inference, custo per token, latencia P50/P99). Eixo telemetry_strategy_for_ai
      e cross-lens — decidido no DAG da Onda 6, lente declarante e Lens 17 (Observability) com
      consumer downstream em Lens 21 para correlacao com eval results.
```

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  # Eixos originais (v1.13.0)
  - axis_id: llm_posture
    options_catalog: "none | ui_auxiliary | processing_pipeline | agent | master_agent_orchestrator"
  - axis_id: grounding_strategy
    options_catalog: "prompt_only | rag | fine_tuning | rag_fine_tuning | tool_use_no_rag | agent_memory_rag_tools"
  - axis_id: agent_model
    options_catalog: "single | multiagent_collaborative | multiagent_hierarchical | schema_driven_mediation | swarm"
  - axis_id: provider_posture
    options_catalog: "lock_in | adapter_abstraction | open_self_hosted | hybrid_per_task"
  - axis_id: eval_strategy
    options_catalog: "none | manual_adhoc | automated_ci | continuous_production | plus_ground_truth"
  - axis_id: mcp_posture
    options_catalog: "none | consumer | server | both"
  - axis_id: context_memory
    options_catalog: "none | short_term | short_plus_long_vector | structured_db | hybrid"
  - axis_id: agent_orchestration
    options_catalog: "sync | durable_workflow | event_driven | saga"
  - axis_id: system_prompt
    options_catalog: "hardcoded | versioned_file | versioned_with_evals | plus_review_rollout"
  - axis_id: rag
    options_catalog: "none | simple | hybrid_reranking | query_rewriting_hyde_multi"
  - axis_id: tool_use
    options_catalog: "none | basic | schema_validated_sandboxed | plus_caps_cost"

  # Eixos v1.21.0+ — fecham 9 Harness Dimensions (Communication + Permission + Control + Observability)
  - axis_id: communication_posture
    options_catalog: "none | clarification_only | full_handoff_escalation | multi_agent_messaging"
    closes_dimension: "Communication"
  - axis_id: permission_model
    options_catalog: "sandboxing_only | hitl_gates | capability_scoping | full_least_privilege_with_audit"
    closes_dimension: "Permission"
  - axis_id: control_limits
    options_catalog: "none | timeout_only | recursion_plus_cost | full_circuit_breakers_with_killswitch"
    closes_dimension: "Control"
  - axis_id: observability_depth
    options_catalog: "logs_only | structured_traces | plus_drift_detection | full_with_cost_attribution_and_alerting"
    closes_dimension: "Observability"

  # Eixos v1.21.0+ — disciplina canonica de Eval-Driven Development (EDD)
  - axis_id: evaluation_dimensions
    options_catalog: "none | output_only | trajectory_plus_output | all_four_dimensions"
    edd_pillar: true
  - axis_id: judge_strategy
    options_catalog: "none | single_judge | multi_judge_majority | calibrated_against_humans"
    edd_pillar: true
  - axis_id: golden_dataset_governance
    options_catalog: "none | versioned_files | full_lifecycle_with_rbac"
    edd_pillar: true
  - axis_id: online_evaluation_posture
    options_catalog: "none | sampling_only | shadow | canary | shadow_plus_canary"
    edd_pillar: true
  - axis_id: enrichment_loop
    options_catalog: "none | manual_promotion | semi_automatic | fully_automated_with_human_gate"
    edd_pillar: true

  # Eixos v1.32.0+ — controle de raciocinio (COT-first) + blindagem transversal
  - axis_id: reasoning_control
    options_catalog: "cot_explicit_native_off | direct_no_cot_native_off | native_reasoning_on"
    hierarchy: "cot_explicit_native_off (DEFAULT forte) > direct_no_cot_native_off > native_reasoning_on (excecao rara)"
    anchors_layer: "Determinism Boundary + Loop Engineering"
    anchors_dimensions: ["Identity", "Observability", "Control"]
    required_field_when_native: "reasoning_native_rationale (obrigatorio quando native_reasoning_on)"
    invalid_combination: "R31 — native_reasoning_on sem rationale em produto auditavel/compliance -> PAUSAR"
    note: "Reasoning nativo e o ultimo recurso, nunca o caminho facil. Default cot_explicit_native_off."
  - axis_id: transversal_layers_coverage
    options_catalog: "checklist: cada uma das 10 Camadas Transversais = modeled | anchored | not_applicable"
    layers: ["Loop Engineering", "System Planes", "Security", "Trust & Provenance", "Determinism Boundary", "Failure & Resilience", "Cost & Unit Economics", "Evaluation & QA", "Governance & Compliance", "Evolution & Lifecycle"]
    finding_on_silent_gap: "transversal_layer_gap"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Cobertura canonica das 9 Harness Dimensions (v1.21.0+)

A Lente 21 cobre integralmente as **9 Harness Dimensions** apos v1.21.0:

| Dimensao | Eixo(s) que cobre |
|----------|-------------------|
| **Identity** | `system_prompt` (versionamento + revisao + ownership) |
| **Context** | `grounding_strategy`, `rag`, `context_memory` |
| **Memory** | `context_memory` (tiers STM/LTM/Semantica/Working) |
| **Skills** | `tool_use` (schema + sandbox + observabilidade + caps) |
| **Protocols** | `mcp_posture`, `tool_use` |
| **Communication** | `communication_posture` (v1.21.0+) |
| **Permission** | `permission_model` (v1.21.0+) |
| **Control** | `control_limits` (v1.21.0+) |
| **Observability** | `observability_depth` (v1.21.0+) + `evaluation_dimensions`, `judge_strategy`, `golden_dataset_governance`, `online_evaluation_posture`, `enrichment_loop` (EDD) + `reasoning_control` (COT-first — chain-of-thought visibility 9.6, v1.32.0+) |

## Blindagem transversal — 10 Camadas Transversais (v1.32.0+)

Alem das 9 dimensoes, a Lente 21 **percorre obrigatoriamente as 10 Camadas Transversais** (a fisiologia do harness) da skill `harness-9-dimensions` §6.5, via o eixo `transversal_layers_coverage`. Cada camada e `modeled` (instanciada na lente), `anchored` (na lente-lar canonica) ou `not_applicable` (com justificativa):

| Camada transversal | Lente-lar (ancora, nao duplica) |
|--------------------|----------------------------------|
| Loop Engineering | Lente 13 (Orchestration) |
| System Planes | `/system-planes` + Lente 22 (Systems) |
| Security & Threat Modeling | `/security` + Lente 16 (Risks) |
| Trust & Provenance Spine | Lente 16 + Lente 28 (Privacy) |
| Determinism Boundary | Lente 10 (Structural) + `sdd-stochastic` (inclui `reasoning_control`/COT) |
| Failure & Resilience | Lente 22 + Lente 14 (Coupling) + Lente 12 (Integrations) |
| Cost & Unit Economics | Lente 19 (Cost) |
| Evaluation & QA | `agent-evaluation-protocol` + Lente 08 (Tests) + Lente 17 (Observability) |
| Governance & Compliance | Lente 20 (Governance) + Lente 28 (Privacy) |
| Evolution & Lifecycle | Lente 18 (Evolution) + Lente 25 (Release) |

Camada silenciada sem justificativa = finding `transversal_layer_gap` (severidade `medium`) no `wave-reviewer`.

## Modelagem Detalhada

Harness Engineering / AI+Agentic: system prompts, RAG, evals, tool use, memoria, context engineering, guardrails, MCP, **9 Harness Dimensions completas (Identity + Context + Memory + Skills + Protocols + Communication + Permission + Control + Observability)**, **disciplina Eval-Driven Development (EDD) canonica** com 4 dimensoes ortogonais (Trajectory + Tool-Call + Output + Operational), 5 categorias de golden, multi-judge, online evaluation + enrichment loop.

Consumo obrigatorio de `core/harness/` quando canonizado (Empirical Canonical via `/canonize core/harness/`). Cross-reference com skill protocolar `harness-9-dimensions` + `agent-evaluation-protocol`.

## Referencias Cruzadas Esperadas

Alimenta: Lente 17 (observabilidade de IA), Lente 16 (guardrails IA), Lente 8 (mocks_strategy_for_stochastic). Alimentada por: Lente 13 (orquestracao), Lente 3 (dados). Consumida em implementacao por: `impl-eval-executor` (executa EDD), `impl-orchestrator` (sequencia TDD->EDD).


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

### Refinamento por stack — LangChain+LangGraph (v1.33.0+, condicional)

Quando existe ADR de Stack Gate com `stack_adr.category: framework` cujo `stack_adr.decision`
nomeia **LangChain + LangGraph** (ou o eixo `Agent framework` escolheu ambos), o `phase_2_delta`
registra tambem:

```yaml
phase_2_delta:
  stack_decisions_applied: [...]
  concrete_choices: [...]
  # NOVO v1.33.0+ (apenas quando a stack e LangChain+LangGraph):
  stack_refinement_applied: "langchain-langgraph | null"   # null quando a stack nao ativa refinamento
  stack_refinement_recommendations: []   # lista de recomendacoes do ecossistema consumidas (do crosswalk da skill), cada uma como recomendacao (nao hardcode)
```

A lente, nesse caso, consulta a camada de refinamento por stack
`_core/MODELING_PORTAL/stack-refinements/langchain-langgraph/lens-21-harness/{taxonomy,axis-cross}.md`
+ a skill `skills/langchain-langgraph-practices/SKILL.md` **em adicao** ao portal core (refina,
nao substitui), e resolve os termos concretos e atuais da API via **Context7** (fallback web) antes
de gravar. Registra os edges `consults_canonical` correspondentes (`consultation_kind:
lens_stack_refinement_taxonomy` / `lens_stack_refinement_axis_cross` com `stack: langchain-langgraph`;
e `protocol_skill` para a skill) e `stack_refinements_consulted: [langchain-langgraph]` no bloco
`decisions[].portal_consultation`. As recomendacoes sao **recomendacoes** — nunca hardcoded na lente.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
