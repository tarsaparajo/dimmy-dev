---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-13-referencia-cruzada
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-13-referencia-cruzada`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 13. Referência Cruzada — _core/ ↔ Plugin

| Arquivo em _core/ | Quem consome | Para quê |
|---|---|---|
| `PLUGIN_BRIEFING.md` (índice) + `PLUGIN_BRIEFING/parts/` (5 partes) | Todos os agentes (como contexto do sistema), `self-improve`, `plugin-coherence-check` | **Fragmentado por P19 em v1.2.3** — conjunto coeso `cs-plugin-briefing`: 5 partes (`01-fundacao`, `02-fases`, `03-qualidade-e-tracks`, `04-grafo-e-formato`, `05-operacao-e-meta`). Auto-melhoria e coherence-check leem via `/brain-query cohesive PLUGIN_BRIEFING`. Leitura parcial dispara finding `partial_substrate_read`. **v1.91.0+:** a narrativa causal das releases e **apendice EXTERNALIZADO** em `PLUGIN_BRIEFING/release-narrative/` (faixas `growth: append_only`) e **nao** e parte do conjunto — `total_parts` continua 5, e `/brain-query cohesive` nao a retorna. |
| `MODELING_PORTAL/README.md` + `MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md` (**64 arquivos** — **32 lentes** × 2 artefatos, v1.23.0+) | **32 agentes de lente** (consulta canonica), `decision-axes-gate` (cross-reference), `self-improve`, `plugin-coherence-check` | **Fonte canonica v1.13.0+ de modelagem por lente, estendido em v1.23.0 com Lente 32 Static Code Quality.** Cada lente tem `taxonomy.md` + `axis-cross.md`. **v1.35.0+:** `DECISION_AXES_BY_LENS.md` (o DAG plano) e DERIVADO deste Portal via `/derive-dag` (o `axis-cross.md` e a fonte; o DAG e projecao read-only — ver `DAG_DERIVATION_CONTRACT.md`). |
| `MODELING_FRAMEWORK.md` (índice) + `MODELING_FRAMEWORK/` (preâmbulo + 31 lentes pre-existentes + 2 pósfacios) | **DEPRECATED em v1.13.0** — preservado para referência historica | Anteriormente fragmentado por P19 em v1.2.2 — conjunto coeso `cs-modeling-framework` (34 partes). Substituido pelo MODELING_PORTAL acima. Sunset planejado para v2.0.0. Lente 32 (v1.23.0+) NAO existe neste substrato deprecated — nasceu direto no Portal. |
| `CODE_QUALITY_PRINCIPLES_CATALOG.md` (v1.22.0+) | `claude-md-generator` (passo 4.5: principios condicionais via DAG), `self-improve`, `plugin-coherence-check` (finding `code_quality_principle_drift`) | **Fonte canonica de principios de qualidade de codigo (v1.22.0+).** 8 principios canonicos (DRY/KISS/YAGNI/SOLID/Object Calisthenics + EDD/TDD/Static Quality Gates) com aplicabilidade `universal`/`conditional`/`specialized` e triggers de inclusao/exclusao via eixos do DAG. Extensivel via `metadata.yaml#code_quality_principles.custom[]`. |
| `STRATEGIC_MAPPING_PROTOCOL.md` (v2.0.0+) | `strategic-mapper`, `strategic-definer`, skills `/strategic-map` + `/strategic-def`, `plugin-coherence-check` (categoria Q + findings `strategic_mapping_agnose_violation`/`strategic_mapping_canonization_attempted`) | **Protocolo canonico de Strategic Mapping (v2.0.0 — doutrina retificada v1.24.0+).** SM e camada paralela transversal **agnostica ao projeto** — NUNCA canonizada, NUNCA mapeada no Brain, NUNCA entra na pipeline canonica. 5 invariantes da agnose ao projeto inviolaveis. Pasta `_strategic/` sibling de `core/`, lazy. |
| `DECISION_AXES_BY_LENS.md` | `decision-axes-gate.md` | Catálogo derivado dos eixos por lente, agrupado por onda — input do DAG |
| `MODELING_AND_STACK_PIPELINE.md` | Agentes de gate, `phase-2-orchestrator`, `gap-radar`, `decision-axes-gate`, `wave-reviewer` | Lógica de sequenciamento, autorregulação, fase 2, DAG e Wave Review |
| `SDD_PIPELINE.md` | Agentes de SDD (4 agentes) + `spec-reviewer` | Lógica de specs, fatias, tasks, contratos |
| `STRATEGIC_ARCHITECTURAL_CHOICES.md` (índice) + `STRATEGIC_ARCHITECTURAL_CHOICES/` (15 fragmentos) | `architecture-gate.md`, `self-improve` | **Fragmentado por P19 em v1.2.2** — conjunto coeso `cs-strategic-architectural-choices`: 14 camadas + síntese horizontal (15 partes). **v1.48.0+: architecture-gate lê o conjunto coeso em RUNTIME** via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` (antes embutia NA ÍNTEGRA — embed de 80KB removido, dedup + conformidade P17); auto-melhoria lê pela mesma rota. |
| `APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md` | `claude-md-generator.md` | Template de instruções globais NA ÍNTEGRA |
| `ARCHITECTURAL_PLAYBOOK.md` (índice) + `ARCHITECTURAL_PLAYBOOK/` (15 fragmentos) | `self-improve.md`, `plugin-coherence-check`, todos os agentes (como mapa) | **Fragmentado por P19 em v1.2.2** — conjunto coeso `cs-architectural-playbook`: 15 seções (§0–§14). Auto-melhoria lê via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK`; agentes consumidores em runtime referenciam seções individuais. |
| `ACTIVE_TRACK_RESOLUTION.md` (v0.5.0) | Todos os agentes que leem/escrevem no Brain — write-enabled, read-only, canonical mutator, canonical setter | Protocolo canônico de resolução de track ativa, comportamento por tipo de agente, regras de auto-migração |
| `ANCHOR_RESOLUTION_PROTOCOL.md` (v0.5.0) | `spec-reviewer`, `wave-reviewer`, `gap-radar`, `impl-executor`, `impl-reviewer`, `brain-map`, `sdd-slice` + schemas slice/delivery/edge | Protocolo canônico — formato path-âncora, fallback esparso branch→trunk, status `valid`/`stale`/`broken`, EdgeType derivado, normalização para hash, casos de borda |
| `BRAIN_ROOT_RESOLUTION.md` (v0.15.0) | Todos os agentes e skills que leem/escrevem no Brain | Protocolo canônico — caminho rápido `{slug}-brain/` + ancestor walk via `metadata.yaml#project_slug` (até 6 níveis). Tolerância sistêmica a custom Brain layouts. Ordem: brain root → active track → anchors. |
| `SUBSTRATE_FILENAME_PROTOCOL.md` (v1.29.0+) | `project-init`, `brain-map`, `claude-md-generator`, `project-structure-curator` (geradores), hook `brain_reverse_link_hook.py` (skip-list), `migrate-project` | Protocolo canônico do substrato universal multi-provider — `AGENTS.md` é o arquivo físico real e canônico; `CLAUDE.md` é symlink relativo (um inode, dois nomes). Claude lê `CLAUDE.md`, OpenCode/Codex leem `AGENTS.md` nativo; conteúdo byte-a-byte idêntico (MI-1). Invariantes INV-1..6 (escrever-só-o-real, `ensure-symlink` idempotente, copy-mode fallback) + 3 locations geradas + grafo filename-agnostico + PLUGIN_ROOT_RESOLUTION. **v1.29.1+:** a engine `global-plugins` 0.8.1 que projeta OpenCode/Codex é **bundlada** no plugin (`engine/` + `adapters/` + `scripts/`, fora de `_core/`) — plugin auto-suficiente e portável; invocação OpenCode/Codex namespaced (`/dimmy-dev-<cmd>`). |
| `COHESIVE_FRAGMENTATION_PROTOCOL.md` (v1.2.0) | Todos os agentes que produzem ou consomem substrato fragmentado (modelagem, SDD, revisores, brain-map) + schemas correspondentes | Protocolo canônico de P19 — quando fragmentar (P17/P18), eixos canônicos, estrutura de arquivos `{nome-base}/{eixo}/{discriminador}.md`, frontmatter contratual (`parent`, `split_axis`, `discriminator`, `must_read_together_with[]`, `reading_contract`), banner padrão, edges `derived_from`/`sibling_of`, finding `partial_substrate_read`. Aplicação reflexiva no plugin (os 4 índices acima são exemplos canônicos do protocolo). |
| `SESSION_HEARTBEAT_PROTOCOL.md` (v1.3.0) | Todos os agentes write-enabled (modelagem, SDD, implementing, evolving, transversal) + extensão recomendada do hook PostToolUse | Protocolo canônico de detecção de sessão concorrente — arquivo `{brain}/_graph/.session-heartbeat.yaml` (gitignored) com `current_session.{session_id, started_at, last_heartbeat_at, last_action, agent_or_skill, pid}` + `last_session_end`. Algoritmo: staleness <5min = sessão concorrente ativa (warning crítico); ≥5min = timeout (toma lock). Detectivo, não bloqueante. |
| `CORE_FOLDER_PROTOCOL.md` (v1.8.0+) | `briefing-ingest --from-core`, `/canonize`, `brain-map`, hook `brain_reverse_link_hook.py`, `gap-radar`, `/radar` | Protocolo canônico da pasta `core/` (irma de `{slug}-brain/` no repo root) — verdade empirica complementar candidata a canonizacao. Hook injeta header canonico (9 campos) em qualquer `.md` sob `core/{tema}/`. Apontamento bidirecional via `empirical_anchor` no grafo quando briefing referencia. Politica canonica de divergencia (`core/` >> briefing para detalhamento implementacional). |
| `EMPIRICAL_PROTOCOL.md` (v1.13.0+, renomeado em v1.15.0) | `empirical-bootstrap` agente, `/empirical`, `/canonize`, hook PostToolUse | Protocolo canônico de prova empirica em `core/{tema}/` — 13 arquetipos canonicos A-M (Raspagem, Browser/Playwright, API/MCP, Processamento, UX, AI/LLM, Infra, Pagamentos, Mensageria, Auth, Realtime, Geracao, Freeform). Estado pre-canonical sem pressao temporal. Renomeacao on-canonization quando engine canonical diverge. Header expandido com 6 campos opcionais (`archetype`, `silence_canonization_alert`, etc.). |
| `STRATEGIC_MAPPING_PROTOCOL.md` (v1.17.0+, expandido v1.19.0, **realocado v1.20.0+**) | `strategic-mapper` agente, `strategic-definer` agente, `/strategic-map`, `/strategic-def`, hook `is_strategic_artifact()`, `brain-map` (varredura estendida), `plugin-coherence-check` Categoria Q | Protocolo canônico de Strategic Mapping em **`{repo-root}/_strategic/{slug-mapping}/`** sibling de `core/` (v1.20.0+) — camada paralela transversal sem contrato pre-canonical -> canonical obrigatorio que `core/` carrega. Anatomia tripartite (README + subpastas tematicas + `_definitions/`). 4 invariantes da abstracao estrategica. Heuristica de densidade <8/8-20/>20kB. Coexistencia com Empirical Canonical via `canonical_topic` no header e **path raiz distinto** (`core/` vs `_strategic/`). Trajetoria: v1.17-v1.18 `core/<slug>/`, v1.19 `core/_strategic/<slug>/`, v1.20+ `_strategic/<slug>/` sibling. |

---
