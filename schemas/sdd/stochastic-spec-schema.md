# Schema: Spec da Fronteira Estocastico/Deterministico

**Tipo:** Schema de saida estruturada — **CONTRATO-DE-SECAO (v1.155.0+)**
**Consumidores:** sdd-stochastic agent, impl-eval-executor (v1.155.0+ — o leitor que faltava), impl-executor, impl-reviewer, skills /spec, /plan (gate 5.1), /implement

> **Forma canonica (v1.155.0+): SECAO da slice-spec, nao artefato autonomo.** Este schema declarava
> um documento com id proprio (`stochastic-spec-{delivery-id}`) enquanto as DUAS superficies que
> operam o canal afirmavam o contrario: o `sdd-stochastic` grava *"dentro da spec da fatia (secao
> stochastic_boundary)"* e o `/spec` confirma *"populado dentro da slice-spec"* — e o gate 5.1 do
> `/plan` le `slice-spec.stochastic_boundary`. Tres contra um: a forma canonica e a SECAO, com o
> bloco de frontmatter declarado no `slice-spec-schema` §8-bis (os 5 artefatos + refs de grafo).
> O corpo da secao segue a "Estrutura" abaixo a partir de "Corpo da Spec" — os campos de identidade
> do frontmatter autonomo (`id`, `sources[]`, `consumers`, `evidence`) **nao se repetem** na forma
> embutida: valem os da propria slice-spec. A forma AUTONOMA permanece valida para UM caso: fronteira
> grande o bastante para estourar o teto P17 da spec — ai ela vira fragmento coeso
> (`must_read_together_with` a spec-mae) com este frontmatter, e `task.stochastic_boundary.stochastic_spec_ref`
> aponta para ela; no caso comum, `stochastic_spec_ref` aponta a ANCORA da secao.
**Fase:** SDD (secao 5 do Pipeline SDD)
**Referencia canonica:** _core/SDD_PIPELINE.md
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

---

## Gatilho de Geracao (v1.25.0+)

> **Invariante canonica condicional.** Esta spec e gerada **se e somente se** a fatia tem componentes estocasticos. Detecao automatica via:
>
> 1. **Lente 21 (Harness Engineering) modelada na fatia** declara `llm_posture != none` em `_dag.md` ou outputs da Lente 21.
> 2. **Lente 21** declara `eval_strategy != none` (qualquer subtipo: regression, golden, multi-judge, user-simulator).
> 3. **Lente 21** declara `agentic_workflows != none` (workflows com agentes autonomos).
> 4. Briefing menciona componentes IA/agentic explicitamente (LLMs, RAG, embeddings, agentes, judges, user simulators).
>
> Se nenhuma condicao acima e verdadeira, `sdd-stochastic` **NAO** gera spec — comunica ao operador que a fatia e puramente deterministica.
> Se alguma condicao e verdadeira, geracao e obrigatoria — operador nao pode pular (Principio 1 com human-gate aplica apenas a aprovacao do conteudo, nao a existencia).
>
> Spec stochastic vazia ou redundante em fatia sem componentes estocasticos = anti-padrao operacional. `spec-reviewer` detecta como finding `stochastic_spec_orphan` severidade `medium`.
> Cross-reference: `agents/sdd/sdd-stochastic.md` declara gatilho identico.

---

## Estrutura

```yaml
---
id: "stochastic-spec-{delivery-id}"
schema_version: "1.0"
project_slug: "{project-slug}"
delivery_ref: "delivery-{id}"
slice_ref: "slice-spec-{delivery-id}"
date: "{ISO-8601}"
status: draft | approved | implemented | verified

# Active Track (canon: _core/ACTIVE_TRACK_RESOLUTION.md) — herdado do slice-spec
active_track:
  type: trunk | branch
  branch_slug: string | null      # preenchido quando type=branch

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                          # slice-spec + lentes Risks (16) e Harness (21) que motivam
  - path: string
    type: slice_spec | lens | other
    description: string
consumers: []                     # back-filled pelo brain-map — tasks que executam evals/guardrails
manual_edges: []                  # edges declaradas explicitamente

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id do snapshot do grafo consultado durante a producao desta spec.
# Permite ao spec-reviewer auditar leitura parcial (P19) e detectar producao sobre snapshot stale.
evidence:
  graph_snapshot:
    run_id: string                # run_id de _graph/index.yaml consultado (ULID|UUID)
    consulted_at: string          # ISO-8601 do momento da consulta
    stale_at_read: boolean        # true se /brain-map check reportou diff e usuario optou prosseguir
---
```

> **Nota sobre o grafo (corrigida na v1.155.0 — o que EMITE, nao o que foi prometido).** As arestas
> saem do bloco `stochastic_boundary` do **frontmatter** da slice-spec (§8-bis), nunca dos blocos do
> corpo — o motor le frontmatter, e a promessa anterior ("convertidos pelo brain-map") apontava para
> campos de corpo que **nenhum emissor leu, nunca** (medido: `risk_refs` e `golden_dataset` com 0
> ocorrencias em `hooks/`). O emissor real (`edges_from_stochastic_boundary`, v1.155.0):
> `risk_refs[]` -> `depends_on`; `harness_refs[]` -> `empirical_anchor` quando o alvo e `core/...`
> (contrato empirico canonizado — o mesmo despacho do `lens_decisions`, porque `depends_on` para
> `core/` afirmaria a relacao errada) e `depends_on` nos demais (lente 21); `golden_dataset_ref` ->
> `source` com alvo no App (`exists_unindexed`, nunca stale — dado executavel nao e node do grafo).

## Corpo da Spec

### Componentes Estocasticos

```yaml
stochastic_components:
  - id: "{component-id}"
    type: llm | embedding | classifier | agent | other
    description: string
    provider: string               # ex: OpenAI, Anthropic, local
    model: string                  # ex: claude-sonnet-4-5-20250514, gpt-4o
    purpose: string                # o que o componente faz no contexto da fatia
    input_schema: string           # referencia ao schema de entrada
    output_contract:
      schema_format: json_schema | pydantic | zod | protobuf
      schema_ref: string           # path ou inline do schema de saida
      validation_mode: strict | coerce  # rejeita ou tenta coercer
      blocking: true               # ausencia de schema = condicao de bloqueio
    golden_dataset:
      location: string             # path relativo ao App (canonico: {slug}-app/evals/datasets/, P15 — golden e dado executavel)
      versioned: true
      entry_count: integer
      evaluation_mode: exact | property_based | mixed
      entries_with_exact_match: integer | null
      entries_with_property_check: integer | null
    evals:
      ci_integrated: boolean
      threshold: float             # ex: 0.95
      threshold_justification: string
      triggers:
        - prompt_change
        - model_change
        - rag_change
        - fine_tuning_change
      metrics:
        - name: string
          type: accuracy | latency | cost | custom
          target: string
    guardrails:
      - id: string
        type: schema_validation | cost_limit | confidence_threshold | latency_limit
        config: string             # descricao da configuracao
        degradation_action: degrade | fallback | error | human_review
    degradation_plan:
      model_unavailable: string
      cost_exceeded: string
      quality_below_threshold: string
      latency_elevated: string
      risk_refs:                  # paths relativos ao Brain root (sem prefixo {slug}-brain/)
        - "modeling/wave-1/lens-16-risks.md#secao"
      harness_refs:
        - "modeling/wave-6/lens-21-harness-ai.md#secao"
        - "core/harness/agents/{agent-id}/_harness.md"   # (v1.52.0+) quando core/harness/ canonizado — o contrato empirico do agente (guardrails, recursion/cost limits, HITL points, postura de raciocinio) e INPUT ao output-contract/guardrails/degradation desta spec, nao so a lente
```

### Coordenacao Cross-Subsistema (quando aplicavel)

```yaml
flow_policy_coordination:                # preenchido quando alteracao toca contrato cross-subsistema
  applicable: boolean                    # true quando model/contrato muda e e consumido por outro subsistema
  policy: contract_first_sequential | contract_first_parallel_mock | expand_contract_coordinated | null
  policy_rationale: string | null        # por que esta politica
  contract_changes:                      # mudancas de contrato (output_contract.schema_ref) que afetam consumidores
    - contract_ref: string
      change_type: new | breaking | non_breaking | deprecation
      old_version: string | null
      new_version: string
  mock_strategy: string | null           # como mocks/respostas determinizadas serao derivados do golden_dataset (parallel-mock)
  coexistence_plan: string | null        # plano de coexistencia (expand-contract — duas versoes do componente em runtime)
  cleanup_trigger: string | null         # criterio de cleanup da versao antiga (expand-contract — telemetria de zero trafego)
```

> **Quando preencher.** Mudanca em `output_contract.schema_ref`, troca de modelo/provider que altera comportamento observavel, ou novo componente estocastico consumido por outro subsistema exige declaracao de `flow_policy_coordination` espelhando `flow_policy_declaration` do `impl-plan` para a fatia. Coerencia obrigatoria com `_core/SDD_PIPELINE.md` (politica de fluxo).

### Rastreabilidade

```yaml
traceability:
  eval_to_golden_dataset: required   # cada eval rastreia ate elemento do golden dataset
  golden_dataset_to_bdd: required    # cada entrada rastreia ate cenario BDD ou invariante
  chain: "cenario BDD → golden dataset entry → eval → guardrail"
```

## Regras de Validacao

1. Todo componente estocastico deve ter `output_contract` com schema formal. Ausencia e condicao de bloqueio.
2. `golden_dataset` deve existir e estar versionado.
3. `evals.ci_integrated` deve ser `true` para DoD da fatia.
4. `evals.threshold` deve ter `threshold_justification` — nunca valor arbitrario.
5. Todo componente deve ter ao menos 1 guardrail com `degradation_action` declarada.
6. `degradation_plan` deve cobrir os 4 cenarios obrigatorios.
7. Rastreabilidade bidirecional: eval → golden dataset → cenario BDD.
8. **Evidence graph_snapshot obrigatorio (P16, v1.2.0+).** Toda stochastic-spec gravada DEVE declarar `evidence.graph_snapshot.run_id` apontando para o `run_id` de `_graph/index.yaml` consultado pela skill produtora antes do write. `consulted_at` deve refletir o momento da consulta. `stale_at_read: true` quando o usuario optou prosseguir apos `/brain-map check` reportar diff. Spec sem `evidence.graph_snapshot.run_id` e bloqueada pelo spec-reviewer (categoria `graph_evidence_missing`, severidade `critical`); com `stale_at_read: true` recebe finding `produced_against_stale_snapshot` (severidade `high`, nao bloqueante — auditavel).

## Condicao de Aplicabilidade

Este schema e **condicional**: aplica-se apenas a fatias que tocam componentes estocasticos (LLMs, agentes, modelos de embedding, classificadores aprendidos). Fatias puramente deterministicas dispensam este artefato.

## Uso com Evolution Branches

Quando a fatia pertence a uma evolution branch, `delivery_ref` herda o `branch_ref` do delivery-cut de origem.
