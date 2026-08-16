# Schema: Deployment Gate Policy (Politica de Gates de Deploy)

**Tipo:** Schema de saida estruturada — bloco do output da Lente 25 (Release Engineering)
**Consumidores:** agente `lens-25-release` (produtor), `impl-devops` (materializa o gate enforçado no CD), `/readiness launch` (preview consultivo), `impl-reviewer` (finding `deployment_gate_fidelity_gap`), `/status`
**Fase:** Modeling (Onda 7, Lente 25) → materializado na Implementacao (`impl-devops`)
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md`

---

## Posicao no fluxo

O `deployment_gate_policy` e o **contrato unico** que declara, para ESTE projeto, quais gates guardam a promocao a producao — **por dimensao, com thresholds, deterministico + estocastico**. Ate v1.58.0 os gates existiam DISPERSOS em 6 lugares que nao conversavam (gate de eval CI, quality gate estatico da Lente 32, CI checks da Lente 8, ladder do impl-devops, can-i-deploy de contrato da Lente 12, progressive delivery + auto-rollback da Lente 25), e o `/readiness launch` reunia-os so como **preview consultivo read-only**. Este schema unifica.

- **Modelado** pela **Lente 25** (Release Engineering) — que **COMPOE (nao re-decide)** as contribuicoes das lentes donas de cada threshold: Lente 8 (coverage), Lente 32 (static quality gate), Lente 12 (can-i-deploy), Lente 16/`core/security` (SAST/scan), Lente 21/EDD (eval thresholds), Lente 25 (canary/DORA/rollback).
- **Materializado** pelo `impl-devops` como um **required-check de CI** (`deploy-gate`/`can-i-deploy` job) que **BLOQUEIA a promocao a producao** quando qualquer gate `blocking: hard` aplicavel falha.
- **Preview** pelo `/readiness launch` (consultivo, read-only) — as 8 dimensoes de prontidao sao o gemeo pre-voo do gate enforçado.

**Fronteira P1 / invariante do impl-devops:** o gate materializado bloqueia a **promocao/required-check**; o `apply`/deploy real permanece **human-gated** (o `impl-devops` NUNCA aplica infra — para no plan/dry-run). O policy nunca declara um gate que aplique infra.

**"Pontes nao portoes":** o policy e **applicability-gated** — so entra o gate cuja dimensao o projeto efetivamente tem (projeto sem componente estocastico nao tem gate de eval; sem superficie sensivel, sem gate de SAST). O plugin **desenha** o conjunto de gates conforme a especificidade do projeto, nao impoe um set fixo.

## Estrutura (YAML)

```yaml
deployment_gate_policy:            # null quando o projeto nao tem superficie de deploy
  applies_to: [staging, prod]      # ambientes que o policy guarda
  gates:
    - id: string                   # slug do gate (ex: coverage-min, eval-regression, static-quality)
      dimension: tests | coverage | static_quality | contract | sast_security | build   # deterministico
                | eval_regression | eval_latency | eval_adversarial | guardrail_score    # estocastico
                | dod_complete | security_p0 | canary_burn_rate | rollback_ready          # cross-cutting
      applicable: boolean          # a PONTE — true so quando o projeto tem a dimensao (senao o gate nao entra)
      blocking: hard | advisory    # hard = bloqueia a promocao; advisory = warning com ack (default: hard)
      threshold_ref: string        # aponta a DECISAO da lente dona (nunca re-decide): ex "lens-08:coverage_min",
                                   # "lens-32:static_quality_gate", "metadata.quality_thresholds.deploy_gate.regression_rate_max"
      threshold_value: string | null  # valor concreto resolvido (preenchido na materializacao pelo impl-devops)
      check_binding: string        # como vira required-check no CD (ex: "required status check: sonarcloud/quality-gate";
                                   # "job deploy-gate step eval: eval-report.verdict==passed"; "can-i-deploy --pacticipant")
      # v1.111.0 — o PREDICADO DE SAIDA, obrigatorio (`_core/VERIFICATION_CONTRACT.md` §1).
      #
      # `check_binding` amarra o check pelo NOME e **presume** o contrato dele.
      # Ate a v1.110.0 este schema declarava `blocking: hard|advisory` sem
      # nenhuma condicao escrita sob a qual a saida conta como aprovacao: o
      # portao sabia QUEM chamar e nao sabia O QUE conta como passar.
      predicate: string            # a condicao DECIDIVEL sobre a saida, citando a SAIDA
                                   #   e nao so o exit code. Ex: "exit_code == 0 E a
                                   #   saida contem 'contracts: 0 failing'"
      piped: boolean               # default false. `true` EXIGE `set -o pipefail` no comando:
                                   #   num pipe sem ele o status e o do ULTIMO comando, e
                                   #   `falha | tee log` sai **0**. Medido: `pipefail` tinha
                                   #   **zero ocorrencias no plugin inteiro** ate a v1.111.0.
      command_exists_checked_against: string | null
                                   # v1.111.0 — a fonte independente que DECLARA o comando
                                   #   (`package.json#scripts`, `ci/**`, `Makefile`, `PATH`),
                                   #   conferida ANTES de gravar. Medido: **23 itens**
                                   #   declaravam comandos inexistentes — cada um teria sido
                                   #   apanhado na origem por uma leitura.
      # v1.112.0 — o portao que usa ARVORE LIMPA como aprovacao.
      #
      # `git status --porcelain` vazio e um predicado comum e uma armadilha:
      # ele reprova **toda fatia que acrescenta arquivo**, que e exatamente a
      # operacao que a maioria das fatias existe para fazer. Medido: **2
      # portoes** aprovando por arvore limpa, e a fatia ficava vermelha **ate
      # commitar** — o portao punia o trabalho em vez do defeito.
      #
      # Quando arvore limpa E o predicado correto (ex: "o gerador e
      # deterministico e nao deve produzir diff"), o portao declara o conjunto
      # ESPERADO de novos: o que esta na lista nao e residuo. Sem isso ->
      # `gate_hostile_to_addition`.
      expected_new_paths: [string] | null
                                   # globs dos arquivos que a fatia PODE acrescentar sem
                                   #   que o portao os leia como residuo. `null` = o portao
                                   #   nao usa arvore limpa como predicado.
      env_scope: [staging, prod]   # onde este gate especifico enforça
      advisory_rationale: string | null  # obrigatorio quando blocking: advisory (por que nao e hard)
  materialization:                 # preenchido pelo impl-devops
    workflow_ref: string | null    # ex: {slug}-app/.github/workflows/deploy-gate.yml
    materialized: boolean
  anchor_to: [string]              # lentes/substratos que fornecem os thresholds (lens-08, lens-32, core/security, core/devops, ...)
```

## Regras de Validacao

1. **Applicability-gated ("pontes nao portoes").** Um gate so entra com `applicable: true` — dimensao que o projeto nao tem NAO gera gate. O policy nunca inventa gate sem dimensao real (senao vira "portao" fixo, nao "ponte" desenhada).
2. **Nunca re-decide threshold (P3).** `threshold_ref` sempre aponta a decisao da lente dona (coverage=Lente 8, quality=Lente 32, eval=Lente 21/EDD, contract=Lente 12, SAST=Lente 16/`core/security`, canary/rollback=Lente 25). A Lente 25 **compoe**, nao reabre eixo alheio.
3. **Default `hard`.** `blocking` default e `hard`; `advisory` exige `advisory_rationale` (justificar por que um gate presente nao bloqueia).
4. **Fronteira P1/devops.** O gate materializado bloqueia a **promocao** (required-check), nunca o `apply` real (human-gated fora do `impl-devops`). O policy nunca declara gate que aplique infra.
5. **Thresholds estocasticos (v1.59.0+).** Os thresholds de eval (regression_rate / p95 / adversarial) resolvem de `metadata.yaml#quality_thresholds.deploy_gate` — o **lar canonico**, fim dos placeholders soltos (`threshold_absoluto`/`slo_producao`/`threshold_seguranca`) do `eval_workflow.yaml`.
6. **Materializacao.** O `impl-devops` preenche `materialization` + `threshold_value`. Gate `hard` aplicavel sem materializacao = finding `deployment_gate_fidelity_gap` (impl-reviewer) + `launch_deploy_gate_unmaterialized` (/readiness launch).
7. **Preview vs enforçado.** As 8 dimensoes do `/readiness launch` sao o **preview consultivo** (read-only); este policy + a materializacao do `impl-devops` sao o **enforçado** no CD. As duas taxonomias sao alinhadas (mesma cobertura por dimensao).

## Exemplo minimo

```yaml
deployment_gate_policy:
  applies_to: [staging, prod]
  gates:
    - id: coverage-min
      dimension: coverage
      applicable: true
      blocking: hard
      threshold_ref: "lens-08:coverage_min"
      threshold_value: "80%"
      check_binding: "required status check: ci/coverage >= 80"
      env_scope: [staging, prod]
      advisory_rationale: null
    - id: static-quality
      dimension: static_quality
      applicable: true
      blocking: hard
      threshold_ref: "lens-32:static_quality_gate"
      threshold_value: "sonar quality gate: pass"
      check_binding: "required status check: sonarcloud/quality-gate"
      env_scope: [staging, prod]
      advisory_rationale: null
    - id: eval-regression
      dimension: eval_regression
      applicable: true               # projeto TEM componente estocastico
      blocking: hard
      threshold_ref: "metadata.quality_thresholds.deploy_gate.regression_rate_max"
      threshold_value: "0.05"
      check_binding: "job deploy-gate step eval: eval-report.metrics.regression_rate.pass==true"
      env_scope: [prod]
      advisory_rationale: null
    - id: security-p0
      dimension: security_p0
      applicable: true
      blocking: hard
      threshold_ref: "core/security:foresight_p0"
      threshold_value: "zero P0 aberto"
      check_binding: "job deploy-gate step security: bug-log sem security critical aberto"
      env_scope: [prod]
      advisory_rationale: null
  materialization:
    workflow_ref: "app/.github/workflows/deploy-gate.yml"
    materialized: true
  anchor_to: ["lens-08-tests", "lens-32-static-code-quality", "core/security", "core/devops", "lens-21-harness"]
```
