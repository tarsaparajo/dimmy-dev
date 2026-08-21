# CODE_QUALITY_PRINCIPLES_CATALOG — Catalogo Canonico de Principios de Qualidade de Codigo

**Tipo:** Catalogo canonico do plugin (v1.22.0+).
**Consumidor primario:** `claude-md-generator` (passo 4.5 — resolver principios condicionais via DAG).
**Consumidor secundario:** `plugin-coherence-check` (categoria nova `code_quality_principle_drift`).
**Schema validador:** `schemas/plugin/code-quality-principles-catalog-schema.md`.
**Estensivel por projeto:** sim, via `metadata.yaml#code_quality_principles.custom[]`.

---

## Filosofia

Templates de AGENTS.md de app (CLAUDE.md e symlink irmao) declaram **principios de qualidade de codigo** que orientam o `impl-executor` e o `impl-reviewer`. Listar principios estaticamente e anti-padrao: principios que sao **anti-padrao para o stack/arquitetura escolhida** no DAG poluem o contexto + treinam o agente a aplicar regra errada. Listar principios so como nomes curtos com diretiva de 1 linha entrega densidade maxima com token waste minimo.

Este catalogo declara cada principio canonico com:
1. **Aplicabilidade** (`universal | conditional | specialized`).
2. **Diretiva 1-linha** (densa, sem expansao).
3. **Triggers de inclusao** (eixos do DAG que o tornam relevante — somente principios `conditional` e `specialized`).
4. **Triggers de exclusao** (eixos do DAG que o tornam anti-padrao — supressao automatica).
5. **Cross-references** com lentes/portais relacionados.

`claude-md-generator` resolve principios contra DAG corrente e materializa apenas os aplicaveis — principios `universal` sao incluidos por default; principios `conditional` apenas quando `triggers_inclusao` casam; nenhum principio com `triggers_exclusao` ativo e incluido.

---

## Catalogo canonico (5 principios + extensoes opt-in)

### 1. DRY — Don't Repeat Yourself

```yaml
id: dry
nome_canonico: "DRY (Don't Repeat Yourself)"
aplicabilidade: universal
diretiva_1_linha: "Eliminar duplicacao de logica, nao de codigo superficial."
triggers_exclusao:
  - eixo: lens-07.componentization_extreme
    valor: antipattern_detected
    rationale: "DRY mal-aplicado em componentizacao extrema vira premature abstraction garantida."
cross_references:
  - lens-10-structural (abstracao estrategica)
  - lens-14-coupling (acoplamento controlado)
versao_introducao: pre-1.22.0
```

### 2. KISS — Keep It Simple, Stupid

```yaml
id: kiss
nome_canonico: "KISS (Keep It Simple, Stupid)"
aplicabilidade: universal
diretiva_1_linha: "Preferir solucoes simples a elegantes."
triggers_exclusao: []   # universal sem excecao conhecida
cross_references:
  - lens-10-structural (simplicidade vs abstracao)
versao_introducao: pre-1.22.0
```

### 3. YAGNI — You Aren't Gonna Need It

```yaml
id: yagni
nome_canonico: "YAGNI (You Aren't Gonna Need It)"
aplicabilidade: universal
diretiva_1_linha: "Nao implementar o que nao foi pedido."
triggers_exclusao:
  - eixo: lens-10.abstraction_strategy
    valor_in: [strategic_abstraction_declared, multi_provider_planned, port_adapter_mandatory]
    rationale: "YAGNI conflita com abstracao estrategica modelada — Lente 10 legitima abstracao antes do segundo uso quando trocar fornecedor e requisito declarado."
    acao: "Materializar com adendo:** YAGNI cede para abstracoes estrategicas declaradas na Lente 10 (Provider/Adapter/Port + ACL)."
cross_references:
  - lens-10-structural (abstracao estrategica)
  - lens-12-integrations (multi-provider)
versao_introducao: pre-1.22.0
```

### 4. SOLID

```yaml
id: solid
nome_canonico: "SOLID"
aplicabilidade: conditional
diretiva_1_linha: "SRP + OCP + LSP + ISP + DIP — base do design OO modular."
triggers_inclusao:
  - eixo: lens-10.pattern_adoption
    valor_in: [hexagonal_ports_adapters, clean_architecture, ddd_tactical, onion_architecture]
  - eixo: lens-22.architecture_style
    valor_in: [modular_monolith, microservices, service_oriented]
  - eixo: lens-01.tactical_patterns
    valor_in: [aggregates_domain_events, ddd_full]
triggers_exclusao:
  - eixo: lens-22.architecture_style
    valor: functional_pure_pipeline
    rationale: "SOLID e OO-centric; FP puro tem principios proprios (composability, immutability, referential transparency)."
  - eixo: lens-07.framework_style
    valor: function_components_only_no_oo
    rationale: "Frontend React/Vue com function components puros nao se beneficia de SOLID classico."
cross_references:
  - lens-22-systems (architecture_style)
  - lens-10-structural (pattern_adoption)
  - lens-01-domain (tactical_patterns)
versao_introducao: pre-1.22.0
```

### 5. Object Calisthenics

```yaml
id: object_calisthenics
nome_canonico: "Object Calisthenics"
aplicabilidade: specialized
diretiva_1_linha: "9 restricoes para OO disciplinado (1 dot/line, no else, etc.)."
triggers_inclusao:
  - eixo: lens-22.architecture_style
    valor_in: [modular_monolith, ddd_tactical]
    AND:
      - eixo: lens-10.fluent_api_usage
        valor: minimal_or_none
  - eixo: lens-01.tactical_patterns
    valor: ddd_strict_aggregates
triggers_exclusao:
  - eixo: lens-12.sdk_pattern
    valor_in: [fluent_builder_chain, fluent_query_builder]
    rationale: "Object Calisthenics 'one dot per line' quebra com fluent APIs (LINQ, jQuery, query builders, Stream API)."
  - eixo: lens-22.architecture_style
    valor: functional_pure_pipeline
    rationale: "FP puro nao usa OO restritivo."
  - eixo: lens-07.framework_style
    valor: function_components_only_no_oo
    rationale: "Frontend funcional nao tem objetos para disciplinar."
cross_references:
  - lens-22-systems (architecture_style)
  - lens-12-integrations (sdk_pattern)
  - lens-10-structural (fluent_api_usage)
versao_introducao: pre-1.22.0
```

---

## Principios derivados de v1.21.0 (Harness Engineering Suite)

### 6. Eval-Driven Development (EDD)

```yaml
id: edd
nome_canonico: "EDD (Eval-Driven Development)"
aplicabilidade: conditional
diretiva_1_linha: "Evaluators antes do agente — golden datasets + Multi-Judge + thresholds CI."
triggers_inclusao:
  - eixo: lens-21.llm_posture
    valor_in: [agent, master_agent_orchestrator, agentic_workflow]
  - eixo: lens-21.evaluation_dimensions
    valor_in: [output_only, trajectory_plus_output, all_four_dimensions]
triggers_exclusao:
  - eixo: lens-21.llm_posture
    valor: none
    rationale: "Sem componente estocastico, EDD nao se aplica."
cross_references:
  - lens-21-harness (disciplina EDD canonica)
  - lens-08-tests (mocks_strategy_for_stochastic)
  - skill agent-evaluation-protocol
versao_introducao: v1.22.0+
```

### 7. Test-Driven Development (TDD)

```yaml
id: tdd
nome_canonico: "TDD (Test-Driven Development)"
aplicabilidade: conditional
diretiva_1_linha: "Testes antes do codigo — red, green, refactor."
triggers_inclusao:
  - eixo: lens-08.test_pyramid
    valor_in: [classic, diamond, inverted_contract, trophy]
  - eixo: lens-08.tdd_discipline
    valor_in: [opt_in, sistemic_red_green_refactor, plus_outside_in_atdd_bdd_unit]
triggers_exclusao:
  - eixo: lens-08.test_pyramid
    valor: none
    rationale: "Sem disciplina de testes declarada, TDD nao e enforcing."
cross_references:
  - lens-08-tests (test_pyramid + tdd_discipline)
versao_introducao: v1.22.0+
```

---

## Principios derivados de v1.23.0 (Lente 32 — Static Code Quality)

### 8. Static Quality Gates

```yaml
id: static_quality_gates
nome_canonico: "Static Quality Gates"
aplicabilidade: conditional
diretiva_1_linha: "Cyclomatic <= {N}, module <= {LOC}, nesting <= {D}, duplication <= {pct}."
triggers_inclusao:
  - eixo: lens-32.static_analysis_tool
    valor_in: [linter_only, sonarqube, codeclimate, codescene, qodana_jetbrains, custom_pmd_eslint, hybrid]
triggers_exclusao:
  - eixo: lens-32.static_analysis_tool
    valor: none
materializacao_dinamica: true
parametros_resolvidos_via_dag:
  - lens-32.cyclomatic_complexity_threshold
  - lens-32.module_size_threshold
  - lens-32.nesting_depth_threshold
  - lens-32.code_duplication_threshold
cross_references:
  - lens-32-static-code-quality
versao_introducao: v1.23.0+
```

---

## Regras canonicas de resolucao

### Regra 1 — Default `universal`

Principios `universal` sao incluidos no AGENTS.md de cada subpasta (substrato real; CLAUDE.md e symlink) **por default**, exceto quando `triggers_exclusao` ativo.

### Regra 2 — Inclusao `conditional`/`specialized`

Principios `conditional` ou `specialized` so sao incluidos quando **pelo menos um trigger de inclusao casa** com o DAG corrente do projeto. Triggers compostos (AND) exigem todos os eixos casando simultaneamente.

### Regra 3 — Exclusao por anti-padrao

Quando qualquer `trigger_exclusao` ativo, o principio e **suprimido** mesmo se outros triggers de inclusao casaram. Exclusao tem prioridade absoluta — anti-padrao em qualquer eixo invalida o principio inteiro.

### Regra 4 — Materializacao com rationale

Quando principio universal e suprimido por exclusao, materializar linha tachada com rationale:
```
- ~~SOLID~~ — **SUPRIMIDO** (anti-padrao detectado via DAG: lens-22.architecture_style = functional_pure_pipeline). SOLID e OO-centric; FP puro tem principios proprios.
```

Quando principio inclusivo conflita parcialmente com decisao do DAG (caso YAGNI vs abstracao estrategica), materializar com **adendo** declarando a fronteira:
```
- **YAGNI (You Aren't Gonna Need It)** — Nao implementar o que nao foi pedido. **Adendo:** YAGNI cede para abstracoes estrategicas declaradas na Lente 10 (Provider/Adapter/Port + ACL).
```

### Regra 5 — Densidade inviolavel

Principios sao materializados **apenas** como termo canonico curto + diretiva 1-linha. Expansao didatica e PROIBIDA — gera token waste e dilui a forca da diretiva. Quem precisa do detalhe consulta a fonte canonica do principio.

### Regra 6 — Materializacao dinamica de parametros

Principios com `materializacao_dinamica: true` (ex: `static_quality_gates`) resolvem placeholders `{N}`, `{LOC}`, `{D}`, `{pct}` lendo eixos do DAG declarados em `parametros_resolvidos_via_dag`. Quando eixo nao decidido, materializar com placeholder `<TBD>` + warning.

### Regra 7 — Extensoes por projeto

Operador estende catalogo em `metadata.yaml#code_quality_principles.custom[]`:

```yaml
code_quality_principles:
  custom:
    - id: etl_idempotency_first
      nome_canonico: "ETL Idempotency First"
      aplicabilidade: conditional
      diretiva_1_linha: "Toda transformacao ETL e idempotente; replay seguro garantido."
      triggers_inclusao:
        - eixo: lens-11.event_pattern
          valor_in: [event_sourcing, cdc_streaming]
```

Principios `custom` sao validados pelo `code-quality-principles-catalog-schema` e tratados identicamente aos canonicos pelo `claude-md-generator`.

### Regra 8 — Versionamento

Toda mudanca neste catalogo (adicao, alteracao de triggers, deprecation de principio) exige bump SemVer do plugin. Catalogo declara `versao_introducao` por principio para rastreabilidade.

---

## Fluxo canonico de consumo pelo `claude-md-generator`

### Passo 4.5 (v1.22.0+) — Resolver principios condicionais via DAG

1. **Carregar catalogo:** ler `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md` (principios canonicos) + `metadata.yaml#code_quality_principles.custom[]` (extensoes).
2. **Resolver os eixos decididos do projeto:** ler o `_dag.md` de cada onda relevante (a fonte). **v1.154.0 — a rota alternativa era FICTICIA:** este passo prometia `index.yaml#decision_axes` "(popular via brain-map)", uma chave que o emissor nunca produziu — quem a seguisse lia vazio e concluia "sem eixos". O DAG por onda e a unica fonte materializada; a projecao carrega decisao transversal (outra pergunta) em `transversal_decision_index`.
3. **Para cada principio:**
   - Avaliar `triggers_exclusao`. Se ativo: **suprimir** (materializar tachado com rationale ou omitir conforme regra 4).
   - Avaliar `triggers_inclusao`. Se nenhum casar e principio nao for `universal`: **omitir**.
   - Se principio passa: **resolver parametros dinamicos** (regra 6) se aplicaveis.
4. **Materializar Secao 5** apenas com principios resultantes.
5. **Materializar Secao 2** (Simplicity First) com linha condicional sobre abstracao conforme `lens-10.abstraction_strategy`.
6. **Registrar racional interno** (evidence) em comentario YAML no frontmatter do AGENTS.md gerado (o gerador escreve AGENTS.md; CLAUDE.md e symlink, INV-2).

### Fallback heuristico

Quando `decision_axes` ainda nao decididos (DAG pendente em alguma onda):
- Materializar **apenas principios `universal`** sem suprimir nenhum.
- Adicionar warning visivel no inicio da Secao 5: `> Resolucao pendente: alguns eixos do DAG nao decididos. Principios condicionais serao materializados apos /dag das ondas relevantes.`

---

## Cross-reference com Pedido 1 F4 (apontamento condicional ao Empirical Canonical)

Quando Secao 6 (Fonte da Verdade — graph-first) do template global e materializada, `claude-md-generator` (v1.22.0+) tambem materializa **apontamentos condicionais a artefatos canonizados** em `core/*` e `_strategic/*` quando relevantes a esta subpasta:

- Apontamento e materializado apenas quando `index.yaml` indica que esta subpasta tem `references` ou `depends_on` para o artefato canonizado (via grafo).
- Cada apontamento e **1-linha diretiva** declarando do que se trata + path canonico:
  ```
  - **Cognitive Harness deste agente** (`core/harness/agents/{agent-id}/_harness.md`) — diretrizes das 9 Harness Dimensions canonizadas (v1.21.0+).
  - **System Plane consumido** (`core/system-planes/planes/{plane-id}/README.md`) — funcao + contratos de fronteira + decisoes.
  - **Strategic Mapping consumido** (`_strategic/{slug-mapping}/README.md`) — modelo conceitual estruturado (positioning, segmentation, stack options, etc.).
  - **Empirical Canonical** (`core/{tema}/README.md`) — prova empirica validada (raspagem, integracao, fluxo, etc.).
  ```

Densidade: 1 linha por apontamento canonizado. Apontamento nao-canonizado e silenciosamente ignorado — Lentes de modelagem consomem apenas `core/`/`_strategic/` apontados pelo briefing.

---

## Referencias

- Schema validador: `schemas/plugin/code-quality-principles-catalog-schema.md`.
- Consumidor primario: `agents/transversal/claude-md-generator.md` (passo 4.5).
- Consumidor secundario: `skills/plugin-coherence-check/SKILL.md` (categoria `code_quality_principle_drift`).
- Templates derivados: `templates/app/claude-md-global.md` + `_core/APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md`.
- Catalogos irmaos: `_core/EMPIRICAL_PROTOCOL.md` (canonical_topics) + `_core/STRATEGIC_MAPPING_PROTOCOL.md` (strategic mapping).
- Lentes consumidoras: Lente 8 (Tests), Lente 10 (Structural), Lente 21 (Harness), Lente 22 (Systems), Lente 32 (Static Code Quality — v1.23.0+).
