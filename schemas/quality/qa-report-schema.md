# Schema: QA Report (Relatorio de Ciclo de QA)

**Tipo:** Schema de saida estruturada
**Consumidores:** skill `/qa`, agentes `qa-orchestrator` e `qa-executor`, agente `evolving-bugfix` (le QA findings para registrar bugs), `self-improve` (analise agregada de padroes de falha)
**Fase:** Quality (post-implementing)
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md`

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) e a identidade. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## `brain_staleness` — o numero que a spec afirma e o disco contradiz (v1.92.0+)

O QA verifica se o **codigo** cumpre o que a spec diz. Ninguem verificava se **os numeros que a spec diz** ainda sao verdade.

Desde a v1.75.0 toda afirmacao quantitativa carrega o **instrumento** que a produziu (`measured_claims[].instrument`) — precisamente para poder ser re-executada. **Nada a re-executava.** Os numeros envelheciam dentro do proprio ciclo, muitas vezes por tasks da mesma fatia, e seguiam sendo lidos com autoridade de fato canonico.

```yaml
brain_staleness:                   # LEITOR: /qa (passo 6.5), /readiness launch, gap-radar
  - claim: string                  # a afirmacao, como a spec a escreve
    source: string                 # ancora da spec/task/`covers.closes` que a carrega
    instrument: string             # o comando re-executado
    declared_value: string         # o que o artefato afirma
    measured_value: string         # o que o instrumento devolveu agora
    ran_at: string                 # ISO-8601
    severity: high | medium        # `high` quando o numero sustenta `covers.closes` ou
                                   #   criterio de aceitacao — ali ele nao e informativo,
                                   #   e PREMISSA DE FECHAMENTO
    expected_drift: true | false   # `expires_when` ja satisfeito: o achado e esperado e o
                                   #   desfecho e RE-CARIMBAR, nao investigar
    not_runnable_reason: string | null   # instrumento indisponivel neste ambiente — sai da
                                   #   lista COM CAUSA (regra do capability_probe, v1.83.0).
                                   #   Indisponibilidade nunca entra como verde nem como divergencia.
```

**Fronteira.** Numero afirmado **sem** instrumento e `measured_claim_without_instrument` (v1.75.0), do `impl-reviewer` — aqui apenas se registra que o numero **nao pode ser conferido**. `brain_staleness` cobre o caso oposto e mais perigoso: o instrumento **existe**, e ninguem o rodou.

---

## Posicao no fluxo

`/qa` produz relatorio no path resolvido pela track ativa:

- Trunk: `{brain}/reviews/qa/<run-id>.md`.
- Branch: `{brain}/reviews/branches/{slug}/qa/<run-id>.md`.

`run-id` segue formato `<iso-timestamp-utc>-<short-sha>` (ex.: `2026-04-28T14-32-09Z-a3f7c12`).

Diferente de `wave-review` e `spec-review` (que bloqueiam fases anteriores), `qa-report` **nao bloqueia pipeline por default** — e evidencia auditavel pos-DoD. Falhas `critical` registram bug em `evolution/bug-log.md` mas nao impedem commit/release a menos que o usuario configure gate explicito.

Operadores consumidores:

- **Usuario humano:** le para decidir proximo passo (rodar `/fix` em bugs criticos, aceitar drift com override, prosseguir para release).
- **`evolving-bugfix`:** le `failures[]` para gerar entradas em `bug-log.md`.
- **`self-improve`:** le agregado de relatorios para detectar padroes recorrentes (ex.: certa fatia falha sempre o mesmo cenario BDD).

---

## Estrutura (YAML + Markdown)

Cabecalho YAML obrigatorio:

```yaml
---
id: "qa-run-{run_id}"
type: qa-report
schema_version: "1.0"
generated_at: "<iso-timestamp-utc>"
generated_by: "/qa"

active_track:
  type: trunk | branch
  branch_slug: <string ou null>

scope: feature | regression | smoke | task
scope_target: <delivery-id | task-id | area | "all-critical">

snapshot:
  run_id: "<id do _graph/edges.yaml usado>"
  generated_against_stale_snapshot: false   # true quando usuario optou por prosseguir com snapshot defasado

test_plan:
  derived_from:
    - kind: scenario | invariant | slo | dod
      ref: "<path-ancora>"   # ex.: "sdd/deliveries/checkout/slice-spec.md#scenario-bdd-03"; kind=dod -> "...slice-spec.md#dod-{id}"
  total_test_cases: integer
  automated: integer
  manual: integer

results:
  total: integer
  passed: integer
  failed: integer
  blocked: integer        # test cases nao executados por dependencia ou ancora broken
  skipped: integer        # test cases marcados skip explicitamente

coverage:
  bdd_scenarios_covered: integer
  bdd_scenarios_total: integer
  invariants_covered: integer
  invariants_total: integer
  slos_covered: integer
  slos_total: integer
  dod_items_covered: integer     # (v1.57.0+) itens de DoD qa_verifiable cobertos por test case
  dod_items_total: integer       # (v1.57.0+) itens de DoD qa_verifiable no test_plan

failures:
  - test_case_id: "tc-<seq>"
    type: e2e | integration | contract | visual | accessibility | performance | manual
    derived_from: "scenario-<id> | invariant-<id> | slo-<id> | dod-<id>"
    severity: critical | high | medium | low
    summary: <string curto>
    reproduction_steps: <string ou path>
    evidence_paths:                # screenshots, logs, outputs capturados
      - "<path relativo ao Brain root ou App root>"
    bug_id: <id em evolution/bug-log.md ou null>   # null se severidade nao exige registro
    spec_anchor: "<path-ancora ferida>"

bugs_registered:                   # ids gravados em evolution/bug-log.md neste run
  - "<bug-id>"

regressions:                       # (v1.58.0+) cenarios/invariantes de features JA entregues que voltaram a falhar
  - affected_spec_id: string       # spec da feature previamente entregue que regrediu
    previous_run_id: string | null # run de qa anterior que passava (quando disponivel)
    bug_ref: string | null         # nova entrada em bug-log.md com related.regression_of preenchido (R5 eleva severidade)
    derived_from: "scenario-<id> | invariant-<id>"

override_log:                      # populado se usuario forcou prosseguir com falhas critical
  - reason: <string explicita>
    overridden_at: <iso-timestamp>
    overridden_by: <git author do metadata.yaml>

next_steps:                        # sugeridos pelo skill para o usuario
  - <string>

consumers: []                      # back-link reverso pelo /brain-map (nao escrever a mao)
sources:                           # back-link forward (specs/cenarios cobertos por este run)
  - kind: scenario | invariant | slo | dod
    path: "<path-ancora>"
---
```

## Corpo Markdown

Apos o YAML, corpo livre com:

1. **Resumo executivo** — 2 a 3 paragrafos com escopo, resultado geral, decisao recomendada.
2. **Falhas detalhadas** — uma subsecao por failure com reproducao, evidencia, hipotese de causa.
3. **Cobertura nao alcancada** — cenarios/invariantes/SLOs que ficaram sem test case (justificativa: ancora broken, automatizacao impossivel, etc.).
4. **Bugs registrados** — tabela com `bug_id`, severidade, link para entrada em `bug-log.md`.
5. **Override (se aplicavel)** — justificativa explicita.
6. **Proximos passos** — lista numerada.

---

## Regras

1. **Path resolution:** sempre via `active_track`. Trunk usa `reviews/qa/`; branch usa `reviews/branches/{slug}/qa/`.
2. **Anchor canonico:** todos os paths em `failures[].spec_anchor`, `sources[].path`, `test_plan.derived_from[].ref` sao **relativos ao Brain root** (sem prefixo `{slug}-brain/`).
3. **Snapshot freshness:** `snapshot.run_id` e obrigatorio. `generated_against_stale_snapshot=true` exige que o relatorio seja consumido com cautela (warning visivel em qualquer pagina que cite este run).
4. **Sem mutacao de spec:** o relatorio nao altera spec. Bugs viram entrada em `bug-log.md` (consumido por `/fix`).
5. **EdgeType derivado:** quando `failure.derived_from` aponta `scenario-<id>`, edge gerado e do tipo `tested_by` reverso (a spec passa a ter este `qa-report` como `consumer`).
6. **Reverse link:** apos gravar, skill `/qa` invoca `/brain-map reverse-link-only --target reviews/qa/<run-id>.md` (e `--target reviews/branches/{slug}/qa/<run-id>.md` em branch).

---

## Exemplo minimo

```yaml
---
id: "qa-run-2026-04-28T14-32-09Z-a3f7c12"
type: qa-report
schema_version: "1.0"
generated_at: "2026-04-28T14:32:09Z"
generated_by: "/qa"
active_track: { type: trunk, branch_slug: null }
scope: feature
scope_target: "checkout-v2"
snapshot:
  run_id: "snap-2026-04-28T14-30-00Z-b9e1d44"
  generated_against_stale_snapshot: false
test_plan:
  derived_from:
    - kind: scenario
      ref: "sdd/deliveries/checkout-v2/slice-spec.md#scenario-bdd-01"
    - kind: invariant
      ref: "sdd/deliveries/checkout-v2/slice-spec.md#invariant-inv-04"
  total_test_cases: 12
  automated: 10
  manual: 2
results: { total: 12, passed: 11, failed: 1, blocked: 0, skipped: 0 }
coverage:
  bdd_scenarios_covered: 8
  bdd_scenarios_total: 8
  invariants_covered: 3
  invariants_total: 3
  slos_covered: 2
  slos_total: 2
failures:
  - test_case_id: "tc-007"
    type: e2e
    derived_from: "scenario-bdd-04"
    severity: high
    summary: "Cupom percentual nao acumula com frete gratis para CEP elegivel."
    reproduction_steps: "Adicionar produto, aplicar cupom 'PERC10', informar CEP 01001-000, conferir total."
    evidence_paths:
      - "operational/qa-evidence/2026-04-28T14-32-09Z-a3f7c12/tc-007-screenshot.png"
    bug_id: "bug-2026-04-28-001"
    spec_anchor: "sdd/deliveries/checkout-v2/slice-spec.md#scenario-bdd-04"
bugs_registered:
  - "bug-2026-04-28-001"
override_log: []
next_steps:
  - "/fix bug-2026-04-28-001 antes de release v2.3."
sources:
  - kind: scenario
    path: "sdd/deliveries/checkout-v2/slice-spec.md#scenario-bdd-01"
---
```
