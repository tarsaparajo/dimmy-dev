---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-02-estrutura-pastas-plugin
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-02-estrutura-pastas-plugin`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 2. Estrutura de Pastas do Plugin

```
dimmy-dev/
├── _core/                              # Verdade fundamental do plugin (NUNCA mover para fora)
│   ├── PLUGIN_BRIEFING.md              # Indice — briefing canônico do plugin (fragmentado por P19 em v1.2.3)
│   ├── PLUGIN_BRIEFING/                # 5 partes do briefing-mestre (cs-plugin-briefing)
│   ├── MODELING_PORTAL/                # Portal canonico de modelagem (v1.13.0+) — fonte canonica de cada lente
│   │   ├── README.md                   # Visao geral do Portal + protocolo de consulta canonica
│   │   ├── core/                       # Doutrina agnostica de plataforma (32 lentes × 2 artefatos = 64 arquivos, v1.23.0+)
│   │   │   └── lens-NN-{slug}/         # Cada lente: taxonomy.md (termos+filosofia+heuristicas+bibliografia) + axis-cross.md (eixos+7 arquetipos+R-rules)
│   │   └── platforms/                  # Refinamentos por plataforma per-lente (Fase 3 — v1.14.0+)
│   │       └── _templates/             # Templates para materializacao das 186 variacoes per-plataforma
│   ├── MODELING_FRAMEWORK.md           # [DEPRECATED em v1.13.0 — sunset v2.0.0] Indice — 31 lentes pre-existentes (fragmentado por P19 em v1.2.2). Lente 32 v1.23.0+ NAO existe neste substrato.
│   ├── MODELING_FRAMEWORK/             # [DEPRECATED em v1.13.0] 34 fragmentos: preambulo + 31 lentes + 2 posfacios. Substituido pelo MODELING_PORTAL acima.
│   ├── DECISION_AXES_BY_LENS.md        # Catálogo de eixos por lente (input do DAG) — v1.35.0+ DERIVADO de MODELING_PORTAL/core/*/axis-cross.md via /derive-dag (nunca editado a mao; ver DAG_DERIVATION_CONTRACT.md)
│   ├── MODELING_AND_STACK_PIPELINE.md  # 9 ondas + 2 gates
│   ├── SDD_PIPELINE.md                 # Spec-Driven Development
│   ├── STRATEGIC_ARCHITECTURAL_CHOICES.md  # Indice — 14 camadas de decisão (fragmentado por P19 em v1.2.2)
│   ├── STRATEGIC_ARCHITECTURAL_CHOICES/ # 15 fragmentos: 14 camadas + sintese horizontal
│   ├── APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md  # Template de instruções globais
│   ├── ACTIVE_TRACK_RESOLUTION.md      # Protocolo canônico de resolução de track ativa (v0.5.0)
│   ├── ANCHOR_RESOLUTION_PROTOCOL.md   # Protocolo canônico de resolução de âncora + EdgeType (v0.5.0)
│   ├── BRAIN_ROOT_RESOLUTION.md        # Protocolo canônico de descoberta do Brain root (v0.15.0+)
│   ├── SUBSTRATE_FILENAME_PROTOCOL.md  # Protocolo do substrato universal multi-provider (v1.29.0+) — AGENTS.md real + CLAUDE.md symlink, INV-1..6, PLUGIN_ROOT_RESOLUTION
│   ├── COHESIVE_FRAGMENTATION_PROTOCOL.md  # Protocolo P19 — gramática de fragmentação coesa (v1.2.0+)
│   ├── SESSION_HEARTBEAT_PROTOCOL.md   # Protocolo canônico de detecção de sessão concorrente (v1.3.0+)
│   ├── CORE_FOLDER_PROTOCOL.md         # Protocolo da pasta `core/` (Empirical Canonical, v1.8.0+)
│   ├── EMPIRICAL_PROTOCOL.md           # Protocolo Empirical canonico (v1.13.0+, renomeado em v1.15.0; 13 arquetipos A-M)
│   ├── STRATEGIC_MAPPING_PROTOCOL.md   # Protocolo Strategic Mapping (v1.17.0+; v1.20.0+ pasta `_strategic/` sibling de `core/`)
│   ├── ABSTRACTION/                    # Taxonomia + AXES_CATALOG de abstracao estrategica (v1.10.0+)
│   ├── TIMESTAMP_PROTOCOL.md           # Protocolo canonico de timestamps (v1.7.0+)
│   ├── BRANCH_FOLDER_NAMING.md         # Convencao NNN-{slug} para branches (v1.7.0+)
│   ├── PRODUCT_TAXONOMY_GLOSSARY.md    # Vocabulario macro do briefing em 6 blocos (v1.7.0+)
│   ├── PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md  # Sincronia bidirecional DAG ↔ Portal (v1.13.0+)
│   ├── ABSTRACTION_FORESIGHT_PROTOCOL.md  # Gate ondular de abstracao (v1.11.0+)
│   ├── ARCHITECTURAL_PLAYBOOK.md       # Indice — esqueleto estratégico (fragmentado por P19 em v1.2.2)
│   └── ARCHITECTURAL_PLAYBOOK/         # 15 seções (§0–§14)
│
├── agents/                             # Definições de agentes (.md com frontmatter)
│   ├── briefing/                       # 24 agentes da fase Briefing (v1.68.0+ — inclui product-vision-writer, architecture-vision-writer, briefing-devops, briefing-data-vision, briefing-compliance, product-tribunal, architecture-tribunal, completeness-audit, solution-design-writer, component-orchestration-writer e o grupo de Design)
│   │   ├── briefing-ingest.md          # Ingestão incremental de briefing
│   │   ├── briefing-foresight.md       # Foresight cirúrgico
│   │   ├── briefing-radar.md           # Radar de cobertura
│   │   ├── briefing-resolver.md        # Resolução de ambiguidade + prevenção de contradição
│   │   ├── briefing-harness.md         # Cognitive Harness Designer (v1.21.0+) — 9 Harness Dimensions + 11 mecanismos transversais
│   │   ├── briefing-system-planes.md   # System Integration Planes Designer (v1.21.0+) — 14 Integration Planes + matriz Plane x Dimension
│   │   ├── briefing-security.md         # Security Posture Designer (v1.27.0+) — 12 Security Domains + threat model + invariantes transversais + OWASP coverage
│   │   ├── briefing-devops.md           # DevOps & Delivery Architect (v1.44.0+) — 12 DevOps Delivery Domains + pre-gate D1-D5 + invariantes de entrega -> core/devops/
│   │   ├── briefing-data-vision.md       # Data & Analytics Vision Designer (v1.46.0+) — 11 Data Domains + pre-gate V1-V3 + _boundary-map -> core/data-vision/
│   │   ├── product-vision-writer.md      # Product Vision Writer (v1.37.0+) — narrativa de visao de produto pre-briefing -> core/product-vision/
│   │   └── architecture-vision-writer.md # Architecture Vision Writer (v1.43.0+) — visao arquitetural pre-briefing cruzando 9 Harness Dimensions x 14 Integration Planes -> core/architecture-vision/ (+ grupo de Design: product-defense-writer, brand-designer, wireframe-extractor, art-director, brand-asset-producer)
│   ├── modeling/                       # Agentes da fase Modeling (1 por lente)
│   │   ├── wave-0/                     # Onda 0 — Enquadramento
│   │   │   ├── lens-24-positioning.md
│   │   │   ├── lens-02-requirements.md
│   │   │   └── lens-15-opportunities.md
│   │   ├── wave-1/                     # Onda 1 — Restrições externas
│   │   │   ├── lens-20-governance.md
│   │   │   ├── lens-28-privacy.md
│   │   │   └── lens-16-risks.md
│   │   ├── gate-architecture/          # Architecture Decision Gate
│   │   │   └── architecture-gate.md
│   │   ├── wave-2/                     # Onda 2 — Núcleo semântico
│   │   │   ├── lens-01-domain.md
│   │   │   ├── lens-04-behavior.md
│   │   │   └── lens-11-events.md
│   │   ├── wave-3/                     # Onda 3 — Estrutura
│   │   │   ├── lens-22-systems.md
│   │   │   ├── lens-14-coupling.md
│   │   │   ├── lens-03-data.md
│   │   │   └── lens-27-teams.md
│   │   ├── wave-4/                     # Onda 4 — Abstrações e fronteiras
│   │   │   ├── lens-10-structural.md
│   │   │   ├── lens-12-integrations.md
│   │   │   └── lens-09-variability.md
│   │   ├── wave-5/                     # Onda 5 — Experiência
│   │   │   ├── lens-05-experience.md
│   │   │   ├── lens-31-surfaces.md
│   │   │   ├── lens-06-ui-macro.md
│   │   │   ├── lens-07-components.md
│   │   │   └── lens-29-content.md
│   │   ├── wave-6/                     # Onda 6 — Execução
│   │   │   ├── lens-13-orchestration.md
│   │   │   ├── lens-21-harness.md
│   │   │   └── lens-17-observability.md
│   │   ├── wave-7/                     # Onda 7 — Plataforma e economia
│   │   │   ├── lens-23-platform.md
│   │   │   ├── lens-25-release.md
│   │   │   └── lens-19-cost.md
│   │   ├── gate-stack/                 # Stack Decision Gate
│   │   │   └── stack-gate.md
│   │   ├── wave-8/                     # Onda 8 — Validação e continuidade (5 agentes v1.23.0+)
│   │   │   ├── lens-08-tests.md
│   │   │   ├── lens-18-evolution.md
│   │   │   ├── lens-26-analytics.md
│   │   │   ├── lens-30-support.md
│   │   │   └── lens-32-static-code-quality.md  # v1.23.0+ — Static Code Quality (cyclomatic + cognitive complexity + module size + nesting + duplication + tooling)
│   │   ├── phase-2/                    # Agentes de fase 2 (pós-Stack Gate)
│   │   │   └── phase-2-orchestrator.md # Orquestra fase 2 das 15 lentes
│   │   ├── abstraction-foresight.md    # Abstraction Foresight Gate — pre-DAG ondular (v1.11.0+)
│   │   └── decision-axes-gate.md       # Decision Axes Gate (DAG) por onda
│   ├── sdd/                            # Agentes da fase SDD
│   │   ├── sdd-substrate.md            # Consolidação de substrato
│   │   ├── sdd-slice.md               # Recorte de entrega + spec de fatia
│   │   ├── sdd-planner.md             # Plano de implementação + tasks
│   │   └── sdd-stochastic.md          # Fronteira estocástico/determinístico
│   ├── implementing/                   # 7 agentes da fase Implementing (v1.44.0+)
│   │   ├── impl-orchestrator.md        # Orquestrador de implementação
│   │   ├── impl-frontend.md            # Contexto frontend (enrichment, não código)
│   │   ├── impl-backend.md             # Contexto backend
│   │   ├── impl-executor.md            # Executor de tasks TDD (escreve código)
│   │   ├── impl-eval-executor.md       # Executor de Eval-Driven Development (EDD) (v1.21.0+) — paralelo ao impl-executor para tasks com evaluation_required: true
│   │   ├── impl-devops.md              # DevOps Engineer (v1.44.0+) — paralelo ao impl-executor/impl-eval-executor para tasks com devops_required: true; materializa IaC/CI-CD/config, valida via ladder, nunca aplica em infra real
│   │   └── impl-reviewer.md            # Reviewer de implementação
│   ├── evolving/                       # Agentes da fase Evolving
│   │   ├── evolving-router.md          # Router de reentrada na pipeline
│   │   ├── evolving-feature.md         # Feature ripple
│   │   └── evolving-bugfix.md          # Fix + propagação ao Brain
│   ├── transversal/                    # Agentes transversais
│   │   ├── brain-map.md               # Gestão do mapa + grafo materializado do Brain (v1.20.0+: varredura estendida core/ + _strategic/)
│   │   ├── claude-md-generator.md     # Gerador de CLAUDE.md por subpasta
│   │   ├── git-ops.md                 # Operações Git com human-gate (v1.9.0+ single-repo + committer canonico)
│   │   ├── gap-radar.md               # Radar de lacunas entre fases
│   │   ├── self-improve.md            # Auto-melhoria do plugin (etapa 2.5 gera migrations/)
│   │   ├── project-init.md            # Inicialização de projeto
│   │   ├── migrate-project.md         # Aplicação de cadeia de migrações pós-upgrade (v1.3.0+)
│   │   ├── project-structure-curator.md  # Curator do {repo-root}/CLAUDE.md (v1.9.0+; v1.20.0+: secao "Pasta _strategic/")
│   │   ├── empirical-bootstrap.md     # Bootstrap de Empirical Canonical (v1.13.0+, renomeado em v1.15.0)
│   │   ├── strategic-mapper.md        # Cria Strategic Mapping (v1.17.0+; v1.20.0+: path `_strategic/<slug>/`)
│   │   └── strategic-definer.md       # Cria definicao em SM (v1.17.0+; v1.20.0+: path `_strategic/<slug>/_definitions/`)
│   └── quality/                        # 5 agentes de qualidade (v1.11.0+)
│       ├── qa-orchestrator.md          # Orquestrador de testes
│       ├── qa-executor.md              # Executor de testes via Playwright MCP
│       ├── wave-reviewer.md            # Revisor semântico de onda de modelagem
│       ├── spec-reviewer.md            # Revisor semântico de spec SDD (v0.4.0)
│       └── portal-reviewer.md          # Auditor read-only dos portais de lente (v1.11.0+) — diff portal vs agente fallback vs práticas declaradas por projetos
│
├── skills/                             # Skills invocáveis pelo usuário (flat: skills/<name>/SKILL.md)
│   ├── ingest/SKILL.md                # /ingest — ingere conteúdo no briefing
│   ├── foresight/SKILL.md             # /foresight — sugestões de expansão
│   ├── radar/SKILL.md                 # /radar — cobertura do briefing vs lentes
│   ├── readiness/SKILL.md             # /readiness — prontidão para modelagem
│   ├── model/SKILL.md                 # /model — avança modelagem (lente ou onda)
│   ├── dag/SKILL.md                   # /dag — Decision Axes Gate por onda
│   ├── wave-review/SKILL.md           # /wave-review — revisão semântica de onda
│   ├── spec-review/SKILL.md           # /spec-review — revisão semântica de spec SDD (v0.4.0)
│   ├── track/SKILL.md                 # /track — exibe ou muda track ativa
│   ├── gate-arch/SKILL.md             # /gate-arch — Architecture Decision Gate
│   ├── gate-stack/SKILL.md            # /gate-stack — Stack Decision Gate
│   ├── phase2/SKILL.md                # /phase2 — executa fase 2 de lente
│   ├── spec/SKILL.md                  # /spec — gera spec de fatia
│   ├── plan/SKILL.md                  # /plan — gera plano de implementação (verifica spec-review)
│   ├── task/SKILL.md                  # /task — decompõe fatia em tasks (verifica spec-review)
│   ├── implement/SKILL.md             # /implement — executa task
│   ├── review/SKILL.md                # /review — revisa implementação
│   ├── qa/SKILL.md                    # /qa — ciclo de QA estruturado (feature/regression/smoke/task)
│   ├── storybook/SKILL.md             # /storybook — gera storybook de componentes
│   ├── feature/SKILL.md               # /feature — nova feature na pipeline
│   ├── fix/SKILL.md                   # /fix — fix com propagação ao Brain
│   ├── evolve-briefing/SKILL.md       # /evolve-briefing — nova iteração de briefing
│   ├── init/SKILL.md                  # /init — inicializa projeto
│   ├── status/SKILL.md                # /status — status do projeto na pipeline
│   ├── sync/SKILL.md                  # /sync — sincroniza Brain ↔ App
│   ├── commit/SKILL.md                # /commit — commit com human-gate
│   ├── push/SKILL.md                  # /push — push com human-gate
│   ├── pr/SKILL.md                    # /pr — cria PR com human-gate
│   ├── claude-md/SKILL.md             # /claude-md — regenera AGENTS.md de subpasta (CLAUDE.md symlink)
│   ├── brain-map/SKILL.md             # /brain-map — regenera mapa do Brain + grafo materializado (v0.5.0)
│   ├── brain-query/SKILL.md           # /brain-query — consulta estruturada ao grafo (v0.10.0, read-only, 15 query-types canônicos)
│   ├── brain-graph-export/SKILL.md    # /brain-graph-export — exporta grafo para Graphviz DOT ou Mermaid (v0.11.0, read-only)
│   ├── brain-trend/SKILL.md           # /brain-trend — análise temporal de tendência do grafo (v0.11.0, read-only)
│   ├── migrate-project/SKILL.md       # /migrate-project — aplica cadeia de migrações com human-gate (v1.3.0+)
│   ├── track-cleanup/SKILL.md         # /track-cleanup — compacta tracks.branches mergeadas/arquivadas
│   ├── repo-config/SKILL.md           # /repo-config — configura repositories.project em metadata (v1.9.0+ single-repo)
│   ├── quality-thresholds/SKILL.md    # /quality-thresholds — configura thresholds high/critical
│   ├── self-improve/SKILL.md          # /self-improve — auto-melhoria do plugin (etapa 2.5 gera migrations/)
│   ├── plugin-coherence-check/SKILL.md # /plugin-coherence-check — diff _core/ vs PLUGIN_BRIEFING + auditoria estrutural (v1.20.0+: Categoria Q cobre 3 esquemas SM)
│   ├── plugin-status/SKILL.md         # /plugin-status — versão e estado do plugin
│   ├── empirical/SKILL.md             # /empirical — bootstrap de prova empirica (v1.13.0+, renomeado em v1.15.0)
│   ├── canonize/SKILL.md              # /canonize — canoniza artefato core/ no briefing (v1.13.0+, alias de /ingest --from-core)
│   ├── strategic-map/SKILL.md         # /strategic-map — cria SM em `_strategic/<slug>/` (v1.17.0+, path atualizado v1.19.0+ e v1.20.0+)
│   ├── strategic-def/SKILL.md         # /strategic-def — cria definicao em SM (v1.17.0+, path atualizado v1.19.0+ e v1.20.0+)
│   ├── strategic-abstraction/SKILL.md # Doutrina interna — 4 invariantes da abstracao (v1.17.0+, nao invocavel)
│   ├── strategic-mapping-folder-structure/SKILL.md  # Doutrina interna — heuristica densidade <8/8-20/>20kB (v1.17.0+)
│   ├── strategic-abstraction-audit/SKILL.md  # Doutrina interna — auditor agnostico 7 findings (v1.17.0+)
│   └── foresight-presentation/SKILL.md  # Doutrina interna — 4 invariantes apresentacao (v1.14.0+, paralela a strategic-abstraction)
│
├── schemas/                            # Schemas de saída estruturada
│   ├── briefing/
│   │   └── briefing-schema.md         # Schema do briefing estruturado
│   ├── modeling/
│   │   ├── lens-output-schema.md      # Schema genérico de saída de lente
│   │   └── per-lens/                  # Schema específico por lente (**32 arquivos** v1.23.0+)
│   │       ├── lens-01-schema.md
│   │       ├── lens-02-schema.md
│   │       ├── ...
│   │       └── lens-32-schema.md      # v1.23.0+ — Static Code Quality
│   ├── gates/
│   │   ├── architecture-gate-schema.md  # Schema de ADR do Architecture Gate
│   │   ├── stack-gate-schema.md       # Schema de ADR do Stack Gate
│   │   └── decision-axes-gate-schema.md  # Schema de saída do DAG por onda
│   ├── quality/
│   │   ├── wave-review-schema.md      # Schema de relatório do wave-reviewer
│   │   ├── spec-review-schema.md      # Schema de relatório do spec-reviewer (v0.4.0)
│   │   └── qa-report-schema.md        # Schema de relatório de QA (consumido por /qa, qa-orchestrator, qa-executor)
│   ├── sdd/
│   │   ├── substrate-schema.md        # Schema de consolidação de substrato
│   │   ├── delivery-cut-schema.md     # Schema de recorte de entrega (inclui validação: completude de âncoras + estabilidade de âncoras)
│   │   ├── slice-spec-schema.md       # Schema de spec de fatia (inclui: 4 propriedades obrigatórias + anchor_refs[] tipados)
│   │   ├── impl-plan-schema.md        # Schema de plano de implementação
│   │   └── task-schema.md             # Schema de task
│   ├── project/
│   │   ├── metadata-schema.md         # Schema de metadados do projeto
│   │   ├── brain-map-schema.md        # Schema do mapa de arquitetura do Brain
│   │   ├── claude-md-schema.md        # Schema de CLAUDE.md
│   │   ├── bug-log-schema.md          # Schema de log de bugs/fixes
│   │   ├── operational-log-schema.md  # Schema de log operacional
│   │   └── branch-manifest-schema.md  # Schema de manifesto de evolution branch
│   ├── _graph/                        # Schemas do grafo materializado do Brain (v0.5.0+, expandido em v0.9.0/v0.10.0/v0.11.0)
│   │   ├── edge-schema.md             # Schema de edge (unidade atômica). v0.9.0 R1: stale_history[]; v0.10.0 Tier 2: invariant_refs[]/slo_refs[] como tipos próprios; v0.11.0 Tier 3 R8: from_node_id/to_node_id (identidade semântica)
│   │   └── graph-snapshot-schema.md   # Schema do snapshot completo. v0.9.0 R3: brokenness_index com bandas {valid,stale,broken}; v0.10.0 R6: edges_by_type; v0.10.0 R7: orphan_artifacts; v0.11.0 R10: trend_samples para análise temporal
│   ├── core/                          # Schemas de core/ (Empirical Canonical)
│   │   ├── core-artifact-schema.md    # Schema do header canonico de artefato core/ (v1.8.0+; 9 campos minimos + 6 opcionais v1.13.0+)
│   │   └── empirical-archetype-schema.md  # Schema dos 13 arquetipos A-M (v1.13.0+, renomeado em v1.15.0)
│   ├── strategic-mapping/             # Schemas de Strategic Mapping (v1.17.0+; v1.20.0+: paths `_strategic/` sibling)
│   │   ├── strategic-mapping-schema.md       # Schema estrutural do SM (Camada 1-5; v1.2 atualizado em v1.20.0)
│   │   ├── strategic-definition-schema.md   # Schema da definicao em `_definitions/` (v1.2 em v1.20.0)
│   │   └── strategic-abstraction-audit-schema.md  # Schema do output da auditoria (v1.2 em v1.20.0)
│   └── plugin/
│       ├── changelog-schema.md        # Schema de entrada de CHANGELOG
│       └── migration-impact-schema.md # Schema de impacto de migração (v1.3.0+)
│
├── templates/                          # Templates de documentos
│   ├── brain/                         # Templates para {slug}-brain
│   │   ├── metadata.yaml              # Template de metadados do projeto
│   │   ├── briefing.md                # Template de briefing estruturado
│   │   ├── lens-output.md             # Template genérico de saída de lente
│   │   ├── adr.md                     # Template de ADR
│   │   ├── spec.md                    # Template de spec de fatia
│   │   ├── task.md                    # Template de task
│   │   ├── bug-log.md                 # Template de log de bug/fix
│   │   ├── roadmap.md                 # Template de roadmap
│   │   ├── branch-briefing.md         # Template de briefing de evolution branch
│   │   ├── branch-manifest.md         # Template de manifesto de evolution branch
│   │   ├── branch-gate-mode.md        # Template de _mode.md para gate em branch (v0.4.0)
│   │   └── decision-axes.md           # Template de _dag.md (DAG por onda)
│   ├── app/                           # Templates para {slug}-app
│   │   ├── claude-md-global.md        # Template de instruções globais (CLAUDE.md)
│   │   ├── claude-md-specific.md      # Template de instruções específicas
│   │   └── readme.md                  # Template de README por subpasta
│   ├── project-root-claude-md.md      # Template do CLAUDE.md raiz do projeto (v1.9.0+; v1.20.0+: secao `_strategic/`)
│   ├── core-folder-readme.md          # Template do core/README.md (v1.8.0+)
│   ├── strategic-mapping-readme.md    # Template do README raiz de SM (v1.17.0+, path v1.20.0+)
│   └── strategic-definition.md        # Template de definicao em `_definitions/` (v1.17.0+, path v1.20.0+)
│
├── hooks/                              # Hooks do plugin (núcleo provider-agnostico; adapters finos por provider em providers/ — v1.29.0+)
│   ├── hooks.json                      # PostToolUse em Edit|Write|MultiEdit + SessionEnd — manifesto do Claude Code (v0.12.4)
│   ├── brain_reverse_link_hook.py      # v0.12.0 R1: injeta /brain-map reverse-link-only. v0.12.4 G6: debounce + agrupamento por sessao. v1.3.0+: SESSION_HEARTBEAT_PROTOCOL. v1.8.0+: is_core_artifact() injeta header em core/. **v1.20.0+: is_strategic_artifact() paralela varre `_strategic/` injetando canonical_topic: strategic_mapping forcado**
│   └── get_timestamp.py                # Helper canonico de timestamp UTC com precisao de segundos (v1.7.0+)
│
├── manifests/                          # Manifestos canônicos multi-provider (v1.29.0+)
│   ├── modules.json                    # 8 módulos canônicos targeting [claude, opencode, codex]
│   └── frontmatter-transforms.json     # Tabela por-campo × por-provider de transformação de frontmatter ("adaptar não é copiar")
│
├── providers/                          # Adapters por provider — hook canônico provider-agnostico + cascas finas (v1.29.0+)
│   ├── opencode/                       # OpenCode (first-class) — FONTE; projetado para .opencode/ pela engine
│   │   ├── opencode.json               # Manifesto OpenCode (instructions: [AGENTS.md]) → .opencode/opencode.json
│   │   └── plugin/dimmy-dev.ts         # Plugin TS — wrap do .py canônico via tool.execute.after + event:session.idle (Bun $). v1.29.2+: projetado para .opencode/PLUGINS/ (plural — pasta varrida pelo OpenCode), NÃO plugin/ (singular). PLUGIN_ROOT resolve o hook subindo a árvore.
│   └── codex/                          # Codex CLI (co-primário)
│       ├── plugin.json                 # Manifesto Codex
│       ├── hooks.json                  # PostToolUse + Stop (schema idêntico ao Claude, path relativo)
│       └── hooks/codex_hook_adapter.py # Casca fina — normaliza Stop→SessionEnd e delega ao MESMO .py canônico
│
├── engine/                             # Engine global-plugins 0.8.1 BUNDLADA (v1.29.1+) — plugin auto-suficiente e portável (sem path absoluto de cache)
├── adapters/                           # Registro de providers + contratos da engine (v1.29.1+)
├── scripts/                            # Drivers de projeção (v1.29.1+)
│   ├── evolve/project.mjs              # Driver de projeção da engine
│   └── project-dimmy.mjs              # Driver dimmy (engine + post-steps). v1.29.4+: PRE-APPLY wipe dos dirs projetados por merge (agents/commands) antes do applyPlan -> projeção IDEMPOTENTE (mirror exato do canônico; sem dups de renomeação de layout). Engine + driver filtram lixo de OS (.DS_Store/._*/Thumbs.db) no enumerador.
├── templates/prompt-defense-baseline.md  # Baseline de prompt defense bundlado pela engine (v1.29.1+)
│
├── migrations/                         # Cadeia versionada de migrações pós-upgrade (v1.3.0+)
│   ├── README.md                       # Indice canônico — tabela de pares from→to com triggers e complexidade
│   ├── v1.2.3-to-v1.3.0.md             # Migração que introduziu metadata schema, hooks, layout
│   ├── ...                             # (cadeia continua: v1.3-v1.4-v1.5-v1.6-v1.7-v1.8-v1.9-v1.13-v1.14-v1.15-v1.16-v1.17-v1.18)
│   ├── v1.18.0-to-v1.19.0.md           # SMs movidos de `core/<slug>/` para `core/_strategic/<slug>/` (subpasta agregadora)
│   ├── v1.19.0-to-v1.20.0.md           # **v1.20.0**: SMs movidos de `core/_strategic/<slug>/` para `_strategic/<slug>/` sibling de `core/` no repo root
│   ├── v1.28.0-to-v1.29.0.md           # **v1.29.0** (breaking): `CLAUDE.md` gerados → `AGENTS.md` + symlink (3 location types) + habilita OpenCode/Codex (opt-in); `metadata.yaml` ganha `substrate_filename_mode` + `multiprovider_enabled`
│   └── (v1.29.1 PATCH — re-baseline da projeção na engine 0.8.1 + owner-identity; NENHUMA migração, mudanças são plugin-side projection)
│
├── .claude-plugin/
│   └── plugin.json                     # Manifesto do plugin
├── CLAUDE.md                           # Instruções do plugin para Claude Code
├── README.md                           # Documentação pública do plugin
├── CHANGELOG.md                        # Histórico de versões do plugin
└── GUIDE.md                            # Guia de uso do plugin
```

> **Nota canônica (v1.25.0+) — ausência de `commands/`:** o dimmy-dev **NÃO usa pasta `commands/`**. Toda invocação de slash command resolve via skill em `skills/<nome>/SKILL.md` — cada SKILL.md tem frontmatter `description` + `argument-hint` + `allowed-tools` que o Claude Code consome diretamente como definição de comando. Não há namespace de comandos separado dos skills; o plugin opera 100% via skills. Tentar materializar capability via `commands/` por convenção implícita gera estrutura paralela órfã e contradiz o invariante operacional. Para criar comando novo: criar skill em `skills/<nome-em-kebab>/SKILL.md` com frontmatter completo (description, argument-hint, allowed-tools) e o operador invoca via `/<nome-em-kebab>`. Esta nota foi formalizada em v1.25.0 após auditoria E2E (gap C3-G1).

---
