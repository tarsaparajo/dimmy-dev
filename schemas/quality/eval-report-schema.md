# Schema: Eval Report (Relatorio de Execucao de Eval Suite — EDD)

**Tipo:** Schema de saida estruturada
**Consumidores:** agente `impl-eval-executor` (produtor), `impl-orchestrator` (le pass/fail do run para o DoD EDD), skills `/readiness launch` (dimensao Eval) e `/status` (ultimo run), `evolving-bugfix` (regressao estocastica → golden push), `self-improve` (padroes de degradacao)
**Fase:** Implementing (EDD — post-executor, para componente estocastico)
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md`

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) e a identidade. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Posicao no fluxo

O `impl-eval-executor` roda a eval suite e captura o run completo (traces / judge_logs / failures) no **App** (`{slug}-app/evals/runs/{ts}/summary.json` — dado executavel, P15). Alem disso, grava um **eval-report canonico no Brain**, ancorado e auditavel:

- Trunk: `{brain}/reviews/evals/{run-id}.md`.
- Branch: `{brain}/reviews/branches/{slug}/evals/{run-id}.md`.
- `run-id` = `<iso-timestamp-utc>-<short-sha>`.

Ate v1.57.0 o run vivia **so no App** (`summary.json`), fora do Brain e fora do grafo — sem schema nem ancora; o `/readiness launch` (dimensao Eval) tinha de globar o filesystem por "ultimo run dentro dos thresholds". Este artefato e a **fonte canonica ancorada** do resultado do eval; o `summary.json` no App continua sendo o dado bruto completo (apontado por `run_pointer`).

Operadores consumidores:
- **impl-orchestrator / DoD:** le `verdict` + `metrics` (regression_rate / p95 / adversarial dentro do limiar = DoD EDD atendido).
- **/readiness launch (dimensao Eval):** ultimo run da track dentro dos thresholds.
- **evolving-bugfix:** regressao estocastica registrada vira golden push (bug-log regra 8).

---

## Estrutura (YAML + Markdown)

Cabecalho YAML obrigatorio:

```yaml
---
id: "eval-run-{run-id}"
type: eval-report
schema_version: derivado   # v1.105.0+ — era o LITERAL "1.0" com conteudo muito
                           #   posterior. Um numero de versao que nao acompanha
                           #   o conteudo e uma afirmacao ERRADA sobre o proprio
                           #   documento, e ela ja produziu um achado falso: um
                           #   agente leu "1.0", concluiu que o schema era
                           #   antigo, e reportou como ausente um campo
                           #   presente. Deriva da versao do plugin na escrita.
generated_at: "<iso-timestamp-utc>"
generated_by: "impl-eval-executor"

active_track:
  type: trunk | branch
  branch_slug: string | null

task_ref: "task-{id}"
spec_ref: "slice-spec-{delivery-id}"

run_pointer: "{slug}-app/evals/runs/{ts}/"   # dado bruto completo no App (summary.json / traces / judge_logs / failures.json)

verdict: passed | failed | aborted_budget | aborted_critical_regression
       | inconclusive | not_runnable

# v1.114.0+ — o DESENHO da avaliacao, promovido a campo.
#
# O executor **inventou este bloco** por conta propria, porque precisava dele:
# sem o desenho declarado, um `verdict` nao diz sobre o que ele e veredito.
# **Inventar e o sinal, nao o defeito** — um campo que o substrato cria sozinho
# e a evidencia mais forte disponivel de que ele faltava no schema.
# v1.115.0 — o caso de golden que CARREGA POLITICA.
#
# Medido: **77 de 156 casos (49,4%)** de um golden real carregavam uma decisao
# de politica — o limiar de recusa, a fronteira do que o produto se nega a
# fazer. E **o numero mais estrito do repositorio vivia numa constante de
# codigo**, invisivel para toda revisao de spec: nenhum artefato do Brain o
# declarava, nenhum revisor podia confronta-lo, e mudar o golden mudava a
# POLITICA DO PRODUTO sem passar por decisao nenhuma.
#
# Um caso marcado `policy_carrier` nao pode ser alterado nem removido sem o
# mesmo portao que governa uma decisao de produto (P1).
golden_policy:
  - case_ref: string
    policy_carrier: true | false
    policy_statement: string | null   # obrigatorio quando true — a decisao que o caso encarna
    decided_in: string | null         # a ancora do ADR/lente que a decidiu; null = NAO decidida
                                      #   em lugar nenhum, e isso e o achado

eval_design:
  - dimension: string           # o que esta sendo avaliado
    method: string              # como (judge, assercao, comparacao com golden, humano)
    sample_source: string       # de onde vieram os casos
    sample_size: integer
    decision_rule: string       # a regra que transforma as saidas em veredito
    known_blind_spot: string | null
                                # o que este desenho NAO consegue ver. Sem o campo, a
                                #   ausencia de achado numa dimensao e lida como
                                #   ausencia de problema nela.
# v1.114.0+ — os dois estados que o `qa-report` JA TINHA, no mesmo plugin.
#
#   `inconclusive`: a suite rodou e o resultado NAO decide (juiz sem consenso,
#     amostra insuficiente, variancia acima do limiar declarado).
#   `not_runnable`: a suite NAO rodou por falta de pre-condicao — chave ausente,
#     modelo indisponivel, golden nao materializado. Distinto de `aborted_*`,
#     que sao paradas DECIDIDAS no meio da execucao.
#
# A assimetria era o defeito: a mesma pipeline classificava desfecho de teste
# com seis valores e desfecho de eval com quatro, e os dois que faltavam sao
# justamente os que separam "o sistema esta ruim" de "eu nao consegui medir".
# Um eval `not_runnable` reportado como `failed` produz investigacao de
# qualidade sobre um componente que nunca foi avaliado.

# Reprodutibilidade (v1.58.0+) — o que torna o run repetivel
reproducibility:
  seeds: string[]                # seeds usados (quando o framework suporta)
  model_version: string          # ex: claude-sonnet-4-5-20250514
  judge_models: string[]         # modelos dos juizes (multi-judge)
  dataset_ref: "{slug}-app/evals/datasets/"  # golden consumido (LAR CANONICO: App, P15)
  eval_framework: string         # agentevals | braintrust | promptfoo | custom

# Resultado por dimensao vs threshold (as 4 dimensoes ortogonais do agent-evaluation-protocol)
dimensions:
  - dimension: trajectory | tool_call | final_output | operational
    score: float
    threshold: float
    pass: boolean

metrics:                         # os thresholds canonicos do CI (impl-eval-executor §11.4)
  regression_rate: { value: float, max: float, pass: boolean }
  cost_per_eval_usd: { value: float, max: float, pass: boolean }
  p95_latency_ms: { value: integer, max: integer, pass: boolean }
  adversarial_pass_rate: { value: float, min: float, pass: boolean }
  cost_total_usd: float

failures_summary:                # resumo (o detalhe vive em run_pointer/failures.json)
  count: integer
  categories: string[]           # ex: surprise, silent_failure, novel_adversarial, long_tail

consumers: []                    # back-filled pelo /brain-map
sources:                         # forward — task + spec + golden consumidos
  - kind: task | slice_spec | golden_dataset
    path: "<path-ancora>"
---
```

## Corpo Markdown

Apos o YAML, corpo livre com:

1. **Resumo executivo** — veredito, o que passou/estourou, decisao recomendada.
2. **Dimensoes** — score vs threshold por dimensao.
3. **Falhas** — resumo por categoria (detalhe em `run_pointer/failures.json`).
4. **Regressao/golden** — casos que devem virar golden (loop com `evolving-bugfix`).
5. **Proximo passo** — `passed` → DoD EDD atendido; `failed` → bloqueio para revisao humana (`blocked_reason: eval_failed`).

---

## Regras

1. **Path resolution:** via `active_track`. Trunk `reviews/evals/`; branch `reviews/branches/{slug}/evals/`.
2. **run_pointer obrigatorio:** o dado bruto (golden, traces, judge_logs, failures) vive no **App** (P15 — golden e run sao dado executavel, nunca Markdown do Brain). Este relatorio e o resumo ancorado, nao o dado.
3. **`verdict: passed`** exige todas as `dimensions[].pass = true` **E** `metrics.*.pass = true`.
4. **Reverse link:** apos gravar, invocar `/brain-map reverse-link-only --target reviews/evals/{run-id}.md`.
5. **Consumo no go-live:** `/readiness launch` (dimensao Eval) le o **ultimo** eval-report da track; ausente = `launch_eval_threshold_breach` (`high`); estourado = (`critical`).
6. **Loop de regressao:** failure que reincide vira golden push via `evolving-bugfix` (bug-log regra 8); o `impl-eval-executor` puxa `regression.jsonl` derivado de incidentes.

---

## Exemplo minimo

```yaml
---
id: "eval-run-2026-07-18T11-02-00Z-d7e2f10"
type: eval-report
schema_version: derivado
generated_at: "2026-07-18T11:02:00Z"
generated_by: "impl-eval-executor"
active_track: { type: trunk, branch_slug: null }
task_ref: "task-051"
spec_ref: "slice-spec-support-agent"
run_pointer: "support-agent-app/evals/runs/2026-07-18T11-01-00Z/"
verdict: passed
reproducibility:
  seeds: ["42"]
  model_version: "claude-sonnet-4-5-20250514"
  judge_models: ["claude-sonnet-4-5", "gpt-4o", "gemini-1.5-pro"]
  dataset_ref: "support-agent-app/evals/datasets/"
  eval_framework: "braintrust"
dimensions:
  - { dimension: final_output, score: 0.94, threshold: 0.90, pass: true }
  - { dimension: tool_call, score: 0.98, threshold: 0.95, pass: true }
metrics:
  regression_rate: { value: 0.01, max: 0.05, pass: true }
  cost_per_eval_usd: { value: 0.004, max: 0.01, pass: true }
  p95_latency_ms: { value: 2100, max: 3000, pass: true }
  adversarial_pass_rate: { value: 0.97, min: 0.95, pass: true }
  cost_total_usd: 0.62
failures_summary: { count: 2, categories: ["long_tail"] }
consumers: []
sources:
  - kind: task
    path: "sdd/deliveries/support-agent/tasks/task-051.md"
  - kind: golden_dataset
    path: "support-agent-app/evals/datasets/"
---
```

## `scope: consolidation_of_existing_evidence` (v1.125.0+)

Declara que o artefato **nao executou** — ele **indexa** evidencia que existe fora do path canonico (tipicamente dentro de relatorios de QA). Sem este valor, o gate que nao encontra o artefato instrui a **executar o que ja foi executado**, e o operador ou inventa o artefato para calar o gate ou re-executa trabalho feito. **Nenhuma das duas e a acao correta, e o gate nao oferecia a terceira.**
