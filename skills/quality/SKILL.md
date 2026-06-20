---
description: "/quality — gera relatorio de qualidade estatica do projeto contra os thresholds modelados na Lente 32 (v1.23.0+). Roda ferramentas configuradas + reporta findings + tendencia agregada. Opt-in. Paralela a /qa (planos de teste dinamicos)."
argument-hint: "[--scope=<subsystem>] [--baseline] [--ci-gate]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Bash
---

# /quality — Static Code Quality Report

## Contexto

O usuario quer auditar a qualidade estatica do projeto contra os thresholds modelados na Lente 32 (v1.23.0+). Skill nova, opt-in, paralela a `/qa` (que cobre planos de teste dinamicos).

## Distincao canonica vs skills irmas

| Skill | Cobre |
|-------|-------|
| **`/quality` (v1.23.0+)** | Metricas estaticas: complexity, size, nesting, duplication, maintainability index. Lente 32. |
| **`/qa`** | Planos de teste dinamicos: feature/regression/smoke/task. Lente 8 + Lente 25. |
| **`/review`** | Revisao implementacao vs spec. impl-reviewer. |
| **`/spec-review`** | Revisao semantica de spec SDD. spec-reviewer. |
| **`/wave-review`** | Revisao semantica de onda de modelagem. wave-reviewer. |

## Instrucoes

1. Resolver contexto: ler `metadata.yaml` + Lente 32 modelada (`{slug}-brain/modeling/wave-8/lens-32-static-code-quality.md`).
2. **Pre-condicao:** Lente 32 deve estar modelada. Se ausente: bloquear com `lens_32_not_modeled` e instruir rodar `/model wave-8` antes.
3. **Pre-condicao 2:** `static_analysis_tool` decidido no DAG deve ser != `none`. Se `none`: bloquear com `no_tool_configured` e sugerir reabrir DAG.
4. Interpretar argumento:
   - **Sem argumento:** rodar relatorio completo (todas as metricas, todo o codebase).
   - **`--scope=<subsystem>`:** filtrar por subsistema (exige Lente 22 com boundaries declarados).
   - **`--baseline`:** snapshot inicial — registra valores correntes como baseline para futuras comparacoes de tendencia.
   - **`--ci-gate`:** modo CI — exit code 0 se passou, !=0 se falhou. Para integracao com pipelines.
5. Resolver ferramenta configurada (Fase 2 da Lente 32) e rodar:
   - **`linter_only`:** rodar linters per linguagem (radon Python, eslint-complexity JS, gocyclo Go, etc.) detectados via stack.
   - **`sonarqube` / `sonarcloud`:** invocar SonarQube Scanner (`sonar-scanner` CLI).
   - **`codeclimate`:** invocar CodeClimate CLI.
   - **`qodana_jetbrains`:** invocar Qodana CLI.
   - **`codescene`:** invocar CodeScene CLI.
   - **`hybrid`:** combinar resultados de multiplas ferramentas.
6. Coletar metricas:
   - Cyclomatic complexity por funcao.
   - Cognitive complexity por funcao.
   - Module/file size em LOC.
   - Function/method size em LOC.
   - Nesting depth por funcao.
   - Maintainability index por arquivo.
   - Code duplication percentual.
7. Comparar com thresholds da Lente 32. Classificar findings:
   - **`pass`:** metrica abaixo do warning threshold.
   - **`warning`:** metrica entre warning e hard_block threshold.
   - **`hard_block`:** metrica acima do hard_block threshold (bloqueio em CI).
8. Aplicar `threshold_strategy`:
   - **`global`:** mesmo threshold para tudo.
   - **`per_layer`:** thresholds diferentes por layer (frontend vs backend logic vs services).
   - **`per_subsystem`:** thresholds por subsistema declarado na Lente 22.
9. Aplicar `new_code_period_policy` (quando SonarQube/SonarCloud): comparar apenas codigo modificado no periodo.
10. Aplicar `hotspot_detection`: cruzar metricas com `git log` para identificar arquivos com alta churn + alta complexity.
11. Gerar relatorio estruturado:

```yaml
quality_report:
  generated_at: "{ISO-8601}"
  project_slug: "{slug}"
  lens_32_version: "{semver}"
  static_analysis_tool: "{tool}"
  scope: "global | subsystem:{name}"
  baseline_run_id: "{run-id-baseline}" | null
  metrics_summary:
    files_analyzed: 1234
    functions_analyzed: 5678
    cyclomatic_complexity:
      max: 23
      median: 4
      p95: 12
      threshold_violations:
        warning: 15
        hard_block: 3
    cognitive_complexity:
      max: 35
      median: 6
      p95: 18
      threshold_violations:
        warning: 12
        hard_block: 2
    module_size:
      max: 712
      median: 124
      p95: 320
      threshold_violations:
        warning: 8
        hard_block: 1
    function_size: {...}
    nesting_depth: {...}
    maintainability_index: {...}
    code_duplication: {percentual_total: 2.3pct, violations: []}
  hotspots:                                # quando hotspot_detection ativo
    - file: "src/payments/processor.py"
      complexity: 18
      churn_30d: 42
      hotspot_score: 7.5
  trend:                                   # quando trend_dashboard ativo
    cyclomatic_p95_30d: [10, 11, 12, 12, 11, 12]
    duplication_30d: [2.1, 2.2, 2.3, 2.3, 2.4, 2.3]
  status: pass | warnings_only | hard_block_failures
  ci_gate_exit_code: 0 | 1
  recommended_actions:
    - "Refatorar processor.py — complexity 18 + churn alto."
    - "Reduzir module_payments.py de 712 para <500 LOC."
  next_steps:
    - "Rodar /review nas tasks afetadas para verificar contra spec."
    - "Configurar exclude paths se duplication detectou test fixtures legitimos."
```

12. Persistir snapshot em `{slug}-brain/operational/quality-reports/{timestamp}.yaml` para tracking de tendencia.

## Anti-padroes que esta skill ajuda a detectar

- **Coverage theater** (cross Lente 8): cruzando relatorio de `/qa` (coverage) com este (complexity). Coverage 90pct + complexity p95=15 = coverage theater suspeito.
- **Complexity inflation:** tendencia agregada piorando mesmo com gates pontuais passando.
- **Static analysis fadiga:** numero de warnings crescendo sem revisao (cross com Lente 27 ownership).
- **Threshold sem owner:** warnings nao revisados.

## Pre-condicoes

- Lente 32 modelada (`/model wave-8` rodado).
- `static_analysis_tool` decidido (Fase 2 da Lente 32 pos-Stack Gate).
- Ferramenta configurada no projeto (SonarQube/CodeClimate/Qodana instalado e configurado, ou linters per linguagem disponiveis).

## Pos-condicoes

- Snapshot persistido em `{slug}-brain/operational/quality-reports/{timestamp}.yaml`.
- Exit code 0 (pass) ou !=0 (hard_block failures) em modo `--ci-gate`.
- Relatorio impresso no terminal com tabela + recommended actions.

## Referencias

- Lente 32: `agents/modeling/wave-8/lens-32-static-code-quality.md`
- Portal: `_core/MODELING_PORTAL/core/lens-32-static-code-quality/`
- Schema: `schemas/modeling/per-lens/lens-32-schema.md`
- DAG canonico: `_core/DECISION_AXES_BY_LENS.md` (secao Lente 32)
- Catalogo de principios (cross v1.22.0+): `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md` (principio `static_quality_gates`)
- Skill irma: `/qa` (planos de teste dinamicos), `/review` (revisao implementacao)
- Consumidor downstream: `impl-reviewer` (finding `static_quality_threshold_violation`)

ARGUMENTS: $ARGUMENTS
