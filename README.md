# Dimmy Dev

Sistema operacional de documentacao, evolucao arquitetural e implementacao de codigo **multi-provider** — roda nativamente em **Claude Code, OpenCode e Codex CLI** (v1.29.1+). Opera como agente schema-driven e spec-driven com harness completo: feedforward, feedback, separacao de papeis e autorregulacao.

## O que e

Dimmy Dev transforma briefing em linguagem natural em projeto modelado, especificado, implementado e evoluivel — com fonte da verdade documental pareada com codigo executavel.

## Multi-provider (v1.29.0+)

O plugin roda nativamente em **tres providers de pleno direito** — **Claude Code, OpenCode e Codex CLI** (Codex elevado a co-primario apos verificacao empirica de paridade de harness: hooks Claude-shaped, skills, subagents, MCP). O **substrato gerado** (Brain, App, `core/`, `_strategic/`) e **universal**: o mesmo projeto e lido nativamente por qualquer provider, em qualquer ordem de transito (um projeto iniciado no OpenCode continua no Claude Code e no Codex, e volta, lendo o mesmo substrato byte-a-byte). O substrato **NUNCA** e truncado ou simplificado para caber em provider algum.

- **Substrato universal — `AGENTS.md`-primary + `CLAUDE.md` symlink.** Em toda location de instrucao gerada, `AGENTS.md` e o arquivo fisico real e canonico; `CLAUDE.md` e um symlink relativo para ele no mesmo diretorio (um inode, dois nomes). OpenCode e Codex leem `AGENTS.md` nativo; Claude le `CLAUDE.md`. Conteudo identico por construcao. Geradores (`project-init`, `brain-map`, `claude-md-generator`, `project-structure-curator`) escrevem SO `AGENTS.md` + garantem o symlink idempotente. Copy-mode fallback (`metadata.yaml#substrate_filename_mode: symlink | copy`) para filesystems sem symlink (alguns Windows/CI). Protocolo canonico em `_core/SUBSTRATE_FILENAME_PROTOCOL.md` (INV-1..6).
- **Hook canonico provider-agnostico + adapters finos por provider.** O hook de reverse-link (`hooks/brain_reverse_link_hook.py`) e unico e nao depende de variavel de provider. Cada provider o invoca pela sua propria mecanica: **Claude Code** via `hooks/hooks.json` (`PostToolUse` + `SessionEnd`); **Codex** (co-primario) via `providers/codex/hooks.json` (`PostToolUse` + `Stop`, schema identico ao Claude) + `codex_hook_adapter.py` (casca fina que normaliza `Stop`->`SessionEnd` e delega ao MESMO `.py` canonico); **OpenCode** via `providers/opencode/plugin/dimmy-dev.ts` (wrap do mesmo `.py` por `tool.execute.after` + `event:session.idle`). Conformance test verificado: arquivo `core/` disparado como Claude e como Codex produz headers byte-identicos.
- **Frontmatter adaptado por provider — "adaptar nao e copiar".** Frontmatter de agente/skill nao e portavel as-is (schemas divergem entre providers): `manifests/frontmatter-transforms.json` declara a tabela canonica por-campo x por-provider (`tools` array->objeto/`permission`; `color` nome->`#RRGGBB`/`brandColor`; `model` bare->`provider/model-id`; etc.) e `manifests/modules.json` lista os 8 modulos canonicos targeting `[claude, opencode, codex]`.
- **Migracao para projetos existentes.** Projetos materializados antes da v1.29.0 (com `CLAUDE.md` reais) convertem via `/migrate-project` (`migrations/v1.28.0-to-v1.29.0.md`): `git mv CLAUDE.md AGENTS.md` + symlink em cada location, com human-gate em duas etapas, dry-run e rollback. **P10 (autoria humana exclusiva)** sobrepoe o default de IA-footer de QUALQUER provider — nenhum `Co-Authored-By` de IA nos tres.
- **Invocacao namespaced no OpenCode/Codex + engine bundlada (v1.29.1+).** Para evitar colisao com outros plugins, as capabilities projetadas para OpenCode e Codex sao **namespaced** com o prefixo `dimmy-dev`: a invocacao muda de `/init` para `/dimmy-dev-init` (e idem para todos os comandos — `/dimmy-dev-model`, `/dimmy-dev-ingest`, etc.), as descricoes ganham prefixo `[dimmy-dev]` e o `.codex/AGENTS.md` agrupa os agentes sob `### dimmy-dev`. **No Claude Code a invocacao permanece `/init`** — o namespacing afeta apenas OpenCode/Codex. O substrato gerado **nao muda** (so as strings de invocacao). A **engine de projecao `global-plugins` 0.8.1 agora vem bundlada no plugin** (`engine/` + `adapters/` + `scripts/`), tornando-o auto-suficiente e portavel — re-projetar nao depende de cache externo. Driver de projecao: `node scripts/project-dimmy.mjs --apply`.

## Pipeline

```
Briefing → Modeling (8 ondas + 2 gates) → SDD → Implementing → Evolving
                                                                    ↕
                                                              (loops aninhados)
```

### Fases

| Fase | O que faz | Agentes |
|------|----------|---------|
| **Briefing** | Captura visao do produto em linguagem natural + Cognitive Harness Designer + System Integration Planes Designer + Security Posture Designer (v1.27.0+) | **7 agentes** (v1.27.0+) |
| **Modeling** | 32 lentes em 8 ondas + 2 decision gates (v1.23.0+ Lente 32 Static Code Quality) + abstraction-foresight + decision-axes-gate + phase-2-orchestrator | **37 agentes** (v1.23.0+) |
| **SDD** | Spec-Driven Development: specs, planos, tasks | 4 agentes |
| **Implementing** | Execucao test-first com ciclo TDD + Eval-Driven Development (EDD) canonico (v1.21.0+) | **6 agentes** (v1.21.0+) |
| **Quality** | Wave Reviewer + Spec Reviewer + QA orchestrator/executor + Portal Reviewer (v1.11.0+) | **5 agentes** (v1.11.0+) |
| **Evolving** | Features, fixes, ajustes com propagacao controlada | 3 agentes |
| **Transversal** | Brain map, CLAUDE.md, Git, gap radar, self-improve, init, migrate-project, project-structure-curator, empirical-bootstrap, strategic-mapper, strategic-definer | **11 agentes** (v1.25.0+) |

### Pipeline de Modelagem

Cada onda e cercada por **Decision Axes Gate (DAG)** antes (trava decisoes dos eixos das lentes) e **Wave Review** depois (revisao semantica consultiva):

```
Onda 0 (Enquadramento):       DAG → Posicionamento → Requisitos → Oportunidades → Wave Review
Onda 1 (Risco):               DAG → Governanca → Privacy → Riscos → Wave Review
  ═══ ARCHITECTURE DECISION GATE (14 camadas de decisao) ═══
Onda 2 (Nucleo Semantico):    DAG → Dominio → Comportamento → Eventos → Wave Review
Onda 3 (Forma Macro):         DAG → Sistemas → Acoplamento → Dados → Times → Wave Review
Onda 4 (Limites e Conexoes):  DAG → Estrutural → Integracoes → Variabilidade → Wave Review
Onda 5 (Superficies):         DAG → Experiencia → Superficies → UI Macro → Componentes → Conteudo → Wave Review
Onda 6 (Motor de Execucao):   DAG → Orquestracao → Harness AI → Observabilidade → Wave Review
Onda 7 (Infraestrutura):      DAG → Plataforma → Release → Custo → Wave Review
  ═══ STACK DECISION GATE ═══
Fase 2 (**15 lentes** contextualizadas em v1.26.0+) + Onda 8: DAG → Testes → Evolucao → Dados Produto → Suporte → **Static Code Quality (v1.23.0+)** → Wave Review
```

## Componentes

| Tipo | Quantidade | Localizacao |
|------|-----------|------------|
| Agentes | **72** (v1.25.0+) | `agents/` — 6 briefing + 37 modeling (32 lentes + abstraction-foresight + decision-axes-gate + gate-architecture + gate-stack + phase-2-orchestrator) + 4 sdd + 6 implementing + 3 evolving + 5 quality (inclui portal-reviewer v1.11.0+) + 11 transversal (brain-map, claude-md-generator, git-ops, gap-radar, self-improve, project-init, migrate-project, project-structure-curator, empirical-bootstrap, strategic-mapper v1.17.0+, strategic-definer v1.17.0+). Recontagem canonica via Glob em v1.25.0 auditoria E2E. |
| Skills | **61** (v1.28.0+) | `skills/` — `/empirical` + `/canonize` v1.13.0+ renomeados em v1.15.0; aliases em portugues `/empirico` + `/canonizar` REMOVIDOS em v1.18.0; `/foresight-presentation` v1.14.0+ skill de referencia interna; `/strategic-map` + `/strategic-def` v1.17.0+ invocaveis + 3 skills doutrinarias internas v1.17.0+ (`strategic-abstraction`, `strategic-mapping-folder-structure`, `strategic-abstraction-audit`); **v1.21.0+ adiciona `/harness` + `/system-planes` (2 invocaveis) + 3 skills protocolares canonicas internas** (`harness-9-dimensions`, `harness-integration-planes`, `agent-evaluation-protocol`); **v1.22.0+ estende `/claude-md` com modos `--check` e `--refresh-canonized`**; **v1.23.0+ adiciona `/quality` (Static Code Quality Report)**; **v1.24.0+ marca as 7 skills protocolares com `non_user_invocable: true` + `protocol_skill_role: internal_canonical_reference` no frontmatter** (deteccao de drift via `plugin-coherence-check`); **v1.25.0+ marca as 50 skills publicas invocaveis com `non_user_invocable: false` + `protocol_skill_role: public_invocable` (marcacao positiva — finding `orphan_skill_marker` derivado)**; **v1.27.0+ adiciona `/security` (1 invocavel) + 1 skill protocolar canonica interna `security-domains`** (Security Posture Designer — 12 Security Domains + threat model + invariantes transversais + OWASP coverage); + 43 anteriores. Recontagem canonica via Glob em v1.25.0 auditoria E2E; **recontagem fisica v1.28.0 (auditoria E2E): 61 dirs = 53 publicas + 8 protocolares — baseline 57 nao contabilizava `/deprecate` + `/lens-evidence-audit` (adicionadas em v1.25.0)**. |
| Schemas | 64 | `schemas/` (inclui `_graph/edge-schema.md` + `_graph/graph-snapshot-schema.md` + `plugin/migration-impact-schema.md` + `gates/branch-gate-mode-schema.md` + `core/empirical-archetype-schema.md` v1.13.0+ — renomeado de `empirico-archetype-schema.md` em v1.15.0 + 3 schemas `strategic-mapping/*` v1.17.0+ + **32 schemas `modeling/per-lens/lens-NN-schema.md`** v1.23.0+) |
| Templates | 20 | `templates/` (13 brain + 3 app + 2 raiz: `core-folder-readme.md` + `project-root-claude-md.md` + 2 v1.17.0+: `strategic-mapping-readme.md` + `strategic-definition.md`). Alem destes, 4 templates internos do plugin em `_core/MODELING_PORTAL/_templates/` (2 moldes canonicos do Portal — taxonomy + axis-cross) e `_core/MODELING_PORTAL/platforms/_templates/` (2 moldes agenticos per-plataforma per-lente — v1.13.0+). Estes 4 NAO sao templates de projeto — sao templates de extensao do Portal canonico. |
| Migrations | **37** (v1.27.0+) | `migrations/` — cadeia versionada v1.2.3 -> v1.27.0. Recontagem canonica via Glob em v1.25.0 auditoria E2E; bumped para 37 em v1.27.0 (Security Posture Designer; Lens 32 Phase 2 integration em v1.26.0). Finding `migration_file_orphan` + `migration_index_orphan` detectados via `/plugin-coherence-check --migration-index-audit`. |
| Core | 23 | `_core/` (inclui `ACTIVE_TRACK_RESOLUTION.md` + `ANCHOR_RESOLUTION_PROTOCOL.md` + `BRAIN_ROOT_RESOLUTION.md` + `COHESIVE_FRAGMENTATION_PROTOCOL.md` + `SESSION_HEARTBEAT_PROTOCOL.md` + `PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` v1.13.0+ + `EMPIRICAL_PROTOCOL.md` v1.13.0+ — renomeado de `EMPIRICO_PROTOCOL.md` em v1.15.0 + `STRATEGIC_MAPPING_PROTOCOL.md` v1.17.0+ + `SUBSTRATE_FILENAME_PROTOCOL.md` v1.29.0+ + outros) |
| Manifests | 2 | `manifests/` **(v1.29.0+)** — `frontmatter-transforms.json` (tabela canonica por-campo x por-provider) + `modules.json` (8 modulos canonicos targeting `[claude, opencode, codex]`) |
| Providers | 3 | `providers/` **(v1.29.0+)** — adapters finos por provider: `opencode/` (`opencode.json` + `plugin/dimmy-dev.ts`) + `codex/` (`plugin.json` + `hooks.json` + `hooks/codex_hook_adapter.py`) + `_shared/`. Claude usa `hooks/hooks.json` na raiz. Hook canonico provider-agnostico em `hooks/brain_reverse_link_hook.py` |

## Skills (Slash Commands)

### Briefing
| Comando | O que faz |
|---------|----------|
| `/ingest` | Ingere conteudo no briefing estruturado. Modo `--from-core` absorve verdade empirica de `core/` (alias canonico v1.13.0+ renomeado em v1.15.0: `/canonize`). **Postura GDD (v1.14.0+):** Glossary-Driven Development — aplica vocabulario canonico como ubiquitous language emergente em negrito |
| `/foresight` | Sugestoes cirurgicas de expansao. **Postura GDD + Schema-First Multi-Lente (v1.14.0+):** cada sugestao em cartao denso schema-first com 2-4 angulos contextuais ao briefing (dominio, ator, fluxo, superficie, risco, oportunidade adjacente, restricao, vocabulario emergente) — baixa verbosidade, forma emergente. Repertorio em `skills/foresight-presentation/` |
| `/radar` | Cobertura do briefing vs ondas |
| `/readiness` | Avalia prontidao para modelagem |
| `/abstraction-foresight` | **(v1.11.0+)** Executa Abstraction Foresight Gate de uma onda — decide quais abstracoes estrategicas serao materializadas antes do DAG da mesma onda travar os eixos das lentes |
| `/abstraction-protocol` | **(v1.10.0+)** Materializa decisoes de abstracao taxonomica em prosa estruturada no briefing — consulta `_core/ABSTRACTION/core/TAXONOMY.md` + camadas + heuristicas |

### Modeling
| Comando | O que faz |
|---------|----------|
| `/dag` | Decision Axes Gate por onda (trava eixos de decisao das lentes) |
| `/model` | Avanca modelagem (lente ou onda) — le `_dag.md` como input |
| `/wave-review` | Revisao semantica de onda completa (consultivo, complementar a gap-radar) |
| `/portal-review` | **(v1.11.0+)** Revisao consultiva do MODELING_PORTAL — audita coerencia entre `taxonomy.md` + `axis-cross.md` de uma lente + DAG |
| `/gate-arch` | Executa Architecture Decision Gate |
| `/gate-stack` | Executa Stack Decision Gate |
| `/phase2` | Executa Fase 2 pos-Stack Gate |

### SDD
| Comando | O que faz |
|---------|----------|
| `/spec` | Gera spec de fatia |
| `/spec-review` | Revisao semantica de spec SDD (consultivo, complementar a gap-radar) |
| `/plan` | Gera plano de implementacao (verifica spec-review) |
| `/task` | Decompoem fatia em tasks (verifica spec-review) |

### Implementing
| Comando | O que faz |
|---------|----------|
| `/implement` | Executa task de implementacao (sugere `/qa feature` ao concluir DoD da fatia) |
| `/review` | Revisa implementacao contra spec |
| `/storybook` | Gera storybook de componentes |
| `/qa` | Ciclo de QA estruturado (4 escopos: `feature`, `regression`, `smoke`, `task`); plano derivado da spec, execucao com evidencias, bugs em `bug-log.md`, relatorio em `reviews/qa/` |

### Evolving
| Comando | O que faz |
|---------|----------|
| `/feature` | Nova feature na pipeline (com evolution branch se exige modelagem) |
| `/fix` | Fix com propagacao ao Brain |
| `/evolve-briefing` | Nova iteracao de briefing (suporta modo branch) |

### Transversal
| Comando | O que faz |
|---------|----------|
| `/init` | Inicializa projeto |
| `/status` | Status do projeto na pipeline (exibe track ativa) |
| `/track` | Exibe ou muda track ativa (trunk ou evolution branch) |
| `/track-cleanup` | Compacta entradas obsoletas em `metadata.tracks.branches` (merged/archived) — read-only ate human-gate (v1.3.0+) |
| `/empirical` | **(v1.13.0+, renomeado em v1.15.0)** Bootstrap de prova empirica em `core/{tema}/` — detecta arquetipo (A-M) a partir da descricao narrativa, propoe estrutura recomendada, cria arquivos com headers canonicos. Modo `--status` lista estado dos artefatos. Detalhes em `_core/EMPIRICAL_PROTOCOL.md`. Alias em portugues `/empirico` (stub de transicao introduzido em v1.15.0) removido em v1.18.0. |
| `/canonize` | **(v1.13.0+, renomeado em v1.15.0)** Canoniza artefato(s) `core/{tema}/` no briefing — alias canonico intuitivo de `/ingest --from-core`. Inclui renomeacao on-canonization se engine canonical foi declarada. Alias em portugues `/canonizar` (stub de transicao introduzido em v1.15.0) removido em v1.18.0. |
| `/quality` | **(v1.23.0+)** Static Code Quality Report — gera relatorio de qualidade estatica do projeto contra os thresholds modelados na Lente 32. Roda ferramenta configurada (SonarQube/CodeClimate/Qodana/linters), reporta findings + hotspots + tendencia, persiste snapshot em `{slug}-brain/operational/quality-reports/{timestamp}.yaml`. Modos: padrao (relatorio completo), `--scope=<subsystem>` (filtrar), `--baseline` (registrar snapshot inicial), `--ci-gate` (modo CI com exit code). Skill paralela a `/qa` (planos de teste dinamicos) e `/review` (revisao implementacao). Pre-condicao: Lente 32 modelada com `static_analysis_tool != none`. |
| `/harness` | **(v1.21.0+)** Cognitive Harness Designer — materializa em `core/harness/` as 9 Harness Dimensions canonicas (Identity, Context, Memory, Skills, Protocols, Communication, Permission, Control, Observability) em torno de cada agente IA do projeto. Modos `list` (apenas inventario), `enrich` (foresight cirurgico + anti-padroes), `enrich --agent=<id>` (seletivo), `refresh` (idempotente). Le skill protocolar `harness-9-dimensions`. NUNCA escreve system prompts na integra — declara diretrizes ricas para destrinchamento na Lente 21. Sistematizacao Preview com human-gate. Canonizavel via `/canonize core/harness/`. |
| `/system-planes` | **(v1.21.0+)** System Integration Planes Designer — materializa em `core/system-planes/` os 14 Integration Planes canonicos (Channel, Edge, Durable Workflow, Pre-Processing, Identity Tenancy, Context Assembly, Reasoning, Action, HITL, Observability, Outbound, Operations, Persistence, Cross-Cutting) que o projeto efetivamente toca. Modos `list`, `enrich`, `enrich --plane=<id>`, `refresh`. Stack-aware: mapeia tecnologias do briefing (Kestra, LangChain, Postgres, Twilio) para planes correspondentes. Inclui matriz Plane x Harness Dimension, failure modes, anti-padroes cross-plane (lethal trifecta etc.). Canonizavel via `/canonize core/system-planes/`. |
| `/security` | **(v1.27.0+)** Security Posture Designer — materializa em `core/security/` os 12 Security Domains canonicos (applicability-gated) + threat model (STRIDE) + invariantes transversais + cobertura OWASP Web/API/LLM, com postura **senior cybersecurity foresight analyst**. Le o briefing + todo `core/` (incl. `core/harness/` + `core/system-planes/` como insumos). Modos `list`, `enrich`, `enrich --domain=<id>`, `refresh`. Cada medida densa marcada `[declarado|foresight, P0/P1/P2]`. Posicao canonica: apos `/harness` + `/system-planes`, antes de `/readiness`. Le skill protocolar `security-domains`. Canonizavel via `/canonize core/security/` — Lente 16 Risks consome obrigatoriamente; doutrina foresight-gap-nao-silenciado. Aplica-se a qualquer arquetipo de projeto. |
| `/strategic-map` | **(v1.17.0+; path canonico atualizado em v1.19.0+ e v1.20.0+; doutrina retificada em v1.24.0+)** Cria Strategic Mapping em `_strategic/{slug}/` sibling de `core/` no repo root — estrutura tripartite canonica: README.md + subpastas tematicas + `_definitions/` (reservada). **Princpio canonico (v1.24.0+):** SM e **camada paralela transversal agnostica ao projeto** — NUNCA canonizada, NUNCA mapeada no Brain, NUNCA entra na pipeline canonica, NUNCA em radar de gaps, NUNCA afeta versionamento. Os 5 invariantes da agnose ao projeto sao inviolaveis. Capacidade opt-in para extrair conhecimento estrategico que nasceu no projeto para uso externo em outros contextos (positioning landscape, segmentation matrix, stack options, compliance map). Agente `strategic-mapper` consulta briefing + aplica 4 invariantes da abstracao + heuristica de densidade <8/8-20/>20kB + auditor agnostico interno. Slugs `_definitions` e `_strategic` bloqueados como argumento. Detalhes em `_core/STRATEGIC_MAPPING_PROTOCOL.md` v2.0.0+. |
| `/strategic-def` | **(v1.17.0+; path canonico atualizado em v1.19.0+ e v1.20.0+)** Cria/atualiza definicao em `_strategic/{slug-mapping}/_definitions/{termo}.md` sibling de `core/` — agente `strategic-definer` consulta glossario canonico do plugin + taxonomia de abstracao + briefing + outras definicoes do mapping. Densidade canonica 1-3 paragrafos. Atualizacao automatica do README do mapping (secao "Definicoes ancoradas"). Idempotente. |
| `/sync` | Sincroniza Brain ↔ App |
| `/commit` | Commit com human-gate |
| `/push` | Push com human-gate |
| `/pr` | Cria PR com human-gate |
| `/repo-config` | Configura `metadata.yaml#repositories.{app,brain}` — remotos git consumidos por `/commit`, `/push`, `/pr` (v1.3.0+) |
| `/quality-thresholds` | Configura `metadata.yaml#quality_thresholds` — overrides locais para escalada de findings em revisores; valida `0 < high < critical` (v1.3.0+) |
| `/migrate-project` | Migracao entre versoes do plugin para projetos materializados — detecta cadeia pendente, aplica com human-gate em duas etapas (v1.3.0+) |
| `/claude-md` | Regenera CLAUDE.md de subpasta |
| `/brain-map` | Regenera mapa do Brain + grafo materializado (`_graph/edges.yaml` + `index.yaml`); modos: `rebuild` (default), `check` (dry-run), `reverse-link-only` |
| `/brain-query` | Consulta estruturada ao grafo (read-only, 17 query-types: `consumers`, `sources`, `broken`, `stale`, `orphans`, `invalidates`, `invalidations`, `tested-by`, `covers`, `shadowed`, `by-type`, `chronic-drift`, `derived-from`, `node`, `renames`, `cohesive` (P19), `siblings` (P19)) |
| `/brain-graph-export` | Exporta o grafo para Graphviz DOT ou Mermaid com filtros (`--phase`, `--edge-type`, `--track`, `--root`, `--depth`, `--status`); read-only, escreve em `_graph/exports/` |
| `/brain-trend` | Analise temporal de tendencia do grafo (read-only): velocidade de drift, edges cronicos, hot-spots por fase/node, transicoes recentes; usa `metadata.stale_history` cumulativa + `_graph/history/` |

### Plugin
| Comando | O que faz |
|---------|----------|
| `/self-improve` | Auto-melhoria do plugin (com etapa 2.5 v1.3.0+ que gera `migrations/v{from}-to-v{to}.md` quando mudanca afeta projetos materializados) |
| `/plugin-coherence-check` | Verificacao de coerencia: documental (_core ↔ PLUGIN_BRIEFING) + estrutural (referencias entre agentes, skills, schemas, templates, migrations); modos `--strict`, `--summary`, `--structural`, `--full` |
| `/plugin-status` | Versao e estado do plugin |

## Instalacao

Cada provider tem seu **dotfolder projetado** ja versionado no repo (`.codex/`, `.opencode/`) — artefato real e pronto para uso, regenerado por re-projecao (`node scripts/project-dimmy.mjs --apply`), nunca editado a mao. O **substrato gerado** (Brain, App, `core/`, `_strategic/`) e identico nos tres providers: um projeto iniciado em qualquer um continua nos outros sem reconversao. Escolha seu provider abaixo.

> **Invocacao namespaced (v1.29.1+):** no **OpenCode** e no **Codex** os comandos sao prefixados — `/dimmy-dev-init`, `/dimmy-dev-ingest`, `/dimmy-dev-model`, etc. No **Claude Code** a invocacao permanece sem prefixo (`/init`, `/ingest`, `/model`). Os exemplos da secao "Primeiros passos" usam a forma do Claude Code.

### Claude Code

Claude Code carrega o plugin direto da pasta clonada — sem build, sem copia:

```bash
git clone https://github.com/tarsaparajo/dimmy-dev
claude --plugin-dir dimmy-dev
```

> A flag `--plugin-dir` aponta o Claude Code para a raiz do repo; os comandos `/plugin` sao exclusivos do Claude Code. O hook canonico (`hooks/hooks.json` + `hooks/brain_reverse_link_hook.py`) e ativado automaticamente.

### Codex

Codex nao tem marketplace para este plugin: clone o repo, **gere o dotfolder** `.codex/` (e regeneravel — fica fora do versionamento) e funda-o no seu `~/.codex/` existente (engine 0.8.1 bundlada — merge sem aninhar):

```bash
git clone https://github.com/tarsaparajo/dimmy-dev
cd dimmy-dev
node scripts/project-dimmy.mjs --apply   # gera .codex/ (e .opencode/) a partir do canonico
mkdir -p ~/.codex
cp -R .codex/. ~/.codex/
```

> **Por que gerar antes do `cp`:** `.codex/` e `.opencode/` sao **projecoes regeneraveis** (gitignored) — um `git clone` pode nao traze-las. `node scripts/project-dimmy.mjs --apply` as materializa a partir da fonte canonica (`agents/`, `skills/`, `_core/`, `manifests/`) pela engine bundlada. Sem esse passo o `cp` pode copiar nada.
>
> Note o `/.` final — ele funde o **conteudo** de `.codex/` no `~/.codex/` ja existente, sem criar `~/.codex/.codex/`. O Codex descobre os agentes (`config.toml` `[agents.<name>]` + indice em `AGENTS.md`), skills (`skills/`) e hooks (`hooks.json` na raiz `PostToolUse`/`Stop` -> `_dimmy-dev/hooks/codex_hook_adapter.py`) automaticamente. Adapter fino canonico em `providers/codex/`.
>
> **Namespacing — bundle privado `_dimmy-dev/` (v1.30.0+).** A infra nao-padrao do plugin (que o Codex nao descobre nativamente — `_core/`, `schemas/`, `templates/`, `migrations/`, scripts de `hooks/`, `_knowledge/`, `plugin.json`) vive em `~/.codex/_dimmy-dev/`, nao solta na raiz, para nao colidir com outros plugins no mesmo `~/.codex/`. **O `hooks.json` permanece na raiz** (`~/.codex/hooks.json`) — o Codex o auto-varre em path fixo — e aponta para `$HOME/.codex/_dimmy-dev/hooks/codex_hook_adapter.py`. **Upgrade de <=v1.29.x:** apos recopiar, remova os dirs soltos legados `rm -rf ~/.codex/{_core,schemas,templates,migrations,hooks,plugin.json}` (NAO remova `~/.codex/hooks.json`) e **re-rode `/hooks`** (o command path mudou — o trust e por hash). Ver `migrations/v1.29.4-to-v1.30.0.md`.
>
> **Trust do hook (v1.29.2+ — obrigatorio).** O hook do Codex e *non-managed* (instalado pelo usuario, nao por um plugin gerenciado): o Codex o carrega mas **so o executa apos voce confia-lo uma vez** via `/hooks` dentro do Codex (em CI/headless use `--dangerously-bypass-hook-trust`). Editar o `hooks.json` depois revoga o trust (e por hash) — re-confie via `/hooks`. Sem esse passo o reverse-link/heartbeat nao roda (mas o substrato gravado pelos agentes permanece intacto — o hook e detectivo, nao bloqueante).
>
> **Skills (nota de versao do Codex).** O `cp` acima coloca as skills em `~/.codex/skills/`. Versoes recentes do Codex podem varrer skills de `~/.agents/skills/` em vez de `~/.codex/skills/`. Se as skills nao aparecerem (`/skills`), espelhe-as: `mkdir -p ~/.agents/skills && cp -R ~/.codex/skills/. ~/.agents/skills/`. O smoke test (digite `/` e procure por `/dimmy-dev-*`) confirma qual caminho a sua versao usa.

### OpenCode

OpenCode tambem nao tem marketplace: clone, **gere o dotfolder** `.opencode/` (regeneravel — fica fora do versionamento) e funda-o no seu `~/.config/opencode/` (note: `~/.config/opencode`, nao `~/.opencode/`):

```bash
git clone https://github.com/tarsaparajo/dimmy-dev
cd dimmy-dev
node scripts/project-dimmy.mjs --apply   # gera .opencode/ (e .codex/) a partir do canonico
mkdir -p ~/.config/opencode
cp -R .opencode/. ~/.config/opencode/
```

> **Gere antes do `cp`:** `.opencode/` e uma projecao regeneravel (gitignored) — gere-a com `node scripts/project-dimmy.mjs --apply` a partir do canonico antes de copiar. **Sem passo de build (v1.29.2+).** O OpenCode carrega o plugin TS direto de `plugins/dimmy-dev.ts` (pasta PLURAL que o OpenCode varre) e roda `bun install` para a dependencia declarada em `.opencode/package.json` (`@opencode-ai/plugin`) no startup — nao ha `dist/` no modelo do OpenCode. O hook Python canonico e envolvido pelo plugin TS via `tool.execute.after` + `event:session.idle` (paridade `PostToolUse`/`SessionEnd`). O OpenCode descobre: **instrucoes** em `AGENTS.md` (doutrina canonica completa, byte-identica ao que o Claude le; `CLAUDE.md` e symlink), **comandos** em `commands/dimmy-dev-*.md` (palette `/`), **agentes** em `agents/`. Config + permissoes em `opencode.json`.
>
> **Por que o repo "clonado mas nao instalado" antes da v1.29.2:** o dotfolder projetado nao seguia o layout que o OpenCode varre — faltava `AGENTS.md`, os comandos estavam em `skills/` (em vez de `commands/`), o plugin em `plugin/` (singular, nao varrido) e um build placeholder gerava um `dist/` vazio que o OpenCode nem lia. A v1.29.2 alinha cada saida ao discovery real do OpenCode.
>
> **Troubleshooting — `Configuration is invalid ... Unrecognized key: //` (corrigido em v1.29.3):** o `opencode.json` da v1.29.2 carregava uma chave `"//"` (comentario) que o schema strict do OpenCode rejeita, derrubando o load. Se voce instalou a v1.29.2, atualize o repo (`git pull`), **regenere e recopie**: `node scripts/project-dimmy.mjs --apply && cp -R .opencode/. ~/.config/opencode/` — o `opencode.json` novo nao tem mais a chave.
>
> **Namespacing — bundle privado `_dimmy-dev/` (v1.30.0+).** A infra nao-padrao do plugin (que o OpenCode nao varre — `_core/`, `schemas/`, `templates/`, `migrations/`, scripts de `hooks/`, `_knowledge/`) vive em `~/.config/opencode/_dimmy-dev/`, nao solta na raiz, para nao colidir com outros plugins no mesmo `~/.config/opencode/`. As superficies STANDARD (`agents/`, `commands/`, `plugins/`, `AGENTS.md`, `CLAUDE.md`, `opencode.json`, `package.json`) ficam na raiz. O `plugins/dimmy-dev.ts` resolve o hook canonico no bundle (`../_dimmy-dev/hooks/`). **Upgrade de <=v1.29.x:** apos recopiar, remova os dirs soltos legados `rm -rf ~/.config/opencode/{_core,schemas,templates,migrations,hooks}`. Ver `migrations/v1.29.4-to-v1.30.0.md`.

### Re-projetar os dotfolders

Os dotfolders `.codex/` e `.opencode/` sao **gerados** a partir da fonte canonica (`agents/`, `skills/`, `schemas/`, `_core/`, `manifests/`) pela engine bundlada. Para regenera-los apos qualquer mudanca na fonte:

```bash
node scripts/project-dimmy.mjs --apply
```

> A engine `global-plugins` 0.8.1 vem bundlada (`engine/` + `adapters/` + `scripts/`), tornando o plugin auto-suficiente e portavel — re-projetar nao depende de cache externo. Transformacao de frontmatter por-campo x por-provider em `manifests/frontmatter-transforms.json`; modulos canonicos em `manifests/modules.json`.

## Primeiros passos

> No OpenCode/Codex, prefixe os comandos com `dimmy-dev-` (ex.: `/dimmy-dev-init`). No Claude Code, use a forma abaixo.

1. Inicialize um projeto:
   ```
   /init
   ```

2. Ingira o briefing:
   ```
   /ingest [descricao do seu produto]
   ```

3. Verifique readiness:
   ```
   /readiness
   ```

4. Comece a modelar:
   ```
   /model onda 0
   ```

## Estrutura de Projeto Gerada

```
{pasta-do-projeto}/
├── CLAUDE.md                       # v1.8.0+: mapa raiz do projeto (gerado por /init)
├── metadata.yaml                   # Metadados do projeto (vive em {slug}-brain/)
├── {slug}-app/                     # Codigo fonte
│   └── (subpastas com CLAUDE.md contextual)
├── {slug}-brain/                   # Fonte da verdade documental canonica (Brain)
│   ├── CLAUDE.md                   # Mapa do Brain
│   ├── metadata.yaml               # slugs, repos, active_track, product_locales, applications, core_drift_thresholds (v1.8.0+ opcional)
│   ├── briefing/                    # Briefing estruturado
│   │   ├── briefing.md              # Trunk (imutavel apos congelamento). v1.7.0+: briefing-consolidated.md descontinuado.
│   │   └── branches/                # Evolution branches (briefing escopado + manifesto)
│   │       └── {NNN}-{slug}/        # v1.7.0+ pasta numerada cronologicamente (ver _core/BRANCH_FOLDER_NAMING.md)
│   ├── modeling/                    # Modelagens das 32 lentes (wave-0/ a wave-8/ + phase-2/) — v1.23.0+ Lente 32 Static Code Quality
│   │   └── branches/{NNN}-{slug}/   # Pista paralela esparsa de modelagem da branch (v0.4.0; v1.7.0+ numerada)
│   ├── gates/                       # ADRs dos decision gates
│   │   ├── architecture/
│   │   ├── stack/
│   │   └── branches/{NNN}-{slug}/   # Gates da branch — modo extend/reopen (v0.4.0; v1.7.0+ numerada)
│   ├── reviews/                     # Relatorios de wave-review e spec-review
│   │   ├── wave-N/                  # trunk
│   │   ├── spec-review/             # trunk
│   │   └── branches/{NNN}-{slug}/   # Reviews da branch (v0.4.0; v1.7.0+ numerada)
│   ├── sdd/                         # Spec-Driven Development
│   │   ├── deliveries/              # Specs de fatias
│   │   ├── plans/                   # Planos de implementacao
│   │   ├── tasks/                   # Tasks de implementacao
│   │   └── branches/{NNN}-{slug}/   # SDD da branch (v0.4.0; v1.7.0+ numerada)
│   ├── specs/                       # Specs executaveis
│   │   └── branches/{NNN}-{slug}/   # Specs da branch (v0.4.0; v1.7.0+ numerada)
│   ├── evolution/
│   │   └── bug-log.md               # Log estruturado de bugs
│   ├── roadmap/                     # Roadmap do projeto
│   ├── operational/logs/            # Logs operacionais
│   └── _graph/                      # Grafo materializado (edges.yaml + index.yaml + history/)
└── core/                            # v1.8.0+: Verdade empirica complementar ao Brain
    ├── README.md                    # Convencao da pasta (gerado por /init)
    └── {tema-empirico}/             # Empirical Canonical em core/ — mockups, relatorios, decision logs
        └── *.md                     # Cada arquivo ganha header canonico automaticamente (hook v1.8.0+)
└── _strategic/                      # v1.20.0+: pasta agregadora canonica de SMs sibling de core/ (lazy)
    └── {slug-mapping}/              # SM em estrutura tripartite (README + temas + _definitions/)
```

**Pasta `core/` (v1.8.0+):** verdade empirica complementar ao Brain. Cada arquivo `.md` sob `core/{tema}/` recebe automaticamente um header canonico (9 campos) injetado pelo hook PostToolUse — `core_artifact_id`, `core_kind`, `created_at`, `last_updated_at`, `briefing_version_at_creation`, `briefing_version_at_last_update`, `pointed_from_briefing`, `pointed_from_anchors[]`, `canonical_topic`. Quando o briefing aponta para `core/` via `/ingest --from-core`, materializa edges `empirical_anchor` no grafo. Drift entre briefing e core/ e detectado por `/radar` (finding `core_drift`). Detalhes em `_core/CORE_FOLDER_PROTOCOL.md`.

**Strategic Mapping em `_strategic/` sibling de `core/` (v1.20.0+, doutrina retificada em v1.24.0+):** Strategic Mappings (SMs) vivem em `{repo-root}/_strategic/<slug-mapping>/` sibling de `core/` no repo root. Pasta agregadora `_strategic/` materializada lazy na primeira invocacao de `/strategic-map` ou `/strategic-def`. **Princípio canonico (v1.24.0+):** SM e **camada paralela transversal agnostica ao projeto**. Conteudo de `_strategic/` nasce no projeto mas e destilado para uso externo em outros contextos, outros projetos, outras finalidades — completamente fora do escopo do projeto onde nasceu. **Os 5 invariantes da agnose ao projeto (inviolaveis):** (1) NUNCA canonizado via `/canonize`, (2) NUNCA mapeado no Brain (brain-map exclui `_strategic/**`), (3) NUNCA entra na pipeline canonica (lentes/SDD/impl nao consultam), (4) NUNCA em radar de gaps (radar/readiness/sync/status excluem explicitamente), (5) NUNCA afeta versionamento (mudancas em `_strategic/` nao bumpam briefing nem geram bug-log). Hook PostToolUse e excecao operacional puramente ergonomica — injeta header marcador sem efeitos colaterais. Trajetoria historica: v1.17-v1.18 SMs em `core/<slug>/`; v1.19 em subpasta `core/_strategic/<slug>/`; v1.20.0+ sibling de `core/`; **v1.24.0+ doutrina retificada removendo qualquer mencao a canonizacao via `/canonize`**. Slug `_strategic` reservado.

**Single-repo canonico (v1.9.0+):** o `{repo-root}/` (raiz do projeto, contendo `{slug}-brain/`, `{slug}-app/`, `core/`) e **um unico repositorio git** declarado em `metadata.yaml#repositories.project`. Anterior a v1.9.0 o plugin canonizava 2 repos separados (`repositories.app` + `repositories.brain`) — consolidado em v1.9.0 via `migrations/v1.8.1-to-v1.9.0.md`. **Committer canonico v1.9.0+:** antes de cada commit, `git-ops` sincroniza `git config user.*` local com `metadata.yaml#git_author` (substitui heranca de `git config global`).

**CLAUDE.md raiz vivo (v1.9.0+):** o `{repo-root}/CLAUDE.md` e mantido vivo pelo agente `project-structure-curator`, invocado como sub-passo final do `/brain-map rebuild`. Curator e **token-efficient** (read-from-snapshot-only — consome ~3 reads, ~100kB por disparo) e atualiza: versao do plugin/briefing, "Estrutura do Projeto" refletindo o estado materializado, "Pasta `core/` — Apontamentos Vivos" com artefatos apontados pelo briefing. Operador nao edita manualmente — automatizado.

## Principios Arquiteturais

- **Schema-driven:** Todo output segue schemas estruturados.
- **Spec-driven:** Codigo e implementado sob contrato de spec.
- **Feedforward + Feedback:** Cada fase alimenta a seguinte e pode devolver a anterior.
- **Human-gate:** Toda decisao estrategica requer confirmacao humana.
- **Test-first:** Testes antes do codigo, sempre.
- **Brain como fonte da verdade:** Documentacao documental pareada com codigo.
- **Evolution Branches:** Demandas que exigem modelagem sao isoladas em branches com briefing escopado. Trunk imutavel apos congelamento. Propagacao ao briefing consolidado (nunca ao trunk) com human-gate por secao (append/extend/replace).
- **Gates imutaveis:** ADRs originais congelam apos pipeline. Branches produzem ADRs proprios. Modo `extend` (preferido) adiciona decisoes; modo `reopen` (excepcional) invalida existentes com human-gate em duas etapas.
- **Active Track Gating:** Toda leitura/escrita no Brain resolve `metadata.yaml#active_track` antes. Single source of truth para resolucao de paths — elimina risco de comandos sobrescreverem branch errada quando ha branches paralelas. Mudanca de track via `/track` com human-gate.
- **DAG por onda:** Eixos de decisao das lentes nao sao decididos dentro da modelagem — sao decididos no Decision Axes Gate (DAG) antes de cada onda. Lentes leem `_dag.md` como input estruturado e modelam dentro do escopo.
- **Wave Review consultivo:** Apos cada onda, revisao semantica complementar ao gap-radar (estrutural). Bloqueia avanco em achados `critical` com opcao de override registrado.
- **Spec Review consultivo (v0.4.0):** Apos `delivery-cut` ou `slice-spec`, revisao semantica que detecta coverage gaps, incoerencias internas, modeling drift, divergencias canonicas e — em branches — `branch_intent_drift` (spec que toca `out_of_scope` ou contradiz `purpose` declarado). Bloqueia `/plan`/`/task`/`/implement` em `critical` com opcao de override.
- **Branch Intent declarado (v0.4.0):** Toda branch declara `purpose` (extend/adjust/replace/correct_propagated), `scope_statement` e `out_of_scope` em `branch-manifest.md#intent`. Esse contrato e consumido pelos revisores para detectar drift.
- **Documentacao obrigatoria:** Toda alteracao no plugin atualiza CHANGELOG.md, README.md, GUIDE.md, CLAUDE.md e `_core/` conforme necessidade. Mudanca sem atualizacao e incompleta.
- **Quatro Principios Inviolaveis canonicos do grafo (P16–P19):** **P16 Graph-first universal** — todos os agentes consultam `_graph/edges.yaml` + `_graph/index.yaml` antes de varrer filesystem; snapshot defasado pausa a operacao. **P17 Substrato divisivel <= 20k tokens** — limite operacional pratico em substratos do Brain; eixos canonicos de split (`clients`, `applications`, `phases`, `parts`); Phase 2 sempre em arquivo separado. **P18 Particao por aplicacao e cliente em trunk e branches** — lentes Grupo B/C fragmentam por aplicacao quando `metadata.yaml#applications` declara mais de uma; branches declaram `intent.applications_in_scope`; specs/codigo que tocam aplicacao fora do escopo geram finding `application_scope_drift`. **P19 Gramatica de fragmentacao coesa** — naming canonico `{nome-base}.md` (indice) + `{nome-base}/{eixo}/{discriminador}.md` (parts); frontmatter contratual `parent`/`split_axis`/`must_read_together_with[]`; EdgeType `sibling_of`; bloco `cohesive_sets` no graph snapshot; finding `partial_substrate_read` em reviewers. Detalhamento canonico em `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`.
- **Grafo materializado do Brain:** Toda relacao entre artefatos (`sources[]`, `consumers[]`, `manual_edges[]`, `anchor_refs[]`) e materializada por `brain-map` em `{slug}-brain/_graph/edges.yaml` + `index.yaml`. Status de cada edge (`valid`/`stale`/`broken`) computado a cada rebuild. Skills consumidoras (`/wave-review`, `/spec-review`, `/plan`, `/task`, `/implement`) exigem snapshot fresh via `/brain-map check`; ancoras `broken` bloqueiam, `stale` viram `modeling_drift`. Detalhamento canonico em `_core/ANCHOR_RESOLUTION_PROTOCOL.md`.
- **Protocolos canonicos centralizados:** `_core/ACTIVE_TRACK_RESOLUTION.md` (resolucao de track ativa por tipo de agente — write-enabled/read-only/canonical mutator/canonical setter — com auto-migracao); `_core/ANCHOR_RESOLUTION_PROTOCOL.md` (formato path-ancora unificado, fallback esparso branch->trunk, EdgeType derivado, casos de borda); `_core/BRAIN_ROOT_RESOLUTION.md` (caminho rapido `{slug}-brain/` + ancestor walk para Brain custom em ate 6 niveis); `_core/SESSION_HEARTBEAT_PROTOCOL.md` (deteccao de sessao concorrente via `_graph/.session-heartbeat.yaml`); `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` (P19).
- **Vocabulario unico de EdgeType:** `schemas/_graph/edge-schema.md` Secao "Catalogo de Tipos" e fonte unica para todos os valores aceitos em `manual_edges[].type`.
- **Override TTL de 14 dias:** findings critical em wave-review/spec-review aceitam override explicito com `expires_at = at + 14 dias`. Renovacao via `extends_override: true` (max 3). Agregacao em `metadata.yaml#pending_overrides[]`. `/status` e `/sync` alertam <3 dias da expiracao. `impl-executor` Step 0 e `impl-reviewer` Step 0 validam TTL antes de iniciar/auditar entrega — overrides expirados durante o ciclo bloqueiam ou ficam registrados como divergencia.
- **Architecture e Stack Gate respeitam wave-review (v1.6.1):** ambos os gates tem Step 0 bloqueante que valida existencia, frescor e findings critical resolvidos do `reviews/wave-{N}/_review.md` da onda anterior antes de prosseguir. Reaproveita TTL chain enforcement.
- **Single Source of Truth `_core/` ↔ CLAUDE.md:** `CLAUDE.md` do plugin e espelho operacional do `_core/`. Conteudo conceitual canonico (principios, arquitetura, convencoes, fases, gates) tem fonte canonica em `_core/`. `plugin-coherence-check --full` audita drift substantivo (categoria L) com finding `core_claude_md_drift`.
- **Cadeia de migracoes continua:** Toda transicao MAJOR.MINOR.PATCH tem entrada em `migrations/`. Releases plugin-internas (sem mutacao obrigatoria em projetos materializados) geram migracao bump-only com `triggers: [chain_continuity_bump]` para preservar continuidade. `plugin-coherence-check` Categoria K detecta `chain_continuity_break` severidade critical.
- **Glossario Taxonomico Canonico (v1.7.0):** `_core/PRODUCT_TAXONOMY_GLOSSARY.md` define vocabulario macro do briefing em 6 blocos (Intent, Commercial, Tenancy, Domain, Scope, Execution) com Dimensao Transversal (UI/admin/users/notificacao/webhook/API externa) para Module/Service/Engine/Subsystem. `briefing-ingest` aplica termos canonicos em prosa narrativa do operador; `briefing-foresight` detecta lacunas transversais.
- **Sistematizacao Preview com human-gate (v1.7.0):** `briefing-ingest` Passo 4.5 devolve sistematizacao em prosa estruturada por bloco taxonomico antes de gravar — operador aprova/ajusta/rejeita. Sem aprovacao explicita, agente nao grava.
- **Timestamp Protocol canonico (v1.7.0):** `_core/TIMESTAMP_PROTOCOL.md` + helper `hooks/get_timestamp.py` (UTC com precisao de segundos, derivado do relogio local da maquina). Aplicacao default em todos agentes write-enabled — uma chamada por invocacao, reutilizar valor para toda a rodada. `plugin-coherence-check` Categoria N detecta `timestamp_protocol_drift`.
- **Branches numeradas cronologicamente (v1.7.0):** `_core/BRANCH_FOLDER_NAMING.md` declara pastas `branches/{NNN}-{slug}/` em todas as fases (NNN = indice zero-padded, auto-atribuido por `/track`). O `branch_slug` canonico (sem prefixo) permanece como identidade em manifestos/anchors/grafo. Preserva ordem cronologica visivel no filesystem.
- **`briefing-consolidated.md` descontinuado (v1.7.0):** branches consultam o trunk diretamente via `/brain-query cohesive cs-briefing-{slug}` quando fragmentado, ou leitura direta quando monolito. `plugin-coherence-check` Categoria M detecta `deprecated_consolidated_present` em projetos materializados.
- **MODELING_PORTAL canonico (v1.13.0+, estendido em v1.23.0):** fonte canonica de modelagem das **32 lentes** vive em `_core/MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md` (**64 arquivos ricos**, ~46-50kB cada). Cada lente tem `taxonomy.md` (termos canonicos em ingles + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes) e `axis-cross.md` (eixos + 7 arquetipos canonicos A-G + regras invalidas R1-RN). Substrato legado `_core/MODELING_FRAMEWORK.md` foi **DEPRECATED em v1.13.0** (sunset v2.0.0) — preservado para referencia historica. Eixos sincronizados bidirecionalmente com `_core/DECISION_AXES_BY_LENS.md` via `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md`. **Normalizacao estrutural (v1.13.0+):** todas as 32 lentes seguem o **Padrao A canonico** com duas tabelas explicitas (`## Eixos de decisao (cross-reference)` para eixos originais do framework + `## Eixos novos v1.13.0+` para eixos adicionados em v1.13.0). **Lente 32 Static Code Quality (v1.23.0+)** nasce ja em Padrao A canonico com Portal completo.
- **Refinamento per-plataforma agentico (v1.13.0+):** o Portal traz **doutrina agnostica** no `core/`; refinamentos especificos por plataforma (mobile-native, browser-extension, desktop-native, etc.) sao **gerados on-demand pelos agentes de lente no Brain de cada projeto** — em `{slug}-brain/modeling/wave-N/lens-NN-{slug}/platforms/{plataforma}/{taxonomy,axis-cross}.md`. Densidade-alvo dos deltas: **15-20kB** (enxutos e densos, sem duplicar core). Os 2 templates moldes vivem em `_core/MODELING_PORTAL/platforms/_templates/`. O plugin **nao mantem** arquivos pre-feitos em `MODELING_PORTAL/platforms/{plataforma}/lens-NN/` — pasta permanece vazia por design.
- **Empirical canonico via comandos `/empirical` e `/canonize` (v1.13.0+, renomeados em v1.15.0):** operador descreve narrativamente uma prova empirica (`/empirical vou testar raspagem do linkedin`) e o plugin **detecta arquetipo** (13 canonicos A-M cobrindo Raspagem, Browser, API/MCP, Processamento, UX, AI/LLM, Infra, Pagamentos, Mensageria, Auth, Realtime, Geracao de conteudo, Freeform), **sugere estrutura** recomendada em `core/{tema}/`, cria arquivos com headers canonicos. Estado inicial **pre-canonical** sem pressao de tempo. Quando validado, operador roda `/canonize {tema}` para apontar no briefing. Inclui **renomeacao on-canonization** quando engine canonical foi declarada no briefing. Reduz carga cognitiva sem forcar template rigido. Detalhes em `_core/EMPIRICAL_PROTOCOL.md` + `_core/CORE_FOLDER_PROTOCOL.md`.
- **Convencao de Idioma do Plugin (Nivel 1) reforcada em v1.15.0:** identificadores tecnicos (skills, agentes, schemas, protocolos, campos de metadata, findings de auditoria) em ingles. Renomeacoes canonicas em v1.15.0: `skills/empirico/` → `skills/empirical/`, `skills/canonizar/` → `skills/canonize/`, `agents/transversal/empirico-bootstrap.md` → `empirical-bootstrap.md`, `_core/EMPIRICO_PROTOCOL.md` → `EMPIRICAL_PROTOCOL.md`, `schemas/core/empirico-archetype-schema.md` → `empirical-archetype-schema.md`, findings `empirico_*` → `empirical_*`, campo `metadata.yaml#empirico_custom_archetypes` → `empirical_custom_archetypes`. Aliases de transicao em portugues (`skills/empirico/`, `skills/canonizar/`) introduzidos em v1.15.0 como stubs **removidos definitivamente em v1.18.0** — `/empirical` e `/canonize` sao os unicos comandos canonicos. Campo legado `empirico_custom_archetypes` continua sendo lido como fallback para compatibilidade com metadata.yaml antigo. Convencao declarada em `_core/PLUGIN_BRIEFING/parts/01-fundacao.md`.
- **Glossary-Driven Development (GDD) nas capacidades de briefing (v1.14.0+):** `briefing-ingest` e `briefing-foresight` operam em postura canonica **Glossary-Driven Development** — reconhecem, aplicam e reusam vocabulario canonico (do `_core/PRODUCT_TAXONOMY_GLOSSARY.md` + `_core/ABSTRACTION/core/TAXONOMY.md`) como **ubiquitous language emergente** do projeto, em negrito na prosa, consistentemente entre iteracoes. Nomes ubiquos sugeridos para bounded contexts, engines, services e modules emergem na captura e sao reutilizados nas sugestoes do foresight. GDD nomeia caracteristica ja praticada — sem alterar fluxo, schemas ou comportamento.
- **Postura Schema-First Multi-Lente do `briefing-foresight` (v1.14.0+):** cada sugestao do foresight e apresentada em **cartao denso schema-first** com 4 invariantes inviolaveis: campos rotulados (nao paragrafos); baixa verbosidade tecnica; **2-4 angulos multi-lente contextuais** ao briefing atual (dominio, ator, fluxo, superficie, risco, oportunidade adjacente, restricao, vocabulario emergente — descobertos no briefing, nao prescritos por checklist); forma emergente sob medida (skill de referencia `foresight-presentation/` traz 3 cartoes arquetipicos como repertorio de forma — copia literal e anti-padrao). A estrutura YAML interna do passo 3 do foresight permanece como lastro programatico; apresentacao humana segue a forma compacta. Detalhes em `agents/briefing/briefing-foresight.md` + `skills/foresight-presentation/SKILL.md`.
- **Sincronia Bidirecional Total DAG ↔ Portal axis-cross (v1.16.0+, estendido v1.23.0):** auditoria E2E pos-v1.15.0 detectou ~860 findings de drift residual entre `_core/DECISION_AXES_BY_LENS.md` e os `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md`. v1.16.0 fechou integralmente em 4 tiers de execucao: **1.492 eixos sincronizados** nas 31 lentes pre-existentes, drift global zero. **v1.23.0** estende sincronia a **Lente 32 Static Code Quality** com 13 eixos novos espelhados perfeitamente entre Portal e DAG (validacao registrada em `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` Secao Lente 32 sync log). Padrao canonico consolidado: prosa operacional em portugues sem acentos + termos taxonomicos em ingles (DDD, Bounded Context, Aggregate Root, BDD, MoSCoW, Strangler Fig, Event Storming, Saga, Three Horizons, etc.). O `decision-axes-gate` por onda agora apresenta eixos espelhados perfeitamente nos portais que as lentes consultam — sem zonas cinzentas. Detalhes em `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` v2.0.0 + `migrations/v1.15.0-to-v1.16.0.md`.
- **Strategic Mapping como capacidade canonica opt-in (v1.17.0):** introducao de Strategic Mapping (SM) — capacidade canonica paralela a Empirical Canonical (v1.13.0+) para estruturar **conhecimento estrategico vivo** dentro de `core/{slug-mapping}/` (path canonico v1.17.0–v1.18.0). Anatomia tripartite obrigatoria: README.md raiz + subpastas tematicas + `_definitions/` (pasta reservada com nome bloqueado como argumento). Coexistencia com Empirical Canonical via campo `canonical_topic` no header canonico (`empirical_proof` vs `strategic_mapping` vs `freeform`). 4 invariantes da abstracao estrategica inviolaveis (vocabulario canonico de mercado prevalece, prosa densa nao bullets soltos, trade-offs explicitos com vantagens E desvantagens, ancoragem em definicoes). Heuristica de densidade canonica <8/8-20/>20kB para decomposicao tematica. Comandos invocaveis `/strategic-map <slug>` (cria mapping) e `/strategic-def <slug> <termo>` (adiciona definicoes). 3 skills doutrinarias internas paralelas a `foresight-presentation`: `strategic-abstraction` (4 invariantes), `strategic-mapping-folder-structure` (heuristica densidade), `strategic-abstraction-audit` (auditor agnostico com 7 findings em 2 modos). Capacidade opt-in puro — plugin funciona identicamente sem nunca invocar. Casos de uso canonicos: positioning landscape, segmentation matrix, stack options, compliance map, acquisition matrix, pricing logic map. Detalhes em `_core/STRATEGIC_MAPPING_PROTOCOL.md` + `migrations/v1.16.0-to-v1.17.0.md`.
- **Strategic Mapping migrado para pasta agregadora `core/_strategic/` (v1.19.0):** todos os SMs movidos de `core/<slug-mapping>/` para `core/_strategic/<slug-mapping>/` (subpasta agregadora dentro de `core/`). Pasta agregadora materializada lazy na primeira invocacao de `/strategic-map`. Slug `_strategic` adicionado a slugs reservados. Categoria Q nova no `/plugin-coherence-check` — finding `strategic_mapping_in_legacy_path` (severidade `high`) detecta SMs em path legado. Projetos pre-v1.19.0 aplicam `migrations/v1.18.0-to-v1.19.0.md`.
- **Strategic Mapping realocado para `_strategic/` sibling de `core/` (v1.20.0):** pasta agregadora canonica de SM movida de `core/_strategic/` para `{repo-root}/_strategic/` sibling de `core/` no repo root. **Separacao semantica completa** de Empirical Canonical — `core/` carrega contrato pre-canonical -> canonical obrigatorio (artefatos candidatos a canonizacao no briefing), enquanto `_strategic/` e camada paralela transversal sem esse contrato (SM removivel a qualquer momento sem afetar o substrato canonico em `{slug}-brain/`). Em v1.19.0 SMs viviam em `core/_strategic/<slug>/` mas o aninhamento dentro de `core/` perpetuava a colisao semantica — quem chega no projeto vendo `core/_strategic/<slug>/` interpretava SM como candidato a canonizacao apenas agrupado em subpasta. v1.20.0 corta a expectativa na raiz movendo a pasta agregadora para sibling de `core/`. Hook PostToolUse v1.20.0+ varre `_strategic/**/*.md` via `is_strategic_artifact()` paralela a `is_core_artifact()`. Categoria Q do `/plugin-coherence-check` ganha finding novo `strategic_mapping_in_core_aggregator_path` (severidade `high`) para SMs ainda em `core/_strategic/`. Projetos materializados em v1.19.0 ou anterior precisam rodar `/migrate-project` (cadeia v1.18->v1.19->v1.20 automatica) — aplica `migrations/v1.19.0-to-v1.20.0.md` (auto_applicable=true, rollback_supported=true, complexidade moderada).
- **Lente 32 Static Code Quality canonica (v1.23.0):** introducao da Lente 32 (Onda 8) formalizando metricas estaticas de qualidade de codigo como disciplina canonica do plugin, separadas das metricas dinamicas de testes (Lente 8). 8 eixos canonicos (cyclomatic_complexity_threshold, cognitive_complexity_threshold, module_size_threshold, function_size_threshold, nesting_depth_threshold, maintainability_index, code_duplication_threshold, static_analysis_tool) + 5 eixos estendidos (threshold_strategy global/per_layer/per_subsystem, new_code_period_policy, hotspot_detection, static_quality_owner, trend_dashboard). 4 arquetipos canonicos (Permissive baseline / Strict enterprise / Greenfield disciplined / Legacy with progressive tightening). Portal completo (taxonomy 30+ ferramentas + bibliografia McCabe/Halstead/SonarSource/Microsoft MI; axis-cross com 4 arquetipos + 8 regras invalidas R1-R8). Skill `/quality` invocavel para gerar relatorio (modos padrao, --scope, --baseline, --ci-gate). Finding novo `static_quality_threshold_violation` (severidade critical, bloqueia DoD) + `static_quality_threshold_warning` (severidade high, ack do operador) no `impl-reviewer`. Threshold strategy resolvida via Lente 22 quando per_layer/per_subsystem. Distincao canonica: Lente 32 = metricas estaticas (medidas sem rodar); Lente 8 = metricas dinamicas (coverage + mutation testing — exigem execucao). Mutation testing e coverage permanecem na Lente 8. Cross-pedido com CODE_QUALITY_PRINCIPLES_CATALOG v1.22.0+: principio `static_quality_gates` resolve parametros dinamicamente desta lente quando materializado no CLAUDE.md de app. Opt-in puro — modelagem via `/dag 8` + `/model wave-8`. Detalhes em `migrations/v1.22.0-to-v1.23.0.md`.
- **CODE_QUALITY_PRINCIPLES_CATALOG canonico + templates CLAUDE.md de app dinamicos via DAG (v1.22.0):** transforma os 2 templates de CLAUDE.md de app (`claude-md-global.md` + `claude-md-specific.md`) em artefatos dinamicos resolvidos via DAG em vez de estaticos hardcoded. Resolve drift de longa data: principios de qualidade de codigo (Secao 5) que listavam DRY/KISS/YAGNI/SOLID/Object Calisthenics hardcoded mesmo quando o DAG detectava anti-padrao para algum deles (ex: SOLID em FP puro; Object Calisthenics com fluent APIs). Novo catalogo canonico `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md` com 8 principios (DRY, KISS, YAGNI, SOLID, Object Calisthenics, EDD, TDD, Static Quality Gates), 3 aplicabilidades (universal/conditional/specialized), triggers de inclusao/exclusao por eixos do DAG, materializacao dinamica de parametros. Extensivel via `metadata.yaml#code_quality_principles.custom[]`. Schema validador com 11 findings canonicos para `plugin-coherence-check` incluindo `code_quality_principle_drift`. Secao 6.1 nova nos templates: apontamentos 1-linha dinamicos a `core/*` + `_strategic/*` canonizados (harness_design + system_planes + strategic_mapping + empirical_proof). Secao 7 nova: TDD+EDD aplicaveis com BLOCO_EVAL_REQUIRED_DYNAMIC condicional. Frontmatter rastreavel no CLAUDE.md gerado (`claude_md_template_version`, `code_quality_catalog_version`, `dag_snapshot_run_id`, `resolved_principles`, `canonized_pointers`, `validation_disciplines`). Modo `/claude-md --check` (read-only diff) e `/claude-md --refresh-canonized` (apos `/canonize`). Detalhes em `migrations/v1.21.0-to-v1.22.0.md`.
- **Multi-provider — substrato universal `AGENTS.md`+symlink + adapters de hook (v1.29.0):** o plugin passa a operar nativamente em **Claude Code, OpenCode e Codex CLI** (tres providers de pleno direito; Codex co-primario apos verificacao empirica de paridade de harness). O substrato gerado (Brain/App/`core/`/`_strategic/`) e **universal** — lido nativamente por qualquer provider, em qualquer ordem de transito, byte-a-byte identico, NUNCA truncado para caber em provider algum. **Substrato universal:** `AGENTS.md` e o arquivo fisico real e canonico (INV-1); `CLAUDE.md` e um symlink relativo para ele no mesmo diretorio (um inode, dois nomes) — OpenCode/Codex leem `AGENTS.md` nativo, Claude le `CLAUDE.md`. Geradores (`project-init`, `brain-map`, `claude-md-generator`, `project-structure-curator`) escrevem SO `AGENTS.md` + garantem symlink idempotente (INV-2/INV-3); copy-mode fallback para FS sem symlink (`metadata.yaml#substrate_filename_mode`, INV-6). Grafo materializado permanece **filename-agnostico** (nenhum `node_id`/edge codifica "CLAUDE.md"). **Hook canonico provider-agnostico:** `hooks/brain_reverse_link_hook.py` e unico (skip-list ganha `AGENTS.md`); adapters finos por provider — Claude `hooks/hooks.json` (`PostToolUse` + `SessionEnd`), Codex `providers/codex/` (`hooks.json` `PostToolUse` + `Stop` + `codex_hook_adapter.py` normaliza `Stop`->`SessionEnd` delegando ao MESMO `.py`), OpenCode `providers/opencode/plugin/dimmy-dev.ts` (wrap via `tool.execute.after` + `event:session.idle`). **Frontmatter adaptado por provider** ("adaptar nao e copiar") via `manifests/frontmatter-transforms.json` + `manifests/modules.json` (8 modulos targeting `[claude, opencode, codex]`). **P10 (autoria humana exclusiva)** sobrepoe o default de IA-footer de QUALQUER provider. Migracao unificada `v1.28.0-to-v1.29.0.md` (breaking, human-gate em duas etapas, dry-run, rollback) converte `CLAUDE.md` gerados -> `AGENTS.md` + symlink. Protocolo canonico em `_core/SUBSTRATE_FILENAME_PROTOCOL.md` (INV-1..6). Detalhes em `migrations/v1.28.0-to-v1.29.0.md`.
- **Auditoria E2E pos-`/security` + fix de raiz no hook (v1.28.0):** auditoria sistematica das 12 categorias do plugin apos `/security` — 17 findings (3 P0 / 5 P1 / 6 P2 / 3 P3; 1 falso-positivo). **P0:** (1) `brain_reverse_link_hook.py` deixa de injetar header duplicado sobre os headers especializados de harness/system-planes/security (`has_core_header` reconhece `canonical_topic`) + remapeia `harness`->`harness_design` / `system-planes`->`system_planes`; (2) `wave-reviewer` ganha categoria `canonical_core_consumption` (secao 5.12) com 3 findings `critical` — fecha o producer-consumer que declarava `*_canonical_not_consulted` em canonize/lens-16 **sem detector**; (3) as 6 lentes consumidoras de `core/system-planes/` (22 primaria + 12/13/17/23/28) ganham passo de consulta condicional. **P1:** `EMPIRICAL_PROTOCOL` topic `security`, 12 `domain_id` na skill protocolar, composicao `/security` no `/foresight` (skill + agente `briefing-foresight`), finding soft `security_posture_not_materialized` no `briefing-radar`. **P2/P3:** recontagem de skills (61), 5 skills ausentes na arvore do `CLAUDE.md`, rows em PLAYBOOK secao-06 + tabela de cores + keywords. Detalhes em `migrations/v1.27.0-to-v1.28.0.md`.
- **Security Posture Designer — `/security` (v1.27.0):** terceira capacidade transversal opt-in que materializa verdade empirica em `core/security/` antes da modelagem, irma de `/harness` + `/system-planes` mas aplicavel a **qualquer arquetipo de projeto** (nao so agentico). Agente `briefing-security` com postura explicita de **senior cybersecurity foresight analyst** le o briefing inteiro + todo `core/` (incl. `core/harness/` Permission/Control e `core/system-planes/` Edge/Identity/Action/HITL/Cross-Cutting como insumos) e materializa **12 Security Domains canonicos applicability-gated** (Data Protection & Access Control/RLS, Identity/AuthN/Session, Authorization & Privilege, Secrets & Key Management, Application & Transport Surface, Abuse/Rate-Limit/Fraud & Resource-DoS, Payments & Financial Integrity, Agentic & LLM Security, Untrusted-Input & Code-Execution, Infrastructure/Network & Resilience, Privacy & Compliance, Observability/Audit & Incident) + 3 frameworks transversais globais (`_threat-model` STRIDE, `_transversal-invariants`, `_owasp-coverage` Web/API/LLM Top 10). Cada medida densa marcada `[declarado|foresight, P0/P1/P2]`; foresight prompts canonicos como camada nao-limitante. Skill protocolar `security-domains`. Posicao canonica: apos `/harness` + `/system-planes`, antes de `/readiness` (`/readiness` emite soft `security_posture_not_materialized`). Canonizavel via `/canonize core/security/` — Lente 16 Risks consome obrigatoriamente (finding `security_canonical_not_consulted` critical); doutrina **foresight-gap-nao-silenciado** preserva P0 de foresight nao-cravados ate a modelagem fechar. Detalhes em `migrations/v1.26.0-to-v1.27.0.md`.
- **Harness Engineering Suite + Eval-Driven Development canonico (v1.21.0):** trinca canonica opt-in introduzida em v1.21.0 estruturando sistemas com Cognitive Harness — agentes IA, Integration Planes e Eval-Driven Development. Tres capacidades complementares: (1) **Cognitive Harness Designer** (`/harness` + agente `briefing-harness`) materializa em `core/harness/` (pasta canonica fixa) as **9 Harness Dimensions** canonicas (Identity, Context, Memory, Skills, Protocols, Communication, Permission, Control, Observability) em torno de cada agente IA do projeto, com 69 sub-itens preservados na integra da skill protocolar `harness-9-dimensions` + anti-padroes possiveis recombinados para o contexto + foresight cirurgico integrado; (2) **System Integration Planes Designer** (`/system-planes` + agente `briefing-system-planes`) materializa em `core/system-planes/` os **14 Integration Planes canonicos** ativos no projeto (Channel, Edge & Admission, Durable Workflow, Pre-Processing, Identity & Tenancy, Context Assembly, Reasoning & Planning, Action via Protocols, Human Oversight, Observability & Feedback, Outbound & Delivery, Operations & Admin, Stateful Persistence, Cross-Cutting Concerns) com diagramas Mermaid, matriz Plane x Harness Dimension, decisoes cross-plane invariantes, failure modes, anti-padroes cross-plane (lethal trifecta, plane misturado, contrato implicito, etc.), e bindings de stack quando briefing menciona tecnologias (Kestra -> Durable Workflow, LangChain -> Reasoning, Postgres -> Persistence, Twilio -> Channel + Outbound); (3) **Eval-Driven Development (EDD)** (`impl-eval-executor` paralelo ao `impl-executor`) com **4 dimensoes ortogonais** (Trajectory Correctness, Tool-Call Correctness, Final Output Quality, Operational Metrics), **3 modos de julgamento** (Deterministic Match, Programmatic Check, LLM-as-a-Judge com G-Eval), **5 categorias de golden** (Happy Path, Edge Cases, Adversarial, Regression, Multi-Turn), **Multi-Judge Majority Voting** com 3 familias distintas (default: Claude + GPT + Gemini) como sweet spot canonico para mitigar vieses, online evaluation (sampling estratificado, shadow, canary, drift detection), enrichment loop fechando ciclo producao -> golden offline, OpenTelemetry GenAI Semantic Conventions como invariante de captura. Lente 21 (Harness Engineering AI/Agentic) ganha **9 eixos novos** no DAG: 4 fechando 9 dimensoes (Communication, Permission, Control, Observability) + 5 EDD (evaluation_dimensions, judge_strategy, golden_dataset_governance, online_evaluation_posture, enrichment_loop). Lente 8 (Tests) tem `ai_tests` removido (movido para Lente 21 — drift de 2 anos resolvido) e ganha `mocks_strategy_for_stochastic` cobrindo TDD que mocka componente estocastico. `impl-orchestrator` sequencia canonicamente **TDD primeiro, EDD depois** quando ambos os flags `tests_required` e `evaluation_required` sao true em task hibrida (eval depende de codigo rodando). Distincao canonica preservada: TDD para componentes deterministicos (CRUD, parsing, business logic), EDD para componentes estocasticos (LLM calls, agent trajectories, RAG, planners). Capacidade opt-in puro — projeto que nunca invoca `/harness` ou `/system-planes` nunca tem as pastas materializadas, e EDD so e acionado quando slice-spec declara `evaluation_required: true`. Apos estabilizado, canonizavel via `/canonize core/harness/` e `/canonize core/system-planes/` com sincronia bilateral. Detalhamento em `_core/EMPIRICAL_PROTOCOL.md` (canonical_topics dedicados `harness_design` e `system_planes`) + skills protocolares `harness-9-dimensions` + `harness-integration-planes` + `agent-evaluation-protocol` + `migrations/v1.20.0-to-v1.21.0.md`.

## Versao

v1.29.4

## Autor

Tarsa Parajo (tarsaparajo@gmail.com)

## Licenca

**Proprietary — Todos os direitos reservados.**

Este plugin e obra intelectual de autoria exclusiva de Tarsa Parajo. Toda
propriedade intelectual associada pertence integralmente ao autor.

**Proibido sem autorizacao previa e por escrito do autor:**
- Reproducao, total ou parcial, em qualquer forma ou meio.
- Distribuicao, redistribuicao, publicacao, hospedagem ou espelhamento.
- Comercializacao, venda, licenciamento, sublicenciamento, oferta como
  servico ou monetizacao em qualquer forma.
- Modificacao para redistribuicao a terceiros.

**Unica entidade autorizada a comercializar, distribuir, sublicenciar ou
explorar economicamente este plugin de qualquer forma:** o proprio autor,
Tarsa Parajo.

**Uso pessoal nao-comercial permitido** para aprendizado, experimentacao e
desenvolvimento de projetos proprios, desde que sem redistribuicao a
terceiros, sem monetizacao direta ou indireta, e preservando integralmente
os avisos de licenca e copyright.

**Solicitacoes de autorizacao:** tarsaparajo@gmail.com.

Texto integral em [`LICENSE`](./LICENSE).

Copyright (c) 2026 Tarsa Parajo. Todos os direitos reservados.
