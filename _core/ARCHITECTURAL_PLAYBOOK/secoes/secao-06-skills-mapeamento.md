---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-06-skills-mapeamento
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-architectural-playbook
must_read_together_with:
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-00-contrato-de-verdade.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-01-identidade.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-02-estrutura-pastas-plugin.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-03-estrutura-pastas-projeto.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-04-fases-do-plugin.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-05-agentes-transversais.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-06-skills-mapeamento.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-07-grafo-orquestracao.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-08-decisoes-estrategicas.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-11-auto-melhoria.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-12-principios-invioloaveis.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-13-referencia-cruzada.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-14-checklist-construcao.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-06-skills-mapeamento`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 6. Skills — Mapeamento

Total: **40 skills** (v1.3.0). Acompanha 31 lentes + 8 ondas + 2 gates + DAG + revisão pós-onda + revisão pós-spec + QA estruturado + capacidades transversais de grafo + verificação de coerência `_core/` ↔ briefing-mestre + capacidades de migração e higiene operacional. **Princípios Invioláveis 15–19** (substratos do Brain como Markdown; graph-first universal; substrato divisível ≤20k tokens; partição cirúrgica por aplicação e cliente; gramática de fragmentação coesa) e **`metadata.yaml#product_locales`** (idioma do produto entregue ao usuário final como configuração de primeira classe) são contratos canônicos a partir desta versão. **v1.3.0** introduz quatro skills novas: `/migrate-project`, `/track-cleanup`, `/repo-config`, `/quality-thresholds`.

| Skill | Comando | Fase | O que faz |
|---|---|---|---|
| ingest | `/ingest` | Briefing | Ingere conteúdo do usuário no briefing estruturado. **Modo `--from-core` (v1.8.0+):** absorve verdade empirica de `core/{tema}/` no briefing. **Alias `/canonize` (v1.13.0+, renomeado em v1.15.0):** vocabulario canonico intuitivo. **Postura GDD (v1.14.0+):** opera Glossary-Driven Development — aplica vocabulario canonico como ubiquitous language emergente em negrito |
| empirical | `/empirical` | Transversal/Empirical (v1.13.0+, renomeado em v1.15.0) | Bootstrap de prova empirica em `core/{tema}/` — detecta arquetipo (A-M) a partir da descricao narrativa, propoe estrutura recomendada, cria arquivos com headers canonicos. Modo `--status` lista estado dos artefatos `core/`. Override `--archetype=` + `--dry-run`. Reduz carga cognitiva sem forcar template rigido. Detalhes em `_core/EMPIRICAL_PROTOCOL.md` |
| canonize | `/canonize` | Briefing/Empirical (v1.13.0+, renomeado em v1.15.0) | Canoniza artefato(s) `core/{tema}/` no briefing — alias canonico intuitivo de `/ingest --from-core`. Inclui **renomeacao on-canonization** quando engine canonical declarada no briefing diverge do tema atual (`git mv` + atualizacao de headers + atualizacao do grafo) |
| strategic-map | `/strategic-map` | Transversal/Strategic (v1.17.0+, path realocado em v1.20.0+) | Cria Strategic Mapping (SM) em **`{repo-root}/_strategic/{slug-mapping}/`** sibling de `core/` (v1.20.0+) — estrutura tripartite canonica: README.md + subpastas tematicas + `_definitions/` (reservada). Pasta agregadora `_strategic/` materializada lazy na primeira invocacao. Capacidade opt-in para estruturar conhecimento estrategico vivo (positioning landscape, segmentation matrix, stack options, compliance map, acquisition matrix, pricing logic map) como **camada paralela transversal** sem contrato pre-canonical -> canonical obrigatorio que `core/` carrega. Agente `strategic-mapper` (cor `magenta`) consulta briefing + 4 invariantes da abstracao + heuristica de densidade <8/8-20/>20kB + auditor agnostico interno. Slugs `_definitions` e `_strategic` bloqueados como argumento. Trajetoria de paths: v1.17-v1.18 `core/<slug>/`, v1.19 `core/_strategic/<slug>/`, v1.20+ `_strategic/<slug>/` sibling. Detalhes em `_core/STRATEGIC_MAPPING_PROTOCOL.md` v1.2.0+ |
| strategic-def | `/strategic-def` | Transversal/Strategic (v1.17.0+, path realocado em v1.20.0+) | Cria/atualiza definicao em `_strategic/{slug-mapping}/_definitions/{termo}.md` — agente `strategic-definer` (cor `cyan`) consulta glossario canonico do plugin + taxonomia de abstracao + briefing + outras definicoes do mapping. Densidade canonica 1-3 paragrafos (limite 5). Atualizacao automatica do README do mapping (secao "Definicoes ancoradas"). Idempotente — oferece update/skip se termo ja existe. Detalhes em `_core/STRATEGIC_MAPPING_PROTOCOL.md` v1.2.0+ |
| strategic-abstraction | (interno) | Strategic (v1.17.0+) | Skill de referencia consumida internamente pelo `strategic-mapper` — declara os 4 invariantes inviolaveis da abstracao estrategica (vocabulario canonico de mercado prevalece, prosa densa nao bullets, trade-offs explicitos, ancoragem em definicoes). Nao invocavel pelo operador. Paralela a `foresight-presentation` |
| strategic-mapping-folder-structure | (interno) | Strategic (v1.17.0+) | Skill de referencia consumida internamente pelo `strategic-mapper` — declara a heuristica canonica de densidade <8kB/8-20kB/>20kB com tabela de decomposicao tematica natural por arquetipo de mapping. Nao invocavel pelo operador |
| strategic-abstraction-audit | (interno) | Strategic (v1.17.0+) | Skill de referencia consumida internamente pelo `strategic-mapper` (Passo 9 — auditoria pre-criacao) e por `/plugin-coherence-check --full` (Categoria Q em modo post-creation, v1.20.0+ cobre 3 esquemas de path). Auditor agnostico estrutural com 7 findings canonicos (vocabulary_drift, bullet_as_spine, one_sided_trade_off, unanchored_term, orphan_definition, definition_too_long, missing_definitions_folder). Nao invocavel pelo operador |
| foresight | `/foresight` | Briefing | Sugestões cirúrgicas de expansão. **Postura GDD + Schema-First Multi-Lente (v1.14.0+):** opera Glossary-Driven Development nas sugestoes; apresenta cada sugestao em cartao denso schema-first com 2-4 angulos contextuais (dominio, ator, fluxo, superficie, risco, oportunidade adjacente, restricao, vocabulario emergente) — repertorio de forma em `skills/foresight-presentation/` |
| foresight-presentation | (interno) | Briefing (v1.14.0+) | Skill de referencia consumida internamente pelo `briefing-foresight` — declara as 4 invariantes da postura de apresentacao (schema-first, baixa verbosidade, multi-lente contextual, forma emergente) + 3 cartoes arquetipicos de forma. Nao invocavel pelo operador |
| radar | `/radar` | Briefing | Cobertura do briefing vs lentes |
| readiness | `/readiness` | Briefing | Avalia prontidão para modelagem |
| harness | `/harness` | Briefing (v1.21.0+) | Cognitive Harness Designer — materializa `core/harness/` com as 9 Harness Dimensions por agente IA. Modos `list`/`enrich`/`enrich --agent=<id>`/`refresh`. Le skill protocolar `harness-9-dimensions`. Canonizavel via `/canonize core/harness/` (Lente 21 consome). |
| system-planes | `/system-planes` | Briefing (v1.21.0+) | System Integration Planes Designer — materializa `core/system-planes/` com os 14 Integration Planes. Modos `list`/`enrich`/`enrich --plane=<id>`/`refresh`. Stack-aware. Le `harness-integration-planes`. Canonizavel via `/canonize core/system-planes/` (Lentes 22/12/13/17/23/28 consomem). |
| security | `/security` | Briefing (v1.27.0+) | Security Posture Designer — materializa `core/security/` com 12 Security Domains applicability-gated + threat model + invariantes transversais + cobertura OWASP. Postura **senior cybersecurity foresight**. Modos `list`/`enrich`/`enrich --domain=<id>`/`refresh`. Le `security-domains`. Posicao canonica: apos harness + system-planes, antes de readiness. Canonizavel via `/canonize core/security/` (Lente 16 Risks consome). |
| council | `/council` | Briefing/transversal (v1.32.0+; topic dedicado datado v1.62.0+) | Council Designer **dinamico** — projeta um conselho de personas-lente sob medida para qualquer solicitacao (copy, naming, pricing, fluxo, abordagem, julgar se uma ideia e boa). Aciona `briefing-council`: projeta arquetipo -> human-gate de decisao de produto -> passa a solicitacao por cada persona-lente -> panorama -> destila a entrega em `core/council/{assunto-slug}-{run-id}/delivery-{run-id}/` (topic dedicado datado, SEM 'council' no assunto-slug; metodologia em `heuristics/` estavel; entregas append-only; indice `_council.md`). Le `council-archetypes`. Canonizavel via `/canonize core/council/{assunto-slug}-{run-id}/...`. O Good-Idea Council fixo (`/council-idea`) foi descontinuado em v1.62.0. |
| component-orchestration | `/component-orchestration` | Briefing/transversal (v1.62.0+) | Component Orchestration — mapeia a **saga de negocio cross-componente** de UM processo ponta-a-ponta (compra, onboarding, refund): decompoe em componentes (1:1 aos bounded contexts), desenha a ordem/DAG de execucao, contratos de dados por edge, guards condicionais, retry/erro por passo, pontos HITL e a maquina de estado do processo (saga + compensacoes). Aciona `component-orchestration-writer` (O1-O5 + human-gate). Materializa `core/component-orchestration/{process}/component-orchestration-{run-id}/` (product-wide, per-processo, datado). Le `component-orchestration-method`. Consumido pela Lente 13 (primaria, whole-substrate) + 11/4/1/22 apos `/canonize`. |
| product-vision | `/product-vision` | Briefing/transversal | Product Vision Writer — capacidade transversal opt-in recomendada como **primeira etapa** (antes do `briefing-ingest`). Casca fina que captura decisoes de dono (human-gate) e aciona `product-vision-writer`, que carrega a metodologia `product-vision-narrative` (5 fases minerar->nomear->esqueletar->escrever->verificar + 8 leis + varredura de 20 dimensoes) e materializa um **documento de visao de produto ponta a ponta** em `core/product-vision/` (arquivo unico; fragmenta por P17/P19 se > 20k tokens). Modelo **freeform** (como council; sem schema dedicado). Destilavel no briefing via `/canonize core/product-vision/` (ou `/ingest --from-core`). |
| product-vision-narrative | (interno) | Briefing/transversal | Skill protocolar canonica (`non_user_invocable`) consumida internamente pelo `product-vision-writer` — declara a metodologia da narrativa de visao de produto: 5 fases, 8 leis de estilo, varredura de cobertura de 20 dimensoes, pecas obrigatorias, anti-padroes, protocolo de verificacao mecanica + editorial (teste do desenvolvedor). Nao invocavel pelo operador. |
| dag | `/dag` | Modeling | Decision Axes Gate por onda — trava eixos de decisão das lentes |
| model | `/model` | Modeling | Avança modelagem (lente específica ou onda inteira) — lê `_dag.md` como input. Graph-first: snapshot freshness gate antes; reverse-link após. |
| wave-review | `/wave-review` | Modeling | Revisão semântica consultiva pós-onda. Read-only sobre Brain canônico, write-enabled sobre relatório em `reviews/`. |
| spec-review | `/spec-review` | SDD | Revisão semântica pós-spec SDD (delivery-cut/slice-spec) com categoria `branch_intent_drift`. Bloqueia `/plan`/`/task`/`/implement` em severidade `critical` (override registrado). |
| gate-arch | `/gate-arch` | Modeling | Executa Architecture Decision Gate (modo trunk ou branch extend/reopen) |
| gate-stack | `/gate-stack` | Modeling | Executa Stack Decision Gate (modo trunk ou branch extend/reopen) |
| phase2 | `/phase2` | Modeling | Executa fase 2 de lente específica ou todas |
| spec | `/spec` | SDD | Gera spec de fatia. Graph-first. |
| plan | `/plan` | SDD | Gera plano de implementação. Verifica spec-review antes. |
| task | `/task` | SDD | Decompõe fatia em tasks. Verifica spec-review antes. |
| implement | `/implement` | Implementing | Executa task de implementação |
| review | `/review` | Implementing | Revisa implementação contra spec |
| qa | `/qa` | Quality | **v1.1.0.** Ciclo de QA estruturado por escopo (`feature`, `regression`, `smoke`, `task`). Aciona `qa-orchestrator` (planejamento derivado da spec) e `qa-executor` (execução com captura de evidências). Snapshot freshness gate antes; relatório em `reviews/qa/<run-id>.md` (trunk) ou `reviews/branches/{NNN}-{slug}/qa/<run-id>.md` (v1.7.0+ — pasta numerada; ver `_core/BRANCH_FOLDER_NAMING.md`). Bugs registrados em `bug-log.md`. |
| storybook | `/storybook` | Implementing | Gera storybook de componentes. v0.12.4: snapshot freshness gate via `/brain-map check` antes; back-link como consumer da Lente 7 após. |
| feature | `/feature` | Evolving | Nova feature na pipeline (rota Modelagem ou Gate via `evolving-router`) |
| fix | `/fix` | Evolving | Fix com propagação ao Brain |
| evolve-briefing | `/evolve-briefing` | Evolving | Nova iteração de briefing (em modo branch quando aplicável) |
| init | `/init` | Transversal | Inicializa projeto. v0.12.4: popula `tracks.trunk` integral via template + cria `branches/.gitkeep` esparsos em todas as fases. Snapshot inicial idempotente via `/brain-map check`+`rebuild`. |
| status | `/status` | Transversal | Status do projeto na pipeline (exibe track ativa). `--all-tracks` enumera trunk + cada branch ativa. |
| track | `/track` | Transversal | Exibe ou muda track ativa (trunk ou evolution branch). v0.12.4: warning detectivo não-bloqueante quando há tasks `in_progress` ou wave/spec-review pendente no momento do switch. |
| sync | `/sync` | Transversal | Sincroniza Brain ↔ App. v0.12.4: substancial — resolve `active_track`, freshness gate, lê `_graph/index.yaml` e `edges.yaml`, compara via `gap-radar` com contexto de track, persiste relatório em `operational/reports/sync-{run_id}.md`. Read-only sobre Brain canônico (não auto-migra metadata). Suporta `--all-tracks`. |
| commit | `/commit` | Transversal | Commit com human-gate (autoria humana exclusiva, sem Co-Authored-By IA) |
| push | `/push` | Transversal | Push com human-gate |
| pr | `/pr` | Transversal | Cria PR com human-gate |
| claude-md | `/claude-md` | Transversal | Regenera AGENTS.md (com CLAUDE.md symlink) de subpasta |
| brain-map | `/brain-map` | Transversal | Regenera mapa do Brain + grafo materializado. Modos: `rebuild` (default), `check` (dry-run), `reverse-link-only` (back-fill `consumers[]`). |
| brain-query | `/brain-query` | Transversal | **v0.10.0.** Consulta read-only ao grafo via 15 query-types canônicos (forward-reach, reverse-reach, path-between, orphans, broken, stale-critical, orphan-invariants, slo-without-spec, divergent-canonical, shadowed-in-branch, edges-by-type, artifacts-by-lens, consumers-of, sources-of, etc.). |
| brain-graph-export | `/brain-graph-export` | Transversal | **v0.11.0.** Exporta grafo (filtrável por track/tipo/subgrafo) para Graphviz DOT ou Mermaid. Saída em `operational/exports/`. |
| brain-trend | `/brain-trend` | Transversal | **v0.11.0.** Análise temporal do grafo cruzando snapshots históricos: evolução de saúde, renames detectados via node_id, edges crônicas em stale. |
| migrate-project | `/migrate-project` | Transversal | **v1.3.0.** Aplica cadeia de migrações pendentes (`migrations/v{from}-to-v{to}.md`) com human-gate em duas etapas. Suporta `--dry-run`, `--rollback v{from}-to-v{to}`, `--from-version X.Y.Z`. Atualiza `metadata.yaml#plugin_version` + `plugin_version_history[]` ao concluir. |
| track-cleanup | `/track-cleanup` | Transversal | **v1.3.0.** Compacta `metadata.yaml#tracks.branches` removendo entradas com `merged: true` ou `archived: true`, mantendo as últimas N (default 5) via `--keep-last N`. Suporta `--dry-run`. Não apaga artefatos do filesystem — limpa apenas o ledger. Human-gate. |
| repo-config | `/repo-config` | Transversal | **v1.3.0.** Configura `metadata.yaml#repositories.{app,brain}` com validação SSH/HTTPS regex + best-effort `git ls-remote`. Args `--app <url>`, `--brain <url>`, `--clear-app`, `--clear-brain`. Operações git que exigem remoto bloqueiam quando o campo correspondente é null. |
| quality-thresholds | `/quality-thresholds` | Transversal | **v1.3.0.** Configura `metadata.yaml#quality_thresholds` por subcampo (gates, reviews, sdd, brain-map). Args `--show`, `--set <subcampo> high=N critical=M`, `--reset [<subcampo>]`. Valida invariante estrita `0 < high < critical`. |
| self-improve | `/self-improve` | Plugin | Auto-melhoria do plugin. **v1.3.0:** etapa 2.5 obrigatória — quando `improvement_analysis.materialized_impact.migration_required: true`, gera `migrations/v{from}-to-v{to}.md` antes da etapa 3 (escrita). Falha em gerar bloqueia a auto-melhoria. |
| plugin-coherence-check | `/plugin-coherence-check` | Plugin | **v0.15.0.** Read-only diff entre `_core/` e `_core/PLUGIN_BRIEFING.md`. Classifica achados em `missing`, `divergent`, `outdated_version_marker`, `orphan_in_briefing`. Modos `--strict`, `--summary`, `--section`. **v1.3.0:** modos `--structural` e `--full` adicionam auditoria estrutural de 11 categorias (skills↔agents, agents↔schemas, agents↔`_core/`, órfãos de templates/schemas/agentes, migrations não indexadas, `_core/` faltando, conjunto coeso, `must_read_together_with[]`). |
| quality | `/quality` | Quality (v1.23.0+) | Static Code Quality Report — roda ferramenta configurada (SonarQube/CodeClimate/Qodana/linters) contra thresholds da Lente 32. Modos padrão, `--scope`, `--baseline`, `--ci-gate`. Persiste snapshot em `operational/quality-reports/`. |
| deprecate | `/deprecate` | Transversal (v1.25.0+) | Lifecycle terminal de artefato do Brain — marca `deprecated` com frontmatter completo, atualiza grafo preservando rastreabilidade (NUNCA destrutivo), avisa consumers via finding `deprecated_anchor_consumed`. |
| lens-evidence-audit | `/lens-evidence-audit` | Quality (v1.25.0+) | Audita evidência canônica de lentes modeladas (graph_snapshot run_id, edges `consults_canonical`, `_dag.md` input, ancoragem reversa). 5 findings (`lens_evidence_missing`, `lens_portal_consultation_missing`, etc.). |
| portal-review | `/portal-review` | Quality (v1.11.0+) | Auditoria read-only dos portais de lente vs doutrina + manual updates + projetos materializados. Arg `--scan-projects`. |
| plugin-status | `/plugin-status` | Plugin | Versão e estado do plugin |
| product-defense | `/product-defense` | Design (v1.41.0+) | Product Defense — aciona `product-defense-writer`. Defesa verbal (tese honesta, pilares de prova, hierarquia de messaging, espaco negativo) + lexico canonico multilingue (brandavel/traduz-canonico/adapta-por-locale). Materializa `core/product-defense/`. Modos list/enrich/refresh. |
| product-defense-method | (interno) | Design (v1.41.0+) | Metodologia da defesa do produto — consumida pelo `product-defense-writer`. Nao invocavel. |
| brand | `/brand` | Design (v1.41.0+) | Brand Identity — aciona `brand-designer`. Mini-pipeline em camadas B0-B6 (minerar/bifurcar/universo/logo-brief/concretizar/verificar/brand-book), conceito antes de selecao, arquetipos-lente. Materializa `core/brand/`. |
| brand-method | (interno) | Design (v1.41.0+) | A mini-pipeline de marca — consumida pelo `brand-designer`. Nao invocavel. |
| wireframes | `/wireframes` | Design (v1.41.0+) | Wireframe Extraction — aciona `wireframe-extractor`. Esqueleto de conteudo por pagina, cego a estetica, gate no inventario. Materializa `core/wireframes/`. |
| wireframe-method | (interno) | Design (v1.41.0+) | Metodologia dos wireframes — consumida pelo `wireframe-extractor`. Nao invocavel. |
| art-direction | `/art-direction` | Design (v1.41.0+) | Front-end Art Direction — aciona `art-director`. Camadas L0-L4 (paradigma/arco/direcao milimetrica+tokens/motion/mobile), cega a stack, element keys, resultado inegociavel por secao. Materializa `core/art-direction/`. |
| art-direction-method | (interno) | Design (v1.41.0+) | A micro-pipeline de direcao de arte — consumida pelo `art-director`. Nao invocavel. |
| brand-assets | `/brand-assets` | Design (v1.41.0+) | Brand Asset Generation — aciona `brand-asset-producer`. Prompt de direcao de arte a mao + geracao via `hooks/generate_image.py` (chave OpenAI em conversa, nunca persistida) + QA com vision + sidecar. Sub-capacidade de `/brand` e `/art-direction`. |
| image-prompt-craft | (interno) | Design (v1.41.0+) | Prompt de direcao de arte + loop de QA com vision — consumida pelo `brand-asset-producer`. Nao invocavel. |
| design | `/design` | Design (v1.41.0+) | Orquestrador guarda-chuva do grupo — status/next/run. Roteia para as capabilities, nunca duplica logica. |
| animation-implementation-protocol | (interno) | Design/Impl (v1.41.0+) | Protocolo tecnico: art direction de motion narrativa -> codigo. Stack-aware (libs permitidas, literais resolvidos em runtime). Consumido por impl-frontend/impl-executor. Nao invocavel. |
| shader-implementation-protocol | (interno) | Design/Impl (v1.41.0+) | Protocolo tecnico: GPU/canvas narrativo -> codigo. Stack-aware. Fallback estatico gracioso + gating por device. Consumido por impl-frontend/impl-executor. Nao invocavel. |

---
