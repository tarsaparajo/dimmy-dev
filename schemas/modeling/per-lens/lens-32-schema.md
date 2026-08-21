# Schema: Lente 32 — Static Code Quality

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 8
**Agente:** agents/modeling/wave-8/lens-32-static-code-quality.md
**Versao do plugin:** v1.23.0+ (lente NOVA); **Phase 2 obrigatoria desde v1.26.0+**
**Phase 2 required:** true (v1.26.0+ — Lens 32 entrou na lista canonica das 15 lentes que recebem delta Phase 2, anteriormente 14)

---

## Cross-Lens Invariants (v1.25.0+)

> Invariantes canonicas de relacao com lentes irmas. Wave-reviewer audita conformidade automaticamente.

```yaml
cross_lens_invariants:
  - related_lens: lens-08-tests
    relationship: sister
    invariant: |
      Lente 32 cobre metricas ESTATICAS (cyclomatic, cognitive, module size, nesting, maintainability, duplication
      — medidas sem rodar codigo).
      Lente 8 cobre metricas DINAMICAS (coverage, mutation testing — exigem execucao).
      Wave-reviewer finding: tdd_static_duplication severidade medium quando detecta tentativa de modelar
      metrica estatica em Lente 8 OU metrica dinamica nesta lente.
    canonical_axes:
      - cyclomatic_complexity_threshold
      - cognitive_complexity_threshold
      - module_size_threshold
      - function_size_threshold
      - nesting_depth_threshold
      - maintainability_index_threshold
      - code_duplication_threshold
      - static_analysis_tool
    forbidden_axes_overlap:
      - coverage_minimum # Pertence a Lente 8
      - mutation_testing # Pertence a Lente 8
      - contract_testing # Pertence a Lente 8

  - related_lens: code_quality_principles_catalog
    relationship: consumer
    invariant: |
      Quando esta lente decide static_analysis_tool != none, o catalogo de principios em
      `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md` materializa o principio `static_quality_gates` no AGENTS.md
      de app (CLAUDE.md symlink) — com parametros resolvidos dinamicamente a partir desta lente (cyclomatic, module size, nesting,
      duplication). claude-md-generator consome esta lente para preencher principio.
```

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-8/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12).

```yaml
axes_consumed_from_dag:
  - axis_id: cyclomatic_complexity_threshold
    options_catalog: "none | warning_at_10 | hard_block_at_15 | progressive_warning_5_block_15"
  - axis_id: cognitive_complexity_threshold
    options_catalog: "none | warning_at_15 | hard_block_at_25 | progressive_warning_10_block_20"
  - axis_id: module_size_threshold
    options_catalog: "none | warning_at_300_loc | hard_block_at_500_loc | progressive_warning_200_block_500"
  - axis_id: function_size_threshold
    options_catalog: "none | warning_at_30_loc | hard_block_at_50_loc | progressive_warning_20_block_40"
  - axis_id: nesting_depth_threshold
    options_catalog: "none | warning_at_4 | hard_block_at_5 | progressive_warning_3_block_5"
  - axis_id: maintainability_index
    options_catalog: "none | warning_below_65 | hard_block_below_50 | track_only"
  - axis_id: code_duplication_threshold
    options_catalog: "none | warning_at_3pct | hard_block_at_5pct | track_only"
  - axis_id: static_analysis_tool
    options_catalog: "none | linter_only | sonarqube | codeclimate | codescene | qodana_jetbrains | custom_pmd_eslint | hybrid"

  # Eixos estendidos (frequentemente uteis)
  - axis_id: threshold_strategy
    options_catalog: "global | per_layer | per_subsystem"
  - axis_id: new_code_period_policy
    options_catalog: "none | sonar_new_code_period_30d | sonar_new_code_period_per_release | strict_baseline_freeze"
  - axis_id: hotspot_detection
    options_catalog: "none | churn_x_complexity_codescene | wily_python | custom_git_analysis"
  - axis_id: static_quality_owner
    options_catalog: "none | tech_lead | per_subsystem_owner | quality_chapter | SRE"
  - axis_id: trend_dashboard
    options_catalog: "none | sonarqube_history | grafana_custom | wily_dashboard | linkedin_developer_dashboard"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa = `dag_drift` no `wave-reviewer`.

## Cross com CODE_QUALITY_PRINCIPLES_CATALOG (v1.22.0+)

Quando esta lente decide `static_analysis_tool != none`, o principio canonico `static_quality_gates` (declarado em `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md`) e **materializado dinamicamente** no AGENTS.md de app (CLAUDE.md symlink) pelo `claude-md-generator` (passo 4.5). Parametros resolvidos via DAG:
- `{N}` ← `cyclomatic_complexity_threshold` (extracao do numero do enum)
- `{LOC}` ← `module_size_threshold`
- `{D}` ← `nesting_depth_threshold`
- `{pct}` ← `code_duplication_threshold`

Forma materializada: `**Static Quality Gates** — Cyclomatic <= 10, module <= 300 LOC, nesting <= 4, duplication <= 3pct.`

## Modelagem Detalhada

Static Code Quality: metricas estaticas (cyclomatic complexity, cognitive complexity, module/function size, nesting depth, maintainability index, code duplication) + tooling (SonarQube, CodeClimate, Qodana, CodeScene, linters) + thresholds (warning vs hard_block) + strategy (global/per_layer/per_subsystem) + new code period + hotspot detection + ownership + trend dashboard. Distincao canonica vs Lente 8 (metricas dinamicas: coverage + mutation testing).

## Referencias Cruzadas Esperadas

Alimenta: `impl-reviewer` (finding `static_quality_threshold_violation`), `lens-25-release` (gates CI configurados), `lens-27-teams` (ownership), `lens-17-observability` (trend dashboard).

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 32
  feeds:
    - endpoint: "impl-reviewer"
      note: "finding `static_quality_threshold_violation`"
      provenance: "external_endpoint"
    - endpoint: "lens-17"
      note: "trend dashboard"
      provenance: "downstream_only"
    - endpoint: "lens-25"
      note: "gates CI configurados"
      provenance: "downstream_only"
    - endpoint: "lens-27"
      note: "ownership"
      provenance: "downstream_only"
  fed_by:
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
  lens: 32
  strategic: false
  classes:
    - class: test_harness
      role: primary
      rationale: >-
        a metrica estatica, o threshold e o gate sao o artefato
```
Alimentada por: Stack Gate (ferramenta concreta), Lente 22 (architecture_style — define threshold_strategy per_layer/per_subsystem), Lente 8 (Tests — relacao irma para coverage cross-check).

## Fase 2 (pos-Stack Gate) — OBRIGATORIA desde v1.26.0+

Esta lente **requer Fase 2** apos Stack Decision Gate. Em v1.26.0+ Lens 32 entrou na lista canonica das **15 lentes** que recebem delta Phase 2 (anteriormente 14 — gap de integracao fechado em v1.26.0). Stack Gate decide ferramenta concreta. Na Fase 2:

- **`static_analysis_tool` agnostico -> concreto:** SonarQube Community Edition self-hosted | SonarCloud SaaS | Qodana Ultimate JetBrains | CodeClimate | CodeScene (hotspots churn × complexity) | Codacy | DeepSource | Better Code Hub | hybrid (linters language-specific + plataforma).
- **Plugins linguagem-especificos** por linguagem do stack decidido em Lens 22/23: Python (Pylint + Ruff + Bandit security + SonarQube Python plugin) / JS+TS (ESLint + SonarQube JS plugin + jscpd duplication) / Java (SpotBugs + PMD + Checkstyle + SonarQube Java plugin) / C# (StyleCop + Roslyn analyzers + SonarQube C# plugin) / Go (golangci-lint + gosec + SonarQube Go plugin) / Rust (Clippy + cargo-audit) / Ruby (RuboCop + Brakeman) / PHP (PHPStan + Psalm + PHP_CodeSniffer) / C++ (clang-tidy + cppcheck) / Kotlin (detekt + ktlint) / Swift (SwiftLint).
- **Integracao CI/CD concreta** per provider escolhido em Lens 25: GitHub Actions (SonarQube Scanner action, CodeClimate quality check action) / GitLab CI (SAST template, SonarQube template) / Azure DevOps (SonarCloud extension, Microsoft Security Code Analysis) / Buildkite (custom plugin) / CircleCI (orb).
- **Gates pre-merge concretos:** status check obrigatorio em branch protection rules (`required_status_checks: ["sonarcloud/quality-gate"]`), Quality Gate falha = PR bloqueado, `new_code_period_policy` configurado (30 dias / per_release / strict_baseline_freeze) — apenas SonarQube/SonarCloud suportam nativamente.
- **Trend dashboard concreto:** SonarQube history nativo / Grafana custom (export Prometheus) / Wily Python dashboard / LinkedIn Developer Dashboard / custom Datadog dashboard.
- **Hotspot detection concreto** quando declarado: CodeScene SaaS (churn × complexity) / Wily Python local / custom Git analysis (scripts shell + jq) / SonarQube hotspot view.
- **Static Quality Owner** formalizado em `metadata.yaml#static_quality_owner` ou cross-reference Lens 27 (Teams).
- **Posicao na sequencia Phase 2:** 15ª (ultima) — Lens 32 depende de stack completa decidida (linguagens via 22/23/8) + Release Engineering (provider CI/CD decidido em 25) + Observabilidade (trend dashboard via 17).

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` com `chosen_option` espelhando a escolha do `_dag.md`.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
4. **Cross com Lente 8 (v1.23.0+):** quando Lente 32 decide `code_duplication_threshold` strict, validar se Lente 8 tem `test_fixtures` extensos — sem exclude paths configurados gera warning `duplication_threshold_without_fixture_exclusion`.
5. **Cross com Lente 22:** `threshold_strategy: per_layer | per_subsystem` exige Lente 22 declarar architecture_style com boundaries identificaveis. `monolith_homogeneous` + per_layer = `incompatible_threshold_strategy`.
6. **Cross com CODE_QUALITY_PRINCIPLES_CATALOG (v1.22.0+):** quando `static_analysis_tool != none`, principio `static_quality_gates` materializa no AGENTS.md de app (CLAUDE.md symlink) via passo 4.5 do `claude-md-generator` com parametros resolvidos via DAG desta lente.
