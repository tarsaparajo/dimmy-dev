# Schema: Task de Implementacao

**Tipo:** Schema de saida estruturada
**Consumidores:** sdd-planner agent, impl-executor, impl-reviewer, skills /task, /implement, /review
**Fase:** SDD (secao 8 do Pipeline SDD)
**Referencia canonica:** _core/SDD_PIPELINE.md
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

---

## Estrutura

```yaml
---
id: "task-{sequential-id}"
schema_version: "1.0"
project_slug: "{project-slug}"
delivery_ref: "delivery-{id}"
slice_ref: "slice-{id}"           # fatia interna do plano
spec_ref: "slice-spec-{delivery-id}"  # referencia a spec de comportamento
impl_plan_ref: "impl-plan-{delivery-id}"  # referencia ao plano de implementacao
date: "{ISO-8601}"
status: pending | in_progress | review | approved | blocked | done
# status: done e o terminal operacional (v1.58.0+) — DoD atendido + veredito de impl-review aprovado.
# review/approved sao intermediarios opcionais; blocked exige blocked_reason preenchido.
blocked_reason: eval_failed | devops_validation_failed | stack_undecided | lens_level_divergence | bug_critical_subsystem | other | null  # (v1.58.0+) so quando status: blocked
blocked_note: string | null      # (v1.58.0+) detalhe humano do bloqueio (qual bug/subsistema, qual eixo de lente, etc.)
executor_type: human | ai_agent  # quem executa

# Active Track (canon: _core/ACTIVE_TRACK_RESOLUTION.md) — herdado do impl-plan
active_track:
  type: trunk | branch
  branch_slug: string | null      # preenchido quando type=branch

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                          # spec + plano que originam a task — alimenta edges derived_from
  - path: string                  # ex: sdd/specs/{spec_id}.md
    type: slice_spec | impl_plan | other
    description: string
consumers: []                     # back-filled pelo brain-map — geralmente vazio (task e folha)
manual_edges: []                  # edges declaradas explicitamente fora de sources/brain_refs
# Cada manual_edge:
#   - to: string
#     type: <EdgeType do catalogo canonico — schemas/_graph/edge-schema.md, Secao "Catalogo de Tipos">
#     rationale: string
#     target_section: string | null

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id do snapshot do grafo consultado durante a producao desta task.
# Permite ao impl-reviewer auditar leitura parcial (P19) e detectar producao sobre snapshot stale.
evidence:
  graph_snapshot:
    run_id: string                # run_id de _graph/index.yaml consultado (ULID|UUID)
    consulted_at: string          # ISO-8601 do momento da consulta
    stale_at_read: boolean        # true se /brain-map check reportou diff e usuario optou prosseguir

# Evidencia de validacao (v1.58.0+) — preenchida pelo impl-executor no passo 5 (verificacao local)
validation_evidence:              # null ate a task ser executada
  command: string | null          # comando efetivamente rodado (ai_agent_contract.validation_command ou fallback da stack via ADR)
  ran_at: string | null           # ISO-8601 da execucao
  result: passed | failed | null  # resultado da ultima tentativa
  attempts: integer | null        # tentativas ate passar (limite: ai_agent_contract.max_attempts)
  summary: string | null          # resumo curto (ex: "42 testes, 0 falhas"; "lint 3 erros")

# Registro de implementacao (v1.61.0+) — IRMAO de validation_evidence; null ate a task executar.
# Homes duraveis de: DIFF (o que a task materializou), WIRING (o que o impl-devops materializou), DEFER (o que foi conscientemente adiado, v1.64.0+) e RUN/OVERRIDE (log auditavel).
# Cada sub-campo tem escritor proprio (nenhum conflito); leitura no-op quando ausente. Resumo ancorado no Brain (P15); dado bruto do devops fica no App.
implementation_record:
  files_touched:                  # DIFF — escrito por impl-executor (passo 5); manifesto do que a task produziu/tocou
    - path: string                # relativo ao app
      change: created | modified | deleted
      kind: code | test | config | story | migration | other
  wiring_materialized:            # WIRING de producao — escrito por impl-devops (passo 11); subset DURAVEL do devops_execution_result transitorio
    - path: string                # {slug}-app/infra|.github/workflows|ops/...
      kind: iac_module | ci_workflow | cd_config | environment_config | container_build | runbook | dev_tooling
      gates_passed: string[]      # subset de [fmt, lint, validate, plan, policy_check]
      secrets_referenced: string[] # NOMES apenas, NUNCA valores
      rollback_note: string | null
      runs_persisted_at: string | null  # {slug}-app/ops/validation-runs/{ts}/ (dado bruto no App, P15)
  deferred_work:                  # DEFER — trabalho conscientemente adiado durante wiring/execucao (v1.64.0+); IRMAO de wiring_materialized.
                                  # Escrito por impl-executor (hook-up/edge-case/integracao nao-critica) e por impl-devops (wiring de producao, subtipo wiring_deferred).
                                  # DEFER != blocked: a task NAO para — segue e fecha (pode ficar done/approved) carregando o adiamento EXPLICITO. O deferral e um registro, nao um status.
    - what: string                # o que foi adiado (o hook-up/edge-case/integracao/wiring nao-critico deixado para depois)
      why: string                 # racional do adiamento (por que era seguro adiar agora)
      suggested_trigger: string   # horizonte/condicao para retomar (ex: "proxima delivery", "quando volume > X", "ao ativar tenant Y")
      origin: string              # task/slice de origem do item (task-{id} | slice-{id})
      contract_pinned: boolean    # true se algum contrato modelado (slice-spec / ADR / lente) exigia o item.
                                  #   Se true: NAO e elegivel a DEFER silencioso — a omissao vira o *_fidelity_gap correspondente (nunca deferred_work legitimo).
                                  #   Se false: DEFER legitimo — o impl-orchestrator propaga ao roadmap (Decisoes Pendentes / Horizonte Curto) no fecho da task.
  run_context:                    # o log operacional AUDITAVEL do run da task
    external_edit_warned: boolean # true se o executor/orchestrator detectou edicao externa concorrente durante o run
    overrides_operated_under:     # registro auditavel de operar sob override ativo (o finding de spec-review coberto)
      - finding_ref: string       # o finding cujo override cobriu a execucao
        expires_at: string        # o TTL do override no momento da execucao
        operated_at: string       # ISO-8601 de quando o executor rodou sob ele
---
```

> **Nota sobre o grafo.** Entradas de `brain_refs` (Secao "Corpo da Task" abaixo) sao convertidas pelo `brain-map` em edges tipados. `sources` registra spec e plano. `manual_edges` cobre relacoes nao derivaveis. `consumers` e back-filled.
>
> **`spec_anchors` -> covers/tested_by (v0.10.0+).** Cada id em `spec_anchors.bdd_scenarios[]`, `spec_anchors.invariants[]` e `spec_anchors.slos[]` e materializado pelo brain-map como edge `covers` (task -> `slice-spec#{kind}-{id}`) com reverso `tested_by` (slice-spec -> task). Isso alimenta `index.yaml#edges_by_type.tested_by` para queries do tipo "qual task cobre esta invariante/SLO/cenario?". Ver `agents/transversal/brain-map.md#421-taskspec_anchorsinvariants-e-spec_anchorsslos-v0100`.

## Corpo da Task

```yaml
task:
  name: string                    # nome da task (imperativo: "Implementar...", "Criar...", "Testar...")
  description: string             # descricao do que fazer
  type: test | implementation | contract | spike | documentation | config
  scope: string                   # escopo (componente, servico, entidade, etc.)

  acceptance_criteria:
    - criterion: string           # criterio de aceitacao local
      test_mapping: string | null # teste que valida este criterio
      automatable: boolean        # se e automatizavel

  spec_anchors:                   # ancoras para a spec (o que desta spec a task cobre)
    bdd_scenarios: string[]       # scenario_ids da slice-spec
    invariants: string[]          # invariant_ids da slice-spec
    slos: string[]                # slo_ids da slice-spec

  brain_refs:                     # referencias diretas ao Brain (para leitura aprofundada)
    - path: string                # path ancora para artefato do Brain
      what: string                # o que consultar

  dependencies:
    upstream_tasks: string[]      # task-{id} que devem estar prontas antes
    contracts_needed: string[]    # contratos que devem existir antes
    external: string[]            # dependencias externas

  ai_agent_contract:              # preenchido quando executor_type: ai_agent
    environment: string | null    # ambiente reproduzivel
    max_attempts: integer | null  # tentativas maximas antes de escalar
    degradation_policy: string | null  # o que fazer se o agente nao conseguir
    validation_command: string | null  # comando para validar resultado

  design_system:                  # preenchido quando task toca frontend
    sub_system: marketing | interface | mobile | null
    tokens_ref: string | null     # referencia aos tokens
    component_hierarchy_level: primitive | composed | template | page | null
    storybook_first: boolean      # se deve criar storybook antes

  stochastic_boundary:            # preenchido quando task toca IA/LLM
    has_stochastic_component: boolean
    stochastic_spec_ref: string | null  # referencia a stochastic-spec.md
    eval_suite_ref: string | null # referencia a suite de evals
    golden_dataset_ref: string | null  # referencia ao golden dataset
    guardrails: string[]          # guardrails de runtime
    degradation_plan: string | null  # plano de degradacao

  # Flags TDD + EDD (v1.21.0+) — herdados de slice-spec, propagados pelo sdd-planner
  tests_required: true | false    # default herdado: true se ha codigo deterministico
  evaluation_required: true | false  # default herdado: true se task toca componente estocastico

  # Quando evaluation_required: true — campos derivados do evaluation_outline da spec
  eval_task_details:              # null quando evaluation_required: false
    eval_dimensions:              # subset de [trajectory, tool_call, final_output, operational]
      - string
    golden_categories:            # subset de [happy_path, edge_cases, adversarial, regression, multi_turn]
      - string
    judge_strategy: single_judge | multi_judge_majority | calibrated_against_humans
    candidate_models:             # opcional v1.59.0+ — modelos-candidatos p/ Model benchmark sweep (impl-eval-executor §12.6). Fornecidos pelo OPERADOR (P1).
      - { model: string, provider: string }   # ex: { model: claude-fable-5, provider: anthropic }
    pass_thresholds:
      regression_rate_max: float
      cost_per_eval_max_usd: float
      p95_latency_max_ms: integer
      adversarial_pass_rate_min: float
    eval_budget_per_run_usd: float | null  # lido de metadata.yaml#quality_thresholds.eval_budget
    architectural_pattern: react | plan_and_execute | self_refine | reflexion | multi_agent | tool_heavy | null

  # Quando tests_required: true E task chama componente estocastico — herdado do mock_outline
  mock_task_details:              # null quando nao aplicavel
    strategy: record_replay | deterministic_seed | mock_models | hybrid
    components_to_mock:
      - component_id: string
        what: string
    coverage_min: float

  # Flag DevOps (v1.44.0+) — herdado de slice-spec (devops_outline), propagado pelo sdd-planner
  devops_required: true | false   # default: false. true quando a task materializa artefato de entrega
                                  # (IaC, pipeline, config de ambiente, runbook) — roteia para impl-devops

  # Quando devops_required: true — campos derivados do devops_outline da spec
  devops_task_details:            # null quando devops_required: false
    target_domains:               # subset dos 12 DevOps Delivery Domains (domain_id canonicos)
      - string
    artifact_kinds:               # subset de [iac_module, ci_workflow, cd_config, environment_config, container_build, runbook, dev_tooling]
      - string
    platform_archetype: cloud_primitives | managed_paas | hybrid | container_platform
    environments_in_scope:        # subset de [dev, staging, prod, ephemeral]
      - string
    verification_gates:           # subset de [fmt, lint, validate, plan, dry_run, policy_check] — o ladder nao-destrutivo
      - string
    rollback_note: string         # como reverter o que esta task materializa (obrigatorio)

  # Frontend Profile (v1.51.0+) — derivado de slice-spec#frontend_profile, propagado pelo sdd-planner
  frontend_task_details:          # null quando a task nao toca superficie frontend com motion/graphics/responsividade
    motion_class: none | micro | narrative | immersive
    graphics_class: dom_css | canvas_2d | webgl_shader | scene_3d
    smooth_scroll: true | false | null
    tiers_in_scope:               # subset de [wide, medium, compact] tocados por esta task
      - string
    protocol_refs:                # protocolos de implementacao a carregar (derivado das classes acima)
      - string                    # ex: animation-implementation-protocol, shader-implementation-protocol
    stack_adr_ref: string | null  # ADR de Stack Gate que congelou a rendering-tech/motion lib (lens-07 Fase 2)

  # Content Profile (v1.54.0+) — derivado de slice-spec#content_profile, propagado pelo sdd-planner
  content_task_details:           # null quando a task nao materializa conteudo escrito
    pieces_in_scope:              # subset de content_profile.pieces[].piece_id tocados por esta task
      - string
    families:                     # subset de [transactional_ux, model_facing, schema_as_content, legal_institutional, support_help, project_specific]
      - string
    substance_sources:            # ancoras da substancia que a autoria consome (graph-first)
      - string                    # ex: core/product-defense/02-copy-foundations.md, core/harness/agents/{id}/_harness.md
    protocol_ref: string          # sempre content-writing-protocol (o protocolo de autoria)
    human_gate_required: boolean  # true quando alguma peca e legal_institutional — texto legal exige aprovacao humana + disclaimer
```

## Definition of Done Derivado

```yaml
dod:
  universal:                      # toda task
    - "Testes derivados da spec passam"
    - "Spec atualizada se algo mudou"
    - "ADRs locais escritos e linkados aos globais"
    - "Telemetria conforme Lente 17 com SLOs da Lente 2"
    - "Plano de rollback conforme Lente 25"
    - "Rastreabilidade de cenarios BDD da Lente 4"
  conditional:                    # ativados por contexto
    pii_touched: boolean          # ativa Lente 28
    non_instant_release: boolean  # ativa janela de coexistencia Lente 25
    stochastic_component: boolean # exige evals, golden dataset, guardrails, degradacao
    cross_subsystem_change: boolean  # exige politica de fluxo e testes de contrato
    # v1.21.0+ DoD itens condicionais
    evaluation_required: boolean  # exige passagem da eval suite (regression_rate < threshold, cost < ceiling, p95 < SLO, adversarial_pass_rate >= seguranca)
    tests_required: boolean       # exige testes TDD passando (cobertura + assertions)
    hybrid_component: boolean     # exige TDD primeiro, EDD depois (sequencial via impl-orchestrator)
    # v1.44.0+ DoD item condicional
    devops_required: boolean      # exige validation-gate ladder verde (fmt/lint -> validate -> plan/dry-run -> policy) + zero segredo literal + rollback_note presente; NUNCA apply em infra real
```

---

## Regras de Validacao

1. `spec_ref` e obrigatorio — task sem ancora na spec nao existe.
2. `spec_anchors` deve referenciar ao menos um cenario BDD ou invariante.
3. Tasks sem `acceptance_criteria` sao condicao de bloqueio.
4. Tasks do tipo `spike` terminam em ADR, nunca em codigo mergeado.
5. Quando `executor_type: ai_agent`, campos `ai_agent_contract` sao obrigatorios.
6. Quando `stochastic_boundary.has_stochastic_component: true`, evals e golden dataset sao obrigatorios.
7. Quando `design_system.storybook_first: true`, storybook deve ser criado antes do componente de pagina. **(v1.49.0+)** Quando o ADR de design tooling do Stack Gate registra `storybook: adopted`, a story e **co-produzida com cada componente** pelo `impl-executor` (story-per-component, §2.5) — `storybook_first` governa a **ordenacao** (componente antes de pagina), nao a existencia da story. Sem campo novo: o roteamento e dirigido pelo ADR + superficie tocada (mesmo padrao de security/data-vision).
8. Tasks devem ser pequenas o suficiente para falhar barato.
9. **Evidence graph_snapshot obrigatorio (P16, v1.2.0+).** Toda task gravada DEVE declarar `evidence.graph_snapshot.run_id` apontando para o `run_id` de `_graph/index.yaml` consultado pela skill produtora antes do write. `consulted_at` deve refletir o momento da consulta. `stale_at_read: true` quando o usuario optou prosseguir apos `/brain-map check` reportar diff. Task sem `evidence.graph_snapshot.run_id` e bloqueada pelo impl-reviewer (categoria `graph_evidence_missing`, severidade `critical`); com `stale_at_read: true` recebe finding `produced_against_stale_snapshot` (severidade `high`, nao bloqueante — auditavel).
10. **Flags de estrategia de validacao obrigatorios (v1.21.0+, estendido v1.44.0+ e v1.51.0+).** Toda task declara `tests_required`, `evaluation_required` e (v1.44.0+) `devops_required` (bool). Devem ser **subset** dos flags da slice-spec ancorada — task nao pode declarar um flag `true` se a spec declarou `false` (e vice-versa). Os **tres** `false` simultaneamente e bloqueio (`task_without_validation_strategy`, severidade `critical`) excecao apenas para tasks `type: documentation` ou `type: config`. Uma task com `devops_required: true` e `verification_gates[]` nao-vazio conta como estrategia de validacao valida (o validation-gate ladder e o analogo do TDD para artefatos de entrega). **Excecao paralela (v1.51.0+): uma task com `frontend_task_details` presente cujos criterios de aceite ancoram fidelidade de art-direction/responsividade conta como estrategia de validacao valida** — o contrato de fidelidade (`art_direction_fidelity_gap`, `responsive_fidelity_gap`, `frontend_nfr_fidelity_gap` verificados pelo `impl-reviewer`) e o analogo do TDD para superficie visual. Mesma redacao da excecao da regra 11 da slice-spec.
11. **`eval_task_details` obrigatorio quando `evaluation_required: true` (v1.21.0+).** Campos derivados de `slice-spec#evaluation_outline`. Ausencia = bloqueio. `impl-orchestrator` aciona `impl-eval-executor` apenas quando este campo esta preenchido. **`candidate_models[]` (v1.59.0+) e opcional** — quando o operador declara candidatos, o `impl-eval-executor` roda o Model benchmark sweep (§12.6) e anexa a decisao ao `model-playbook` (`schemas/quality/model-selection-playbook-schema.md`); candidatos sao do operador (P1), nunca inventados. Ausencia = sem sweep (comportamento default).
12. **Sequencia TDD -> EDD em tasks hibridas (v1.21.0+).** Quando ambos `tests_required: true` e `evaluation_required: true`, `impl-orchestrator` aciona `impl-executor` (TDD) primeiro, depois `impl-eval-executor` (EDD). Inversao silenciosa = finding `tdd_edd_sequence_violation` (severidade `high`).
13. **`devops_task_details` obrigatorio quando `devops_required: true` (v1.44.0+).** Campos derivados de `slice-spec#devops_outline` (`target_domains`, `artifact_kinds`, `platform_archetype`, `environments_in_scope`, `verification_gates`, `rollback_note`). Ausencia = bloqueio. `impl-orchestrator` aciona `impl-devops` apenas quando este campo esta preenchido. `rollback_note` vazio = bloqueio (todo artefato de entrega tem caminho de volta declarado).
14. **Sequencia TDD -> EDD -> DevOps em tasks multi-estrategia (v1.44.0+).** Quando `devops_required: true` coexiste com `tests_required` e/ou `evaluation_required`, `impl-orchestrator` aciona **DevOps por ultimo** (`impl-executor` TDD -> `impl-eval-executor` EDD -> `impl-devops`), pois o pipeline materializado wire os testes/evals que precisam existir antes. Inversao silenciosa = finding `delivery_sequence_violation` (severidade `high`).
15. **`frontend_task_details` obrigatorio quando o perfil frontend se aplica (v1.51.0+).** Quando a slice-spec ancorada declara `frontend_profile` nao-null e a task toca a superficie frontend correspondente, `frontend_task_details` deve estar preenchido (derivado do perfil da spec). Ausencia = finding `frontend_task_details_missing` (severidade `high`). Quando `motion_class` in `[narrative, immersive]` OU `graphics_class` in `[canvas_2d, webgl_shader, scene_3d]`, `protocol_refs[]` deve incluir `animation-implementation-protocol` (motion) e/ou `shader-implementation-protocol` (graphics) — o `impl-orchestrator` roteia o `impl-frontend`/`impl-executor` a carregar esses protocolos, resolvendo a lib congelada no `stack_adr_ref` via Context7. Perfil sem `protocol_refs` quando as classes exigem = finding `frontend_protocol_ref_missing` (severidade `medium`).
16. **`content_task_details` obrigatorio quando a task materializa conteudo escrito (v1.54.0+).** Quando a slice-spec ancorada declara `content_profile` nao-null e a task materializa peca de conteudo correspondente, `content_task_details` deve estar preenchido (derivado do profile da spec). Ausencia = finding `content_task_details_missing` (severidade `high`). Quando declarado: `pieces_in_scope[]` nao-vazio e subset de `content_profile.pieces[].piece_id`; `families[]` espelha as familias dessas pecas; `protocol_ref: content-writing-protocol`. Quando `human_gate_required: true` (alguma peca `legal_institutional`), o DoD da task carrega aprovacao humana explicita do texto legal + disclaimer de que nao e aconselhamento juridico — ausencia = bloqueio (P1). Pecas de familia `model_facing` que o `impl-eval-executor` materializa (goldens, rubricas, simuladores) permanecem sob `eval_task_details` para estrutura/execucao — `content_task_details` cobre a autoria do texto delas, nao as re-decide.
17. **Ciclo de vida canonico do status (v1.58.0+).** A task transita `pending -> in_progress -> done`, com escritor canonico unico: o `impl-orchestrator`. Ao despachar a task, grava `status: in_progress`; ao concluir com DoD atendido **e** veredito de impl-review `aprovado`, grava `status: done` (o terminal que o `brain-map` conta em `deliveries_implemented`). `review`/`approved` sao rotulos intermediarios opcionais (nao obrigatorios no fluxo automatico). Qualquer parada nao-terminal grava `status: blocked` **com `blocked_reason` preenchido e persistido no task file** — os estados antes efemeros (`eval_failed`, `devops_validation_failed`, `stack_undecided`, `lens_level_divergence`, `bug_critical_subsystem`) sao agora valores de `blocked_reason`, nunca strings soltas de report. Task `blocked` sem `blocked_reason` = finding `blocked_without_reason` (severidade `high`) no impl-reviewer.
18. **Evidencia de validacao para tasks deterministicas (v1.58.0+).** Quando `tests_required: true`, uma task so vira `done` com `validation_evidence.result: passed` preenchido pelo `impl-executor` (passo 5): o executor roda o `ai_agent_contract.validation_command` (fallback: o comando de teste/build da stack conforme ADR), captura o resultado, e persiste `command`/`ran_at`/`result`/`attempts`/`summary`. Falha repetida ate `ai_agent_contract.max_attempts` aciona a `degradation_policy` (rollback -> `status: blocked` + `blocked_reason`; ou parada com human-gate). Ate v1.57.0 o TDD nao registrava resultado em lugar nenhum (o EDD ja persistia `evals/runs/`); esta evidencia e a fonte canonica que o `impl-reviewer` le no nivel "Contra Spec de Comportamento" (antes documental, sem fonte). Task `done` com `tests_required: true` e sem `validation_evidence.result: passed` = finding `validation_evidence_missing` (severidade `high`).
19. **`implementation_record` (v1.61.0+) — registro por task de diff/wiring/run (aditivo/opcional).** Cada sub-campo tem escritor proprio, sem conflito: o `impl-executor` (passo 5) grava `files_touched[]` (o manifesto do que a task materializou) + `run_context` (`external_edit_warned` quando detecta edicao concorrente; `overrides_operated_under[]` quando roda sob override ativo — o registro **auditavel** que a doutrina do executor prometia sem lastro ate v1.60.0); o `impl-devops` (passo 11) grava `wiring_materialized[]` (o subset **duravel** do `devops_execution_result` transitorio — o que foi wirado em producao, com `gates_passed`/`secrets_referenced`-nomes/`rollback_note`). Campos null-ate-executar; leitura no-op quando ausente. `secrets_referenced` carrega NOMES, nunca valores (segredo literal = bloqueio, mesma regra do impl-devops). Resumo ancorado no Brain (P15) — o dado bruto do devops fica no App (`ops/validation-runs/`). Consumido por `gap-radar` (`brain_code_alignment`), `/readiness launch` e `/status`.
20. **`implementation_record.deferred_work[]` (v1.64.0+) — DEFER como conceito rastreado, sem novo status.** Um item conscientemente adiado durante o wiring/execucao (hook-up/edge-case/integracao/wiring de producao **nao-critico**) e registrado aqui pelo `impl-executor` (passo 5) e/ou `impl-devops` (subtipo `wiring_deferred`, passo 11) — **irmao de `wiring_materialized[]`**. Contrato do DEFER: (a) o `status` da task permanece **inalterado** — NAO existe `status: deferred`; a task pode ficar `done`/`approved` **carregando** `deferred_work[]`, porque o adiamento e um registro explicito, nao um estado (distinto de `blocked`, que PARA a task com `blocked_reason`); (b) so trabalho **`contract_pinned: false`** e elegivel — item que algum contrato modelado (slice-spec/ADR/lente) exigia NAO e DEFER legitimo, a omissao vira o `*_fidelity_gap` correspondente; (c) no fecho da task o `impl-orchestrator` propaga cada `deferred_work[]` legitimo ao `{brain}/roadmap/roadmap.md` (Decisoes Pendentes / Horizonte Curto) com `origin` (task/slice) — ponte impl->roadmap, espelhando o `continue_and_defer` do `evolving-router`. Deixar um item incompleto vs a slice **sem** cobri-lo por `*_fidelity_gap` **nem** declara-lo em `deferred_work[]` = DEFER silencioso, detectado pelo `impl-reviewer` como `deferred_without_registration` (severidade `high`, requer ack — `schemas/quality/impl-review-report-schema.md`).
