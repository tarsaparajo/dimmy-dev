# Schema: Lente 08 — Tests

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 8
**Agente:** agents/modeling/wave-8/lens-08-tests.md

---

## Cross-Lens Invariants (v1.25.0+)

> Invariantes canonicas de relacao com lentes irmas. Wave-reviewer audita conformidade automaticamente.

```yaml
cross_lens_invariants:
  - related_lens: lens-21-harness
    relationship: sister
    invariant: |
      Lente 8 cobre TDD (metricas dinamicas: coverage, mutation testing, mocks_strategy_for_stochastic).
      Lente 21 cobre EDD (Eval-Driven Development: 4 dimensoes de evaluation + golden datasets + judges).
      Quando projeto declara llm_posture != none OR eval_strategy != none OR agentic_workflows != none na Lente 21,
      Lente 8 NAO duplica: ai_tests foi MOVIDO para Lente 21 em v1.21.0+; aqui permanece apenas mocks_strategy_for_stochastic.
      Wave-reviewer finding: tdd_edd_duplication severidade high quando detecta sobreposicao.
    forbidden_axes_overlap:
      - ai_tests # Movido para Lente 21 em v1.21.0+
      - llm_evaluation # Pertence exclusivamente a Lente 21
      - golden_dataset_lifecycle # Pertence exclusivamente a Lente 21

  - related_lens: lens-32-static-code-quality
    relationship: sister
    invariant: |
      Lente 8 cobre metricas DINAMICAS (coverage, mutation testing — exigem execucao de codigo).
      Lente 32 cobre metricas ESTATICAS (cyclomatic, cognitive, module size, nesting, maintainability, duplication
      — medidas sem rodar codigo). Wave-reviewer finding: tdd_static_duplication severidade medium quando
      detecta tentativa de modelar metrica estatica nesta lente OU metrica dinamica na Lente 32.
    forbidden_axes_overlap:
      - cyclomatic_complexity_threshold # Pertence a Lente 32
      - cognitive_complexity_threshold # Pertence a Lente 32
      - module_size_threshold # Pertence a Lente 32
      - code_duplication_threshold # Pertence a Lente 32
```

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: test_pyramid
    options_catalog: "classic | diamond | inverted_contract"
  - axis_id: mandatory_layers
    options_catalog: "unit | unit_integration | unit_integration_contract | complete"
  - axis_id: contract_testing
    options_catalog: "none | consumer_driven_pact | spec_first_openapi"
  - axis_id: coverage_minimum
    options_catalog: "none | per_line | per_branch | mutation_testing"
  - axis_id: sast_dast
    options_catalog: "dependency_audit | sast_ci | sast_dast | sast_dast_sbom"

  # Eixo v1.21.0+ — substitui ai_tests (movido para Lente 21 como eval_strategy + 5 EDD eixos)
  # Cobre TDD que precisa MOCKAR componente estocastico para testar funcao deterministica
  - axis_id: mocks_strategy_for_stochastic
    options_catalog: "none | record_replay | deterministic_seed | mock_models | hybrid"
    cross_lens: "lens-21-harness"

  - axis_id: fixtures
    options_catalog: "in_code_factories | factory_bot | versioned_reference_dataset"
  - axis_id: chaos_testing
    options_catalog: "none | staging_periodic | production_continuous"
  - axis_id: per_surface_testing
    options_catalog: "web_only | matrix_per_surface | cloud_device_farm"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Distincao TDD vs EDD (v1.21.0+)

Esta lente cobre **TDD** (Test-Driven Development) para componentes deterministicos: database CRUD, business logic pura, request parsing, API contracts, authentication/authorization, pure functions/utilities.

**EDD** (Eval-Driven Development) para componentes estocasticos (LLM calls, agent trajectories, RAG retrieval, planner output) e responsabilidade da **Lente 21**. Anterior a v1.21.0, o eixo `ai_tests` desta lente duplicava `eval_strategy` da Lente 21 — drift consolidado em v1.21.0 ao mover EDD inteiramente para Lente 21 (5 eixos novos EDD na Lente 21 + 4 eixos fechando 9 dimensoes).

**Componentes hibridos:** quando endpoint deterministico chama agente estocastico, esta lente cobre parte deterministica via TDD + Lente 21 cobre parte estocastica via EDD. Sequencia canonica na implementacao: **TDD primeiro, EDD depois** (eval depende de codigo rodando, sequenciado pelo `impl-orchestrator`).

**Eixo `mocks_strategy_for_stochastic`** cobre especificamente o caso de TDD que precisa **mockar** componente estocastico:
- `none` — TDD nao mocka, deixa eval-suite (Lente 21) cobrir.
- `record_replay` — gravar respostas reais do LLM, replay em testes deterministicos.
- `deterministic_seed` — quando provedor suporta (raro), usar seed fixa.
- `mock_models` — mock que retorna resposta canonica para input de teste.
- `hybrid` — record-replay + fallback a mock.

## Modelagem Detalhada

Testes e Validacao deterministica: piramide, gates CI, contract testing, SAST/DAST, fixtures, chaos, testes por superficie, **mocks_strategy_for_stochastic** para componentes hibridos. **EDD para componentes estocasticos vive na Lente 21 (v1.21.0+).**

## Referencias Cruzadas Esperadas

Alimenta: `impl-reviewer` (gates de qualidade), `impl-executor` (TDD). Alimentada por: Lente 4 (comportamento), Lente 25 (release), Stack Gate. Cross-lens com Lente 21 (EDD) via `mocks_strategy_for_stochastic`.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 8
  feeds:
    - endpoint: "impl-executor"
      note: "TDD"
      provenance: "external_endpoint"
    - endpoint: "impl-reviewer"
      note: "gates de qualidade"
      provenance: "external_endpoint"
    - endpoint: "lens-25"
      note: "testes"
      provenance: "both_sides"
  fed_by:
    - endpoint: "lens-02"
      note: "testes"
      provenance: "both_sides"
    - endpoint: "lens-04"
      note: "comportamento"
      provenance: "both_sides"
    - endpoint: "lens-21"
      note: "EDD"
      provenance: "both_sides"
    - endpoint: "lens-25"
      note: "release"
      provenance: "both_sides"
```

## Territorio Governado (v1.152.0+)

> **Bloco autoritativo.** O bloco YAML abaixo e a **fonte da verdade** do
> territorio desta lente. O mapa `_core/LENS_TERRITORY_MAP.md` e DERIVADO
> destes blocos por `hooks/derive_lens_territory.py` — nunca escrito a mao.
> Ausencia do bloco **derruba o derivador**: e o que garante 32/32 e impede
> uma lente de sumir do denominador em silencio.
>
> **A classe e universal; o glob e do projeto.** Um Next+Drizzle e um
> Django+Postgres realizam `persistence_schema` com caminhos diferentes — a
> traducao classe -> caminho vive em `sdd/substrate.md#territory_map`, sob
> human-gate.

```yaml
governs:
  lens: 8
  strategic: false
  classes:
    - class: test_harness
      role: primary
      rationale: >-
        o artefato de teste e o produto desta lente
    - class: delivery_pipeline
      role: secondary
      rationale: >-
        o gate de CI e onde o teste vira condicao de promocao
```


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
