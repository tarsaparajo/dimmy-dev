---
type: lens_portal_taxonomy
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

# Portal Taxonomico — Lente 32: Modelagem de Static Code Quality

**Tipo:** Documento canonico de lente.
**Consumidor primario:** agente `lens-32-static-code-quality`.
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `impl-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-32-static-code-quality/axis-cross.md`.

---

## Filosofia

Esta lente modela **metricas estaticas de qualidade de codigo** — medidas obtidas sem rodar o codigo, por analise sintatica/semantica do source. Cobre cyclomatic complexity, cognitive complexity, module/function size, nesting depth, maintainability index, code duplication, e tooling associado (SonarQube, CodeClimate, Qodana, CodeScene, linters especializados).

**Distincao canonica vs Lente 8 (Tests):**
- **Lente 8** = metricas dinamicas (exigem execucao): coverage (linha/branch), mutation testing.
- **Lente 32** = metricas estaticas (medidas no source code): complexity, size, nesting, duplication.

Sem essa separacao, projetos misturam duas disciplinas — **coverage theater** (cobertura alta + complexidade alta = falsa seguranca) e **complexity inflation** (refactor reduz complexity local mas explode em outro lugar) sao anti-padroes canonicos cross-lentes.

**Vocabulario canonico:**

- **Cyclomatic Complexity** (McCabe 1976): numero de caminhos linearmente independentes atraves de uma funcao. Threshold tipico: <= 10 por funcao.
- **Cognitive Complexity** (SonarSource 2018): refinamento mais alinhado a percepcao humana — incrementa para cada break no fluxo linear, mas nao pune ternarios curtos ou switch limpo. Threshold tipico: <= 15.
- **Module Size**: LOC por arquivo/modulo. Threshold tipico: <= 300 LOC.
- **Function/Method Size**: LOC por funcao/metodo. Threshold tipico: <= 30 LOC.
- **Nesting Depth**: profundidade maxima de aninhamento de blocos. Threshold tipico: <= 4.
- **Maintainability Index** (Microsoft, 1994): agregado de Halstead Volume + Cyclomatic Complexity + LOC normalizado para escala 0-100. Threshold tipico: >= 65 (warning) / >= 50 (hard block).
- **Code Duplication**: percentual de codigo duplicado medido por hash de blocos (SonarQube, jscpd, PMD CPD). Threshold tipico: <= 3pct.
- **Halstead Complexity Measures** (1977): metricas baseadas em operadores e operandos (Volume, Difficulty, Effort). Componente do Maintainability Index.
- **Static Analysis Tool**: ferramenta de scan automatizado (SonarQube, CodeClimate, Qodana, CodeScene, Codacy, DeepSource, Better Code Hub).
- **Static Quality Gate**: enforcement em CI/CD bloqueando merge quando metrica ultrapassa threshold.
- **Warning Threshold vs Hard Block Threshold**: warning permite merge com aviso; hard block exige correcao antes do merge.
- **Threshold Strategy** (`global` | `per_layer` | `per_subsystem`): granularidade da aplicacao do threshold.

## Metodos e frameworks aplicaveis

### Static analysis platforms

- **SonarQube Community Edition** — open source, self-hosted, cobertura ampla de linguagens, gates configuraveis.
- **SonarCloud** — SaaS do SonarQube, integracao nativa com GitHub/GitLab/Azure DevOps.
- **CodeClimate** — SaaS, foco em maintainability index, integracao GitHub PR.
- **CodeScene** — analise comportamental + hotspots (codigo mais alterado vs mais complexo).
- **Qodana** (JetBrains) — inspections do IntelliJ/PyCharm/WebStorm como gates CI.
- **Codacy** — SaaS, integracao multi-linguagem.
- **DeepSource** — SaaS focado em Python/JS/Go.
- **Better Code Hub** — open source, baseado em "Building Maintainable Software" da SIG.

### Linters especializados (per linguagem)

- **Python:** radon (cyclomatic + maintainability), pylint, ruff, flake8 (mccabe plugin), wily (trend).
- **JavaScript/TypeScript:** eslint-complexity, complexity-report, plato, jshint, typescript-eslint-complexity.
- **Java:** PMD, Checkstyle, SpotBugs, SonarJava.
- **C#:** Roslyn analyzers, NDepend, ReSharper InspectCode.
- **Go:** gocyclo, golangci-lint, gocognit, goreportcard.
- **Rust:** clippy (cognitive_complexity lint), cargo-geiger.
- **Ruby:** RuboCop (cyclomatic + abc complexity), reek, flog.
- **PHP:** PHPCS, PHPStan, Psalm, PHPMetrics.
- **C++:** clang-tidy, cppcheck, OCLint.
- **Kotlin:** detekt, ktlint.
- **Swift:** SwiftLint, periphery.

### Hotspot detection

- **CodeScene** — combina churn (frequencia de alteracao) com complexity para identificar hotspots reais.
- **wily** (Python) — tracking de evolucao temporal de complexity.
- **git-of-theseus** + **code-maat** — analise de churn correlated com complexity.

## Heuristicas canonicas

1. **Threshold deve ter owner.** Metrica sem dono nao e revisada — vira ruido em PR. Declarar SLO + ownership.
2. **Cognitive Complexity > Cyclomatic Complexity em codigo moderno.** Cyclomatic conta ramificacoes; Cognitive pesa quao dificil e LER. Pipelines maduros adotam Cognitive como gate primario.
3. **Threshold por categoria de codigo, nao global flat.** Frontend tem complexity media diferente de backend business logic. `threshold_strategy: per_layer` permite "Frontend max 10, Backend logic max 6".
4. **Hotspot detection vence threshold flat.** Codigo que NUNCA muda com complexity 15 e menos prioritario que codigo que muda 10x/mes com complexity 8. CodeScene-style analytics > thresholds estaticos.
5. **Progressive tightening em legados.** Codigo legado raramente passa thresholds enterprise. Estrategia canonica: baseline atual + tightening 5% por trimestre.
6. **Duplication !== copy-paste de boilerplate.** Codigo de teste, fixtures, mocks frequentemente "duplicam" legitimamente. Configurar exceptions (exclude paths) e essencial.
7. **Maintainability Index e proxy fraco mas util.** Numero unico esconde complexity local; util para tendencia agregada, ruim para gates pontuais.
8. **Static analysis fatigue mata adocao.** 10.000 warnings na primeira run sem priorizacao = ignorado. Adocao canonica: triagem inicial + foco em "novo codigo deve passar" (Sonar new code period).
9. **Stack Gate define ferramenta concreta.** Modelagem Fase 1 e agnostica; Fase 2 pos-Stack Gate decide SonarQube vs Qodana vs CodeClimate baseado em stack/budget/equipe.
10. **Complexity != quality.** Codigo simples pode ser mal estruturado; codigo complexo pode ser necessario (ex: algoritmo de domain). Metrica e sinal, nao verdade.

## Anti-padroes canonicos

### Threshold sem owner
Metrica existe em CI mas ninguem revisa warnings. Sintoma: warnings se acumulam, time aprende a ignorar. Mitigacao: SLO + ownership formal + revisao quinzenal.

### Coverage theater (cross Lente 8)
Coverage alta + complexity alta = falsa seguranca. Sintoma: 90pct coverage mas bugs em producao. Mitigacao: cross-check coverage com mutation score (Lente 8) E complexity (Lente 32).

### Complexity inflation
Refactor reduz complexity local mas explode em outro lugar (extrai funcao com complexity 5, mas funcao chamadora ainda tem 15). Sintoma: gates passam funcao por funcao mas codebase geral piora. Mitigacao: hotspot detection + tracking de tendencia agregada.

### Static analysis fadiga
Milhares de warnings, time ignora. Sintoma: relatorio CI ignorado, gates desativados. Mitigacao: "novo codigo deve passar" + triagem inicial focada em criticos + supressao explicita justificada de pre-existentes.

### Premature strictness
Startup early-stage com thresholds enterprise paralisa entregas. Sintoma: PRs travadas por warnings cosmiticos, velocidade despenca. Mitigacao: progressive tightening + arquetipo Permissive baseline ate ter dor real.

### Threshold global em codebase heterogeneo
Frontend (UI + business logic) tem complexity media muito diferente de backend (algoritmos puros). Threshold flat pune ambos. Mitigacao: `threshold_strategy: per_layer` ou `per_subsystem`.

### Exclude tudo
Equipe configura exclude para silenciar warnings em vez de corrigir. Sintoma: exclude lists crescem, ferramenta vira teatro. Mitigacao: exclude exige justificativa por arquivo + revisao periodica.

### Maintainability Index como gate unico
MI agrega 3 metricas e esconde complexity local. Sintoma: arquivo passa MI mas tem funcao com cyclomatic 30. Mitigacao: gates compostos (MI agregado + cyclomatic por funcao + size + nesting).

### Static gates sem nightly trend
Gate de PR mostra snapshot, esconde tendencia. Sintoma: codebase degrada lentamente mas gates passam (cada PR esta dentro do threshold local). Mitigacao: dashboard de tendencia agregada + alerta quando media movel piora 5pct em 30 dias.

## Conexao com lentes irmas

- **Lente 8 (Tests):** mocks_strategy_for_stochastic (v1.21.0+) + coverage_minimum + mutation_testing — metricas DINAMICAS complementares.
- **Lente 18 (Evolution):** ADRs sobre thresholds + decisoes de tightening progressive.
- **Lente 22 (Systems):** architecture_style + subsystem boundaries — definem threshold_strategy per_layer/per_subsystem.
- **Lente 25 (Release):** gates CI canonicos onde Lente 32 thresholds sao enforcado.
- **Lente 27 (Teams):** ownership de thresholds + revisao de warnings.
- **Lente 17 (Observability):** tendencia agregada de metricas estaticas como sinal de drift.

## Limites

- **Nao cobre metricas dinamicas** (coverage, mutation testing — Lente 8).
- **Nao cobre security static analysis** (SAST — Lente 8 eixo `sast_dast`). SAST e disciplina propria; complexity/size/duplication sao indicadores de manutenibilidade, nao de seguranca.
- **Nao cobre style/formatting** (linters de style — Lente 25 release config).
- **Nao cobre dependency analysis** (deps vulneraveis — Lente 8 + Lente 16 risks).
- **Static analysis e proxy**, nao verdade. Metrica boa nao garante qualidade; metrica ruim nao garante bug. Usar como sinal, nao como sentenca.

## Bibliografia canonica

- McCabe, T.J. (1976). "A Complexity Measure." IEEE Transactions on Software Engineering.
- Halstead, M.H. (1977). "Elements of Software Science."
- Welker, K.D. (1995). "Software Maintainability Index." NIST.
- SonarSource (2018). "Cognitive Complexity: A new way of measuring understandability." (White paper).
- Visser, J. et al. "Building Maintainable Software" (SIG / O'Reilly, 2015).
- Tornhill, A. "Software Design X-Rays" (Pragmatic, 2018) — hotspot detection com CodeScene.

## Ferramentas (catalogo canonico)

### Tier 1 — Platforms multi-linguagem

| Ferramenta | Tipo | Strengths | Trade-offs |
|------------|------|-----------|------------|
| **SonarQube Community** | Self-hosted, OS | Cobertura ampla (29+ linguagens), gates customizaveis, free | Self-host overhead, UI dated |
| **SonarCloud** | SaaS | Integracao GitHub/GitLab/Azure DevOps nativa, "new code period" | Custo por linha analisada, lock-in |
| **CodeClimate** | SaaS | Maintainability index foco, PR comments | Menos profundo que SonarQube |
| **CodeScene** | SaaS / self-host | Hotspot detection comportamental (churn x complexity) | Custo enterprise |
| **Qodana** | JetBrains | Inspections IntelliJ-grade em CI | Lock-in JetBrains stack |
| **Codacy** | SaaS | Multi-linguagem, PR comments | Engine generico, menos profundo |
| **DeepSource** | SaaS | Python/JS/Go foco, autofix | Linguagens limitadas |

### Tier 2 — Linters per linguagem (lista parcial — ver portal taxonomy ## Linters especializados)

Sao referenciados quando `static_analysis_tool: linter_only` ou `hybrid`.

---

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-06-02 | Versao inicial v1.23.0+ — lente nova formalizando metricas estaticas como disciplina canonica do plugin, separada da Lente 8 (Tests) que cobre metricas dinamicas. |
