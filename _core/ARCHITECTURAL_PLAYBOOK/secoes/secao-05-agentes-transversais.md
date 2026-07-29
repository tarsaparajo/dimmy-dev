---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-05-agentes-transversais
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-05-agentes-transversais`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 5. Agentes Transversais

### 5.1. brain-map

Gestão de **dois artefatos** que andam juntos:

1. **Mapa textual** (`{slug}-brain/AGENTS.md`, com `CLAUDE.md` symlink) — árvore completa do Brain com descrição de uma linha por artefato. Atualizado dinamicamente conforme novas modelagens, schemas e documentos surgem.
2. **Grafo materializado** (`{slug}-brain/_graph/edges.yaml` + `_graph/index.yaml`) — snapshot determinístico de toda relação entre artefatos derivada de `sources[]`, `consumers[]`, `manual_edges[]`, `anchor_refs.{kind}_refs[]`, `invariant_refs[]` e `slo_refs[]`. Indices auxiliares: `forward_index`, `reverse_index`, `brokenness_index.{valid,stale,broken}`, `edges_by_type`, `orphan_artifacts`, `canonical_divergences_index`. Snapshot anterior preservado em `_graph/history/edges-{run_id}.yaml` (até 10 históricos) — base para análise de tendência (`/brain-trend`).

Brain-map é **emissor primário** de edges — implementa diretamente as Seções 2 (resolução de path com fallback esparso), 4 (status `valid`/`stale`/`broken`), 5 (normalização + hash determinístico para `edge.id`), 6 (cardinalidade), 7 (manual_edges) e 10 (casos de borda) do `_core/ANCHOR_RESOLUTION_PROTOCOL.md`. Demais agentes (`spec-reviewer`, `wave-reviewer`, `gap-radar`, `impl-executor`, `impl-reviewer`) consomem o snapshot — brain-map computa.

**Identidade semântica via node_id (Tier 3, v0.11.0 R8):** todo artefato do Brain com frontmatter `id:` ganha um node_id semântico estável que segue o ciclo de vida do artefato mesmo sob renomeação ou movimentação de path. Edges no snapshot carregam `from_node_id` e `to_node_id` quando ambos os extremos têm id frontmatter; resolução por path permanece como fallback compatível. Detecção de rename (`renamed_artifacts`) compara node_id entre snapshots para identificar mudanças de path do mesmo artefato — substitui a falsa cascata "broken + new" do regime path-only por uma operação `rename` única em `/brain-trend`.

**Edges de invariante e SLO (Tier 2, v0.10.0):** `invariant_refs[]` (referências a invariantes de domínio modelados em Lente 1 ou consolidados em substrate) e `slo_refs[]` (referências a SLOs declarados em Lente 17 ou Lente 2) são **tipos próprios de edge** no snapshot, não embutidos em `anchor_refs`. Isso permite consultas dedicadas (`/brain-query orphan-invariants`, `/brain-query slo-without-spec`) e detecção precoce de specs/implementações que tocam regras críticas sem rastreabilidade explícita. Schema em `schemas/_graph/edge-schema.md` com discriminator de tipo.

**Stale_history e escalada de severidade (v0.9.0 R4):** edges com status `stale` carregam `stale_history[]` — append-log de quantos rebuilds consecutivos a aresta permaneceu stale. Thresholds canônicos: 3 runs → severidade `medium`, 5 runs → `high`, 8 runs → `critical`. Skills consumidoras (`/sync`, `/wave-review`, `/spec-review`, `/gap-radar`) usam o threshold para decidir bloqueio de avanço vs. warning. Stale crônico é dívida técnica documental visível, não ruído.

Três modos de operação (skill `/brain-map`):
- `rebuild` (default): varre Brain inteiro, regenera AGENTS.md (indice do Brain, com CLAUDE.md symlink) + edges.yaml + index.yaml. Idempotente.
- `check` (dry-run): computa o que seria o snapshot novo, **não grava**, reporta diff. Recomendado em CI/pré-commit e como **freshness gate** antes de toda skill consumidora do snapshot.
- `reverse-link-only`: apenas back-fill de `consumers[]` em frontmatters de artefatos-alvo dos edges descobertos desde o último run. Mais barato.

**Skills produtoras graph-first (v0.9.0 R2):** todas as skills que produzem ou alteram artefatos no Brain (`/model`, `/dag`, `/spec`, `/plan`, `/task`, `/feature`, `/fix`, `/evolve-briefing`, `/storybook`, gates) consomem o snapshot atual antes de operar (snapshot freshness gate via `/brain-map check`) e disparam `/brain-map reverse-link-only --target <path>` após gravar. Garante que `consumers[]` reverso esteja sempre atualizado e que toda escrita parta de uma visão de grafo coerente com o estado do disco.

**Hook PostToolUse para reverse-link (v0.12.0 R1, refinado v0.12.4 G6):** o plugin registra hook PostToolUse em `Edit|Write|MultiEdit` (`hooks/hooks.json` + `hooks/brain_reverse_link_hook.py`). Quando o assistente edita qualquer artefato sob `{slug}-brain/` (exceto `_graph/`, `operational/logs/`, `CLAUDE.md` raiz; aceita apenas `.md`/`.yaml`/`.yml`), o hook agrega o path e, com **debounce de janela de 30 segundos por path e agrupamento por sessão**, injeta uma única instrução consolidada ao final via `additionalContext` para invocar `/brain-map reverse-link-only` cobrindo todos os paths agregados. Hook adicional em `SessionEnd` faz **flush consolidado final** cobrindo qualquer path ainda pendente. Salvaguarda contra esquecimento operacional quando edição direta acontece fora das skills write-enabled (que já invocam `reverse-link-only` por contrato). Idempotente; respeita active_track e human-gates (apenas instrui — não executa). Estado da sessão persistido em `/tmp/dimmy-dev-hook-{session_id}.json` entre invocações do hook (cada invocação é processo Python novo).

### 5.1.1. brain-query (v0.10.0)

Capacidade **read-only** de consulta estruturada ao snapshot do grafo. Acionada pela skill `/brain-query`. Implementa **15 query-types canônicos** que cobrem as perguntas operacionais recorrentes durante modelagem, revisão e implementação: `forward-reach`, `reverse-reach`, `path-between`, `orphans`, `broken`, `stale`, `stale-critical` (filtrado por threshold de stale_history), `orphan-invariants`, `slo-without-spec`, `divergent-canonical`, `shadowed-in-branch`, `edges-by-type`, `artifacts-by-lens`, `consumers-of`, `sources-of`. Não muta estado. Saída estruturada (Markdown com tabelas + YAML para downstream parsing). Honra `active_track` para filtrar edges canônicos vs. branch.

### 5.1.2. brain-graph-export (v0.11.0 R9)

Capacidade **read-only** de exportação visual do grafo. Acionada pela skill `/brain-graph-export`. Suporta dois formatos: **Graphviz DOT** (para projetos grandes, pipelines de geração de SVG/PNG) e **Mermaid** (para embutir em Markdown e visualizar no GitHub/IDE). Filtros: por track (trunk | branch | active), por tipo de edge, por subgrafo (lente, fase, bounded context). Saída em arquivo dentro de `operational/exports/graph-{run_id}.{dot|mmd}` — fora do grafo materializado (não dispara reverse-link).

### 5.1.3. brain-trend (v0.11.0 R10)

Capacidade **read-only** de análise temporal do grafo. Acionada pela skill `/brain-trend`. Compara o snapshot corrente com snapshots históricos em `_graph/history/edges-{run_id}.yaml` e produz métricas evolutivas: crescimento de artefatos por fase, evolução de `brokenness_index` (saúde do grafo), edges que entraram/saíram, **detecção de renames** (mesmo node_id em paths diferentes entre snapshots — substitui falsa cascata "broken + new" do regime path-only), evolução de `orphan_artifacts`, edges crônicas em `stale` (stale_history acumulando). Janela configurável (últimos N rebuilds, último dia, últimos 7 dias). Útil para auditoria pós-onda, retrospectiva de release e decisão de quando rodar limpeza profunda.

### 5.2. claude-md-generator

Gerador de `AGENTS.md` (com `CLAUDE.md` symlink) por subpasta de `{slug}-app`. Produz saída estruturada com duas camadas:

**Instruções globais:** Carregar na íntegra o conteúdo de `_core/APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md` e adaptar para a realidade do plugin. Incluir:
- Think Before Coding, Simplicity First, Surgical Changes, Goal-Driven Execution — na íntegra, sem truncar.
- Princípios de qualidade de código: DRY, KISS, YAGNI, princípios SOLID, Object Calisthenics (quando aplicável).
- Apontamento para specs e tasks do Brain: direcionar para `{slug}-brain/sdd/deliveries/` e `{slug}-brain/specs/`.
- Na fase Evolving: atualizar apontamentos conforme novas specs e tasks surgem.

**Instruções específicas:** Contextuais à subpasta. Padrões de pasta, convenções locais, mapa da árvore local, dependências, padrões de teste. Apontamentos estratégicos para o Brain (fonte da verdade) e Specs (contrato de execução) — sem reescrever conteúdos que já estão lá, mas contextualizando e direcionando.

**Decisão estratégica:** O Brain já tem schemas e specs detalhados. O AGENTS.md da subpasta NÃO duplica esses conteúdos. Cria schemas estratégicos e faz apontamentos importantes para o Brain e Specs, contextualizando. Na fase Evolving, atualiza também.

### 5.3. git-ops

Operações Git com human-gate. **v1.9.0+ — single-repo:** resolve `metadata.yaml#repositories.project` (repo unico do projeto cobrindo `{repo-root}/` inteiro: brain + app + core/). Anterior a v1.9.0 tinha `repositories.app` + `repositories.brain` separados — consolidado em v1.9.0 via `migrations/v1.8.1-to-v1.9.0.md`. **Committer canonico v1.9.0+:** antes de cada commit, sincroniza `git config user.name` e `user.email` do `.git/` local com `metadata.yaml#git_author` (operacao automatica nao-destrutiva — substitui heranca de `git config global` que podia divergir do operador real do projeto). Autoria exclusivamente humana (P10 reforcado). Toda operação sensível (push, merge, PR, operações destrutivas) com aprovação explícita, didaticamente explicada: efeito esperado, estado atual, estado pós-operação. Quando `repositories.project` é null: operações que exigem remoto (push, PR) bloqueiam e solicitam configuração via `/repo-config --project <url>`; operações locais (commits) prosseguem normalmente.

### 5.4. gap-radar

Radar de lacunas entre fases. Vasculha artefatos produzidos e identifica:
- Lacunas de completude em ondas.
- Lacunas de referência cruzada.
- Desalinhamento entre Brain e código.
- Tasks sem âncora em spec.
- Specs sem cobertura por task.

### 5.5. self-improve

Auto-melhoria do plugin. O plugin se conhece — sua própria arquitetura, seus agentes, skills, schemas, templates. Quando alterações são feitas:
1. Modifica os arquivos do plugin (agentes, skills, schemas, templates).
2. Atualiza **sempre** os arquivos dentro de `_core/` que refletem a verdade do plugin — incluindo este PLAYBOOK.
3. Atualiza CHANGELOG.md do plugin com SemVer.
4. Atualiza README.md do plugin.
5. O `_core/` contém APENAS os arquivos fundamentais originais + este PLAYBOOK. Nenhum arquivo adicional é criado dentro de `_core/`.

### 5.6. project-init

Inicialização de projeto. Quando o usuário abre o terminal na pasta do projeto e aciona `/init`:
1. Cria estrutura de pastas `{slug}-app` e `{slug}-brain`.
2. Cria `metadata.yaml` com campos preenchidos interativamente — **v0.12.4: popula `active_track` + `tracks.trunk` integral via template `templates/brain/metadata.yaml`** (não nasce ausente nem incompleto). **v1.9.0+:** `repositories.project` (single-repo, substituiu `repositories.app/brain`).
3. Cria `AGENTS.md` raiz do Brain (+ `CLAUDE.md` symlink).
4. **v1.9.0+:** `git init` no `{repo-root}/` + aplica committer canonico (`git config user.*` lido de `metadata.yaml#git_author`) + cria `.gitignore` com convencoes do plugin + configura `remote origin` se `repositories.project` foi fornecido.
5. **v1.8.0+:** cria `{repo-root}/AGENTS.md` (+ `CLAUDE.md` symlink) raiz do projeto a partir de `templates/project-root-claude-md.md`.
6. **v1.8.0+:** cria `core/` vazia com `.gitkeep` + `README.md` a partir de `templates/core-folder-readme.md`.
7. Cria `briefing/briefing.md` vazio pronto para ingestão. (v1.7.0+ — `briefing-consolidated.md` descontinuado.)
8. Cria `evolution/bug-log.md` vazio.
9. **v0.12.4: cria `branches/.gitkeep` esparsos** em todas as fases com pista paralela (`briefing/`, `modeling/`, `gates/`, `reviews/`, `sdd/`, `specs/`). Antes desse bump, essas pastas só nasciam implicitamente quando `evolving-router` criasse a primeira branch — o que rompia a promessa do Princípio 11 (pista paralela esparsa pré-existente) entre `/init` e o primeiro `/feature`.
10. Cria `_graph/edges.yaml`, `_graph/index.yaml` (cabeçalho mínimo) e `_graph/history/.gitkeep` — contrato graph-first estável mesmo antes do primeiro rebuild.
11. Snapshot inicial idempotente: `/brain-map check` (dry-run, valida cabeçalho conformante) seguido de `/brain-map rebuild` (substitui `run_id` literal `"init-{ISO}"` por valor concreto e popula índices vazios). **v1.9.0+:** rebuild invoca `project-structure-curator` no passo final, populando "Estrutura do Projeto" e "Pasta core/ — Apontamentos Vivos" no `{repo-root}/AGENTS.md` (substrato real).
12. **v1.9.0+:** baseline commit no `.git/` do `{repo-root}/` cobrindo todos os artefatos iniciais — ponto de restauracao para futuras migracoes.

**Detecção automática de contexto:** O plugin detecta em qual projeto está operando lendo `metadata.yaml` na pasta corrente ou em ancestrais. A partir do metadata, resolve slugs, repos, autor Git, e escopo do projeto. Se o plugin é acionado fora de um projeto inicializado, sugere `/init`. Se acionado dentro de subpasta de `{slug}-app` ou `{slug}-brain`, resolve o projeto-pai automaticamente. Toda operação do plugin valida o contexto antes de executar.

### 5.7. migrate-project (v1.3.0)

Aplicação canônica da **cadeia de migrações** quando um projeto materializado precisa subir de versão do plugin. Acionada pela skill `/migrate-project`.

**Cadeia versionada.** Pasta `migrations/` indexa migrações nomeadas `v{X.Y.Z}-to-v{X.Y.Z}.md`. Cada migração:
- Declara passos numerados, idempotentes (verificam estado antes de mutar).
- Documenta instruções explícitas de rollback por passo.
- Lista os campos canônicos afetados (esquema de metadata, manifesto de branch, esquema do grafo, layout de pastas, gramática de conjunto coeso, contrato de frontmatter, protocolo de active_track, formato de âncora, raiz do Brain, contrato de hooks, layout da aplicação).

**Modos de operação.**
- Default (cadeia pendente): aplica migrações do `metadata.yaml#plugin_version` corrente até a versão do plugin instalado, em ordem, com **human-gate em duas etapas** (preview agregado + confirmação por execução). Atualiza `metadata.yaml#plugin_version` e `metadata.yaml#plugin_version_history[]` ao concluir.
- `--dry-run`: preview da cadeia sem mutar disco.
- `--rollback v{from}-to-v{to}`: aplica seção de rollback de migração específica (uma de cada vez, com confirmação isolada).
- `--from-version X.Y.Z`: força ponto de partida diferente do `metadata.yaml#plugin_version` (caso de exceção, exige justificativa registrada).

**Origem das migrações.** Cada migração é gerada pela **etapa 2.5 do `self-improve`** quando `improvement_analysis.materialized_impact.migration_required: true`. Cadeia incremental: nunca retroativa, nunca pulada — toda alteração no plugin que afeta artefatos materializados aterrissa como migração antes do release.

**Logging.** `migrate-project` registra cada execução em `operational/logs/migrate-project-{run_id}.md` com passos aplicados, falhas, decisões de rollback. Falha em qualquer passo aborta a cadeia e mantém o projeto na última migração aplicada com sucesso (idempotência garante que reaplicar não duplica).

**Interação com warning de versão defasada.** Capacidades write-enabled (ver §12) emitem aviso detectivo quando `metadata.yaml#plugin_version` é menor que a versão do plugin corrente, orientando rodar `/migrate-project`. O próprio `migrate-project` (e `self-improve` e `plugin-coherence-check`) não disparam o aviso — eles resolvem o gap.

### 5.7.5. project-structure-curator (v1.9.0)

Agente que mantem o `{repo-root}/AGENTS.md` (com `CLAUDE.md` symlink — mapa raiz do projeto) **vivo** — sincronizado com o estado real do projeto materializado. Invocado como **sub-passo final do `/brain-map rebuild`** (e portanto disparado por toda skill que invoca rebuild — `/model`, `/spec`, `/plan`, `/task`, `/implement`, `/gate-arch`, `/gate-stack`, `/ingest --from-core`, `/migrate-project`, etc.).

**Read-from-snapshot-only (token-efficient):** curator consome **apenas 3 fontes ja materializadas** — `{slug}-brain/_graph/index.yaml` (snapshot fresco), `{slug}-brain/AGENTS.md` (mapa textual ja regenerado pelo brain-map), `{repo-root}/AGENTS.md` (alvo; `CLAUDE.md` e symlink). **Nao re-le arquivos individuais** do Brain/core/. Custo: ~3 reads, ~100kB por disparo (vs ~50 reads, ~500kB se varresse filesystem).

**Mantem 4 elementos vivos:**
1. Linha `**Plugin:** dimmy-dev vX.Y.Z` (sincronizada com `metadata.yaml#plugin_version`).
2. Linha `**Briefing atual:** vX.Y.Z` (sincronizada com `briefing.md#version`).
3. Secao "Estrutura do Projeto" — reflete pastas/subpastas/arquivos materializados (Brain inteiro + App + core/ apontado). Cada linha tem comentario enxuto extraido de `node_index[node_id].canonical_description` populado pelo brain-map.
4. Secao "Pasta `core/` — Apontamentos Vivos" — tabela com artefatos `core/` apontados pelo briefing (`pointed_from_briefing: true`). Agrupa por `canonical_topic` quando >= 3 artefatos do mesmo tema.

**Modo `from-core` adicional:** quando invocado por `/ingest --from-core`, sincroniza tambem a tabela viva dentro do bloco "Apontamento Canonico para `core/{tema}/`" no `briefing/parts/<part>.md` correspondente.

**Modo `migration`:** quando invocado por `/migrate-project` no passo final, garante que `{repo-root}/AGENTS.md` (com `CLAUDE.md` symlink) reflita `metadata.yaml#plugin_version` apos a cadeia de migracoes concluir (historicamente migracoes esqueciam de atualizar essa linha — v1.9.0+ canoniza o passo).

**Read-only do Brain.** Escreve **apenas** em `{repo-root}/AGENTS.md` (e garante o symlink `CLAUDE.md` via ensure-symlink, INV-2) e `briefing/parts/<part>.md` (modo from-core). Edit cirurgico — preserva customizacoes do operador fora das secoes alvo. Idempotente. Trunk-only (em branch, reporta que `{repo-root}/AGENTS.md` reflete trunk canonico).

**v1.20.0+:** curator ganha 5o bloco canonico no `{repo-root}/AGENTS.md` (substrato real) — **secao "Pasta `_strategic/` — Mappings Vivos"** paralela a "Pasta `core/` — Apontamentos Vivos". Materializa tabela viva com SMs detectados no `node_index` (filtro `canonical_topic: strategic_mapping`), colunas: slug, densidade (do `sm_estimated_density`), estado (`canonical`/`pre-canonical`), apontado em. Secao **suprimida totalmente** quando `_strategic/` nao existe no projeto (lazy — zero ruido para quem nao usa SM).

### 5.8. empirical-bootstrap (v1.13.0+, renomeado em v1.15.0)

Agente que materializa **prova empirica sistematizada** em `core/{tema}/` a partir de descricao narrativa do operador. Acionado pela skill `/empirical {descricao}`.

**Fluxo canonico.** Operador descreve narrativamente o que quer testar (`/empirical vou testar raspagem do linkedin`). Agente **detecta arquetipo** entre os 13 canonicos A-M (A=Raspagem, B=Browser/Playwright, C=API/MCP, D=Processamento, E=UX, F=AI/LLM, G=Infra/Cloud, H=Pagamentos, I=Mensageria, J=Auth, K=Realtime, L=Geracao de conteudo, M=Freeform). Propoe estrutura recomendada com human-gate, cria arquivos via `Write` (hook injeta header canonico com `archetype` populado).

**Estado pre-canonical default.** Apos criacao, artefatos vivem em `core/{tema}/` sem apontamento no briefing — sem pressao temporal (aviso > 14 dias opcional, silenciavel via `silence_canonization_alert: true` no header, OR extensivel via `canonization_alert_extended_until`). Quando validado, operador roda `/canonize {tema}` para apontar no briefing — inclui **renomeacao on-canonization** quando engine canonical declarada no briefing diverge do tema atual (preserva genealogia via `previous_artifact_ids[]`).

**Protocolo canonico.** `_core/EMPIRICAL_PROTOCOL.md` + `_core/CORE_FOLDER_PROTOCOL.md`. Schema do header em `schemas/core/core-artifact-schema.md` (9 campos minimos + 6 opcionais via `schemas/core/empirical-archetype-schema.md`).

### 5.9. strategic-mapper + strategic-definer (v1.17.0+, path realocado em v1.20.0+)

Dupla de agentes que materializa **Strategic Mapping (SM)** — capacidade canonica **paralela e semanticamente distinta** ao Empirical Canonical. Onde Empirical captura prova de execucao validada em `core/{tema}/`, SM captura **modelo conceitual estruturado** em **`{repo-root}/_strategic/{slug-mapping}/`** (v1.20.0+, sibling de `core/` no repo root). Camada paralela transversal sem contrato pre-canonical -> canonical obrigatorio — SM pode permanecer paralelo ao projeto indefinidamente, removivel a qualquer momento sem afetar o substrato canonico em `{slug}-brain/`.

**strategic-mapper (cor `magenta`).** Cria SM com estrutura tripartite obrigatoria em `_strategic/{slug-mapping}/` via skill `/strategic-map <slug>`. Le briefing + glossario canonico do plugin + consulta 3 skills doutrinarias internas (`strategic-abstraction` declarando 4 invariantes, `strategic-mapping-folder-structure` declarando heuristica de densidade <8/8-20/>20kB, `strategic-abstraction-audit` operando auditoria agnostica pre-criacao com 7 findings). Anatomia tripartite: README.md raiz (sumario executivo + estrutura + cross-refs) + subpastas tematicas (decomposicao natural do dominio) + `_definitions/` (pasta reservada). Slug `_strategic` reservado (paralelo a `_definitions`) — bloqueado como argumento. **Lazy materialization de `_strategic/`** na primeira invocacao via `Write` em `{repo-root}/_strategic/.gitkeep`.

**strategic-definer (cor `cyan`).** Cria/atualiza definicoes canonicas em `_strategic/{slug-mapping}/_definitions/{termo-slug}.md` via skill `/strategic-def <slug-mapping> <termo>`. Consulta glossario canonico do plugin (`_core/PRODUCT_TAXONOMY_GLOSSARY.md`) + taxonomia de abstracao (`_core/ABSTRACTION/core/TAXONOMY.md`) + briefing + outras definicoes ja capturadas no mapping. Densidade canonica 1-3 paragrafos (limite 5). Atualiza secao "Definicoes ancoradas" do README do mapping automaticamente. Idempotente — oferece update/skip se termo ja existe.

**4 invariantes da abstracao estrategica (inviolaveis).** (1) Vocabulario canonico de mercado prevalece (DDD, TAM, JTBD, Strangler Fig, Three Horizons, etc.); (2) Prosa densa, nao bullets soltos; (3) Trade-offs explicitos com vantagens E desvantagens; (4) Ancoragem em definicoes para termos nao-triviais.

**Trajetoria de paths.** v1.17.0-v1.18.0 SM em `core/<slug-mapping>/` (raiz, lado a lado com Empirical); v1.19.0 em subpasta agregadora `core/_strategic/<slug-mapping>/`; v1.20.0+ em `_strategic/<slug-mapping>/` sibling de `core/` no repo root — separacao semantica completa eliminando colisao em que SM dentro de `core/` era interpretado como candidato a canonizacao. Hook PostToolUse v1.20.0+ varre `_strategic/**/*.md` via `is_strategic_artifact()` paralela a `is_core_artifact()` injetando header com `canonical_topic: strategic_mapping` forcado. Namespace no grafo preservado como `core:{id}` (decisao operador v1.20.0 para minimizar disruption — edges nao quebram).

**Capacidade opt-in puro.** Plugin funciona identicamente sem nunca chamar `/strategic-map` ou `/strategic-def`. Canonizacao para o briefing via `/canonize` (alias de `/ingest --from-core`) e opcional — SM pode permanecer pre-canonical indefinidamente.

**Protocolo canonico.** `_core/STRATEGIC_MAPPING_PROTOCOL.md` v1.2.0+. Schemas em `schemas/strategic-mapping/` v1.2 (mapping, definition, abstraction-audit). Templates em `templates/strategic-mapping-readme.md` e `templates/strategic-definition.md`.

### 5.10. Convenção de Cores nos Agentes (v1.5.0)

Cores no frontmatter dos agentes (`color:`) seguem **mapeamento canônico por fase + papel**, não preferência estética. Servem como pista visual rápida em listagens (`/agents`, logs, telemetria) e devem ser respeitadas em novos agentes. Divergência exige justificativa em PR ou changelog.

**Cores aceitas pelo Claude Code:** `red`, `green`, `yellow`, `blue`, `magenta`, `cyan`, `purple`, `orange`. Outras cores não são reconhecidas.

| Fase / categoria                   | Cor padrão | Justificativa                                                       |
|------------------------------------|------------|---------------------------------------------------------------------|
| Modeling — Wave 0 (enquadramento)  | `blue`     | Entrada do ciclo de modelagem                                       |
| Modeling — Wave 1 (restrições)     | `red`      | Restrições externas — alerta arquitetural                           |
| Modeling — Wave 2 (núcleo)         | `green`    | Núcleo semântico — fundação "viva"                                  |
| Modeling — Wave 3 (estrutura)      | `yellow`   | Estrutura organiza — cor neutra                                     |
| Modeling — Wave 4 (abstrações)     | `cyan`     | Fronteiras e variabilidade — cor "boundary"                         |
| Modeling — Wave 5 (experiência)    | `magenta`  | Experiência/UX — cor "criativa"                                     |
| Modeling — Wave 6 (execução)       | `blue`     | Operações em runtime — observabilidade/orquestração                 |
| Modeling — Wave 7 (plataforma)     | `yellow`   | Plataforma e custo — categoria estrutural                           |
| Modeling — Wave 8 (validação)      | `green`    | Fechamento + continuidade — verde como Wave 2 (ciclo se repete)     |
| Gates (architecture, stack)        | `red`      | Decisões "ponto de não retorno" — alerta consciente                 |
| Decision Axes Gate (DAG)           | `purple`   | Gate transversal a ondas — cor única                                |
| Phase 2 orchestrator               | `cyan`     | Reprocessamento + variabilidade pós-stack                           |
| Briefing — ingest                  | `blue`     | Captura inicial — cor "entrada"                                     |
| Briefing — foresight               | `green`    | Sugestões generativas — cor "criativa"                              |
| Briefing — radar                   | `yellow`   | Cobertura/diagnóstico — cor "estrutural"                            |
| Briefing — resolver                | `red`      | Resolução de bloqueio — cor "alerta"                                |
| Briefing — deepen                  | `orange`   | Briefing Depth Auditor (v1.48.0+) — captura de decisão aberta + transição briefing→modelagem; cor "transição" (espelha evolving-router) |
| Briefing — harness                 | `green`    | Cognitive Harness Designer (v1.21.0+) — sugestões generativas       |
| Briefing — system-planes           | `blue`     | System Integration Planes Designer (v1.21.0+) — entrada/topologia   |
| Briefing — security                | `red`      | Security Posture Designer (v1.27.0+) — alerta de segurança          |
| Briefing — devops                  | `yellow`   | DevOps & Delivery Architect (v1.44.0+) — plataforma/entrega; cor estrutural (como Wave 7 Platform e git-ops) |
| Briefing — compliance              | `red`      | Regulatory & Compliance Posture Designer (v1.68.0+) — obrigação regulatória como restrição externa imposta ao produto; cor de restrição (espelha Wave 1 e a Lente 20 Governance, seu lar de modelagem, e o `briefing-security`, seu par mecânico). Divergência de cor justificada: compliance e security compartilham a semântica de restrição, com recortes ortogonais (a obrigação x a mecânica de proteção) |
| Briefing — data-vision             | `cyan`     | Data & Analytics Vision Designer (v1.46.0+) — dados como fronteira semântica; cor "boundary" (espelha Wave 4 e impl-backend) |
| Briefing — council                 | `purple`   | Council Designer (v1.32.0+; topic dedicado datado v1.62.0+) — deliberação multi-perspectiva transversal |
| Briefing — product-vision          | `orange`   | Product Vision Writer — capacidade transversal pré-briefing; cor de transição/fluxo (compartilhada com briefing-deepen) |
| Briefing — architecture-vision     | `orange`   | Architecture Vision Writer (v1.43.0+) — visão arquitetural ponta a ponta pré-briefing; cor de transição/fluxo (família visão upstream, como product-vision/solution-design) |
| Briefing — product-tribunal        | `purple`   | Product Tribunal (v1.55.0+) — crítica adversarial multi-autoridade; família council |
| Briefing — architecture-tribunal   | `purple`   | Architecture Tribunal (v1.56.0+) — par técnico do Product Tribunal; mesmo motor `tribunal-protocol`; família council/tribunal |
| Briefing — completeness-audit      | `orange`   | Completeness Audit (v1.56.0+) — auditor de completude; família deepen (transição visão→modelagem) |
| Briefing — solution-design         | `orange`   | Solution Design Writer (v1.60.0+) — decupador técnico per-feature; família visão upstream; cor de transição/fluxo |
| Briefing — component-orchestration | `orange`   | Component Orchestration Writer (v1.62.0+) — mapeador da saga cross-componente; família visão upstream; cor de transição/fluxo |
| Briefing — product-defense         | `cyan`     | Product Defense Writer (v1.41.0+) — defesa verbal + léxico; grupo de Design |
| Briefing — brand-designer          | `magenta`  | Brand Designer (v1.41.0+) — identidade de marca; cor criativa       |
| Briefing — wireframe-extractor     | `yellow`   | Wireframe Extractor (v1.41.0+) — esqueleto estrutural; cor estrutural |
| Briefing — art-director            | `magenta`  | Art Director (v1.41.0+) — direção de arte de front-end; cor criativa |
| Briefing — brand-asset-producer    | `green`    | Brand Asset Producer (v1.41.0+) — geração de imagem; cor viva       |
| SDD — substrate                    | `blue`     | Consolidação base                                                   |
| SDD — slice                        | `green`    | Geração de spec — cor "criativa"                                    |
| SDD — planner                      | `yellow`   | Decomposição em tasks — estrutural                                  |
| SDD — stochastic                   | `magenta`  | Componentes estocásticos (LLM, agentes) — cor "criativa estendida"  |
| Implementing — orchestrator        | `blue`     | Coordenação                                                         |
| Implementing — frontend            | `magenta`  | UI/cliente — cor de experiência                                     |
| Implementing — backend             | `cyan`     | Serviço/fronteira                                                   |
| Implementing — executor            | `green`    | Execução real — cor "viva"                                          |
| Implementing — reviewer            | `red`      | Revisão crítica — cor "alerta"                                      |
| Implementing — devops              | `yellow`   | DevOps Engineer (v1.44.0+) — materialização de entrega (IaC/CI-CD/config); diverge da família Implementing por semântica de plataforma (espelha Briefing — devops e Wave 7) |
| Evolving — router                  | `orange`   | Decisão de rota (route/branch) — cor "transição"                    |
| Evolving — feature                 | `green`    | Adição de capacidade                                                |
| Evolving — bugfix                  | `red`      | Correção de defeito                                                 |
| Quality — qa-orchestrator          | `yellow`   | Coordenação de QA                                                   |
| Quality — qa-executor              | `green`    | Execução de testes                                                  |
| Quality — wave-reviewer            | `yellow`   | Revisão estrutural                                                  |
| Quality — spec-reviewer            | `yellow`   | Revisão estrutural                                                  |
| Transversal — brain-map            | `blue`     | Indexação/grafo                                                     |
| Transversal — claude-md-generator  | `purple`   | Geração de instruções — cor "transversal"                           |
| Transversal — gap-radar            | `red`      | Diagnóstico de lacunas — alerta                                     |
| Transversal — git-ops              | `yellow`   | Operações de git                                                    |
| Transversal — migrate-project      | `orange`   | Transição versionada — cor "transição"                              |
| Transversal — project-structure-curator (v1.9.0) | `blue`     | Indexação/mapa do AGENTS.md raiz vivo (com CLAUDE.md symlink) — sub-passo do /brain-map rebuild; cor de indexação/grafo (mesmo grupo de brain-map e dag-derive) |
| Transversal — project-init         | `green`    | Bootstrap                                                           |
| Transversal — self-improve         | `orange`   | Auto-evolução — cor "transição"                                     |
| Transversal — strategic-mapper     | `magenta`  | Materializa conhecimento estratégico estruturado (v1.17.0+)         |
| Transversal — strategic-definer    | `cyan`     | Define vocabulário controlado interno ao mapping (v1.17.0+)         |
| Transversal — empirical-bootstrap  | `cyan`     | Bootstrap de prova empírica em core/ — fronteira/entrada (v1.15.0+) |
| Transversal — dag-derive           | `blue`     | Derivação do DAG a partir do Portal — indexação/grafo (v1.35.0+)    |

**Onde validar.** O agente `plugin-coherence-check` em modo estrutural (`--structural`, `--full`) audita divergências de cor por fase/papel como categoria operacional (severidade `medium` — aviso de drift estético-semântico, não bloqueante).

**Referência cruzada.** Esta tabela tem espelho operacional em `CLAUDE.md` do plugin (seção "Convencao de cores nos agentes") — o Playbook é a fonte canônica; CLAUDE.md replica para consumo do agente de implementação do plugin. Alterações na convenção exigem propagação síncrona em ambos os arquivos (regra geral de propagação `_core/` ↔ CLAUDE.md, ver §13).

---
