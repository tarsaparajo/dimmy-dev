---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-11-auto-melhoria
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-11-auto-melhoria`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 11. Auto-Melhoria do Plugin

O plugin se auto-melhora via skill `/self-improve`. O ciclo:

1. O plugin conhece sua própria arquitetura via este PLAYBOOK e os arquivos em `_core/`.
2. Alterações são feitas nos arquivos do plugin (agentes, skills, schemas, templates).
3. Os arquivos dentro de `_core/` são **SEMPRE atualizados** como reflexo das mudanças — eles são a verdade do plugin.
4. `_core/` contém apenas os arquivos fundamentais originais + este PLAYBOOK. Nenhum arquivo adicional.
5. **Documentação do plugin SEMPRE atualizada:** `CHANGELOG.md` (histórico com SemVer), `README.md` (visão geral, componentes, estrutura), `GUIDE.md` (guia de uso, conceitos, fluxos) e `CLAUDE.md` (instruções operacionais, estrutura de pastas, convenções, MCPs). Toda alteração que muda comportamento, componentes, estrutura ou fluxos do plugin DEVE ser refletida nestes arquivos. Não é opcional — é parte da definição de "mudança completa".
6. SemVer é incrementado conforme tipo de mudança.

### 11.1. Análise de Impacto Materializado e Etapa 2.5 (v1.3.0)

Toda proposta de auto-melhoria emite, na etapa de análise (etapa 2 do `self-improve`), um bloco `improvement_analysis.materialized_impact` declarando se a mudança afeta artefatos de projetos materializados em versões anteriores do plugin. O bloco segue `schemas/plugin/migration-impact-schema.md` e cobre o checklist canônico:

- `metadata_yaml_schema` — campos novos/removidos/renomeados em `metadata.yaml`.
- `branch_manifest_schema` — campos novos/removidos em `branch-manifest.md`.
- `graph_schema` — bump em `schema_version` do snapshot do grafo, novos campos em `edges.yaml`/`index.yaml`.
- `folder_layout` — pastas adicionadas/renomeadas/removidas em `{slug}-brain/` ou `{slug}-app/`.
- `cohesive_set_grammar` — mudanças no contrato de fragmentação coesa (P19).
- `frontmatter_contract` — campos novos/obrigatórios em frontmatter de artefatos.
- `active_track_protocol` — alterações no comportamento de resolução por track.
- `anchor_format` — mudanças no formato canônico de âncora.
- `brain_root_resolution` — mudanças no protocolo de descoberta da raiz do Brain.
- `hook_contract` — alterações em `hooks/hooks.json` ou no script do hook PostToolUse.
- `app_layout` — mudanças em layout esperado de `{slug}-app/`.
- `other` — categorias adicionais com justificativa.

Quando qualquer item declara `migration_required: true`, **etapa 2.5 (canônica em v1.3.0)** entra em ação antes da escrita (etapa 3): o `self-improve` gera `migrations/v{from}-to-v{to}.md` populando a cadeia versionada com passos idempotentes e instruções de rollback. Falha em gerar a migração bloqueia a etapa 3 — a auto-melhoria é considerada incompleta.

A auto-melhoria, depois de aprovada, **avisa o usuário** que projetos materializados em versão anterior precisam rodar `/migrate-project` para absorver as mudanças. A skill `/self-improve` reflete esse aviso no resumo de execução.

### 11.2. Regra operacional

Após qualquer alteração no plugin, a checklist de completude é:
- `_core/` atualizado (PLAYBOOK + arquivos fundamentais afetados)?
- `CHANGELOG.md` atualizado com a mudança?
- `README.md` atualizado se componentes, estrutura ou princípios mudaram?
- `GUIDE.md` atualizado se fluxos, conceitos ou uso mudaram?
- `CLAUDE.md` atualizado se estrutura de pastas, convenções ou MCPs mudaram?
- **Princípios Invioláveis P16–P19 propagados (v1.2.0+):** mudanças que tocam graph-first (P16), limite de 20k tokens em substrato (P17), partição por aplicação/cliente (P18) ou gramática de fragmentação coesa (P19) DEVEM ser refletidas em §12 deste Playbook + `CLAUDE.md` (Princípios Invioláveis) + `PLUGIN_BRIEFING.md` (narrativa-mestre). Princípio adicionado, removido ou alterado sem propagação para os três produz auto-melhoria que regride o princípio.
- **Bump de versão segue `_core/BUMP_PROTOCOL.md` (v1.31.0+):** todo bump atualiza os bump-targets A-E (fontes de versão incl. `VERSION`/`providers/codex/plugin.json`, superfícies visuais incl. a **chip do hero** via `render-hero.mjs`, docs incl. `GUIDE.md`, migração, reprojeção). Validar com `/plugin-coherence-check --version-marker-audit` + `node scripts/render-hero.mjs --check`. Esquecer qualquer target é bump incompleto.
- **Princípio do Output Único — AGENTS.md (v1.31.0+):** todo agente/skill/template/doc/schema que nomeia o arquivo de instrução GERADO o nomeia como `AGENTS.md` (real) + `CLAUDE.md` (symlink), nunca `CLAUDE.md` solto (`_core/SUBSTRATE_FILENAME_PROTOCOL.md` §2.5, INV-2). Auto-melhoria que introduz um passo escrevendo `CLAUDE.md` físico ou prosa nomeando `CLAUDE.md`-como-output é regressão — detectada pelos guards `substrate_filename_violation` + `substrate_filename_doc_drift` (`/plugin-coherence-check` Categoria V).
- **Migração de projeto materializado (v1.3.0+):** quando `materialized_impact.migration_required: true`, `migrations/v{from}-to-v{to}.md` foi gerado e o índice `migrations/README.md` foi atualizado?

O `_core/` é a fonte da verdade macro do plugin. O plugin sempre olha para esses arquivos e sempre altera neles um reflexo das mudanças feitas no plugin.

### 11.3. Single Source of Truth e Propagação Bidirecional `_core/` ↔ CLAUDE.md (v1.5.3+ / M1 + M3)

**Single Source of Truth canônica.** Para conteúdo conceitual do plugin (princípios invioláveis, arquitetura, convenções, fases, gates), a **fonte canônica é `_core/`** — especificamente este Playbook e `_core/PLUGIN_BRIEFING.md`. `CLAUDE.md` do plugin é **espelho operacional** que reproduz o conteúdo canônico em formato consumível pelo agente de implementação do plugin durante operação rotineira (não exige carregar todos os arquivos de `_core/` para tarefas simples).

A escolha pragmática:
- `_core/` é lido por `self-improve`, `plugin-coherence-check`, agentes de modelagem que precisam da verdade detalhada (architecture-gate, decision-axes-gate, agentes de lente embutindo o fragmento próprio).
- `CLAUDE.md` é o que o agente de implementação do próprio plugin (em conversas onde o usuário pede "adiciona uma skill X" ou "atualiza o agente Y") carrega automaticamente como contexto. Sem espelho operacional, o agente teria que abrir 5 arquivos de `_core/` para entender estrutura de pastas e convenções básicas.

**Propagação bidirecional como regra canônica.** Toda alteração que mude conceito, fluxo, princípio ou contrato canônico **deve ser propagada nas duas direções na mesma versão**:

1. **`_core/` → `CLAUDE.md`** (direção dominante): mudança em `_core/` exige sincronização correspondente em `CLAUDE.md`. Caso típico: novo princípio inviolável, nova fase, nova convenção. Sem isso, o agente de implementação do plugin opera sobre verdade desatualizada.

2. **`CLAUDE.md` → `_core/`** (direção subordinada, mas obrigatória): mudança feita primeiro em `CLAUDE.md` (porque é o arquivo mais visível e tocado durante operação) **deve ser elevada à `_core/`** antes do release. Caso típico: tabela de cores adicionada em `CLAUDE.md` durante edição rápida — `self-improve` ou `plugin-coherence-check` deve detectar a divergência e exigir promoção a `_core/` (no caso da tabela de cores, ao Playbook §5.8 e ao briefing-mestre).

3. **Validação automatizada.** `plugin-coherence-check` em modo `--full` audita divergências entre `CLAUDE.md` e `_core/` na seção "Convenções", "Princípios Invioláveis", "Estrutura de pastas", "MCPs", "Fases" — divergência substantiva (não meramente reformulação narrativa) gera finding `core_claude_md_drift` severidade `medium` (categoria L). **A partir de v1.7.0+** categorias adicionais auditam projetos materializados: Categoria M deteta artefatos descontinuados ainda presentes (ex.: `briefing-consolidated.md` em projeto v1.7.0+) gerando finding `deprecated_artifact_present`; Categoria N deteta timestamp drift em artefatos write-enabled (hora fake `00:00:00Z` ou drift > 24h em iterações pós-v1.7.0) gerando finding `timestamp_protocol_drift`. Ambas guiam o operador a rodar `/migrate-project` ou validar o helper `hooks/get_timestamp.py`.

4. **Resolução de conflito.** Se o conteúdo divergiu entre `_core/` e `CLAUDE.md` durante edição em paralelo, a fonte canônica é `_core/`. O `CLAUDE.md` é alinhado a `_core/` (não o contrário) — o operador justifica explicitamente em changelog se a sincronização exige inverter.

Esta regra fecha o gap detectado em auditorias anteriores onde `CLAUDE.md` ficava à frente do `_core/` (convenção de cores, novos princípios) ou atrás (princípios atualizados em `_core/` mas não em `CLAUDE.md`). Operacionalmente, M1 + M3 viram **regra estrutural auditável**, não convenção ad-hoc.

---
