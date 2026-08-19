# Schema: `brain.db` — Grafo do Brain em SQLite (fonte derivada)

**Tipo:** Schema do índice derivado materializado (substrato do grafo do Brain)
**Introduzido em:** v1.34.0
**Schema version do grafo:** `1.13` (v1.111.0+ — **Causa Com Nome**: `no_baseline` no CHECK de `stale_reason`; sem linha de base o motor deixa de AFIRMAR `content_changed`, e `content_touched` deixa de marcar como movido todo tema recem-canonizado. Historico: `1.12` em v1.98.0 (`finding_closed_by`); `1.11` em v1.95.0 (`target_is_directory` em `broken_cause`); `1.10` (v1.90.0+ — **Canonizacao de Mao Dupla**: `maintained_by` no roster, `partial_canonization`, `.coreignore`. Historico: `1.9` em v1.89.0+ — **Piso de Conteudo**: `edge_empirical_meta.drift_floored_by_content`, e a severidade de drift deixa de ser aritmetica pura de versao. Historico: `1.8` em v1.84.0+ — **Semantica de Status**: `edges.target_content_sha` (linha de base do conteudo relevante, `.db`-only), `edges.target_class`, CHECK proprio em `stale_reason`, e o split `content_changed` x `semantic_drift` — `touch` deixa de ser drift. Historico: `1.7` em v1.77.0 — `target_section` na identidade da aresta + `finding_returned_to` no CHECK + caminho de upgrade de schema; `1.6` em v1.71.0 — Graph Integrity 360: track path-derivada, sufixo `@{branch_slug}` no node_id de branch, `canonical_divergences_index` emitido, extras do namespace `core:` projetados. Alinhado com `schemas/_graph/graph-snapshot-schema.md#schema-versioning-v130` e com `SCHEMA_VERSION` em `hooks/brain_rebuild.py`. Historico: `1.5` em v1.69.0 — canonização track-aware; `1.4` em v1.67.0 — split de `broken_cause`; `1.3` em v1.34.0 — migração para SQLite)
**Gerado por:** `brain-map` (agente, modo `rebuild`)
**Localização:** `{project-slug}-brain/_graph/brain.db` (um `.db` por projeto, versionado no repo do projeto)
**Referências canônicas:** `schemas/_graph/edge-schema.md` (campos por edge), `schemas/_graph/graph-snapshot-schema.md` (índices + header), `_core/ANCHOR_RESOLUTION_PROTOCOL.md` (resolução de path, status, hash determinista)

---

## Propósito e doutrina

A partir de v1.34.0 o grafo do Brain é materializado como um **índice SQLite derivado dos `.md`** — `{brain}/_graph/brain.db`. Ele substitui a fonte-de-verdade dos contadores/índices que antes viviam à mão em `edges.yaml`/`index.yaml`.

**Contrato canônico (inviolável):**

1. **Fonte da verdade = os `.md` do Brain.** O `.db` é **sempre reconstruível** a partir do frontmatter dos artefatos; nunca é editado à mão. (Princípio "no reverse writes" — o índice nunca escreve na fonte.)
2. **`.db` = fonte derivada; `edges.yaml` + `index.yaml` = projeção read-only.** O `brain-map` gera os dois YAMLs **a partir do `.db`** para preservar (a) diffabilidade no git e (b) a interface de leitura dos ~50 consumidores graph-first do plugin, que continuam lendo `edges.yaml`/`index.yaml` sem mudança. Só `brain-map` (gerador) e as skills `brain-query`/`brain-trend`/`brain-graph-export` consultam o `.db` via SQL.
3. **Contadores derivados.** Toda contagem (`edges_total`, `deliveries_*`, `edges_by_type`, ...) é `SELECT count(*)` — impossível divergir de si mesma. Elimina o drift de contadores mantidos à mão.
4. **Incremental por SHA-256.** A ingestão só re-parseia arquivos cujo hash mudou (tabela `files`). Rebuild deixa de reprocessar o Brain inteiro a cada vez.
5. **History ilimitado no `.db`.** Snapshots por run vivem na tabela `snapshots` (não mais rotação de 10 YAMLs em `_graph/history/`).

**Versionamento:** o `.db` é binário e versionado no repo do projeto (sobe junto com o Brain). Um `.gitattributes` (`*.db binary linguist-generated`) garante diffs/merges sãos. Os YAMLs projetados continuam versionados ao lado (diffabilidade textual). Em conflito de merge do `.db`, a resolução canônica é `rebuild` (regenera do `.md` — a fonte).

**Runtime:** `sqlite3` CLI (universal em macOS/Linux) OU Python `sqlite3` stdlib. Zero dependência externa. WAL mode habilitado (`PRAGMA journal_mode=WAL`) para robustez de concorrência; o `_core/SESSION_HEARTBEAT_PROTOCOL.md` continua protegendo a edição concorrente dos artefatos `.md` (não do `.db`, que tem lock próprio).

---

## DDL canônico

```sql
-- ===========================================================================
-- brain.db — schema canônico v1.34.0
-- Todas as datas são ISO-8601 TEXT. Booleanos são INTEGER 0/1.
-- ===========================================================================
PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;

-- Metadados do snapshot corrente (1 linha; espelha o header YAML) -----------
CREATE TABLE meta (
  k TEXT PRIMARY KEY,            -- schema_version | generator_run_id | generated_at
                                 -- v1.120.0+: artifact_integrity_high (contagem de avisos `high` do ultimo
                                 --   rebuild) | artifact_integrity_classes (roster CSV das classes — o nome
                                 --   e o que torna a mensagem acionavel; 'N avisos' nao diz o que fazer)
                                 --   | metadata_top_keys (CSV das chaves de topo do metadata.yaml na rodada
                                 --   anterior — a linha de base sem a qual `metadata_key_vanished` nao tem
                                 --   contra o que comparar)
  v TEXT NOT NULL                -- | active_track_type | active_track_branch_slug
);                               -- | project_slug | plugin_version | previous_run_id

-- Arquivos varridos: HABILITA incremental (sha256) + status (mtime) ---------
CREATE TABLE files (
  path TEXT PRIMARY KEY,         -- path relativo ao Brain root
  sha256 TEXT NOT NULL,          -- hash do conteúdo (incremental: só re-parseia se mudou)
  mtime TEXT NOT NULL,           -- last_modified ISO-8601 (base do cálculo de status)
  last_seen_run_id TEXT NOT NULL,
  is_core INTEGER NOT NULL DEFAULT 0  -- 1 se sob {repo-root}/core/ (fora do Brain root)
);

-- Nodes semânticos (node_index) ---------------------------------------------
-- v1.71.0+ — GRAMÁTICA DA PK: um artefato de BRANCH sufixa o node_id com
-- `@{branch_slug}` (slug CANÔNICO, sem o prefixo cronológico `NNN-` da pasta):
--   trunk  -> "modeling:lens-01-domain"
--   branch -> "modeling:lens-01-domain@checkout"
-- Motivo: `node_id` é PRIMARY KEY e o gêmeo de branch colidia com o do trunk. Como a
-- ingestão faz UPSERT, o trunk sobrescrevia a branch em silêncio — o artefato da branch
-- sumia da tabela `nodes` e os edges dele ficavam com `from_node_id`/`to_node_id` NULL
-- (caindo no fallback path-based do hash de id). O sufixo torna os dois gêmeos linhas
-- distintas. Nenhuma coluna nova: `track`/`branch_slug` abaixo continuam carregando a
-- dimensão, agora DERIVADA DO PATH (não mais carimbada com a track ativa do rebuild).
-- As tabelas path-keyed (`files`, `cohesive_set_parts`, `node_pointed_from_anchors.
-- anchor_path`) e as views de adjacência (`v_forward_index`/`v_reverse_index`, que
-- projetam `from_path`/`to_path`) são INALTERADAS. `node_previous_paths.node_id` e
-- `node_core_meta.node_id` seguem a nova gramática por FK.
CREATE TABLE nodes (
  node_id TEXT PRIMARY KEY,      -- "{phase}:{frontmatter.id}[@{branch_slug}]" | "core:{id}" | "plugin_core:{slug}"
  current_path TEXT NOT NULL,
  namespace TEXT NOT NULL,       -- briefing|modeling|sdd|gate|core|plugin_core|reviews|...
  track TEXT NOT NULL DEFAULT 'trunk',
  branch_slug TEXT,
  last_seen_run_id TEXT NOT NULL,
  canonical_description TEXT     -- OPCIONAL (v1.34.0: só quando o path não basta; ver Verbosidade)
);

CREATE TABLE node_previous_paths (   -- previous_paths[] (máx 5, FIFO) — sobrevive renames
  node_id TEXT NOT NULL REFERENCES nodes(node_id) ON DELETE CASCADE,
  path TEXT NOT NULL,
  ord INTEGER NOT NULL,          -- 0 = mais recente
  renamed_at_run_id TEXT,
  renamed_at TEXT,
  PRIMARY KEY (node_id, ord)
);

-- v1.69.0+ (Canonize 360): `track`/`branch_slug` de um node `core:` NÃO ganham
-- coluna própria aqui — vivem em `nodes` (acima) e passam a ser DERIVADOS de
-- `node_pointed_from_anchors` (prefixo `briefing/branches/{NNN}-{slug}/` ⇒ branch;
-- `branch_slug` canônico SEM o prefixo numérico; anchors mistos ⇒ trunk-dominante).
-- O artefato `core/` em si permanece GLOBAL — só o apontamento é track-aware.
CREATE TABLE node_core_meta (        -- 15 campos extras do namespace core: (só is_core nodes)
  node_id TEXT PRIMARY KEY REFERENCES nodes(node_id) ON DELETE CASCADE,
  core_artifact_id TEXT,
  core_kind TEXT,                -- mockup|empirical_report|decisions_log|data_sample|freeform
  canonical_topic TEXT,
  created_at TEXT,
  last_updated_at TEXT,
  briefing_version_at_creation TEXT,
  briefing_version_at_last_update TEXT,
  pointed_from_briefing INTEGER, -- 0/1
  incoming_anchors_count INTEGER DEFAULT 0,
  outgoing_anchors_count INTEGER DEFAULT 0,
  validation_errors TEXT,        -- JSON array
  validation_warnings TEXT       -- JSON array
);
CREATE TABLE node_pointed_from_anchors (  -- pointed_from_anchors[] do header core/
  node_id TEXT NOT NULL REFERENCES nodes(node_id) ON DELETE CASCADE,
  anchor_path TEXT NOT NULL,
  PRIMARY KEY (node_id, anchor_path)
);

-- Edges: a tabela central (1 linha por edge) --------------------------------
CREATE TABLE edges (
  id TEXT PRIMARY KEY,           -- "edge-" + sha256("{from_node_id}|{to_node_id}|{type}|{source_section}")[:12]
  from_path TEXT NOT NULL,       -- (fallback "{from}|{to}|{type}|{source_section}" quando node_id null)
  to_path TEXT NOT NULL,
  from_node_id TEXT,             -- nullable (artefato sem frontmatter id)
  to_node_id TEXT,
  type TEXT NOT NULL,            -- ver CHECK abaixo (catálogo EdgeType)
  source_section TEXT,
  target_section TEXT,
  bidirectional_pair TEXT,       -- id do edge reverso; null p/ 1-via
  created_at TEXT NOT NULL,      -- preservado entre runs (idempotência)
  last_verified_at TEXT NOT NULL,
  status TEXT NOT NULL,          -- valid | broken | stale
  stale_reason TEXT,             -- v1.111.0: null | 'content_changed' | 'semantic_drift' | 'phase2_reprocessing' | 'no_baseline'
                                 -- (CHECK proprio desde v1.84.0 — ate a 1.7 so `broken_cause` tinha um, e a
                                 -- assimetria deixava qualquer string entrar aqui)
  broken_cause TEXT,             -- null | 'artifact_not_found' | 'section_not_found' | 'target_block_undeclared' (v1.120.0+) | 'target_is_directory' (v1.67.0+; set na ingestão quando broken)
  target_content_sha TEXT,       -- v1.84.0: sha do conteúdo RELEVANTE do alvo na última vez que este edge
                                 -- esteve `valid`. Com `target_section`: COMPOSTO `{sha_da_fatia}:{sha_do_arquivo}`;
                                 -- sem seção: o sha do arquivo. **CARREGADO ADIANTE** enquanto o edge está
                                 -- stale/broken — sem isso, a rodada seguinte compararia o alvo com ele mesmo e o
                                 -- stale se curaria sozinho sem que nada tivesse sido lido. `.db`-only (NÃO
                                 -- projetado): é insumo de comparação entre rodadas, não dado de consulta.
  target_class TEXT,             -- v1.84.0: null | 'exists_unindexed' | 'external' | 'unverifiable'.
                                 -- "fora do índice" deixa de ser sinônimo de "não existe": o alvo pode EXISTIR e
                                 -- só não ser `.md` (`metadata.yaml`), ser deliberadamente externo
                                 -- (`consults_canonical` → artefato do plugin) ou não ter sido verificável.
                                 -- Edge com classe é sempre `valid` (não há mtime/sha para comparar).
  discovery_kind TEXT NOT NULL,  -- frontmatter|anchor_refs|revision_adr|inline_link|manual
  discovered_in TEXT NOT NULL,
  track TEXT NOT NULL DEFAULT 'trunk',
  branch_slug TEXT,
  CHECK (from_path <> to_path),  -- Regra 6: sem auto-edge
  CHECK (type IN (
    'source','consumer','domain_ref','behavior_ref','data_ref','contract_ref',
    'adr_ref','component_ref','event_ref','nfr_ref','privacy_ref','threat_ref',
    'invariant_ref','slo_ref','depends_on','invalidates','supersedes','covers',
    'tested_by','derived_from','sibling_of','empirical_anchor',
    'empirical_anchor_reverse','consults_canonical','finding_returned_to'
  )),
  CHECK (status IN ('valid','broken','stale')),
  CHECK (broken_cause IS NULL OR broken_cause IN ('artifact_not_found','section_not_found','target_block_undeclared','target_is_directory')),
  CHECK (stale_reason IS NULL OR stale_reason IN ('content_changed','semantic_drift','phase2_reprocessing','no_baseline')),
  CHECK (target_class IS NULL OR target_class IN ('exists_unindexed','external','unverifiable'))
);
CREATE INDEX idx_edges_from ON edges(from_path);
CREATE INDEX idx_edges_to   ON edges(to_path);
CREATE INDEX idx_edges_type ON edges(type);
CREATE INDEX idx_edges_status ON edges(status);

-- stale_history por edge (persistente entre runs — auditoria longitudinal) ---
CREATE TABLE edge_stale_history (
  edge_id TEXT PRIMARY KEY REFERENCES edges(id) ON DELETE CASCADE,
  first_stale_detected_at TEXT,
  last_stale_detected_at TEXT,
  first_broken_detected_at TEXT,
  last_broken_detected_at TEXT,
  last_resolved_at TEXT,
  consecutive_stale_runs INTEGER DEFAULT 0,
  consecutive_broken_runs INTEGER DEFAULT 0,
  total_stale_episodes INTEGER DEFAULT 0,
  total_broken_episodes INTEGER DEFAULT 0
);

-- Metadados condicionais por tipo -------------------------------------------
CREATE TABLE edge_empirical_meta (   -- só type IN (empirical_anchor, empirical_anchor_reverse)
  edge_id TEXT PRIMARY KEY REFERENCES edges(id) ON DELETE CASCADE,
  core_artifact_briefing_version_at_last_update TEXT,
  briefing_version_current TEXT,
  drift_detected INTEGER,        -- 0/1
  drift_magnitude TEXT,
  drift_severity TEXT            -- info|medium|high|critical|null
  drift_floored_by_content INTEGER -- v1.89.0: 1 quando a severidade foi PISADA em `info` porque a secao
                                 -- ancorada do briefing NAO mudou desde o carimbo (sinal: a aresta
                                 -- `empirical_anchor_reverse` nao esta em `semantic_drift`). A escada de
                                 -- versao permanece como TETO; este e o PISO que faltava. `drift_magnitude`
                                 -- NAO e apagado — a distancia de versao continua reportada.
);
CREATE TABLE edge_consults_meta (    -- só type = consults_canonical
  edge_id TEXT PRIMARY KEY REFERENCES edges(id) ON DELETE CASCADE,
  consultation_context TEXT,
  outcome TEXT,                  -- modeled|deferred|discarded
  approved_at TEXT,
  plugin_version_at_consultation TEXT,
  consultation_kind TEXT,        -- ver §sub-tipos em edge-schema.md
  portal_version_at_consultation TEXT,
  archetype_identified TEXT,
  axis_combination_coherence TEXT,  -- coherent|acceptable|antipattern|invalid_override|null
  stack TEXT                     -- v1.33.0+ slug da stack; null fora de stack-refinement
);

-- notes / raw_snippet: auditoria ON-DEMAND (Verbosidade: fora do YAML enxuto) -
CREATE TABLE edge_finding_meta (      -- só type = finding_returned_to (v1.77.0+)
  edge_id TEXT PRIMARY KEY REFERENCES edges(id) ON DELETE CASCADE,
  finding_ref TEXT,
  finding_state TEXT,                -- aberto | absorvido | recusado
  refusal_rationale TEXT,            -- obrigatório quando finding_state='recusado';
                                     -- recusa sem racional CONTA COMO 'aberto' (wave-reviewer 5.16)
  emitted_by TEXT,                   -- o relatório que devolveu o achado
  emitted_at TEXT,
  owner_phase TEXT                   -- v1.121.0+: briefing|modeling|gate|dag|sdd|impl|operator|external
                                     -- A FASE que deve absorver o achado. O campo existia só em
                                     -- `suggested_actions[]`, um bloco que NÃO vira aresta — de modo
                                     -- que a capacidade "premissas expiradas" (v1.93.0), construída
                                     -- para responder *"a fase-dona já executou desde a devolução?"*,
                                     -- não tinha como computar a resposta: 3 leitores, 2 declarações
                                     -- de schema, ZERO emissores no motor. `operator` e `external`
                                     -- não são fases da pipeline — são donos que nenhuma lente e
                                     -- nenhuma fatia pode executar, e somá-los às fases num gate de
                                     -- produção ensina o override por hábito.
);

CREATE TABLE edge_audit (
  edge_id TEXT PRIMARY KEY REFERENCES edges(id) ON DELETE CASCADE,
  raw_snippet TEXT,              -- excerto que comprova o edge — NÃO projetado no edges.yaml enxuto
  notes TEXT
);

-- Conjuntos coesos P19 (recursivo) ------------------------------------------
CREATE TABLE cohesive_sets (
  cohesive_set_id TEXT PRIMARY KEY,   -- "cs-" + sha256("{index-path}|{split_axis}")[:12]
  parent TEXT NOT NULL,
  split_axis TEXT NOT NULL,      -- applications|clients|phases|parts
  total_parts INTEGER NOT NULL,
  detected_in_run_id TEXT NOT NULL,
  last_seen_in_run_id TEXT NOT NULL
);
CREATE TABLE cohesive_set_parts (
  cohesive_set_id TEXT NOT NULL REFERENCES cohesive_sets(cohesive_set_id) ON DELETE CASCADE,
  part_path TEXT NOT NULL,
  ord INTEGER NOT NULL,
  PRIMARY KEY (cohesive_set_id, part_path)
);

-- Snapshots por run (HISTORY ILIMITADO — substitui _graph/history/*.yaml) ----
CREATE TABLE snapshots (
  run_id TEXT PRIMARY KEY,
  generated_at TEXT NOT NULL,
  active_track_type TEXT NOT NULL,
  active_track_branch_slug TEXT,
  totals_json TEXT NOT NULL,     -- {edges_total, edges_by_type{}, edges_by_status{}, artifacts_indexed, ...}
  metrics_json TEXT              -- métricas agregadas p/ brain-trend (drift velocity, hot-spots, ...)
);

-- Transições de status (delta por run — projetado como *_transitions[] no ------
-- index.yaml; populado por upsert_all a partir de compute_transitions) --------
CREATE TABLE transitions (
  run_id TEXT NOT NULL,
  edge_id TEXT NOT NULL,
  kind TEXT NOT NULL,            -- stale|broken|resolved
  transition TEXT NOT NULL,      -- 'valid -> stale' | 'valid -> broken' | 'stale -> valid' | ...
  previous_status TEXT,
  previous_run_id TEXT,
  cause TEXT,                    -- section_not_found|artifact_not_found (broken)
                                 -- content_changed|semantic_drift|phase2_reprocessing|no_baseline (stale, v1.111.0)
  detected_at TEXT NOT NULL,
  PRIMARY KEY (run_id, edge_id, kind)
);
-- (v1.63.0) A tabela `briefing_graph_drift` foi REMOVIDA: era declarada mas
-- nunca populada nem consultada (sem produtor nem consumidor) — schema honesto.
```

### VIEWs — os índices derivados (queries, não tabelas-fonte)

```sql
-- forward_index / reverse_index
CREATE VIEW v_forward_index AS
  SELECT from_path AS artifact, id AS edge_id, to_path AS "to", type FROM edges;
CREATE VIEW v_reverse_index AS
  SELECT to_path AS artifact, id AS edge_id, from_path AS "from", type FROM edges;

-- brokenness_index
CREATE VIEW v_brokenness AS
  SELECT from_path AS artifact, id AS edge_id, to_path AS "to", status,
         CASE WHEN status='broken'
              THEN COALESCE(broken_cause,'artifact_not_found')
              WHEN status='stale'
              THEN COALESCE(stale_reason,'content_changed') END AS cause
  FROM edges WHERE status IN ('broken','stale');

-- edges_by_type (+ contagem)
CREATE VIEW v_edges_by_type AS
  SELECT type, count(*) AS count,
         sum(status='valid')  AS valid,
         sum(status='stale')  AS stale,
         sum(status='broken') AS broken
  FROM edges GROUP BY type;

-- orphan_artifacts (sem incoming edge)
CREATE VIEW v_orphans AS
  SELECT f.path AS artifact FROM files f
  WHERE f.is_core = 0
    AND NOT EXISTS (SELECT 1 FROM edges e WHERE e.to_path = f.path);

-- core_drift_index (empirical_anchor com drift)
-- v1.69.0+: projeta tambem e.track / e.branch_slug — DERIVADOS por-anchor na
-- ingestão (ver `nodes`/`edges` acima). Num anchor de branch,
-- m.briefing_version_current e a versão do branch-briefing, não a do trunk.
-- v1.71.0+ — CONFERIDO contra o engine: as 11 colunas abaixo são EXATAMENTE as que
-- `emit_index_yaml` seleciona e projeta em `core_drift_index[]`, na mesma ordem
-- (`edge_id`, `from`, `from_section`, `to`, `to_node_id`, `track`, `branch_slug`,
-- `briefing_version_current`, `core_artifact_briefing_version_at_last_update`,
-- `drift_magnitude`, `drift_severity`), mais o `suggested_action` determinístico
-- montado no emit. Nenhum eixo de TEMPO entra aqui: `drift_magnitude_days` e a
-- severidade-por-tempo continuam FORA da view por decisão de doutrina (v1.64.0 —
-- wall-clock é overlay de LEITURA; materializá-lo apodreceria a idempotência do golden).
-- Consumidor que queira escalar por tempo deriva de `node_core_meta.last_updated_at`.
CREATE VIEW v_core_drift AS
  SELECT e.id AS edge_id, e.from_path AS "from", e.source_section AS from_section,
         e.to_path AS "to", e.to_node_id, e.track, e.branch_slug,
         m.briefing_version_current, m.core_artifact_briefing_version_at_last_update,
         m.drift_magnitude, m.drift_severity
  FROM edges e JOIN edge_empirical_meta m ON m.edge_id = e.id
  WHERE e.type = 'empirical_anchor' AND m.drift_detected = 1;

-- contadores canônicos (derivados — impossível divergir)
CREATE VIEW v_totals AS
  SELECT (SELECT count(*) FROM edges) AS edges_total,
         (SELECT count(*) FROM edges WHERE status='valid')  AS valid,
         (SELECT count(*) FROM edges WHERE status='stale')  AS stale,
         (SELECT count(*) FROM edges WHERE status='broken') AS broken,
         (SELECT count(*) FROM files WHERE is_core=0) AS artifacts_indexed;
```

---

## Cálculo de status em SQL (de `ANCHOR_RESOLUTION_PROTOCOL.md` §4)

O status depende do **mtime do filesystem** (não é derivável só do relacional) — por isso a tabela `files` persiste `mtime`. Na ingestão, para cada edge:

- **`broken`** — `to_path` não existe em `files` (artefato ausente) OU `target_section` não encontrada no `to_path` (a checagem de seção é feita na ingestão, gravando o resultado).
- **`stale`** — `to_path` existe + seção existe, `files.mtime(to) > files.mtime(from)` **E o conteúdo relevante mudou** (v1.84.0). O mtime deixa de ser suficiente: ele é a *condição de entrada* na decisão, não o veredito.
  - **`stale_reason='semantic_drift'`** — a **fatia da seção ancorada** mudou. É o caso que exige reler o trecho antes de seguir.
  - **`stale_reason='content_changed'`** — o arquivo mudou **fora** da seção ancorada, ou não há seção.
  - **`stale_reason='no_baseline'`** (v1.111.0+) — **não há linha de base com que comparar.** Estado próprio, e não um sub-caso de `content_changed`: o edge acabou de existir, e dizer *"o conteúdo mudou"* é afirmar algo que ninguém observou. O status continua `stale` (a âncora merece releitura); o que muda é a **causa declarada**, que é o que o leitor usa para priorizar. **Nunca conta como `content_touched`.**
  - **`stale_reason='phase2_reprocessing'`** (§4.1, benigno): quando o `to` é uma das **15** lentes Phase-2-elegíveis. Tem precedência sobre as duas causas acima, mas **não sobre o touch** — até a 1.7, até um `touch` numa lente elegível virava `phase2_reprocessing`.
- **`valid`** — `to_path` existe + seção existe + (`mtime(to) <= mtime(from)` **OU** o conteúdo relevante está intacto: **`touch` não é drift**).

> **A linha de base é por EDGE, não por arquivo (v1.84.0).** `edges.target_content_sha` é gravado quando o edge computa `valid` e **carregado adiante** enquanto ele está stale/broken. A alternativa óbvia — comparar contra `files.sha256` da rodada anterior — **não funciona**: aquela tabela é reescrita a cada rebuild independentemente do status do edge, então o stale se curaria sozinho na rodada seguinte, sem que ninguém tivesse lido nada.
>
> **Sem linha de base, a causa é `no_baseline` — nunca `semantic_drift`, e (desde a v1.111.0) nunca `content_changed`.** Afirmar que a seção mudou exige tê-la visto antes; afirmar que o *arquivo* mudou exige a mesma coisa. É o caso da primeira rodada após qualquer recriação do `.db`, e é o caso de **todo edge recém-criado** — inclusive o `empirical_anchor_reverse` que o `/canonize` acabou de materializar. Tratá-lo como `content_changed` fazia **todo tema recém-canonizado** aparecer como movido, que são exatamente os temas que menos precisam de releitura.

`consults_canonical` NÃO computa `stale` por mtime (o `_core/` do plugin evolui por SemVer) — e passa a carregar **`target_class='external'`** (v1.84.0), tornando a exclusão visível. Até a 1.7 este schema prometia `broken` se removido e o engine devolvia `valid` **incondicionalmente**, sem sequer usar o `plugin_root` que já recebia; a classe registra o que de fato acontece.

**Alvo fora do índice ≠ alvo inexistente (v1.84.0).** Quando a resolução esgota e o `to_path` não está em `files`, o engine faz **stat** (com guard anti-traversal por `realpath` **dos dois lados** — comparar `realpath` do alvo contra `abspath` da raiz falha em qualquer raiz sob symlink, como `/var` → `/private/var` no macOS, e recusa tudo em silêncio):

| `target_class` | Quando | Status |
|---|---|---|
| `exists_unindexed` | o arquivo EXISTE mas não entrou no scan (não é `.md` — `metadata.yaml` é o caso canônico) | `valid` (sem mtime/sha comparável, nunca stale) |
| `external` | alvo deliberadamente fora do Brain (`consults_canonical` → `_core/` do plugin) | `valid` |
| `unverifiable` | o stat não foi possível (permissão, erro de IO) | `valid` com a classe — **jamais `broken` por não ter conseguido olhar** |

Alvo que realmente não existe continua `broken/artifact_not_found`.

Regras preservadas: id determinista (sha256[:12]); `from_path <> to_path` (CHECK); track-aware (`track`/`branch_slug`); idempotência (mesmo estado → mesmo `.db` módulo timestamps).

---

## Manutenção de `stale_history` (idêntica à doutrina atual)

A cada rebuild, o `brain-map` atualiza `edge_stale_history` deterministicamente conforme `edge-schema.md:151-161` (valid→stale, stale→broken preservando `first_stale`/`total_stale`, →valid zerando consecutivos mas preservando `total_*`). Persistente entre runs (independe de quantos snapshots sobrevivem).

---

## Contrato de projeção `.db → YAML` (o que o `brain-map` gera)

Após materializar o `.db`, o `brain-map` **projeta**:

- **`edges.yaml`** (enxuto) — 1 entrada por edge com **apenas** os campos que os consumidores usam em runtime: `id`, `from`, `to`, `from_node_id`, `to_node_id`, `type`, `source_section`, `target_section`, `bidirectional_pair`, `created_at`, `last_verified_at`, `status`, **`stale_reason`** (v1.84.0), **`target_class`** (v1.84.0), `metadata.{track,branch_slug}`. **`target_content_sha` NÃO é projetado** — é insumo de comparação entre rodadas, não dado de consulta. **Removidos do YAML** (vivem só no `.db`): `evidence.raw_snippet`, `metadata.notes` (tabela `edge_audit`, auditoria on-demand), `stale_history` verboso por edge (tabela `edge_stale_history` — o brain-trend lê do `.db`). O bloco **`totals`** (contadores agregados: `edges_total`, `edges_by_type`, `edges_by_status`, `artifacts_indexed`) vive no **header do `edges.yaml`** (`_emit_header_lines(kind="edges")`), **não** no `index.yaml` — nenhum consumidor lê `index.yaml#totals` (auditado por grep sobre `agents/`+`skills/`+`schemas/` em v1.63.0; o único `totals` do plugin é o do header de `edges.yaml`).
- **`index.yaml`** (enxuto) — chaves top-level do contrato, projetadas das VIEWs/tabelas: `node_index`, `forward_index`, `reverse_index`, `brokenness_index`, `edges_by_type`, `orphan_artifacts`, `cohesive_sets`, **`core_drift_index`** (v1.63.0 — agora **emitido**, ver abaixo), **`core_index`** (v1.64.0 — roster completo de core/, ver abaixo), **`lens_portal_consultation_index`** (v1.65.0 — consultas de portal por lente, ver abaixo), **`dependency_cycles`** (v1.63.0 — agora **emitido**, ver abaixo), **`canonical_divergences_index`** (v1.71.0 — agora **emitido**, ver abaixo). `canonical_description` só onde presente (opcional). **`edges_by_type_index` (o bloco rico com `diff_hint`) deixa de ser materializado no YAML** — passa a ser query no `.db` quando o brain-trend precisa; o `index.yaml` mantém o `edges_by_type` simples (mapa type→lista de ids) para os consumidores. **Guard de contrato (v1.63.0+):** `_run_index_self_check` (ligado com `--self-check`) afirma que o `index.yaml` emitido contém TODAS essas chaves top-level (incluindo `core_index` em v1.64.0 e `lens_portal_consultation_index` em v1.65.0); falha → `exit 1` + stderr.
  - **`core_drift_index[]` (v1.63.0 — emitido, version-based).** Projetado de `v_core_drift` (edges `empirical_anchor` com `drift_detected=1`), com os campos da view na ordem: `edge_id`, `from`, `from_section`, `to`, `to_node_id`, `briefing_version_current`, `core_artifact_briefing_version_at_last_update`, `drift_magnitude`, `drift_severity` + um `suggested_action` determinístico. O drift compõe **distância de versão** (teto) com **sinal de conteúdo** (piso, v1.89.0+): a severidade é rebaixada a `info` quando a aresta `empirical_anchor_reverse` daquele par mostra que a **seção ancorada do briefing não mudou** desde o carimbo — a pergunta certa é *"o briefing mudou ONDE este artefato aponta?"*, e o instrumento é o `semantic_drift` da v1.84.0, que já compara a fatia da seção em separado do arquivo. Até a v1.88.0 era **puramente version-based**, e o efeito foi medido três vezes em experimento controlado: um único bump MINOR levou o índice de 86 para 546 linhas, movendo 529 delas de `medium` para `high`, **sem que um byte de nenhum tema divergisse**; um bump PATCH, com os mesmos temas e o mesmo grafo, moveu zero. Pior, dois mecanismos do mesmo plugin pediam coisas opostas — a regra `OWNED` obriga a bumpar MINOR quando há seção nova, e o índice respondia a cada bump honesto com uma escalada em massa: **o projeto disciplinado vivia em `high` permanente; o que nunca bumpa vivia com o índice limpo enquanto divergia em silêncio.** A aritmética de versão permanece (SemVer `MAJOR.MINOR.PATCH`; `drift_detected=1` sse `briefing.version` corrente > `core_artifact.briefing_version_at_last_update`; ladder de severidade `info`/`medium`/`high`/`critical` dos defaults de `_core/CORE_FOLDER_PROTOCOL.md#thresholds`, override por eixo de versão em `metadata.yaml#core_drift_thresholds`). **`drift_magnitude_days` e a severidade-por-tempo NÃO são materializados** — são **overlay de leitura do consumidor** (a view `v_core_drift` já os exclui). Vazio → `core_drift_index: []`. Populado por `edge_empirical_meta` (só os forward `empirical_anchor`), `node_core_meta` e `node_pointed_from_anchors`, materializados a partir do conjunto de `core/**/*.md` **canonizado** (header `pointed_from_briefing: true`) — nodes `core:{core_artifact_id}` de primeira classe (os não-canonizados seguem a política referenced-only).
  - **Canonização track-aware no `core_drift_index[]` e no `core_index[]` (v1.69.0 — schema `1.5`).** O `{repo-root}/core/` continua **GLOBAL e não track-scoped** (uma cópia por tema, sem overlay esparso de branch); o que se tornou track-aware é o **apontamento**. Cada entrada de `core_drift_index[]` ganha `track`/`branch_slug` **derivados por-anchor** (projetados de `edges.track`/`edges.branch_slug`, agora expostos pela view `v_core_drift`), e um artefato ancorado em branch compara sua `briefing_version_at_last_update` contra a versão do **branch-briefing** daquela branch — não a do trunk (fallback para a do trunk quando o `branch-briefing.md` não é legível; nunca drift falso). Cada entrada de `core_index[]` ganha `track`/`branch_slug` pelo **rollup** dos `pointed_from_anchors[]` (todos os anchors de branch do mesmo slug ⇒ `branch`; sem anchors, qualquer anchor de trunk, ou slugs mistos ⇒ `trunk`/`null`, trunk-dominante). Os nodes `core:` deixam de ser carimbados `track: trunk` incondicionalmente (colunas já existentes em `nodes`). **Nenhum campo novo no header do artefato `core/`** — a dimensão de track é derivada do path. Aditivo e retrocompatível: um projeto **trunk-only** deriva exatamente os mesmos valores de antes. Normativo: `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1.
  - **`core_index[]` (v1.64.0 — roster determinístico de TODO `core/`).** Enumeração pura dos headers de `core/**/*.md` via `build_core_index(repo_root)` — computada no `rebuild` (o pré-canonical não vive no `.db`), não projetada de uma VIEW. Lista **canonizados + pré-canonical** (`state: canonized | pre_canonical`), cada entrada com `path`, `canonical_topic`, `core_artifact_id`, `state`, `created_at`, `pointed_from_anchors_count`, `archetype`. Fecha o furo em que a visão pré-canonical do `project-structure-curator` (idade + nudge de canonização) era **consumidor sem produtor** — o `core_drift_index`/`node_index` só materializam o canonizado. A **idade em dias e o nudge (>14/>30) são overlay de leitura do curator, NÃO materializados** (só `created_at` stampado entra — mesma doutrina do drift version-based; o `--self-test` prova idempotência byte-idêntica). O drift **não se duplica** aqui: fica no `core_drift_index`; o consumidor faz o join por `path`. Ordenado por `path`. Vazio → `core_index: []`.
  - **`lens_portal_consultation_index` (v1.65.0 — emitido, determinístico).** Mapa por lente das duas consultas de portal, projetado de `edges JOIN edge_consults_meta` filtrado por `consultation_kind IN (lens_portal_taxonomy, lens_portal_axis_cross)` (`WHERE e.type = 'consults_canonical'`). Para cada `from_path` de lente: `taxonomy`/`axis_cross` (bool — cada consulta presente), `outcome` (`modeled` | `deferred` | `discarded`) e `complete` (= `taxonomy` AND `axis_cross`). É uma projeção **pura do `.db` (validity-independent)** — `consults_canonical` não computa `stale` por mtime (ver §Cálculo de status): a presença/ausência das consultas é o único sinal. Torna as checagens `5.11.1/2/3` do `wave-reviewer` determinísticas (contagem de engine, não cross-referência de edges pelo LLM), como `dependency_cycles`. Ordenado por `from_path`. Vazio → `lens_portal_consultation_index: {}`.
  - **`dependency_cycles[]` (v1.63.0 — emitido, determinístico).** Ciclos no subgrafo `depends_on` (`from_path → to_path`), detectados por DFS stdlib ordenada (`detect_dependency_cycles`); cada ciclo é uma lista ordenada de paths (rotacionada para começar no menor path; lista final ordenada). Vazio → `dependency_cycles: []`. **Gate:** ciclo é erro de plano — bloqueia o rebuild independentemente do diff (`check`/`rebuild` sem `--apply` saem `2` quando há ciclo).
  - **`canonical_divergences_index` (v1.71.0 — emitido; DERIVADO NO EMIT, sem tabela nova).** Chave que foi contrato documentado sem produtor de v0.7.0 a v1.70.0. Passa a ser emitida **sempre** (entra no guard de chaves top-level do `_run_index_self_check`), com `shadowed_in_branch: []` numa run de trunk. **Não ganha tabela nem VIEW própria:** é computada na projeção, a partir das linhas de `edges` já materializadas — agrupando por artefato os pares (path de trunk, path de branch homólogo) e contrastando as cardinalidades e os conjuntos de `edges.id` de cada lado. A pré-condição que faltava não era estrutural, era semântica: só com `edges.track`/`edges.branch_slug` **derivados do path** (v1.71.0) o conjunto "edges da branch" é estável entre runs — enquanto a coluna carregava a track ATIVA do rebuild, qualquer diff calculado descreveria a sessão, não o conteúdo. Manter a derivação no emit (em vez de uma VIEW) é deliberado: o índice é um **contraste entre duas pistas do mesmo artefato**, não uma projeção 1:1 de linhas, e a resolução do par trunk↔branch usa a mesma normalização de path que o resto do emit. Forma da entrada em `graph-snapshot-schema.md#canonical_divergences_index`.
  - **Extras do namespace `core:` no `node_index` (v1.71.0 — emitidos).** Os 13 campos de `node_core_meta` + a lista de `node_pointed_from_anchors` deixam de viver **só** no `.db` e passam a ser projetados no `index.yaml`, sob a chave `node_index["core:{id}"]`, como o `graph-snapshot-schema.md` promete desde v1.8.0. Nenhuma tabela muda — é projeção pura de duas tabelas existentes (`SELECT` por `node_id` no emit, como `node_previous_paths` já fazia). O campo decisivo é **`pointed_from_anchors[]`**: sem ele, o snapshot só expunha o rollup já colapsado em `track`/`branch_slug`, que é **trunk-dominante em anchors mistos** e portanto mascara o estado exato que o guard `branch_canonization_desync` precisa enxergar (anchors de trunk e de branch coexistindo depois de um merge). Custo de token contido: são ~15 linhas por artefato `core/` **canonizado**, um conjunto pequeno por construção (o pré-canonical continua fora — ele vive no `core_index[]`, que só carrega a CONTAGEM de anchors).
  - **`*_transitions[]` (`stale_transitions`/`broken_transitions`/`resolved_transitions`) (v1.63.0 — emitido).** Delta per-run projetado da tabela **`transitions`** (agora populada por `upsert_all` a partir do delta de `compute_transitions`), com JOIN em `edges` para `from`/`to`. Campos: `edge_id`, `from`, `to`, `transition`, `detected_at_run_id` (= `run_id`), `previous_status`, `previous_run_id`, `cause` — **em `broken_transitions` E em `stale_transitions` desde v1.84.0**. A projeção já emitia `cause` condicional para os três kinds desde a v1.67.0; só o motor nunca a preenchia fora de `broken`, e por isso os 6 consumidores tratavam todo `valid -> stale` como um bloco único `medium`. Vazio → `stale_transitions: []` etc. São consumidos de `index.yaml#*_transitions[]` por 6 agentes (`spec-reviewer`, `wave-reviewer`, `impl-reviewer`, `impl-executor`, `gap-radar`, `brain-trend`), verificado por grep em v1.63.0. **São delta VOLÁTIL** (`detected_at_run_id`/`previous_run_id` mudam por run; a lista se limpa no próximo rebuild que não altera status) — por isso **não** entram na asserção de idempotência (`--self-test` só afirma que as 3 chaves são emitidas e que uma transição não-vazia é projetada quando um status muda). O `totals` continua no header do `edges.yaml` (não no `index.yaml`).

Os dois YAMLs continuam sendo **projeção read-only** — nenhum agente os edita. São regenerados do `.db` a cada rebuild, e o `.db` é regenerado dos `.md`. Cadeia: `.md` (fonte) → `brain.db` (índice derivado) → `edges.yaml`/`index.yaml` (projeção diffável).

---

## Verbosidade (cortes v1.34.0 — o critério token)

- **`canonical_description` passa a OPCIONAL** (antes obrigatória por node). Só materializada quando o path do artefato não é auto-explicativo. Reduz narrativa `O(nodes)`.
- **`raw_snippet` / `notes` saem do YAML** (vão para `edge_audit` no `.db`, consultável on-demand). Reduz narrativa `O(edges)`.
- **`AGENTS.md` do Brain sem história append-only** — a árvore fica; a história (deltas por iteração, `★`, "DONE") vai para a tabela `snapshots` do `.db` + git. Este é o maior ganho de token (a história era ~50% de um AGENTS.md de ~281 KB em projeto grande).

---

## Compatibilidade e migração

- Projetos materializados pré-v1.34.0 (que têm `edges.yaml`/`index.yaml` verbosos, sem `brain.db`) migram via `migrations/v1.33.0-to-v1.34.0.md` (`affects_materialized_projects: true`): o `brain-map rebuild` gera o `.db` a partir do frontmatter atual e projeta os YAMLs enxutos. Nada se perde — o `.db` é derivado dos mesmos `.md`.
- `_graph/history/*.yaml` é aposentado (migrado para a tabela `snapshots`); pode ser mantido como export opcional durante um período de transição.
- `.gitattributes` novo (`templates/brain/.gitattributes`) é adicionado para o `.db` binário. `templates/brain/.gitignore` é atualizado para declarar que `_graph/brain.db` é versionado.
