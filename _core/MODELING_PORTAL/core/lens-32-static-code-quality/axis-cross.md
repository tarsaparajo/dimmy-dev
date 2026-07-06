---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 32
lens_slug: "static-code-quality"
lens_name: "Modelagem de Static Code Quality"
wave: 8
portal_version: "1.0.0"
last_updated_at: "2026-06-02"
plugin_introduced_at: "1.23.0"
plugin_compatible_since: "1.23.0"
---

# Portal Axis-Cross — Lente 32: Modelagem de Static Code Quality

**Companheiro:** `_core/MODELING_PORTAL/core/lens-32-static-code-quality/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 32). 8 eixos novos formalizando metricas estaticas como disciplina canonica do plugin. Arquetipos representam combinacoes coerentes por estagio do projeto.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais | Nota |
|------|-------------------|------|
| **Cyclomatic Complexity Threshold** | none / warning_at_10 / hard_block_at_15 / progressive_warning_5_block_15 | limite de complexidade ciclomatica (McCabe 1976) por funcao/metodo. |
| **Cognitive Complexity Threshold** | none / warning_at_15 / hard_block_at_25 / progressive_warning_10_block_20 | refinamento SonarSource mais alinhado a percepcao humana (incrementa por break no fluxo linear; nao pune ternarios curtos). |
| **Module Size Threshold** | none / warning_at_300_loc / hard_block_at_500_loc / progressive_warning_200_block_500 | tamanho maximo de arquivo/modulo em LOC. |
| **Function Size Threshold** | none / warning_at_30_loc / hard_block_at_50_loc / progressive_warning_20_block_40 | tamanho maximo de funcao/metodo em LOC. |
| **Nesting Depth Threshold** | none / warning_at_4 / hard_block_at_5 / progressive_warning_3_block_5 | profundidade maxima de aninhamento de blocos. |
| **Maintainability Index** | none / warning_below_65 / hard_block_below_50 / track_only | Maintainability Index (Microsoft 1994) — agregado de Halstead + cyclomatic + LOC normalizado 0-100. |
| **Code Duplication Threshold** | none / warning_at_3pct / hard_block_at_5pct / track_only | percentual maximo de codigo duplicado (medido por SonarQube/jscpd/PMD CPD). |
| **Static Analysis Tool** | none / linter_only / sonarqube / codeclimate / codescene / qodana_jetbrains / custom_pmd_eslint / hybrid | plataforma de analise estatica para enforcement. |

## Eixos estendidos (v1.23.0+ — extras frequentemente uteis)

| Eixo | Opcoes | Nota |
|------|--------|------|
| **Threshold Strategy** | global / per_layer / per_subsystem | granularidade. Per-layer permite "Frontend max 10, Backend logic max 6". Per_subsystem exige Lente 22 declarar boundaries. |
| **New Code Period Policy** | none / sonar_new_code_period_30d / sonar_new_code_period_per_release / strict_baseline_freeze | "novo codigo deve passar" para legados. Apenas SonarQube/SonarCloud suportam nativamente. |
| **Hotspot Detection** | none / churn_x_complexity_codescene / wily_python / custom_git_analysis | combina frequencia de alteracao com complexity para identificar hotspots reais (codigo que muda muito + complexo). |
| **Static Quality Owner** | none / tech_lead / per_subsystem_owner / quality_chapter / SRE | ownership formal das metricas. Sem owner = warnings se acumulam, gates ignorados (anti-padrao "Threshold sem owner"). |
| **Trend Dashboard** | none / sonarqube_history / grafana_custom / wily_dashboard / linkedin_developer_dashboard | visibilidade de tendencia agregada. Hotspot detection sem trend dashboard = analise sem visibilidade. |

## Arquetipos canonicos

### Arquetipo A — Permissive baseline (early-stage MVP)

**Caracteristicas:**
- `cyclomatic_complexity_threshold: warning_at_10`
- `cognitive_complexity_threshold: none`
- `module_size_threshold: none`
- `nesting_depth_threshold: warning_at_4`
- `maintainability_index: track_only`
- `code_duplication_threshold: warning_at_3pct`
- `static_analysis_tool: linter_only` (eslint-complexity, radon, gocyclo)
- `threshold_strategy: global`
- `new_code_period_policy: none`

**Quando aplicar:** MVPs com <12 meses, validacao de hipotese de produto, time pequeno (<5 devs), prioridade absoluta e shipping.

**Trade-offs:** evita anti-padrao "Premature strictness"; aceita debt tecnico controlado; tightening progressive depois.

### Arquetipo B — Strict enterprise (B2B mature)

**Caracteristicas:**
- `cyclomatic_complexity_threshold: hard_block_at_15`
- `cognitive_complexity_threshold: hard_block_at_25`
- `module_size_threshold: hard_block_at_500_loc`
- `function_size_threshold: hard_block_at_50_loc`
- `nesting_depth_threshold: hard_block_at_5`
- `maintainability_index: hard_block_below_50`
- `code_duplication_threshold: hard_block_at_5pct`
- `static_analysis_tool: sonarqube` (ou Qodana JetBrains stack)
- `threshold_strategy: per_layer`
- `new_code_period_policy: sonar_new_code_period_per_release`
- `static_quality_owner: quality_chapter`

**Quando aplicar:** B2B SaaS mature, compliance pesado, time grande (10+ devs), codebase >100k LOC, audit trail obrigatorio.

**Trade-offs:** alto overhead inicial; protege manutenibilidade longo prazo; exige cultura + ownership formal.

### Arquetipo C — Greenfield disciplined (startup com QA culture)

**Caracteristicas:**
- `cyclomatic_complexity_threshold: warning_at_10` + `progressive_warning_5_block_15`
- `cognitive_complexity_threshold: warning_at_15`
- `module_size_threshold: warning_at_300_loc`
- `function_size_threshold: warning_at_30_loc`
- `nesting_depth_threshold: warning_at_4`
- `maintainability_index: warning_below_65`
- `code_duplication_threshold: warning_at_3pct`
- `static_analysis_tool: sonarcloud` (SaaS, integracao GitHub)
- `threshold_strategy: global`
- `new_code_period_policy: sonar_new_code_period_30d`
- `static_quality_owner: tech_lead`

**Quando aplicar:** greenfield + time pequeno (3-7 devs) com cultura forte de qualidade, AI/agentic products onde clarity importa.

**Trade-offs:** equilibrio bom velocidade + qualidade; aplicavel quando time absorve disciplina sem fricao.

### Arquetipo D — Legacy with progressive tightening

**Caracteristicas:**
- `cyclomatic_complexity_threshold: progressive_warning_5_block_15`
- `cognitive_complexity_threshold: none` (acumular baseline primeiro)
- `module_size_threshold: progressive_warning_200_block_500`
- `nesting_depth_threshold: progressive_warning_3_block_5`
- `maintainability_index: track_only`
- `code_duplication_threshold: track_only`
- `static_analysis_tool: sonarqube` + `hotspot_detection: churn_x_complexity_codescene`
- `threshold_strategy: per_subsystem` (subsistemas diferentes em estagios diferentes de tightening)
- `new_code_period_policy: strict_baseline_freeze` (legado congelado, apenas novo codigo enforcado)
- `static_quality_owner: per_subsystem_owner`

**Quando aplicar:** codebase legado herdado, refactor incremental, "boy scout rule" + "new code must pass".

**Trade-offs:** realista; permite shipping em legado sem refactor big-bang; exige disciplina de baseline congelado.

## Combinacoes anti-padrao

### Permissive sem ferramenta nenhuma
`cyclomatic_complexity_threshold: warning_at_10` + `static_analysis_tool: none` = warning nao tem onde ser emitido. Configurar pelo menos `linter_only`.

### Strict sem owner
Arquetipo B com `static_quality_owner: none` = warnings se acumulam, gates ignorados. Owner obrigatorio em Strict.

### Per-layer sem subsystem boundaries definidos
`threshold_strategy: per_layer` exige Lente 22 declarar architecture_style modular. `monolith_homogeneous` + per_layer = bug declarativo.

### Hotspot detection sem trend dashboard
`hotspot_detection: churn_x_complexity_codescene` sem `trend_dashboard` = analise comportamental sem visibilidade. Casar os dois.

### Maintainability Index como gate unico (sem cyclomatic complementar)
`maintainability_index: hard_block_below_50` + `cyclomatic_complexity_threshold: none` = MI agregado esconde complexity local critica.

### New Code Period sem baseline freeze
`new_code_period_policy: sonar_new_code_period_30d` em legado com baseline alto + sem freeze = baseline degrada lentamente, gate fica laxo.

## Combinacoes intra-onda (Lente 32 x Lente 8)

| Lente 8 (Tests) | Lente 32 (Static Quality) | Status |
|-----------------|---------------------------|--------|
| coverage >= 80pct + mutation_testing | strict enterprise (arquetipo B) | **Coerente** — disciplina dupla |
| coverage >= 80pct sem mutation | strict enterprise | **Acceptable** — coverage theater risk |
| coverage sem threshold | warning_at_10 (permissive) | **Acceptable** — sem coupling forte |
| sem coverage + sem static analysis | tudo `none` | **Antipattern** — projeto sem disciplina de qualidade |

## Premature detection

Lente 32 e candidata a `lente prematura` quando:
- Briefing nao menciona complexity/quality/maintainability/scaling.
- Stack ainda nao decidida (Stack Gate pendente) — Lente 32 ganha Fase 2 com ferramenta concreta.
- Projeto e prototipo descartavel.

Action: `model_minimum` (apenas eixos basicos) | `deferred` (modelar apos Stack Gate) | `forced_with_override` (operador justifica).

## Regras invalidas

### R1 — Strict enterprise em MVP
**Padrao:** `cyclomatic_complexity_threshold == "hard_block_at_15"` AND `time_size < 5_devs` AND `codebase_age < 12_months`
**Acao:** AVISAR. Premature strictness — paralisa entregas.

### R2 — Per-layer sem architecture modular
**Padrao:** `threshold_strategy == "per_layer"` AND `lens-22.architecture_style == "monolith_homogeneous"`
**Acao:** PAUSAR. Layer boundaries indefinidos.

### R3 — Tool sem owner
**Padrao:** `static_analysis_tool != "none"` AND `static_quality_owner == "none"`
**Acao:** AVISAR. Warnings se acumulam sem dono.

### R4 — Tudo none (sem disciplina)
**Padrao:** TODOS thresholds `none` AND `static_analysis_tool == "none"`
**Acao:** AVISAR. Projeto sem disciplina de qualidade estatica.

### R5 — MI como gate unico
**Padrao:** `maintainability_index in [warning_below_65, hard_block_below_50]` AND `cyclomatic_complexity_threshold == "none"` AND `cognitive_complexity_threshold == "none"`
**Acao:** PAUSAR. MI agregado esconde complexity local critica.

### R6 — Hotspot sem dashboard
**Padrao:** `hotspot_detection != "none"` AND `trend_dashboard == "none"`
**Acao:** AVISAR. Hotspot sem visibilidade.

### R7 — Duplication threshold sem exception config
**Padrao:** `code_duplication_threshold in [hard_block_at_5pct]` AND projeto tem `test_fixtures` extensos (Lente 8)
**Acao:** AVISAR. Test fixtures duplicam legitimamente; configurar exclude paths.

### R8 — New Code Period sem ferramenta que suporta
**Padrao:** `new_code_period_policy != "none"` AND `static_analysis_tool not_in [sonarqube, sonarcloud]`
**Acao:** PAUSAR. Apenas SonarQube/SonarCloud implementam new_code_period nativamente.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-32-static-code-quality/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 32)
- **Catalogo de principios irmao:** `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md` (principio `static_quality_gates`)
- **Lente irma:** Lente 8 (Tests — metricas dinamicas)
- **Agente da lente:** `agents/modeling/wave-8/lens-32-static-code-quality.md`
- **Consumidor primario:** `impl-reviewer` (finding `static_quality_threshold_violation`)

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-06-02 | Versao inicial v1.23.0+ — 8 eixos canonicos + 5 eixos estendidos + 4 arquetipos (Permissive baseline, Strict enterprise, Greenfield disciplined, Legacy with progressive tightening) + 6 anti-padroes cruzados + 8 regras invalidas R1-R8. |
