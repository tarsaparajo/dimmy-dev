# Schema: Model Selection Playbook (Playbook de Selecao de Modelo — EDD)

**Tipo:** Schema de registro vivo consolidado (documental, Brain) — decisoes de benchmark de modelo da EDD
**Artefato:** `{brain}/sdd/model-playbook.md` (registro vivo **append-only**)
**Consumidores:** `impl-eval-executor` (produtor — anexa entrada apos o benchmark sweep; e leitor em task futura via lookup), `sdd-stochastic` (consulta por `task_fingerprint` similar ao especificar agente estocastico), `lens-21-harness` (right-sizing informado por evidencia), `stack-gate` (ADR de LLM informado)
**Fase:** Implementacao (EDD) — consultado tambem na SDD (`sdd-stochastic`) e na Modeling (Lente 21, Stack Gate)
**Natureza da decisao:** **human-gated (P1)** — o operador fornece os candidatos e decide o escolhido; o playbook **recomenda** com lastro empirico, nunca decide sozinho.

---

## Posicao no fluxo

Ate v1.58.0 o benchmark comparativo prompt×model (A vs B vs C) existia apenas como **doutrina de duas frases** no `agent-evaluation-protocol` §7.3, explicitamente **nao materializada** pelo `impl-eval-executor`. A escolha de modelo era heuristica (Lente 21 right-sizing) + ADR (Stack Gate), **nunca informada por evidencia empirica comparativa**. Este schema materializa o benchmark + consolida as decisoes num playbook cross-task consultavel.

**Fronteira com o multi-judge (nao confundir).** O **multi-judge** (N=3 juizes, §5.5 do protocolo) reduz viés na avaliacao de **UMA** saida. O **model-sweep** ranqueia **N modelos-candidatos** para a **MESMA** funcao do agente. Coexistem: o sweep **usa** o pipeline multi-judge para pontuar cada candidato de forma nao-enviesada.

**P15 — homes dos artefatos.** Runs brutos do benchmark → App (`{slug}-app/evals/runs/`); os eval-reports por candidato → `reviews/evals/{run-id}.md` (v1.58.0+); a **decisao + ranking consolidado** → este playbook no Brain (`sdd/model-playbook.md`). O playbook e **documental** (decisao/ranking), nao dado executavel.

## Estrutura (YAML)

```yaml
model_playbook:                     # {brain}/sdd/model-playbook.md — append-only
  entries:
    - entry_id: string              # slug unico (function-slug + timestamp)
      created_at: string            # ISO-8601 (via _core/TIMESTAMP_PROTOCOL.md)
      task_ref: string              # a task/fatia que originou o sweep (sdd/tasks/...)
      task_fingerprint:             # chave de lookup de similaridade por campo (sem ML)
        function: string            # a funcao concreta do agente estocastico (ex: "color-transfer-technique-selection")
        capability: string          # capability macro (ex: "video-color-grading")
        architectural_pattern: string  # single_shot_classification | rag_augmented | multi_step_agent | tool_use | extraction | generation
        eval_dimensions: [string]   # dimensoes que importaram (ex: [task_success, faithfulness, latency])
      candidates:                   # fornecidos pelo OPERADOR (P1) via task.eval_task_details.candidate_models[]
        - model: string             # ex: "claude-fable-5"
          provider: string          # ex: "anthropic"
      scores:                       # por candidato — as 4 dimensoes EDD + metrics
        - model: string
          by_dimension: { task_success: number, faithfulness: number, instruction_adherence: number, safety: number }
          metrics: { p95_latency_ms: integer, cost_per_run_usd: number, regression_rate: number }
      ranking:                      # DERIVADO dos eval-runs (nao inventado)
        method: "bradley_terry | elo | mean_score"   # reusa a maquinaria do §5.5 do protocolo
        ordered: [ { rank: integer, model: string, score: number } ]
      chosen:                       # decisao HUMAN-GATED (P1)
        model: string
        rationale: string           # por que este — pode NAO ser o top score (peso de custo/latencia/lock-in)
        decided_by: string          # operador
      eval_report_refs: [string]    # um eval-report por candidato em reviews/evals/{run-id}.md
      golden_dataset_ref: string    # golden usado (App: {slug}-app/evals/datasets/...)
```

## Regras de Validacao

1. **Candidatos sao do operador (P1).** O playbook nunca inventa candidatos — o operador declara `candidate_models[]` em `task.eval_task_details` (`schemas/sdd/task-schema.md`). Sweep sem `candidate_models[]` declarado nao roda.
2. **Ranking derivado dos eval-runs.** `ranking.ordered` e computado dos `scores` dos eval-reports — mesma maquinaria Bradley-Terry/Elo do §5.5 do `agent-evaluation-protocol`, aqui aplicada a **modelos-candidatos** (nao a juizes). Ranking sem eval-report de lastro e invalido.
3. **Escolha human-gated (P1).** `chosen.model` e decisao do operador — pode divergir do top-rank (custo, latencia, lock-in, soberania de dados). `chosen.rationale` registra o porque. Ausencia de rationale quando `chosen != ranking.ordered[0]` = incoerencia.
4. **Append-only.** Uma entrada por benchmark sweep. Re-benchmark da mesma funcao gera **nova** entrada (historico preservado via `created_at`), nunca sobrescreve a anterior.
5. **P15 — homes.** Runs brutos → App; eval-reports → `reviews/evals/`; decisao/ranking → este playbook (Brain). Materializar run bruto ou dataset dentro do playbook e anti-padrao (P15).
6. **Distinto do multi-judge.** Ver "Fronteira" acima — o sweep pontua N candidatos; o multi-judge pontua uma saida com N juizes. O sweep consome o multi-judge, nao o substitui.
7. **Lookup por similaridade e consultivo.** Consumidores (`sdd-stochastic`, `lens-21-harness`, `stack-gate`) fazem match por `task_fingerprint` (function / capability / architectural_pattern / eval_dimensions) e **recomendam** — nunca decidem automaticamente (P1). Match parcial (mesmo `architectural_pattern` + `eval_dimensions` sobrepostas) ja e sinal util.

## Exemplo minimo

```yaml
model_playbook:
  entries:
    - entry_id: "color-transfer-technique-selection-20260718T1400Z"
      created_at: "2026-07-18T14:00:00Z"
      task_ref: "sdd/tasks/task-042-color-transfer.md"
      task_fingerprint:
        function: "color-transfer-technique-selection"
        capability: "video-color-grading"
        architectural_pattern: "single_shot_classification"
        eval_dimensions: [task_success, faithfulness, latency]
      candidates:
        - { model: "claude-fable-5", provider: "anthropic" }
        - { model: "claude-opus-4-8", provider: "anthropic" }
      scores:
        - model: "claude-fable-5"
          by_dimension: { task_success: 0.94, faithfulness: 0.91, instruction_adherence: 0.96, safety: 1.0 }
          metrics: { p95_latency_ms: 1800, cost_per_run_usd: 0.021, regression_rate: 0.02 }
        - model: "claude-opus-4-8"
          by_dimension: { task_success: 0.92, faithfulness: 0.93, instruction_adherence: 0.95, safety: 1.0 }
          metrics: { p95_latency_ms: 2600, cost_per_run_usd: 0.038, regression_rate: 0.03 }
      ranking:
        method: bradley_terry
        ordered:
          - { rank: 1, model: "claude-fable-5", score: 0.93 }
          - { rank: 2, model: "claude-opus-4-8", score: 0.91 }
      chosen:
        model: "claude-fable-5"
        rationale: "Empate tecnico em qualidade; Fable 5 vence em p95 (1800ms vs 2600ms) e custo (-45%) para uma funcao single-shot de alto volume."
        decided_by: "operador"
      eval_report_refs:
        - "reviews/evals/run-042-fable5.md"
        - "reviews/evals/run-042-opus48.md"
      golden_dataset_ref: "{slug}-app/evals/datasets/color-transfer-golden.md"
```
