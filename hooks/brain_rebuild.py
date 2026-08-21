#!/usr/bin/env python3
"""brain_rebuild.py — nucleo DETERMINISTICO do /brain-map rebuild (v1.38.0+).

Fonte da verdade: os `.md` do Brain. Este script deriva o grafo materializado
`{slug}-brain/_graph/brain.db` (SQLite) a partir do frontmatter + filesystem, e
projeta dele `edges.yaml` + `index.yaml` (read-only, enxutos) + regenera o
`AGENTS.md` (arvore + descricoes, sem historia). Contadores derivados por
`SELECT count(*)`. Ingestao incremental por SHA-256 (so re-parseia o que mudou).

Contratos canonicos (inviolaveis):
  - "no reverse writes": o `.db` NUNCA escreve na fonte `.md`. Back-fill de
    consumers[] e auto-correcao P19 sao EMITIDOS como worklist no report JSON —
    o agente brain-map aplica os edits cirurgicos apos o human-gate.
  - idempotencia: re-rodar em estado inalterado produz `.db`/YAML/AGENTS.md
    byte-identicos (modulo generated_at / run_id / last_verified_at).
  - schema do `.db`: `schemas/_graph/sqlite-schema.md` (DDL espelhado abaixo).
  - EdgeTypes/status/normalizacao: `schemas/_graph/edge-schema.md` +
    `_core/ANCHOR_RESOLUTION_PROTOCOL.md` (§4 status, §5 normalizacao de hash).

Runtime: Python 3 stdlib apenas (sqlite3 + hashlib + re + glob + os + json).
Sem PyYAML — frontmatter parseado por regex (vocabulario fechado), como
`hooks/derive_dag.py` e `hooks/brain_reverse_link_hook.py`.

Estilo espelhado em `hooks/derive_dag.py`: modo + `--apply` + three-way diff +
exit codes (0 limpo/aplicado, 2 drift/gate, 1 erro/usage).
Invocado por: agents/transversal/brain-map.md (skill /brain-map).

Modos:
  rebuild [--apply]              deriva tudo em .db temp + YAML em memoria; three-way
                                 diff vs disco; report JSON + gate. --apply comita.
  rebuild --status-only <path>   fast-path done-flip: so o task alvo pode ter mudado;
                                 recomputa contadores + re-projeta + bump do AGENTS.md.
  check                          dry-run; nunca escreve; report + exit 2 se drift.
  --self-check                   (flag) rele a projecao YAML e afirma == .db.
"""
from __future__ import annotations

import glob
import hashlib
import json
import os
import re
import sqlite3
import sys

# graph-snapshot-schema.md (projecao v1.34.0+; broken_cause em v1.67.0+;
# canonizacao track-aware em v1.69.0+). v1.6 (v1.71.0, Graph Integrity 360):
# `track`/`branch_slug` de nodes e edges DERIVADOS do path do proprio artefato
# (nao mais carimbados com a track ativa), node_id de artefato de branch
# sufixado com `@{branch_slug}`, `canonical_divergences_index` EMITIDO e extras
# do namespace `core:` projetados no `node_index`.
SCHEMA_VERSION = "1.17"
GENERATOR = "brain-map"
CANON_DESC_MAX = 120            # canonical_description ≤ 120 chars (passo 4.6)
MAX_PREVIOUS_PATHS = 5          # previous_paths[] FIFO (passo 4.5)

# --- exclusoes de varredura (passo 3 + 3.5) --------------------------------
# _strategic/ EXCLUIDO (v1.24.0+): camada agnostica ao projeto, nunca mapeada.
SKIP_SUBPATHS = ("/_graph/", "/operational/logs/", "/_strategic/")
SKIP_BASENAMES = ("AGENTS.md", "CLAUDE.md")

# --- resolucao de contexto (lift de brain_reverse_link_hook.py) ------------
METADATA_PROJECT_SLUG_PATTERN = re.compile(r"^project_slug\s*:", re.MULTILINE)
ACTIVE_TRACK_TYPE_PATTERN = re.compile(
    r"^active_track\s*:\s*\n(?:[ \t]+.*\n)*?[ \t]+type\s*:\s*([a-zA-Z]+)",
    re.MULTILINE,
)
ACTIVE_TRACK_SLUG_PATTERN = re.compile(
    r"^active_track\s*:\s*\n(?:[ \t]+.*\n)*?[ \t]+branch_slug\s*:\s*([^\s\n#]+)",
    re.MULTILINE,
)

# --- anchor de BRANCH em pointed_from_anchors[] (v1.69.0, Canonize 360) ----
# Forma canonica `briefing/branches/{NNN}-{slug}/...` (prefixo `{slug}-brain/`
# opcional, como em normalize_path_anchor). Grupo 1 = indice cronologico
# zero-padded da pasta; grupo 2 = branch_slug CANONICO (sem o prefixo numerico —
# _core/BRANCH_FOLDER_NAMING.md). Sem match = anchor de trunk.
BRANCH_ANCHOR_PATTERN = re.compile(
    r"^(?:[^/]*-brain/)?briefing/branches/(\d+)-([^/]+)/")

# --- catalogo canonico de EdgeTypes (edge-schema.md) -----------------------
EDGE_TYPES = frozenset({
    "source", "consumer", "domain_ref", "behavior_ref", "data_ref",
    "contract_ref", "adr_ref", "component_ref", "event_ref", "nfr_ref",
    "privacy_ref", "threat_ref", "invariant_ref", "slo_ref", "depends_on",
    "invalidates", "supersedes", "covers", "tested_by", "derived_from",
    "sibling_of", "empirical_anchor", "empirical_anchor_reverse",
    "consults_canonical",
    # v1.76.0 — o canal de ENTRADA de achado. O reviewer emite para
    # `reviews/**` e NENHUMA lente consome `reviews/**`: o pipeline detecta
    # os proprios defeitos e nao tem por onde devolve-los. Este edge e a
    # via de volta, com estado proprio no metadata (aberto/absorvido/
    # recusado) — sem reverso natural (o alvo nao guarda back-link do
    # achado; quem cobra e o reviewer da onda seguinte).
    "finding_returned_to",
    # v1.98.0 — o caminho de VOLTA. O artefato produtor (ADR, lente, spec)
    # declara QUAL achado ele fechou. Sem ele, a unica prova de fechamento e
    # prosa escrita a mao — medido, TRES linhas em tres ADRs eram o mecanismo
    # inteiro de um projeto, e nada no plugin as exigia, validava ou sabia ler.
    "finding_closed_by",
    # v1.115.0 — a ancora do HARNESS, que a Lente 21 nunca teve.
    #
    # A Lente 21 (Harness Engineering) e PRIMARIA de toda fatia estocastica, e
    # nao havia familia para ela: as fatias a ancoravam em `nfr_refs` **por
    # aproximacao**. O efeito nao e cosmetico — uma consulta por "o que consome
    # a modelagem de harness?" devolvia arestas de requisito nao-funcional
    # misturadas as de harness, e a pergunta inversa nao tinha resposta.
    "harness_ref",
    # v1.115.0 — a ligacao spec -> CODIGO, a unica relacao de primeira ordem
    # do SDD que o grafo nao via. `sources[].kind: code` a materializa.
    "implements",
    # v1.140.0 — a ancora da DECISAO TRANSVERSAL de lente.
    #
    # O plugin tinha DOIS canais para uma decisao de modelagem chegar ao codigo,
    # e so um funcionava. O ADR carrega id em todo hop (gate -> `adr_refs[]` ->
    # `adr_ref` -> spec -> task). O eixo de DAG parava na lente: a spec ancora
    # uma **secao**, e a secao **nao carrega o `axis_id`**.
    #
    # Medido em v1.139.0: `axis_id` com ZERO ocorrencias em `schemas/sdd/`,
    # `agents/sdd/`, `agents/implementing/` e `skills/spec|task|implement`. Por
    # isso a decisao consolidada (que vira ADR) chegava, e a decisao por lente
    # nao — nao por ser mais fraca, por nao ter estrada.
    #
    # NAO reusar `empirical_anchor`: o destino canonico dele e `core/`, e
    # apontar uma lente sob ele seria uma aresta certa com afirmacao falsa.
    "decision_ref",
})

# anchor_refs.{family} -> EdgeType (ANCHOR_RESOLUTION_PROTOCOL §1.3)
ANCHOR_REF_FAMILIES = {
    "domain_refs": "domain_ref", "behavior_refs": "behavior_ref",
    "data_refs": "data_ref", "contract_refs": "contract_ref",
    "adr_refs": "adr_ref", "component_refs": "component_ref",
    "event_refs": "event_ref", "nfr_refs": "nfr_ref",
    "privacy_refs": "privacy_ref", "threat_refs": "threat_ref",
    "invariant_refs": "invariant_ref", "slo_refs": "slo_ref",
    # v1.115.0 — a familia que faltava. Ver EDGE_TYPES acima.
    "harness_refs": "harness_ref",
    # v1.140.0 — a familia da decisao transversal de lente. Mesmo movimento da
    # v1.115.0, generalizado: em vez de uma familia por lente, uma familia para
    # a CLASSE de decisao que precisa atravessar fatias.
    "decision_refs": "decision_ref",
}

# v1.115.0 — os sub-blocos de `transversal_bindings` que carregam `anchor_to[]`.
#
# **R1 — o achado que reincidiu por TRES rodadas consecutivas.** O campo existe
# no `slice-spec-schema` desde a v1.52.0, o `spec-reviewer` o cobra
# (`transversal_binding_gap`, `high`), e o motor tinha **ZERO ocorrencias** de
# `transversal_bindings`: as ancoras declaradas ali **nunca viraram aresta**.
# Medido em duas rodadas: **5 -> 0** e **12 -> 0** arestas.
#
# O agravante e o que fecha o circulo: o §5.12 do `spec-reviewer` manda "nunca
# varrer `core/` a mao — use o grafo". Sem estas arestas, o grafo nao tem a
# informacao, e a instrucao fica **inexecutavel** — o revisor e mandado usar
# uma rota que nao existe, e a alternativa que ele tem e a que foi proibida.
# v1.140.0 — `lens_decisions` entra como MAPA NOMEADO, deliberadamente.
#
# A unica sub-estrutura em forma de LISTA deste bloco (`empirical[]`) nao esta
# nesta tupla, e a docstring de `edges_from_transversal_bindings` afirma que ela
# "e tratada separadamente" — **e nao ha tratamento separado**. As ancoras dela
# nunca viraram aresta, apesar de `sdd-slice.md` prometer que virariam. Um
# `lens_decisions` em forma de lista herdaria o mesmo zero silencioso.
TRANSVERSAL_BINDING_KEYS = ("security", "compliance", "system_planes",
                            "data_vision", "harness", "lens_decisions")

# reverso natural (edge-schema.md "Catalogo de Tipos")
NATURAL_REVERSE = {
    "source": "consumer", "consumer": "source",
    "covers": "tested_by", "tested_by": "covers",
    "sibling_of": "sibling_of",
    "empirical_anchor": "empirical_anchor_reverse",
    "empirical_anchor_reverse": "empirical_anchor",
}
# refs tipados: reverso e sempre `consumer` no alvo
for _fam_type in ANCHOR_REF_FAMILIES.values():
    NATURAL_REVERSE.setdefault(_fam_type, "consumer")

# discovery_kind precedencia (maior->menor); edge-schema.md §Origens
DISCOVERY_PRECEDENCE = {
    "frontmatter": 0, "anchor_refs": 1, "revision_adr": 2,
    "inline_link": 3, "manual": 4,
}

# fases canonicas (prefixo de path -> namespace do node_id) — §1.0
PHASE_PREFIXES = (
    "briefing", "modeling", "gates", "sdd", "specs",
    "evolution", "roadmap", "operational", "reviews",
)
# node_id namespace por fase: gates/ -> "gate:", demais == prefixo. edge-schema §Namespace
PHASE_TO_NAMESPACE = {p: p for p in PHASE_PREFIXES}
PHASE_TO_NAMESPACE["gates"] = "gate"

# secoes de referencia canonicas (passo 4.4 — inline_link nao-ambiguo)
REFERENCE_HEADING_RE = re.compile(
    r"^#+\s+(refer[eê]ncias?|references?|veja tamb[eé]m|see also)\s*$",
    re.IGNORECASE,
)

# 15 lentes elegiveis a Phase 2 (ANCHOR_RESOLUTION_PROTOCOL §4.1).
# v1.84.0 — a lente 32 (Static Code Quality) entrou na Phase 2 em v1.26.0 e
# NUNCA esteve neste frozenset: a doc dizia 15 lentes, o codigo tinha 14, e
# `phase2_reprocessing` jamais disparava para ela. Aqui o defasado era o MOTOR.
PHASE2_ELIGIBLE_LENSES = frozenset(
    {3, 7, 8, 10, 11, 12, 13, 17, 21, 22, 23, 25, 26, 31, 32})


# Roster canonico das 32 lentes: numero -> (onda, slug), derivado de
# `agents/modeling/wave-{N}/lens-{NN}-{slug}.md`, que e a fonte de verdade do
# plugin (o agente E a lente).
#
# v1.101.0 — o NOME do arquivo de lente nunca foi confrontado com nada. Um
# `lens-21-harness.md` gravado em `wave-5/`, ou um `lens-05-experiencia.md`
# (slug traduzido), produzem node, produzem aresta e passam por todos os
# portoes: a unica coisa que o motor extraia do nome era o NUMERO, via
# `re.search(r"lens-(\d{1,2})-")`, e o numero estava certo nos dois casos.
#
# A consequencia e de resolucao, nao de estetica: `is_phase2_target` casa pelo
# numero e acerta; `anchor_to: [lens-05-experience]` escrito por uma spec **nao
# casa** `lens-05-experiencia.md`, e o resultado e uma aresta quebrada cuja
# culpa parece ser de quem ancorou. O detector nomeia o lado certo.
LENS_ROSTER = {
    1: (2, "domain"), 2: (0, "requirements"), 3: (3, "data"),
    4: (2, "behavior"), 5: (5, "experience"), 6: (5, "ui-macro"),
    7: (5, "components"), 8: (8, "tests"), 9: (4, "variability"),
    10: (4, "structural"), 11: (2, "events"), 12: (4, "integrations"),
    13: (6, "orchestration"), 14: (3, "coupling"), 15: (0, "opportunities"),
    16: (1, "risks"), 17: (6, "observability"), 18: (8, "evolution"),
    19: (7, "cost"), 20: (1, "governance"), 21: (6, "harness"),
    22: (3, "systems"), 23: (7, "platform"), 24: (0, "positioning"),
    25: (7, "release"), 26: (8, "analytics"), 27: (3, "teams"),
    28: (1, "privacy"), 29: (5, "content"), 30: (8, "support"),
    31: (5, "surfaces"), 32: (8, "static-code-quality"),
}


# ===========================================================================
# DDL canonico do brain.db (espelho de schemas/_graph/sqlite-schema.md)
# ===========================================================================
DDL = r"""
PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS meta (
  k TEXT PRIMARY KEY,
  v TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS files (
  path TEXT PRIMARY KEY,
  sha256 TEXT NOT NULL,
  mtime TEXT NOT NULL,
  last_seen_run_id TEXT NOT NULL,
  is_core INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS nodes (
  node_id TEXT PRIMARY KEY,
  current_path TEXT NOT NULL,
  namespace TEXT NOT NULL,
  track TEXT NOT NULL DEFAULT 'trunk',
  branch_slug TEXT,
  last_seen_run_id TEXT NOT NULL,
  canonical_description TEXT
);

CREATE TABLE IF NOT EXISTS node_previous_paths (
  node_id TEXT NOT NULL REFERENCES nodes(node_id) ON DELETE CASCADE,
  path TEXT NOT NULL,
  ord INTEGER NOT NULL,
  renamed_at_run_id TEXT,
  renamed_at TEXT,
  PRIMARY KEY (node_id, ord)
);

CREATE TABLE IF NOT EXISTS node_core_meta (
  node_id TEXT PRIMARY KEY REFERENCES nodes(node_id) ON DELETE CASCADE,
  core_artifact_id TEXT,
  core_kind TEXT,
  canonical_topic TEXT,
  created_at TEXT,
  last_updated_at TEXT,
  briefing_version_at_creation TEXT,
  briefing_version_at_last_update TEXT,
  pointed_from_briefing INTEGER,
  incoming_anchors_count INTEGER DEFAULT 0,
  outgoing_anchors_count INTEGER DEFAULT 0,
  validation_errors TEXT,
  validation_warnings TEXT
);

CREATE TABLE IF NOT EXISTS node_pointed_from_anchors (
  node_id TEXT NOT NULL REFERENCES nodes(node_id) ON DELETE CASCADE,
  anchor_path TEXT NOT NULL,
  PRIMARY KEY (node_id, anchor_path)
);

CREATE TABLE IF NOT EXISTS edges (
  id TEXT PRIMARY KEY,
  from_path TEXT NOT NULL,
  to_path TEXT NOT NULL,
  from_node_id TEXT,
  to_node_id TEXT,
  type TEXT NOT NULL,
  source_section TEXT,
  target_section TEXT,
  bidirectional_pair TEXT,
  created_at TEXT NOT NULL,
  last_verified_at TEXT NOT NULL,
  status TEXT NOT NULL,
  stale_reason TEXT,
  broken_cause TEXT,
  target_content_sha TEXT,
  target_class TEXT,
  discovery_kind TEXT NOT NULL,
  discovered_in TEXT NOT NULL,
  track TEXT NOT NULL DEFAULT 'trunk',
  branch_slug TEXT,
  CHECK (from_path <> to_path),
  CHECK (type IN (
    'source','consumer','domain_ref','behavior_ref','data_ref','contract_ref',
    'adr_ref','component_ref','event_ref','nfr_ref','privacy_ref','threat_ref',
    'invariant_ref','slo_ref','depends_on','invalidates','supersedes','covers',
    'tested_by','derived_from','sibling_of','empirical_anchor',
    'empirical_anchor_reverse','consults_canonical','finding_returned_to',
    'finding_closed_by',
    -- v1.115.0: a ancora da Lente 21 (que era feita em `nfr_refs` por
    -- aproximacao) e a ligacao spec -> codigo (a unica relacao de primeira
    -- ordem do SDD que o grafo nao via).
    'harness_ref','implements',
    -- v1.140.0: a ancora da DECISAO TRANSVERSAL de lente. O ADR carrega id em
    -- todo hop; o eixo de DAG parava na lente, porque a spec ancora uma SECAO
    -- e a secao nao carrega o `axis_id`.
    'decision_ref'
  )),
  CHECK (status IN ('valid','broken','stale')),
  CHECK (broken_cause IS NULL OR broken_cause IN ('artifact_not_found','section_not_found','target_block_undeclared','target_is_directory')),
  -- v1.111.0 — `no_baseline` e o TERCEIRO estado que faltava aqui.
  -- Ate a v1.110.0, um edge sem linha de base era carimbado `content_changed`,
  -- que e uma AFIRMACAO sobre o conteudo ter mudado — e ninguem viu o estado
  -- anterior para poder afirma-la. Ver `stale_reason_for` e o campo
  -- `content_touched` da projecao.
  CHECK (stale_reason IS NULL OR stale_reason IN ('content_changed','semantic_drift','phase2_reprocessing','no_baseline')),
  CHECK (target_class IS NULL OR target_class IN ('exists_unindexed','external','unverifiable'))
);
CREATE INDEX IF NOT EXISTS idx_edges_from ON edges(from_path);
CREATE INDEX IF NOT EXISTS idx_edges_to   ON edges(to_path);
CREATE INDEX IF NOT EXISTS idx_edges_type ON edges(type);
CREATE INDEX IF NOT EXISTS idx_edges_status ON edges(status);

CREATE TABLE IF NOT EXISTS edge_stale_history (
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

CREATE TABLE IF NOT EXISTS edge_empirical_meta (
  edge_id TEXT PRIMARY KEY REFERENCES edges(id) ON DELETE CASCADE,
  core_artifact_briefing_version_at_last_update TEXT,
  briefing_version_current TEXT,
  drift_detected INTEGER,
  drift_magnitude TEXT,
  drift_severity TEXT,
  drift_floored_by_content INTEGER
);

CREATE TABLE IF NOT EXISTS edge_consults_meta (
  edge_id TEXT PRIMARY KEY REFERENCES edges(id) ON DELETE CASCADE,
  consultation_context TEXT,
  outcome TEXT,
  approved_at TEXT,
  plugin_version_at_consultation TEXT,
  consultation_kind TEXT,
  portal_version_at_consultation TEXT,
  archetype_identified TEXT,
  axis_combination_coherence TEXT,
  stack TEXT
);

CREATE TABLE IF NOT EXISTS edge_finding_meta (
  edge_id TEXT PRIMARY KEY REFERENCES edges(id) ON DELETE CASCADE,
  finding_ref TEXT,
  finding_state TEXT,          -- aberto | absorvido | recusado
  refusal_rationale TEXT,      -- obrigatorio quando finding_state='recusado';
                               -- recusa sem racional CONTA COMO 'aberto' (wave-reviewer 5.16)
  emitted_by TEXT,             -- o relatorio que devolveu o achado
  emitted_at TEXT,
  owner_phase TEXT             -- v1.121.0+: briefing|modeling|gate|dag|sdd|impl|operator|external
                               -- A FASE que deve absorver o achado. O campo existia so em
                               -- `suggested_actions[]` — um bloco que NAO vira aresta —, entao a
                               -- capacidade "premissas expiradas" (v1.93.0), que existe para
                               -- responder "a fase-dona ja executou desde a devolucao?", NAO TINHA
                               -- COMO COMPUTAR a resposta: 3 leitores, 2 declaracoes de schema,
                               -- ZERO emissores no motor. Trazido para o bloco que materializa.
);

CREATE TABLE IF NOT EXISTS edge_audit (
  edge_id TEXT PRIMARY KEY REFERENCES edges(id) ON DELETE CASCADE,
  raw_snippet TEXT,
  notes TEXT
);

CREATE TABLE IF NOT EXISTS cohesive_sets (
  cohesive_set_id TEXT PRIMARY KEY,
  parent TEXT NOT NULL,
  split_axis TEXT NOT NULL,
  total_parts INTEGER NOT NULL,
  detected_in_run_id TEXT NOT NULL,
  last_seen_in_run_id TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS cohesive_set_parts (
  cohesive_set_id TEXT NOT NULL REFERENCES cohesive_sets(cohesive_set_id) ON DELETE CASCADE,
  part_path TEXT NOT NULL,
  ord INTEGER NOT NULL,
  PRIMARY KEY (cohesive_set_id, part_path)
);

CREATE TABLE IF NOT EXISTS snapshots (
  run_id TEXT PRIMARY KEY,
  generated_at TEXT NOT NULL,
  active_track_type TEXT NOT NULL,
  active_track_branch_slug TEXT,
  totals_json TEXT NOT NULL,
  metrics_json TEXT
);

CREATE TABLE IF NOT EXISTS transitions (
  run_id TEXT NOT NULL,
  edge_id TEXT NOT NULL,
  kind TEXT NOT NULL,
  transition TEXT NOT NULL,
  previous_status TEXT,
  previous_run_id TEXT,
  cause TEXT,
  detected_at TEXT NOT NULL,
  PRIMARY KEY (run_id, edge_id, kind)
);

CREATE VIEW IF NOT EXISTS v_forward_index AS
  SELECT from_path AS artifact, id AS edge_id, to_path AS "to", type FROM edges;
CREATE VIEW IF NOT EXISTS v_reverse_index AS
  SELECT to_path AS artifact, id AS edge_id, from_path AS "from", type FROM edges;
CREATE VIEW IF NOT EXISTS v_brokenness AS
  SELECT from_path AS artifact, id AS edge_id, to_path AS "to", status,
         CASE WHEN status='broken'
              THEN COALESCE(broken_cause,'artifact_not_found')
              WHEN status='stale'
              THEN COALESCE(stale_reason,'content_changed') END AS cause
  FROM edges WHERE status IN ('broken','stale');
CREATE VIEW IF NOT EXISTS v_edges_by_type AS
  SELECT type, count(*) AS count,
         sum(status='valid')  AS valid,
         sum(status='stale')  AS stale,
         sum(status='broken') AS broken
  FROM edges GROUP BY type;
CREATE VIEW IF NOT EXISTS v_orphans AS
  SELECT f.path AS artifact FROM files f
  WHERE f.is_core = 0
    AND NOT EXISTS (SELECT 1 FROM edges e WHERE e.to_path = f.path);
CREATE VIEW IF NOT EXISTS v_core_drift AS
  SELECT e.id AS edge_id, e.from_path AS "from", e.source_section AS from_section,
         e.to_path AS "to", e.to_node_id, e.track, e.branch_slug,
         m.briefing_version_current, m.core_artifact_briefing_version_at_last_update,
         m.drift_magnitude, m.drift_severity, m.drift_floored_by_content
  FROM edges e JOIN edge_empirical_meta m ON m.edge_id = e.id
  WHERE e.type = 'empirical_anchor' AND m.drift_detected = 1;
CREATE VIEW IF NOT EXISTS v_totals AS
  SELECT (SELECT count(*) FROM edges) AS edges_total,
         (SELECT count(*) FROM edges WHERE status='valid')  AS valid,
         (SELECT count(*) FROM edges WHERE status='stale')  AS stale,
         (SELECT count(*) FROM edges WHERE status='broken') AS broken,
         (SELECT count(*) FROM files WHERE is_core=0) AS artifacts_indexed;
"""


# ===========================================================================
# Contexto & timestamp
# ===========================================================================
def now_iso():
    """ISO-8601 UTC com precisao de segundo (identico a get_timestamp.py)."""
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def make_run_id(now):
    """Run id deterministico-por-run: 'run-' + sha256(now)[:16].

    Nao usa random/uuid — mantem o script re-executavel e o run_id auditavel.
    O now vem do relogio uma vez na entrada; runs distintos tem now distintos.
    """
    return "run-" + hashlib.sha256(now.encode("utf-8")).hexdigest()[:16]


def resolve_brain_root(start_dir):
    """Fast-path {slug}-brain/ subindo ate 6 niveis (BRAIN_ROOT_RESOLUTION).

    Lift de brain_drift_check_hook._find_brain_root — mesma semantica.
    """
    d = os.path.abspath(start_dir or os.getcwd())
    for _ in range(7):
        try:
            for name in sorted(os.listdir(d)):
                full = os.path.join(d, name)
                if name.endswith("-brain") and os.path.isdir(full) \
                        and os.path.exists(os.path.join(full, "metadata.yaml")):
                    return full
        except OSError:
            pass
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return None


def resolve_plugin_root():
    """Plugin root: ${CLAUDE_PLUGIN_ROOT} ou o pai de hooks/ (deste arquivo)."""
    env = os.environ.get("CLAUDE_PLUGIN_ROOT")
    if env and os.path.isdir(env):
        return env
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def parse_metadata(brain_root):
    """Le metadata.yaml e devolve dict de contexto (regex, sem PyYAML).

    Chaves: project_slug, active_track {type, branch_slug}, sdd_progress {3 chaves},
    plugin_version. Reusa os patterns de active_track de brain_reverse_link_hook.
    """
    out = {
        "project_slug": None,
        "active_track_type": "trunk",
        "active_track_branch_slug": None,
        "sdd_progress": {"deliveries_spec": None, "deliveries_planned": None,
                         "deliveries_implemented": None},
        "plugin_version": None,
        "briefing_version": None,
    }
    path = os.path.join(brain_root, "metadata.yaml")
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError:
        return out
    m = re.search(r"^project_slug\s*:\s*([^\s\n#]+)", text, re.MULTILINE)
    if m:
        out["project_slug"] = m.group(1).strip().strip('"').strip("'")
    tm = ACTIVE_TRACK_TYPE_PATTERN.search(text)
    if tm:
        out["active_track_type"] = tm.group(1).strip().lower()
    sm = ACTIVE_TRACK_SLUG_PATTERN.search(text)
    if sm:
        slug = sm.group(1).strip().strip('"').strip("'")
        if slug and slug.lower() not in ("null", "~"):
            out["active_track_branch_slug"] = slug
    # v1.71.0+ — leitura TRACK-SCOPED dos contadores. Ate v1.70.0 a busca era
    # file-wide (primeira ocorrencia = o bloco `trunk:`), entao numa sessao de
    # branch o `gate.counter_drift` comparava os contadores DERIVADOS da branch
    # contra os numeros ARMAZENADOS do trunk — drift permanente e insanavel.
    # `write_sdd_progress` ja escrevia no bloco certo (v1.58.0), so a LEITURA
    # ficara para tras. Mesma classe do bug do Stop-hook fechado nesta release.
    # Fallback legado preservado por `_active_track_sdd_span`: metadata sem
    # bloco `tracks:` cai no primeiro `sdd_progress:` do arquivo (unico, sem
    # risco de clobber).
    span = _active_track_sdd_span(
        text, out["active_track_type"], out["active_track_branch_slug"])
    scope = text[span[0]:span[1]] if span else text
    for key in out["sdd_progress"]:
        km = re.search(rf"{key}\s*:\s*(\d+)", scope)
        if km:
            out["sdd_progress"][key] = int(km.group(1))
    pv = re.search(r"^plugin_version\s*:\s*([^\s\n#]+)", text, re.MULTILINE)
    if pv:
        out["plugin_version"] = pv.group(1).strip().strip('"').strip("'")
    # v1.84.0 — `waves_completed[]` do TRUNK, insumo do `wave_counter_drift`.
    # TRUNK-ONLY por doutrina: a lista e track-scoped e a pasta de branch e
    # ESPARSA (so contem o que a branch tocou), entao comparar diretorios de
    # branch contra a lista dela fabricaria drift a cada onda herdada do trunk.
    out["trunk_waves_completed"] = _parse_trunk_waves_completed(text)
    return out


def _trunk_block_span(text):
    """(start, end) do bloco `trunk:` inteiro em metadata.yaml#tracks, ou None.

    Irmao de `_active_track_sdd_span`, que devolve o span do `sdd_progress:`
    DENTRO da track — `waves_completed` e irmao dele, nao filho, e ficaria de
    fora daquele span."""
    lines = text.splitlines(keepends=True)
    offs, o = [], 0
    for ln in lines:
        offs.append(o); o += len(ln)
    n = len(lines)

    def indent_of(s):
        return len(s) - len(s.lstrip(" "))

    for i, ln in enumerate(lines):
        if re.match(r"^\s*trunk\s*:\s*$", ln.rstrip("\n")):
            hdr_indent = indent_of(ln)
            end_idx = n
            for j in range(i + 1, n):
                if not lines[j].strip():
                    continue
                if indent_of(lines[j]) <= hdr_indent:
                    end_idx = j; break
            return (offs[i], offs[end_idx] if end_idx < n else len(text))
    return None


def _parse_trunk_waves_completed(text):
    """`tracks.trunk.waves_completed[]` -> set de inteiros (regex, sem PyYAML).

    Aceita as duas formas YAML: inline (`waves_completed: [0, 1, 2]`) e bloco
    (`waves_completed:` + `  - 0`). Fora do bloco `trunk:` nada e lido — sem o
    recorte, um `waves_completed` de branch seria lido como se fosse do trunk."""
    span = _trunk_block_span(text)
    if span is None:
        return set()
    scope = text[span[0]:span[1]]
    m = re.search(r"waves_completed\s*:\s*\[([^\]]*)\]", scope)
    if m:
        return {int(x) for x in re.findall(r"\d+", m.group(1))}
    m = re.search(r"waves_completed\s*:\s*\n((?:\s*-\s*\d+\s*\n?)+)", scope)
    if m:
        return {int(x) for x in re.findall(r"\d+", m.group(1))}
    return set()


# ===========================================================================
# Slugify de secao (§5 / §1.1) — COMPARTILHADO entre hash e validacao de secao
# ===========================================================================
_ACCENT_MAP = str.maketrans(
    "áàâãäéèêëíìîïóòôõöúùûüçñ" "ÁÀÂÃÄÉÈÊËÍÌÎÏÓÒÔÕÖÚÙÛÜÇÑ",
    "aaaaaeeeeiiiiooooouuuucn" "aaaaaeeeeiiiiooooouuuucn",
)


def slugify_section(heading):
    """Slug canonico de heading (ANCHOR_RESOLUTION_PROTOCOL §5 / §1.1).

    minuscula -> sem acentos -> nao-alfanumerico (exceto hifen) descartado ->
    espacos viram hifens -> hifens consecutivos colapsados -> strip de hifens.
    'Bounded Context: Pedidos' -> 'bounded-context-pedidos'.
    Deve ser byte-exata: usada no hash do edge.id E na validacao de secao.
    """
    if heading is None:
        return ""
    s = heading.strip().lstrip("#").strip()
    s = s.translate(_ACCENT_MAP).lower()
    s = re.sub(r"[^a-z0-9\s-]", "", s)   # descarta pontuacao (:, ., etc.)
    s = re.sub(r"\s+", "-", s)           # espacos -> hifen
    s = re.sub(r"-{2,}", "-", s)         # colapsa hifens
    return s.strip("-")


def normalize_section_anchor(raw):
    """Normaliza um anchor '#Secao Qualquer' -> '#secao-qualquer' (ou None)."""
    if not raw:
        return None
    return "#" + slugify_section(raw.lstrip("#"))


def normalize_path_anchor(raw, brain_slug):
    """Normaliza path-ancora antes do hash (§5): tira prefixo {slug}-brain/,
    slash unix, sem ./ inicial, sem .. — devolve (path, section-or-None)."""
    if raw is None:
        return None, None
    s = str(raw).strip().strip('"').strip("'").replace("\\", "/")
    section = None
    if "#" in s:
        s, sec = s.split("#", 1)
        section = normalize_section_anchor("#" + sec)
    if brain_slug and s.startswith(brain_slug + "-brain/"):
        s = s[len(brain_slug) + len("-brain/"):]
    if s.startswith("./"):
        s = s[2:]
    # colapsa '../' no prefixo: o Brain-root desce 1 nivel do repo-root, entao
    # '../core/X' de um artefato do Brain referencia {repo-root}/core/X (sibling).
    # So o prefixo (nao 'a/../b' no meio, que nao ocorre nos anchors do Brain).
    while s.startswith("../"):
        s = s[3:]
    # v1.95.0 — caminho ABSOLUTO preserva a barra inicial.
    #
    # Ate a v1.94.0 o `strip("/")` final comia a raiz. Arestas
    # `consults_canonical` apontam para FORA do Brain (o `_core/` do plugin
    # instalado) e sao `target_class: external`, cuja regra e "edge com classe
    # e sempre valid" — entao a aresta era gravada `valid` com um caminho que
    # **nao resolve de lugar nenhum**: nao e absoluto (perdeu a raiz) e nao e
    # relativo ao Brain.
    #
    # A consequencia atravessa o mecanismo que a regra 15 do `lens-output-schema`
    # construiu justamente sobre caminho absoluto: `failed_absolute_path` existe
    # "para tornar a afirmacao falseavel — o revisor testa a existencia com
    # `Glob` e, existindo, emite `deferred_with_extant_portal` (critical)". O
    # revisor que lesse o caminho PELA PROJECAO, que e o que graph-first manda,
    # testava um caminho que nao existe.
    absoluto = s.startswith("/")
    s = re.sub(r"/{2,}", "/", s).strip("/")
    if absoluto:
        s = "/" + s
    return s, section


# ===========================================================================
# Scan / hash / incremental (passo 3 + 3.1)
# ===========================================================================
def glob_brain_artifacts(brain_root):
    """Todos os .md do Brain, exceto _graph/, operational/logs/, _strategic/,
    AGENTS.md, CLAUDE.md. Devolve paths brain-relativos (posix), ordenados."""
    out = []
    root = os.path.abspath(brain_root)
    for abspath in glob.glob(os.path.join(root, "**", "*.md"), recursive=True):
        rel = os.path.relpath(abspath, root).replace(os.sep, "/")
        posix = "/" + rel
        if any(skip in posix for skip in SKIP_SUBPATHS):
            continue
        if os.path.basename(rel) in SKIP_BASENAMES and "/" not in rel:
            continue
        out.append(rel)
    return sorted(out)


def glob_core_artifacts(repo_root, referenced_rels):
    """Os .md de {repo-root}/core/ REFERENCIADOS por path-anchor do Brain
    (CORE_FOLDER_PROTOCOL Secao Validacao — 'apenas quando referenciado').
    core/ e sibling do Brain (fora do brain_root), alvo de edges empirical_anchor
    (e source/data_ref via '../core/...'). referenced_rels: set de paths repo-
    relativos ('core/...') que algum edge aponta como `to`. Devolve
    {rel_posix: abspath} ordenado, so dos que existem em disco."""
    out = {}
    core_root = os.path.join(os.path.abspath(repo_root), "core")
    if not os.path.isdir(core_root):
        return out
    for rel in referenced_rels:
        if not rel.startswith("core/") or not rel.endswith(".md"):
            continue
        abspath = os.path.join(os.path.abspath(repo_root), rel)
        # guarda anti-traversal: o real precisa ficar sob core_root
        real = os.path.realpath(abspath)
        if real != core_root and not real.startswith(core_root + os.sep):
            continue
        if os.path.isfile(abspath):
            out[rel] = abspath
    return dict(sorted(out.items()))


def stat_and_hash(abspath):
    """(mtime_iso, sha256) do arquivo. mtime em ISO-8601 UTC."""
    from datetime import datetime, timezone
    st = os.stat(abspath)
    mtime = datetime.fromtimestamp(st.st_mtime, timezone.utc).isoformat(
        timespec="seconds")
    with open(abspath, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    return mtime, sha


def classify_changes(scanned, prev_files):
    """Particiona os paths varridos vs a tabela files anterior.

    scanned: {path: (mtime, sha)}. prev_files: {path: (sha, mtime)}.
    Devolve dict {unchanged, changed, new, missing} (listas de paths).
    """
    changes = {"unchanged": [], "changed": [], "new": [], "missing": []}
    for path, (_mtime, sha) in scanned.items():
        if path not in prev_files:
            changes["new"].append(path)
        elif prev_files[path][0] != sha:
            changes["changed"].append(path)
        else:
            changes["unchanged"].append(path)
    for path in prev_files:
        if path not in scanned:
            changes["missing"].append(path)
    for k in changes:
        changes[k].sort()
    return changes


# ===========================================================================
# Frontmatter — extrator de vocabulario fechado (regex, NAO um parser YAML geral)
# ===========================================================================
def split_frontmatter(content):
    """(fm_text, body). fm_text='' se nao ha bloco '---\\n...\\n---' no topo."""
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", content, re.DOTALL)
    if m:
        return m.group(1), m.group(2)
    return "", content


# v1.110.0 — o frontmatter que existe e que o motor nao ve.
#
# `split_frontmatter` usa `re.match`, que ancora no INICIO DA STRING: uma
# unica linha antes do `---` — um titulo, um comentario de cabecalho, uma
# linha em branco — e o bloco inteiro deixa de existir para o motor. E o
# modo de falha e mudo por construcao: nao ha erro de parse, ha AUSENCIA de
# frontmatter, que e um estado legitimo. `id`, `sources`, `anchor_refs`,
# `active_track`, `evidence` — nada disso e lido, e nada disso e reclamado.
#
# Medido nos proprios templates do plugin: **12 de 14** tinham linha 1
# diferente de `---`, e QUATRO deles sao semeados verbatim pelo
# `render_init.py` em todo `/init` — entre eles o `bug-log.md`, que alimenta
# a dimensao 2 do `/readiness launch` (severidade `critical`).
#
# O detector precisa separar duas coisas que se parecem no disco:
#   - frontmatter DESLOCADO: apos o `---` vem uma chave YAML e existe um
#     `---` de fechamento adiante -> defeito, `high`;
#   - REGUA HORIZONTAL: `---` seguido de prosa ou titulo markdown -> uso
#     legitimo e comum, silencio absoluto.
# Sem essa discriminacao o detector acusaria todo documento com secoes
# separadas por regua — que e a maioria — e seria desligado na primeira
# rodada, junto com o sinal verdadeiro.
_YAML_KEY_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_.-]*\s*:(\s|$)")


def frontmatter_displaced(content):
    """Posicao (1-indexada) de um frontmatter que existe FORA da posicao zero.

    Retorna `None` quando: ja esta na posicao zero (caso correto), nao ha
    bloco algum, ou o `---` encontrado e regua horizontal.
    """
    if content.startswith("---\n") or content.startswith("---\r\n"):
        return None                      # correto — nada a dizer
    linhas = content.split("\n")
    for i, linha in enumerate(linhas):
        if linha.strip() != "---":
            continue
        # a primeira linha nao-vazia depois do delimitador decide o que ele e
        seguinte = next((l for l in linhas[i + 1:] if l.strip()), "")
        if not _YAML_KEY_RE.match(seguinte):
            return None                  # regua horizontal — legitimo
        # e preciso existir fechamento, ou nao e um bloco
        if not any(l.strip() == "---" for l in linhas[i + 1:]):
            return None
        return i + 1
    return None


# v1.107.0 — os literais nulos do YAML, na grafia que a especificacao admite.
#
# `~` e a forma canonica curta; `null` e a longa; as variantes de caixa sao
# validas. `none`/`None` NAO sao YAML, mas sao o que um escritor humano ou um
# agente escreve por habito de Python — e o custo de aceita-las e zero, porque
# nenhum campo do plugin tem `none` como valor legitimo.
_YAML_NULL_LITERALS = frozenset({"null", "~", "none"})


# v1.142.0 — a sentinela do escalar dobrado. Ver `_scalar`.
_FOLDED_SCALAR_SENTINEL = "\x00folded-scalar-unsupported"


def _scalar(v):
    """Limpa um valor escalar YAML (aspas, comentario inline) e NORMALIZA nulo.

    v1.107.0 — o literal nulo NAO era convertido, e a string `'null'` e truthy.

    O efeito medido: `supersedes_run: null` — **o valor que o schema documenta
    para "nao supera nada", e o estado de toda primeira rodada** — produzia uma
    aresta apontando para um no literalmente chamado `"null"`. De 8 arestas
    `supersedes` de um projeto, **8 nasceram quebradas**.

    O alcance nunca foi deste campo: os schemas declaram **375 campos** como
    `| null`, dos quais ~28 sao lidos pelo motor e **21 alimentam derivacao de
    aresta**. Sao **15 sitios** que criam aresta sob teste de verdade e **12**
    que mudam o veredito de um detector. Os tres mais caros desligam correcoes
    recentes: `refusal_rationale: null` anula a normalizacao
    `recusado`->`aberto` (a regra existe para impedir "recusa sem racional");
    `type: null` desliga a isencao de teto de `task`/`qa-report`; e
    `created_at: null` zera o `round_scope_uncovered`, porque `'null'` e
    lexicograficamente MAIOR que qualquer data ISO.

    **Ja havia dez guardas ad-hoc** contra esta string, espalhadas por tres
    hooks — nenhuma cobrindo `none`, tres sensiveis a caixa. Dez guardas para
    o mesmo defeito sao dez guardas que hoje coincidem: a normalizacao passa a
    ser UMA, aqui, e as dez viram defesa em profundidade.

    **A citacao e preservada, e isso e semantica de YAML, nao conveniencia.**
    `campo: null` e o valor nulo; `campo: "null"` e a *string* "null". A
    normalizacao roda ANTES de tirar as aspas justamente para nao apagar o
    escape de quem precisa do literal textual.
    """
    if v is None:
        return None
    v = v.strip()
    # remove comentario inline so quando nao dentro de aspas
    citado = bool(v) and v[0] in ("'", '"')
    if not citado:
        v = re.sub(r"\s+#.*$", "", v).strip()
        # v1.107.0 — nulo NU vira None. Citado nao: e a string.
        #
        # NOTA DE ESCOPO (honesta): o guard `not citado` e redundancia
        # defensiva neste ponto, nao a protecao load-bearing. Um valor citado
        # chega aqui AINDA COM AS ASPAS (`'"null"'`), que nao casa nenhum
        # literal — as aspas ja protegem sozinhas. O guard existe para que a
        # protecao continue valendo se alguem mover o desaspamento para cima,
        # e por isso o mutante que o remove e EQUIVALENTE: nenhum insumo o
        # distingue. A semantica citado-vs-nu e verificada diretamente no
        # parser pelo grupo (ax).
        if v.lower() in _YAML_NULL_LITERALS:
            return None
    if len(v) >= 2 and v[0] == v[-1] and v[0] in ("'", '"'):
        v = v[1:-1]
    # v1.142.0 — o ESCALAR DOBRADO nao e suportado, e sumia em silencio.
    #
    # `_list_of_maps` e leitor POR LINHA, nao YAML. Um `rationale: >-` seguido
    # de linhas indentadas extraia a string literal `">-"` como se fosse o
    # valor, e as continuacoes **caiam no vazio sem `else`**. Pior: uma
    # continuacao que contivesse `palavra:` onde `palavra` esta no vocabulario
    # fechado **sobrescrevia** a sub-chave.
    #
    # Devolver o marcador seria manter o silencio com outra roupa; devolver
    # `None` faria o campo parecer ausente. O marcador vira sentinela explicita,
    # e quem consome sabe distinguir "nao escrito" de "escrito numa forma que o
    # leitor nao suporta".
    if v in (">-", ">", "|-", "|", ">+", "|+"):
        return _FOLDED_SCALAR_SENTINEL
    return v if v else None


def _strip_inline_comment(v):
    """Remove `  # ...` fora de aspas (a mesma regra de `_scalar`, isolada).

    v1.85.0 — extraida porque a deteccao de colecao vazia precisa dela: um
    `sources: []  # sem fontes` nao e a string `[]`, e comparar cru fazia o
    detector de extracao-zero acusar a forma canonica de declarar vazio.
    """
    if v is None:
        return ""
    v = v.strip()
    if v and v[0] not in ("'", '"'):
        v = re.sub(r"\s+#.*$", "", v).strip()
    return v


# colecao de fluxo VAZIA (`[]` / `{}`, com espaco interno tolerado)
_EMPTY_FLOW_RE = re.compile(r"^(?:\[\s*\]|\{\s*\})$")


def _parse_inline_map(rest, known):
    """`- { path: "x", type: spec }` -> dict das sub-chaves conhecidas.

    v1.85.0 — YAML de fluxo por item, que o extrator lia como ZERO entradas.
    A forma e valida, qualquer serializador a produz, e o silencio era total:
    as ancoras declaradas simplesmente nunca viravam aresta.

    Escopo: item `- { ... }` de UMA linha dentro de lista em bloco. A partir da
    v1.120.0 a lista de fluxo TOP-LEVEL (`sources: [{...}]`) tambem e lida — o
    `_block_lines` a expande em itens de bloco e o fluxo cai aqui pelo mesmo
    caminho. Ate a v1.119.0 ela ficava fora, com o `frontmatter_zero_extraction`
    apenas SINALIZANDO — e sinalizar nao e ler.

    O split por virgula e um scanner com estado de aspa: `"a, b"` e UM valor,
    nao dois. Sub-chave fora do vocabulario fechado e descartada (mesma regra
    do caminho em bloco). Devolve None quando nao e mapa inline fechado.
    """
    body = _strip_inline_comment(rest)
    if not (body.startswith("{") and body.endswith("}")):
        return None
    fields, buf, quote = [], [], None
    for ch in body[1:-1]:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
        elif ch in ("'", '"'):
            quote = ch
            buf.append(ch)
        elif ch == ",":
            fields.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
    fields.append("".join(buf))
    out = {}
    for f in fields:
        k, sep, v = f.partition(":")
        k = k.strip()
        if sep and re.fullmatch(r"[A-Za-z0-9_]+", k) and k in known:
            val = _scalar(v)
            if val is not None:
                out[k] = val
    return out or None


def _top_scalar(fm_text, key):
    """Valor escalar de uma chave top-level (coluna 0).

    So devolve o valor INLINE na mesma linha da chave. Se a chave e um bloco
    (dict/list multi-linha, ex.: `summary:\\n  totals:\\n    ...`), o valor
    inline e vazio -> devolve None (a chave nao e um escalar). Usa [^\\S\\n]*
    (whitespace EXCETO newline) apos o `:` — o `\\s*` antigo sangrava para a
    linha seguinte e capturava o primeiro filho do bloco como se fosse o
    escalar (ex.: `summary:` bloco virava a string 'totals:'), corrompendo o
    canonical_description + quebrando o YAML da projecao (index.yaml)."""
    m = re.search(rf"(?m)^{re.escape(key)}[^\S\n]*:[^\S\n]*(.*)$", fm_text)
    if not m:
        return None
    return _scalar(m.group(1))


def _split_flow_sequence(body):
    """`[a, {b: c}, "d, e"]` -> ['a', '{b: c}', '"d, e"']; None se nao e sequencia.

    v1.120.0 — a sequencia de fluxo TOP-LEVEL (`sources: [{path: x}]`) era a
    ultima forma de YAML VALIDO que o extrator lia como ZERO. O
    `_parse_inline_map` (v1.85.0) cobriu o item de fluxo DENTRO de lista em
    bloco e deixou a lista inteira de fora **por escopo deliberado**, com o
    `frontmatter_zero_extraction` como consolo — mas sinalizar nao e ler: as
    ancoras declaradas continuavam nao virando aresta.

    Scanner com estado de aspa E de profundidade: virgula dentro de `{}`/`[]`
    ou dentro de aspas nao separa item. Devolve `[]` para a sequencia vazia
    (que e uma declaracao legitima, nao uma falha de leitura).
    """
    body = _strip_inline_comment(body)
    if not (body.startswith("[") and body.endswith("]")):
        return None
    inner = body[1:-1].strip()
    if not inner:
        return []
    items, buf, quote, depth = [], [], None, 0
    for ch in inner:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
            continue
        if ch in ("'", '"'):
            quote = ch
            buf.append(ch)
            continue
        if ch in "[{":
            depth += 1
        elif ch in "]}":
            depth -= 1
        if ch == "," and depth == 0:
            items.append("".join(buf).strip())
            buf = []
            continue
        buf.append(ch)
    tail = "".join(buf).strip()
    if tail:
        items.append(tail)
    return [i for i in items if i]


# Item de lista na COLUNA ZERO (`- x`) — YAML valido sob chave de topo, e a
# forma que os serializadores padrao emitem.
_COL0_LIST_ITEM_RE = re.compile(r"^-(?:\s|$)")


def _block_lines(fm_text, key):
    """Linhas do bloco sob `key:` (top-level), sem a linha do key.

    v1.120.0 — DUAS formas de YAML valido deixam de ser invisiveis:

    **(a) Item de lista na coluna zero.** `chave:\\n- item` e valido e e o que
    `yaml.dump` emite por PADRAO. A regra antiga parava em qualquer nao-espaco
    na coluna zero, entao o bloco inteiro sumia. Os blocos de
    `acceptance_criteria` sobreviviam por um fallback que pega `criterion_id:`
    solto no frontmatter cru — ou seja, **funcionavam por acidente**, e uma
    limpeza futura desse fallback os quebraria todos de uma vez.

    **(b) Sequencia de fluxo top-level.** Era tratada como "escalar inline, sem
    bloco". Agora e expandida em linhas de bloco equivalentes e o parser a
    jusante (`_list_of_maps`/`_list_of_scalars`) a le sem saber a diferenca —
    **um parser, uma gramatica**; dois parsers para a mesma gramatica divergem.

    `chave: []` (colecao vazia DECLARADA) continua devolvendo `[]` sem alarme:
    ali o zero E a verdade, e `_EMPTY_FLOW_RE`/`zero_extraction_keys` ja a
    distinguem da extracao-zero por dialeto.
    """
    lines = fm_text.splitlines()
    out, capturing = [], False
    key_re = re.compile(rf"^{re.escape(key)}\s*:\s*(.*)$")
    for line in lines:
        if not capturing:
            m = key_re.match(line)
            if m:
                capturing = True
                inline = _strip_inline_comment(m.group(1))
                if inline and not inline.startswith("#"):
                    if _EMPTY_FLOW_RE.match(inline):
                        return []          # colecao vazia DECLARADA
                    flow = _split_flow_sequence(inline)
                    if flow is not None:
                        return ["- " + it for it in flow]
                    return []              # escalar inline, sem bloco
            continue
        # Fim do bloco: fecho do frontmatter, ou chave de topo — coluna zero que
        # NAO seja item de lista. Linha vazia e item na coluna zero seguem.
        if line.strip() == "":
            out.append(line)
            continue
        if re.match(r"^---\s*$", line):
            break
        if re.match(r"^\S", line) and not _COL0_LIST_ITEM_RE.match(line):
            break
        out.append(line)
    return out


# v1.154.0 — o vocabulario FECHADO de sub-chave de item, agora CONSTANTE de
# modulo. Ele viveu como local de `_list_of_maps` desde que existe, e o regime
# ("todo campo novo registra aqui na MESMA release, ou nao existe para o motor")
# era um comentario — nao executavel, e furado 6 vezes entre v1.107.0 e
# v1.153.0. O icamento existe para o censo (br): a mesma tupla que o parser
# consome e a que o guarda compara com os schemas, sem copia.
_LIST_ITEM_KNOWN_KEYS = ("path", "to", "type", "target_section", "source_section",
    "description", "rationale", "outcome", "consultation_kind",
    "stack", "platform", "plugin_version_at_consultation",
    # v1.77.0 — canal de achado. O vocabulario e FECHADO por design:
    # sub-chave ausente daqui e descartada em silencio. Todo campo novo
    # de item de lista precisa ser registrado aqui na MESMA release que
    # o cria, ou ele nao existe para o motor.
    "finding_ref", "finding_state", "refusal_rationale", "emitted_at",
    # v1.98.0 — o caminho de VOLTA (`closes_findings[]`) e o estado
    # POR ACAO. `review` e o alvo (o relatorio que emitiu o achado);
    # `action_ref` diz QUAL acao daquele achado fechou, porque um
    # achado com tres acoes pode fechar em tres atos diferentes.
    "review", "action_ref", "action_state", "closed_by",
    # v1.121.0 — a FASE-DONA do achado devolvido. Ver a coluna
    # `edge_finding_meta.owner_phase`: leitor sem escritor por 28
    # versoes, porque o campo vivia num bloco que nao vira aresta.
    "owner_phase",
    # v1.102.0 — `foresight_measures[]` (v1.94.0) tinha DETECTOR e nao
    # tinha PRODUTOR: os 4 schemas especializados nao herdavam o bloco
    # e nenhum agente o escrevia, entao `open_p0_count` era sempre 0 e
    # `silenced_with_open_p0` era INALCANCAVEL. Aqui entram as
    # sub-chaves para que o bloco, agora escrito, exista para o motor.
    "measure", "priority", "state", "absorbed_by",
    # v1.123.0 — DECIDIDO nao e CONSTRUIDO, e EXTINTO nao e
    # RESOLVIDO. Sem estas tres chaves, "decidido e nao
    # materializado" e um estado real e invisivel, e o extinto
    # e contado junto do resolvido, inflando o gate para cima.
    "closed_as_decision", "materialized_by", "extinct_at",
    "extinct_reason",
    # v1.123.0 — o bloco `supersedes[]` do artefato de revisao.
    "section", "revises",
    # v1.141.0 — as sub-chaves de `transversal_decisions[]` (v1.140.0).
    # Sem elas o bloco existe no schema, e escrito pelos 32 agentes de
    # lente, e **nao existe para o motor** — que e literalmente o
    # regime declarado tres comentarios acima. `axis_id` e a que carrega
    # a identidade; `statement`/`obligation` sao prosa e entram para que
    # o item nao fique sem chave reconhecida e vire entrada vazia.
    "axis_id", "statement", "obligation", "verifiable_as",
    "source_anchor",
    # v1.153.0 — as sub-chaves de `touches[]`, o territorio da fatia.
    # Registradas na MESMA release que cria o bloco, porque o regime
    # tres comentarios acima e literal: sub-chave ausente daqui e
    # DESCARTADA EM SILENCIO. Sem estas duas, `touches[]` existiria no
    # schema, seria escrito pelo `sdd-slice` §4.2-bis, e o denominador
    # do `lens_coverage_index` seria `null` para sempre — a mesma
    # classe de defeito que esta release existe para fechar, dentro
    # dela. `paths[]` NAO entra: e lista aninhada (que este parser nao
    # le) e serve ao revisor humano, nao ao motor; o que a conta
    # precisa e a `class`.
    "class", "evidence",
    "absence_checked_against", "corpus", "terms", "result",
    # v1.120.0 — a FONTE QUE NAO E ARQUIVO. O schema tem
    # `kind: operator-directive` (a fala do operador, uma decisao de
    # produto, um dado trazido de fora) e nao tinha como dizer "sem
    # arquivo". A sub-chave nem chegava ao motor: `kind` estava fora
    # deste vocabulario, entao era descartada em silencio, e os
    # projetos inventaram `path: "<inline>"` para preencher o campo
    # obrigatorio. O motor lia um valor, fabricava a aresta, e o
    # resolvedor a reportava `artifact_not_found` — **uma declaracao
    # correta de que nao existe artefato virava defeito no grafo.**
    "kind", "origin",
    # v1.154.0 — o censo (br) nasceu MEDINDO 9 blocos com sub-chave
    # declarada em schema e descartada aqui em silencio (o pior deles:
    # `inapplicable_areas[]`, cujo contador era 0 ESTRUTURAL — o campo
    # construido para tornar visivel o dominio "avaliado e excluido"
    # nao podia sair de zero). Os ESCALARES entram; lista aninhada NAO
    # entra (este parser fragmenta `- item` em itens-fantasma) — cada
    # uma tem leitor dedicado (`_anchor_to_in_items`) ou isencao
    # declarada em `_LIST_SUBKEY_EXEMPT`, e o grupo (br) do self-test
    # e quem impede a proxima sub-chave de nascer fora do regime.
    #
    # Registrar `reason` cria item-fantasma BENIGNO onde uma lista
    # aninhada carrega `reason:` em item proprio (`waived_for[]`): o
    # consumidor filtra por chave-identidade (`axis_id`) e o fantasma
    # nao a tem. Documentado aqui porque um efeito colateral sem nome
    # e a materia-prima do proximo relatorio de defeito.
    "area", "reason", "revisit_when",
    "surface", "condition",
    "closure_kind", "open_rationale",
    "prior_verdicts_invalidated", "reconfirm_since",
    "failed_absolute_path",
    "discriminator",
    "discovery_kind",
    "what",
    "topic", "resolved_via",
    # v1.157.0 — `implementation_record.files_touched[]` vira familia extraida
    # (o comparador pos-fato le o manifesto), e `change` e a sub-chave dela que
    # faltava — registrada na MESMA release, como o regime manda e o (br) cobra.
    # E as tres de `entries[]` que o validador da regra 7 do bug-log consome
    # (o restante da familia e isencao-coringa — ver `_LIST_SUBKEY_EXEMPT`).
    "change", "entry_id", "brain_update_needed", "brain_update_ref")


def _list_of_maps(fm_text, key):
    """Lista de mapas sob `key:` (ex.: sources[], consumers[], manual_edges[]).

    Cada item comeca com '- ' e tem sub-chaves indentadas. Devolve lista de dicts.
    Reconhece as sub-chaves conhecidas: path, to, type, target_section,
    source_section, description, rationale.
    """
    block = _block_lines(fm_text, key)
    items, cur = [], None
    known = _LIST_ITEM_KNOWN_KEYS
    for line in block:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        # inicio de item: "- key: val" ou "-"
        item_start = re.match(r"^\s*-\s*(.*)$", line)
        if item_start:
            if cur is not None:
                items.append(cur)
            cur = {}
            rest = item_start.group(1)
            # v1.85.0 — mapa inline `- { k: v, ... }`: YAML valido que o
            # extrator lia como zero. Cobre TODAS as chaves de ancora de uma
            # vez (sources, consumers, manual_edges, parts, findings_returned,
            # anchor_refs.*, consults_canonical) porque o parser e compartilhado.
            if rest.lstrip().startswith("{"):
                inline_map = _parse_inline_map(rest, known)
                if inline_map:
                    cur.update(inline_map)
                continue
            kv = re.match(r"^([A-Za-z0-9_]+)\s*:\s*(.*)$", rest)
            if kv and kv.group(1) in known:
                cur[kv.group(1)] = _scalar(kv.group(2))
            elif rest and ":" not in rest:
                # "- valor" simples (lista de escalares) -> guarda como path
                val = _scalar(rest)
                if val:
                    cur["path"] = val
            continue
        if cur is not None:
            kv = re.match(r"^\s+([A-Za-z0-9_]+)\s*:\s*(.*)$", line)
            if kv and kv.group(1) in known:
                cur[kv.group(1)] = _scalar(kv.group(2))
    if cur is not None:
        items.append(cur)
    return [it for it in items if it]


# v1.154.0 — as sub-chaves de item que os schemas DECLARAM e o vocabulario de
# `_list_of_maps` deliberadamente NAO registra. Cada entrada carrega a razao, e
# o grupo (br) do self-test ASSERE A VIGENCIA: isencao cujo par (familia,
# sub-chave) sumiu dos schemas FALHA — uma lista de isencoes que ninguem poda
# vira o esconderijo da proxima regressao (molde da isencao do (bo)).
_LIST_SUBKEY_EXEMPT = frozenset({
    ("touches", "paths",
     "lista aninhada; serve ao revisor humano — a conta usa `class` (v1.153.0)"),
    ("transversal_decisions", "applies_to",
     "mapa aninhado; achatado via `surface`/`condition` (registrados)"),
    ("transversal_decisions", "waived_for",
     "lista aninhada; o indice conta a dispensa no lado da SPEC "
     "(`lens_decisions.waived`), nao no da lente"),
    ("empirical", "anchor_to",
     "lista aninhada; leitor dedicado `_anchor_to_in_items` emite as arestas"),
    ("empirical", "lens_refs", "lista aninhada; rastro para o revisor"),
    ("empirical", "briefing_sections", "lista aninhada; rastro para o revisor"),
    ("empirical", "constraints_lifted",
     "lista aninhada; o lift materializa em acceptance_criteria/DoD"),
    # v1.154.0 — HOMONIMO aninhado, pego pela 1a rodada do proprio (br): o
    # `code_measurements.parts[]` do task-schema (orcamento composto, v1.117.0)
    # compartilha o NOME com a familia coesa `parts[]` de topo que o motor le.
    # O extrator busca a familia na coluna zero — o orcamento nunca e lido — e
    # registrar as tres chaves abencoaria a colisao em vez de nomea-la (a
    # licao do `archetype_identified`, v1.100.0: homonimo com vocabularios
    # disjuntos engana ate quem mede).
    ("parts", "part",
     "homonimo aninhado: `code_measurements.parts[]` (orcamento) nao e a "
     "familia coesa de topo que o motor extrai"),
    ("parts", "value",
     "homonimo aninhado: `code_measurements.parts[]` (orcamento)"),
    ("parts", "share_pct",
     "homonimo aninhado: `code_measurements.parts[]` (orcamento)"),
    # v1.157.0 — a primeira familia HOMONIMA MULTI-SCHEMA que o censo pegou, e
    # ele a pegou NO ATO em que ela nasceu: o validador da regra 7 do bug-log
    # chamou `_list_of_maps(raw, "entries")` e o (br) exigiu, na mesma rodada,
    # a adjudicacao das ~60 sub-chaves que QUATRO schemas declaram sob o mesmo
    # nome com vocabularios disjuntos (bug-log, operational-log,
    # model-selection-playbook, interaction-inventory) — o `archetype_identified`
    # da v1.100.0 em escala de familia. O motor le exatamente TRES sub-chaves,
    # em contexto bug-log (registradas acima); registrar as ~60 alheias
    # abencoaria a colisao. O coringa `*` isenta o RESTO da familia com a
    # razao escrita — e a vigencia continua valendo (a familia precisa seguir
    # declarada em schema, senao a isencao apodrece e falha).
    ("entries", "*",
     "familia homonima multi-schema (4 vocabularios disjuntos sob o mesmo "
     "nome); o motor le so entry_id/brain_update_needed/brain_update_ref em "
     "contexto bug-log — registrar as ~60 alheias abencoaria a colisao"),
})


def _anchor_to_in_items(texto, family):
    """v1.154.0 — os `anchor_to[]` ANINHADOS de uma lista de mapas.

    `_list_of_maps` nao le lista aninhada (fragmenta `- item` em item-fantasma)
    e por isso `anchor_to` fica FORA do vocabulario dele — isencao declarada em
    `_LIST_SUBKEY_EXEMPT`. A v1.142.0 "curou" o `empirical[]` lendo
    `item.get("anchor_to")` — uma chave que o parser descartava: o laco
    compilava, a docstring prometia, e a emissao era ZERO. Medido nesta
    auditoria: **96 releases com a rota morta e aparencia de resolvida**, que e
    o estado que o proprio codigo nomeia como o pior. Este leitor percorre o
    bloco por linhas e resolve as DUAS formas canonicas (fluxo
    `anchor_to: [a, b]` e bloco `anchor_to:` + `- a`).
    """
    out = []
    linhas = _block_lines(texto, family)
    _uteis = [l for l in linhas if l.strip()]
    _base = min((len(l) - len(l.lstrip()) for l in _uteis), default=0)
    dentro, prof_anchor = False, 0
    for raw in linhas:
        line = raw[_base:] if len(raw) >= _base else raw
        if not line.strip() or line.strip().startswith("#"):
            continue
        m = re.match(r"^(\s*)(?:-\s+)?anchor_to\s*:\s*(.*)$", line)
        if m:
            prof_anchor = len(m.group(1))
            inline = _strip_inline_comment(m.group(2))
            if inline:
                flow = _split_flow_sequence(inline)
                if flow:
                    out.extend(_scalar(f) for f in flow)
                dentro = False
            else:
                dentro = True
            continue
        if dentro:
            dm = re.match(r"^(\s*)-\s*(.+?)\s*$", line)
            if dm and len(dm.group(1)) > prof_anchor:
                out.append(_scalar(dm.group(2)))
                continue
            dentro = False
    return [x for x in out if x]


def _list_of_scalars(fm_text, key):
    """Lista de escalares sob `key:` (ex.: parts[] simples, must_read_together)."""
    block = _block_lines(fm_text, key)
    out = []
    for line in block:
        m = re.match(r"^\s*-\s*(.+)$", line)
        if m:
            val = _scalar(m.group(1))
            if val:
                out.append(val)
    return out


def _nested_list(fm_text, parent, child):
    """Lista de escalares sob parent:\\n  child:\\n    - x (2 niveis)."""
    block = _block_lines(fm_text, parent)
    out, in_child = [], False
    child_re = re.compile(rf"^\s+{re.escape(child)}\s*:\s*(.*)$")
    for line in block:
        if not in_child:
            m = child_re.match(line)
            if m:
                in_child = True
                inline = m.group(1).strip()
                if inline and inline.startswith("["):
                    # forma inline [a, b, c] — corta ate o ] de fechamento
                    # (descarta comentario inline pos-`]`, senao o ultimo
                    # elemento fica poluido com `]  # ...`).
                    end = inline.find("]")
                    body_in = inline[1:end] if end != -1 else inline[1:]
                    return [x.strip().strip('"').strip("'")
                            for x in body_in.split(",") if x.strip()]
            continue
        m = re.match(r"^\s*-\s*(.+)$", line)
        if m:
            out.append(_scalar(m.group(1)))
        elif re.match(r"^\s+\S+\s*:", line):
            break
    return [x for x in out if x]


# --- Detectores de "sintaxe valida, semantica perdida" (v1.74.0+) ------------
#
# O parser do brain-map tem vocabulario fechado e e tolerante por design: o que
# ele nao reconhece, ele ignora. Isso e correto — e produz a pior assinatura de
# falha possivel, porque uma chave escrita num dialeto que o extrator nao le
# devolve ZERO entradas, e zero e exatamente o que uma chave legitimamente vazia
# devolveria. Nada no artefato distingue "ancorado" de "parece ancorado".
#
# Os tres detectores abaixo nao mudam o parser: eles fazem o extrator RECUSAR o
# vazio suspeito, emitindo warning quando ha corpo e nao ha extracao.

# Chaves list-valued de topo cuja extracao pode falhar em silencio.
_ZERO_EXTRACTION_TOP_KEYS = (
    "sources", "consumers", "manual_edges", "parts", "must_read_together_with",
    # v1.142.0 — as cinco chaves que o `_list_of_maps` le e NENHUM detector
    # cobria. Uma delas extrair zero por dialeto ilegivel produzia o mesmo
    # silencio que as cinco acima produziam antes da v1.120.0 — e `supersedes`
    # e `closes_findings` sao justamente as que carregam ARESTA: extracao zero
    # ali nao e um campo vazio, e uma ligacao que some.
    "supersedes", "closes_findings", "findings_returned",
    "foresight_measures", "inapplicable_areas",
)


def duplicate_frontmatter_keys(fm_text):
    """Chaves de TOPO repetidas no frontmatter (v1.74.0+).

    YAML com chave duplicada e mal-formado. Parsers permissivos aplicam
    `last-wins` em silencio; parsers estritos (`ruamel` com deteccao de
    duplicata, `yaml.v3` com KnownFields) ERRAM. Um artefato que so funciona sob
    o parser mais permissivo da cadeia nao e um artefato valido — e os dois
    blocos podem divergir entre si, caso em que metade dos leitores enxerga uma
    verdade e metade enxerga outra.
    """
    seen, dups = {}, []
    for line in (fm_text or "").splitlines():
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:", line)
        if not m:
            continue
        k = m.group(1)
        seen[k] = seen.get(k, 0) + 1
    for k, n in seen.items():
        if n > 1:
            dups.append(f"{k} (x{n})")
    return sorted(dups)


def folded_scalar_keys(fm):
    """Sub-chaves cujo valor caiu na sentinela de ESCALAR DOBRADO (v1.142.0+).

    `_list_of_maps` e leitor POR LINHA: `rationale: >-` seguido de linhas
    indentadas extraia a string `">-"` como valor, e as continuacoes caiam no
    vazio **sem `else`**. Nao havia aviso nenhum — e `zero_extraction_keys` e
    cego a este caso por dois motivos: a chave nao extrai zero (o item existe),
    e ele so cobre chaves de topo.

    Aqui a sentinela vira sinal. Trocar um silencio por outro nao seria cura.
    """
    achados = []

    def _varre(obj, caminho):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if isinstance(v, str) and v == _FOLDED_SCALAR_SENTINEL:
                    achados.append(f"{caminho}.{k}" if caminho else str(k))
                else:
                    _varre(v, f"{caminho}.{k}" if caminho else str(k))
        elif isinstance(obj, list):
            for n, it in enumerate(obj):
                _varre(it, f"{caminho}[{n}]")

    _varre(fm or {}, "")
    return sorted(set(achados))


# v1.143.0 — o vocabulario de CHAVE DE TOPO e DERIVADO, nunca escrito a mao.
#
# A assimetria que este aviso fecha, medida em v1.139.0:
#
#   | caso                                    | tratamento           |
#   |-----------------------------------------|----------------------|
#   | `manual_edges[].type` fora do catalogo  | **avisa em `high`**  |
#   | sub-chave de lista fora do vocabulario  | descartada, com regime declarado |
#   | **chave de TOPO fora do vocabulario**   | **nenhum aviso**     |
#
# Busca por `unknown_key`/`campo desconhecido` no motor: **zero ocorrencias**.
# Nao era silencio deliberado — a validacao **nao existia**.
#
# O caso e pior que o de sub-chave por dois motivos: (a) chave de topo e onde
# vivem os campos load-bearing (`revises`, `parent`, `pointed_from_briefing`),
# entao o vizinho inventado **herda credibilidade visual**; (b) nao existe a
# mesma pressao de revisao que um bloco de lista recebe. Medido: um campo
# inventado em **tres artefatos, escritos em duas sessoes**, com zero
# ocorrencias do nome em toda a arvore do plugin.
#
# **E POR QUE DERIVADO.** A primeira implementacao usou uma lista escrita a mao
# com ~70 chaves. Medida contra o corpus do proprio plugin: **562 ocorrencias,
# 157 chaves distintas, em 90 artefatos** — porque cada tema de `core/` declara
# campos proprios no schema dele (`compliance_doc_kind`, `tribunal_run_id`,
# `enrichment_status`, ...). Um detector que dispara em quase todo o corpus e
# ruido, e ruido ensina a ser ignorado — que e literalmente o defeito que a
# mesma auditoria mediu no indice de migracoes.
#
# Derivado dos blocos YAML dos proprios schemas, o mesmo corpus fecha em
# **ZERO ocorrencias** — e uma chave genuinamente inventada continua aparecendo,
# porque nenhum schema a declara. *A lista a mao e o defeito; a derivacao e a
# cura, e ela e a mesma que o `DERIVED_COUNTER_INVARIANT` prescreve.*
_TOP_KEY_VOCAB_CACHE = None


def known_top_keys(plugin_root=None):
    """Vocabulario de chave de topo, DERIVADO dos schemas (v1.143.0+)."""
    global _TOP_KEY_VOCAB_CACHE
    if _TOP_KEY_VOCAB_CACHE is not None:
        return _TOP_KEY_VOCAB_CACHE
    raiz = plugin_root or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    vocab = set()
    for sub in ("schemas", "templates", "_core"):
        base = os.path.join(raiz, sub)
        for dirpath, _dirs, files in os.walk(base):
            for fn in files:
                if not fn.endswith(".md"):
                    continue
                try:
                    with open(os.path.join(dirpath, fn), encoding="utf-8") as fh:
                        c = fh.read()
                except OSError:
                    continue
                blocos = re.findall(r"```ya?ml\n(.*?)```", c, re.S)
                m = re.match(r"^---\s*\n(.*?)\n---", c, re.S)
                if m:
                    blocos.append(m.group(1))
                for blk in blocos:
                    for line in blk.splitlines():
                        mm = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:", line)
                        if mm:
                            vocab.add(mm.group(1))
    _TOP_KEY_VOCAB_CACHE = frozenset(vocab)
    return _TOP_KEY_VOCAB_CACHE


def frontmatter_unknown_top_keys(fm_text, plugin_root=None):
    """Chaves de TOPO fora do vocabulario DERIVADO (v1.143.0+).

    Severidade `info`, nao `medium` — **o frontmatter legitimamente carrega
    prosa de projeto**, e um aviso mais alto puniria substrato valido. O sinal
    existe para que o campo inventado seja VISTO, nao para proibir extensao.
    """
    if not fm_text:
        return []
    vocab = known_top_keys(plugin_root)
    if len(vocab) < 100:
        # EMPTY_EXTRACTION_INVARIANT: um vocabulario pequeno demais nao e
        # vocabulario — e a derivacao quebrada, e emitir sobre ele acusaria
        # todo o corpus. O silencio aqui e a saida CORRETA.
        return []
    achadas = []
    for line in fm_text.splitlines():
        if re.match(r"^\s*#", line) or not line.strip():
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:", line)
        if m and m.group(1) not in vocab and m.group(1) not in achadas:
            achadas.append(m.group(1))
    return achadas


def zero_extraction_keys(fm_text, fm):
    """Chaves conhecidas com CORPO mas com ZERO entradas extraidas (v1.74.0+).

    Causa tipica: sub-chave fora do **vocabulario fechado** de `_list_of_maps`
    (`- caminho: x` em vez de `- path: x`), mapeamento onde se esperava
    sequencia (`sources: {path: x}`), ou indentacao fora do dialeto. O parser
    aceita, o extrator devolve vazio, e nenhum sinal e emitido — as ancoras
    simplesmente nao viram edges. Aqui o silencio vira warning.

    v1.120.0 — o **YAML de fluxo** saiu desta lista de causas porque deixou de
    ser causa: `sources: [{path: x}]` agora e LIDO (`_split_flow_sequence`).
    Afiar o extrator e melhor que avisar sobre ele; o detector fica com o que
    permanece genuinamente ilegivel.

    v1.85.0 — COLECAO VAZIA DECLARADA nao e anomalia. Ha duas maneiras opostas
    de uma chave extrair zero: entradas em dialeto que o extrator nao le (as
    ancoras se perdem — defeito real) e `chave: []` (o zero E a verdade, escrita
    de proposito, muitas vezes com a razao no comentario ao lado). O detector
    tratava as duas como a mesma coisa porque comparava o valor inline CRU
    contra `"[]"`: com o comentario junto, `[]  # sem upstream` nunca casava.

    O custo era alto e assimetrico. O warning e BLOQUEANTE (entra na lista
    `malformed` do gate), entao um projeto disciplinado — que declara vazios em
    vez de omitir chaves — recebia MAIS alarme falso que um desleixado, e as
    saidas eram apagar a declaracao (perdendo a distincao entre "verifiquei, e
    zero" e esquecimento) ou conviver com um gate que grita sempre. O detector
    punia exatamente a pratica que a doutrina recomenda.
    """
    out = []
    if not fm_text:
        return out

    def has_body(key):
        """True se a chave carrega CONTEUDO — inline (fluxo) ou em bloco.

        O caso inline e o que importa: `sources: [{path: x}]` e YAML de fluxo
        valido, e `_block_lines` devolve [] para ele por design (nao ha bloco).
        Era exatamente por ai que a chave sumia sem sinal.
        """
        m = re.search(rf"(?m)^{re.escape(key)}\s*:\s*(.*)$", fm_text)
        if m:
            inline = _strip_inline_comment(m.group(1))
            if (inline and not inline.startswith("#")
                    and inline not in ("null", "~")
                    and not _EMPTY_FLOW_RE.match(inline)):
                return True
        lines = _block_lines(fm_text, key)
        return any(ln.strip() and not ln.strip().startswith("#") for ln in lines)

    for key in _ZERO_EXTRACTION_TOP_KEYS:
        if has_body(key) and not (fm.get(key) or []):
            out.append(key)
    # Familias aninhadas: anchor_refs.<familia> e spec_anchors.<kind>.
    for parent, children, bucket in (
            ("anchor_refs", ANCHOR_REF_FAMILIES, fm.get("anchor_refs") or {}),
            ("spec_anchors", ("invariants", "slos", "bdd_scenarios",
                              "definition_of_done", "acceptance_criteria"),
             fm.get("spec_anchors") or {})):
        parent_lines = _block_lines(fm_text, parent)
        if not any(ln.strip() and not ln.strip().startswith("#")
                   for ln in parent_lines):
            continue
        joined = "\n".join(parent_lines)
        for child in children:
            m = re.search(rf"(?m)^\s+{re.escape(child)}\s*:\s*(.*)$", joined)
            if not m:
                continue
            inline = _strip_inline_comment(m.group(1))
            # corpo existe se ha valor inline nao-vazio/nao-comentario, ou se a
            # proxima linha nao-vazia esta mais indentada que a chave
            body = bool(inline and not inline.startswith("#")
                        and inline not in ("null", "~")
                        and not _EMPTY_FLOW_RE.match(inline))
            if not body:
                after = joined[m.end():].splitlines()
                for ln in after:
                    if not ln.strip():
                        continue
                    body = len(ln) - len(ln.lstrip()) > (
                        len(m.group(0)) - len(m.group(0).lstrip()))
                    break
            if body and not (bucket.get(child) or []):
                out.append(f"{parent}.{child}")
    return out


# Regex montadas por concatenacao para que o proprio detector nao case consigo
# mesmo quando este arquivo for varrido.
_TOOL_MARKUP_RE = re.compile(
    r"(?m)^\s*<" + r"/?(?:content|invoke|parameter|function_calls|"
    r"function_results)>\s*$")
_HOME_PATH_RE = re.compile(
    r"(?:/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/|[A-Z]:\\\\Users\\\\)")
_IMPERATIVE_RE = re.compile(
    r"(?mi)^\s*(?:[-*]\s*|\d+\.\s*)?(?:Leia|Ler|Read|Execute|Rode|Abra|Open|"
    r"Run|Analise|Escreva|Write|Consulte|Siga)\b")


def leaked_content_warnings(body):
    """Vazamentos de contexto do AGENTE para dentro do artefato (v1.74.0+).

    Duas classes, ambas invisiveis para todo o pipeline de qualidade porque
    nenhum revisor le o artefato procurando por elas:

    1. **Markup de invocacao de ferramenta** — quando vaza, vaza EM LOTE (uma
       execucao de agente contamina a pasta inteira que ela escreveu).
    2. **Fragmento de prompt com path de outra maquina** — instrucao dirigida a
       um leitor, embutida em artefato canonico. E a forma exata de
       prompt-injection: instrucao embutida em dado, num substrato que agentes
       posteriores leem como verdade.
    """
    out = []
    for i, line in enumerate(( body or "").splitlines(), start=1):
        if _TOOL_MARKUP_RE.match(line):
            out.append(f"leaked_toolcall_markup: linha {i}")
        elif _HOME_PATH_RE.search(line) and _IMPERATIVE_RE.match(line):
            out.append(f"leaked_prompt_fragment: linha {i}")
    return out


def parse_frontmatter(fm_text):
    """Extrai APENAS as chaves conhecidas do brain-map (vocabulario fechado).

    Devolve dict; chaves ausentes viram None/[]. O que nao parsear com confianca
    e reportado como frontmatter_parse_warning pelo caller, nunca dropado em
    silencio.
    """
    fm = {
        "id": _top_scalar(fm_text, "id"),
        # v1.142.0 — `revises` era chave de TOPO exigida pelo schema
        # (`kind: modeling_lens_revision`) e estava FORA deste vocabulario:
        # sobrevivia so pelo fallback `_top_scalar(fm_text, ...)` dentro de
        # `edges_from_supersedes`, que recebe o `_raw` como segundo argumento.
        # Funcionava por acidente da assinatura, nao por registro — e o regime
        # esta declarado no vocabulario do `_list_of_maps`: *campo novo entra na
        # MESMA release que o cria, ou ele nao existe para o motor*.
        "revises": _top_scalar(fm_text, "revises"),
        "description": _top_scalar(fm_text, "description"),
        "discriminator": _top_scalar(fm_text, "discriminator"),
        "summary": _top_scalar(fm_text, "summary"),
        "status": _top_scalar(fm_text, "status"),
        "spec_ref": _top_scalar(fm_text, "spec_ref"),
        "substrate_status": _top_scalar(fm_text, "substrate_status"),
        "split_axis": _top_scalar(fm_text, "split_axis"),
        "parent": _top_scalar(fm_text, "parent"),
        "cohesive_set_id": _top_scalar(fm_text, "cohesive_set_id"),
        "total_parts": _top_scalar(fm_text, "total_parts"),
        "canonical_adr_invalidated": _top_scalar(
            fm_text, "canonical_adr_invalidated"),
        "branch_mode": _top_scalar(fm_text, "branch_mode"),
        # v1.97.0 — o campo que o `stack-gate-schema` promete converter em
        # `depends_on` desde a v1.26.0, e que o motor nunca leu.
        "architecture_adr_ref": _top_scalar(fm_text, "architecture_adr_ref"),
        # v1.98.0 — o caminho de VOLTA do canal de achados.
        "closes_findings": _list_of_maps(fm_text, "closes_findings"),
        # v1.107.0 — a linhagem entre rodadas entra no vocabulario FECHADO.
        #
        # `edges_from_supersedes_run(rel, fm)` e chamada no laco do Brain desde
        # a v1.103.0 e era **no-op permanente**: as duas chaves nunca estiveram
        # aqui, entao `fm.get(...)` devolvia None em todo artefato do Brain, e
        # so o laco de `core/` produzia aresta. Uma chamada que nao pode fazer
        # nada e pior que uma chamada ausente — ela declara uma capacidade que
        # o codigo nao tem, e quem le o fluxo conta com ela.
        #
        # Registrar aqui e o que o proprio contrato do vocabulario exige: campo
        # novo precisa entrar na MESMA release que o cria, ou ele nao existe
        # para o motor.
        "supersedes_run": _top_scalar(fm_text, "supersedes_run"),
        "supersedes_scope": _top_scalar(fm_text, "supersedes_scope"),
        "previous_run": _top_scalar(fm_text, "previous_run"),
        # v1.91.0 — eixo de crescimento sob o teto do P19. `growth: append_only`
        # marca o substrato que so acumula (o log de iteracoes e seus pares);
        # `iteration_log_path` diz se o apendice ja foi externalizado. Ambos
        # sao lidos por `substrate_ceiling_report`, que decide a FAIXA do
        # aviso (70% vs 80%) e QUAL cura oferecer.
        "growth": _top_scalar(fm_text, "growth"),
        # v1.104.0 — `type`/`kind` entram no vocabulario FECHADO porque o teto
        # de substrato passa a isentar `task` e `qa-report`: sem eles, o
        # `substrate_ceiling_report` nao tem como saber o que esta medindo.
        # (O vocabulario e fechado por design — chave nao registrada aqui NAO
        # existe para o motor, e todo campo novo de que um detector depende
        # precisa entrar na MESMA release que o cria.)
        "type": _top_scalar(fm_text, "type"),
        "kind": _top_scalar(fm_text, "kind"),
        "iteration_log_path": _top_scalar(fm_text, "iteration_log_path"),
        "sources": _list_of_maps(fm_text, "sources"),
        "consumers": _list_of_maps(fm_text, "consumers"),
        "manual_edges": _list_of_maps(fm_text, "manual_edges"),
        "parts": _list_of_maps(fm_text, "parts"),
        "must_read_together_with": _list_of_scalars(
            fm_text, "must_read_together_with"),
        "anchor_refs": {},
        "spec_anchors": {},
        "consults_canonical": _nested_provenance(fm_text),
        "findings_returned": _list_of_maps(fm_text, "findings_returned"),
        "_raw": fm_text,
    }
    for family in ANCHOR_REF_FAMILIES:
        refs = _nested_list_of_maps(fm_text, "anchor_refs", family)
        if refs:
            fm["anchor_refs"][family] = refs
    # v1.93.0 — `definition_of_done` e `acceptance_criteria` entram no mesmo
    # mecanismo de ids-de-bloco dos cenarios/invariantes/SLOs. Sao as duas
    # familias que o `qa-report` ja contava (`dod_items_covered`,
    # `acceptance_criteria_covered`) sem que nada as tornasse ancoraveis.
    for kind in ("invariants", "slos", "bdd_scenarios",
                 "definition_of_done", "acceptance_criteria"):
        ids = _nested_list(fm_text, "spec_anchors", kind)
        if ids:
            fm["spec_anchors"][kind] = ids
    return fm


def _nested_list_of_maps(fm_text, parent, child):
    """Lista de mapas sob parent:\\n  child:\\n    - path: ... (anchor_refs.X_refs)."""
    block = _block_lines(fm_text, parent)
    # re-emit the child sub-block as if top-level, then reuse _list_of_maps
    sub, capturing = [], False
    child_re = re.compile(rf"^(\s+){re.escape(child)}\s*:\s*(.*)$")
    base_indent = None
    for line in block:
        if not capturing:
            m = child_re.match(line)
            if m:
                capturing = True
                base_indent = len(m.group(1))
            continue
        if line.strip() == "":
            sub.append(line)
            continue
        indent = len(line) - len(line.lstrip())
        if indent <= base_indent:
            break
        sub.append(line[base_indent:])
    if not sub:
        return []
    return _list_of_maps(child + ":\n" + "\n".join(sub), child)


def _nested_provenance(fm_text):
    """provenance.consults_canonical[] -> lista de mapas (namespace plugin_core)."""
    return _nested_list_of_maps(fm_text, "provenance", "consults_canonical")


def first_h1(body):
    """Primeiro heading '# H1' do corpo (apos frontmatter), ou None."""
    for line in body.splitlines():
        m = re.match(r"^#\s+(.+)$", line)
        if m:
            return m.group(1).strip()
    return None


def build_section_index(body, fm_text=None):
    """Set de slugs de TODOS os headings do corpo — para validacao O(1) de secao.

    Tambem detecta colisao de slug (§10.5) devolvendo (slugs_set, duplicates).
    Quando `fm_text` (frontmatter cru) e passado, indexa TAMBEM os ids logicos
    dos blocos de spec (bdd_scenarios/invariants/slos) no formato
    '{prefix}-{id}' — os edges `covers` de tasks apontam esses ids
    (ex. '#scenario-F4-BDD-9'), que sao ids-de-bloco em listas-de-maps YAML do
    frontmatter (nao headings markdown, e nao extraidos pelo parser stdlib).
    Prefixo inferido pelo padrao do id (mesmo mapping de edges_from_spec_anchors)."""
    seen, dups = set(), set()
    # v1.142.0 — o extrator lia COMENTARIO YAML como heading.
    #
    # Qualquer `^#+\s+` era heading markdown — o que e markdown correto, e os
    # artefatos do Brain sao cheios de blocos de comentario YAML no estilo que
    # os proprios templates do plugin produzem:
    #
    #     # ============================================================
    #     #   type: empirical
    #     #   description: >-
    #     # ============================================================
    #
    # Cada linha dessas virava "secao": `# ====` dava o slug VAZIO, `#   type:
    # empirical` dava `type-empirical`. Repetidas no mesmo arquivo, produziam
    # `duplicate_section_slug` em severidade `high`.
    #
    # Medido em campo: **43 avisos `high`, dos quais 40 eram `duplicate_section_
    # slug`, em 24 arquivos**. Particionando a origem: **72 linhas** vinham de
    # comentario YAML e 65 de heading de prosa — e em **9 dos 24 arquivos o
    # comentario era a UNICA origem**, todos eles lentes de modelagem.
    #
    # O que torna isto pior que ruido: a cura prescrita pelo hook de drift e
    # *"desambiguar o heading no DESTINO"*. Em um terco dos arquivos **essa acao
    # nao existe** — nao ha heading de prosa para desambiguar, e seguir a
    # instrucao ao pe da letra significaria **editar blocos de comentario, que
    # sao documentacao, para satisfazer um detector que os leu errado**. Um
    # aviso `high` cuja cura nao se aplica treina o operador a ignorar `high`, e
    # o descredito nao fica contido nele.
    #
    # A correcao ja existia QUINZE LINHAS ABAIXO, para o scan de ids-de-bloco
    # (`fm_limpo`), onde a mesma cegueira ja custara *"17 criterion_id
    # capturados onde havia 14 reais"*. Ela so nunca foi estendida ao corpo.
    dentro_fence = False
    for line in body.splitlines():
        # (1) code fence — um bloco ```yaml e cheio de `# comentario`
        if re.match(r"^\s*(```|~~~)", line):
            dentro_fence = not dentro_fence
            continue
        if dentro_fence:
            continue
        m = re.match(r"^#+\s+(.+?)\s*$", line)
        if not m:
            continue
        corpo = m.group(1).strip()
        # (2) regua horizontal em comentario (`# =====`, `# -----`)
        if re.match(r"^[=\-_*#]{4,}$", corpo):
            continue
        # (3) forma `chave: valor` — YAML comentado, nunca titulo de prosa.
        #     O heading de prosa que usa dois-pontos tem ESPACO antes do valor
        #     e comeca com maiuscula ou acento; a forma capturada aqui e a chave
        #     YAML minuscula-com-underscore, que nenhum titulo humano usa.
        if re.match(r"^[a-z][a-z0-9_]*\s*:", corpo):
            continue
        slug = slugify_section(corpo)
        # (4) slug vazio nao e secao — era o que `# ====` produzia
        if not slug:
            continue
        if slug in seen:
            dups.add(slug)
        seen.add(slug)
    if fm_text:
        # ids-de-bloco no frontmatter cru: `id: "F4-BDD-9"` / `INV-F4-7` /
        # `SLO-...`. Prefixo: *-BDD-* -> scenario ; INV-* -> invariant ;
        # SLO-* -> slo (espelha o mapping kind->prefix de covers).
        # v1.93.0 — `criterion_id:` entra ao lado de `id:`. O bloco de criterios
        # de aceitacao usa `criterion_id` desde sempre (contrato existente, que
        # NAO se quebra aqui), e `\bid:` nunca o casava: a fronteira de palavra
        # falha depois do `_`.
        #
        # v1.97.0 — DUAS correcoes, ambas verificadas por exaustao.
        #
        # (a) O PREFIXO era incondicional. `criterion_id: "AC-1"` virava
        #     `ac-ac-1`; e para DoD nenhuma forma de id produzia o slug
        #     prometido (`dod-f24-01` -> `dod-dod-f24-01`; `f24-01` -> ancora
        #     NAO EMITIDA; `F24-DOD-01` -> `dod-f24-dod-01`). O contorno
        #     aplicado em campo foi reescrever os ids SEM o prefixo que a
        #     convencao do plugin usa em todo o resto — e ele **parece um
        #     erro**, entao a proxima manutencao "corrige" e quebra tudo de novo.
        #
        # (b) A chave e o CAMPO DE ORIGEM, nao a auto-identificacao do id. O
        #     escritor de `covers` deriva o prefixo do campo (`spec_anchors.slos[]`
        #     -> `slo-`), e o indexador exigia que o id se auto-identificasse:
        #     um SLO de id `LD-6` gerava `#slo-ld-6` no escritor e NADA no
        #     indexador. Medido: **9 das 24 ancoras quebradas** de um projeto
        #     eram exatamente isto — os SLOs existiam, estavam declarados, as
        #     lentes os consumiam; o que nao existia era a aresta. E o plugin
        #     ja tinha resolvido isso do jeito certo QUINZE LINHAS ACIMA, para
        #     `criterion_id`, sem estender a forma correta a nenhuma outra
        #     familia. Pior: ele **punia a convencao mais limpa** — dentro de um
        #     bloco `slos[]`, escrever `id: "SLO-LD-6"` e redundante.
        #
        # (c) O `findall` rodava sobre o frontmatter CRU. Um exemplo escrito num
        #     COMENTARIO virava ancora indexada — medido: 17 `criterion_id`
        #     capturados onde havia 14 reais, e os dois extras vieram do
        #     comentario escrito para EXPLICAR o defeito do prefixo. "A
        #     documentacao do defeito materializa o defeito."
        fm_limpo = re.sub(r"(?m)^\s*#.*$", "", fm_text or "")

        def _add(prefixo, aid):
            seen.add(slugify_section(anchor_id_for(prefixo, aid)))

        # (b) chave pelo CAMPO: cada bloco conhecido do frontmatter define o
        # prefixo dos ids que vivem dentro dele. "Um `id:` dentro de `slos[]` e
        # um SLO, tenha o prefixo que tiver."
        for bloco, prefixo in (("bdd_scenarios", "scenario"),
                               ("invariants", "invariant"),
                               ("slos", "slo"),
                               ("acceptance_criteria", "ac"),
                               ("definition_of_done", "dod")):
            for linha in _block_lines(fm_limpo, bloco):
                m_id = re.search(
                    r'\b(?:id|criterion_id):\s*["\']?'
                    r'([A-Za-z0-9][A-Za-z0-9._-]*)', linha)
                if m_id:
                    _add(prefixo, m_id.group(1))
        # heuristica por PADRAO do id, preservada para os ids soltos no
        # frontmatter (fora de bloco conhecido) — o comportamento historico.
        for chave, aid in re.findall(
                r'\b(id|criterion_id):\s*["\']?([A-Za-z0-9][A-Za-z0-9._-]*)',
                fm_limpo):
            if chave == "criterion_id":
                _add("ac", aid)
                continue
            up = aid.upper()
            if "-BDD-" in up or up.startswith("BDD-"):
                _add("scenario", aid)
            elif up.startswith("INV-") or "-INV-" in up:
                _add("invariant", aid)
            elif up.startswith("SLO-") or "-SLO-" in up:
                _add("slo", aid)
            # v1.93.0 — DOD-* e AC-* fecham as duas ancoras que o plugin
            # PROMETIA e nao resolvia. O `qa-report-schema` cita `#dod-{id}`
            # desde a v1.57.0 e `#ac-{id}` desde a v1.93.0, e nenhum dos dois
            # era indexavel: a ancora resolvia para `section_not_found`, ou
            # (pior) nem chegava a ser escrita, porque o autor descobria que
            # nao funcionava e desistia. Ancora prometida e nao resolvivel e a
            # forma mais silenciosa de rastreabilidade quebrada — o grafo
            # simplesmente NAO TEM a aresta, e nada acusa a ausencia.
            elif up.startswith("DOD-") or "-DOD-" in up:
                _add("dod", aid)
            elif up.startswith("AC-") or "-AC-" in up:
                _add("ac", aid)
    return seen, dups


def build_section_slices(body):
    """{slug: sha256 do conteudo da SECAO} — a fatia ancorada, nao o arquivo.

    v1.84.0. Uma fatia vai da linha do heading ate o heading seguinte de
    QUALQUER nivel (exclusive), incluindo a propria linha do heading (renomear
    o titulo E mudanca semantica da secao).

    Usa o MESMO regex de `build_section_index` de proposito — inclusive a
    cegueira a code-fence. Corrigir so num dos lados dessincronizaria a fatia
    do `section_not_found`: um heading falso dentro de bloco de codigo entra no
    indice de slugs, e se nao entrasse aqui a ancora resolveria contra uma
    fatia que nao existe.

    Colisao de slug: sha da CONCATENACAO das ocorrencias em ordem de documento
    (o mesmo criterio do `duplicate_section_slug` — a ancora e ambigua, entao a
    fatia e o conjunto). Pseudo-slugs de frontmatter (`scenario-*`,
    `invariant-*`, `slo-*`) NAO tem fatia: nao sao headings do corpo. O caller
    degrada esses casos para a regra de arquivo."""
    chunks = {}
    cur_slug, cur_lines = None, []
    for line in body.splitlines():
        m = re.match(r"^#+\s+(.+?)\s*$", line)
        if m:
            if cur_slug is not None:
                chunks.setdefault(cur_slug, []).append("\n".join(cur_lines))
            cur_slug = slugify_section(m.group(1))
            cur_lines = [line]
        elif cur_slug is not None:
            cur_lines.append(line)
    if cur_slug is not None:
        chunks.setdefault(cur_slug, []).append("\n".join(cur_lines))
    # v1.95.0 — a fatia e normalizada pelo CORPO, nao pela fronteira.
    #
    # A fatia vai do heading ate o proximo. Remover uma secao POSTERIOR move a
    # fronteira FINAL da anterior — e o texto extraido muda sem que um
    # caractere DELA mude. `empirical_anchor_reverse` marcava `semantic_drift`,
    # o piso de conteudo (v1.89.0) deixava de valer, e a severidade escalava.
    #
    # O laco e o que torna o defeito grave: a fragmentacao e EXATAMENTE o que
    # `substrate_ceiling_approaching` (v1.91.0) recomenda ("prefira parte irma
    # — preserva todos os caminhos existentes"). Seguir a remediacao correta
    # produzia o falso alarme que o piso existe para impedir. Medido: 692
    # linhas no indice, 682 rebaixadas a `info`, **10 permanecendo `high` — 8
    # saindo de uma parte fragmentada e 5 em arquivos com zero linhas alteradas
    # em `git diff`**; e um par decisivo, duas arestas para o mesmo tema com a
    # mesma distancia de versao e desfechos opostos, separadas so pela
    # fragmentacao da origem.
    #
    # Descascar o branco de fronteira (o rstrip por bloco) e o suficiente: o
    # que a remocao de uma secao vizinha altera e a cauda, nunca o corpo. Duas
    # secoes que diferem SO por espaco em branco final ja eram semanticamente
    # identicas — normalizar aqui nao perde sinal, e devolve o piso ao caso em
    # que ele foi desenhado para valer.
    return {slug: hashlib.sha256(
                "\n".join(p.rstrip() for p in parts).encode("utf-8")
            ).hexdigest()
            for slug, parts in chunks.items()}


def make_slice_provider(body_by_path):
    """Provedor LAZY com memoizacao de `build_section_slices` por path.

    Precedente: a closure `headings(path)` do curador de ancoras. Fatiar todo
    arquivo varrido a cada rebuild seria trabalho jogado fora — so os paths que
    sao ALVO de um edge com `target_section` precisam de fatia."""
    cache = {}

    def slices(path):
        if path not in cache:
            cache[path] = build_section_slices(body_by_path.get(path, ""))
        return cache[path]
    return slices


# ===========================================================================
# Node resolution (passo 4.5 + 4.6)
# ===========================================================================
def phase_of_path(rel_path):
    """Fase canonica pelo prefixo do path. branches/{slug}/ herda a fase seguinte."""
    parts = rel_path.split("/")
    if not parts:
        return None
    head = parts[0]
    if head == "branches" and len(parts) > 2:
        head = parts[2] if parts[1].startswith(("0", "1", "2", "3", "4",
                                                "5", "6", "7", "8", "9")) else parts[1]
    elif "branches" in parts:
        idx = parts.index("branches")
        head = parts[0] if idx > 0 else head
    return head if head in PHASE_PREFIXES else None


def resolve_node_id(rel_path, fm):
    """node_id = '{namespace}:{frontmatter.id}' (§1.0); None se sem id.

    v1.71.0 (Graph Integrity 360) — artefato que vive numa pista de BRANCH
    ganha o sufixo '@{branch_slug}': '{namespace}:{id}@{slug}'. Os templates
    nao tem discriminador de branch, entao a lente de branch e o gemeo de trunk
    declaram o MESMO `frontmatter.id`; sem o sufixo os dois colapsavam na mesma
    chave e o trunk sobrescrevia a branch no dicionario de nodes (a branch
    ficava sem entrada no `node_index` e seus edges com node id `None`).

    Duas propriedades preservadas de proposito:
      - projeto trunk-only continua byte-identico ('{ns}:{id}' inalterado);
      - o sufixo e SUFIXO (nao infixo), entao os prefixos LIKE de
        `derive_counters` ('sdd:slice-spec-%') continuam casando o node de
        branch — um esquema infixo derrubaria silenciosamente as deliveries de
        branch dos contadores, trocando um bug por outro."""
    fid = fm.get("id")
    if not fid:
        return None
    phase = phase_of_path(rel_path)
    if not phase:
        return None
    ns = PHASE_TO_NAMESPACE.get(phase, phase)
    track, slug, _legacy = track_of_path(rel_path)
    if track == "branch" and slug:
        return f"{ns}:{fid}@{slug}"
    return f"{ns}:{fid}"


def canonical_description(node_id, fm, body):
    """Cascata canonica (passo 4.6): description -> discriminator -> summary ->
    primeiro H1 -> fallback por path. ≤120 chars. Opcional (pode devolver None)."""
    for key in ("description", "discriminator", "summary"):
        v = fm.get(key)
        # Defense-in-depth: so aceita STRING nao-vazia. Se o parser devolver um
        # dict/list (ex.: `summary:` bloco), NAO stringifica ({'totals': ...})
        # como description — cai para o proximo candidato / o H1.
        if isinstance(v, str) and v.strip():
            return _truncate(v)
    h1 = first_h1(body)
    if h1:
        return _truncate(h1)
    return None   # opcional v1.34.0 — path e auto-explicativo


def _truncate(s):
    s = " ".join(str(s).split())
    return s if len(s) <= CANON_DESC_MAX else s[:CANON_DESC_MAX - 3] + "..."


def detect_renames(nodes, prev_node_index, run_id, now):
    """Atualiza previous_paths[] (FIFO max 5) e loga renames.

    nodes: {node_id: {current_path, previous_paths:[...], ...}}.
    prev_node_index: {node_id: {current_path, previous_paths:[...]}}.
    Devolve lista de {node_id, from, to} para o report.

    v1.71.0 (Graph Integrity 360) — RE-CHAVEAMENTO DE MIGRACAO nao e rename. No
    primeiro rebuild apos o sufixo `@{branch_slug}` (B-2), a entrada `{ns}:{id}`
    do snapshot anterior pode descrever o gemeo de BRANCH (que vencia a colisao
    de chave por ordem de glob). Dois efeitos one-time sao neutralizados:
      1. o node de branch (`{ns}:{id}@{slug}`) herda o historico da chave antiga
         quando o `current_path` e o MESMO — sem entrada de rename;
      2. o gemeo de trunk que reassume a chave nao-sufixada nao reporta um
         rename fantasma para o path da branch que outro node agora ocupa.
    A partir do segundo rebuild o snapshot ja esta sufixado e nada disso aplica.
    """
    renames = []
    # paths ocupados por nodes SUFIXADOS, indexados pela chave nao-sufixada
    rekeyed_paths = {}
    for nid, node in nodes.items():
        base, sep, slug = nid.rpartition("@")
        if sep and base and slug:
            rekeyed_paths.setdefault(base, set()).add(node["current_path"])

    def _inherit(prev):
        return [{"path": (e.get("path") if isinstance(e, dict) else e),
                 "ord": i, "renamed_at_run_id": None, "renamed_at": None}
                for i, e in enumerate(prev.get("previous_paths", []))]

    for node_id, node in nodes.items():
        prev = prev_node_index.get(node_id)
        if prev is None:
            # (1) `{ns}:{id}` -> `{ns}:{id}@{slug}` no MESMO path: re-chaveamento
            base, sep, slug = node_id.rpartition("@")
            if sep and base and slug:
                cand = prev_node_index.get(base)
                if cand and cand.get("current_path") == node["current_path"]:
                    prev = cand
        if not prev:
            continue
        old_path = prev.get("current_path")
        # (2) o path antigo pertence agora a um gemeo de branch re-chaveado: a
        # entrada anterior descrevia AQUELE artefato, entao nem vira rename nem
        # e herdada como historico deste (o gemeo sufixado ja a herdou em (1)).
        if old_path in rekeyed_paths.get(node_id, ()):
            node["previous_paths"] = []
            continue
        if old_path and old_path != node["current_path"]:
            pp = [{"path": old_path, "ord": 0,
                   "renamed_at_run_id": run_id, "renamed_at": now}]
            for i, entry in enumerate(prev.get("previous_paths", [])):
                if i + 1 >= MAX_PREVIOUS_PATHS:
                    break
                pp.append({"path": entry.get("path", entry) if isinstance(
                    entry, dict) else entry, "ord": i + 1,
                    "renamed_at_run_id": None, "renamed_at": None})
            node["previous_paths"] = pp
            renames.append({"node_id": node_id, "from": old_path,
                            "to": node["current_path"]})
        else:
            node["previous_paths"] = _inherit(prev)
    return renames


# ===========================================================================
# Edge extraction (passo 4.1 - 4.5) — um extrator por discovery-kind
# ===========================================================================
def _mk_edge(frm, to, etype, source_section, target_section,
             discovery_kind, discovered_in, raw=None):
    """Constroi um edge candidato (dict) com os campos crus (pre-id/status)."""
    return {
        "from": frm, "to": to, "type": etype,
        "source_section": source_section, "target_section": target_section,
        "bidirectional_pair": None,
        "discovery_kind": discovery_kind, "discovered_in": discovered_in,
        "raw_snippet": raw, "notes": None,
    }


# Valores de `kind`/`origin` que denotam fonte SEM arquivo: a fala do operador,
# a conversa, uma decisao trazida de fora. Nenhum deles enderecavel, todos
# legitimos. (v1.120.0)
_NON_FILE_SOURCE_KINDS = frozenset({
    "operator-directive", "operator_directive", "conversation",
    "verbal", "inline", "external",
})

# Sentinelas que os projetos inventaram no vacuo para preencher o `path`
# obrigatorio de uma fonte sem arquivo. Nenhum deles foi sentinela do plugin —
# reconhece-los aqui e registrar a convencao que ja existe em campo, nao criar
# uma nova.
_NON_FILE_PATH_SENTINELS = frozenset({
    "<inline>", "<conversa>", "<conversation>", "<n/a>", "n/a", "-", "—",
})


def _is_non_file_source(item):
    """True quando a entrada declara uma fonte que nao e um artefato (v1.120.0).

    Duas vias, porque as duas existem em campo: o `kind` declarado pelo schema
    (a via correta) e o sentinela no `path` (a via que os projetos inventaram
    quando o campo era obrigatorio e nao havia como dizer "sem arquivo").

    Sem isto, `edges_from_sources_consumers` fazia apenas `if not target:
    continue` — e `"<inline>"` e truthy. O motor fabricava a aresta, o
    resolvedor reportava `artifact_not_found`, e a declaracao HONESTA de
    ausencia de artefato aparecia no relatorio como defeito, ao lado das
    quebras reais, diluindo-as.
    """
    kind = str(item.get("kind") or item.get("origin") or "").strip().lower()
    if kind in _NON_FILE_SOURCE_KINDS:
        return True
    path = str(item.get("path") or "").strip().lower()
    return path in _NON_FILE_PATH_SENTINELS


# v1.151.0 — o unico `kind` de fonte que muda o EdgeType.
#
# Fica em constante, e nao inline no `if`, por dois motivos: o guarda `(bp)`
# precisa de um lugar para apontar quando explicar POR QUE `implements` tem
# emissor, e uma segunda forma do mesmo valor (`kind: source_code`) so pode ser
# aceita aqui — dentro do `if`, ela viraria uma condicao que ninguem le.
_CODE_SOURCE_KINDS = frozenset({"code", "source_code"})


def edges_from_sources_consumers(rel_path, fm):
    """§4.1 sources[] -> source | implements (+ reverso consumer).

    v1.151.0 — o DESPACHO POR `kind`, que faltava desde a v1.115.0.

    `implements` foi declarado no `EDGE_TYPES` na v1.115.0 com o comentario
    *"a ligacao spec -> CODIGO, a unica relacao de primeira ordem do SDD que o
    grafo nao via"*, e documentado no `slice-spec-schema` §sources com o
    exemplo literal `kind: code`. O emissor nunca foi escrito: esta funcao
    emitia `"source"` **incondicionalmente** e nao lia `kind`.

    O efeito e o proprio defeito que a v1.115.0 dizia estar curando — a
    relacao continuou nao sendo vista, agora com schema, catalogo e CHECK do
    SQLite todos a postos. Medido na v1.151.0: **29 EdgeTypes declarados, 26
    com emissor, 1 orfao**, e nenhum dos dois guardas existentes o pegava — o
    `check_promised_definitions` varre FINDINGS, e o `(bj)` compara catalogo
    contra catalogo (set x CHECK), nunca catalogo contra EMISSORES. Dai o
    guarda `(bp)`, que fecha o eixo.

    **O alvo e codigo, e isso e deliberado.** Ele nao e `.md`, logo nao entra
    no indice de arquivos e cai em `exists_unindexed` (v1.84.0): o resolvedor
    confirma que o arquivo EXISTE em disco e o marca como valido-sem-mtime —
    portanto a aresta **nunca fica stale** e **nunca vira broken por nao ser
    Markdown**. A fronteira do `ACTIVE_TRACK_RESOLUTION.md` §188 permanece
    intacta: `implements` e ARESTA para um alvo fora do indice, nunca um node
    de codigo no grafo. Se o caminho nao existir, ele quebra como qualquer
    outra ancora — que e o comportamento desejado, porque uma fatia que aponta
    um modulo inexistente esta afirmando algo falso.
    """
    out = []
    for item in fm.get("sources") or []:
        target = item.get("path")
        if not target or _is_non_file_source(item):
            continue
        kind = str(item.get("kind") or "").strip().lower()
        etype = "implements" if kind in _CODE_SOURCE_KINDS else "source"
        p, sec_from = None, None
        _, sec_to = split_target(target)
        out.append(_mk_edge(rel_path, target, etype, None, sec_to,
                             "frontmatter", rel_path))
    return out


def edges_from_transversal_bindings(rel_path, fm_text):
    """v1.115.0 — `transversal_bindings.{sub}.anchor_to[]` -> `empirical_anchor`.

    O alvo e sempre `core/{tema}/...` (verdade empirica canonizada), entao o
    EdgeType e o mesmo do apontamento canonico do briefing: a fatia CONSOME o
    substrato empirico, e o reverso natural (`empirical_anchor_reverse`) ja
    existe e passa a valer aqui tambem.

    A lista `empirical:` e tratada separadamente porque e uma LISTA de mapas
    (`- topic: ...`), enquanto os demais sao mapas nomeados. **Ate a v1.141.0
    essa frase era falsa**: nao havia tratamento separado nenhum, e as ancoras
    de `empirical[]` nunca viravam aresta. A v1.142.0 escreveu o tratamento que
    a docstring ja prometia.

    E o EdgeType e **por sub-bloco** desde a v1.142.0: `lens_decisions` emite
    `decision_ref` (o alvo e uma LENTE), os demais emitem `empirical_anchor`
    (o alvo e `core/`).
    """
    out = []
    bloco = _block_lines(fm_text, "transversal_bindings")
    if not any(l.strip() and not l.strip().startswith("#") for l in bloco):
        return out
    # `_block_lines` procura a chave na COLUNA ZERO; dentro do bloco extraido
    # os sub-blocos vem indentados. Desindentar pela menor indentacao nao-vazia
    # torna o sub-bloco top-level e permite reusar o parser existente em vez de
    # escrever um segundo — dois parsers para a mesma gramatica divergem.
    _uteis = [l for l in bloco if l.strip()]
    _base = min((len(l) - len(l.lstrip()) for l in _uteis), default=0)
    texto = "\n".join(l[_base:] if len(l) >= _base else l for l in bloco)
    for sub in TRANSVERSAL_BINDING_KEYS:
        # v1.142.0 — o EdgeType e POR SUB-BLOCO, nao fixo.
        #
        # Ate a v1.141.0 todo `anchor_to[]` virava `empirical_anchor`, cujo
        # destino canonico e `core/`. Com a chegada de `lens_decisions`
        # (v1.140.0) o alvo passou a ser uma LENTE — e a aresta ficava **certa
        # de forma e falsa de afirmacao**: `empirical_anchor` para
        # `modeling/wave-N/lens-NN.md` declara que a fatia consome verdade
        # empirica de `core/`, o que nao e o caso.
        _tipo = "decision_ref" if sub == "lens_decisions" else "empirical_anchor"
        sub_linhas = _block_lines(texto, sub)
        if not sub_linhas:
            continue
        _su = [l for l in sub_linhas if l.strip()]
        _sb = min((len(l) - len(l.lstrip()) for l in _su), default=0)
        sub_texto = "\n".join(l[_sb:] if len(l) >= _sb else l
                              for l in sub_linhas)
        for alvo in _list_of_scalars(sub_texto, "anchor_to"):
            if not alvo:
                continue
            _, sec_to = split_target(alvo)
            out.append(_mk_edge(rel_path, alvo, _tipo, None,
                                sec_to, "transversal_bindings", rel_path))

    # v1.142.0 — `empirical[]` e LISTA de mapas, e nunca produziu aresta.
    #
    # A docstring acima afirmava que ela *"e tratada separadamente"* — e **nao
    # havia tratamento separado**. As ancoras declaradas ali nunca viraram
    # aresta, apesar de o `sdd-slice` §4.3.1 prometer que virariam. E o mesmo
    # R1 que o comentario de `TRANSVERSAL_BINDING_KEYS` documenta (medido 5->0
    # e 12->0), sobrevivendo na forma de lista depois de curado nos mapas.
    #
    # v1.154.0 — **a cura da v1.142.0 era INERTE, e por 96 releases.** O laco
    # anterior lia `item.get("anchor_to")` — e `anchor_to` nao estava no
    # vocabulario fechado do `_list_of_maps`: o parser descartava a sub-chave,
    # fragmentava a lista aninhada em itens-fantasma, e o laco iterava sobre
    # string vazia. Compilava, prometia, emitia ZERO — com a docstring
    # afirmando o contrario, que e o pior estado possivel (a aparencia de
    # resolvido). Medido nas duas formas canonicas de YAML: 0 arestas. O
    # leitor dedicado abaixo le a lista ANINHADA de verdade; a isencao de
    # `anchor_to` no vocabulario esta declarada em `_LIST_SUBKEY_EXEMPT`, e o
    # grupo (br) impede a proxima sub-chave de repetir o padrao.
    for alvo in _anchor_to_in_items(texto, "empirical"):
        _, sec_to = split_target(alvo)
        out.append(_mk_edge(rel_path, alvo, "empirical_anchor", None,
                            sec_to, "transversal_bindings", rel_path))
    return out


def edges_from_frontend_profile(rel_path, fm_text):
    """v1.144.0 — `frontend_profile.anchor_to[]` -> `empirical_anchor`.

    **O R1 sobrevivendo num campo vizinho.** O comentario de
    `TRANSVERSAL_BINDING_KEYS` acima documenta o achado que reincidiu por tres
    rodadas: um campo que o schema declara, o revisor cobra e o motor nunca le,
    medido 5->0 e 12->0 arestas. Ele foi curado em `transversal_bindings`
    (v1.115.0/v1.142.0) e ficou **intacto** em `frontend_profile`: ate a
    v1.143.0, `frontend_profile` tinha ZERO ocorrencias em `hooks/`, e as
    ancoras de design declaradas ali nunca viraram aresta.

    O efeito nao e cosmetico. Sem estas arestas, a pergunta *"que fatias
    reivindicaram esta pagina?"* nao tem rota no grafo — e e exatamente a
    pergunta de que o `surface_coverage` (v1.144.0) precisa para ter
    denominador. Um contador sem essa aresta reportaria **zero paginas
    reivindicadas em qualquer projeto, para sempre**, e um zero de instrumento
    e indistinguivel de um zero de saude (`PRODUCER_BEFORE_CONSUMER_INVARIANT`).

    **EXCLUSAO DECLARADA — alvos que nao sao path.** O bloco aceita, por
    convencao historica, slugs nus de lente (`lens-06-ui-macro`) ao lado de
    paths (`core/art-direction/pages/{page}.md`). So os **paths** viram aresta
    aqui; o slug nu nao e enderecavel e emitiria `broken` por construcao. A
    lente ja tem canal proprio e tipado — `anchor_refs.{family}[]`, com `path`
    obrigatorio (`ANCHOR_REF_FAMILIES`) —, e a regra 22 do `slice-spec-schema`
    e o §5.11.2 do `spec-reviewer` cobram a ancora POR LA. Esta exclusao esta
    escrita, e nao inferida do silencio, porque um descarte silencioso e a
    forma como este mesmo defeito nasceu.
    """
    out = []
    bloco = _block_lines(fm_text, "frontend_profile")
    if not any(l.strip() and not l.strip().startswith("#") for l in bloco):
        return out
    _uteis = [l for l in bloco if l.strip()]
    _base = min((len(l) - len(l.lstrip()) for l in _uteis), default=0)
    texto = "\n".join(l[_base:] if len(l) >= _base else l for l in bloco)
    for alvo in _list_of_scalars(texto, "anchor_to"):
        alvo = (alvo or "").strip()
        # so path: precisa de separador de diretorio. Ver EXCLUSAO DECLARADA.
        if not alvo or "/" not in alvo:
            continue
        _, sec_to = split_target(alvo)
        out.append(_mk_edge(rel_path, alvo, "empirical_anchor", None,
                            sec_to, "frontend_profile", rel_path))
    return out


# v1.154.0 — os blocos de TOPO com `anchor_to[]` direto. O roster e a outra
# metade do guarda (bs): toda ocorrencia de `anchor_to` nos schemas resolve o
# bloco-pai, e o bloco-pai precisa estar AQUI (com emissor) ou na isencao — e
# o guarda que teria pego o `frontend_profile` em v1.144.0 e os cinco abaixo,
# que nasceram entre v1.21.0 e v1.93.0 e NUNCA emitiram aresta.
_OUTLINE_ANCHOR_TO_BLOCKS = (
    "evaluation_outline", "mock_outline", "devops_outline",
    "content_profile", "deployment_gate_policy",
)

# Os blocos cujo `anchor_to` tem leitor no motor (consumido pelo guarda (bs)).
_ANCHOR_TO_BLOCKS = frozenset(
    ("transversal_bindings", "frontend_profile") + _OUTLINE_ANCHOR_TO_BLOCKS)


def edges_from_outline_anchor_to(rel_path, fm_text):
    """v1.154.0 — `{outline}.anchor_to[]` -> `empirical_anchor` (so `core/`).

    **O R1 da v1.144.0, nos cinco blocos vizinhos.** `edges_from_frontend_profile`
    curou UM bloco e documentou a classe; estes cinco ficaram intactos:
    `evaluation_outline` (v1.21.0), `mock_outline` (v1.21.0), `devops_outline`
    (v1.44.0), `content_profile` (v1.54.0) e `deployment_gate_policy`
    (v1.93.0). Todos cobrados por regra de schema com finding `high`; todos com
    zero ocorrencias nos call sites do motor. O `spec-reviewer` §5.12 manda
    *"nunca varrer `core/` a mao — use o grafo"*, e para estas superficies o
    grafo nao tinha a informacao: a instrucao era inexecutavel.

    **EXCLUSAO DECLARADA — so paths de `core/` viram aresta.** Os blocos
    misturam, por convencao historica, slugs nus de lente (`lens-21-harness`)
    e paths de substrato (`core/harness/...`). O slug nu nao e enderecavel e a
    lente ja tem canal proprio e tipado (`anchor_refs.{family}[]`, cobrado
    pela regra 22 e pelo §5.11.2); um path de modelagem tambem ancora POR LA.
    `empirical_anchor` afirma "consome verdade empirica canonizada", e isso so
    e verdadeiro para `core/` — a licao do `lens_decisions` (v1.142.0): uma
    aresta certa de forma e falsa de afirmacao e pior que nenhuma.
    """
    out = []
    for bloco_nome in _OUTLINE_ANCHOR_TO_BLOCKS:
        bloco = _block_lines(fm_text, bloco_nome)
        if not any(l.strip() and not l.strip().startswith("#") for l in bloco):
            continue
        _uteis = [l for l in bloco if l.strip()]
        _base = min((len(l) - len(l.lstrip()) for l in _uteis), default=0)
        texto = "\n".join(l[_base:] if len(l) >= _base else l for l in bloco)
        for alvo in _list_of_scalars(texto, "anchor_to"):
            alvo = (alvo or "").strip()
            if not alvo.startswith("core/"):
                continue
            _, sec_to = split_target(alvo)
            out.append(_mk_edge(rel_path, alvo, "empirical_anchor", None,
                                sec_to, bloco_nome, rel_path))
    return out


def edges_from_stochastic_boundary(rel_path, fm_text):
    """v1.155.0 — as arestas da FRONTEIRA ESTOCASTICA, do frontmatter.

    O `stochastic-spec-schema` prometia desde a criacao que `risk_refs[]`,
    `harness_refs[]` e `golden_dataset.location` seriam "convertidos pelo
    brain-map" — e os tres viviam em blocos do CORPO, que nenhum emissor leu,
    nunca (medido: 0 ocorrencias em hooks/). A v1.155.0 sobe os refs para o
    bloco `stochastic_boundary` do frontmatter (slice-spec-schema §8-bis), que
    e onde todo emissor le, e este emissor cumpre a promessa:

      - `risk_refs[]`    -> `depends_on` (lente 16 e afins);
      - `harness_refs[]` -> `empirical_anchor` quando o alvo e `core/...`
        (contrato empirico canonizado — o despacho do `lens_decisions`:
        `depends_on` para `core/` afirmaria a relacao errada), `depends_on`
        nos demais (lente 21);
      - `golden_dataset_ref` -> `source` com alvo no App (`exists_unindexed`,
        nunca stale — golden e dado executavel, nao node do grafo).
    """
    out = []
    bloco = _block_lines(fm_text, "stochastic_boundary")
    if not any(l.strip() and not l.strip().startswith("#") for l in bloco):
        return out
    for alvo in _nested_list(fm_text, "stochastic_boundary", "risk_refs"):
        _, sec_to = split_target(alvo)
        out.append(_mk_edge(rel_path, alvo, "depends_on", None, sec_to,
                            "stochastic_boundary", rel_path))
    for alvo in _nested_list(fm_text, "stochastic_boundary", "harness_refs"):
        _tipo = ("empirical_anchor" if alvo.startswith("core/")
                 else "depends_on")
        _, sec_to = split_target(alvo)
        out.append(_mk_edge(rel_path, alvo, _tipo, None, sec_to,
                            "stochastic_boundary", rel_path))
    for line in bloco:
        m = re.match(r"^\s+golden_dataset_ref\s*:\s*(.+?)\s*$", line)
        if m:
            alvo = _scalar(m.group(1))
            if alvo and alvo.lower() not in ("null", "~"):
                _, sec_to = split_target(alvo)
                out.append(_mk_edge(rel_path, alvo, "source", None, sec_to,
                                    "stochastic_boundary", rel_path))
            break
    return out


def edges_from_anchor_refs(rel_path, fm):
    """§4.2 anchor_refs.{family}[] -> EdgeType correspondente."""
    out = []
    for family, edge_type in ANCHOR_REF_FAMILIES.items():
        for item in fm.get("anchor_refs", {}).get(family, []):
            target = item.get("path")
            if not target:
                continue
            _, sec_to = split_target(target)
            out.append(_mk_edge(rel_path, target, edge_type, None, sec_to,
                                 "anchor_refs", rel_path))
    return out


# Os cinco blocos que o motor SINTETIZA em aresta a partir de
# `task.spec_anchors.*`. Constante compartilhada porque tres consumidores
# dependem dela e ate a v1.119.0 dois deles carregavam a sua propria copia —
# e duas copias da mesma regra sao duas regras que hoje coincidem.
SPEC_ANCHOR_PREFIXES = {
    "invariants": "invariant", "slos": "slo", "bdd_scenarios": "scenario",
    "acceptance_criteria": "ac", "definition_of_done": "dod",
}
_SYNTHESIZED_ANCHOR_PREFIXES = frozenset(SPEC_ANCHOR_PREFIXES.values())


def _target_declares_block(slug, slugs_do_alvo):
    """O alvo declara ALGUM bloco do tipo que este slug endereca? (v1.120.0)

    Separa duas quebras que ate a v1.119.0 colapsavam em `section_not_found`:

      - **o id esta errado** — o alvo declara `#ac-3` e `#ac-4`, e a aresta
        aponta `#ac-9`. Ha bloco; falta o item. Cura: conferir o id.
      - **o bloco nao existe** — o alvo nao declara `#ac-*` nenhum. Cura:
        DECLARAR o bloco no alvo, o que e uma acao completamente diferente.

    A distincao importa porque estas arestas nao foram escritas por autor
    nenhum: o motor as SINTETIZA de `spec_anchors` (`edges_from_spec_anchors`)
    e depois reporta a propria sintese como quebrada. Medido em campo: de 108
    ancoras quebradas num projeto, **105 nunca foram escritas por ninguem** — o
    operador via `broken` sem causa visivel, porque o id existia, o conteudo
    existia, e o que faltava era o alvo DECLARAR o bloco que o indexador le.
    Prova por controle na mesma medicao: as unicas 4 specs com `criterion_id`
    no frontmatter eram as unicas 4 com zero ancoras quebradas.

    Devolve None quando o slug nao pertence a familia sintetizada — ali a
    pergunta nao se aplica e a causa continua sendo `section_not_found`.
    """
    prefixo = str(slug or "").split("-", 1)[0].lower()
    if prefixo not in _SYNTHESIZED_ANCHOR_PREFIXES:
        return None
    marca = prefixo + "-"
    return any(str(s).lower().startswith(marca) for s in (slugs_do_alvo or ()))


def anchor_id_for(prefixo, aid):
    """`{prefixo}-{id}` sem duplicar o prefixo ja presente (v1.97.0).

    **UMA regra, DOIS consumidores.** Ate a v1.96.0 o ESCRITOR de `covers`
    prefixava incondicionalmente (`f"#{prefix}-{anchor_id}"`) e o INDEXADOR
    exigia que o id se auto-identificasse — duas regras diferentes para o mesmo
    slug, e elas so coincidiam por acidente. Quando divergiam, a aresta nascia
    apontando para uma secao que o alvo nunca emitiria, e o operador via
    `broken` sem causa visivel (o id existe, o bloco existe, o prefixo "esta
    certo").

    Manter a derivacao aqui e o que impede as duas metades de voltarem a
    divergir: qualquer mudanca de convencao muda os dois lados de uma vez.
    """
    up = str(aid).upper()
    pre = prefixo.upper()
    base = aid[len(pre) + 1:] if up.startswith(pre + "-") else aid
    return f"{prefixo}-{base}"


def edges_from_spec_anchors(rel_path, fm):
    """§4.2.1 task.spec_anchors.{invariants,slos,bdd_scenarios}[] ->
    covers (task->spec#{id}) + reverso tested_by, resolvido via spec_ref."""
    out = []
    spec_ref = fm.get("spec_ref")
    if not spec_ref:
        return out
    spec_path, _ = split_target(spec_ref)
    # v1.97.0 — `acceptance_criteria` e `definition_of_done` entram no mapping.
    #
    # A v1.93.0 ensinou o ALVO a emitir os slugs `#ac-*`/`#dod-*` e o PRODUTOR
    # de arestas nunca ganhou o ramo: nao havia como uma aresta `covers` nascer
    # de um criterio de aceitacao ou de um item de DoD. A aresta nao nascia
    # `valid`, nem `broken`, nem `ambiguous` — ela **sumia**, que e a unica das
    # quatro possibilidades que nenhum detector alcanca.
    #
    # Medido em TRES grafos reais (7.099, 3.952 e 4.138 arestas): `#ac-*` = 0 e
    # `#dod-*` = 0 nos tres. E o contador `acceptance_criteria_covered` do
    # `qa-report` (v1.93.0) tinha, portanto, lastro zero — ele media uma
    # populacao que o grafo nao conseguia representar.
    mapping = dict(SPEC_ANCHOR_PREFIXES)
    for kind, prefix in mapping.items():
        for anchor_id in fm.get("spec_anchors", {}).get(kind, []):
            sec = "#" + anchor_id_for(prefix, anchor_id)
            # target_section deixado None: o loop principal o deriva do `to`
            # ja normalizado (slugificado), casando com o section_index.
            out.append(_mk_edge(rel_path, spec_path + sec, "covers", None,
                                 None, "anchor_refs", rel_path))
    return out


def _closest_edge_type(etype):
    """O EdgeType canonico mais proximo de um `type` desconhecido (v1.95.0)."""
    import difflib
    cand = difflib.get_close_matches(str(etype or "").strip().lower(),
                                     sorted(EDGE_TYPES), n=1, cutoff=0.6)
    return cand[0] if cand else None


def edges_from_supersedes(rel_path, fm, fm_text):
    """v1.123.0 — `supersedes[]` de um artefato de REVISAO -> aresta `supersedes`.

    **O motor de grafo era mais capaz que as capacidades que o alimentam.**
    `supersedes` e `invalidates` estao no catalogo de EdgeTypes desde sempre e
    **nenhuma skill, nenhum agente e nenhum schema os emitia** — foram
    encontrados exclusivamente via `manual_edges[]` escritos a mao. Existem
    tipos de aresta modelando relacoes TEMPORAIS entre versoes de conhecimento
    (`supersedes`, `invalidates`, `derived_from`) e o pipeline inteiro so
    produzia relacoes de DEPENDENCIA (`depends_on`, `*_ref`, `covers`): **o
    grafo sabe representar o tempo; a pipeline so escrevia o espaco.**

    A consequencia e medivel. Num projeto: **314 artefatos com banner de drift
    em prosa e ZERO arestas `supersedes`**. Depois de escrever 16 a mao, o grafo
    passou a responder *"esta secao ainda e autoritativa?"* — uma pergunta que
    nenhuma quantidade de prosa responde.

    O alvo vem de `revises` (o artefato revisado) + a `section` de cada entrada:
    a substituicao e **por SECAO, nunca pelo arquivo inteiro**. Um artefato de
    revisao que substituisse o arquivo todo seria uma re-execucao disfarcada, e
    a re-execucao e exatamente o que este genero existe para evitar.
    """
    out = []
    revisado = fm.get("revises") or _top_scalar(fm_text, "revises")
    if not revisado:
        return out
    # v1.142.0 — a aresta de LINHAGEM, independente de `supersedes[]`.
    #
    # Ate a v1.141.0 a unica aresta que este emissor produzia vinha de CADA item
    # de `supersedes[]`. A consequencia era especifica dos deltas ADITIVOS, e e
    # por isso que ninguem a viu: uma revisao com `reason_for_revision:
    # constraint_added` e `supersedes: []` e a **forma correta** quando o corpo
    # da lente nao ficou falso, apenas incompleto — superar uma secao que
    # continua verdadeira apagaria a genealogia do que faltava.
    #
    # E era exatamente essa forma correta que saia do grafo: **zero arestas de
    # entrada, zero ligacao ao pai**. A pergunta *"o que revisa a lente X?"*
    # devolvia **nada** — e nada e indistinguivel da resposta correta de uma
    # lente NUNCA revisada.
    #
    # A assimetria que tornava isto pior que os vizinhos: o campo e
    # **obrigatorio**. O operador o escreve, o validador o exige, e a unica
    # coisa que ele produzia era a impressao de estar ancorado.
    out.append(_mk_edge(rel_path, str(revisado), "derived_from", None,
                        None, "frontmatter", rel_path))
    for item in _list_of_maps(fm_text, "supersedes") or []:
        sec = item.get("section") or item.get("target_section")
        if not sec:
            continue
        sec = sec if str(sec).startswith("#") else "#" + str(sec)
        out.append(_mk_edge(rel_path, str(revisado) + sec, "supersedes", None,
                            sec, "frontmatter", rel_path))
    return out


def edges_from_manual(rel_path, fm, warnings=None):
    """§4.3 manual_edges[] -> type declarado.

    v1.95.0 — `type` fora do catalogo passa a AVISAR em vez de sumir.

    O rebuild valida com rigor o ALVO de uma aresta e nao validava o TIPO — e o
    tipo e o que define a semantica (`derived_from`, `depends_on`, `invalidates`
    e `supersedes` produzem grafos com significados completamente diferentes).
    Medido: **47 `manual_edges` declaradas, 9 materializadas, 38 perdidas em
    silencio** (81%), todas com um `type` plausivel e inexistente, distribuidas
    por 5 lentes e 14 ADRs, atravessando **tres ondas, dois `wave-review`
    aprovados e uma duzia de rebuilds com `broken: 0`**.

    A assimetria media na mesma sessao e o argumento: apontar para um DIRETORIO
    produzia `new_broken: 1` na hora; usar um tipo inexistente nao produzia
    nada. E o efeito colateral era invisivel — o back-fill de `consumers[]` e
    derivado das arestas, entao 38 alvos nunca receberam o back-link e a
    pergunta "quem consome X?" devolvia resposta errada **e completa**.

    A v1.85.0 entregou `source_type_discarded` — exatamente esta classe, para
    `sources[]` — e nao a estendeu aqui. Pior: a mensagem daquele aviso MANDA o
    operador usar esta rota ("para uma aresta tipada use `manual_edges[]`, onde
    `type` e honrado").
    """
    # v1.159.0 — o ALIAS DECLARADO `references` -> `source`. A auditoria pegou
    # a instrucao quebrada no proprio ato de estender o censo: "declarar edges
    # `references`" existe em ~97 pontos da prosa canonica (§5.12, /canonize,
    # os passos de leitura das lentes — inclusive os 15 da v1.158.0, moldados
    # no passo da lens-24), e `references` NUNCA esteve no catalogo: toda
    # aresta assim declarada era DESCARTADA com warning `high`, e o §5.12
    # entao encontrava zero e acusava a lente QUE CONSUMIU. O fallback "(ou
    # empirical_anchor)" e o que segurava o canal. O alias normaliza a
    # semantica real (a lente que referencia core/ e CONSUMIDORA -> `source`),
    # honra 97 instrucoes escritas com uma linha de motor, e e DECLARADO aqui
    # e no edge-schema — nunca silencioso.
    _MANUAL_TYPE_ALIASES = {"references": "source"}
    out = []
    for item in fm.get("manual_edges") or []:
        target = item.get("to") or item.get("path")
        etype = item.get("type")
        etype = _MANUAL_TYPE_ALIASES.get(etype, etype)
        if not target:
            continue
        if etype not in EDGE_TYPES:
            if warnings is not None:
                sug = _closest_edge_type(etype)
                warnings.append({
                    "path": rel_path,
                    "severity": "high",
                    "warning": (
                        "manual_edge_type_unknown: `type: "
                        + str(etype) + "` nao esta no catalogo de EdgeTypes, e "
                        "a aresta para `" + str(target) + "` NAO foi "
                        "materializada — nem valida, nem quebrada: ausente. O "
                        "back-fill de `consumers[]` do alvo tambem nao "
                        "acontece."
                        + (" Voce quis dizer `" + sug + "`?" if sug else
                           " Catalogo: schemas/_graph/edge-schema.md."))})
            continue
        _, sec_to = split_target(target)
        out.append(_mk_edge(rel_path, target, etype, None, sec_to,
                             "manual", rel_path,
                             raw=item.get("rationale")))
    return out


def edges_from_closes_findings(rel_path, fm):
    """`closes_findings[]` -> `finding_closed_by` (v1.98.0).

    O caminho de volta do canal de achados. Ate a v1.97.0 a relacao existia numa
    direcao so — a revisao apontava para o artefato competente — e **nenhum
    artefato podia declarar que fechou alguma coisa**.

    Medido: as tres unicas provas de fechamento de um projeto inteiro eram
    linhas em PROSA, escritas a mao por habito, no meio do texto de tres ADRs.
    Essas tres linhas eram o mecanismo inteiro: nada no plugin as exigia,
    validava ou sabia ler.

    Com a aresta, a reconciliacao vira uma juncao. Sem ela, sobra busca textual
    — e busca textual **nao funciona aqui**, porque um gap REAFIRMADO usa as
    mesmas palavras de um gap FECHADO: medido, a heuristica por vocabulario deu
    6 fechamentos contra 3 reais (**33% de falso positivo, na direcao
    OTIMISTA**), e o caso limpo foi ler a tabela de gaps da propria lente
    REAFIRMANDO o problema como se fosse a resolucao.
    """
    out = []
    for item in fm.get("closes_findings") or []:
        alvo = item.get("review") or item.get("to")
        if not alvo:
            continue
        edge = _mk_edge(rel_path, alvo, "finding_closed_by", None, None,
                        "frontmatter", rel_path,
                        raw=item.get("rationale"))
        edge["_finding_meta"] = {
            "finding_ref": item.get("finding_ref"),
            "finding_state": "absorvido",
            "refusal_rationale": None,
        }
        out.append(edge)
    return out


def _resolver_run(valor, rel_path):
    """v1.108.0 — o valor de `*_run` e uma RODADA; o caminho tambem serve.

    O campo se chama `supersedes_run`, o schema o descreve como *"a rodada que
    esta substitui"*, e a prosa diz *"da rodada nova para a anterior"*. **Tudo
    aponta para um identificador de rodada.** O motor passava o valor direto a
    `_mk_edge`, que o resolve como **caminho de arquivo** — entao um valor
    legitimo (`solution-design-2026-08-03T21-30-12Z`, que e o nome do
    diretorio da rodada) quebrava.

    E o self-test nao pegava porque **o fixture escreveu um caminho**: ele
    exercitou a forma que o motor aceita, nao a forma que o schema documenta.
    Ver `_core/SCHEMA_FIXTURE_INVARIANT.md`.

    A resolucao aceita as DUAS formas, nesta ordem:
      1. o valor ja e um caminho (`.md` ou contem `/`) -> usa como esta;
      2. o valor e um run-id -> resolve contra o diretorio IRMAO da rodada
         corrente, tentando `{irmao}/{run-id}.md` e `{irmao}/{run-id}/`.

    Aceitar as duas e o caminho certo porque **o nome do campo e a documentacao
    que o operador le primeiro** — e ele diz "rodada".
    """
    if not valor:
        return None
    v = str(valor).strip()
    if not v:
        return None
    if v.endswith(".md") or "/" in v:
        return v                      # ja e caminho
    base = rel_path.rsplit("/", 1)[0] if "/" in rel_path else ""
    if not base:
        return v
    # run-id: a rodada irma vive ao lado, como arquivo ou como diretorio
    return f"{base}/{v}.md"


def edges_from_supersedes_run(rel_path, fm):
    """`supersedes_run:` -> `supersedes` (v1.103.0).

    Uma rodada datada e imutavel, e isso e o formato. O que faltava nao era
    poder reescrever: era **vocabulario para a relacao entre duas rodadas**.

    Medido: uma segunda rodada abriu declarando "14 de 15 gaps da rodada
    anterior fechados" — uma afirmacao substancial, verificavel, e **sem
    nenhum campo onde morar**. Ficou em prosa, invisivel para o grafo, para o
    rollup e para qualquer consulta.

    A aresta torna a linhagem consultavel. E `supersedes_scope` e o que impede
    a leitura errada: sem ele, `supersedes_run` so pode ser lido como TOTAL, e
    uma rodada que cobriu 3 de 16 estagios seria lida como tendo aposentado os
    13 restantes — que continuam sendo a melhor informacao disponivel. A
    superacao PARCIAL e o caso comum, nao o excepcional.
    """
    out = []
    alvo = _resolver_run(fm.get("supersedes_run"), rel_path)
    if alvo:
        edge = _mk_edge(rel_path, alvo, "supersedes", None, None,
                        "frontmatter", rel_path,
                        raw=str(fm.get("supersedes_scope") or "total"))
        out.append(edge)
    anterior = _resolver_run(fm.get("previous_run"), rel_path)
    if anterior and anterior != alvo:
        out.append(_mk_edge(rel_path, anterior, "derived_from", None, None,
                            "frontmatter", rel_path))
    return out


def edges_from_architecture_adr_ref(rel_path, fm):
    """§stack-gate `architecture_adr_ref:` -> depends_on (v1.97.0).

    O `stack-gate-schema` declara desde sempre: *"ADRs de stack tem
    `architecture_adr_ref` no frontmatter — **convertido pelo `brain-map` em
    edge `depends_on`**"*. A conversao **nunca existiu**: o campo aparecia UMA
    vez em todo o plugin, no proprio schema que promete a conversao, e zero
    vezes no motor.

    Medido: 10 ADRs de stack com o campo preenchido e apontando para ADRs
    existentes produziram 60 arestas (`source` 36, `derived_from` 14) e **zero
    `depends_on`**.

    O efeito de segunda ordem e o que fecha o argumento: a **regra 11 do proprio
    schema** — "decisao de stack em branch que contradiz Architecture Gate
    canonico sem reabri-lo e bloqueada" — **precisa do vinculo para existir**.
    A regra estava escrita sobre uma aresta que nao era produzida.

    O padrao ja existia e funcionava para dois irmaos:
    `canonical_adr_invalidated` -> `invalidates` e `supersedes` -> `supersedes`.
    """
    target = fm.get("architecture_adr_ref")
    if not target:
        return []
    tp, sec_to = split_target(target)
    if not tp:
        return []
    return [_mk_edge(rel_path, target, "depends_on", None, sec_to,
                     "frontmatter", rel_path,
                     raw="architecture_adr_ref (stack -> architecture)")]


def edges_from_revision_adr(rel_path, fm):
    """§4.3.1 canonical_adr_invalidated: -> invalidates (revision_adr)."""
    target = fm.get("canonical_adr_invalidated")
    if not target or fm.get("branch_mode") != "reopen":
        return []
    tp, sec_to = split_target(target)
    return [_mk_edge(rel_path, target, "invalidates", None, sec_to,
                     "revision_adr", rel_path,
                     raw=f"canonical_adr_invalidated: {target}")]


def classify_unindexed_target(to_p, etype, brain_root, repo_root,
                              plugin_root=None):
    """Classe do alvo que NAO esta no indice de arquivos (v1.84.0).

    Ate a 1.7, "fora do indice" era sinonimo de `broken/artifact_not_found` —
    e isso mistura tres coisas diferentes num unico veredito:

      - `exists_unindexed`: o alvo EXISTE em disco e simplesmente nao entrou no
        scan (nao e `.md`, ou vive fora do escopo varrido — `metadata.yaml` e o
        caso canonico). Nao ha mtime/sha comparavel, entao nunca stale.
      - `external`: alvo deliberadamente fora do escopo do Brain — um artefato
        do proprio plugin, alvo de `consults_canonical`. A doc prometia "broken
        se removido" e o motor devolvia valid incondicionalmente, sem sequer
        usar o `plugin_root` que ja recebia; a classe torna a exclusao VISIVEL
        em vez de silenciosa.
      - `unverifiable`: nao foi possivel decidir (erro de stat, permissao).
        Valid com a classe declarada — jamais broken por nao ter conseguido
        olhar. Nao-medido e nao-existente sao coisas distintas.

    Devolve None quando o alvo nao se encaixa em nenhuma (segue broken)."""
    if etype == "consults_canonical":
        return "external"
    if not to_p or to_p.startswith("/") or ".." in to_p.split("/"):
        return None
    for root in (brain_root, repo_root):
        if not root:
            continue
        # guarda anti-traversal com realpath DOS DOIS LADOS. Comparar o real do
        # alvo contra o abspath da raiz falha em qualquer raiz que passe por um
        # symlink (`/var` -> `/private/var` no macOS e o caso comum): o prefixo
        # nunca casa, todo alvo e recusado, e o guard vira um `return None`
        # incondicional que se parece com "nao existe".
        root_real = os.path.realpath(root)
        cand = os.path.join(os.path.abspath(root), to_p)
        try:
            real = os.path.realpath(cand)
            if real != root_real and not real.startswith(root_real + os.sep):
                continue
            if os.path.isfile(cand):
                return "exists_unindexed"
        except OSError:
            return "unverifiable"
    return None


def edges_from_consults_canonical(rel_path, fm, plugin_root):
    """provenance.consults_canonical[] -> consults_canonical (plugin_core:)."""
    out = []
    for item in fm.get("consults_canonical") or []:
        target = item.get("path") or item.get("to")
        if not target:
            continue
        edge = _mk_edge(rel_path, target, "consults_canonical", None, None,
                        "frontmatter", rel_path)
        edge["_consults_meta"] = {
            "outcome": item.get("outcome"),
            "consultation_kind": item.get("consultation_kind"),
            "plugin_version_at_consultation": item.get(
                "plugin_version_at_consultation"),
            "stack": item.get("stack"),
        }
        out.append(edge)
    return out


def edges_from_findings_returned(rel_path, fm):
    """findings_returned[] -> finding_returned_to (v1.77.0+).

    O canal de ENTRADA de achado. Ate a v1.76.0 o EdgeType existia no catalogo
    e NENHUM extrator o produzia — o tipo era inerte, e um `manual_edges` que o
    declarasse derrubava o rebuild (o CHECK da tabela nao o aceitava). Aqui ele
    ganha produtor proprio: o relatorio de revisao devolve o achado ao artefato
    COMPETENTE para absorve-lo, com estado proprio.

    `recusado` SEM `refusal_rationale` e normalizado para `aberto` — recusa sem
    racional nao e recusa, e omissao com aparencia de decisao (wave-reviewer
    5.16).
    """
    out = []
    for item in fm.get("findings_returned") or []:
        target = item.get("to") or item.get("path")
        if not target:
            continue
        state = (item.get("finding_state") or "aberto").strip()
        rationale = item.get("refusal_rationale")
        if state == "recusado" and not rationale:
            state = "aberto"
        edge = _mk_edge(rel_path, target, "finding_returned_to", None, None,
                        "frontmatter", rel_path)
        edge["_finding_meta"] = {
            "finding_ref": item.get("finding_ref"),
            "finding_state": state,
            "refusal_rationale": rationale,
            "emitted_by": rel_path,
            "emitted_at": item.get("emitted_at"),
        }
        out.append(edge)
    return out


def edges_from_inline_links(rel_path, body):
    """§4.4 inline links — SO sob heading de referencia canonico. Ambiguos
    (fora dessas secoes) sao devolvidos separados para o agente decidir.

    Devolve (edges_confirmados, ambiguos[{from, to, line}])."""
    confirmed, ambiguous = [], []
    in_ref_section = False
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+\.md(?:#[^)]*)?)\)")
    for line in body.splitlines():
        if re.match(r"^#+\s+", line):
            in_ref_section = bool(REFERENCE_HEADING_RE.match(line))
            continue
        for m in link_re.finditer(line):
            target = m.group(1)
            if target.startswith(("http://", "https://", "/")):
                continue
            _, sec_to = split_target(target)
            if in_ref_section:
                confirmed.append(_mk_edge(rel_path, target, "source", None,
                                          sec_to, "inline_link", rel_path))
            else:
                ambiguous.append({"from": rel_path, "to": target,
                                  "line": line.strip()[:120]})
    return confirmed, ambiguous


def split_target(raw):
    """('path.md', '#secao') de um anchor cru; secao normalizada ou None."""
    if raw is None:
        return None, None
    s = str(raw).strip().strip('"').strip("'")
    if "#" in s:
        p, sec = s.split("#", 1)
        return p, normalize_section_anchor("#" + sec)
    return s, None


def edges_from_cohesive(rel_path, fm, run_id):
    """§4.5 P19 — indice/fragmento coeso. Emite derived_from + sibling_of;
    registra cohesive_set; PROPOE (nao aplica) autofix de must_read_together_with.

    Devolve (edges[], cohesive_set|None, autofix_proposals[]).
    """
    status = fm.get("substrate_status")
    edges, cset, autofix = [], None, []
    if status == "cohesive_index":
        split_axis = fm.get("split_axis") or "parts"
        parts = [it.get("path") for it in (fm.get("parts") or [])
                 if it.get("path")]
        cs_id = "cs-" + hashlib.sha256(
            f"{rel_path}|{split_axis}".encode()).hexdigest()[:12]
        cset = {"cohesive_set_id": cs_id, "parent": rel_path,
                "split_axis": split_axis, "total_parts": len(parts),
                "parts": parts, "detected_in_run_id": run_id,
                "last_seen_in_run_id": run_id}
        for part in parts:
            edges.append(_mk_edge(part, rel_path, "derived_from", None, None,
                                  "frontmatter", rel_path))
    elif status == "cohesive_fragment":
        # o sibling_of/derived_from do fragmento e materializado a partir do
        # indice (visitado antes por toposort no caller); aqui so propomos
        # autofix determinsitico de must_read_together_with[].
        pass
    return edges, cset, autofix


def sibling_edges_for_cohesive_sets(cohesive_sets):
    """Emite sibling_of simetrico entre partes do mesmo conjunto coeso."""
    out = []
    for cs in cohesive_sets:
        parts = cs.get("parts", [])
        for i, a in enumerate(parts):
            for b in parts[i + 1:]:
                out.append(_mk_edge(a, b, "sibling_of", None, None,
                                    "frontmatter", cs["parent"]))
                out.append(_mk_edge(b, a, "sibling_of", None, None,
                                    "frontmatter", cs["parent"]))
    return out


def _parse_fragment_banner(body):
    """(indice, [irmas]) do banner de fragmento P19, ou (None, []).

    O banner e a UNICA lista de irmas que um humano de fato le — e era a unica
    que nenhum mecanismo conferia. O formato e fixo no protocolo:

        > - **Indice:** `path/do/indice.md`
        > - **Partes irmas:**
        >   - `path/da/irma-1.md`
    """
    idx, sisters, in_sisters = None, [], False
    for line in body.splitlines():
        if not line.lstrip().startswith(">"):
            if idx is not None and in_sisters:
                break
            continue
        stripped = line.lstrip().lstrip(">").strip()
        m = re.match(r"^-\s*\*\*Indice:\*\*\s*`([^`]+)`", stripped)
        if m:
            idx, in_sisters = m.group(1).strip(), False
            continue
        if re.match(r"^-\s*\*\*Partes irmas:\*\*", stripped):
            in_sisters = True
            continue
        if in_sisters:
            m2 = re.match(r"^-\s*`([^`]+)`", stripped)
            if m2:
                sisters.append(m2.group(1).strip())
            elif stripped and not stripped.startswith("-"):
                in_sisters = False
    return idx, sisters


def check_root_agents_md(repo_root, core_index, plugin_version,
                         briefing_version):
    """`root_agents_md_stale` — o mapa raiz que se declara automatico (v1.85.0).

    O `{repo-root}/AGENTS.md` e o PRIMEIRO documento que qualquer agente le
    para se orientar, e ele afirma de si mesmo que e mantido automaticamente
    pelo `project-structure-curator`, "sem o operador precisar editar". Na
    pratica o sub-passo nunca roda: quem o invoca e um subagente, e subagente
    nao aciona subagente. A falha e silenciosa nos dois sentidos — o rebuild
    fecha limpo e o mapa apodrece.

    Este detector nao mecaniza a escrita (isso muda contrato visual e exige
    gate proprio); ele da a promessa de automacao o que ela nunca teve: um
    finding quando NAO se cumpre. Compara so o que e derivavel com exatidao —
    as duas linhas de versao e o conjunto de temas de `core/` — e nunca a
    formatacao da arvore, para nao inventar staleness por estilo.

    TRUNK-ONLY: o mapa raiz e do trunk por doutrina; numa sessao de branch o
    roster carrega temas apontados de outra pista e a comparacao fabricaria
    divergencia.
    """
    out = []
    path = os.path.join(repo_root, "AGENTS.md")
    txt = _read_file(path)
    if not txt:
        out.append({
            "path": "AGENTS.md",
            "warning": ("root_agents_md_missing: o mapa raiz do projeto nao "
                        "existe. Ele e o primeiro documento que um agente le "
                        "para se orientar (`/init` o materializa de "
                        "`templates/project-root-claude-md.md`).")})
        return out
    if plugin_version:
        m = re.search(r"(?m)^\*\*Plugin:\*\*\s*dimmy-dev\s*v?([0-9][^\s]*)",
                      txt)
        got = m.group(1).strip() if m else None
        if got != plugin_version:
            out.append({
                "path": "AGENTS.md",
                "warning": (f"root_agents_md_stale: a linha `**Plugin:**` diz "
                            f"`{got}` e o `metadata.yaml` diz "
                            f"`{plugin_version}`. Cura: `/brain-map rebuild` "
                            f"numa SESSAO (o curator e sub-passo do fluxo "
                            f"orquestrado, nao do binario — quem chama o hook "
                            f"direto nunca o executa).")})
    if briefing_version:
        m = re.search(r"(?m)^\*\*Briefing atual:\*\*\s*v?([0-9][^\s]*)", txt)
        got = m.group(1).strip() if m else None
        if got != briefing_version:
            out.append({
                "path": "AGENTS.md",
                "warning": (f"root_agents_md_stale: a linha `**Briefing "
                            f"atual:**` diz `{got}` e o briefing corrente e "
                            f"`{briefing_version}`.")})
    # v1.95.0 — comparar o DIRETORIO, nunca o slug do topico.
    #
    # Ate a v1.94.0 esta comparacao montava `core/{canonical_topic}/` e
    # procurava a string literal no mapa. `canonical_topic` e snake_case
    # (`solution_design`, `architecture_vision`); o disco e o curator escrevem
    # kebab (`core/solution-design/`). A string procurada **nunca podia
    # existir**, e o detector acusava tema presente: medido, 14 de 19 (74% de
    # falso positivo permanente), cada um com 2 a 10 ocorrencias reais no mapa.
    #
    # Trocar `_` por `-` conserta 11 de 14 e deixa tres, porque em tres casos o
    # topico e batizado do NOME DA CAPACIDADE e a pasta, do nome do CONTEUDO
    # (`brand_identity` -> `core/brand/`, `devops_architecture` ->
    # `core/devops/`, `harness_design` -> `core/harness/`) — a mesma assimetria
    # que a Categoria AC (v1.90.0) ja documenta para o nome dos findings.
    #
    # A correcao que dispensa os tres casos especiais e nao envelhece: o
    # diretorio real ja esta em `e["path"]` (`core/{dir}/{arquivo}.md`), no
    # MESMO registro que o laco itera. Derivar dali e ler o disco em vez de
    # adivinhar a partir de um slug.
    #
    # A ironia registrada porque ela e o argumento: este detector nasceu na
    # v1.85.0 para dar a promessa de automacao um finding **quando ela NAO se
    # cumpre** — e emitia o finding inclusive quando ela se cumpria. Um
    # detector que sempre acusa treina o operador a ignora-lo, e o sinal
    # verdadeiro fica indetectavel dentro do ruido que o proprio detector faz.
    dirs = {}
    for e in core_index:
        if (e.get("track") or "trunk") != "trunk":
            continue
        partes = (e.get("path") or "").split("/")
        # v1.110.0 — `>= 3`, nao `>= 2`: um TEMA e um DIRETORIO, e um
        # diretorio exige tres segmentos (`core/{tema}/{arquivo}.md`).
        #
        # A v1.95.0 corrigiu a comparacao (diretorio em vez de slug) e deixou
        # o guard em `>= 2`, que aceita `core/{arquivo}.md` — dois segmentos.
        # Nesse caso `partes[1]` e o NOME DO ARQUIVO, e o detector passa a
        # cobrar do mapa raiz uma linha `core/README.md/`, que nomeia um
        # diretorio inexistente e que nenhum curator jamais escreveria.
        #
        # Medido: `render_init.py` semeia `core/README.md` em TODO `/init`
        # (a convencao da pasta, que a doutrina EXIGE que exista), e
        # `build_core_index` enumera todo `core/**/*.md` sem olhar header.
        # O falso positivo nao era possivel — era **universal e permanente**,
        # em 100% dos projetos, desde o primeiro rebuild.
        #
        # A ironia se repete uma versao adiante da anterior: o detector que
        # nasceu para acusar a promessa de automacao quando ela NAO se cumpre
        # foi consertado de 74% de falso positivo para um falso positivo que
        # sobra em todo projeto — e o que sobrou tem por alvo justamente o
        # arquivo que o proprio plugin escreve.
        #
        # Nao ha guarda de `.coreignore` a acrescentar aqui: o roster ja chega
        # filtrado por `glob_all_core_artifacts`, e `.coreignore` sequer e um
        # `.md` — o glob do roster nunca o alcancou.
        if len(partes) >= 3 and partes[0] == "core" and partes[1]:
            dirs.setdefault(partes[1], e.get("canonical_topic"))
    ausentes = [d for d in sorted(dirs) if f"core/{d}/" not in txt]
    if ausentes:
        out.append({
            "path": "AGENTS.md",
            "severity": "medium",
            "warning": ("root_agents_md_stale: tema(s) de `core/` ausente(s) "
                        "do mapa raiz: " + ", ".join(ausentes)
                        + ". O curator os acrescentaria; o sub-passo dele nao "
                          "roda (subagente nao aciona subagente) — a skill "
                          "`/brain-map` faz do curator um passo do "
                          "ORQUESTRADOR (v1.95.0).")})
    return out


# v1.92.0 — statuses TERMINAIS de task. `done` = entregue; `superseded` = o
# trabalho deixou de ser necessario e NAO deve ser retomado. Os dois fecham a
# delivery; nenhum outro fecha. Manter a lista aqui e nao inline e o que impede
# a metade da regra de existir num lugar so — o defeito que este trem fecha.
TERMINAL_TASK_STATUS = ("done", "superseded")

SUBSTRATE_CEILING_BYTES = 50_000
CEILING_WARN_RATIO = 0.80          # substrato comum
CEILING_WARN_RATIO_APPEND_ONLY = 0.70   # o que so cresce avisa antes


# v1.95.0 — severidade canonica por classe de aviso.
#
# `frontmatter_warnings` era lista plana com o TIPO concatenado dentro da
# string e nenhum campo de gravidade: defeito estrutural e aviso informativo
# chegavam na mesma lista, sem ordenacao e sem filtro. Medido numa rodada real:
# 20 avisos de tres classes radicalmente diferentes —
# `cohesive_set_malformed` 4 (leitura parcial SILENCIOSA de conjunto coeso),
# `substrate_ceiling_approaching` 15 (informativo) e um falso positivo. O
# relato de campo e a prova: "o detector de banner malformado disparou em 21
# arquivos, ao longo de sete ondas, e eu nunca agi — porque ele chegava
# misturado a 13 avisos informativos de teto, todos com o mesmo peso visual."
#
# Um aviso que nao se distingue de ruido e um aviso que nao existe.
# Severidade canonica por CLASSE de warning.
#
# v1.120.0 — a tabela declarava **7** das **21** classes que o motor de fato
# emite; as outras 14 caiam no `.get(tipo, "medium")` e eram rebaixadas em
# silencio. Duas consequencias medidas em campo:
#
#   - `duplicate_section_slug` — o guard EXISTE e funciona (`build_section_index`
#     devolve as duplicatas) e saia `medium` no meio de centenas de avisos.
#     Setecentos e vinte e dois slugs duplicados atravessaram uma fusao de
#     artefatos, quatro rebuilds completos e uma cadeia de dez migracoes sem uma
#     palavra. O detector rodava; a severidade e o canal e que nao existiam.
#   - `absence_claim_contradicted` — a doutrina do `/readiness` a declara `high`,
#     com justificativa explicita, e aqui ela saia `medium`. **A mesma classe com
#     duas severidades em dois arquivos** e o finding `finding_severity_inconsistent`
#     (Categoria X do `/plugin-coherence-check`) aplicado ao proprio motor.
#
# O invariante que fecha a classe e BIDIRECIONAL e vive no `--self-test` (grupo
# `bc`): toda classe emitida esta declarada, e toda classe declarada e emitida.
# E o rebaixamento deixou de ser silencioso: classe desconhecida produz o
# meta-aviso `warning_class_undeclared` em vez de virar `medium` sem rastro.
WARNING_SEVERITY = {
    # v1.157.0 — o realizado contra o declarado. A oposicao writes_to (intencao)
    # x files_touched (manifesto pos-fato) estava DECLARADA na regra 26 do
    # task-schema desde a v1.80.0 e NADA os comparava: o impl-reviewer tinha 0
    # ocorrencias de ambos, e os tres findings da comparacao viviam so no enum.
    "files_touched_outside_writes_to": "medium",
    "writes_to_untouched": "info",
    "territory_realized_gap": "medium",
    "bug_brain_impact_unlinked": "medium",
    # --- integridade de leitura: o artefato nao entra no grafo ---
    "read_error": "high",
    "core_read_error": "high",
    "frontmatter_parse_warning": "high",
    # --- identidade ambigua: dois enderecos, um alvo ---
    "duplicate_section_slug": "high",
    "duplicate_core_artifact_id": "high",
    # --- o lastro canonico (v1.120.0) ---
    "metadata_unreadable": "high",
    "metadata_load_bearing_key_missing": "high",
    "metadata_key_vanished": "high",
    # --- o gerador que nao le o que escreve (v1.120.0) ---
    "generator_output_unparseable": "high",
    # --- o artefato ERRADO (nao apenas trabalho a mais) ---
    "absence_claim_contradicted": "high",
    # --- pre-existentes ---
    "cohesive_set_malformed": "high",
    "cohesive_fragment_without_artifact_header": "high",
    "manual_edge_type_unknown": "high",
    "frontmatter_not_at_position_zero": "high",
    "silenced_with_open_p0": "high",
    "schema_version_downgrade": "high",
    "warning_class_undeclared": "high",
    "partial_canonization": "medium",
    "root_agents_md_stale": "medium",
    "root_agents_md_missing": "medium",
    "stamp_desync": "medium",
    "source_type_discarded": "medium",
    "wave_counter_drift": "medium",
    "frontmatter_zero_extraction": "medium",
    "duplicate_frontmatter_key": "medium",
    "leaked_toolcall_markup": "medium",
    "leaked_prompt_fragment": "medium",
    # --- contagem declarada vs disco ---
    "theme_count_mismatch": "medium",
    "bug_log_total_mismatch": "medium",
    "synthesis_count_drift": "medium",
    # --- proveniencia e escopo de afirmacao ---
    "foresight_measures_missing": "medium",
    "foresight_without_provenance": "medium",
    "round_scope_uncovered": "medium",
    # --- carimbo e layout ---
    "iteration_log_behind_version": "medium",
    "legacy_branch_folder_layout": "medium",
    "lens_filename_off_roster": "medium",
    "flat_task_without_spec_ref": "low",
    "anchor_target_is_directory": "low",
    "substrate_ceiling_approaching": "info",
    "schema_version_upgrade_pending": "info",
    # v1.142.0 — a irma que faltava, e que o coletor por AST revelou.
    #
    # Ela era emitida por VARIAVEL (`schema_upgraded = f"..."`, e so 15 linhas
    # depois `{"warning": schema_upgraded}`), entao o scanner por regex nunca a
    # viu, o invariante bidirecional passava verde, e em runtime ela caia no
    # default `medium` — *a severidade de quem NAO foi classificado, nao a de
    # quem foi avaliado*.
    #
    # E o momento em que ela dispara e o pior possivel: **exclusivamente durante
    # uma migracao**, quando o `.db` e recriado por bump de schema. E o instante
    # em que o operador tem mais avisos na tela e menos tempo para tria-los — e
    # o unico caminho que o `--self-test` nao exercita por construcao, porque
    # uma rodada de self-test nao faz upgrade de schema de projeto real.
    #
    # `info`: o upgrade e o comportamento CORRETO e esperado do `--apply`; o que
    # se quer e que ele apareca nomeado, nao que assuste.
    "schema_version_upgrade": "info",
    # v1.142.0 — `info`: a forma e legitima em YAML e ilegivel para ESTE leitor.
    # O aviso existe para que o autor saiba que o valor nao chegou, nao para
    # afirmar que ele errou.
    "folded_scalar_unsupported": "info",
    # v1.143.0 — `info`, e nao `medium`: o frontmatter legitimamente carrega
    # prosa de projeto, e um aviso mais alto puniria substrato valido. O sinal
    # existe para que o campo inventado seja VISTO, nao para proibir extensao.
    "frontmatter_key_unrecognized": "info",
}
_SEV_ORDER = {"high": 0, "medium": 1, "low": 2, "info": 3}

# Classe emitida via `"warning": f"<classe>: ..."`. O scanner do grupo `bc` do
# `--self-test` usa este padrao contra o proprio fonte — precisao total, zero
# falso positivo, porque casa a FORMA da emissao e nao o nome solto.
_WARNING_EMISSION_RE = re.compile(r'"warning":\s*f?"([a-z][a-z0-9_]*):')


# v1.142.0 — os helpers que devolvem STRING NUA de warning, para o coletor.
#
# O coletor colhe do formato canonico (`{"warning": <str>}`). Um helper que
# devolve a string e deixa o CALLER monta-la no dict fica fora desse alcance —
# e a alternativa (colher toda string com forma `classe: ...`) tornaria a
# direcao B circular, porque a tabela e a fonte dos nomes.
#
# Registrar aqui e a **excecao declarada**: quem escrever um helper novo desses
# acrescenta uma linha, e o self-test acusa a lacuna em vez de absorve-la.
_WARNING_STRING_HELPERS = ("leaked_content_warnings",)


def _warning_classes_emitted(fonte):
    """As classes de warning que o motor emite, por AST (v1.142.0+).

    **O regex acima so casa a emissao LITERAL E ADJACENTE** — `"warning": f"x: ..."`.
    Medido em v1.139.0: ele enxergava **21 de 40** classes declaradas; **19 eram
    invisiveis a ele**, entre elas duas emitidas por variavel intermediaria:

        schema_upgraded = f"schema_version_upgrade: snapshot anterior ..."
        ...
        warnings.append({"path": ..., "warning": schema_upgraded})

    O `"warning":` fica adjacente a um NOME, nao ao literal. E o agravante e que
    `schema_version_upgrade` **nem estava** em `WARNING_SEVERITY`: em runtime ela
    caia no default `medium` — *a severidade de quem nao foi classificado* — e o
    self-test passava verde, porque o scanner nao a enxergava.

    Pior: a guarda anti-extracao-vazia (`emitidas < declaradas // 2`) passava por
    **duas classes** — 22 contra um limiar de 20. *Um scanner que enxerga 55% das
    emissoes reportava sucesso, e o numero que o denunciaria era o mesmo numero
    que ele proprio produzia.*

    O `_core/VERIFICATION_CONTRACT.md` §11 ja exigia a cura: *"varredura sobre
    fonte declara a superficie; guard estatico sobre codigo normaliza antes de
    varrer"*. Este e o lugar do plugin onde a regra ainda nao tinha sido aplicada
    a si mesma.

    A colheita cobre as duas formas:
      1. literal adjacente — `{"warning": "x: ..."}` ou f-string;
      2. **por variavel** — resolve a atribuicao mais recente do nome no modulo.
    """
    import ast as _ast
    try:
        tree = _ast.parse(fonte)
    except SyntaxError:
        return set(_WARNING_EMISSION_RE.findall(fonte)), "regex_fallback"

    def _prefixo(node, _prof=0):
        """A classe no inicio de um literal/f-string: `<classe>: resto`.

        Cobre as QUATRO formas que o motor usa de fato — e as tres ultimas eram
        invisiveis ao regex:
          1. literal (inclusive concatenacao implicita, que o parser ja funde);
          2. f-string, pelo primeiro segmento constante;
          3. `"lit ..." % (args)`   -> BinOp(Mod), desce pela ESQUERDA;
          4. `"lit " + str(x) + ...` -> BinOp(Add), idem.
        """
        if _prof > 8:
            return None
        txt = None
        if isinstance(node, _ast.Constant) and isinstance(node.value, str):
            txt = node.value
        elif isinstance(node, _ast.JoinedStr):
            for v in node.values:
                if isinstance(v, _ast.Constant) and isinstance(v.value, str):
                    txt = v.value
                break
        elif isinstance(node, _ast.BinOp):
            # o prefixo esta sempre no operando mais a esquerda da cadeia
            return _prefixo(node.left, _prof + 1)
        if not txt:
            return None
        m = re.match(r"^([a-z][a-z0-9_]*):", txt)
        return m.group(1) if m else None

    # todas as atribuicoes `nome = <str|fstring>` do modulo, em qualquer nivel
    atribs = {}
    for node in _ast.walk(tree):
        if isinstance(node, _ast.Assign):
            pre = _prefixo(node.value)
            if pre:
                for t in node.targets:
                    if isinstance(t, _ast.Name):
                        atribs.setdefault(t.id, set()).add(pre)

    out = set()
    # tier 2 — os helpers registrados que devolvem string nua
    for node in _ast.walk(tree):
        if isinstance(node, _ast.FunctionDef) and \
                node.name in _WARNING_STRING_HELPERS:
            for sub in _ast.walk(node):
                pre = _prefixo(sub)
                if pre:
                    out.add(pre)
    # tier 1 — o formato canonico `{"warning": <str>}`
    for node in _ast.walk(tree):
        if not isinstance(node, _ast.Dict):
            continue
        for k, v in zip(node.keys, node.values):
            if not (isinstance(k, _ast.Constant) and k.value == "warning"):
                continue
            pre = _prefixo(v)
            if pre:
                out.add(pre)
            elif isinstance(v, _ast.Name):
                out |= atribs.get(v.id, set())
    return out, "ast"


# ---------------------------------------------------------------------------
# v1.151.0 — o censo de EMISSORES por EdgeType (guarda `(bp)`).
#
# O plugin tinha DOIS guardas sobre o catalogo de arestas e nenhum cobria este
# eixo:
#   - `(bj)` compara CATALOGO contra CATALOGO (`EDGE_TYPES` x CHECK do SQLite);
#   - `check_promised_definitions.py` varre FINDINGS prometidos sem produtor.
#
# Um EdgeType podia entao ser declarado nos dois catalogos, ganhar linha na
# tabela do `edge-schema.md`, passar pelo CHECK — e nao ser emitido por nenhum
# caminho do motor. Foi o que aconteceu com `implements` entre a v1.115.0 e a
# v1.151.0: declarado com a justificativa de que a relacao spec -> CODIGO era
# *"a unica de primeira ordem do SDD que o grafo nao via"*, e a relacao seguiu
# nao sendo vista por 36 releases.
#
# `edges_from_manual` fica FORA do censo por desenho. Ela e um passthrough
# generico: aceita QUALQUER `type` do catalogo vindo do frontmatter
# (`manual_edges[].type`, validado contra `EDGE_TYPES`), logo "ter emissor por
# essa rota" vale para os 29 e nao distingue nada.
#
# **O que a exclusao faz HOJE, medido:** nada — e a honestidade importa aqui.
# O tipo dessa rota e `item.get("type")`, uma expressao dinamica que a colheita
# por AST nao resolve, entao a funcao ja nao contribui com tipo nenhum mesmo
# quando incluida (mutante M-151-B: censo identico com e sem a exclusao).
#
# **Por que ela existe assim mesmo:** e um guarda de FUTURO com custo zero. No
# dia em que alguem trocar o `.get()` por um despacho com literais — uma
# whitelist, um `if type == "..."`, um mapa de aliases —, o censo passaria a
# contar esses literais como emissores e ficaria cego exatamente na classe que
# ele existe para pegar, sem que nada avisasse. Declarar a exclusao agora custa
# uma linha; descobrir a cegueira depois custa outra release inteira.
#
# A CONTRAPROVA 3 do `(bp)` exercita essa forma futura de proposito, com fonte
# sintetica — ela prova que a exclusao FUNCIONA quando o passthrough emite
# literal, nao que o passthrough de hoje precise dela.
_EMITTER_PASSTHROUGH_FNS = frozenset({"edges_from_manual"})


def edge_types_without_emitter(fonte=None):
    """Os EdgeTypes declarados que nenhum caminho do motor emite.

    Os DOIS catalogos (`EDGE_TYPES` e `NATURAL_REVERSE`) sao lidos da AST da
    propria fonte censurada, nao dos globais do modulo. E o que permite ao
    contra-teste plantar uma fonte sintetica e exercitar **este mesmo caminho**
    — um censo testado por um atalho nao e o censo que roda em producao. Sobre
    o arquivo real, o resultado tem de bater com os globais, e o `(bp)` confere.

    Devolve `(orfaos, isentos, metodo, declarados)`:
      - `orfaos`  — declarados, sem emissor e sem isencao estrutural. FALHA.
      - `isentos` — declarados, sem emissor, e que sao REVERSOS NATURAIS: eles
        aparecem como VALOR em `NATURAL_REVERSE`. Nao ha o que emitir, porque
        a pergunta inversa ja e respondida pela inversao SQL da tabela de
        arestas (a view `v_reverse_index`); materializa-los dobraria toda
        aresta do grafo sem responder nenhuma pergunta nova. O par so existe
        quando os DOIS lados tem emissor proprio — `empirical_anchor` e
        `empirical_anchor_reverse` sao o caso, e `bidirectional_pair` casa.
      - `metodo`  — `ast` ou `regex_fallback`.
      - `declarados` — o catalogo LIDO da fonte. Devolvido porque um parse que
        falha em silencio produz catalogo vazio, e catalogo vazio produz zero
        orfaos: sem este quarto valor, "o censo nao achou nada" e "o censo nao
        conseguiu ler o catalogo" sao o mesmo verde.

    A isencao e ESTRUTURAL, nao uma lista escrita a mao: um tipo so escapa se
    for de fato valor de `NATURAL_REVERSE`. Um EdgeType novo, forward, sem
    emissor, nao tem como entrar nela — que e a diferenca entre uma isencao e
    um silenciador.

    A colheita segue a doutrina do `DETECTOR_COMPARISON_INVARIANT`: compara
    duas coisas ESTRUTURADAS (o `frozenset` declarado x as chamadas reais de
    `_mk_edge`, colhidas por AST), nunca o catalogo contra a prosa que o cita.
    """
    import ast as _ast
    if fonte is None:
        try:
            fonte = _read_file(os.path.abspath(__file__))
        except OSError:
            return sorted(EDGE_TYPES), [], "regex_fallback", set(EDGE_TYPES)
    try:
        tree = _ast.parse(fonte)
    except SyntaxError:
        return [], [], "regex_fallback", set()

    def _set_literal(nome):
        """Os valores string de `nome = frozenset({...})` / `set({...})`."""
        for node in tree.body:
            if not isinstance(node, _ast.Assign):
                continue
            if not any(isinstance(t, _ast.Name) and t.id == nome
                       for t in node.targets):
                continue
            v = node.value
            if isinstance(v, _ast.Call) and v.args:
                v = v.args[0]
            elts = getattr(v, "elts", None) or getattr(v, "keys", None) or []
            return {e.value for e in elts
                    if isinstance(e, _ast.Constant) and isinstance(e.value, str)}
        return set()

    def _dict_values(nome):
        for node in tree.body:
            if isinstance(node, _ast.Assign) and isinstance(node.value, _ast.Dict) \
                    and any(isinstance(t, _ast.Name) and t.id == nome
                            for t in node.targets):
                return {v.value for v in node.value.values
                        if isinstance(v, _ast.Constant) and isinstance(v.value, str)}
        return set()

    declarados = _set_literal("EDGE_TYPES")
    reversos = _dict_values("NATURAL_REVERSE")

    # dicts literais de modulo: `ANCHOR_REF_FAMILIES` e companhia. O laco
    # `for familia, edge_type in DICT.items()` e a forma como as 14 familias
    # de `anchor_refs` chegam ao `_mk_edge` — sem resolver o dict, 14 dos 29
    # tipos apareceriam como orfaos e o guarda seria ruido puro.
    dicts = {}
    for node in tree.body:
        if isinstance(node, _ast.Assign) and isinstance(node.value, _ast.Dict):
            vals = {v.value for v in node.value.values
                    if isinstance(v, _ast.Constant) and isinstance(v.value, str)}
            for t in node.targets:
                if isinstance(t, _ast.Name):
                    dicts[t.id] = vals

    def _resolve(a, fn, prof=0):
        """O `etype` de uma chamada, nas quatro formas que o motor usa."""
        if a is None or prof > 6:
            return set()
        if isinstance(a, _ast.Constant) and isinstance(a.value, str):
            return {a.value}
        if isinstance(a, _ast.IfExp):                    # `x if c else y`
            return _resolve(a.body, fn, prof + 1) | _resolve(a.orelse, fn, prof + 1)
        if isinstance(a, _ast.Name):
            out = set()
            for node in _ast.walk(fn):
                if isinstance(node, _ast.Assign):
                    for t in node.targets:
                        if isinstance(t, _ast.Name) and t.id == a.id:
                            out |= _resolve(node.value, fn, prof + 1)
                elif isinstance(node, _ast.For):         # `for k, v in DICT.items()`
                    tgt = node.target
                    elts = tgt.elts if isinstance(tgt, _ast.Tuple) else [tgt]
                    if not any(isinstance(e, _ast.Name) and e.id == a.id
                               for e in elts):
                        continue
                    it = node.iter
                    base = (it.func.value
                            if isinstance(it, _ast.Call)
                            and isinstance(it.func, _ast.Attribute) else it)
                    if isinstance(base, _ast.Name) and base.id in dicts:
                        out |= dicts[base.id]
            return out
        return set()

    emitidos = set()
    for fn in _ast.walk(tree):
        if not isinstance(fn, _ast.FunctionDef):
            continue
        if fn.name in _EMITTER_PASSTHROUGH_FNS:
            continue
        for node in _ast.walk(fn):
            if not (isinstance(node, _ast.Call)
                    and isinstance(node.func, _ast.Name)
                    and node.func.id == "_mk_edge"):
                continue
            arg = node.args[2] if len(node.args) >= 3 else None
            if arg is None:
                for kw in node.keywords:
                    if kw.arg == "etype":
                        arg = kw.value
            emitidos |= _resolve(arg, fn)

    sem_emissor = declarados - emitidos
    isentos = sem_emissor & reversos
    return sorted(sem_emissor - isentos), sorted(isentos), "ast", declarados



# ---------------------------------------------------------------------------
# (br)/(bs)/(bt) — os censos de VOCABULARIO (v1.154.0)
# ---------------------------------------------------------------------------
# A classe C2 ("campo declarado fora do vocabulario fechado do extrator")
# reincidiu SEIS vezes entre v1.107.0 e v1.153.0 — a ultima DENTRO da release
# que a generalizava — e a unica guarda era um comentario. Estes tres censos
# sao o comentario virando executor, no molde do (bp): duas coisas
# ESTRUTURADAS (chamadas reais colhidas por AST x blocos declarados nos
# schemas), isencao com razao E vigencia, e anti-vacuidade que separa "nada a
# acusar" de "nao enxerguei o universo".

# As familias que o (br) EXIGE ver no harvest por AST. Se a colheita quebrar,
# sao estas que somem primeiro — um piso nominal e mais forte que um numero,
# porque nao ha como satisfaze-lo por acidente.
_BR_MUST_HAVE_FAMILIES = frozenset({
    "sources", "consumers", "manual_edges", "touches",
    "transversal_decisions", "findings_returned", "empirical",
    "inapplicable_areas",
})


def list_of_maps_families(fonte=None):
    """(br) — as familias que o motor extrai, colhidas por AST (v1.154.0).

    Varre as chamadas reais de `_list_of_maps(<x>, "familia")` e
    `_anchor_to_in_items(<x>, "familia")` no proprio fonte — o mesmo metodo do
    (bp): o censo compara o que o codigo FAZ, nao o que uma lista a mao diz
    que ele faz. Chamadas do self-test entram no harvest por desenho: um probe
    sobre familia sintetica entra no denominador e sai vazio do lado do
    schema — inofensivo por construcao, e mais simples que uma isencao de
    sitio que apodrece.
    """
    import ast as _ast
    caminho = os.path.abspath(__file__)
    texto = fonte if fonte is not None else _read_file(caminho)
    try:
        arvore = _ast.parse(texto or "")
    except SyntaxError:
        return set()
    fams = set()
    for no in _ast.walk(arvore):
        if not isinstance(no, _ast.Call):
            continue
        nome = getattr(no.func, "id", None) or getattr(no.func, "attr", None)
        if nome not in ("_list_of_maps", "_anchor_to_in_items"):
            continue
        if len(no.args) >= 2 and isinstance(no.args[1], _ast.Constant) \
                and isinstance(no.args[1].value, str):
            fams.add(no.args[1].value)
    return fams


def _yaml_blocks_of(texto):
    """Blocos ```yaml + frontmatter de um `.md` (mesmo recorte do vocabulario
    de topo derivado, v1.143.0)."""
    blocos = re.findall(r"```ya?ml\n(.*?)```", texto, re.S)
    m = re.match(r"^---\s*\n(.*?)\n---", texto, re.S)
    if m:
        blocos.append(m.group(1))
    return blocos


def declared_list_subkeys(plugin_root=None, fams=None):
    """(br) — sub-chaves de ITEM declaradas nos schemas, por familia extraida.

    Para cada familia que o motor le (AST), varre `schemas/` + `templates/` +
    `_core/` procurando o bloco `familia:` em qualquer indentacao e colhe as
    chaves dos itens — em QUALQUER profundidade, que e exatamente o que o
    parser achatador de `_list_of_maps` enxerga. Devolve
    `{familia: {subchave: "arquivo:linha da 1a ocorrencia"}}`.
    """
    raiz = plugin_root or os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))
    familias = fams if fams is not None else list_of_maps_families()
    out = {}
    key_re = re.compile(r"^(\s*)(?:-\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*:")
    for sub in ("schemas", "templates", "_core"):
        base = os.path.join(raiz, sub)
        for dirpath, _dirs, files in os.walk(base):
            for fn in sorted(files):
                if not fn.endswith(".md"):
                    continue
                caminho = os.path.join(dirpath, fn)
                texto = _read_file(caminho)
                if not texto:
                    continue
                rel = os.path.relpath(caminho, raiz)
                for blk in _yaml_blocks_of(texto):
                    linhas = blk.splitlines()
                    i = 0
                    while i < len(linhas):
                        line = linhas[i]
                        # `familia:` pode carregar comentario de linha — o
                        # schema anota quase tudo assim, e exigi-la "limpa"
                        # cegou a 1a rodada deste proprio censo para 6 familias.
                        m = re.match(
                            r"^(\s*)([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(#.*)?$",
                            line)
                        if not (m and m.group(2) in familias):
                            i += 1
                            continue
                        fam, base_ind = m.group(2), len(m.group(1))
                        j = i + 1
                        while j < len(linhas):
                            l2 = linhas[j]
                            if not l2.strip():
                                j += 1
                                continue
                            if l2.lstrip().startswith("#"):
                                j += 1
                                continue
                            ind2 = len(l2) - len(l2.lstrip())
                            if ind2 <= base_ind:
                                break
                            km = key_re.match(l2)
                            if km:
                                sk = km.group(2)
                                out.setdefault(fam, {}).setdefault(
                                    sk, f"{rel}:{j + 1}")
                            j += 1
                        i = j
        # (uma familia declarada e sem item nao entra — nada a censar)
    return out


def list_subkeys_census(plugin_root=None):
    """(br) — o censo: declarado nos schemas x registrado no vocabulario.

    Devolve `(faltantes, isentos_stale, familias, pares)`:
      - `faltantes`: [(familia, subchave, evidencia)] declarados e nem
        registrados nem isentos — a sub-chave que o motor DESCARTA EM SILENCIO;
      - `isentos_stale`: [(familia, subchave)] isencao cujo alvo sumiu dos
        schemas (vigencia, molde do (bo) — isencao que ninguem poda e o
        esconderijo da proxima regressao);
      - `familias`/`pares`: o universo visto, para a anti-vacuidade.
    """
    fams = list_of_maps_families()
    declarados = declared_list_subkeys(plugin_root, fams=fams)
    known = set(_LIST_ITEM_KNOWN_KEYS)
    isentos = {(f, k) for f, k, _r in _LIST_SUBKEY_EXEMPT}
    # v1.157.0 — o coringa de FAMILIA: `(familia, "*")` isenta toda sub-chave
    # nao-registrada daquela familia. Existe para a familia homonima
    # multi-schema (`entries`), onde isentar ~60 chaves uma a uma seria uma
    # lista que apodrece em bloco. A vigencia do coringa e a existencia da
    # PROPRIA familia no lado declarado.
    coringa = {f for f, k in isentos if k == "*"}
    faltantes = sorted(
        (f, k, ev) for f, chaves in declarados.items()
        for k, ev in chaves.items()
        if k not in known and (f, k) not in isentos and f not in coringa)
    isentos_stale = sorted(
        (f, k) for f, k in isentos
        if (k != "*" and k not in (declarados.get(f) or {}))
        or (k == "*" and f not in declarados))
    pares = sum(len(v) for v in declarados.values())
    return faltantes, isentos_stale, sorted(declarados), pares


def anchor_to_parent_blocks(plugin_root=None):
    """(bs) — os blocos-pai de TODO `anchor_to` declarado nos schemas.

    `anchor_to` e convencao estrutural reservada do plugin: "estes paths viram
    arestas". Um bloco novo que a adote sem emissor no motor e o R1 da
    v1.144.0 renascendo — o guarda resolve o ancestral de NIVEL ZERO de cada
    ocorrencia e exige que ele esteja em `_ANCHOR_TO_BLOCKS`. Devolve
    `{bloco_pai: "arquivo:linha da 1a ocorrencia"}`.
    """
    raiz = plugin_root or os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))
    out = {}
    for sub in ("schemas", "templates"):
        base = os.path.join(raiz, sub)
        for dirpath, _dirs, files in os.walk(base):
            for fn in sorted(files):
                if not fn.endswith(".md"):
                    continue
                caminho = os.path.join(dirpath, fn)
                texto = _read_file(caminho)
                if not texto:
                    continue
                rel = os.path.relpath(caminho, raiz)
                for blk in _yaml_blocks_of(texto):
                    pilha = []  # [(indent_efetivo, chave)]
                    for n, line in enumerate(blk.splitlines(), 1):
                        if not line.strip() or line.lstrip().startswith("#"):
                            continue
                        m = re.match(
                            r"^(\s*)(-\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*:",
                            line)
                        if not m:
                            continue
                        ind = len(m.group(1)) + (2 if m.group(2) else 0)
                        chave = m.group(3)
                        while pilha and pilha[-1][0] >= ind:
                            pilha.pop()
                        if chave == "anchor_to":
                            topo = pilha[0][1] if pilha else "(top-level)"
                            out.setdefault(topo, f"{rel}:{n}")
                        pilha.append((ind, chave))
        # `_core/` fica FORA por decisao declarada: protocolos citam exemplos
        # de forma; a superficie de DECLARACAO de artefato e schemas/templates.
    return out


def anchor_to_blocks_census(plugin_root=None):
    """(bs) — pais de `anchor_to` fora do roster com leitor. -> (foras, N)."""
    pais = anchor_to_parent_blocks(plugin_root)
    foras = sorted((p, ev) for p, ev in pais.items()
                   if p not in _ANCHOR_TO_BLOCKS)
    return foras, len(pais)


def anchor_ref_family_parity(plugin_root=None):
    """(bt) — as familias de `anchor_refs` nos TRES catalogos (v1.154.0).

    O comentario do `delivery-cut-schema` denuncia desde a v1.110.0: *"nenhum
    verificador compara dois schemas irmaos entre si"* — e a familia ja
    divergiu (18 de 18 ancoras perdidas por indentacao; 10 vs 13 vs 12 na
    prosa). Este e o verificador, no recorte que ja doeu: slice-spec x
    delivery-cut x `ANCHOR_REF_FAMILIES` do motor.
    """
    raiz = plugin_root or os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))

    def _fams_de(rel_schema):
        texto = _read_file(os.path.join(raiz, rel_schema)) or ""
        achadas = set()
        for blk in _yaml_blocks_of(texto):
            linhas = blk.splitlines()
            for i, line in enumerate(linhas):
                m = re.match(r"^(\s*)anchor_refs\s*:\s*$", line)
                if not m:
                    continue
                base_ind = len(m.group(1))
                for l2 in linhas[i + 1:]:
                    if not l2.strip() or l2.lstrip().startswith("#"):
                        continue
                    ind2 = len(l2) - len(l2.lstrip())
                    if ind2 <= base_ind:
                        break
                    km = re.match(
                        r"^\s*([a-z_]+_refs)\s*:", l2)
                    if km and ind2 == base_ind + 2:
                        achadas.add(km.group(1))
        return achadas

    motor = set(ANCHOR_REF_FAMILIES)
    fatia = _fams_de(os.path.join("schemas", "sdd", "slice-spec-schema.md"))
    corte = _fams_de(os.path.join("schemas", "sdd", "delivery-cut-schema.md"))
    divergencias = []
    for nome, lado in (("slice-spec", fatia), ("delivery-cut", corte)):
        so_la = sorted(lado - motor)
        so_ca = sorted(motor - lado)
        if so_la:
            divergencias.append(f"{nome} declara sem contraparte no motor: "
                                f"{so_la}")
        if so_ca:
            divergencias.append(f"motor emite sem declaracao no {nome}: "
                                f"{so_ca}")
    return {"motor": motor, "slice": fatia, "cut": corte,
            "divergencias": divergencias}


_REVERSE_OWNER_ENUM = frozenset({
    "projection_block", "skill_query", "agent_step",
    "reverse_index_traversal", "declared_latent",
})


def reverse_question_owners(plugin_root=None):
    """(bw) v1.159.0 — a tabela `reverse_question_owner` do edge-schema.

    Devolve `{tipo: (owner, razao)}`. O (bp) fechou o lado do emissor; esta
    tabela fecha o do CONSUMIDOR — write-only vira estado DECLARADO, nunca
    silencio. Censo catalogo x catalogo (molde (bj)): chaves == EDGE_TYPES,
    owner no enum, `declared_latent` com razao nao-vazia.
    """
    raiz = plugin_root or os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))
    texto = _read_file(os.path.join(
        raiz, "schemas", "_graph", "edge-schema.md")) or ""
    marca = "## O dono da pergunta reversa"
    if marca not in texto:
        return {}
    bloco = texto[texto.index(marca):]
    corte = bloco.find("\n## ", 10)
    if corte > 0:
        bloco = bloco[:corte]
    out = {}
    for linha in bloco.splitlines():
        m = re.match(r"^\|\s*`([a-z_]+)`\s*\|\s*`([a-z_]+)`\s*\|(.*)\|",
                     linha)
        if m and m.group(1) != "EdgeType":
            out[m.group(1)] = (m.group(2), m.group(3).strip())
    return out


def sort_warnings(warnings):
    """Anota a severidade que faltar e ordena por gravidade (v1.95.0).

    O tipo ja vivia como prefixo da string (`"{tipo}: {mensagem}"`); a
    severidade sai da tabela canonica acima.

    v1.120.0 — o rebaixamento deixou de ser SILENCIOSO. Ate a v1.119.0 uma
    classe fora da tabela virava `medium` sem rastro, e como a tabela conhecia
    7 das 21 classes emitidas, o caminho default era o caminho comum: catorze
    detectores reais entregavam a sua severidade a um `.get()`. Agora a classe
    desconhecida continua saindo (nunca some, nunca e promovida sem
    declaracao) **e acompanha um meta-aviso `warning_class_undeclared`**, para
    que a lacuna da tabela apareca no mesmo relatorio em que ela custa.
    """
    out = []
    faltantes = []
    for w in warnings or []:
        w = dict(w)
        if not w.get("severity"):
            tipo = str(w.get("warning", "")).split(":", 1)[0].strip()
            if tipo and tipo not in WARNING_SEVERITY:
                faltantes.append(tipo)
            w["severity"] = WARNING_SEVERITY.get(tipo, "medium")
        out.append(w)
    for tipo in sorted(set(faltantes)):
        out.append({
            "path": "_graph/brain.db",
            "severity": WARNING_SEVERITY["warning_class_undeclared"],
            "warning": (f"warning_class_undeclared: a classe `{tipo}` e "
                        "emitida pelo motor e nao tem entrada em "
                        "`WARNING_SEVERITY`. Ela saiu como `medium` por "
                        "default — que e a severidade de quem nao foi "
                        "classificado, nao a de quem foi avaliado.")})
    out.sort(key=lambda x: (_SEV_ORDER.get(x.get("severity"), 1),
                            str(x.get("path") or ""),
                            str(x.get("warning") or "")))
    return out


def substrate_ceiling_report(sizes_by_path, fm_by_path, brain_root):
    """Aviso PREVENTIVO de aproximacao do teto de 50 kB (v1.91.0).

    O P19 declara um teto duro e a gramatica de fragmentacao que o remedia,
    mas nada media a distancia ate ele. A colisao acontecia sempre **no meio
    de outra operacao** — a operacao que acrescenta o conteudo que estoura o
    limite —, que e o pior momento possivel para reestruturar substrato: o
    operador precisa decidir eixo de split, criar N partes, reescrever N
    frontmatters e N banners, tudo enquanto o trabalho que motivou a escrita
    fica em suspenso.

    Duas faixas, porque as duas populacoes crescem de forma diferente:

      * substrato comum: avisa a **80%** — ainda ha folga para uma escrita
        grande antes de reestruturar;
      * `growth: append_only` declarado (o log de iteracoes e qualquer
        apendice que so acumula): avisa a **70%**, porque para ele o
        crescimento nao e eventual, e a regra — e a remediacao correta nao e
        fragmentar (as entradas antigas sao frias; nao formam conjunto coeso),
        e sim EXTERNALIZAR via `iteration_log_path`.

    Report-only: o aviso nao entra no filtro `malformed` e nao fecha portao
    nenhum. Ele existe para que a reestruturacao seja agendavel.
    """
    out = []
    for rel, nbytes in sorted(sizes_by_path.items()):
        fm = fm_by_path.get(rel) or {}
        # v1.104.0 — `task` e `qa-report` sao ISENTOS do aviso de teto.
        #
        # O P19 exige um EIXO de fragmentacao, e estes dois tipos **nao
        # declaram nenhum** — nao por omissao: eles nao tem eixo. Uma task e
        # uma unidade atomica de trabalho, e a identidade dela **e o path**:
        # fragmenta-la quebra toda aresta `covers`/`tested_by` que aponta para
        # ela. Para a task, o conselho do aviso e **destrutivo**.
        #
        # Medido nas duas direcoes:
        #   * uma task de **45.769 bytes (91% do teto)** COMO AUTORADA pelo
        #     `/task` — o gerador produz naturalmente artefatos desse tamanho,
        #     entao o aviso dispara no fluxo normal, sem que nada esteja errado;
        #   * **~15 edicoes comprimindo PROSA** de um `qa-report` para passar
        #     abaixo do gatilho. *O hook otimizou contra a qualidade do
        #     relatorio* — o texto que explicava por que um teste era
        #     inconclusivo foi o primeiro a sair, porque e o mais facil de
        #     encurtar.
        #
        # A isencao e do AVISO, nao do teto: se um destes tipos estourar 50 kB
        # de fato, o problema e de decomposicao (a task e grande demais, ou o
        # relatorio cobre ciclos demais) e aparece por outra via.
        # v1.118.0 — a isencao COMPLETA: cinco kinds, em DUAS rotas.
        #
        # A v1.107.0 isentou `task` e `qa-report` porque o aviso de teto os
        # empurrava contra a propria qualidade — encurtar o relatorio e o
        # caminho mais facil, e o texto que explica POR QUE um teste foi
        # inconclusivo e o primeiro a sair. A mesma pressao vale, com a mesma
        # forca, para os tres que ficaram de fora:
        #
        #   `impl-review-report` — `correction_items[]` e o que o executor le;
        #     encurta-lo devolve a task com instrucao ambigua.
        #   `eval-report`        — `known_blind_spot` e `eval_design[]` sao o
        #     que impede a ausencia de achado de ser lida como ausencia de
        #     problema.
        #   `spec-review`        — o `detail` de um achado e o que permite
        #     corrigi-lo na spec em vez de reabri-lo na implementacao.
        #
        # E a isencao passa a valer nas DUAS rotas de leitura do tipo:
        # `type`/`kind` no frontmatter **e** o prefixo canonico do `id`. Um
        # artefato cujo `type` nao foi preenchido — que e o caso comum em
        # relatorio gerado sob pressa — nao herdava isencao nenhuma.
        #
        # A isencao continua sendo do AVISO, nunca do teto: estourar 50 kB de
        # fato e problema de decomposicao e aparece por outra via.
        _kind = str(fm.get("type") or fm.get("kind") or "").strip()
        _id = str(fm.get("id") or "").strip()
        _ISENTOS = ("task", "qa-report", "qa_report", "impl-review-report",
                    "impl_review_report", "eval-report", "eval_report",
                    "spec-review", "spec_review")
        _ISENTOS_ID = ("task-", "qa-run-", "impl-review-", "eval-run-",
                       "spec-review-")
        if _kind in _ISENTOS or any(_id.startswith(px) for px in _ISENTOS_ID):
            continue
        append_only = str(fm.get("growth", "")).strip() == "append_only"
        ratio = (CEILING_WARN_RATIO_APPEND_ONLY if append_only
                 else CEILING_WARN_RATIO)
        limiar = int(SUBSTRATE_CEILING_BYTES * ratio)
        if nbytes < limiar:
            continue
        pct = round(100.0 * nbytes / SUBSTRATE_CEILING_BYTES)
        if append_only:
            log_path = fm.get("iteration_log_path")
            if log_path in (None, "", "null"):
                cura = ("declare `iteration_log_path` e externalize o apendice "
                        "append-only para `{log}/NN-{faixa-de-versao}.md` — ele "
                        "NAO e parte do conjunto coeso (nao entra em `parts[]`, "
                        "`total_parts` nem `must_read_together_with[]`)")
            else:
                cura = ("rotacione o apendice: abra a proxima faixa sob `"
                        + str(log_path) + "` e deixe no vivo apenas o ponteiro")
        else:
            cura = ("prefira **parte irma** no mesmo conjunto (preserva todos "
                    "os caminhos existentes); fragmentacao recursiva so quando "
                    "o argumento semantico a exigir, porque ela invalida toda "
                    "ancora que aponta para dentro da parte")
        out.append({"path": rel,
                    "warning": ("substrate_ceiling_approaching: " + str(nbytes)
                                + " bytes = " + str(pct) + "% do teto de "
                                + str(SUBSTRATE_CEILING_BYTES)
                                + (" (faixa append_only: avisa a 70%)"
                                   if append_only else "")
                                + ". Remediacao: " + cura + ".")})
    # metadata.yaml nao e `.md` (excecao do P15) e por isso escapava do teto —
    # mas e lido por PRATICAMENTE TODO agente write-enabled para resolver a
    # track ativa, entao o custo de deixa-lo crescer e pago em toda invocacao.
    # O eixo e o mesmo: o indice fica, a historia vai para artefato proprio.
    if brain_root:
        meta = os.path.join(brain_root, "metadata.yaml")
        try:
            n = os.path.getsize(meta)
        except OSError:
            n = 0
        if n >= int(SUBSTRATE_CEILING_BYTES * CEILING_WARN_RATIO):
            out.append({"path": "metadata.yaml",
                        "warning": ("substrate_ceiling_approaching: " + str(n)
                                    + " bytes. `metadata.yaml` e lido por todo "
                                      "agente write-enabled para resolver a "
                                      "track ativa; historico que so cresce "
                                      "(ex.: `plugin_version_history`) sai para "
                                      "artefato proprio e deixa no lastro "
                                      "apenas a entrada corrente.")})
    return out


def cohesive_set_assertions(cohesive_sets, fragments, fm_by_path,
                            files_index, body_by_path, brain_slug):
    """Integridade estrutural dos conjuntos coesos (v1.85.0).

    `broken: 0` e o sinal que o operador usa para dizer "o grafo esta sao", e
    ele NAO cobria a estrutura mais fragil do substrato — justamente a que
    nasce por fragmentacao de emergencia, no meio de outra operacao, sob
    pressao. Um conjunto mal formado tem consequencia nomeada pelo proprio
    plugin (`partial_substrate_read`): uma capacidade a jusante le N-1 partes e
    decide sobre evidencia parcial sem nunca saber que faltou uma.

    Cinco asserções, todas comparacoes de conjunto sobre dados ja em memoria:
      (i)   `parts[]` <-> arquivos do diretorio do split, NOS DOIS SENTIDOS;
      (ii)  `total_parts` DECLARADO no indice == numero de partes;
      (iii) `must_read_together_with[]` == irmas menos ela propria;
      (iv)  `parent` resolve para um indice que lista o fragmento;
      (v)   o BANNER em prosa == o frontmatter.
    """
    out = []

    def _w(path, msg):
        return {"path": path, "severity": "high",
                "warning": "cohesive_set_malformed: " + msg}

    by_part, parents = {}, {}
    for cs in cohesive_sets:
        parents[cs["parent"]] = cs
        for p in cs["parts"]:
            by_part[normalize_path_anchor(p, brain_slug)[0]] = cs
    for cs in cohesive_sets:
        norm_parts = [normalize_path_anchor(p, brain_slug)[0]
                      for p in cs["parts"]]
        for p in norm_parts:
            if p not in files_index:
                out.append(_w(cs["parent"],
                              f"`parts[]` aponta `{p}`, que nao existe"))
        parent = cs["parent"]
        split_dir = (parent[:-3] if parent.endswith(".md") else parent) + "/"
        # v1.95.0 — o APENDICE EXTERNALIZADO nao e um fragmento omitido.
        #
        # A regra acima esta certa para fragmentos. Mas a v1.91.0 reconheceu
        # `iteration_log_path` como padrao legitimo — o apendice append-only
        # externalizado, que por convencao mora dentro do diretorio do conjunto
        # e que a propria release declara FORA dele ("`total_parts` segue N e
        # `parts[]` nao o inclui"). O motor ja LIA o campo (o detector de teto o
        # usa para escolher a faixa de 70%) e este detector nao o consultava.
        #
        # Medido: quatro avisos por rodada — o log e seus arquivos frios —
        # sobre uma exclusao declarada em TRES lugares (o campo, o comentario
        # do frontmatter do indice e a prosa do proprio apendice). E as duas
        # saidas disponiveis eram ambas erradas: incluir em `parts[]` afirmaria
        # que ler o changelog e pre-condicao para entender o produto; mover
        # para fora quebraria o ponteiro que a v1.91.0 acabou de reconhecer.
        # v1.108.0 — o ponteiro do apendice e lido do INDICE **e das PARTES**,
        # e a isencao fecha sobre o CONJUNTO COESO do alvo.
        #
        # Duas correcoes, e as duas vieram de medir o proprio plugin:
        #
        # (1) O campo era lido so do indice (`fm_by_path.get(parent)`). Na
        #     unica materializacao canonica deste padrao dentro do plugin, ele
        #     esta declarado numa **PARTE** — e o indice nao o tem. A isencao
        #     da v1.95.0 era **inerte exatamente no layout que ela existe para
        #     cobrir**.
        #
        # (2) A isencao era um teste de string sobre UM caminho (igualdade +
        #     prefixo de diretorio). Quando o apendice CRESCE e o P19 o
        #     fragmenta — que e a operacao que o proprio plugin manda fazer —,
        #     o ponteiro passa a apontar para o indice do apendice, e os
        #     fragmentos dele deixam de casar o prefixo: **3 `high`
        #     permanentes**, um por fragmento. Apontar para o diretorio quebra
        #     do outro lado, acusando o indice.
        #
        # A regra geral: **toda isencao por ponteiro precisa declarar se vale
        # para o ALVO ou para a SUBARVORE do alvo — e o default seguro e a
        # subarvore, porque a fragmentacao e uma operacao do proprio plugin.**
        _ptr = (fm_by_path.get(parent) or {}).get("iteration_log_path")
        if not _ptr:
            for _pp in norm_parts:
                _ptr = (fm_by_path.get(_pp) or {}).get("iteration_log_path")
                if _ptr:
                    break
        _apendice = str(_ptr or "").strip().strip('"').strip("'")
        _apendice = normalize_path_anchor(_apendice, brain_slug)[0] if (
            _apendice and _apendice.lower() not in ("null", "~", "none")) else None
        # o FECHO: se o alvo isentado e ele proprio indice de um conjunto
        # coeso, as partes dele herdam a isencao. Sem isso, isentar o apendice
        # e acusar os fragmentos dele e a mesma contradicao com outro nome.
        _isentos = set()
        if _apendice:
            _isentos.add(_apendice)
            _base = _apendice[:-3] if _apendice.endswith(".md") else _apendice
            _isentos.add(_base)
            for _cs2 in cohesive_sets:
                _p2 = normalize_path_anchor(_cs2["parent"], brain_slug)[0]
                if _p2 in (_apendice, _base):
                    for _pt in _cs2["parts"]:
                        _isentos.add(
                            normalize_path_anchor(_pt, brain_slug)[0])
        for rel in files_index:
            if (rel.startswith(split_dir) and rel.endswith(".md")
                    and rel not in norm_parts):
                if _apendice and (
                        rel in _isentos
                        or rel == _apendice
                        or rel.startswith(_apendice.rstrip("/") + "/")
                        or rel.startswith(
                            (_apendice[:-3] if _apendice.endswith(".md")
                             else _apendice).rstrip("/") + "/")):
                    continue      # apendice DECLARADO — exclusao, nao omissao
                out.append(_w(parent,
                              f"`{rel}` vive no diretorio do split e esta FORA "
                              "de `parts[]` — leitura parcial silenciosa"))
        tp = (fm_by_path.get(parent) or {}).get("total_parts")
        if tp is not None and str(tp) != str(len(norm_parts)):
            out.append(_w(parent, f"`total_parts: {tp}` != {len(norm_parts)} "
                                  "entradas em `parts[]`"))
    for path, fm in fragments.items():
        cs = by_part.get(path)
        if cs is None:
            declared = normalize_path_anchor(
                str(fm.get("parent") or ""), brain_slug)[0]
            causa = ("`parent` ausente" if not declared
                     else f"`parent: {declared}` nao e um indice que liste "
                          "este fragmento")
            out.append(_w(path, causa + " — o fragmento nao pertence a "
                                "conjunto nenhum, e nada o cobrava"))
            continue
        declared_parent = normalize_path_anchor(
            str(fm.get("parent") or ""), brain_slug)[0]
        if declared_parent and declared_parent != cs["parent"]:
            out.append(_w(path, f"`parent: {declared_parent}` diverge do "
                                f"indice que lista este fragmento "
                                f"(`{cs['parent']}`) — duas verdades sobre a "
                                "que conjunto ele pertence"))
        expected = sorted(normalize_path_anchor(x, brain_slug)[0]
                          for x in cs["parts"] if x != path)
        current = sorted(normalize_path_anchor(x, brain_slug)[0]
                         for x in (fm.get("must_read_together_with") or []))
        if current != expected:
            out.append(_w(path, "`must_read_together_with[]` diverge das irmas "
                                "do conjunto (cura proposta em "
                                "`gate.cohesive_set_autofix`)"))
        b_idx, b_sisters = _parse_fragment_banner(body_by_path.get(path, ""))
        if b_idx is None:
            out.append(_w(path, "banner de fragmento ausente ou fora do "
                                "formato fixo do protocolo — e a unica lista "
                                "que um humano le"))
            continue
        if normalize_path_anchor(b_idx, brain_slug)[0] != cs["parent"]:
            out.append(_w(path, f"banner declara indice `{b_idx}`, e o "
                                f"conjunto e `{cs['parent']}`"))
        b_norm = sorted(normalize_path_anchor(s, brain_slug)[0]
                        for s in b_sisters)
        if b_norm != expected:
            out.append(_w(path, "as irmas do BANNER divergem de "
                                "`must_read_together_with[]` — o texto que o "
                                "humano le e o campo que a maquina le dizem "
                                "coisas diferentes"))
    return out


def cohesive_autofix_proposals(fragments, cohesive_sets):
    """Propoe (NAO aplica) correcoes de frontmatter dos fragmentos P19.

    fragments: {path: fm}. Devolve lista de {target, field, before, after}.
    O agente brain-map aplica apos o human-gate ("no reverse writes").
    """
    proposals = []
    by_part = {}
    for cs in cohesive_sets:
        for p in cs["parts"]:
            by_part[p] = cs
    for path, fm in fragments.items():
        cs = by_part.get(path)
        if not cs:
            continue
        expected_siblings = sorted(x for x in cs["parts"] if x != path)
        current = sorted(fm.get("must_read_together_with") or [])
        if current != expected_siblings:
            proposals.append({
                "target": path, "field": "must_read_together_with",
                "before": current, "after": expected_siblings,
                "severity": "notice"})
        if fm.get("parent") and fm["parent"] != cs["parent"]:
            proposals.append({"target": path, "field": "parent",
                              "before": fm["parent"], "after": cs["parent"],
                              "severity": "notice"})
        tp = fm.get("total_parts")
        if tp is not None and str(tp) != str(cs["total_parts"]):
            proposals.append({"target": path, "field": "total_parts",
                              "before": tp, "after": cs["total_parts"],
                              "severity": "notice"})
        if fm.get("cohesive_set_id") and \
                fm["cohesive_set_id"] != cs["cohesive_set_id"]:
            proposals.append({"target": path, "field": "cohesive_set_id",
                              "before": fm["cohesive_set_id"],
                              "after": cs["cohesive_set_id"],
                              "severity": "notice"})
    return proposals


# ---------------------------------------------------------------------------
# SECTION-ANCHOR DRIFT — cura determinística (v1.67.0)
# ---------------------------------------------------------------------------
SECTION_HEAL_MIN_CONFIDENCE = 0.80   # similaridade mínima p/ auto-proposta
SECTION_HEAL_TIE_MARGIN = 0.05       # margem mínima do vencedor sobre o 2º


def _bounded_levenshtein(a, b, max_dist):
    """Distância de edição com early-exit (stdlib puro). Devolve max_dist+1
    assim que a linha inteira ultrapassa o teto — evita custo em pares
    distantes."""
    la, lb = len(a), len(b)
    if abs(la - lb) > max_dist:
        return max_dist + 1
    prev = list(range(lb + 1))
    for i in range(1, la + 1):
        cur = [i] + [0] * lb
        row_min = i
        ai = a[i - 1]
        for j in range(1, lb + 1):
            cost = 0 if ai == b[j - 1] else 1
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + cost)
            if cur[j] < row_min:
                row_min = cur[j]
        if row_min > max_dist:
            return max_dist + 1
        prev = cur
    return prev[lb]


def _slug_similarity(a, b):
    """Similaridade 0.0..1.0 entre dois slugs de seção. Combina distância de
    edição normalizada com contenção de tokens via max(), de modo que reword
    pequeno (edit alto) E drop/add de um qualificador (contenção alta — o padrão
    típico de rename de heading) sejam ambos reconhecidos, sem casar slugs sem
    relação."""
    if a == b:
        return 1.0
    at = [t for t in a.split("-") if t]
    bt = [t for t in b.split("-") if t]
    if not at or not bt:
        return 0.0
    sa, sb = set(at), set(bt)
    containment = len(sa & sb) / min(len(sa), len(sb))
    maxlen = max(len(a), len(b)) or 1
    dist = _bounded_levenshtein(a, b, maxlen)
    edit_sim = 1.0 - dist / maxlen
    return max(edit_sim, 0.4 * edit_sim + 0.6 * containment)


def _pick_section_winner(cands):
    """cands: lista (sim, *payload) ordenada desc. Devolve (vencedor|None,
    motivo_ambiguidade|None). Vencedor = candidato único, ou o topo com margem
    >= SECTION_HEAL_TIE_MARGIN sobre o segundo (evita retarget de empate)."""
    if not cands:
        return None, "nenhum candidato >= limiar"
    if len(cands) == 1:
        return cands[0], None
    if cands[0][0] - cands[1][0] >= SECTION_HEAL_TIE_MARGIN:
        return cands[0], None
    return None, "candidatos empatados >= limiar"


def section_anchor_autofix_proposals(edges, body_by_path, cohesive_sets):
    """Propõe (NÃO aplica) o re-apontamento de âncoras de seção quebradas por
    SECTION-ANCHOR DRIFT — heading renomeado (mesmo arquivo) OU fragmentação P19
    (a seção migrou para um sub-fragmento). Espelha cohesive_autofix_proposals:
    o agente brain-map aplica após o human-gate por correção ("no reverse
    writes"). Determinístico e stdlib.

    edges: edges resolvidos (com broken_cause). body_by_path: {path: body}.
    cohesive_sets: [{parent, parts[], ...}]. A candidatura usa SÓ os slugs de
    heading (fm_text=None) — block-ids sintéticos de spec ficam de fora.
    Devolve (proposals[], ambiguous[])."""
    parents = {cs["parent"]: cs for cs in cohesive_sets}
    _cache = {}

    def headings(path):
        if path not in _cache:
            _cache[path] = build_section_index(body_by_path.get(path, ""),
                                               fm_text=None)   # (slugs, dups)
        return _cache[path]

    def fuzzy(old_slug, path):
        slugs, dups = headings(path)
        out = []
        for cand in slugs:
            if cand in dups:            # §10.5 duplicate slug -> ambíguo
                continue
            sim = _slug_similarity(old_slug, cand)
            if sim >= SECTION_HEAL_MIN_CONFIDENCE:
                out.append((sim, cand))
        out.sort(key=lambda x: (-x[0], x[1]))
        return out

    proposals, ambiguous = [], []
    for e in edges:
        if e.get("status") != "broken" \
                or e.get("broken_cause") != "section_not_found":
            continue
        old_slug = (e.get("target_section") or "").lstrip("#")
        if not old_slug:
            continue
        to_path = e["to"]
        base = {"from": e["from"], "to": to_path, "edge_id": e["id"],
                "old_target_section": "#" + old_slug,
                "type": e.get("type"),
                "discovery_kind": e.get("discovery_kind")}

        if to_path in parents:
            # --- fragmentação: a seção pode ter migrado para uma parte ---
            cs = parents[to_path]
            exact = [p for p in cs["parts"] if old_slug in headings(p)[0]]
            if len(exact) == 1:
                proposals.append({**base, "kind": "fragmented",
                                  "new_to": exact[0],
                                  "new_target_section": "#" + old_slug,
                                  "confidence": 1.0,
                                  "evidence": {
                                      "reason": "slug migrou verbatim para o sub-fragmento",
                                      "part": exact[0]}})
                continue
            if len(exact) > 1:
                ambiguous.append({**base, "kind": "fragmented",
                                  "reason": "slug presente em múltiplas partes",
                                  "candidates": exact})
                continue
            # fuzzy contra as partes E os headings remanescentes do índice-pai
            cands = []
            for p in cs["parts"]:
                for sim, cand in fuzzy(old_slug, p):
                    cands.append((sim, p, cand))
            for sim, cand in fuzzy(old_slug, to_path):
                cands.append((sim, to_path, cand))
            cands.sort(key=lambda x: (-x[0], x[1], x[2]))
            winner, why = _pick_section_winner(cands)
            if winner:
                sim, p, cand = winner
                proposals.append({
                    **base, "kind": "fragmented" if p != to_path else "renamed_heading",
                    "new_to": p, "new_target_section": "#" + cand,
                    "confidence": round(sim, 3),
                    "evidence": {"reason": "heading fuzzy-matched",
                                 "part": p, "matched_slug": cand}})
            else:
                ambiguous.append({**base, "kind": "fragmented", "reason": why,
                                  "candidates": [{"part": p, "slug": c,
                                                  "confidence": round(s, 3)}
                                                 for s, p, c in cands]})
            continue

        # --- rename de heading no mesmo arquivo ---
        cands = fuzzy(old_slug, to_path)
        winner, why = _pick_section_winner(cands)
        if winner:
            sim, cand = winner
            proposals.append({**base, "kind": "renamed_heading",
                              "new_to": to_path,
                              "new_target_section": "#" + cand,
                              "confidence": round(sim, 3),
                              "evidence": {"reason": "heading renomeado no mesmo arquivo",
                                           "matched_slug": cand}})
        else:
            ambiguous.append({**base, "kind": "renamed_heading", "reason": why,
                              "candidates": [{"slug": c, "confidence": round(s, 3)}
                                             for s, c in cands]})
    return proposals, ambiguous


# ===========================================================================
# A1 — core/ canonizado: descoberta + drift core<->briefing (version-based)
# ===========================================================================
def read_briefing_version_local(brain_root):
    """Le briefing.version de {brain_root}/briefing/briefing.md (stdlib, sem
    PyYAML). Replica a semantica de brain_reverse_link_hook.read_briefing_version.
    Devolve string ou None (degradacao graciosa — sem briefing/version)."""
    try:
        path = os.path.join(brain_root, "briefing", "briefing.md")
        with open(path, encoding="utf-8", errors="replace") as f:
            content = f.read()
    except OSError:
        return None
    m = re.match(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
    if not m:
        return None
    vm = re.search(r"(?m)^version\s*:\s*(.+)$", m.group(1))
    return _scalar(vm.group(1)) if vm else None


def read_branch_briefing_version_local(brain_root, branch_slug):
    """v1.69.0 (Canonize 360) — irma de read_briefing_version_local para a track
    de BRANCH: le `version` do frontmatter de
    {brain_root}/briefing/branches/{NNN}-{branch_slug}/branch-briefing.md.
    A pasta carrega o indice cronologico zero-padded, mas o branch_slug canonico
    NAO tem o prefixo numerico (_core/BRANCH_FOLDER_NAMING.md) — dai o glob
    `*-{slug}`. Mesma abordagem/regex de read_briefing_version_local (stdlib, sem
    PyYAML). Devolve string ou None quando ausente/ilegivel — o caller cai no
    fallback da versao do trunk (nunca excecao, nunca drift falso)."""
    if not brain_root or not branch_slug:
        return None
    pattern = os.path.join(os.path.abspath(brain_root), "briefing", "branches",
                           "*-" + glob.escape(str(branch_slug)),
                           "branch-briefing.md")
    for path in sorted(glob.glob(pattern)):
        try:
            with open(path, encoding="utf-8", errors="replace") as f:
                content = f.read()
        except OSError:
            continue
        m = re.match(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
        if not m:
            continue
        vm = re.search(r"(?m)^version\s*:\s*(.+)$", m.group(1))
        if vm:
            return _scalar(vm.group(1))
    return None


def branch_slug_from_anchor(anchor):
    """v1.69.0 — branch_slug canonico de UM anchor de pointed_from_anchors[], ou
    None quando o anchor e de trunk (ou malformado). Anchor de branch = prefixo
    `briefing/branches/{NNN}-{slug}/`; o slug canonico e o grupo 2 (SEM o
    prefixo numerico). Pura e total — nunca levanta excecao."""
    if not anchor:
        return None
    s = str(anchor).strip().strip('"').strip("'").replace("\\", "/")
    s = s.split("#", 1)[0]
    if s.startswith("./"):
        s = s[2:]
    while s.startswith("../"):
        s = s[3:]
    m = BRANCH_ANCHOR_PATTERN.match(s.lstrip("/"))
    return m.group(2) if m else None


def derive_track_from_anchors(anchors):
    """v1.69.0 (Canonize 360, _core/ACTIVE_TRACK_RESOLUTION.md#4.8.1) — deriva
    (track, branch_slug) de um pointed_from_anchors[]. O ARTEFATO `core/`
    permanece GLOBAL (nao track-scoped); o que se tornou track-aware e o
    APONTAMENTO — e a dimensao de track e DERIVADA do path do anchor, nunca um
    campo novo no header.

    Regras: sem anchors -> ("trunk", None); QUALQUER anchor sem o prefixo
    `briefing/branches/{NNN}-{slug}/` -> ("trunk", None); TODOS os anchors de
    branch do MESMO slug -> ("branch", slug); slugs MISTOS -> ("trunk", None)
    (trunk-dominante, pois o artefato e compartilhado). Pura e total — nunca
    levanta excecao com input malformado."""
    slugs, seen = set(), False
    for anchor in anchors or []:
        seen = True
        slug = branch_slug_from_anchor(anchor)
        if not slug:
            return ("trunk", None)
        slugs.add(slug)
    if not seen or len(slugs) != 1:
        return ("trunk", None)
    return ("branch", slugs.pop())


# --- pista do PROPRIO artefato (v1.71.0, Graph Integrity 360) --------------
# `branches/{NNN}-{slug}/` sob pasta de fase (_core/BRANCH_FOLDER_NAMING.md).
# Grupo 1 = indice cronologico zero-padded; grupo 2 = branch_slug CANONICO.
BRANCH_FOLDER_PATTERN = re.compile(r"^(\d+)-([^/]+)$")


def track_of_path(rel):
    """v1.71.0 (Graph Integrity 360) — deriva (track, branch_slug, legacy) do
    PROPRIO path do artefato, nunca da track ativa do metadata.

    Irma de `derive_track_from_anchors` (que deriva do anchor de um `core/`):
    aqui a pista sai do path do artefato do Brain. Ate v1.70.0 nodes e edges
    eram carimbados com a track ATIVA, o que numa sessao de branch marcava TODO
    artefato de trunk como `branch` (e vice-versa) — no-op silencioso do filtro
    `WHERE track=...` dos contadores e da regra de sombreamento branch x trunk.

    Regras: segmento `branches/{NNN}-{slug}/` sob pasta de fase ->
    ("branch", slug, False); segmento `branches/` SEM o prefixo `{NNN}-`
    (layout legado pre-v1.7.0) -> ("trunk", None, True) — o terceiro elemento
    pede UM aviso ao caller, em vez da degradacao silenciosa de ate v1.70.0;
    qualquer outro path -> ("trunk", None, False). Pura e total — nunca levanta
    excecao com input malformado."""
    if not rel:
        return ("trunk", None, False)
    s = str(rel).strip().strip('"').strip("'").replace("\\", "/").lstrip("/")
    parts = s.split("/")
    for i, seg in enumerate(parts[:-1]):
        if seg != "branches":
            continue
        if i and parts[i - 1] not in PHASE_PREFIXES:
            continue          # `branches/` fora de pasta de fase — nao e pista
        m = BRANCH_FOLDER_PATTERN.match(parts[i + 1])
        if m:
            return ("branch", m.group(2), False)
        return ("trunk", None, True)      # layout legado — trunk + aviso
    return ("trunk", None, False)


def trunk_twin_of_branch_path(rel):
    """v1.71.0 — path do gemeo de TRUNK de um artefato que vive numa pista de
    branch: remove o segmento `branches/{NNN}-{slug}/` (pista paralela esparsa,
    _core/ACTIVE_TRACK_RESOLUTION.md §5 — o que a branch nao tocou e lido do
    trunk). Devolve None quando o path nao e de branch. Pura e total."""
    if not rel:
        return None
    s = str(rel).strip().strip('"').strip("'").replace("\\", "/").lstrip("/")
    parts = s.split("/")
    for i, seg in enumerate(parts[:-1]):
        if seg != "branches":
            continue
        if i and parts[i - 1] not in PHASE_PREFIXES:
            continue
        if not BRANCH_FOLDER_PATTERN.match(parts[i + 1]):
            return None
        return "/".join(parts[:i] + parts[i + 2:]) or None
    return None


def parse_core_drift_thresholds(brain_root):
    """Override opcional de metadata.yaml#core_drift_thresholds (EIXO DE VERSAO
    apenas). Bloco/campos ausentes = defaults canonicos de
    _core/CORE_FOLDER_PROTOCOL.md#thresholds (info=1 patch, medium=1 minor,
    high=2+ minor, critical=1 major). O eixo de tempo (dias) NAO e lido aqui —
    e overlay de leitura do consumidor (a view v_core_drift ja o exclui)."""
    th = {"info_min_patch": 1, "medium_min_minor": 1,
          "high_min_minor": 2, "critical_min_major": 1,
          # v1.85.0 — tolerancia do `stamp_desync` (horas). Nao e eixo de
          # versao: e a distancia admitida entre o carimbo do header e o mtime
          # do arquivo antes de suspeitar de escrita fora do hook.
          "stamp_desync_hours": 48}
    try:
        with open(os.path.join(brain_root, "metadata.yaml"),
                  encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError:
        return th

    def _int(key):
        m = re.search(rf"(?m)^\s*{re.escape(key)}\s*:\s*(\d+)", text)
        return int(m.group(1)) if m else None
    over = {"info_min_patch": _int("semver_max_patches_behind"),
            "medium_min_minor": _int("semver_max_minor_behind"),
            "high_min_minor": _int("semver_min_minor_behind"),
            "critical_min_major": _int("semver_min_major_behind"),
            "stamp_desync_hours": _int("stamp_desync_hours")}
    for k, v in over.items():
        if v is not None:
            th[k] = v
    return th


def _iso_delta_hours(newer, older):
    """|newer - older| em horas, ou None quando algum carimbo e ilegivel.

    Ilegivel devolve None de proposito: nao-medido nao e dessincronizado (a
    mesma doutrina de `unverifiable` em `classify_unindexed_target`)."""
    from datetime import datetime
    try:
        a = datetime.fromisoformat(str(newer).replace("Z", "+00:00"))
        b = datetime.fromisoformat(str(older).replace("Z", "+00:00"))
    except (ValueError, TypeError):
        return None
    if (a.tzinfo is None) != (b.tzinfo is None):
        return None
    return abs((a - b).total_seconds()) / 3600.0


def _parse_semver(s):
    """(major, minor, patch) de 'MAJOR.MINOR.PATCH' (aceita prefixo v). None se
    nao-parseavel (degradacao graciosa — sem entrada de drift, nunca excecao)."""
    if not s:
        return None
    m = re.match(r"^\s*v?(\d+)\.(\d+)\.(\d+)",
                 str(s).strip().strip('"').strip("'"))
    if not m:
        return None
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)))


def _version_tuple(s):
    """v1.71.0 — tupla de inteiros de uma versao pontuada ('1.6' -> (1, 6)),
    para comparar SCHEMA_VERSION corrente vs a do snapshot anterior. Pura e
    total: valor ilegivel vira () (menor que qualquer versao -> sem falso
    alarme de downgrade)."""
    try:
        raw = str(s).strip().strip('"').strip("'").lstrip("vV")
        return tuple(int(part) for part in raw.split("."))
    except (AttributeError, ValueError):
        return ()


def _plural(n, singular, plural=None):
    """'1 minor' / '2 patches' — pluraliza o descritor de magnitude do drift."""
    return f"{n} {singular if n == 1 else (plural or singular + 's')}"


def compute_version_drift(current, at_last_update, thresholds):
    """Drift DETERMINISTICO version-based (SEM eixo de tempo). current e
    at_last_update sao SemVer string. Devolve (drift_detected 0/1,
    drift_magnitude TEXT|None, drift_severity TEXT|None). drift_detected=1 se
    current > at_last_update (version-wise). Ladder canonica (defaults; override
    por eixo de versao em thresholds): info=1 patch atras; medium=1 minor atras;
    high=2+ minor atras; critical=1 major atras."""
    cur = _parse_semver(current)
    at = _parse_semver(at_last_update)
    if cur is None or at is None or cur <= at:
        return (0, None, None)
    (cM, cm, cp), (aM, am, ap) = cur, at
    major_d, minor_d, patch_d = cM - aM, cm - am, cp - ap
    if major_d >= 1:
        severity = ("critical" if major_d >= thresholds["critical_min_major"]
                    else "high")
        return (1, _plural(major_d, "major") + " behind", severity)
    if minor_d >= thresholds["high_min_minor"]:
        severity = "high"
    elif minor_d >= thresholds["medium_min_minor"]:
        severity = "medium"
    else:
        severity = "info"
    if minor_d >= 1:
        magnitude = (_plural(minor_d, "minor", "minor")
                     + (" + " + _plural(cp, "patch", "patches") if cp > 0 else "")
                     + " behind")
    else:
        magnitude = _plural(patch_d, "patch", "patches") + " behind"
    return (1, magnitude, severity)


def load_coreignore(repo_root):
    """Padroes de `{repo-root}/core/.coreignore` (sintaxe de .gitignore, v1.90.0+).

    O roster varria TODO `core/**/*.md` sem mecanismo de exclusao. Vendorizar
    dependencia de terceiro dentro de `core/` e pratica legitima e contemplada
    (o protocolo preve temas `freeform`), e quando acontece o dano tem tres
    camadas: cada `.md` da dependencia entra no roster com todos os campos
    nulos; as contagens de "N artefatos" que o plugin propaga passam a contar
    arquivo de terceiro; e — o risco maior — o hook `PostToolUse` injeta
    cabecalho canonico em qualquer `.md` sob `core/` que passe por Write/Edit,
    **corrompendo em silencio** um artefato que pode ter checksum publicado,
    golden test ou assinatura.

    Por isso o arquivo tem DOIS consumidores: este roster e a guarda de caminho
    do hook. A segunda metade e a mais importante — manter o roster limpo e
    cosmetico; **nao escrever dentro do que foi excluido** e integridade.
    """
    path = os.path.join(os.path.abspath(repo_root), "core", ".coreignore")
    pats = []
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    pats.append(line)
    except OSError:
        return []
    return pats


def coreignore_matches(rel, patterns):
    """True se `rel` (repo-relativo, ex. `core/vendor/x.md`) casa algum padrao.

    Semantica de .gitignore no subconjunto que importa: padrao terminado em `/`
    casa o diretorio inteiro; `*`/`?` via fnmatch; padrao sem barra casa o nome
    de qualquer nivel. Sem negacao (`!`) — um `.coreignore` que precisasse dela
    ja seria complexo demais para o proposito.
    """
    import fnmatch
    inside = rel[5:] if rel.startswith("core/") else rel
    parts = inside.split("/")
    # v1.95.0 — exclusao EMBUTIDA do snapshot de refresh.
    #
    # A v1.94.0 mandou toda a familia transversal copiar o estado atual para
    # `core/{tema}/.refresh-backup/{run-id}/` antes de reescrever. O roster
    # varre `core/**/*.md`: uma copia COMPLETA do tema, dentro de `core/`, entra
    # no `core_index` como artefatos reais — e o efeito e cumulativo por rodada,
    # porque o diretorio e `{run-id}`. Um tema de 56 artefatos injeta 56
    # entradas fantasma por refresh.
    #
    # A exclusao vive AQUI, e nao no `.coreignore` do projeto, por tres razoes:
    # o diretorio e criado por instrucao do PLUGIN (nao e escolha do projeto);
    # o `.coreignore` e opt-in e a maioria dos projetos nao o tera; e o padrao
    # intuitivo NAO FUNCIONA — um padrao terminado em `/` e comparado apenas
    # contra `parts[0]`, o primeiro nivel sob `core/`, entao `.refresh-backup/`
    # nao casa nada (o diretorio esta em `core/{tema}/.refresh-backup/`). A
    # forma correta exige a barra: `*/.refresh-backup/`. O template a documenta
    # como reforco; o motor a garante.
    if ".refresh-backup" in parts:
        return True
    if not patterns:
        return False
    for pat in patterns:
        p = pat.rstrip("/")
        if pat.endswith("/"):
            # v1.95.0 — o padrao com barra casa o segmento em QUALQUER nivel.
            # Ate a v1.94.0 so `parts[0]` era comparado: `vendor/` nao excluia
            # `core/{tema}/vendor/`, e o `.coreignore` nao valida padroes contra
            # o disco — a tentativa de conserto pela intuicao nao consertava e
            # nao era avisada.
            if any(seg == p or fnmatch.fnmatch(seg, p) for seg in parts):
                return True
            continue
        if "/" in p:
            if fnmatch.fnmatch(inside, p) or fnmatch.fnmatch(inside, p + "/*"):
                return True
        else:
            if any(fnmatch.fnmatch(seg, p) for seg in parts):
                return True
    return False


def glob_all_core_artifacts(repo_root):
    """Todos os .md sob {repo-root}/core/ (repo-relativos posix, ordenados).
    Sibling do Brain — base da descoberta do conjunto canonizado (A1)."""
    core_root = os.path.join(os.path.abspath(repo_root), "core")
    out = []
    if not os.path.isdir(core_root):
        return out
    patterns = load_coreignore(repo_root)
    for abspath in glob.glob(os.path.join(core_root, "**", "*.md"),
                             recursive=True):
        rel = os.path.relpath(abspath, os.path.abspath(repo_root)).replace(
            os.sep, "/")
        if coreignore_matches(rel, patterns):   # v1.90.0+
            continue
        out.append(rel)
    return sorted(out)


def _top_list_of_scalars(fm_text, key):
    """Lista de escalares top-level: forma inline `[a, b]` OU bloco `- a` OU `[]`.
    Estende o parser localmente (headers core/ usam ambas as formas de
    pointed_from_anchors) SEM tocar no accent-stripping."""
    m = re.search(rf"(?m)^{re.escape(key)}\s*:\s*\[(.*?)\]", fm_text)
    if m:
        return [x.strip().strip('"').strip("'")
                for x in m.group(1).split(",") if x.strip()]
    return _list_of_scalars(fm_text, key)


def parse_core_header(fm_text):
    """Extrai os campos do header canonico de artefato core/ (vocabulario
    fechado; ver hooks/brain_reverse_link_hook.inject_core_header). Lida com
    `pointed_from_anchors` inline (`[a, b]`), multi-linha (`- a`) e `[]`."""
    def _b(k):
        return _top_scalar(fm_text, k)
    pfb = _b("pointed_from_briefing")
    return {
        "core_artifact_id": _b("core_artifact_id"),
        "core_kind": _b("core_kind"),
        # v1.95.0 — `immutable_run` era OBRIGATORIO em 6 schemas de rodada
        # datada e tinha ZERO leitores no motor. O indice de drift tratava a
        # rodada como qualquer artefato e imprimia "revisar se o briefing
        # absorveu mudancas do core OU se o core precisa atualizar" — duas
        # saidas que NAO EXISTEM: o artefato nao pode ser reescrito (a
        # invariante e o que o formato existe para preservar), e o briefing ja
        # absorveu quando a rodada aconteceu. `refresh` numa rodada datada cria
        # rodada NOVA; nao carimba a antiga.
        "immutable_run": (str(_b("immutable_run") or "").strip().lower()
                          == "true"),
        "canonical_topic": _b("canonical_topic"),
        "created_at": _b("created_at"),
        "last_updated_at": _b("last_updated_at"),
        "briefing_version_at_creation": _b("briefing_version_at_creation"),
        "briefing_version_at_last_update": _b("briefing_version_at_last_update"),
        "pointed_from_briefing": (str(pfb).strip().lower() == "true")
        if pfb is not None else False,
        "pointed_from_anchors": _top_list_of_scalars(
            fm_text, "pointed_from_anchors"),
    }


def discover_canonized_core(repo_root, brain_slug, run_id,
                            briefing_version_current, thresholds,
                            brain_root=None, warnings=None):
    """A1 — inclui no grafo todo core/**/*.md CANONIZADO (header
    `pointed_from_briefing: true`) como node `core:` de primeira classe +
    edges empirical_anchor (forward, de cada anchor de pointed_from_anchors[]
    para o core) + empirical_anchor_reverse + meta de drift version-based.
    NAO-canonizados seguem a politica referenced-only (nao puxa core/ solto).
    Devolve (core_nodes, core_files, empirical_candidates, core_meta,
    core_anchors). Os edges reusam _mk_edge/compute_edge_id/normalize_path_anchor
    INALTERADOS — passam pelo laco de resolucao existente.

    v1.69.0 (Canonize 360) — o node deixa de ser carimbado `track: trunk`
    incondicionalmente: `track`/`branch_slug` sao DERIVADOS dos
    pointed_from_anchors[] do proprio artefato (derive_track_from_anchors). Cada
    EDGE recebe a derivacao POR-ANCHOR (mais precisa que o rollup do node, que e
    trunk-dominante em anchors mistos), e o drift de um anchor de branch compara
    contra a versao do PROPRIO branch-briefing (fallback: a do trunk).
    `brain_root` e opcional — quando ausente, so o eixo de trunk e resolvivel
    (degradacao graciosa, sem drift falso).

    v1.71.0 (Graph Integrity 360) — `warnings` e uma lista opcional que o caller
    passa para receber avisos de header (mesmo formato {path, warning} do scan).
    Dois artefatos `core/` com o MESMO `core_artifact_id` colapsavam em silencio
    na atribuicao de dicionario (o ultimo vencia, o primeiro sumia do grafo sem
    rastro); agora o colapso continua — por byte-estabilidade — mas AVISA, como
    ja fazia o caso irmao de `duplicate_section_slug`."""
    core_nodes, core_files = {}, {}
    empirical_candidates, core_meta, core_anchors = [], {}, {}
    branch_versions = {}          # cache {branch_slug: version|None} por run

    def _version_for(branch_slug):
        """Versao de referencia do drift daquele anchor: a do branch-briefing
        quando anchor de branch; a do trunk quando anchor de trunk OU quando o
        branch-briefing nao e legivel (fallback — nunca drift falso)."""
        if not branch_slug:
            return briefing_version_current
        if branch_slug not in branch_versions:
            branch_versions[branch_slug] = read_branch_briefing_version_local(
                brain_root, branch_slug)
        return branch_versions[branch_slug] or briefing_version_current

    for rel in glob_all_core_artifacts(repo_root):
        abspath = os.path.join(os.path.abspath(repo_root), rel)
        try:
            with open(abspath, encoding="utf-8", errors="replace") as f:
                content = f.read()
        except OSError:
            continue
        fm_text, body = split_frontmatter(content)
        hdr = parse_core_header(fm_text)
        if not hdr["pointed_from_briefing"]:
            continue                      # referenced-only para os nao-canonizados
        cid = hdr["core_artifact_id"]
        if not cid:
            continue                      # canonizado sem id -> sem node (graceful)
        node_id = f"core:{cid}"
        if node_id in core_nodes and warnings is not None:
            warnings.append({
                "path": rel,
                "warning": "duplicate_core_artifact_id: " + str(cid)
                           + " (ja declarado por "
                           + core_nodes[node_id]["current_path"] + ")"})
        topic, kind = hdr.get("canonical_topic"), hdr.get("core_kind")
        desc = _truncate(f"{topic} - {kind}" if kind else topic) if topic else None
        anchors = hdr["pointed_from_anchors"] or []
        # v1.69.0 — rollup no node (trunk-dominante em anchors mistos); o
        # artefato core/ segue GLOBAL, so o apontamento e track-aware.
        node_track, node_branch_slug = derive_track_from_anchors(anchors)
        core_nodes[node_id] = {
            "node_id": node_id, "current_path": rel, "namespace": "core",
            "track": node_track, "branch_slug": node_branch_slug,
            "last_seen_run_id": run_id,
            "canonical_description": desc, "previous_paths": [],
        }
        # v1.102.0 — o `fm_text` viaja junto: os detectores de
        # `foresight_measures[]` rodam sobre `core/`, e ate aqui a unica
        # coisa que atravessava o merge era o corpo.
        core_files[rel] = {"abspath": abspath, "body": body,
                           "fm_text": fm_text}
        core_meta[node_id] = {
            "core_artifact_id": cid, "core_kind": kind, "canonical_topic": topic,
            "created_at": hdr.get("created_at"),
            "last_updated_at": hdr.get("last_updated_at"),
            "briefing_version_at_creation": hdr.get("briefing_version_at_creation"),
            "briefing_version_at_last_update": hdr.get(
                "briefing_version_at_last_update"),
            "pointed_from_briefing": 1, "incoming_anchors_count": len(anchors),
            "outgoing_anchors_count": 0, "validation_errors": "[]",
            "validation_warnings": "[]",
        }
        core_anchors[node_id] = list(anchors)
        at_lu = hdr.get("briefing_version_at_last_update")
        for anchor in anchors:
            # v1.69.0 — derivacao POR-ANCHOR: um edge sabe exatamente de qual
            # anchor veio, entao e mais preciso que o rollup do node.
            a_slug = branch_slug_from_anchor(anchor)
            a_track = "branch" if a_slug else "trunk"
            a_version = _version_for(a_slug)
            detected, magnitude, severity = compute_version_drift(
                a_version, at_lu, thresholds)
            fwd = _mk_edge(anchor, rel, "empirical_anchor", None, None,
                           "empirical_anchor", rel)
            fwd["track"], fwd["branch_slug"] = a_track, a_slug
            fwd["_empirical_meta"] = {
                "core_artifact_briefing_version_at_last_update": at_lu,
                "briefing_version_current": a_version,
                "drift_detected": detected, "drift_magnitude": magnitude,
                "drift_severity": severity,
            }
            empirical_candidates.append(fwd)
            rev = _mk_edge(rel, anchor, "empirical_anchor_reverse", None, None,
                           "empirical_anchor", rel)
            rev["track"], rev["branch_slug"] = a_track, a_slug
            empirical_candidates.append(rev)
    return core_nodes, core_files, empirical_candidates, core_meta, core_anchors


# Topico -> capacidade que sabe RECONCILIAR o tema (modo refresh/enrich).
# Um topico fora deste mapa e mantido A MAO: ninguem o atualiza por comando.
_TOPIC_MAINTAINER = {
    "harness_design": "/harness", "system_planes": "/system-planes",
    "security": "/security", "devops_architecture": "/devops",
    "data_vision": "/data-vision", "compliance": "/compliance",
    "architecture_vision": "/architecture-vision",
    "product_vision": "/product-vision", "product_defense": "/product-defense",
    "brand_identity": "/brand", "wireframes": "/wireframes",
    "art_direction": "/art-direction",
    # v1.147.0 — os temas que RECONCILIAM e nao estavam no mapa.
    #
    # A v1.103.0 mediu **6 topicos** de capacidade escritora reportados como
    # `manual`, e escreveu que `manual` significa, para quem le, *"nao ha
    # comando; e no bracinho"* — falso e desanimador na mesma medida.
    #
    # Medido de novo em v1.146.0: **6 outra vez**, com membros novos. Toda
    # release que criou um tema desde entao acrescentou a capacidade e nao
    # acrescentou a linha. O mapa e mantido a mao e nao tinha detector — e a
    # mesma classe que o `check_promised_definitions` fecha para findings.
    "ontology": "/ontology",                 # multi-escritor incremental + `/ontology refresh`
    "launch_strategy": "/launch-strategy",   # o `_launch-map.md` e ESTAVEL, versionado por map_revision
    "design_system": "/design consolidate",  # derivado e regeneravel das fontes
    "offer_design": "/offer-design",         # v1.147.0 — forma mista: `_recon` e `_synthesis` estaveis
    "ui_libraries": "/ui-libraries",         # v1.148.0 — forma mista; `refresh` re-verifica maturidade
    "interaction_inventory": "/interaction-inventory",   # v1.148.0 — inventario incremental
    "content_corpus": "/content",            # v1.149.0 — corpus incremental, reconciliado
}

# v1.103.0 — os temas cuja capacidade ESCREVE mas nao RECONCILIA.
#
# `maintained_by` respondia "quem reconcilia" e era lido como "quem mantem", e
# as duas perguntas divergem numa classe inteira: a **rodada datada imutavel**.
# Um tribunal, um conselho, uma auditoria de completude, um desenho de solucao —
# todos tem capacidade escritora, e nenhum reconcilia coisa nenhuma, porque a
# rodada **nao pode ser reescrita**: o que se faz e **rodar de novo**, e a
# rodada nova e outro artefato.
#
# Medido: **6 topicos** de rodada datada reportados como `manual` tendo
# capacidade escritora — e `manual` no indice significa, para quem le, *"nao ha
# comando; e no bracinho"*, que e falso e desanimador na mesma medida.
#
# A terceira condicao que o campo unico nao conseguia expressar e exatamente a
# destes seis: **regeneravel e imutavel**.
_TOPIC_WRITER = {
    "product_tribunal": "/product-tribunal",
    "architecture_tribunal": "/architecture-tribunal",
    "completeness_audit": "/completeness-audit",
    "solution_design": "/solution-design",
    "component_orchestration": "/component-orchestration",
    "council": "/council",
    "foresight": "/foresight",
    # v1.147.0 — as rodadas DATADAS IMUTAVEIS que faltavam. Mesma natureza das
    # seis acima: escrevem, nao reconciliam. Uma observacao de mercado, um
    # dossie de stack e uma medicao de prontidao **envelhecem**; a operacao
    # correta e rodar de novo, e a rodada nova e outro artefato.
    "benchmark": "/benchmark",
    "stack_strategy": "/stack-strategy",
    "readiness": "/readiness",
}


_SEV_RANK = {"info": 0, "low": 1, "medium": 2, "high": 3, "critical": 4}


# v1.108.0 — `_contagens_declaradas` e `_NUMERAIS` foram REMOVIDOS.
#
# Eles existiam para o `theme_count_mismatch` da v1.103.0, que comparava PROSA
# com inventario e mediu **87% de falso positivo** em campo. O defeito nao e de
# precisao do extrator: `"O tema reune cinco artefatos"` (afirmacao de
# inventario) e `"expand-then-contract em quatro artefatos"` (frase de dominio,
# sobre contratos de schema) sao **gramaticalmente identicas**. Nenhum
# refinamento de regex as separa.
#
# Manter o helper seria manter um gerador de defeito a espera do proximo
# detector que o reusasse — e o custo de reescreve-lo, se algum dia houver caso
# legitimo, e menor que o de alguem confiar nele. O detector passa a ler
# `declared_artifact_count`, que e estrutura.
# Ver `_core/DETECTOR_COMPARISON_INVARIANT.md`.


def _magnitude_lider(texto):
    """v1.103.0 — o inteiro lider de `drift_magnitude` ("2 minors behind" -> 2).

    O campo e TEXTO, e ordena-lo como texto poe "10 minors" antes de "2 minors"
    — o erro aparece exatamente nos temas mais atrasados, que sao os que o
    rollup existe para destacar.
    """
    m = re.match(r"\s*(\d+)", str(texto or ""))
    return int(m.group(1)) if m else 0


def _severidade_por_magnitude(minors_atras, thresholds):
    """v1.108.0 — a severidade do TEMA, funcao SO da distancia de versao.

    A severidade por ARESTA continua sendo o que sempre foi: escada de versao
    com o piso de conteudo da v1.89.0 por cima (o piso e uma afirmacao sobre
    AQUELA ancora — "esta secao nao se moveu" — e continua correta ali).

    O que muda e o ROLLUP. Agregar as severidades por `MAX` fazia o resultado
    depender de **quantas** arestas o tema tem, porque `MAX` sobre N amostras
    cresce com N. Como N e o numero de ancoras, o rollup media ancoragem e
    reportava atraso.

    Aqui a pergunta e "quao urgente", e a resposta e a distancia de versao —
    que e o que `drift_severity` afirma medir desde que existe.
    """
    if minors_atras is None or minors_atras < 0:
        return None
    if minors_atras >= thresholds.get("high_min_minor", 2):
        return "high"
    if minors_atras >= thresholds.get("medium_min_minor", 1):
        return "medium"
    return "info"


def _pior_severidade(a, b):
    """v1.103.0 — a maior das duas, pela ordem canonica (nao alfabetica).

    `MAX()` do SQLite sobre texto compara lexicograficamente, e ali "medium" >
    "high" e "info" > "critical" — o rollup sairia com a severidade errada
    exatamente nos casos que mais importam.
    """
    if a is None:
        return b
    if b is None:
        return a
    return a if _SEV_RANK.get(a, -1) >= _SEV_RANK.get(b, -1) else b


def _maintainer_of_topic(topic):
    """`/skill` que reconcilia o tema, ou `manual` (v1.90.0+)."""
    if not topic:
        return "manual"
    return _TOPIC_MAINTAINER.get(topic, "manual")


def _writer_of_topic(topic):
    """v1.103.0 — `/skill` que ESCREVE o tema (pode nao reconciliar).

    `written_by` e `reconciled_by` sao perguntas diferentes, e o unico campo
    anterior respondia a segunda enquanto era lido como a primeira. Um tema de
    rodada datada tem escritor e **nao tem** reconciliador — nao por omissao do
    plugin, mas porque a rodada e **imutavel**: a operacao correta e rodar de
    novo, e a rodada nova e outro artefato.
    """
    if not topic:
        return None
    return _TOPIC_WRITER.get(topic) or _TOPIC_MAINTAINER.get(topic)


# v1.147.0 — os temas que a tabela de `/canonize` declara e o mapa NAO precisa
# cobrir. Sao os dois temas GENERICOS: pastas que o operador cria livremente via
# `/empirical`, cujo escritor e o proprio operador. Exclusao DECLARADA, para que
# o zero do guarda seja um fato e nao um esquecimento.
_TOPIC_WRITER_EXEMPT = frozenset({"empirical_proof", "freeform"})


def declared_canonical_topics(plugin_root):
    """Os `canonical_topic` que a tabela de `/canonize` declara (v1.147.0+).

    Parse da primeira celula de cada linha da tabela da secao "Canonical topics
    suportados". E a fonte de verdade do que o plugin promete canonizar.
    """
    path = os.path.join(plugin_root, "skills", "canonize", "SKILL.md")
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            texto = fh.read()
    except OSError:
        return set()
    marca = "## Canonical topics suportados"
    if marca not in texto:
        return set()
    bloco = texto[texto.index(marca):]
    corte = bloco.find("\n## ", 10)
    if corte > 0:
        bloco = bloco[:corte]
    out = set()
    for linha in bloco.splitlines():
        if not linha.startswith("|"):
            continue
        celulas = linha.split("|")
        if len(celulas) < 2:
            continue
        for m in re.finditer(r"`([a-z][a-z0-9_]{3,})`", celulas[1]):
            out.add(m.group(1))
    return out


def topics_without_writer(plugin_root):
    """Tema declarado canonizavel que o motor reporta como `manual` (v1.147.0+).

    **A classe, medida duas vezes.** A v1.103.0 mediu **6 topicos** de capacidade
    escritora reportados como `manual`, e escreveu que `manual` significa, para
    quem le, *"nao ha comando; e no bracinho"* — falso e desanimador na mesma
    medida. A v1.146.0 mediu **6 outra vez**, com membros novos: toda release que
    criou um tema desde entao acrescentou a capacidade e nao acrescentou a linha.

    O mapa e mantido a mao e nao tinha detector. Este e o detector, e ele compara
    duas coisas ESTRUTURADAS — a tabela do `/canonize` e os dois mapas do motor —
    em vez de julgar prosa (`_core/DETECTOR_COMPARISON_INVARIANT.md`).
    """
    declarados = declared_canonical_topics(plugin_root)
    return sorted(t for t in declarados
                  if t not in _TOPIC_WRITER_EXEMPT and _writer_of_topic(t) is None)


def build_core_index(repo_root):
    """v1.64.0 — roster DETERMINISTICO de TODO core/**/*.md (canonizado +
    pre-canonical), projetado dos headers. Funcao pura dos campos stampados:
    a IDADE (dias desde created_at) e o nudge de canonizacao (>14/>30 dias) sao
    overlay de LEITURA do consumidor (project-structure-curator), NAO
    materializados aqui — mesma doutrina do drift version-based (o golden so e
    estavel se a saida for funcao pura de inputs stampados; wall-clock
    apodreceria o golden). Fecha o furo em que a visao pre-canonical do curator
    (+ o roster de radar/brain-query) era consumidor sem produtor: o
    discover_canonized_core descarta os pointed_from_briefing: false, e este
    roster os enumera. NAO cria node nem edge — enumeracao pura. O drift fica no
    core_drift_index; o consumidor faz o join por path.

    v1.69.0 — cada entrada ganha `track`/`branch_slug` DERIVADOS dos
    pointed_from_anchors[] (mesma derivacao do node em discover_canonized_core;
    pre-canonical sem anchors resolve para trunk/null)."""
    out = []
    for rel in glob_all_core_artifacts(repo_root):
        abspath = os.path.join(os.path.abspath(repo_root), rel)
        try:
            with open(abspath, encoding="utf-8", errors="replace") as f:
                content = f.read()
        except OSError:
            continue
        fm_text, _body = split_frontmatter(content)
        hdr = parse_core_header(fm_text)
        state = "canonized" if hdr["pointed_from_briefing"] else "pre_canonical"
        silence = _top_scalar(fm_text, "silence_canonization_alert")
        anchors = hdr.get("pointed_from_anchors") or []
        track, branch_slug = derive_track_from_anchors(anchors)
        out.append({
            "path": rel,
            "canonical_topic": hdr.get("canonical_topic"),
            "core_artifact_id": hdr.get("core_artifact_id"),
            "state": state,
            "created_at": hdr.get("created_at"),
            "pointed_from_anchors_count": len(anchors),
            "track": track,
            "branch_slug": branch_slug,
            "archetype": _top_scalar(fm_text, "archetype"),
            # v1.90.0 — QUEM mantem este tema. O plugin e generoso na ENTRADA
            # (aceita tema criado a mao, aceita arquivo acrescentado depois,
            # aceita canonizar qualquer topico) e era omisso na MANUTENCAO:
            # um tema sem capacidade escritora entra no indice de drift com a
            # mesma severidade de qualquer outro e escala a cada bump — e
            # NENHUM comando sabe reconcilia-lo. Medido: 17% do indice
            # pertencia a temas nessa condicao, e a reconciliacao teve de ser
            # feita a mao, sem gate nem verificacao. O numero prometia uma
            # correcao que nao existia.
            "maintained_by": _maintainer_of_topic(hdr.get("canonical_topic")),
            # v1.103.0 — as DUAS perguntas, separadas.
            #
            # `written_by` = quem PRODUZ o artefato. `reconciled_by` = quem o
            # traz de volta a versao corrente do briefing. Elas coincidem na
            # maioria dos temas e divergem numa classe inteira — a rodada datada
            # imutavel —, onde a resposta certa e "ha escritor, e reconciliar
            # nao se aplica".
            #
            # Medido: **6 topicos** de rodada datada reportados `manual` tendo
            # capacidade escritora. `manual` significa, para quem le, "nao ha
            # comando; e no bracinho" — e essa leitura e falsa **e** desanimadora.
            "written_by": _writer_of_topic(hdr.get("canonical_topic")),
            "reconciled_by": (
                "not_applicable_immutable_run" if hdr.get("immutable_run")
                else _maintainer_of_topic(hdr.get("canonical_topic"))),
            # nudge de canonizacao (curator, read-time): campos stampados; a
            # COMPARACAO com "agora" e overlay de leitura (nao materializada).
            "silence_canonization_alert": (
                str(silence).strip().lower() == "true"
                if silence is not None else False),
            "immutable_run": bool(hdr.get("immutable_run")),
            # v1.100.0 — a aplicabilidade entra no INDICE. Ela vivia so no
            # frontmatter, e os leitores que o schema promete (`/status`,
            # `gap-radar`, `impl-reviewer`) teriam de abrir TODOS os artefatos
            # de dominio de todos os temas — contra a doutrina
            # `read-from-snapshot-only` que o proprio plugin impoe; nenhum dos
            # tres referenciava o campo.
            #
            # E a consequencia maior: a estrutura canonica manda um arquivo por
            # dominio APLICAVEL, entao os `not_applicable` viram "linha
            # justificada no README" — prosa, sem entrada no indice, sem campo,
            # sem detector. **Um dominio deliberadamente avaliado e excluido
            # fica indistinguivel de um que o agente nunca considerou.** Medido:
            # 4 de 12 dominios nessa condicao numa rodada, com a unica prova de
            # avaliacao sendo uma tabela em prosa.
            "applicability_status": _top_scalar(fm_text, "applicability_status"),
            "inapplicable_areas_count": len(
                _list_of_maps(fm_text, "inapplicable_areas") or []),
            "canonization_alert_extended_until": _top_scalar(
                fm_text, "canonization_alert_extended_until"),
            # v1.94.0 — quantas medidas de foresight P0 seguem em `open`. O par
            # `[declarado|foresight, P0/P1/P2]` diz de ONDE a medida veio e
            # QUANTO importa, e nao dizia o que ACONTECEU com ela: aberta,
            # modelada e propagada eram indistinguiveis no registro.
            "open_p0_count": _count_open_p0(fm_text),
            # v1.123.0 — "decidido e nao materializado" e um estado REAL e ate
            # aqui invisivel: o vocabulario de fechamento era um so.
            "decided_not_materialized_count":
                _count_decided_not_materialized(fm_text),
        })
    return sorted(out, key=lambda e: e["path"])


def _count_decided_not_materialized(fm_text):
    """Medidas DECIDIDAS e nao CONSTRUIDAS (v1.123.0).

    O plugin modela fases — uma lente **decide**, uma fatia **constroi** —, e o
    vocabulario de fechamento era **um so**: um item ficava `modeled` e nada
    distinguia *"a lente decidiu como resolver"* de *"alguem construiu a
    resolucao"*.

    Medido em campo: um P0 de infraestrutura declarado "fechado como decisao de
    modelagem". Honesto no genero da lente — ela decide, nao constroi. **Nada
    downstream construiu**, e o estado corrente era: decisao tomada,
    materializacao zero, **nenhum gate acusando**. Um leitor razoavel conclui
    que o assunto esta resolvido.

    A contagem e conservadora: so conta o item que **declara** `closed_as_decision`
    e **nao declara** `materialized_by`. Item que nao declara nenhum dos dois e
    substrato legado, nao afirmacao de decisao — presumir o contrario
    transformaria todo artefato anterior em achado no dia do upgrade.
    """
    linhas = _block_lines(fm_text or "", "foresight_measures")
    if not linhas:
        return 0
    total = 0
    decidido, materializado, estado = None, None, None

    def _fecha():
        return bool(decidido) and not materializado and estado in (
            "modeled", "propagated")

    for ln in linhas:
        if ln.lstrip().startswith("- "):
            if _fecha():
                total += 1
            decidido, materializado, estado = None, None, None
        t = ln.strip().lstrip("- ")
        if t.startswith("closed_as_decision:"):
            v = t.split(":", 1)[1].strip().strip('"\'')
            decidido = None if v in ("null", "~", "") else v
        elif t.startswith("materialized_by:"):
            v = t.split(":", 1)[1].strip().strip('"\'')
            materializado = None if v in ("null", "~", "") else v
        elif t.startswith("state:"):
            estado = t.split(":", 1)[1].strip().strip('"\'')
    if _fecha():
        total += 1
    return total


def _count_open_p0(fm_text):
    """Medidas de foresight com `priority: P0` e `state: open` (v1.94.0).

    Contagem conservadora sobre o bloco `foresight_measures:` do frontmatter:
    um item so conta quando **as duas** chaves aparecem nele. Ausencia do bloco
    devolve 0 — artefato sem o bloco nao e artefato com P0 aberta, e presumir o
    contrario transformaria todo substrato legado em achado no dia do upgrade.
    """
    linhas = _block_lines(fm_text or "", "foresight_measures")
    if not linhas:
        return 0
    total, prio, estado = 0, None, None
    for ln in linhas:
        if ln.lstrip().startswith("- "):
            if prio == "P0" and estado == "open":
                total += 1
            prio, estado = None, None
        s = ln.strip().lstrip("- ")
        if s.startswith("priority:"):
            prio = s.split(":", 1)[1].strip().strip('"\'')
        elif s.startswith("state:"):
            estado = s.split(":", 1)[1].strip().strip('"\'')
    if prio == "P0" and estado == "open":
        total += 1
    return total


# Marca de derivacao: `<!-- derived:from=<alvo> -->` numa linha propria, logo
# antes do bloco de contagem que ela governa.
_DERIVED_FROM_RE = re.compile(
    r"(?m)^\s*<!--\s*derived:from=([^\s>]+)\s*-->\s*$")
# Numero em prosa com o substantivo ao lado: "104 obrigacoes", "20 regimes".
_PROSE_COUNT_RE = re.compile(r"\b(\d{1,6})\s+([a-zA-ZÀ-ÿ][\wÀ-ÿ-]{3,})")


def check_synthesis_count_drift(rel_path, body):
    """`synthesis_count_drift` — o numero em prosa vs a tabela que o alimenta.

    v1.122.0 — **manter N copias de um numero sincronizadas a mao e uma tarefa
    que falha por desenho**, e o plugin institui o padrao: os templates de
    README e de registro PEDEM a tabela de sintese, sem oferecer derivacao.

    Medido em campo: um registro mantinha **107 linhas numa tabela plana** e a
    contagem delas aparecia — escrita a mao — em SEIS lugares, um deles prosa
    dentro de um campo YAML. E havia divergencia pre-existente ja instalada:
    um mapa declarava *"20 regimes incidentes"* enquanto a tabela tinha **21
    linhas** — o tipo de erro que so se descobre contando, e que ninguem conta
    porque o numero esta escrito ali.

    O detector e **opt-in por marca**: so confere o bloco que declara
    `<!-- derived:from=... -->`. Sem a marca, qualquer numero em prosa viraria
    candidato e o detector mediria a si mesmo — exatamente o defeito que o
    §11 do `VERIFICATION_CONTRACT` nomeia (`excludes_self`). Com a marca, a
    comparacao e entre duas coisas ESTRUTURADAS: um inteiro e uma contagem de
    linhas (`_core/DETECTOR_COMPARISON_INVARIANT.md`).

    A contagem-alvo e o numero de linhas de dados da PRIMEIRA tabela markdown
    que segue a marca (descontando cabecalho e separador). Devolve warnings.
    """
    out = []
    if not body:
        return out
    linhas = body.splitlines()
    for i, linha in enumerate(linhas):
        m = _DERIVED_FROM_RE.match(linha)
        if not m:
            continue
        alvo = m.group(1)
        # primeira tabela markdown apos a marca
        j, dados, dentro = i + 1, 0, False
        while j < len(linhas) and j < i + 400:
            cur = linhas[j].strip()
            if cur.startswith("|") and cur.endswith("|"):
                if not dentro:
                    dentro = True          # cabecalho
                elif set(cur) <= set("|-: "):
                    pass                   # separador
                else:
                    dados += 1
            elif dentro and not cur.startswith("|"):
                break
            j += 1
        if not dentro:
            out.append({"path": rel_path, "warning": (
                "synthesis_count_drift: a marca `derived:from=%s` nao e seguida "
                "de tabela — o bloco declara derivacao e nao ha de onde derivar."
                % alvo)})
            continue
        # numeros em prosa nas 12 linhas anteriores a marca
        janela = "\n".join(linhas[max(0, i - 12):i])
        for mm in _PROSE_COUNT_RE.finditer(janela):
            n = int(mm.group(1))
            # so compara numeros da mesma ordem de grandeza da tabela: um "3"
            # solto numa frase nao e uma contagem de sintese.
            if dados and n != dados and abs(n - dados) <= max(3, dados // 4):
                out.append({"path": rel_path, "warning": (
                    "synthesis_count_drift: a prosa declara `%s %s` e a tabela "
                    "derivada de `%s` tem %d linha(s) de dados. Um contador que "
                    "ninguem deriva e escrito a mao em toda edicao, e o drift "
                    "reaparece — recompute da propria tabela e sincronize todas "
                    "as copias na mesma passada."
                    % (mm.group(1), mm.group(2), alvo, dados))})
                break
    return out


def _fm_files_touched(raw):
    """`implementation_record.files_touched[]` de uma task (v1.157.0)."""
    bloco = _block_lines(raw or "", "implementation_record")
    _uteis = [l for l in bloco if l.strip()]
    if not _uteis:
        return []
    _base = min(len(l) - len(l.lstrip()) for l in _uteis)
    texto = "\n".join(l[_base:] if len(l) >= _base else l for l in bloco)
    return _list_of_maps(texto, "files_touched")


def _writes_match(caminho, declarados, app_prefix):
    """O path realizado cabe em algum `writes_to[]` declarado? Prefixo de
    diretorio, glob (`fnmatch`) e igualdade — com e sem o prefixo do App,
    porque `files_touched[].path` e relativo ao App e `writes_to[].path`
    historicamente aparece nas duas formas."""
    import fnmatch as _fn
    formas = [caminho]
    if app_prefix and not caminho.startswith(app_prefix + "/"):
        formas.append(app_prefix + "/" + caminho)
    if app_prefix and caminho.startswith(app_prefix + "/"):
        formas.append(caminho[len(app_prefix) + 1:])
    for w in declarados:
        alvo = (w.get("path") or "").strip().rstrip("/")
        if not alvo:
            continue
        for f in formas:
            if f == alvo or f.startswith(alvo + "/") or _fn.fnmatch(f, alvo):
                return True
    return False


def _territory_classes(fm_text):
    """[(classe, [patterns])] do `territory_map` do substrato (v1.157.0).

    So retorna algo quando `gate_approved_at` esta preenchido — mapa proposto
    e rascunho, e cobrar fatias contra globs que ninguem validou e o
    falso-positivo que faz o operador desligar o gate (doutrina v1.153.0).
    Parser de linha dedicado: `patterns[]` e lista ANINHADA em item de lista,
    a forma que `_list_of_maps` fragmenta (mesma razao do `_anchor_to_in_items`).
    """
    bloco = _block_lines(fm_text or "", "territory_map")
    if not any(l.strip() for l in bloco):
        return []
    aprovado = any(re.match(r"^\s+gate_approved_at\s*:\s*[\"']?\d", l)
                   for l in bloco)
    if not aprovado:
        return []
    out, atual, em_pat, prof_pat = [], None, False, 0
    for line in bloco:
        if not line.strip() or line.strip().startswith("#"):
            continue
        m = re.match(r"^\s*-\s*class\s*:\s*(\S+)", line)
        if m:
            atual = (m.group(1).strip().strip('"').strip("'"), [])
            out.append(atual)
            em_pat = False
            continue
        m = re.match(r"^(\s+)patterns\s*:\s*(.*)$", line)
        if m and atual is not None:
            inline = _strip_inline_comment(m.group(2))
            flow = _split_flow_sequence(inline) if inline else None
            if flow:
                atual[1].extend(_scalar(f) for f in flow)
                em_pat = False
            else:
                em_pat, prof_pat = True, len(m.group(1))
            continue
        if em_pat:
            dm = re.match(r"^(\s+)-\s*(.+?)\s*$", line)
            if dm and len(dm.group(1)) > prof_pat:
                atual[1].append(_scalar(dm.group(2)))
                continue
            em_pat = False
    return [(c, [p for p in ps if p]) for c, ps in out]


def check_writes_vs_touched(fm_by_path, brain_slug=None):
    """v1.157.0 — o REALIZADO contra o DECLARADO, enfim comparados.

    A regra 26 do `task-schema` declara a oposicao desde a v1.80.0 —
    `writes_to[]` e a INTENCAO, `implementation_record.files_touched[]` e o
    manifesto POS-FATO — e nada os comparava: o `impl-reviewer` tinha zero
    ocorrencias de ambos, os tres findings do enum eram indispraveis, e o
    `touches[]` da v1.153.0 deriva do PLANEJADO — o gate de territorio media
    intencao, nunca realizacao. Uma task que escrevia fora do territorio saia
    aprovada com o painel inteiro verde.

    Populacao: tasks que declararam AMBOS os lados (gate ESTRUTURAL, nao de
    data — task legada sem um dos campos nao entra: acusa-la mediria a
    historia, nao o trabalho). Tres avisos:
      - `files_touched_outside_writes_to` (medium) — arquivo realizado fora de
        todo territorio declarado (a metade ARITMETICA; a semantica — "foi
        reconciliacao legitima?" — e do impl-reviewer §3.28);
      - `writes_to_untouched` (info) — territorio declarado que nada tocou
        (planejado-e-nao-escrito costuma ser legitimo);
      - `territory_realized_gap` (medium) — arquivo realizado casa classe do
        `territory_map` APROVADO que a spec da task nao declara em `touches[]`
        (a intencao errou a realidade; so com `gate_approved_at`).
    """
    import fnmatch as _fn
    avisos = []
    app_prefix = f"{brain_slug}-app" if brain_slug else None
    territorio = []
    specs_por_id = {}
    for rel, fm in (fm_by_path or {}).items():
        raw = (fm or {}).get("_raw") or ""
        if rel.endswith("sdd/substrate.md"):
            territorio = _territory_classes(raw)
        fid = fm.get("id")
        if fid:
            specs_por_id[str(fid)] = (rel, raw)
    for rel, fm in sorted((fm_by_path or {}).items()):
        raw = (fm or {}).get("_raw") or ""
        wt = _list_of_maps(raw, "writes_to")
        ft = _fm_files_touched(raw)
        if not wt or not ft:
            continue
        fora = sorted({(f.get("path") or "").strip() for f in ft
                       if (f.get("path") or "").strip()
                       and not _writes_match(f["path"].strip(), wt,
                                             app_prefix)})
        if fora:
            avisos.append({"path": rel, "warning":
                           "files_touched_outside_writes_to: o manifesto "
                           "pos-fato registra escrita FORA de todo "
                           "`writes_to[]` declarado — " + ", ".join(fora) +
                           ". A metade semantica (reconciliacao legitima?) e "
                           "do impl-reviewer §3.28; esta e a aritmetica."})
        tocados = {(f.get("path") or "").strip() for f in ft}
        intactos = sorted({(w.get("path") or "").strip() for w in wt
                           if (w.get("path") or "").strip()
                           and not any(_writes_match(t, [w], app_prefix)
                                       for t in tocados)})
        if intactos:
            avisos.append({"path": rel, "warning":
                           "writes_to_untouched: territorio declarado sem "
                           "nenhuma escrita registrada — " +
                           ", ".join(intactos) +
                           ". Planejado-e-nao-escrito costuma ser legitimo; "
                           "o aviso e informativo."})
        if territorio:
            realizadas = set()
            for f in ft:
                caminho = (f.get("path") or "").strip()
                formas = [caminho]
                if app_prefix and not caminho.startswith(app_prefix + "/"):
                    formas.append(app_prefix + "/" + caminho)
                for classe, pats in territorio:
                    if any(_fn.fnmatch(fo, pa)
                           for fo in formas for pa in pats):
                        realizadas.add(classe)
            spec_ref = str(fm.get("spec_ref") or "")
            spec_raw = (specs_por_id.get(spec_ref) or (None, ""))[1]
            declaradas = {(t.get("class") or "").strip()
                          for t in _list_of_maps(spec_raw, "touches")}
            gap = sorted(realizadas - declaradas)
            if gap:
                avisos.append({"path": rel, "warning":
                               "territory_realized_gap: a task REALIZOU "
                               "escrita em classe(s) do territory_map "
                               "aprovado que a spec nao declara em "
                               "`touches[]` — " + ", ".join(gap) +
                               ". O gate da v1.153.0 mede intencao; este "
                               "aviso mede realizacao."})
    return avisos


def check_bug_brain_impact_links(fm_by_path):
    """v1.157.0 — a regra 7 do bug-log ganha o validador PROMETIDO.

    A regra promete desde a v0.10.0: *"Validador da skill /fix / /brain-map
    check bloqueia merge sem essa entrada"* — e o validador nao existia em
    lugar nenhum (o /fix so invoca reverse-link-only; este motor so validava
    `total_entries`). Compara duas coisas ESTRUTURADAS do MESMO frontmatter:
    `entries[]` com `brain_update_needed: true` + `brain_update_ref` x os
    alvos de `manual_edges[]`. Warning, nao bloqueio — a regra fala em merge,
    e o merge tem dono (evolving-router); o motor AVISA onde o impacto ficou
    orfao do grafo.
    """
    avisos = []
    for rel, fm in sorted((fm_by_path or {}).items()):
        if "bug-log" not in rel:
            continue
        raw = (fm or {}).get("_raw") or ""
        entradas = _list_of_maps(raw, "entries")
        if not entradas:
            continue
        alvos = {(m.get("to") or "").split("#")[0]
                 for m in _list_of_maps(raw, "manual_edges")}
        for ent in entradas:
            precisa = str(ent.get("brain_update_needed", "")).strip().lower()
            ref = (ent.get("brain_update_ref") or "").strip()
            if precisa == "true" and ref and ref.lower() not in ("null", "~"):
                if ref.split("#")[0] not in alvos:
                    avisos.append({"path": rel, "warning":
                                   "bug_brain_impact_unlinked: entrada "
                                   f"`{ent.get('entry_id') or '?'}` declara "
                                   "brain_update_needed com brain_update_ref "
                                   f"`{ref}` e NAO ha manual_edge para esse "
                                   "alvo — o impacto fica orfao no grafo "
                                   "(regra 7 do bug-log-schema, prometida "
                                   "desde v0.10.0 sem validador)."})
    return avisos


def check_silenced_with_open_p0(core_index):
    """A combinacao PROIBIDA: P0 aberta + alerta silenciado (v1.94.0).

    O silenciador existe para um caso legitimo — o tema e pre-canonical **por
    decisao**, e o aviso de idade e ruido. Mas ele silencia o aviso INTEIRO,
    inclusive quando o artefato carrega uma medida CRITICA em aberto: ali ele
    deixa de suprimir ruido e passa a **suprimir sinal**.

    As duas afirmacoes sao contraditorias: "nao ha urgencia em canonizar isto"
    e "ha uma medida P0 que ninguem absorveu". A cura NAO e apagar o
    silenciador — e resolver a P0, ou rebaixa-la com razao registrada.
    """
    out = []
    for e in core_index:
        if e.get("silence_canonization_alert") and e.get("open_p0_count"):
            out.append({
                "path": e["path"],
                "warning": ("silenced_with_open_p0: o alerta de canonizacao esta "
                            "silenciado e o artefato carrega "
                            + str(e["open_p0_count"]) + " medida(s) de foresight "
                            "P0 em `open`. O silenciador suprime o aviso INTEIRO "
                            "— aqui ele suprime SINAL, nao ruido. Cura: resolver "
                            "a P0 (state -> modeled/propagated, com `absorbed_by`) "
                            "ou rebaixa-la com razao registrada; nunca apagar o "
                            "silenciador.")})
    return out


def detect_dependency_cycles(con):
    """A8 — ciclos no subgrafo depends_on (from_path -> to_path). DFS stdlib
    ORDENADA (deterministica); cada ciclo e uma lista de paths rotacionada para
    comecar no menor path; a lista final e ordenada. Ciclo = erro de plano
    (bloqueia independentemente do diff)."""
    adj = {}
    for frm, to in con.execute(
            "SELECT from_path, to_path FROM edges WHERE type='depends_on' "
            "ORDER BY from_path, to_path"):
        adj.setdefault(frm, [])
        adj.setdefault(to, [])
        if to not in adj[frm]:
            adj[frm].append(to)
    for k in adj:
        adj[k].sort()
    WHITE, GREY, BLACK = 0, 1, 2
    color = {n: WHITE for n in adj}
    stack, found = [], set()

    def _canon(seq):
        i = min(range(len(seq)), key=lambda j: seq[j])
        return tuple(seq[i:] + seq[:i])

    def _dfs(u):
        color[u] = GREY
        stack.append(u)
        for v in adj.get(u, []):
            if color[v] == GREY:
                found.add(_canon(stack[stack.index(v):]))
            elif color[v] == WHITE:
                _dfs(v)
        stack.pop()
        color[u] = BLACK

    for n in sorted(adj):
        if color[n] == WHITE:
            _dfs(n)
    return [list(c) for c in sorted(found)]


# ===========================================================================
# Edge id + status + bidirectional pair (passo 5, 6, 8)
# ===========================================================================
def compute_edge_id(from_node_id, to_node_id, from_path, to_path, etype,
                    source_section, target_section=None, legacy=False,
                    finding_ref=None):
    """§5 / §6 / edge-schema rule-4. node-id form quando ambos resolviveis;
    senao path fallback.

    v1.77.0 — `target_section` PASSA A COMPOR a identidade. Ate a v1.76.1 ele
    ficava de fora ("herdado do formato pre-0.11, preservado por idempotencia"),
    contradizendo o `ANCHOR_RESOLUTION_PROTOCOL` §6, que declara literalmente
    que apontar `lens-01` e `lens-01#bc-pedidos` produz DOIS edges — "sao
    informacoes diferentes (artefato inteiro vs secao especifica)". O motor
    produzia UM: o segundo colidia no dedup e era descartado em silencio, de
    modo que quanto mais preciso o autor da ancora, mais ele perdia.

    `legacy=True` reproduz o hash pre-v1.77.0 — usado UMA vez, no rebuild da
    migracao, para herdar `created_at`/`stale_history` do id antigo.
    """
    sec = source_section or ""
    tsec = "" if legacy else (target_section or "")
    if from_node_id and to_node_id:
        basis = f"{from_node_id}|{to_node_id}|{etype}|{sec}"
    else:
        basis = f"{from_path}|{to_path}|{etype}|{sec}"
    if tsec:
        basis = f"{basis}|{tsec}"
    # v1.97.0 — `finding_ref` COMPOE a identidade de `finding_returned_to`.
    #
    # Duas devolucoes distintas do MESMO relatorio para o MESMO artefato
    # colapsavam numa aresta so, e `edge_finding_meta` — chaveada por `edge_id`
    # — guardava UMA das duas. Medido: **14 devolucoes declaradas, 11
    # materializadas, 3 perdidas**, exatamente as tres em que dois findings
    # distintos foram devolvidos ao mesmo alvo.
    #
    # **A perda nao e o pior; a MISTURA DE ESTADOS e.** Numa onda, `finding-001`
    # estava `absorvido` e `finding-002` `aberto`; se a sobrevivente for a
    # primeira, o passo 5.16 le "fechado" para um achado aberto — e o detector
    # de reincidencia (que escala `medium` -> `high` porque o achado voltou)
    # **nunca ve a segunda volta**.
    #
    # A justificativa e a MESMA que a v1.77.0 escreveu para a secao: "devolver
    # ao artefato e devolver a uma secao dele sao DUAS devolucoes distintas".
    # O caso mais frequente — dois findings, um alvo — nao tinha sido resolvido:
    # um relatorio tipico emite 3-5 findings e a lente competente costuma ser a
    # mesma. Aconteceu em **3 de 6 revisoes**.
    if finding_ref and not legacy:
        basis = f"{basis}|{finding_ref}"
    return "edge-" + hashlib.sha256(basis.encode("utf-8")).hexdigest()[:12]


def relevant_target_sha(edge, sha_index, slices):
    """O sha do conteudo RELEVANTE do alvo (v1.84.0).

    Com `target_section`: o sha da FATIA daquela secao. Sem secao (ou quando a
    secao e um pseudo-slug de frontmatter, que nao tem fatia): o sha do arquivo
    inteiro. Devolve None quando nao ha o que medir.

    Este e o eixo do split: `semantic_drift` so pode ser afirmado quando existe
    uma fatia para comparar. Sem fatia, o unico fato disponivel e "o arquivo
    mudou" — e afirmar mais que isso seria inventar precisao."""
    to_path = edge["to"]
    file_sha = sha_index.get(to_path)
    ts = edge.get("target_section")
    if ts and slices:
        slug = ts.lstrip("#")
        sl = slices(to_path)
        if slug in sl:
            # COMPOSTA: fatia + arquivo, num unico valor carregado adiante como
            # unidade. A linha de base do arquivo NAO pode vir da tabela
            # `files` — ela e reescrita a cada rodada, esteja o edge stale ou
            # nao, e o stale se curaria sozinho na rodada seguinte sem que nada
            # tivesse sido lido.
            return "%s:%s" % (sl[slug], file_sha or "")
    return file_sha


def compute_status(edge, files_index, section_index, is_phase2_lens,
                   sha_index=None, slices=None, prev_target_sha=None,
                   target_class=None):
    """§4 / edge-schema §Regras. Retorna (status, stale_reason, broken_cause).

    files_index: {path: mtime_iso}. section_index: {path: set(slugs)}.
    consults_canonical NÃO computa stale por mtime (SemVer cuida).
    broken_cause distingue as classes de quebra (v1.67.0+; a terceira em
    v1.120.0):
      - 'artifact_not_found': o arquivo `to` não existe;
      - 'section_not_found': o arquivo existe **e declara blocos do tipo**, mas
        a #seção apontada não resolve — SECTION-ANCHOR DRIFT (heading
        renomeado ou fragmentado). Cura: conferir o id.
      - 'target_block_undeclared': o arquivo existe e **não declara bloco
        nenhum do tipo que a âncora endereça**. Cura: declarar o bloco no
        alvo. É outra ação, e a prescrição errada custa mais que a ausência
        dela — um aviso que reaparece inalterado depois de o operador seguir a
        instrução ensina a ignorar o aviso.
      - 'target_is_directory': o caminho existe e não é um artefato.
    None quando o edge não é broken.

    SEMANTICA DE STATUS 1.8 (v1.84.0). Ate a 1.7, `stale` nascia num unico
    lugar comparando MTIME — de modo que um `touch` virava drift, e uma mudanca
    NA secao ancorada era indistinguivel de uma mudanca em qualquer outro canto
    do arquivo. Os seis consumidores de transicao tratavam todo `valid ->
    stale` como um bloco `medium`. Agora a causa e computada:

      - `semantic_drift`  — a FATIA da secao ancorada mudou. E o caso que
        realmente exige reler o trecho antes de seguir.
      - `content_changed` — o arquivo mudou fora da secao ancorada, ou nao ha
        secao, ou nao ha linha de base para comparar.
      - (nenhum)          — apenas o mtime mudou e o conteudo relevante NAO:
        `touch` deixa de ser drift. E a promessa de supressao de mudanca
        cosmetica que a §14.6 do protocolo de ancoras carregava como
        nao-implementada.

    `prev_target_sha` e a linha de base: o sha capturado quando este edge
    computou `valid`, CARREGADO ADIANTE enquanto ele estiver stale/broken (sem
    o carry-forward, a segunda rodada compararia o alvo com ele mesmo e o stale
    se curaria sozinho). Linha de base ausente degrada para `content_changed`,
    NUNCA para `semantic_drift`: afirmar que a secao mudou exige ter visto a
    secao antes."""
    to_path = edge["to"]
    from_path = edge["from"]
    etype = edge["type"]
    target_section = edge.get("target_section")
    sha_index = sha_index or {}

    # consults_canonical / plugin_core: valid se o arquivo to existe (checado
    # pelo caller via plugin_root); aqui tratamos como valido por padrao.
    if etype == "consults_canonical":
        return ("valid", None, None)

    # v1.84.0 — alvo fora do indice mas EXISTENTE no disco (ou fora de escopo,
    # ou nao verificavel). Nao ha mtime nem sha para comparar, entao nunca
    # stale: a classe carrega a informacao que o status sozinho perderia.
    if target_class:
        return ("valid", None, None)

    if to_path not in files_index:
        # v1.95.0 — o diretorio AMBIGUO (mais de um `.md`, sem README unico)
        # quebra com a causa certa: o caminho EXISTE, e nao e um artefato.
        if edge.get("_dir_candidates"):
            return ("broken", None, "target_is_directory")
        return ("broken", None, "artifact_not_found")
    if target_section:
        slug = target_section.lstrip("#")
        alvo_slugs = section_index.get(to_path, set())
        if slug and slug not in alvo_slugs:
            # v1.120.0 — o motor SINTETIZA a ancora e reportava a propria
            # sintese como `section_not_found`, prescrevendo ao operador a cura
            # de um heading renomeado que nunca existiu. Quando o alvo nao
            # declara NENHUM bloco do tipo, a causa e outra e a cura e outra.
            if _target_declares_block(slug, alvo_slugs) is False:
                return ("broken", None, "target_block_undeclared")
            return ("broken", None, "section_not_found")
    # finding_returned_to (v1.77.0+): existencia e secao valem; mtime NAO.
    # O achado e devolvido JUSTAMENTE para que o alvo mude — marcar stale porque
    # o alvo mudou depois inverteria o sinal (a absorcao viraria defasagem). O
    # ciclo de vida deste edge vive em `edge_finding_meta.finding_state`, nao no
    # status: quem cobra e o passo 5.16 do wave-reviewer.
    if etype == "finding_returned_to":
        return ("valid", None, None)

    mtime_to = files_index.get(to_path)
    mtime_from = files_index.get(from_path)
    if not (mtime_to and mtime_from and mtime_to > mtime_from):
        return ("valid", None, None)

    cur = relevant_target_sha(edge, sha_index, slices)
    has_slice = bool(
        target_section and slices
        and target_section.lstrip("#") in slices(to_path))

    if prev_target_sha is None:
        # v1.111.0 — sem linha de base, a resposta honesta e "nao sei", e ela
        # tem nome proprio.
        #
        # Ate a v1.110.0 este ramo carimbava `content_changed`, que **afirma
        # que o conteudo mudou** — e ninguem viu o estado anterior para poder
        # afirmar isso. O edge acabou de existir; nao ha "antes" com que
        # comparar. A afirmacao era gratuita e viajava por toda a projecao.
        #
        # O efeito medido e por construcao, nao por acaso: `/canonize` grava o
        # bloco de apontamento no briefing e cria o `empirical_anchor_reverse`
        # do tema. No primeiro rebuild seguinte esse edge nao tem linha de
        # base -> `content_changed` -> `content_touched: true` para **todo
        # tema recem-canonizado**, sempre. O campo que existe para responder
        # *"o que de fato se moveu?"* respondia "tudo o que acabou de nascer",
        # e o `--restamp` devolvia o custo de releitura exatamente aos temas
        # que menos precisavam dele.
        #
        # Por que NAO resolver isto na projecao: `content_touched` tem de ser
        # funcao pura de estado CARIMBADO (v1.103.0), ou o golden deixa de ser
        # comparavel entre rodadas — o self-test (d) pega isso. "Este edge e
        # novo nesta rodada" e estado da RODADA, nao do edge: na primeira
        # rodada todos os edges sao novos e na segunda nenhum e. O unico lugar
        # onde a distincao sobrevive a duas rodadas e o carimbo.
        #
        # O status continua `stale`: a ancora merece releitura. O que muda e a
        # CAUSA declarada — e causa e o que o leitor usa para priorizar.
        reason = "no_baseline"
    elif has_slice:
        if ":" not in prev_target_sha:
            # linha de base gravada quando este alvo ainda nao tinha a fatia
            # (heading criado depois). Nao da para afirmar nada sobre a secao.
            reason = "content_changed"
        else:
            base_slice, _, base_file = prev_target_sha.partition(":")
            cur_slice, _, cur_file = (cur or "").partition(":")
            if cur_slice != base_slice:
                reason = "semantic_drift"
            elif base_file and cur_file == base_file:
                return ("valid", None, None)     # touch puro
            else:
                # a fatia esta intacta e o ARQUIVO mudou: a mudanca foi fora da
                # secao ancorada. Menos grave que semantic_drift, e ainda assim
                # drift — quem ancorou uma secao pode depender do entorno.
                reason = "content_changed"
    elif cur is not None and cur == prev_target_sha:
        return ("valid", None, None)             # touch puro, sem secao
    else:
        reason = "content_changed"

    # Phase 2 tem precedencia sobre content/semantic — mas NAO sobre o touch
    # (que ja retornou valid acima). Ate a 1.7, ate um `touch` numa lente
    # elegivel virava `phase2_reprocessing`.
    if is_phase2_lens:
        reason = "phase2_reprocessing"
    return ("stale", reason, None)


def is_phase2_target(to_path):
    """True se o alvo e uma das 14 lentes elegiveis a Phase 2 (§4.1)."""
    m = re.search(r"lens-(\d{1,2})-", to_path)
    return bool(m) and int(m.group(1)) in PHASE2_ELIGIBLE_LENSES


def assign_bidirectional_pairs(edges_by_id):
    """§8 — casa cada edge com seu reverso natural (mesmo (from,to) invertido)."""
    index = {}
    for e in edges_by_id.values():
        index[(e["from"], e["to"], e["type"])] = e["id"]
    for e in edges_by_id.values():
        rev_type = NATURAL_REVERSE.get(e["type"])
        if not rev_type:
            continue
        pair_id = index.get((e["to"], e["from"], rev_type))
        if pair_id:
            e["bidirectional_pair"] = pair_id


def dedup_edges(candidates):
    """De-dup por (from_node_id|to_node_id ou from|to, type, source_section,
    target_section), mantendo a fonte de MAIOR precedencia (§Origens
    edge-schema).

    v1.77.0 — `target_section` entra na chave, espelhando `compute_edge_id`.
    Sem ele, duas ancoras da mesma origem para SECOES DIFERENTES do mesmo
    destino colidiam e uma era descartada em silencio (§6 do
    ANCHOR_RESOLUTION_PROTOCOL exige dois edges).

    v1.98.0 — `finding_ref` entra pela MESMA razao, um degrau adiante: duas
    devolucoes distintas ao mesmo alvo sao duas devolucoes, e colapsa-las
    misturava os estados delas."""
    best = {}
    for e in candidates:
        key = (e.get("from_node_id") or e["from"],
               e.get("to_node_id") or e["to"],
               e["type"], e.get("source_section") or "",
               e.get("target_section") or "",
               # v1.98.0 — `finding_ref` entra na chave, espelhando
               # `compute_edge_id` (v1.97.0). Sem ele, duas devolucoes DISTINTAS
               # do mesmo relatorio para o mesmo alvo colidiam e uma era
               # descartada em silencio — e a que sobrevivia levava o estado
               # dela: o revisor lia `absorvido` para um achado `aberto`, e o
               # detector de reincidencia nunca via a segunda volta. Medido: 14
               # declaradas, 11 materializadas, em 3 de 6 revisoes.
               (e.get("_finding_meta") or {}).get("finding_ref") or "")
        cur = best.get(key)
        if cur is None or (DISCOVERY_PRECEDENCE.get(e["discovery_kind"], 9)
                           < DISCOVERY_PRECEDENCE.get(cur["discovery_kind"], 9)):
            best[key] = e
    return list(best.values())


# ===========================================================================
# YAML emitter — hand-rolled, deterministico, diff-stable (§emitter no plano)
# ===========================================================================
_YAML_RESERVED = {"null", "true", "false", "yes", "no", "~", "on", "off"}


def yaml_scalar(v):
    """Emite um escalar YAML — quota SO quando necessario. Dominio fechado:
    paths, secoes kebab, timestamps ISO, enums, hashes, ints, bool, null."""
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    s = str(v)
    if s == "":
        return '""'
    needs_quote = (
        s.lower() in _YAML_RESERVED
        or s[0] in "!&*?|>%@`\"'#,[]{}:-"
        or s[0].isspace() or s[-1].isspace()
        or ": " in s or " #" in s or "\n" in s or "\t" in s
        or s.endswith(":")   # `foo:` cru vira um mapping-key -> YAML invalido
    )
    if needs_quote:
        return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace(
            "\n", " ").replace("\t", "\\t") + '"'
    return s


def emit_edges_yaml(con, header):
    """Projeta edges.yaml enxuto do .db (SELECT * FROM edges ORDER BY id).

    Campos projetados: id, from, to, from_node_id, to_node_id, type,
    source_section, target_section, bidirectional_pair, created_at,
    last_verified_at, status, stale_reason (v1.84.0), target_class (v1.84.0),
    evidence.{discovered_in,discovery_kind}, metadata.{track,branch_slug} +
    (v1.97.0) a metadata DECLARADA pelo tipo — hoje
    metadata.{finding_ref,finding_state,refusal_rationale} de
    `finding_returned_to`.
    raw_snippet/notes/stale_history/target_content_sha NAO projetados (vivem so
    no .db — v1.34.0; o sha e insumo de comparacao entre rodadas, nao dado de
    consulta)."""
    lines = ["---"]
    lines += _emit_header_lines(header, kind="edges")
    lines.append("---")
    lines.append("")
    lines.append("edges:")
    rows = con.execute(
        "SELECT e.id, e.from_path, e.to_path, e.from_node_id, e.to_node_id, "
        "e.type, e.source_section, e.target_section, e.bidirectional_pair, "
        "e.created_at, e.last_verified_at, e.status, e.stale_reason, "
        "e.target_class, e.discovery_kind, e.discovered_in, e.track, "
        "e.branch_slug, f.finding_ref, f.finding_state, f.refusal_rationale, "
        "f.owner_phase, c.total_parts "
        "FROM edges e LEFT JOIN edge_finding_meta f ON f.edge_id = e.id "
        "LEFT JOIN cohesive_sets c ON c.parent = e.to_path "
        "ORDER BY e.id").fetchall()
    for r in rows:
        (eid, frm, to, fn, tn, etype, ss, ts, bp, ca, lv, st, sr, tc, dk, di,
         tr, bs, f_ref, f_state, f_rat, f_owner, tparts) = r
        lines.append(f"  - id: {yaml_scalar(eid)}")
        lines.append(f"    from: {yaml_scalar(frm)}")
        lines.append(f"    to: {yaml_scalar(to)}")
        lines.append(f"    from_node_id: {yaml_scalar(fn)}")
        lines.append(f"    to_node_id: {yaml_scalar(tn)}")
        lines.append(f"    type: {yaml_scalar(etype)}")
        lines.append(f"    source_section: {yaml_scalar(ss)}")
        lines.append(f"    target_section: {yaml_scalar(ts)}")
        lines.append(f"    bidirectional_pair: {yaml_scalar(bp)}")
        lines.append(f"    created_at: {yaml_scalar(ca)}")
        # v1.97.0 — `last_verified_at` NAO e projetado.
        #
        # Ele recebe o MESMO `now` para todas as arestas do run: e uma constante
        # da rodada, duplicada em cada linha. Medido: um rebuild que tocou TRES
        # artefatos produziu **15.386 linhas de diff, das quais 12.908 eram
        # `last_verified_at`** (todas para o mesmo timestamp) e **74 eram a
        # mudanca real** — sinal de **0,48%**. O `.db` prova a natureza do
        # campo: `select count(distinct last_verified_at) from edges` devolve
        # **1** para milhares de linhas, enquanto o vizinho `created_at` tem
        # dezenas de valores distintos, isto e, proveniencia real.
        #
        # O fator de ruido **e** o numero de arestas: pior exatamente nos
        # projetos grandes, onde revisar o diff mais importa. E a skill mandava
        # ler esse diff dizendo "diferenca entre runs = sinal de mudanca real".
        #
        # O schema ja tinha o precedente com a justificativa escrita:
        # `target_content_sha` nao e projetado porque "e insumo de comparacao
        # entre rodadas, nao dado de consulta". `last_verified_at` e a mesma
        # coisa, e continua no `.db` para quem precisar dele.
        lines.append(f"    status: {yaml_scalar(st)}")
        # v1.84.0 — `stale_reason` e `target_class` sao PROJETADOS (os ~50
        # consumidores graph-first leem os YAMLs, nao o `.db`). O
        # `target_content_sha` fica `.db`-only: e insumo de comparacao entre
        # rodadas, nao informacao para quem consulta o grafo.
        lines.append(f"    stale_reason: {yaml_scalar(sr)}")
        lines.append(f"    target_class: {yaml_scalar(tc)}")
        lines.append("    evidence:")
        lines.append(f"      discovered_in: {yaml_scalar(di)}")
        lines.append(f"      discovery_kind: {yaml_scalar(dk)}")
        lines.append("    metadata:")
        lines.append(f"      track: {yaml_scalar(tr)}")
        lines.append(f"      branch_slug: {yaml_scalar(bs)}")
        # v1.97.0 — a metadata DECLARADA no schema do tipo passa a ser projetada.
        #
        # `edge-schema.md` declara, para `finding_returned_to`, "Metadata:
        # `finding_ref` + `finding_state: aberto|absorvido|recusado`". O extrator
        # gravava os tres campos no `.db` (`edge_finding_meta`), e a projecao
        # carregava SO `{track, branch_slug}` — uniforme para todos os tipos.
        #
        # O consumidor le a PROJECAO (e "graph-first" e o que o plugin manda):
        # o passo 5.16 do `wave-reviewer` resolve os ids, le `None` em todos, e
        # conclui — corretamente, dado o que enxerga — que **nenhum achado esta
        # aberto**. Medido: `11/11` arestas com `finding_state` no `.db`,
        # **`0/11` na projecao**; e o estado EXISTIA e estava populado, com **47
        # ocorrencias** de `finding_state: aberto` no frontmatter das revisoes.
        #
        # A clausula de degradacao do agente nao dispara porque ela protege
        # contra a CHAVE ausente, e a chave estava la, com 11 entradas: **a
        # ausencia estava um nivel abaixo do que ele inspeciona**.
        #
        # A lacuna e do MOTOR, nao do tipo: qualquer EdgeType futuro que declare
        # metadata propria nasceria com o mesmo defeito.
        if f_ref or f_state or f_rat or f_owner:
            lines.append(f"      finding_ref: {yaml_scalar(f_ref)}")
            lines.append(f"      finding_state: {yaml_scalar(f_state)}")
            if f_rat:
                lines.append(f"      refusal_rationale: {yaml_scalar(f_rat)}")
            # v1.121.0 — sem `owner_phase` na PROJECAO, o consumidor graph-first
            # ve a devolucao e nao sabe de quem ela e. A capacidade que pergunta
            # "a fase-dona ja executou?" fica sem a metade que decide.
            if f_owner:
                lines.append(f"      owner_phase: {yaml_scalar(f_owner)}")
        # v1.101.0 — o ALVO e um indice de conjunto coeso, e o consumidor
        # precisava saber disso.
        #
        # Medido: **47% das lentes de um projeto viraram `cohesive_index`** por
        # P17/P19. Uma aresta que aponta para a lente aponta para o INDICE — e o
        # indice **e** o node canonico, entao a aresta e `valid` e ninguem
        # discorda. O problema e o que vem depois: *nada na projecao distinguia
        # "ancorado no conteudo" de "ancorado no indice"*, e o consumidor que
        # resolve a aresta e le o arquivo encontra **um sumario com links** onde
        # antes havia a modelagem. Nao ha erro, nao ha aviso, e a spec sai mais
        # pobre sem que nada registre por que.
        #
        # `target_is_cohesive_index` + `target_total_parts` custam duas linhas
        # por aresta AFETADA (nunca projetadas quando o alvo e um arquivo comum)
        # e devolvem ao consumidor a unica coisa que ele nao tinha como saber:
        # que ler `to` nao e ler o alvo. Os leitores nomeados sao `sdd-slice`,
        # `sdd-stochastic`, `impl-orchestrator` e o `spec-reviewer`.
        if tparts:
            lines.append("      target_is_cohesive_index: true")
            lines.append(f"      target_total_parts: {yaml_scalar(tparts)}")
    if not rows:
        lines[-1] = "edges: []"
    return "\n".join(lines) + "\n"


# Campos que vivem no `.db` e NAO viajam para a projecao enxuta, por projecao.
#
# v1.120.0 — a omissao passa a ser DECLARADA. O plugin manda todo agente entrar
# pelo grafo (Principio 16) e projeta `edges.yaml`/`index.yaml` como leitura
# enxuta; um campo cortado da projecao **nao produz erro no consumidor, produz
# um numero plausivel** — e o numero erra sempre para o mesmo lado, para MAIS,
# porque ausencia de campo e indistinguivel de valor nulo.
#
# Medido em campo: um consumidor contou **109** arestas "sem linha de base" onde
# a verdade era **42**, porque `not e.get('target_content_sha')` casa com todas
# quando o campo simplesmente nao esta la. E `finding_state` vive em
# `edge_finding_meta`: quem le a projecao ve as arestas de devolucao e **nao
# consegue saber se estao abertas**.
#
# Tres linhas de metadado transformam uma medicao falsa numa excecao.
_PROJECTION_OMITTED = {
    "edges": (
        ("raw_snippet", "corpo bruto da ancora — auditoria, nao consulta"),
        ("notes", "anotacao livre do motor"),
        ("stale_history", "serie temporal por edge; ver `edge_stale_history`"),
        ("target_content_sha",
         "linha de base de conteudo entre rodadas. NAO derive `sem linha de "
         "base` da ausencia dele aqui — consulte o `.db`"),
    ),
    "index": (
        ("finding_state",
         "estado do achado devolvido (`aberto`/`absorvido`/`recusado`/"
         "`parcial`). O indice lista `edges_by_type.finding_returned_to` e NAO "
         "carrega o estado — nao conclua `aberto` a partir da presenca da "
         "aresta; consulte `edge_finding_meta` no `.db`"),
        ("raw_snippet", "corpo bruto da ancora — auditoria, nao consulta"),
    ),
}


def reparse_projection(texto, rotulo):
    """O gerador confere o proprio produto antes de entrega-lo (v1.120.0).

    **Um gerador mais tolerante que o formato que ele afirma emitir exporta a
    falha para o consumidor mais distante.** Medido em campo: o frontmatter de
    um indice de briefing nao parseava por YAML — aspas duplas nao escapadas
    dentro de um valor nao citado, num campo AUTO-GERADO — e a quebra vivia
    commitada havia iteracoes. O motor do grafo o lia com parser tolerante,
    entao o rebuild saia `exit 0`; o arquivo era invalido para todo consumidor
    externo (script de validacao, linter de CI, outra ferramenta) e valido para
    a unica ferramenta que o escrevia. **E era o gerador quem decidia se havia
    problema.**

    Estrategia em dois degraus, porque o motor e stdlib-only por contrato:
    quando `yaml` esta disponivel, usa o parser ESTRITO (que e exatamente o
    consumidor externo que hoje nao consegue ler); quando nao esta, cai numa
    varredura estrutural que pega a classe medida — escalar nao citado com
    aspa dupla, e tabulacao, que YAML proibe.

    Devolve lista de warnings (vazia quando o output e valido).
    """
    if not texto:
        return []
    try:
        import yaml as _yaml           # noqa: WPS433 — opcional por desenho
    except Exception:
        _yaml = None
    if _yaml is not None:
        # v1.142.0 — o LOADER estava errado, nao o output.
        #
        # As duas projecoes sao emitidas como **stream de DOIS documentos** —
        # header, `---`, corpo — espelhando a convencao de frontmatter de todo
        # o plugin. `safe_load` carrega **um** documento e recusa o segundo com
        # *"expected a single document in the stream"*.
        #
        # Resultado: este validador emitia **dois falsos `high` em toda rodada
        # limpa desde a v1.120.0** — sobre um arquivo que e YAML perfeitamente
        # valido. E um falso positivo permanente em `high` e exatamente a classe
        # que treina o operador a ignorar `high`.
        #
        # A auditoria que trouxe este achado o descreveu como *"o motor emite
        # YAML que o parser estrito do proprio motor recusa"*. A metade certa e
        # que havia divergencia entre gerador e validador; a metade que a
        # medicao corrige e **de que lado estava o defeito**.
        #
        # O check util nao e "carrega como documento unico": e **carrega, e tem
        # exatamente a forma que o gerador afirma emitir** — dois documentos,
        # ambos mapeamentos.
        try:
            docs = list(_yaml.safe_load_all(texto))
        except Exception as exc:
            primeira = str(exc).splitlines()[0] if str(exc) else str(exc)
            return [{"path": "_graph/%s" % rotulo,
                     "warning": ("generator_output_unparseable: o proprio "
                                 "motor emitiu YAML que o parser estrito "
                                 "recusa (%s). Um gerador que nao valida o "
                                 "que produz exporta a falha para o consumidor "
                                 "mais distante." % primeira)}]
        if len(docs) != 2:
            return [{"path": "_graph/%s" % rotulo,
                     "warning": ("generator_output_unparseable: a projecao tem "
                                 "%d documento(s) e o contrato declara DOIS "
                                 "(header + corpo). Um consumidor que espera a "
                                 "forma declarada le a metade errada."
                                 % len(docs))}]
        if not all(isinstance(d, dict) for d in docs):
            return [{"path": "_graph/%s" % rotulo,
                     "warning": ("generator_output_unparseable: um dos dois "
                                 "documentos da projecao nao e mapeamento — o "
                                 "contrato declara header e corpo, ambos "
                                 "chaveados.")}]
        return []
    out = []
    for n, linha in enumerate(texto.splitlines(), 1):
        if "\t" in linha:
            out.append({"path": "_graph/%s" % rotulo,
                        "warning": ("generator_output_unparseable: tabulacao "
                                    "na linha %d — YAML proibe tab na "
                                    "indentacao." % n)})
            continue
        m = re.match(r"^\s*(?:- )?[A-Za-z_][A-Za-z0-9_.-]*:\s(.+)$", linha)
        if not m:
            continue
        valor = m.group(1).strip()
        if valor[:1] in ('"', "'", "[", "{", "|", ">") or valor.startswith("#"):
            continue
        if '"' in valor or valor.startswith("*") or valor.startswith("&"):
            out.append({"path": "_graph/%s" % rotulo,
                        "warning": ("generator_output_unparseable: escalar NAO "
                                    "citado com caractere que o parser estrito "
                                    "recusa, na linha %d. `yaml_scalar` existe "
                                    "para isto e nao foi usada aqui." % n)})
    return out[:5]


def _emit_omitted_fields_lines(kind):
    """As tres linhas que separam `nao existe` de `nao foi projetado`."""
    itens = _PROJECTION_OMITTED.get(kind) or ()
    if not itens:
        return ["omitted_fields: []"]
    out = ["# Campos do `.db` AUSENTES desta projecao. A ausencia aqui NAO e",
           "# valor nulo: derivar estado da falta de um destes campos produz um",
           "# numero plausivel e errado, sempre para MAIS.",
           "omitted_fields:"]
    for campo, razao in itens:
        out.append(f"  - field: {yaml_scalar(campo)}")
        out.append(f"    reason: {yaml_scalar(razao)}")
        out.append("    read_from: \"_graph/brain.db\"")
    return out


def _emit_header_lines(header, kind):
    """Cabecalho comum das duas projecoes (schema 1.3; `omitted_fields` 1.15)."""
    out = [
        f"schema_version: {yaml_scalar(SCHEMA_VERSION)}",
        f"generator: {yaml_scalar(GENERATOR)}",
        f"project_slug: {yaml_scalar(header['project_slug'])}",
        f"generated_at: {yaml_scalar(header['generated_at'])}",
        f"generated_by: {yaml_scalar(header['generated_by'])}",
        f"generator_run_id: {yaml_scalar(header['run_id'])}",
    ]
    if kind == "edges":
        out.append("active_track:")
        out.append(f"  type: {yaml_scalar(header['active_track_type'])}")
        out.append(f"  branch_slug: {yaml_scalar(header['active_track_branch_slug'])}")
        t = header["totals"]
        out.append("totals:")
        out.append(f"  edges_total: {yaml_scalar(t['edges_total'])}")
        out.append("  edges_by_type:")
        for et in sorted(t["edges_by_type"]):
            out.append(f"    {et}: {yaml_scalar(t['edges_by_type'][et])}")
        if not t["edges_by_type"]:
            out[-1] = "  edges_by_type: {}"
        out.append("  edges_by_status:")
        for stt in ("valid", "stale", "broken"):
            out.append(f"    {stt}: {yaml_scalar(t['edges_by_status'].get(stt, 0))}")
        out.append(f"  artifacts_indexed: {yaml_scalar(t['artifacts_indexed'])}")
        out.append(f"  edge_types_declared: {yaml_scalar(len(EDGE_TYPES))}")
    else:
        # v1.154.0 — o index.yaml nao emitia `active_track` nem totals: quem o
        # le SOZINHO nao distinguia "trunk, logo `shadowed_in_branch: []` e
        # vazio por definicao" de "quebrou", e `orphan_artifacts: []` nao tinha
        # denominador no mesmo arquivo (EMPTY_EXTRACTION_INVARIANT — as duas
        # superficies que o proprio invariante nomeia desde v1.98.0).
        out.append("active_track:")
        out.append(f"  type: {yaml_scalar(header['active_track_type'])}")
        out.append("  branch_slug: "
                   f"{yaml_scalar(header['active_track_branch_slug'])}")
        t = header.get("totals") or {}
        out.append("totals:")
        out.append(f"  edges_total: {yaml_scalar(t.get('edges_total', 0))}")
        out.append("  artifacts_indexed: "
                   f"{yaml_scalar(t.get('artifacts_indexed', 0))}")
        out.append("  edge_types_declared: "
                   f"{yaml_scalar(len(EDGE_TYPES))}")
        out.append('source_snapshot: "_graph/edges.yaml"')
    out += _emit_omitted_fields_lines(kind)
    return out


def _emit_json_list(key, raw, indent):
    """Projeta uma coluna TEXT que guarda JSON de lista (validation_errors /
    validation_warnings) como lista YAML. Total: valor ilegivel vira `[]`."""
    try:
        vals = json.loads(raw) if raw else []
    except (ValueError, TypeError):
        vals = []
    if not isinstance(vals, list) or not vals:
        return [f"{indent}{key}: []"]
    out = [f"{indent}{key}:"]
    for v in vals:
        out.append(f"{indent}  - {yaml_scalar(v)}")
    return out


def _emit_core_node_extras(con, node_id):
    """v1.71.0 (Graph Integrity 360) — os 13 campos extras que o
    graph-snapshot-schema promete em `node_index["core:{id}"]` desde v1.8.0 e
    que ficavam so no `.db` (node_core_meta + node_pointed_from_anchors).

    Sem eles a query `core-artifacts` do `/brain-query` nao tinha produtor e o
    guard `branch_canonization_desync` (v1.69.0) era incomputavel a partir do
    index: o `core_index` carrega uma CONTAGEM de anchors, nao os anchors, e seu
    rollup de track e trunk-dominante — exatamente o estado ruim (anchors de
    trunk e de branch coexistindo apos um merge) ficava invisivel. Aqui os
    `pointed_from_anchors[]` viajam inteiros."""
    row = con.execute(
        "SELECT core_artifact_id, core_kind, canonical_topic, created_at, "
        "last_updated_at, briefing_version_at_creation, "
        "briefing_version_at_last_update, pointed_from_briefing, "
        "incoming_anchors_count, outgoing_anchors_count, validation_errors, "
        "validation_warnings FROM node_core_meta WHERE node_id=?",
        (node_id,)).fetchone()
    if not row:
        return []
    (cid, kind, topic, created, updated, bvc, bvlu, pfb, inc, outg,
     verr, vwarn) = row
    out = [
        f"    core_artifact_id: {yaml_scalar(cid)}",
        f"    core_kind: {yaml_scalar(kind)}",
        f"    canonical_topic: {yaml_scalar(topic)}",
        f"    created_at: {yaml_scalar(created)}",
        f"    last_updated_at: {yaml_scalar(updated)}",
        f"    briefing_version_at_creation: {yaml_scalar(bvc)}",
        f"    briefing_version_at_last_update: {yaml_scalar(bvlu)}",
        f"    pointed_from_briefing: {yaml_scalar(bool(pfb))}",
    ]
    anchors = [r[0] for r in con.execute(
        "SELECT anchor_path FROM node_pointed_from_anchors WHERE node_id=? "
        "ORDER BY anchor_path", (node_id,)).fetchall()]
    if anchors:
        out.append("    pointed_from_anchors:")
        out += [f"      - {yaml_scalar(a)}" for a in anchors]
    else:
        out.append("    pointed_from_anchors: []")
    out.append(f"    incoming_anchors_count: {yaml_scalar(inc or 0)}")
    out.append(f"    outgoing_anchors_count: {yaml_scalar(outg or 0)}")
    out += _emit_json_list("validation_errors", verr, "    ")
    out += _emit_json_list("validation_warnings", vwarn, "    ")
    return out


def compute_shadowed_in_branch(con, track_type, branch_slug):
    """v1.71.0 (Graph Integrity 360) — sombreamento branch x trunk, declarado no
    graph-snapshot-schema desde v0.4.0 e sem produtor desde a reescrita do
    emitter (~30 consumidores liam uma chave que nunca era emitida).

    Um artefato de branch SOMBREIA seu gemeo de trunk (mesmo path menos o
    segmento `branches/{NNN}-{slug}/` — pista esparsa, §5). Para cada par
    conta os edges que SAEM de cada lado e diffa por `(to, type)`:
    `added` = edges da branch sem contraparte no trunk; `removed` = edges do
    trunk sem contraparte na branch. So e computavel depois de B-1 (antes disso
    todo edge carregava a track ATIVA, e o lado do trunk seria indistinguivel
    do lado da branch).

    Escopo: SO a branch ativa (§8 invariante 2 — nunca cruzar branches), e so
    quando a track ativa e branch; numa sessao de trunk devolve [] (a chave
    continua sendo emitida, vazia — chaves de contrato sao totais). Devolve
    lista ordenada por (artifact, branch_artifact) — deterministica."""
    if track_type != "branch" or not branch_slug:
        return []
    files = {r[0] for r in con.execute("SELECT path FROM files")}
    by_from = {}
    for eid, frm, to, etype in con.execute(
            "SELECT id, from_path, to_path, type FROM edges ORDER BY id"):
        by_from.setdefault(frm, []).append((to, etype, eid))
    out = []
    for path in sorted(files):
        track, slug, _legacy = track_of_path(path)
        if track != "branch" or slug != branch_slug:
            continue
        twin = trunk_twin_of_branch_path(path)
        if not twin or twin not in files:
            continue
        b_edges = by_from.get(path, [])
        t_edges = by_from.get(twin, [])
        b_keys = {(to, ty) for to, ty, _eid in b_edges}
        t_keys = {(to, ty) for to, ty, _eid in t_edges}
        out.append({
            "artifact": twin,
            "branch_artifact": path,
            "branch_slug": slug,
            "trunk_edge_count": len(t_edges),
            "branch_edge_count": len(b_edges),
            "added": sorted(eid for to, ty, eid in b_edges
                            if (to, ty) not in t_keys),
            "removed": sorted(eid for to, ty, eid in t_edges
                              if (to, ty) not in b_keys),
        })
    return sorted(out, key=lambda e: (e["artifact"], e["branch_artifact"]))



def build_transversal_decision_index(fm_by_path):
    """As TRES contagens da decisao transversal (v1.141.0).

    **O denominador e o conjunto que a LENTE declarou transversal — nunca o
    catalogo de eixos.** O catalogo tem 1.546 entradas; um detector sobre ele
    dispararia em quase todo o corpus, e um contra-cheque que dispara em 92% do
    corpus **nao e contra-cheque: e ruido**, e ensina o operador a ignora-lo.
    O conjunto declarado e opt-in, pequeno, e o unico em que a ausencia e
    inequivocamente um defeito.

    E ele NAO bloqueia. A auditoria que originou esta medicao provou que **ID
    ausente != decisao perdida**: de 12 casos amostrados, 6 tinham a substancia
    presente e so o identificador ausente. Bloquear sobre um numero que mistura
    duas populacoes com curas opostas seria repetir o defeito que ele mede.
    """
    declared, cited, waived = {}, set(), []
    for rel, fm in sorted((fm_by_path or {}).items()):
        raw = (fm or {}).get("_raw") or ""
        if not raw:
            continue
        # lado DECLARADO — as lentes
        for it in _list_of_maps(raw, "transversal_decisions") or []:
            ax = it.get("axis_id")
            if ax:
                declared.setdefault(str(ax), rel)
        # lado CITADO — as specs, via `transversal_bindings.lens_decisions`
        if "lens_decisions:" not in raw:
            continue
        blk, base = [], None
        for line in raw.splitlines():
            m0 = re.match(r"^(\s*)lens_decisions\s*:", line)
            if m0 and base is None:
                base = len(m0.group(1))
                continue
            if base is None:
                continue
            if not line.strip():
                blk.append(line)
                continue
            # fim do sub-bloco: a indentacao volta ao nivel da chave ou acima.
            # O nivel e DERIVADO da propria chave — fixar um numero de espacos
            # faria o leitor depender do estilo de quem escreveu o YAML.
            if len(line) - len(line.lstrip()) <= base:
                break
            blk.append(line)
        sub = "\n".join(blk)
        m = re.search(r"axis_ids\s*:\s*(.*)$", sub, re.M)
        if m:
            flow = _split_flow_sequence(_strip_inline_comment(m.group(1)))
            if flow:
                cited.update(x.strip().strip('"').strip("'") for x in flow)
            else:
                for ln in sub.splitlines():
                    mm = re.match(r"^\s*-\s*(.+?)\s*$", ln)
                    if mm and "lens-" in mm.group(1):
                        cited.add(mm.group(1).strip().strip('"').strip("'"))
        for ln in sub.splitlines():
            mm = re.search(r"axis_id\s*:\s*(.+?)\s*$", ln)
            if mm:
                waived.append(mm.group(1).strip().strip('"').strip("'"))
    uncited = sorted(a for a in declared if a not in cited and a not in waived)
    return {"declared": len(declared), "cited": len(cited & set(declared)),
            "waived": len(set(waived) & set(declared)), "uncited": uncited,
            "declared_by": declared}


# v1.144.0 — as lentes de SUPERFICIE. Uma fatia que constroi tela precisa ter
# aberto ao menos uma delas. Ver regra 22 do `slice-spec-schema` e §5.11.2 do
# `spec-reviewer`.
SURFACE_LENSES = ("lens-05", "lens-06", "lens-07", "lens-29", "lens-31")


def lens_governance(plugin_root=None):
    """classe -> lentes `primary`, lido da §2 de `_core/LENS_TERRITORY_MAP.md`.

    O mapa e a projecao read-only derivada dos blocos `governs:` dos 32
    schemas (`hooks/derive_lens_territory.py`). Ler dele — e nao dos schemas —
    e deliberado: e o artefato que o plugin publica PARA consumo, e ele carrega
    o invariante de que toda classe tem dono. Ler os 32 schemas aqui
    duplicaria o parser e criaria uma segunda verdade sobre o mesmo fato.

    Devolve `(mapa, fonte)`. `fonte` e `None` quando o arquivo nao esta
    acessivel — e nesse caso o indice reporta **nao medi**, nunca zero
    (`EMPTY_EXTRACTION_INVARIANT`: um zero de instrumento e indistinguivel de
    um zero de saude).
    """
    raiz = plugin_root or resolve_plugin_root()
    caminho = os.path.join(raiz, "_core", "LENS_TERRITORY_MAP.md")
    txt = _read_file(caminho)
    if not txt:
        return {}, None
    # A §2 e a leitura DIRETA (lente -> classes). A linha tem a forma
    #   | `lens-NN-slug` | onda | `classe`, `classe` | ... |
    # e a terceira coluna e a de `primary`, que e a unica que o gate cobra.
    m = re.search(r"^## 2\. Lente .*?$(.*?)^---", txt, re.S | re.M)
    if not m:
        return {}, None
    out = {}
    for ln in m.group(1).splitlines():
        mm = re.match(r"^\|\s*`(lens-\d\d)-[a-z0-9-]+`\s*\|\s*\d+\s*\|(.*?)\|",
                      ln)
        if not mm:
            continue
        n = int(mm.group(1).split("-")[1])
        for c in re.findall(r"`([a-z_]+)`", mm.group(2)):
            out.setdefault(c, []).append(n)
    return ({c: sorted(v) for c, v in out.items()},
            "_core/LENS_TERRITORY_MAP.md" if out else None)


_LENS_IN_PATH = re.compile(r"(?:^|/)lens-(\d\d)-")


def build_lens_coverage_index(fm_by_path, plugin_root=None):
    """A cobertura por LENTE (v1.153.0+) — quantas fatias abriram cada uma.

    **O numero que o relatorio produziu a mao e derivavel hoje.** As 14
    familias de `anchor_refs` ja emitem arestas tipadas
    `sdd/ -> modeling/wave-N/lens-NN-*.md`; faltava a conta. Medido a mao num
    corpus de 26 fatias: **165 pares (fatia, lente) distintos**, com sete
    lentes em **uma fatia cada (3%)** — custo, plataforma, release, conteudo,
    estrutural, times e experiencia — e **a onda 7 inteira** nesse patamar.

    **Nota de metodo, e ela e a razao de este indice ler o GRAFO.** A primeira
    medicao daquele corpus buscou `lens-NN` no TEXTO das fatias e achou 18% de
    ausencia; refeita contra as arestas tipadas, achou **84%**. *Mencao em
    prosa nao e ancora no grafo* — e o metodo errado era o mais facil de rodar.
    Por isso o numerador aqui sai de `anchor_refs.{familia}[].path`, que e o
    bloco estruturado que PRODUZ a aresta, e nunca de varredura de texto.

    **Os dois numeros, e por que o denominador pode ser `null`:**

      - `anchored_by` (numerador) — quantos artefatos SDD ancoram a lente.
        Derivavel em **qualquer** projeto, hoje, sem campo novo.
      - `slices_touching` (denominador) — quantas fatias tocam alguma classe
        que a lente governa como `primary`. Depende de `touches[]` (v1.153.0)
        e do mapa do plugin. **`null` quando nao ha o que medir** — nunca
        zero, porque um zero de instrumento e indistinguivel de um zero de
        saude (`EMPTY_EXTRACTION_INVARIANT`).

    `corpus_size` sai INDEPENDENTE dos dois: e o total de artefatos SDD do
    projeto, o segundo numero contra o qual conferir se a varredura rodou.

    **Nao bloqueia.** E medicao de corpus; o gate por fatia e o
    `lens_territory_gap` (`spec-reviewer` §5.11.3).
    """
    gov, gov_src = lens_governance(plugin_root)
    # que lentes cada classe cobra -> invertido: lente -> classes que ela detem
    classes_da_lente = {}
    for classe, lentes in gov.items():
        for n in lentes:
            classes_da_lente.setdefault(n, set()).add(classe)

    corpus, ancoras, toca = [], {}, {}
    for rel, fm in sorted((fm_by_path or {}).items()):
        if not (rel.startswith("sdd/") or rel.startswith("specs/")
                or "/sdd/" in rel or "/specs/" in rel):
            continue
        corpus.append(rel)
        vistas = set()
        for _fam in ANCHOR_REF_FAMILIES:
            for item in (fm.get("anchor_refs") or {}).get(_fam, []) or []:
                mm = _LENS_IN_PATH.search(str(item.get("path") or ""))
                if mm:
                    vistas.add(int(mm.group(1)))
        for n in vistas:
            ancoras.setdefault(n, set()).add(rel)
        # O `if it.get("class")` e LOAD-BEARING, nao defensivo: o `paths:`
        # aninhado de cada item produz entradas-fantasma `{"path": ...}` no
        # parser de lista-de-mapas (que nao le lista dentro de item). Sem o
        # filtro, cada caminho declarado viraria uma "classe" vazia e o
        # denominador contaria fatias que nao tocam nada.
        cls = {str(it.get("class")).strip()
               for it in (_list_of_maps((fm or {}).get("_raw") or "", "touches") or [])
               if it.get("class")}
        if cls:
            toca[rel] = cls

    por_lente = []
    for n in range(1, 33):
        detidas = classes_da_lente.get(n) or set()
        if gov_src and toca:
            denom = sum(1 for _, cs in toca.items() if cs & detidas)
        else:
            denom = None
        por_lente.append({
            "lens": n,
            "anchored_by": len(ancoras.get(n) or ()),
            "slices_touching": denom,
            "governs": sorted(detidas),
        })
    return {
        "governs_source": gov_src,
        "corpus_size": len(corpus),
        "slices_with_touches": len(toca),
        "distinct_pairs": sum(len(v) for v in ancoras.values()),
        "by_lens": por_lente,
    }


def build_surface_coverage_index(fm_by_path, core_fm_text=None):
    """A cobertura de SUPERFICIE (v1.144.0) — quantas telas tem dono.

    **A pergunta que ninguem fazia.** O plugin sabia perguntar *"esta fatia
    liftou o que devia?"* (por fatia) e nao sabia perguntar *"o produto tem N
    telas e o recorte produziu M fatias — quantas telas nenhuma fatia
    reivindicou?"* (pelo corpus). Medido num corpus de 26 fatias: 16 de 19
    fatias que construiram tela nao ancoraram lente de superficie nenhuma, e
    **80% dos arquivos de tela de producao** vieram delas.

    **O denominador e DECLARADO, nunca inferido.** Duas rotas, nesta ordem:

    1. `core/wireframes/{page}.md` canonizado — inventario human-gated de
       paginas (o `wireframe-extractor` faz gate na LISTA antes de detalhar).
       Da denominador **e** numerador: a aresta de `frontend_profile.anchor_to`
       (v1.144.0) diz quem reivindicou cada pagina.
    2. `lens-31#surfaces_catalog[]` — obrigatoriamente nao-vazio (regra 4 do
       `lens-31-schema`), presente sem nenhuma canonizacao. Da o denominador em
       ROTAS; o numerador **nao e mensuravel por esta rota**, porque
       `frontend_profile.anchor_to[]` enderecca documento e nao rota.

    **Sem nenhuma das duas, o indice NAO reporta zero.** Um zero de instrumento
    e indistinguivel de um zero de saude — `universe_source: null` diz "nao
    medi", que e a unica afirmacao verdadeira disponivel
    (`PRODUCER_BEFORE_CONSUMER_INVARIANT`, `sweep_zero_without_crosscheck`).

    **Nao bloqueia.** E medicao de corpus; o gate por fatia e o
    `surface_lens_unanchored` (`high`, `spec-reviewer` §5.11.2).
    """
    core_fm_text = core_fm_text or {}

    # --- denominador, rota 1: o inventario de paginas canonizado ---
    paginas = {}
    for rel in sorted(core_fm_text):
        if not rel.startswith("core/wireframes/") or not rel.endswith(".md"):
            continue
        base = os.path.basename(rel)
        if base == "README.md" or base.startswith("_"):
            continue
        m = re.search(r"(?m)^page_id\s*:\s*(.+?)\s*$", core_fm_text[rel] or "")
        pid = (m.group(1).strip().strip('"').strip("'") if m
               else base[:-3])
        paginas[rel] = pid

    universe_source = "core_wireframes" if paginas else None
    universe_size = len(paginas)

    # --- denominador, rota 2 (fallback): o catalogo de superficies da Lente 31 ---
    if universe_source is None:
        rotas = set()
        for rel, fm in sorted((fm_by_path or {}).items()):
            if "lens-31" not in rel:
                continue
            raw = (fm or {}).get("_raw") or ""
            for mm in re.finditer(r"(?m)^\s*route_pattern\s*:\s*(.+?)\s*$", raw):
                rotas.add(mm.group(1).strip().strip('"').strip("'"))
        if rotas:
            universe_source = "lens_31_surfaces"
            universe_size = len(rotas)

    # --- numerador + o lado das fatias ---
    reivindicados, req_true, undeclared, unanchored = set(), 0, 0, []
    for rel, fm in sorted((fm_by_path or {}).items()):
        raw = (fm or {}).get("_raw") or ""
        if not raw or not rel.startswith("sdd/"):
            continue
        m = re.search(r"(?m)^\s*frontend_required\s*:\s*(\S+)", raw)
        if m is None:
            # so conta como omissao quem E uma spec de fatia.
            if re.search(r"(?m)^\s*(tests_required|slice_id)\s*:", raw):
                undeclared += 1
            continue
        if _strip_inline_comment(m.group(1)).strip().lower() != "true":
            continue
        req_true += 1
        # A fatia abriu ALGUMA lente de superficie? Ler SO as linhas `path:`
        # de `anchor_refs` — varrer o bloco inteiro deixaria uma mencao em
        # prosa no campo `what:` satisfazer a exigencia, e uma ancora que
        # existe so na descricao nao e ancora.
        _paths = re.findall(r"(?m)^\s*-?\s*path\s*:\s*(.+?)\s*$",
                            "\n".join(_block_lines(raw, "anchor_refs")))
        if not any(l in _p for _p in _paths for l in SURFACE_LENSES):
            unanchored.append(rel)
        # o que ela reivindicou
        for alvo in _list_of_scalars(
                "\n".join(l.lstrip() for l in _block_lines(raw,
                                                           "frontend_profile")),
                "anchor_to"):
            alvo = (alvo or "").strip()
            if "/" not in alvo:
                continue
            stem = os.path.basename(alvo.split("#", 1)[0])
            reivindicados.add(stem)

    if universe_source == "core_wireframes":
        sem_dono = sorted(pid for rel, pid in paginas.items()
                          if os.path.basename(rel) not in reivindicados)
        claimed = universe_size - len(sem_dono)
    else:
        # numerador NAO mensuravel por esta rota — declarar, nunca zerar.
        sem_dono, claimed = [], None

    return {
        "universe_source": universe_source,
        "universe_size": universe_size,
        "claimed": claimed,
        "unclaimed": sem_dono,
        "slices_frontend_required": req_true,
        "slices_frontend_undeclared": undeclared,
        "slices_surface_unanchored": sorted(unanchored),
    }


def emit_index_yaml(con, header, dependency_cycles=None, core_index=None,
                    immutable_paths=None, thresholds=None,
                    transversal_decision_index=None,
                    surface_coverage_index=None,
                    lens_coverage_index=None):
    """Projeta index.yaml enxuto das VIEWs/tabelas do .db.
    dependency_cycles (A8): lista de ciclos (cada = lista de paths); se None,
    computa via detect_dependency_cycles(con).
    core_index (v1.64.0): roster de todo core/ (canonizado + pre-canonical) via
    build_core_index(repo_root); enumeracao pura de headers, computada no
    rebuild (pre-canonical nao vive no .db). Se None, emite `core_index: []`."""
    lines = ["---"]
    lines += _emit_header_lines(header, kind="index")
    lines.append("---")
    lines.append("")

    # node_index
    lines.append("node_index:")
    nrows = con.execute(
        "SELECT node_id, current_path, track, branch_slug, last_seen_run_id, "
        "canonical_description FROM nodes ORDER BY node_id").fetchall()
    if not nrows:
        lines[-1] = "node_index: {}"
    for node_id, cp, tr, bs, lsr, cd in nrows:
        lines.append(f"  {yaml_scalar(node_id)}:")
        lines.append(f"    current_path: {yaml_scalar(cp)}")
        pp = con.execute(
            "SELECT path FROM node_previous_paths WHERE node_id=? ORDER BY ord",
            (node_id,)).fetchall()
        if pp:
            lines.append("    previous_paths:")
            for (p,) in pp:
                lines.append(f"      - {yaml_scalar(p)}")
        else:
            lines.append("    previous_paths: []")
        lines.append(f"    track: {yaml_scalar(tr)}")
        lines.append(f"    branch_slug: {yaml_scalar(bs)}")
        lines.append(f"    last_seen_run_id: {yaml_scalar(lsr)}")
        if cd:
            lines.append(f"    canonical_description: {yaml_scalar(cd)}")
        if node_id.startswith("core:"):
            lines += _emit_core_node_extras(con, node_id)

    # forward_index / reverse_index
    lines += _emit_adjacency(con, "forward_index", "v_forward_index", "to")
    lines += _emit_adjacency(con, "reverse_index", "v_reverse_index", "from")

    # brokenness_index
    lines.append("brokenness_index:")
    for status in ("valid", "stale", "broken"):
        if status == "valid":
            continue
        rows = con.execute(
            "SELECT artifact, edge_id, \"to\", cause FROM v_brokenness "
            "WHERE status=? ORDER BY edge_id", (status,)).fetchall()
        lines.append(f"  {status}:")
        if not rows:
            lines[-1] = f"  {status}: []"
        for art, eid, to, cause in rows:
            lines.append(f"    - edge_id: {yaml_scalar(eid)}")
            lines.append(f"      from: {yaml_scalar(art)}")
            lines.append(f"      to: {yaml_scalar(to)}")
            if cause:
                lines.append(f"      cause: {yaml_scalar(cause)}")

    # edges_by_type (mapa type -> lista de ids)
    lines.append("edges_by_type:")
    et_rows = con.execute(
        "SELECT type, id FROM edges ORDER BY type, id").fetchall()
    by_type = {}
    for etype, eid in et_rows:
        by_type.setdefault(etype, []).append(eid)
    if not by_type:
        lines[-1] = "edges_by_type: {}"
    for etype in sorted(by_type):
        lines.append(f"  {etype}:")
        for eid in by_type[etype]:
            lines.append(f"    - {yaml_scalar(eid)}")

    # orphan_artifacts
    orphans = [r[0] for r in con.execute(
        "SELECT artifact FROM v_orphans ORDER BY artifact").fetchall()]
    lines.append("orphan_artifacts:")
    if not orphans:
        lines[-1] = "orphan_artifacts: []"
    for o in orphans:
        lines.append(f"  - {yaml_scalar(o)}")

    # cohesive_sets
    cs_rows = con.execute(
        "SELECT cohesive_set_id, parent, split_axis, total_parts "
        "FROM cohesive_sets ORDER BY cohesive_set_id").fetchall()
    lines.append("cohesive_sets:")
    if not cs_rows:
        lines[-1] = "cohesive_sets: {}"
    for cs_id, parent, axis, tp in cs_rows:
        lines.append(f"  {yaml_scalar(cs_id)}:")
        lines.append(f"    parent: {yaml_scalar(parent)}")
        lines.append(f"    split_axis: {yaml_scalar(axis)}")
        lines.append(f"    total_parts: {yaml_scalar(tp)}")
        parts = con.execute(
            "SELECT part_path FROM cohesive_set_parts WHERE cohesive_set_id=? "
            "ORDER BY ord", (cs_id,)).fetchall()
        lines.append("    parts:")
        for (p,) in parts:
            lines.append(f"      - {yaml_scalar(p)}")

    # canonical_divergences_index (v1.71.0) — sombreamento branch x trunk.
    # Chave de contrato TOTAL: emitida sempre; `shadowed_in_branch: []` numa
    # sessao de trunk. Consumida por wave-reviewer/spec-reviewer (5.3),
    # decision-axes-gate, phase-2-orchestrator, ~20 lentes e `/brain-query
    # shadowed`. So computavel depois da track path-derivada dos edges (B-1).
    lines.append("canonical_divergences_index:")
    shadowed = compute_shadowed_in_branch(
        con, header.get("active_track_type"),
        header.get("active_track_branch_slug"))
    lines.append("  shadowed_in_branch:")
    if not shadowed:
        lines[-1] = "  shadowed_in_branch: []"
    for sh in shadowed:
        lines.append(f"    - artifact: {yaml_scalar(sh['artifact'])}")
        lines.append("      branch_artifact: "
                     f"{yaml_scalar(sh['branch_artifact'])}")
        lines.append(f"      branch_slug: {yaml_scalar(sh['branch_slug'])}")
        lines.append("      trunk_edge_count: "
                     f"{yaml_scalar(sh['trunk_edge_count'])}")
        lines.append("      branch_edge_count: "
                     f"{yaml_scalar(sh['branch_edge_count'])}")
        lines.append("      diff:")
        lines.append("        added:")
        if not sh["added"]:
            lines[-1] = "        added: []"
        for eid in sh["added"]:
            lines.append(f"          - {yaml_scalar(eid)}")
        lines.append("        removed:")
        if not sh["removed"]:
            lines[-1] = "        removed: []"
        for eid in sh["removed"]:
            lines.append(f"          - {yaml_scalar(eid)}")

    # *_transitions (A2) — delta per-run projetado da tabela transitions
    # (JOIN edges para from/to). VOLATEIS (detected_at_run_id/previous_run_id):
    # nao entram na asserção de idempotencia. Consumidos por spec-reviewer,
    # wave-reviewer, impl-reviewer, impl-executor, gap-radar, brain-trend.
    for yaml_key, kind in (("stale_transitions", "stale"),
                           ("broken_transitions", "broken"),
                           ("resolved_transitions", "resolved")):
        lines.append(f"{yaml_key}:")
        trows = con.execute(
            "SELECT t.edge_id, e.from_path, e.to_path, t.transition, t.run_id, "
            "t.previous_status, t.previous_run_id, t.cause "
            "FROM transitions t JOIN edges e ON e.id = t.edge_id "
            "WHERE t.kind = ? ORDER BY t.edge_id", (kind,)).fetchall()
        if not trows:
            lines[-1] = f"{yaml_key}: []"
        for (eid, frm, to, trans, rid, pstatus, prid, cause) in trows:
            lines.append(f"  - edge_id: {yaml_scalar(eid)}")
            lines.append(f"    from: {yaml_scalar(frm)}")
            lines.append(f"    to: {yaml_scalar(to)}")
            lines.append(f"    transition: {yaml_scalar(trans)}")
            lines.append(f"    detected_at_run_id: {yaml_scalar(rid)}")
            lines.append(f"    previous_status: {yaml_scalar(pstatus)}")
            lines.append(f"    previous_run_id: {yaml_scalar(prid)}")
            if cause:
                lines.append(f"    cause: {yaml_scalar(cause)}")

    # v1.103.0 — os paths cujo CONTEUDO mudou nesta rodada (sha diferente da
    # rodada anterior). E o insumo de `content_touched`: sem ele, o piso de
    # conteudo diz apenas "houve mudanca em algum lugar do conjunto", e 45
    # linhas de igual aparencia obrigam a abrir 45 arquivos para achar o que 4
    # responderiam.
    # core_drift_summary (v1.103.0) — o rollup POR TEMA.
    #
    # O `core_drift_index` e por **aresta**, e por isso a MESMA defasagem
    # produz 186 linhas num tema e 17 noutro. A multiplicidade medida vai de
    # **1,0x a 3,7x** aresta por artefato — e ela e funcao de quao bem o tema
    # foi ancorado.
    #
    # A consequencia inverte o incentivo: **quem ancora melhor aparece pior**.
    # Um tema com uma ancora por secao (o que o plugin pede) produz um bloco de
    # centenas de linhas; um tema ancorado uma vez no README produz tres. O
    # operador que le o indice conclui, olhando o tamanho, que o primeiro esta
    # em pior estado — quando ele esta em estado melhor, medido pelo unico
    # criterio que importa aqui, que e rastreabilidade.
    #
    # O rollup nao substitui o indice (a aresta continua sendo a unidade de
    # reparo): ele responde a pergunta que o indice nao respondia — *"quais
    # TEMAS estao atrasados, e quanto?"* — com tres numeros por tema, sendo o
    # `max_magnitude` o unico comparavel entre temas.
    # os mesmos defaults de `parse_core_drift_thresholds` — a severidade do
    # rollup nao pode depender de o chamador ter lembrado de passar.
    thresholds = thresholds or {"medium_min_minor": 1, "high_min_minor": 2,
                                "critical_min_major": 1}
    lines.append("core_drift_summary:")
    cs_rows = con.execute(
        # v1.108.0 — o agregado sai do SQL e vem para o Python.
        #
        # `MAX()` do SQLite sobre TEXTO compara lexicograficamente: ali
        # `"medium" > "high"` e `"info" > "critical"`. Um artefato com uma
        # aresta `high` e uma `medium` devolvia **`medium`**; com `info` e
        # `high`, devolvia **`info`**.
        #
        # E o mais desconfortavel: `_pior_severidade` foi escrito na v1.103.0
        # EXATAMENTE para evitar isso, e era aplicado so ENTRE artefatos —
        # nunca DENTRO. O mesmo vale para `_magnitude_lider` ("9 minors" >
        # "10 minors"). O helper certo existia e cobria metade do caminho.
        "SELECT to_node_id, \"to\", track, branch_slug, "
        "drift_magnitude, drift_severity "
        "FROM v_core_drift "
        "ORDER BY to_node_id, track, branch_slug").fetchall()
    if not cs_rows:
        lines[-1] = "core_drift_summary: []"
    _por_tema = {}
    for (tnid, to_path, tr, bsl, mmag, msev) in cs_rows:
        eb = 1                     # uma linha por ARESTA (o GROUP BY saiu)
        tema = (to_path or "").split("/")[1] if (to_path or "").startswith("core/") \
            else (tnid or "")
        chave = (tema, tr, bsl)
        ag = _por_tema.setdefault(chave, {"artifacts": set(), "edges": 0,
                                          "max_mag": None, "max_mag_n": -1,
                                          "max_sev": None})
        ag["artifacts"].add(to_path)
        ag["edges"] += int(eb or 0)
        # `drift_magnitude` e TEXTO ("2 minors behind"), entao nem `MAX()` do
        # SQLite nem `max()` de Python o ordenam corretamente — a comparacao
        # seria lexicografica, e ali "10 minors" < "2 minors". A ordenacao e
        # pelo inteiro lider; o texto integral e o que viaja, porque e ele que
        # o consumidor exibe.
        _n = _magnitude_lider(mmag)
        if _n > ag["max_mag_n"]:
            ag["max_mag_n"], ag["max_mag"] = _n, mmag
        if msev:
            ag["max_sev"] = _pior_severidade(ag["max_sev"], msev)
    # v1.108.0 — a ordem emitida e por SEVERIDADE, decrescente.
    #
    # O self-test afirmava "ordena por severidade CANONICA" desde a v1.103.0 e
    # o codigo ordenava **alfabeticamente** — o teste exercitava o comparador e
    # nunca a saida. Uma afirmacao em prosa dentro do proprio aparato de
    # verificacao, sem lastro, e a assinatura de
    # `_core/SCHEMA_FIXTURE_INVARIANT.md`.
    def _ordem(ch):
        ag = _por_tema[ch]
        sev = _severidade_por_magnitude(ag["max_mag_n"], thresholds)
        return (-_SEV_RANK.get(sev, -1), -ag["max_mag_n"], ch)
    for (tema, tr, bsl) in sorted(_por_tema, key=_ordem):
        ag = _por_tema[(tema, tr, bsl)]
        lines.append(f"  - theme: {yaml_scalar(tema)}")
        lines.append(f"    track: {yaml_scalar(tr)}")
        lines.append(f"    branch_slug: {yaml_scalar(bsl)}")
        lines.append(f"    artifacts_behind: {len(ag['artifacts'])}")
        lines.append(f"    edges_behind: {ag['edges']}")
        lines.append(f"    max_magnitude: {yaml_scalar(ag['max_mag'])}")
        # v1.108.0 — a severidade do TEMA deriva da MAGNITUDE, e nao do MAX
        # das severidades por aresta.
        #
        # Medido: dez temas EXATAMENTE a mesma distancia de versao (todos
        # `1 minor + 1 patch behind`) sairam com severidades diferentes —
        # quatro `medium` e seis `info`. O corte nao acompanhava o atraso,
        # porque nao havia variacao no atraso: ele acompanhava
        # `edges_per_artifact`.
        #
        # O mecanismo: a severidade por aresta nasce da escada de versao e
        # depois e **pisada para `info`** pelo piso de conteudo (v1.89.0)
        # quando a secao ancorada nao mudou. `MAX` sobre N arestas e
        # monotonicamente nao-decrescente — acrescentar aresta nunca abaixa o
        # maximo. Entao **P(tema sair `medium`) cresce com N**, e N e o numero
        # de ancoras: um tema ancorado secao a secao (o que o plugin PEDE)
        # precisa que UMA de suas dezenas de secoes tenha mudado; um ancorado
        # uma vez no README precisa que a unica dele tenha mudado.
        #
        # Ha um segundo eixo, tambem alheio a versao: ancora com `#secao` so
        # escapa do piso com `semantic_drift`; ancora de arquivo inteiro escapa
        # tambem com `content_changed` — qualquer edicao em qualquer ponto.
        # Quem ancora GROSSO tem criterio de escape mais frouxo.
        #
        # O resultado inverte o incentivo **dentro do proprio rollup que foi
        # criado para corrigi-lo**: `edges_per_artifact` entrou na v1.103.0
        # para explicar por que quem ancora melhor produz bloco maior, e
        # `max_severity` continuava contaminado pela mesma multiplicidade.
        #
        # A correcao separa as duas perguntas, que sao diferentes:
        #   `severity`            -> QUAO URGENTE (funcao so da distancia de versao)
        #   `edges_behind` /      -> QUAO GRANDE e o reparo
        #   `artifacts_behind` /
        #   `edges_per_artifact`
        # Somar as duas num escalar unico apaga as duas.
        lines.append("    severity: "
                     + yaml_scalar(_severidade_por_magnitude(
                         ag["max_mag_n"], thresholds)))
        # `max_severity_observed` PERMANECE, como telemetria do piso de
        # conteudo: ele responde "alguma ancora deste tema de fato se moveu?",
        # que e informacao real — desde que nao seja lida como urgencia.
        lines.append("    max_severity_observed: "
                     + yaml_scalar(ag['max_sev']))
        # A multiplicidade e o dado que explica o tamanho do bloco no indice —
        # e ela e uma propriedade do ANCORAMENTO, nunca do atraso.
        lines.append("    edges_per_artifact: "
                     + str(round(ag["edges"] / max(1, len(ag["artifacts"])), 2)))

    # core_drift_index (A1) — projetado de v_core_drift (subconjunto
    # DETERMINISTICO version-based; drift_magnitude_days + severidade-por-tempo
    # sao overlay de leitura do consumidor, NAO materializados — a view exclui).
    # v1.69.0 — `track`/`branch_slug` DERIVADOS por-anchor (o edge sabe de qual
    # anchor veio); num anchor de branch, `briefing_version_current` e a versao
    # do BRANCH-BRIEFING (fallback trunk), nao a do trunk.
    lines.append("core_drift_index:")
    cd_rows = con.execute(
        "SELECT edge_id, \"from\", from_section, \"to\", to_node_id, "
        "track, branch_slug, "
        "briefing_version_current, core_artifact_briefing_version_at_last_update, "
        "drift_magnitude, drift_severity, drift_floored_by_content, "
        "(SELECT r.stale_reason FROM edges r "
        " WHERE r.from_path = v_core_drift.\"to\" "
        "   AND r.to_path = v_core_drift.\"from\" "
        "   AND r.type = 'empirical_anchor_reverse' LIMIT 1) AS rev_reason "
        "FROM v_core_drift ORDER BY edge_id").fetchall()
    if not cd_rows:
        lines[-1] = "core_drift_index: []"
    for (eid, frm, fsec, to, tnid, tr, bsl, bvc, cablu, mag, sev,
         floored, rev_reason) in cd_rows:
        lines.append(f"  - edge_id: {yaml_scalar(eid)}")
        lines.append(f"    from: {yaml_scalar(frm)}")
        lines.append(f"    from_section: {yaml_scalar(fsec)}")
        lines.append(f"    to: {yaml_scalar(to)}")
        lines.append(f"    to_node_id: {yaml_scalar(tnid)}")
        lines.append(f"    track: {yaml_scalar(tr)}")
        lines.append(f"    branch_slug: {yaml_scalar(bsl)}")
        lines.append(f"    briefing_version_current: {yaml_scalar(bvc)}")
        lines.append("    core_artifact_briefing_version_at_last_update: "
                     f"{yaml_scalar(cablu)}")
        lines.append(f"    drift_magnitude: {yaml_scalar(mag)}")
        lines.append(f"    drift_severity: {yaml_scalar(sev)}")
        # v1.89.0 — marca que o piso de CONTEUDO rebaixou a severidade. Sem
        # ela, `info` num tema muitos minors atras pareceria erro de calculo.
        if floored:
            lines.append("    drift_floored_by_content: true")
        # v1.103.0 — `content_touched`: o piso de conteudo e por ARQUIVO, e
        # essa granularidade e grossa demais para o que ele promete.
        #
        # Medido: **uma palavra** alterada numa secao-ancora escalou o piso em
        # **45 arquivos**, dos quais **41 nunca foram tocados**. O piso existe
        # para dizer "houve mudanca real de conteudo, nao so um `touch`" — e ele
        # respondia "houve mudanca real em algum lugar do conjunto".
        #
        # A correcao NAO e apertar o piso (isso reintroduziria o falso `info`
        # que a v1.89.0 removeu): e **reclassificar**. O piso continua valendo
        # para todo o conjunto — porque a fronteira do conjunto e real —, e a
        # marca distingue o arquivo cujo CONTEUDO mudou daquele que herdou a
        # classificacao de um irmao.
        #
        # Quem le o indice passa a poder ordenar por "o que mudou de fato"
        # primeiro. Sem isso, 45 linhas de igual aparencia obrigam a abrir 45
        # arquivos para achar o que 4 responderiam.
        # v1.103.0 — `content_touched`: o piso e por ARQUIVO, e essa
        # granularidade e grossa demais para o que ele promete.
        #
        # Medido: **uma palavra** alterada numa secao-ancora escalou o piso em
        # **45 arquivos**, dos quais **41 nunca foram tocados**. A correcao NAO
        # e apertar o piso — isso reintroduziria o falso `info` que a v1.89.0
        # removeu. E **reclassificar**: o piso continua valendo, e a marca
        # distingue o alvo cujo CONTEUDO se moveu daquele que apenas convive
        # com quem se moveu.
        #
        # A fonte e o `stale_reason` da aresta REVERSA, que ja esta carimbado
        # no `.db` — e nao o diff desta rodada. A distincao importa: a projecao
        # tem de ser funcao pura de estado carimbado, ou o golden deixa de ser
        # comparavel entre rodadas. (O self-test (d) pega exatamente isso.)
        lines.append("    content_touched: "
                     + ("true" if rev_reason in ("semantic_drift",
                                                 "content_changed")
                        else "false"))
        # v1.95.0 — rodada datada IMUTAVEL nao recebe acao sugerida.
        #
        # As duas saidas que a acao generica oferece nao existem para ela: o
        # artefato nao pode ser reescrito (a imutabilidade e o que o formato
        # existe para preservar) e o briefing ja absorveu o conteudo quando a
        # rodada aconteceu. Medido: das 692 linhas que o piso de conteudo
        # reduziu a 22, **as 22 eram exatamente as que nenhuma rodada futura
        # poderia reduzir** — `7 minor behind`, `4 minor behind`, monotonicas
        # para sempre. E o agravante: 16 delas cobravam uma rodada JA SUPERADA
        # pelo mecanismo que o proprio protocolo prescreve (rodada nova,
        # materializada horas antes). "Cobranca impossivel" se reconhece como
        # ruido; "cobranca de trabalho ja feito" convida a refaze-lo.
        if (immutable_paths or set()) and to in (immutable_paths or set()):
            lines.append("    drift_class: drift_by_design")
            lines.append(
                "    suggested_action: "
                + yaml_scalar("nenhuma — rodada datada IMUTAVEL: o artefato "
                              "nao e reescrito e o briefing ja absorveu o "
                              "conteudo no ato da rodada. Reconferir e o ato "
                              "de abrir uma rodada NOVA, nao de recarimbar "
                              "esta."))
        else:
            action = ("revisar se o briefing absorveu mudancas do core OU se o core "
                      f"precisa atualizar para {bvc}")
            lines.append(f"    suggested_action: {yaml_scalar(action)}")

    # core_index (v1.64.0) — roster DETERMINISTICO de todo core/ (canonizado +
    # pre-canonical), passado pelo rebuild (build_core_index). A idade em dias e
    # o nudge de canonizacao (>14/>30) sao overlay de LEITURA do curator, NAO
    # materializados (so created_at stampado entra). Alimenta a visao
    # pre-canonical do project-structure-curator + roster de radar/brain-query.
    lines.append("core_index:")
    if not core_index:
        lines[-1] = "core_index: []"
    for ci in (core_index or []):
        lines.append(f"  - path: {yaml_scalar(ci.get('path'))}")
        lines.append(f"    canonical_topic: {yaml_scalar(ci.get('canonical_topic'))}")
        lines.append(f"    core_artifact_id: {yaml_scalar(ci.get('core_artifact_id'))}")
        lines.append(f"    state: {yaml_scalar(ci.get('state'))}")
        lines.append(f"    created_at: {yaml_scalar(ci.get('created_at'))}")
        lines.append("    pointed_from_anchors_count: "
                     f"{yaml_scalar(ci.get('pointed_from_anchors_count'))}")
        # v1.69.0 — track/branch_slug DERIVADOS dos pointed_from_anchors[]
        # (rollup trunk-dominante; o artefato core/ em si segue global).
        lines.append(f"    track: {yaml_scalar(ci.get('track'))}")
        lines.append(f"    branch_slug: {yaml_scalar(ci.get('branch_slug'))}")
        lines.append(f"    archetype: {yaml_scalar(ci.get('archetype'))}")
        # v1.90.0 — quem RECONCILIA este tema. `manual` significa que nenhum
        # comando o atualiza: o drift dele e real e irremediavel por comando.
        lines.append(f"    maintained_by: {yaml_scalar(ci.get('maintained_by'))}")
        lines.append(f"    written_by: {yaml_scalar(ci.get('written_by'))}")
        lines.append(
            f"    reconciled_by: {yaml_scalar(ci.get('reconciled_by'))}")
        lines.append("    silence_canonization_alert: "
                     f"{yaml_scalar(ci.get('silence_canonization_alert'))}")
        lines.append("    canonization_alert_extended_until: "
                     f"{yaml_scalar(ci.get('canonization_alert_extended_until'))}")
        # v1.154.0 — computado-e-nao-projetado: o comentario de
        # `build_core_index` afirmava, desde a v1.100.0, que a aplicabilidade
        # "entra no INDICE" para `/status`, `gap-radar` e `impl-reviewer` — e
        # a emissao nunca aconteceu. Os leitores que o schema promete seguiam
        # sem rota, contra a doutrina read-from-snapshot-only. Idem
        # `open_p0_count` (v1.94.0) e `decided_not_materialized_count`
        # (v1.123.0), computados por artefato e visiveis so por efeito
        # colateral. E `inapplicable_areas_count` era 0 ESTRUTURAL ate a
        # v1.154.0 registrar as sub-chaves no vocabulario do extrator.
        lines.append("    immutable_run: "
                     f"{yaml_scalar(bool(ci.get('immutable_run')))}")
        lines.append("    applicability_status: "
                     f"{yaml_scalar(ci.get('applicability_status'))}")
        lines.append("    inapplicable_areas_count: "
                     f"{yaml_scalar(ci.get('inapplicable_areas_count', 0))}")
        lines.append("    open_p0_count: "
                     f"{yaml_scalar(ci.get('open_p0_count', 0))}")
        lines.append("    decided_not_materialized_count: "
                     f"{yaml_scalar(ci.get('decided_not_materialized_count', 0))}")

    # lens_portal_consultation_index (v1.65.0) — projecao DETERMINISTICA das
    # consultas de portal por lente: para cada lente com edges consults_canonical
    # de consultation_kind lens_portal_taxonomy / lens_portal_axis_cross, se cada
    # um esta presente + o outcome. Torna as checagens 5.11.1/2/3 do wave-reviewer
    # (contagem pura de edges) deterministicas, como dependency_cycles. As
    # semanticas (5.11.4 antipattern, 5.11.5 premature) ficam no LLM.
    lp = {}
    for frm, kind, outcome in con.execute(
            "SELECT e.from_path, m.consultation_kind, m.outcome "
            "FROM edges e JOIN edge_consults_meta m ON m.edge_id = e.id "
            "WHERE e.type = 'consults_canonical' AND m.consultation_kind IN "
            "('lens_portal_taxonomy', 'lens_portal_axis_cross') "
            "ORDER BY e.from_path, m.consultation_kind").fetchall():
        ent = lp.setdefault(frm, {"taxonomy": False, "axis_cross": False,
                                  "outcome": None})
        if kind == "lens_portal_taxonomy":
            ent["taxonomy"] = True
        elif kind == "lens_portal_axis_cross":
            ent["axis_cross"] = True
        if outcome and not ent["outcome"]:
            ent["outcome"] = outcome
    lines.append("lens_portal_consultation_index:")
    if not lp:
        lines[-1] = "lens_portal_consultation_index: {}"
    for frm in sorted(lp):
        ent = lp[frm]
        lines.append(f"  {yaml_scalar(frm)}:")
        lines.append(f"    taxonomy: {yaml_scalar(ent['taxonomy'])}")
        lines.append(f"    axis_cross: {yaml_scalar(ent['axis_cross'])}")
        lines.append(f"    outcome: {yaml_scalar(ent['outcome'])}")
        lines.append("    complete: "
                     f"{yaml_scalar(bool(ent['taxonomy'] and ent['axis_cross']))}")

    # v1.154.0 — o SEGUNDO NUMERO do indice de consulta de portal. O
    # `EMPTY_EXTRACTION_INVARIANT` (v1.98.0) nomeia esta superficie desde que
    # existe: um projeto com 32 lentes consultantes e um projeto onde o
    # extrator de `consults_canonical` quebrou produziam `{}` IDENTICO. O
    # denominador e o roster de lentes do proprio motor (`LENS_ROSTER`) — um
    # total declarado independentemente, nunca o proprio conjunto.
    lines.append("lens_portal_consultation_universe:")
    lines.append(f"  lens_roster_size: {yaml_scalar(len(LENS_ROSTER))}")
    lines.append(f"  lenses_consulting: {yaml_scalar(len(lp))}")

    # transversal_decision_index (v1.141.0) — as TRES contagens. O denominador
    # e o conjunto DECLARADO transversal pelas lentes, nunca o catalogo de 1.546
    # eixos: um detector sobre o catalogo inteiro disparia em quase todo o
    # corpus, e ruido ensina a ser ignorado.
    _tdi = transversal_decision_index or {"declared": 0, "cited": 0,
                                          "waived": 0, "uncited": []}
    lines.append("transversal_decision_index:")
    lines.append(f"  declared: {yaml_scalar(_tdi.get('declared', 0))}")
    lines.append(f"  cited: {yaml_scalar(_tdi.get('cited', 0))}")
    lines.append(f"  waived: {yaml_scalar(_tdi.get('waived', 0))}")
    _unc = _tdi.get("uncited") or []
    if not _unc:
        lines.append("  uncited: []")
    else:
        lines.append("  uncited:")
        for ax in _unc:
            lines.append(f"    - {yaml_scalar(ax)}")

    # surface_coverage_index (v1.144.0) — quantas TELAS tem dono.
    #
    # O plugin sabia perguntar "esta fatia liftou o que devia?" e nao sabia
    # perguntar "o produto tem N telas e quantas nenhuma fatia reivindicou?".
    # `universe_source: null` significa NAO MEDI — nunca zero, porque um zero
    # de instrumento e indistinguivel de um zero de saude. E `claimed: null`
    # quando o denominador veio da Lente 31: ela da rotas, e
    # `frontend_profile.anchor_to[]` endereca documento, nao rota.
    _sci = surface_coverage_index or {}
    lines.append("surface_coverage_index:")
    lines.append(f"  universe_source: {yaml_scalar(_sci.get('universe_source'))}")
    lines.append(f"  universe_size: {yaml_scalar(_sci.get('universe_size', 0))}")
    lines.append(f"  claimed: {yaml_scalar(_sci.get('claimed'))}")
    for _k in ("unclaimed", "slices_surface_unanchored"):
        _v = _sci.get(_k) or []
        if not _v:
            lines.append(f"  {_k}: []")
        else:
            lines.append(f"  {_k}:")
            for _it in _v:
                lines.append(f"    - {yaml_scalar(_it)}")
    lines.append("  slices_frontend_required: "
                 f"{yaml_scalar(_sci.get('slices_frontend_required', 0))}")
    lines.append("  slices_frontend_undeclared: "
                 f"{yaml_scalar(_sci.get('slices_frontend_undeclared', 0))}")

    # lens_coverage_index (v1.153.0) — quantas fatias abriram CADA lente.
    #
    # O `surface_coverage_index` acima mede UM eixo (as telas). Este mede os
    # 32, e o numero que ele produz e o que o relatorio de campo produziu a
    # mao: 165 pares (fatia, lente) distintos em 26 fatias, com sete lentes em
    # 3% e a onda 7 inteira nesse patamar.
    #
    # `slices_touching: null` significa NAO MEDI — o denominador depende de
    # `touches[]` (v1.153.0) e do mapa do plugin, e um zero de instrumento e
    # indistinguivel de um zero de saude. O `anchored_by`, esse, e derivavel
    # em qualquer projeto hoje, sem campo novo.
    _lci = lens_coverage_index or {}
    lines.append("lens_coverage_index:")
    lines.append("  governs_source: "
                 f"{yaml_scalar(_lci.get('governs_source'))}")
    lines.append(f"  corpus_size: {yaml_scalar(_lci.get('corpus_size', 0))}")
    lines.append("  slices_with_touches: "
                 f"{yaml_scalar(_lci.get('slices_with_touches', 0))}")
    lines.append("  distinct_pairs: "
                 f"{yaml_scalar(_lci.get('distinct_pairs', 0))}")
    _bl = _lci.get("by_lens") or []
    if not _bl:
        lines.append("  by_lens: []")
    else:
        lines.append("  by_lens:")
        for _e in _bl:
            lines.append(f"    - lens: {yaml_scalar(_e.get('lens'))}")
            lines.append("      anchored_by: "
                         f"{yaml_scalar(_e.get('anchored_by', 0))}")
            lines.append("      slices_touching: "
                         f"{yaml_scalar(_e.get('slices_touching'))}")
            _g = _e.get("governs") or []
            if not _g:
                lines.append("      governs: []")
            else:
                lines.append("      governs:")
                for _c in _g:
                    lines.append(f"        - {yaml_scalar(_c)}")

    # dependency_cycles (A8) — ciclos determinsiticos no subgrafo depends_on
    if dependency_cycles is None:
        dependency_cycles = detect_dependency_cycles(con)
    lines.append("dependency_cycles:")
    if not dependency_cycles:
        lines[-1] = "dependency_cycles: []"
    for cyc in dependency_cycles:
        for i, p in enumerate(cyc):
            lines.append((f"  - - {yaml_scalar(p)}" if i == 0
                          else f"    - {yaml_scalar(p)}"))

    return "\n".join(lines) + "\n"


def _emit_adjacency(con, yaml_key, view, other_col):
    """forward/reverse index: artifact -> [{edge_id, to|from, type}]."""
    out = [f"{yaml_key}:"]
    rows = con.execute(
        f"SELECT artifact, edge_id, \"{other_col}\", type FROM {view} "
        f"ORDER BY artifact, edge_id").fetchall()
    if not rows:
        out[-1] = f"{yaml_key}: {{}}"
        return out
    grouped = {}
    for art, eid, other, etype in rows:
        grouped.setdefault(art, []).append((eid, other, etype))
    for art in sorted(grouped):
        out.append(f"  {yaml_scalar(art)}:")
        for eid, other, etype in grouped[art]:
            out.append(f"    - edge_id: {yaml_scalar(eid)}")
            out.append(f"      {other_col}: {yaml_scalar(other)}")
            out.append(f"      type: {yaml_scalar(etype)}")
    return out


# ===========================================================================
# AGENTS.md — arvore + descricoes, SEM historia (passo 15)
# ===========================================================================
def generate_agents_md(con, header, node_desc):
    """Mapa textual do Brain: frontmatter graph_snapshot + Status do Grafo
    (state-only) + arvore + descricoes de 1 linha. node_desc: {path: desc}."""
    totals = header["totals"]
    paths = sorted(node_desc.keys())
    lines = [
        "---",
        f"generated_by: {GENERATOR}",
        "graph_snapshot:",
        "  source: _graph/brain.db",
        "  projections: [_graph/edges.yaml, _graph/index.yaml]",
        f"  run_id: {yaml_scalar(header['run_id'])}",
        f"  generated_at: {yaml_scalar(header['generated_at'])}",
        f"  edges_total: {yaml_scalar(totals['edges_total'])}",
        f"  artifacts_indexed: {yaml_scalar(totals['artifacts_indexed'])}",
        "---",
        "",
        f"# Mapa do Brain — {header['project_slug']}",
        "",
        "## Status do Grafo",
        "",
        f"- Run: `{header['run_id']}` ({header['generated_at']})",
        f"- Artefatos indexados: {totals['artifacts_indexed']}",
        f"- Edges: {totals['edges_total']} "
        f"(valid {totals['edges_by_status'].get('valid', 0)}, "
        f"stale {totals['edges_by_status'].get('stale', 0)}, "
        f"broken {totals['edges_by_status'].get('broken', 0)})",
        "- Fonte de query: `_graph/brain.db` — projecoes read-only "
        "`edges.yaml` + `index.yaml`.",
    ]
    # v1.159.0 — "Saude do grafo": a superficie que TODA sessao le exibia tres
    # contadores e nenhum dos 20 blocos do index (medido). Este bloco compacto
    # derruba a assimetria: o trabalho de medicao do motor ganha a superficie
    # passiva que faltava — drift pior, orfaos e devolucoes abertas, direto do
    # `.db` que este gerador ja recebe.
    try:
        _dr = con.execute(
            "SELECT drift_severity, COUNT(*) FROM v_core_drift "
            "GROUP BY drift_severity").fetchall()
    except Exception:
        _dr = []
    _dmap = {s: n for s, n in _dr if s}
    _pior = next((s for s in ("critical", "high", "medium", "info")
                  if _dmap.get(s)), None)
    try:
        _orf = con.execute("SELECT COUNT(*) FROM v_orphans").fetchone()[0]
    except Exception:
        _orf = 0
    try:
        _dev = con.execute(
            "SELECT COUNT(*) FROM edges WHERE type='finding_returned_to'"
        ).fetchone()[0]
        _fech = con.execute(
            "SELECT COUNT(*) FROM edges WHERE type='finding_closed_by'"
        ).fetchone()[0]
    except Exception:
        _dev, _fech = 0, 0
    lines += [
        "",
        "## Saude do grafo (v1.159.0+)",
        "",
        ("- Core drift: " + (
            f"pior severidade `{_pior}` ({_dmap.get(_pior)} ancora(s); "
            f"total {sum(_dmap.values())})" if _pior
            else "nenhuma ancora atrasada")),
        f"- Artefatos orfaos (sem aresta): {_orf}",
        (f"- Achados devolvidos: {_dev} — fechados declarados "
         f"(`finding_closed_by`): {_fech}"),
        "- Detalhe: `index.yaml` (20 blocos) e `/status`; tendencia: "
        "`/brain-trend`.",
        "",
        "## Arvore do Brain",
        "",
    ]
    lines += _emit_tree(paths, node_desc)
    lines.append("")
    return "\n".join(lines) + "\n"


def _emit_tree(paths, node_desc):
    """Arvore de diretorios deterministica a partir dos paths + descricoes."""
    out, seen_dirs = [], set()
    for path in paths:
        parts = path.split("/")
        for depth in range(len(parts) - 1):
            d = "/".join(parts[:depth + 1])
            if d not in seen_dirs:
                seen_dirs.add(d)
                out.append(f"{'  ' * depth}- **{parts[depth]}/**")
        depth = len(parts) - 1
        desc = node_desc.get(path)
        line = f"{'  ' * depth}- `{parts[-1]}`"
        if desc:
            line += f" — {desc}"
        out.append(line)
    return out


def ensure_symlink(dir_path):
    """Garante CLAUDE.md -> AGENTS.md (relativo, idempotente). Nunca sobrescreve
    arquivo real legado — devolve status para o report."""
    agents = os.path.join(dir_path, "AGENTS.md")
    claude = os.path.join(dir_path, "CLAUDE.md")
    if not os.path.exists(agents):
        return "no_agents_md"
    if os.path.islink(claude):
        if os.readlink(claude) == "AGENTS.md":
            return "ok"
        os.unlink(claude)
        os.symlink("AGENTS.md", claude)
        return "relinked"
    if os.path.exists(claude):
        return "real_file_present_skip"   # nao sobrescrever — avisar migrate
    try:
        os.symlink("AGENTS.md", claude)
        return "created"
    except OSError:
        return "symlink_unsupported"


# ===========================================================================
# .db — open / DDL / UPSERT (passo 10)
# ===========================================================================
def open_db(path):
    con = sqlite3.connect(path, timeout=5.0)
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA foreign_keys=ON")
    con.execute("PRAGMA busy_timeout=5000")
    return con


def apply_ddl(con):
    con.executescript(DDL)


def upsert_all(con, files, nodes, edges, cohesive_sets, snapshot, meta,
               stale_history, node_core_meta=None,
               node_pointed_from_anchors=None, transitions=None):
    """UPSERT completo numa transacao. files/nodes/edges: listas de dicts.
    node_core_meta: {node_id: meta} (A1 — namespace core:); node_pointed_from_
    anchors: {node_id: [anchor_path]}; transitions: lista de dicts de delta
    per-run (A2 — projetados como *_transitions[] no index.yaml)."""
    cur = con.cursor()
    cur.execute("BEGIN")
    cur.execute("DELETE FROM files")
    cur.executemany(
        "INSERT INTO files(path,sha256,mtime,last_seen_run_id,is_core) "
        "VALUES(?,?,?,?,?)",
        [(f["path"], f["sha256"], f["mtime"], f["last_seen_run_id"],
          f.get("is_core", 0)) for f in files])
    cur.execute("DELETE FROM node_previous_paths")
    cur.execute("DELETE FROM node_core_meta")
    cur.execute("DELETE FROM node_pointed_from_anchors")
    cur.execute("DELETE FROM nodes")
    for n in nodes:
        cur.execute(
            "INSERT INTO nodes(node_id,current_path,namespace,track,"
            "branch_slug,last_seen_run_id,canonical_description) "
            "VALUES(?,?,?,?,?,?,?)",
            (n["node_id"], n["current_path"], n["namespace"], n["track"],
             n.get("branch_slug"), n["last_seen_run_id"],
             n.get("canonical_description")))
        for pp in n.get("previous_paths", []):
            cur.execute(
                "INSERT INTO node_previous_paths(node_id,path,ord,"
                "renamed_at_run_id,renamed_at) VALUES(?,?,?,?,?)",
                (n["node_id"], pp["path"], pp["ord"],
                 pp.get("renamed_at_run_id"), pp.get("renamed_at")))
    # A1 — node_core_meta (todos os campos do header) + node_pointed_from_anchors
    for node_id, cm in (node_core_meta or {}).items():
        cur.execute(
            "INSERT INTO node_core_meta(node_id,core_artifact_id,core_kind,"
            "canonical_topic,created_at,last_updated_at,"
            "briefing_version_at_creation,briefing_version_at_last_update,"
            "pointed_from_briefing,incoming_anchors_count,outgoing_anchors_count,"
            "validation_errors,validation_warnings) "
            "VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (node_id, cm.get("core_artifact_id"), cm.get("core_kind"),
             cm.get("canonical_topic"), cm.get("created_at"),
             cm.get("last_updated_at"), cm.get("briefing_version_at_creation"),
             cm.get("briefing_version_at_last_update"),
             cm.get("pointed_from_briefing"), cm.get("incoming_anchors_count", 0),
             cm.get("outgoing_anchors_count", 0),
             cm.get("validation_errors", "[]"),
             cm.get("validation_warnings", "[]")))
    for node_id, anchors in (node_pointed_from_anchors or {}).items():
        for ap in anchors:
            cur.execute(
                "INSERT OR IGNORE INTO node_pointed_from_anchors("
                "node_id,anchor_path) VALUES(?,?)", (node_id, ap))
    cur.execute("DELETE FROM edges")   # cascades edge_* tables
    for e in edges:
        cur.execute(
            "INSERT INTO edges(id,from_path,to_path,from_node_id,to_node_id,"
            "type,source_section,target_section,bidirectional_pair,created_at,"
            "last_verified_at,status,stale_reason,broken_cause,"
            "target_content_sha,target_class,discovery_kind,"
            "discovered_in,track,branch_slug) "
            "VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (e["id"], e["from"], e["to"], e.get("from_node_id"),
             e.get("to_node_id"), e["type"], e.get("source_section"),
             e.get("target_section"), e.get("bidirectional_pair"),
             e["created_at"], e["last_verified_at"], e["status"],
             e.get("stale_reason"), e.get("broken_cause"),
             e.get("target_content_sha"), e.get("target_class"),
             e["discovery_kind"], e["discovered_in"],
             e.get("track", "trunk"), e.get("branch_slug")))
        if e.get("raw_snippet") or e.get("notes"):
            cur.execute(
                "INSERT INTO edge_audit(edge_id,raw_snippet,notes) "
                "VALUES(?,?,?)", (e["id"], e.get("raw_snippet"),
                                  e.get("notes")))
        fmeta = e.get("_finding_meta")
        if fmeta and e["type"] == "finding_returned_to":
            cur.execute(
                "INSERT OR REPLACE INTO edge_finding_meta(edge_id,finding_ref,"
                "finding_state,refusal_rationale,emitted_by,emitted_at,"
                "owner_phase) VALUES(?,?,?,?,?,?,?)",
                (e["id"], fmeta.get("finding_ref"), fmeta.get("finding_state"),
                 fmeta.get("refusal_rationale"), fmeta.get("emitted_by"),
                 fmeta.get("emitted_at"), fmeta.get("owner_phase")))
        cm = e.get("_consults_meta")
        if cm:
            cur.execute(
                "INSERT INTO edge_consults_meta(edge_id,outcome,"
                "consultation_kind,plugin_version_at_consultation,stack) "
                "VALUES(?,?,?,?,?)",
                (e["id"], cm.get("outcome"), cm.get("consultation_kind"),
                 cm.get("plugin_version_at_consultation"), cm.get("stack")))
        em = e.get("_empirical_meta")
        if em and e["type"] == "empirical_anchor":   # A1 — so o forward
            cur.execute(
                "INSERT OR REPLACE INTO edge_empirical_meta(edge_id,"
                "core_artifact_briefing_version_at_last_update,"
                "briefing_version_current,drift_detected,drift_magnitude,"
                "drift_severity,drift_floored_by_content) "
                "VALUES(?,?,?,?,?,?,?)",
                (e["id"],
                 em.get("core_artifact_briefing_version_at_last_update"),
                 em.get("briefing_version_current"),
                 em.get("drift_detected", 0), em.get("drift_magnitude"),
                 em.get("drift_severity"),
                 em.get("drift_floored_by_content")))
        sh = stale_history.get(e["id"])
        if sh:
            cur.execute(
                "INSERT INTO edge_stale_history(edge_id,first_stale_detected_at,"
                "last_stale_detected_at,first_broken_detected_at,"
                "last_broken_detected_at,last_resolved_at,consecutive_stale_runs,"
                "consecutive_broken_runs,total_stale_episodes,"
                "total_broken_episodes) VALUES(?,?,?,?,?,?,?,?,?,?)",
                (e["id"], sh.get("first_stale_detected_at"),
                 sh.get("last_stale_detected_at"),
                 sh.get("first_broken_detected_at"),
                 sh.get("last_broken_detected_at"), sh.get("last_resolved_at"),
                 sh.get("consecutive_stale_runs", 0),
                 sh.get("consecutive_broken_runs", 0),
                 sh.get("total_stale_episodes", 0),
                 sh.get("total_broken_episodes", 0)))
    cur.execute("DELETE FROM cohesive_set_parts")
    cur.execute("DELETE FROM cohesive_sets")
    for cs in cohesive_sets:
        cur.execute(
            "INSERT INTO cohesive_sets(cohesive_set_id,parent,split_axis,"
            "total_parts,detected_in_run_id,last_seen_in_run_id) "
            "VALUES(?,?,?,?,?,?)",
            (cs["cohesive_set_id"], cs["parent"], cs["split_axis"],
             cs["total_parts"], cs["detected_in_run_id"],
             cs["last_seen_in_run_id"]))
        for i, part in enumerate(cs["parts"]):
            cur.execute(
                "INSERT INTO cohesive_set_parts(cohesive_set_id,part_path,ord) "
                "VALUES(?,?,?)", (cs["cohesive_set_id"], part, i))
    # A2 — transitions (delta per-run): fonte de projecao dos *_transitions[]
    cur.execute("DELETE FROM transitions")
    for t in (transitions or []):
        cur.execute(
            "INSERT OR REPLACE INTO transitions(run_id,edge_id,kind,transition,"
            "previous_status,previous_run_id,cause,detected_at) "
            "VALUES(?,?,?,?,?,?,?,?)",
            (t["run_id"], t["edge_id"], t["kind"], t["transition"],
             t.get("previous_status"), t.get("previous_run_id"), t.get("cause"),
             t["detected_at"]))
    cur.execute(
        "INSERT OR REPLACE INTO snapshots(run_id,generated_at,active_track_type,"
        "active_track_branch_slug,totals_json,metrics_json) VALUES(?,?,?,?,?,?)",
        (snapshot["run_id"], snapshot["generated_at"],
         snapshot["active_track_type"], snapshot.get("active_track_branch_slug"),
         json.dumps(snapshot["totals"], sort_keys=True), None))
    cur.execute("DELETE FROM meta")
    for k, v in sorted(meta.items()):
        cur.execute("INSERT INTO meta(k,v) VALUES(?,?)", (k, str(v)))
    con.commit()


def select_totals(con):
    """Contadores canonicos das VIEWs (nunca a mao)."""
    row = con.execute("SELECT * FROM v_totals").fetchone()
    edges_total, valid, stale, broken, artifacts = row
    by_type = {}
    for etype, count, *_ in con.execute(
            "SELECT type,count,valid,stale,broken FROM v_edges_by_type"):
        by_type[etype] = count
    return {
        "edges_total": edges_total,
        "edges_by_type": by_type,
        "edges_by_status": {"valid": valid, "stale": stale, "broken": broken},
        "artifacts_indexed": artifacts,
    }


# Chaves de topo do `metadata.yaml` das quais alguma capacidade DEPENDE. A
# lista nao pretende ser exaustiva do schema — ela e o subconjunto load-bearing
# cuja ausencia faz uma capacidade a jusante falhar longe, com sintoma que nao
# aponta para a causa.
_METADATA_LOAD_BEARING = ("project_slug", "active_track")


def metadata_top_keys(text):
    """Conjunto ORDENADO das chaves de topo do `metadata.yaml` (v1.120.0).

    Regex, stdlib-only, mesma tecnica de `duplicate_frontmatter_keys` — o motor
    ja le este arquivo com `parse_metadata`, e conferir a integridade dele custa
    uma varredura de linhas.
    """
    vistas = []
    for linha in (text or "").splitlines():
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:", linha)
        if m and m.group(1) not in vistas:
            vistas.append(m.group(1))
    return sorted(vistas)


def check_metadata_integrity(brain_root, chaves_anteriores):
    """O lastro tem OITO escritores e nao tinha nenhum leitor de integridade.

    `metadata.yaml` carrega `project_slug`, `active_track`,
    `tracks[].sdd_progress`, `plugin_version`, `quality_thresholds`,
    `applications`, `product_locales`. E escrito por `/init`, `/track`,
    `/spec`, `/plan`, `/implement`, `/migrate-project`, `/qa` e pelo proprio
    motor. **Nenhum deles conferia o resultado.**

    Medido em campo: uma edicao levou o arquivo de 585 para 47 linhas — cinco
    blocos de topo destruidos —, e o rebuild seguinte saiu `exit=0` produzindo
    exatamente os numeros que o operador estava conferindo (`schema_version`,
    `plugin_version`, `active_track_type`), porque o motor le do arquivo so os
    campos de que precisa e **nao valida o resto**. Pior: um segundo defeito ja
    estava no arquivo havia horas e so apareceu quando o primeiro foi
    reparado — **um defeito escondia o outro, e nenhum dos dois produziu sinal**.

    O dano e silencioso por construcao: as capacidades que consomem os blocos
    perdidos falham DEPOIS, longe, com sintomas que nao apontam para a causa.
    No caso medido, o gate de go-live reportou um finding *correto sobre o
    disco e enganoso sobre o projeto* — a chave existia e fora apagada quarenta
    minutos antes.

    Duas conferencias, ambas baratas:
      - **chave load-bearing ausente** — absoluta, nao depende de historico;
      - **chave que DESAPARECEU** entre duas rodadas — o conjunto de chaves de
        topo da rodada anterior vive no `meta` do proprio `.db`.

    Devolve `(warnings, chaves_correntes)`.
    """
    caminho = os.path.join(brain_root, "metadata.yaml")
    try:
        with open(caminho, encoding="utf-8", errors="replace") as f:
            texto = f.read()
    except OSError as exc:
        return ([{"path": "metadata.yaml",
                  "warning": ("metadata_unreadable: o lastro canonico do "
                              "projeto nao pode ser lido (%s). Toda resolucao "
                              "de track, todo contador e todo path do Brain "
                              "dependem dele." % exc)}], None)
    correntes = metadata_top_keys(texto)
    out = []
    faltando = [k for k in _METADATA_LOAD_BEARING if k not in correntes]
    if faltando:
        out.append({
            "path": "metadata.yaml",
            "warning": ("metadata_load_bearing_key_missing: "
                        + ", ".join(faltando)
                        + ". Sem elas a resolucao de track e o escopo do "
                          "projeto passam a ser INFERIDOS, e o inferido tem a "
                          "mesma aparencia do declarado.")})
    if chaves_anteriores:
        sumidas = [k for k in chaves_anteriores if k not in correntes]
        if sumidas:
            out.append({
                "path": "metadata.yaml",
                "warning": ("metadata_key_vanished: a(s) chave(s) de topo "
                            + ", ".join(sumidas)
                            + " existia(m) na rodada anterior e nao existe(m) "
                              "agora. Se a remocao foi deliberada (migracao), "
                              "ela precisa estar declarada na migracao que a "
                              "fez; se nao foi, o lastro perdeu conteudo e "
                              "nada mais no pipeline vai notar — as "
                              "capacidades que consomem o bloco perdido falham "
                              "DEPOIS, longe, com sintoma que nao aponta para "
                              "a causa.")})
    return (out, correntes)


def load_prev_graph(prev_db_path):
    """Carrega do .db anterior: created_at por edge id, status por edge id,
    node_index (para renames), stale_history por edge id, e o `schema_version`
    do meta (v1.71.0 — insumo da deteccao de downgrade). Vazio se ausente."""
    prev = {"created_at": {}, "status": {}, "node_index": {},
            "stale_history": {}, "run_id": None, "schema_version": None,
            "target_sha": {}, "files_sha": {}, "metadata_top_keys": None}
    if not os.path.exists(prev_db_path):
        return prev
    try:
        con = sqlite3.connect(f"file:{prev_db_path}?mode=ro", uri=True,
                              timeout=2.0)
    except sqlite3.Error:
        return prev
    try:
        for eid, ca, st in con.execute(
                "SELECT id, created_at, status FROM edges"):
            prev["created_at"][eid] = ca
            prev["status"][eid] = st
        for node_id, cp in con.execute(
                "SELECT node_id, current_path FROM nodes"):
            pp = [p[0] for p in con.execute(
                "SELECT path FROM node_previous_paths WHERE node_id=? "
                "ORDER BY ord", (node_id,))]
            prev["node_index"][node_id] = {"current_path": cp,
                                           "previous_paths": pp}
        for row in con.execute("SELECT * FROM edge_stale_history"):
            cols = [d[0] for d in con.execute(
                "SELECT * FROM edge_stale_history LIMIT 0").description]
            prev["stale_history"][row[0]] = dict(zip(cols, row))
        r = con.execute(
            "SELECT v FROM meta WHERE k='generator_run_id'").fetchone()
        if r:
            prev["run_id"] = r[0]
        r = con.execute(
            "SELECT v FROM meta WHERE k='schema_version'").fetchone()
        if r:
            prev["schema_version"] = r[0]
        r = con.execute(
            "SELECT v FROM meta WHERE k='metadata_top_keys'").fetchone()
        if r and r[0]:
            prev["metadata_top_keys"] = [k for k in r[0].split(",") if k]
    except sqlite3.Error:
        pass
    # v1.84.0 — SELECTs SEPARADOS e tolerantes, deliberadamente FORA do try
    # acima. Se `target_content_sha` entrasse no SELECT principal, um `.db` em
    # schema 1.7 levantaria OperationalError na PRIMEIRA query e engoliria
    # `created_at`, `status` e — pior — o proprio `schema_version`, que e o
    # gatilho do upgrade: o caminho de upgrade nunca dispararia, e o banco
    # antigo sobreviveria indefinidamente sem as colunas novas.
    try:
        try:
            for eid, tsha in con.execute(
                    "SELECT id, target_content_sha FROM edges"):
                if tsha:
                    prev["target_sha"][eid] = tsha
        except sqlite3.Error:
            pass   # schema < 1.8: sem linha de base, degrada declarado
        # `files` tambem entra aqui (e nao so via load_prev_files_from_prev)
        # porque aquele leitor roda DEPOIS da possivel delecao do `.db` pelo
        # upgrade de schema — nele, a linha de base de arquivo desapareceria
        # exatamente na rodada em que a semantica nova estreia.
        try:
            for path, sha in con.execute("SELECT path, sha256 FROM files"):
                prev["files_sha"][path] = sha
        except sqlite3.Error:
            pass
    finally:
        con.close()
    return prev


def update_stale_history(edge, prev_status, prev_hist, now):
    """edge-schema §Manutencao. Devolve dict de stale_history ou None se nunca
    foi adverso."""
    st = edge["status"]
    h = dict(prev_hist) if prev_hist else {
        "first_stale_detected_at": None, "last_stale_detected_at": None,
        "first_broken_detected_at": None, "last_broken_detected_at": None,
        "last_resolved_at": None, "consecutive_stale_runs": 0,
        "consecutive_broken_runs": 0, "total_stale_episodes": 0,
        "total_broken_episodes": 0}
    if st == "stale":
        if prev_status != "stale":
            if h["first_stale_detected_at"] is None:
                h["first_stale_detected_at"] = now
            h["consecutive_stale_runs"] = 1
            h["total_stale_episodes"] += 1
        else:
            h["consecutive_stale_runs"] += 1
        h["last_stale_detected_at"] = now
        h["consecutive_broken_runs"] = 0
    elif st == "broken":
        if prev_status != "broken":
            if h["first_broken_detected_at"] is None:
                h["first_broken_detected_at"] = now
            h["consecutive_broken_runs"] = 1
            h["total_broken_episodes"] += 1
        else:
            h["consecutive_broken_runs"] += 1
        h["last_broken_detected_at"] = now
        h["consecutive_stale_runs"] = 0
    else:  # valid
        if prev_status in ("stale", "broken"):
            h["last_resolved_at"] = now
        h["consecutive_stale_runs"] = 0
        h["consecutive_broken_runs"] = 0
    # nunca foi adverso -> None (nao materializa)
    if (h["first_stale_detected_at"] is None
            and h["first_broken_detected_at"] is None):
        return None
    return h


def compute_transitions(edges, prev_status, run_id, prev_run_id, now):
    """§11.5 delta de transicao vs snapshot anterior. Lista de dicts."""
    out = []
    for e in edges:
        old = prev_status.get(e["id"])
        if old is None or old == e["status"]:
            continue
        trans = f"{old} -> {e['status']}"
        if e["status"] == "broken":
            kind = "broken"
        elif e["status"] == "stale":
            kind = "stale"
        else:
            kind = "resolved"
        out.append({"run_id": run_id, "edge_id": e["id"], "kind": kind,
                    "transition": trans, "previous_status": old,
                    "previous_run_id": prev_run_id,
                    # v1.84.0 — a causa passa a acompanhar TAMBEM o stale.
                    # A projecao ja emitia `cause` condicional para os 3 kinds
                    # desde a v1.67.0; so o motor nunca a preenchia fora de
                    # broken, e os 6 consumidores de transicao tratavam todo
                    # `valid -> stale` como um bloco unico `medium`.
                    "cause": (e.get("broken_cause")
                              if e["status"] == "broken"
                              else e.get("stale_reason")
                              if e["status"] == "stale" else None),
                    "detected_at": now})
    return out


# ===========================================================================
# Orquestracao — rebuild (passos 3-15)
# ===========================================================================
def rebuild(brain_root, apply, self_check, allow_schema_downgrade=False):
    """Deriva o grafo em .db temp + YAML em memoria; three-way diff vs disco.
    Devolve (report_dict, gate_needed, artifacts) — artifacts sao os textos a
    escrever quando apply=True.

    v1.85.0 — `allow_schema_downgrade` libera a reescrita do snapshot quando o
    `.db` em disco foi gerado por um plugin MAIS NOVO. Sem a flag, o caminho de
    ESCRITA aborta (o dry continua avisando e seguindo)."""
    now = now_iso()
    run_id = make_run_id(now)
    meta = parse_metadata(brain_root)
    repo_root = os.path.dirname(os.path.abspath(brain_root))
    brain_slug = meta.get("project_slug")
    graph_dir = os.path.join(brain_root, "_graph")
    db_path = os.path.join(graph_dir, "brain.db")
    plugin_root = resolve_plugin_root()

    prev = load_prev_graph(db_path)
    # v1.120.0 — o lastro canonico ganha leitor de integridade. Ver
    # `check_metadata_integrity`: oito escritores, nenhum leitor, e um arquivo
    # com 92%% do conteudo removido atravessava um rebuild completo produzindo
    # os numeros que o operador estava conferindo.
    _md_warnings, _md_keys = check_metadata_integrity(
        brain_root, prev.get("metadata_top_keys"))

    # v1.71.0 — deteccao de DOWNGRADE de schema: snapshot anterior gerado por um
    # plugin MAIS NOVO.
    #
    # v1.85.0 — a deteccao passa a BLOQUEAR o caminho de escrita. De v1.3.0 ate
    # v1.70.0 o schema prometia bloquear e nada implementava; a v1.71.0 fechou a
    # lacuna pelo lado do aviso, argumentando que "o grafo e derivado dos `.md`,
    # entao nada se perde". O argumento vale para o CONTEUDO e falha para o
    # SCHEMA: o que se perde sao exatamente os campos que a versao mais nova
    # materializa, e a reescrita acontece no comando que a `/qa` RECOMENDA no
    # gate de frescor. Aviso dentro de JSON, numa operacao apresentada como
    # idempotente e recomendada, nao e guarda.
    #
    # O bloqueio e do caminho de ESCRITA apenas. Modos dry (`check`) nao
    # escrevem nada: bloquea-los travaria o gate de frescor de ~20 skills sem
    # ganho de seguranca. O dry avisa e segue; o `--apply` exige a flag.
    prev_schema = prev.get("schema_version")
    schema_downgrade = None
    if (prev_schema and _version_tuple(prev_schema)
            > _version_tuple(SCHEMA_VERSION)):
        if apply and not allow_schema_downgrade:
            blocked = (
                f"schema_version_downgrade: snapshot anterior em {prev_schema} "
                f"> {SCHEMA_VERSION} corrente (plugin foi rebaixado?). "
                f"Reescrever o snapshot em {SCHEMA_VERSION} PERDERIA os campos "
                f"introduzidos depois de {SCHEMA_VERSION}. Restaure a versao "
                f"correta do plugin, ou prossiga conscientemente com "
                f"`--allow-schema-downgrade`. NADA foi escrito.")
            sys.stderr.write("[brain_rebuild] ERRO — " + blocked + "\n")
            return ({"mode": "rebuild", "error": "schema_version_downgrade",
                     "message": blocked, "prev_schema": prev_schema,
                     "current_schema": SCHEMA_VERSION}, False, None)
        schema_downgrade = (
            f"schema_version_downgrade: snapshot anterior em {prev_schema} > "
            f"{SCHEMA_VERSION} corrente (plugin foi rebaixado?). "
            + ("O rebuild prossegue sob `--allow-schema-downgrade` e reescreve "
               f"o snapshot em {SCHEMA_VERSION}; campos introduzidos depois de "
               f"{SCHEMA_VERSION} serao perdidos."
               if apply else
               "Este modo NAO escreve. Um `rebuild --apply` aqui reescreveria "
               f"o snapshot em {SCHEMA_VERSION} e perderia campos posteriores "
               "— ele exige `--allow-schema-downgrade`."))
        sys.stderr.write("[brain_rebuild] AVISO — " + schema_downgrade + "\n")

    # v1.77.0 — caminho de UPGRADE de schema. Havia guard de downgrade e NENHUM
    # de upgrade: a DDL usa `CREATE TABLE IF NOT EXISTS`, entao coluna nova,
    # tabela nova e CHECK novo eram NO-OP SILENCIOSO em `.db` ja existente — a
    # evolucao de schema simplesmente nao alcancava projeto nenhum, e a falha
    # so aparecia como IntegrityError na primeira linha que usasse o valor novo.
    #
    # Recriar e seguro por doutrina: o grafo e 100% DERIVADO dos `.md` (nenhum
    # dado vive so no `.db`). O unico estado que se perde e o historico entre
    # rodadas — e ele e reconstruido pela heranca do proprio rebuild.
    #
    # v1.85.0 — a remocao passa a acontecer SO no caminho de escrita. Ate a
    # v1.84.0 ela rodava em TODOS os modos, inclusive no `check`, cuja unica
    # promessa e nao escrever ("dry-run read-only" no --help; "mesmo pipeline,
    # nao grava" na skill). A sequencia era: le o `.db` real -> detecta upgrade
    # -> APAGA o real -> monta o temporario -> descarta o temporario. O projeto
    # ficava sem `brain.db`, num comando que ~20 skills rodam como gate de
    # frescor, exatamente na janela entre atualizar o plugin e migrar.
    #
    # A remocao nunca foi necessaria para o dry: o `.db` novo e montado num
    # arquivo TEMPORARIO (a DDL sempre cria o schema novo la), e a leitura do
    # antigo ja e tolerante por construcao (SELECTs separados em
    # `load_prev_graph`). Apagar o real so importa no momento do `os.replace`.
    schema_upgraded = None
    if (prev_schema and _version_tuple(prev_schema)
            < _version_tuple(SCHEMA_VERSION)):
        if apply:
            schema_upgraded = (
                f"schema_version_upgrade: snapshot anterior em {prev_schema} < "
                f"{SCHEMA_VERSION} corrente. O `.db` foi RECRIADO do zero (a DDL "
                f"usa CREATE TABLE IF NOT EXISTS — sem recriar, tabela/coluna/CHECK "
                f"novos nao existiriam no banco antigo). Seguro: o grafo e derivado "
                f"integralmente dos `.md`.")
            try:
                for suffix in ("", "-wal", "-shm"):
                    stale_db = db_path + suffix
                    if os.path.exists(stale_db):
                        os.remove(stale_db)
            except OSError as exc:
                schema_upgraded += f" (falha ao remover o .db antigo: {exc})"
        else:
            schema_upgraded = (
                f"schema_version_upgrade_pending: snapshot anterior em "
                f"{prev_schema} < {SCHEMA_VERSION} corrente. NADA foi removido "
                f"neste modo — o `.db` sera recriado no proximo "
                f"`/brain-map rebuild` (o unico caminho que escreve).")
        sys.stderr.write("[brain_rebuild] " + schema_upgraded + "\n")

    # --- passo 3: varrer + hash ---
    scanned = {}          # path -> (mtime, sha)
    fm_by_path = {}       # path -> parsed frontmatter
    body_by_path = {}     # path -> body
    sizes_by_path = {}    # path -> bytes do arquivo inteiro (teto P19)
    section_index = {}    # path -> set(slugs)
    core_scanned = set()  # subset de scanned que sao core/ (sibling; is_core=1)
    warnings = list(_md_warnings)
    if schema_downgrade:
        warnings.append({"path": "_graph/brain.db", "warning": schema_downgrade})
    if schema_upgraded:
        warnings.append({"path": "_graph/brain.db", "warning": schema_upgraded})
    for rel in glob_brain_artifacts(brain_root):
        abspath = os.path.join(brain_root, rel)
        try:
            mtime, sha = stat_and_hash(abspath)
            with open(abspath, encoding="utf-8", errors="replace") as f:
                content = f.read()
        except OSError as exc:
            warnings.append({"path": rel, "warning": f"read_error: {exc}"})
            continue
        scanned[rel] = (mtime, sha)
        fm_text, body = split_frontmatter(content)
        try:
            fm_by_path[rel] = parse_frontmatter(fm_text)
        except Exception as exc:   # nunca dropa em silencio
            fm_by_path[rel] = {"_raw": fm_text}
            warnings.append({"path": rel,
                             "warning": f"frontmatter_parse_warning: {exc}"})
        body_by_path[rel] = body
        sizes_by_path[rel] = len(content.encode("utf-8"))
        slugs, dups = build_section_index(body, fm_text)
        section_index[rel] = slugs
        for d in dups:
            warnings.append({"path": rel, "warning": f"duplicate_section_slug: {d}"})
        # v1.74.0 — "sintaxe valida, semantica perdida, zero sinal": as tres
        # classes em que o artefato PARECE integro e o extrator nao le nada.
        # v1.110.0 — o frontmatter que EXISTE e que o motor nao alcanca.
        pos_desloc = frontmatter_displaced(content)
        if pos_desloc is not None:
            warnings.append({
                "path": rel,
                "warning": (
                    f"frontmatter_not_at_position_zero: o bloco YAML comeca na "
                    f"linha {pos_desloc}, e `split_frontmatter` ancora no "
                    "INICIO do arquivo — uma unica linha antes do `---` e o "
                    "header inteiro deixa de existir para o motor: `id`, "
                    "`sources`, `anchor_refs`, `active_track` e `evidence` "
                    "nao sao lidos, e nada reclama, porque ausencia de "
                    "frontmatter e um estado legitimo. Mova o `---` para a "
                    "linha 1; o preambulo cabe DENTRO do bloco como "
                    "comentario YAML (`#`), sem perder uma linha de texto.")})
        warnings += check_synthesis_count_drift(rel, body)
        for k in duplicate_frontmatter_keys(fm_text):
            warnings.append({
                "path": rel,
                "warning": f"duplicate_frontmatter_key: {k} — YAML mal-formado; "
                           "parsers permissivos aplicam last-wins em silencio e "
                           "parsers estritos erram. Blocos duplicados podem "
                           "divergir entre si."})
        for _uk in frontmatter_unknown_top_keys(fm_text):
            warnings.append({
                "path": rel,
                "warning": ("frontmatter_key_unrecognized: `%s` nao esta no "
                            "vocabulario de chaves de topo — ela e lida por "
                            "NADA e sinalizada por NADA. Chave de topo e onde "
                            "vivem os campos load-bearing, entao a inventada "
                            "herda credibilidade visual dos vizinhos." % _uk)})
        for _fk in folded_scalar_keys(fm_by_path[rel]):
            warnings.append({
                "path": rel,
                "warning": ("folded_scalar_unsupported: `%s` usa escalar "
                            "dobrado (`>-`/`|`), que o leitor por linha do "
                            "frontmatter NAO suporta — o valor extraido seria o "
                            "proprio marcador, e as continuacoes sumiriam sem "
                            "sinal. Escreva o valor em uma linha, ou entre "
                            "aspas." % _fk)})
        for k in zero_extraction_keys(fm_text, fm_by_path[rel]):
            warnings.append({
                "path": rel,
                "warning": f"frontmatter_zero_extraction: chave `{k}` tem corpo "
                           "mas produziu 0 entradas extraidas — dialeto fora do "
                           "que o extrator le (YAML de fluxo? indentacao?). Use "
                           "bloco indentado. As ancoras desta chave NAO viraram "
                           "edges."})
        for w in leaked_content_warnings(body):
            warnings.append({"path": rel, "warning": w})
        # v1.71.0 — pasta de branch em layout legado (`branches/{slug}/` sem o
        # prefixo `{NNN}-`): o artefato e tratado como TRUNK, mas com aviso —
        # ate v1.70.0 a degradacao era silenciosa. _core/BRANCH_FOLDER_NAMING.md
        # (auto-migracao via /migrate-project v1.6.1-to-v1.7.0).
        if track_of_path(rel)[2]:
            warnings.append({
                "path": rel,
                "warning": "legacy_branch_folder_layout: pasta de branch sem o "
                           "prefixo `{NNN}-` (_core/BRANCH_FOLDER_NAMING.md); "
                           "artefato tratado como trunk. Rode /migrate-project."})

    # --- v1.84.0: wave_counter_drift (TRUNK-ONLY, warning-only) ---
    # `waves_completed[]` so tem escritor que ADICIONA: nenhum dos caminhos de
    # reabertura de onda a decrementa, entao uma onda remodelada continua
    # declarada como concluida. Aqui o registro e conferido contra o DISCO —
    # ondas com `modeling/wave-N/lens-*.md` varridas nesta rodada — sem um unico
    # IO extra (o `scanned` ja esta em memoria).
    #
    # WARNING-ONLY nesta versao (precedente: `leaked_*`): o detector estreia
    # sem finding para nao transformar divida pre-existente em bloqueio na
    # primeira rodada pos-upgrade. TRUNK-ONLY: a pasta de branch e ESPARSA por
    # doutrina — comparar diretorios de branch contra a lista dela fabricaria
    # drift a cada onda herdada do trunk.
    waves_declared = set(meta.get("trunk_waves_completed") or ())
    if waves_declared:
        waves_on_disk = set()
        for rel in scanned:
            wm = re.match(r"^modeling/wave-(\d+)/lens-\d", rel)
            if wm:
                waves_on_disk.add(int(wm.group(1)))
        # Uma onda declarada concluida SEM nenhuma lente no disco e o sinal
        # forte: ou a lista nunca foi corrigida apos a reabertura, ou a onda
        # nunca foi modelada. O inverso (lente no disco sem declaracao) NAO e
        # drift — e simplesmente uma onda em andamento.
        ghost = sorted(w for w in waves_declared if w not in waves_on_disk)
        if ghost:
            warnings.append({
                "path": "metadata.yaml",
                "warning": "wave_counter_drift: tracks.trunk.waves_completed "
                           "declara a(s) onda(s) " + ", ".join(map(str, ghost))
                           + " como concluida(s), e nao ha `modeling/wave-N/"
                           "lens-*.md` no disco para ela(s). O unico escritor "
                           "documentado da lista ADICIONA; nenhum caminho de "
                           "reabertura a decrementa. Warning-only nesta versao."})

    # --- v1.101.0: lens_filename_off_roster (warning-only) ---
    # Mesma varredura do `wave_counter_drift` acima, zero IO extra.
    #
    # Duas formas, e as duas passavam por tudo:
    #   (a) SLUG divergente — `lens-05-experiencia.md` no lugar de
    #       `lens-05-experience.md`. O motor so extraia o NUMERO do nome, entao
    #       nada notava. Mas `anchor_to: [lens-05-experience]`, que e a forma
    #       que as specs escrevem, **nao casa** o arquivo — e a aresta quebrada
    #       aponta a culpa para quem ancorou corretamente.
    #   (b) ONDA divergente — `wave-5/lens-21-harness.md`. A lente 21 e da Onda
    #       6; gravada na 5, ela conta para o fecho da onda errada e some do
    #       fecho da certa.
    #
    # Warning-only na estreia (precedente do `wave_counter_drift`): o detector
    # nao transforma nome legado em bloqueio na primeira rodada pos-upgrade.
    for rel in sorted(scanned):
        lm = re.match(r"^modeling/(?:branches/[^/]+/)?wave-(\d+)/"
                      r"lens-(\d{1,2})-([a-z0-9-]+)\.md$", rel)
        if not lm:
            continue
        onda, num, slug = int(lm.group(1)), int(lm.group(2)), lm.group(3)
        canon = LENS_ROSTER.get(num)
        if not canon:
            warnings.append({
                "path": rel, "severity": "medium",
                "warning": f"lens_filename_off_roster: `lens-{num:02d}` nao "
                           "existe no roster canonico de 32 lentes. O numero e "
                           "a unica coisa que o motor extraia do nome, e ele "
                           "resolve `is_phase2_target` e o fecho de onda."})
            continue
        onda_c, slug_c = canon
        # a Fase 2 vive em arquivo proprio (`.phase-2.md`) — o slug base e o mesmo
        base = slug[:-len(".phase-2")] if slug.endswith(".phase-2") else slug
        if base != slug_c:
            warnings.append({
                "path": rel, "severity": "medium",
                "warning": f"lens_filename_off_roster: slug `{base}` diverge do "
                           f"canonico `{slug_c}` para a lente {num:02d}. O "
                           "arquivo resolve por numero e passa por todos os "
                           "portoes; o que NAO resolve e "
                           f"`anchor_to: [lens-{num:02d}-{slug_c}]`, que e a "
                           "forma que as specs escrevem — e a aresta quebrada "
                           "aponta a culpa para quem ancorou certo."})
        if onda != onda_c:
            warnings.append({
                "path": rel, "severity": "medium",
                "warning": f"lens_filename_off_roster: a lente {num:02d} e da "
                           f"Onda {onda_c} e esta gravada na Onda {onda}. Ela "
                           "conta para o fecho da onda errada e some do fecho "
                           "da certa."})

    prev_files = load_prev_files_from_prev(prev, db_path)

    # --- files_index (mtime) para status: todos os arquivos varridos ---
    files_index = {p: scanned[p][0] for p in scanned}
    # v1.84.0 — sha do arquivo e provedor LAZY de fatia de secao: o insumo do
    # split content_changed x semantic_drift. O sha ja vivia na tabela `files`
    # e NUNCA alimentava o status.
    sha_index = {p: scanned[p][1] for p in scanned}
    section_slices = make_slice_provider(body_by_path)

    # --- A1: descoberta de core/ canonizado (pointed_from_briefing: true) ---
    # Roda ANTES da resolucao de node_ids para o node core: existir quando os
    # edges empirical_anchor resolvem to_node_id. Merge dos arquivos core/ nos
    # indices de scan (files/section) para nao virarem falso-broken.
    briefing_version_current = read_briefing_version_local(brain_root)
    drift_thresholds = parse_core_drift_thresholds(brain_root)
    (core_nodes, core_files, empirical_candidates, core_meta,
     core_anchors) = discover_canonized_core(
        repo_root, brain_slug, run_id, briefing_version_current,
        drift_thresholds, brain_root=brain_root, warnings=warnings)
    core_fm_text = {}
    for rel, info in core_files.items():
        if rel in scanned:      # nunca sobrescreve um .md do Brain
            continue
        try:
            mtime, sha = stat_and_hash(info["abspath"])
        except OSError as exc:
            warnings.append({"path": rel, "warning": f"core_read_error: {exc}"})
            continue
        scanned[rel] = (mtime, sha)
        files_index[rel] = mtime
        slugs, _dups = build_section_index(info["body"])
        section_index[rel] = slugs
        body_by_path[rel] = info["body"]
        sha_index[rel] = sha
        core_scanned.add(rel)
        core_fm_text[rel] = info.get("fm_text") or ""

    # --- v1.102.0: a ausencia declarada precisa ter sido VERIFICADA ---
    #
    # Toda medida marcada `foresight` afirma um fato sobre o corpus — "isto nao
    # esta la" — e era a unica classe de afirmacao do plugin **sem verificacao**.
    # Medido em varredura completa: **29% eram falsas (12 de 41)**, quatro delas
    # contraditadas pelas MESMAS palavras do remedio proposto.
    #
    # O custo nao e a proposta redundante: um `foresight` falso vira **gap
    # canonico**, e priorizado, e a modelagem trabalha para fechar o que ja
    # estava fechado — produzindo um segundo artefato sobre o mesmo assunto.
    #
    # Dois detectores, e eles sao RECIPROCOS (um sozinho nao cobre nada):
    #   `foresight_measures_missing`   — o corpo carrega o par `[foresight, PN]`
    #                                    e o frontmatter nao tem o bloco;
    #   `foresight_without_provenance` — o bloco existe e a medida nao declara
    #                                    contra o que a ausencia foi conferida.
    for rel in sorted(scanned):
        if not rel.startswith("core/"):
            continue
        fm_txt = core_fm_text.get(rel) or ""
        corpo = body_by_path.get(rel) or ""
        medidas = _list_of_maps(fm_txt, "foresight_measures") or []
        corpo_tem_foresight = bool(
            re.search(r"\[\s*foresight\s*,\s*P[012]\s*\]", corpo))
        if corpo_tem_foresight and not medidas:
            warnings.append({
                "path": rel, "severity": "medium",
                "warning": "foresight_measures_missing: o corpo carrega o par "
                           "`[foresight, PN]` e o frontmatter nao tem "
                           "`foresight_measures[]`. Sem o bloco, a ausencia e "
                           "indistinguivel de 'este artefato nao tem medidas de "
                           "foresight' — e `open_p0_count` continua zero, o que "
                           "torna `silenced_with_open_p0` inalcancavel."})
        for m in medidas:
            if not m.get("absence_checked_against"):
                warnings.append({
                    "path": rel, "severity": "medium",
                    "warning": "foresight_without_provenance: a medida "
                               + repr((m.get("measure") or "")[:60])
                               + " afirma uma ausencia e nao declara "
                                 "`absence_checked_against`. Medido em campo: "
                                 "29% das afirmacoes de ausencia eram FALSAS, e "
                                 "uma delas falsa vira gap P0 canonico que a "
                                 "modelagem trabalha para fechar."})

    # --- v1.103.0: a marca obrigatoria ganha executor no MOTOR ---
    #
    # Quatro schemas declaram findings `*_measure_untagged` /
    # `*_obligation_untagged` para item sem o par `[declarado|foresight,
    # P0/P1/P2]`. A regra estava implementada **na skill** de coerencia — que
    # roda quando alguem a invoca — e o self-check equivalente existia em **1
    # dos 4 agentes**. **Nada no caminho automatico a executava.**
    #
    # Uma regra normativa cuja unica execucao depende de alguem se lembrar de
    # invoca-la e uma regra que vale enquanto alguem se lembra — e a marca e
    # justamente o que torna a medida agregavel: sem ela, `foresight_measures[]`
    # nao tem de onde nascer, e a v1.102.0 acabou de fazer dele um insumo.
    #
    # Aqui a regra roda em TODO rebuild, sobre os quatro topicos, com o nome do
    # finding que o schema ja declara — para que a mensagem que o operador le
    # seja a mesma que ele encontraria na documentacao.
    _UNTAGGED = {
        "security": "security_measure_untagged",
        "devops_architecture": "devops_measure_untagged",
        "data_vision": "data_vision_measure_untagged",
        "compliance": "compliance_obligation_untagged",
    }
    _RE_TAG = re.compile(r"\[\s*(?:declarado|foresight)\s*,\s*P[012]\s*\]")
    for rel in sorted(core_scanned):
        topico = _top_scalar(core_fm_text.get(rel) or "", "canonical_topic")
        finding = _UNTAGGED.get(topico or "")
        if not finding:
            continue
        base = os.path.basename(rel)
        # a marca e exigida nos docs de DOMINIO; README e os globais `_*.md`
        # sao estrutura, e cobra-los produziria ruido em todo rebuild.
        if base.startswith("_") or base == "README.md":
            continue
        corpo = body_by_path.get(rel) or ""
        # o item de medida/obrigacao e uma linha de lista; contamos as que
        # enunciam algo e nao carregam o par.
        sem_marca = [ln.strip() for ln in corpo.splitlines()
                     if re.match(r"^\s*[-*]\s+\S", ln)
                     and len(ln.strip()) > 40
                     and not _RE_TAG.search(ln)
                     and "|" not in ln]
        if sem_marca:
            warnings.append({
                "path": rel, "severity": "medium",
                "warning": f"{finding}: {len(sem_marca)} item(ns) sem a marca "
                           "obrigatoria `[declarado|foresight, P0/P1/P2]` "
                           "(primeiro: " + repr(sem_marca[0][:70]) + "). A "
                           "regra e normativa desde que o schema existe, e a "
                           "unica execucao era a skill de coerencia, que roda "
                           "quando alguem a invoca. Sem a marca a medida nao e "
                           "agregavel — e `foresight_measures[]` nao tem de "
                           "onde nascer."})

    # --- v1.106.0: absence_claim_contradicted (high) ---
    #
    # A v1.102.0 fez a afirmacao de ausencia declarar CONTRA O QUE foi
    # conferida. Faltava o passo seguinte: **conferir de novo**, agora, contra
    # o corpus corrente.
    #
    # Uma afirmacao de ausencia envelhece **sem sinal nenhum**: ela estava certa
    # no dia em que foi escrita, e o corpus cresceu. E ela e `high` por uma
    # assimetria: as demais dividas produzem trabalho a mais; esta produz **o
    # artefato ERRADO** — um `foresight` falso vira gap canonico, e a modelagem
    # trabalha para fechar o que ja estava fechado.
    #
    # O detector e uma re-execucao barata: os termos ja estao declarados, e o
    # corpus ja esta em memoria.
    _corpus_txt = "\n".join(
        (body_by_path.get(_r) or "") for _r in sorted(body_by_path))
    for _rel in sorted(core_scanned):
        for _m in (_list_of_maps(core_fm_text.get(_rel) or "",
                                 "foresight_measures") or []):
            _prov = str(_m.get("absence_checked_against") or "")
            if "not_found" not in _prov:
                continue
            # os termos vem da propria declaracao; sem termos nao ha o que
            # reconferir (e isso ja e `foresight_without_provenance`).
            # a lista de termos vai ate o proximo `chave:` — sem esse
            # limite, o proprio `result: not_found` entraria como termo, e a
            # busca por ele nunca casaria: o detector ficaria calado por
            # construcao, que e o pior modo de falha possivel para um detector.
            _termos = []
            for _g in re.findall(r"termos?\s*[:=]\s*(.+?)(?=\s+\w+\s*[:=]|$)",
                                 _prov):
                for _x in re.split(r"[,\s]+", _g):
                    _x = _x.strip(" '\"[]")
                    if len(_x) >= 4:
                        _termos.append(_x)
            _corpus_lower = _corpus_txt.lower()
            _achados = [x for x in _termos if x.lower() in _corpus_lower]
            if _achados:
                warnings.append({
                    "path": _rel, "severity": "high",
                    "warning": "absence_claim_contradicted: a medida "
                               + repr((_m.get("measure") or "")[:50])
                               + " afirma ausencia conferida como `not_found`, "
                                 "e o termo " + repr(_achados[0])
                               + " esta no corpus AGORA. Uma afirmacao de "
                                 "ausencia envelhece sem sinal nenhum — e um "
                                 "`foresight` falso vira gap canonico que a "
                                 "modelagem trabalha para fechar."})

    # --- v1.106.0: round_scope_uncovered (medium) ---
    #
    # Uma rodada datada cobre **o que existia na data dela**. O objeto que
    # nasceu depois nao esta em lugar nenhum — e nada acusa, porque nao ha
    # ancora quebrada, nao ha drift de versao, e a rodada continua valida (ela
    # esta certa sobre o que viu).
    #
    # E o caso e comum: rodadas nascem de um recorte que ficou urgente, e o
    # substrato continua crescendo depois delas.
    _ultima_rodada = {}
    _artefatos_tema = {}
    for _rel in sorted(core_scanned):
        _fmx = core_fm_text.get(_rel) or ""
        _tema = _rel.split("/")[1] if _rel.startswith("core/") else None
        if not _tema:
            continue
        _criado = _top_scalar(_fmx, "created_at") or ""
        _artefatos_tema.setdefault(_tema, []).append((_criado, _rel))
        if str(_top_scalar(_fmx, "immutable_run") or "").lower() == "true":
            if _criado > _ultima_rodada.get(_tema, ""):
                _ultima_rodada[_tema] = _criado
    for _tema, _corte in sorted(_ultima_rodada.items()):
        if not _corte:
            continue
        _novos = [r for (c, r) in _artefatos_tema.get(_tema, [])
                  if c and c > _corte]
        if _novos:
            warnings.append({
                "path": f"core/{_tema}/", "severity": "medium",
                "warning": f"round_scope_uncovered: {len(_novos)} artefato(s) "
                           f"do tema `{_tema}` nasceram DEPOIS da ultima rodada "
                           f"datada ({_corte}) — primeiro: {_novos[0]}. A rodada "
                           "esta certa sobre o que viu, e o que nasceu depois "
                           "nao esta em lugar nenhum: nao ha ancora quebrada, "
                           "nao ha drift de versao, e nada acusa."})

    # --- v1.105.0: bug_log_total_mismatch ---
    #
    # `total_entries` era MANUAL, e defasou: **31 declarado contra 59 no
    # disco**, congelado por tres dias. E o numero e a primeira coisa que
    # alguem le para decidir se o log esta sendo mantido — ele dizia que
    # estava, com **metade** das entradas.
    #
    # A v1.34.0 ja tinha resolvido exatamente isso para os contadores do SDD,
    # derivando-os. Aqui o contador nao pode ser reescrito pelo motor (P15: o
    # `.md` e do operador), entao o leitor e um CONFRONTO — a mesma forma do
    # `theme_count_mismatch`: um agregado que ninguem confronta com as parcelas
    # e uma afirmacao, nao uma medida.
    for _rel in sorted(scanned):
        if not re.search(r"(?:^|/)bug-log\.md$", _rel):
            continue
        _fmraw = (fm_by_path.get(_rel) or {}).get("_raw") or ""
        _declarado = _top_scalar(_fmraw, "total_entries")
        _corpo = body_by_path.get(_rel) or ""
        # entradas sao itens de `entries:` no frontmatter OU cabecalhos de
        # entrada no corpo; contamos a forma que o schema prescreve.
        # `_list_of_maps` tem vocabulario FECHADO de sub-chaves e devolve
        # zero para `entries[]`, cujas chaves sao do bug-log e nao do grafo.
        # Aqui a pergunta e de CARDINALIDADE, nao de conteudo: contamos os
        # itens de lista do bloco.
        _real = sum(1 for _ln in (_block_lines(_fmraw, "entries") or [])
                    if re.match(r"^\s*-\s+\S", _ln))
        if _real == 0:
            _real = len(re.findall(r"(?m)^###\s+BUG-", _corpo))
        try:
            _dec_n = int(str(_declarado).strip())
        except (TypeError, ValueError):
            continue
        if _real and _dec_n != _real:
            warnings.append({
                "path": _rel, "severity": "medium",
                "warning": f"bug_log_total_mismatch: `total_entries` declara "
                           f"{_dec_n} e ha {_real} entrada(s) no disco. O numero "
                           "e a primeira coisa que alguem le para decidir se o "
                           "log esta sendo mantido — um contador manual que "
                           "defasa afirma que esta, com parte das entradas."})

    # --- v1.103.0: iteration_log_behind_version ---
    #
    # O `## Historico de Iteracoes` e append-only POR REGRA: uma entrada por
    # bump de `version`. Medido: briefing em **0.15.2** com a ultima entrada do
    # log em **0.11.2** — **cinco bumps sem entrada**.
    #
    # E um log com buraco e **pior que log ausente**: quem le um log ausente
    # sabe que precisa procurar noutro lugar; quem le um log com buraco conclui
    # que nada aconteceu entre 0.11.2 e 0.15.2, e essa conclusao e falsa e
    # confiante ao mesmo tempo.
    #
    # A comparacao e a MESMA que `root_agents_md_stale` ja faz — versao
    # declarada contra versao corrente — apontada ao **segundo artefato da
    # mesma regra OWNED**. O motor ja tem os dois lados em memoria.
    _bversao = (briefing_version_current or "").strip()
    if re.match(r"^\d+\.\d+\.\d+$", _bversao):
        _bref = next((r for r in ("briefing/briefing.md", "briefing.md")
                      if r in scanned), None)
        if _bref:
            # o log pode ter sido EXTERNALIZADO (v1.91.0): o apendice nao e
            # parte do conjunto coeso, e o path canonico vive no frontmatter.
            _alvo = (fm_by_path.get(_bref) or {}).get("iteration_log_path") or _bref
            _corpo = body_by_path.get(_alvo) or body_by_path.get(_bref) or ""
            # escopo: SO a secao do log. Um semver solto na prosa do briefing
            # (uma versao de dependencia, um exemplo) nao e entrada de log, e
            # varrer o corpo inteiro produziria a leitura mais otimista
            # possivel — que e o oposto do que este detector existe para dar.
            _m = re.search(r"(?ims)^##+\s*Historico de Itera[cç]oes\b(.*)$",
                           _corpo)
            _secao = _m.group(1) if _m else ("" if _alvo == _bref else _corpo)
            _vs = re.findall(r"\b(\d+\.\d+\.\d+)\b", _secao)
            if _vs:
                def _chave(v):
                    return tuple(int(x) for x in v.split("."))
                _ultima = max(_vs, key=_chave)
                if _chave(_ultima) < _chave(_bversao):
                    warnings.append({
                        "path": _alvo, "severity": "medium",
                        "warning": "iteration_log_behind_version: o briefing "
                                   f"esta em {_bversao} e a ultima entrada do "
                                   f"log e {_ultima}. O log e append-only por "
                                   "regra (uma entrada por bump), e um log com "
                                   "BURACO e pior que log ausente: quem le um "
                                   "ausente procura noutro lugar; quem le um "
                                   "com buraco conclui que nada aconteceu no "
                                   "intervalo, e essa conclusao e falsa e "
                                   "confiante ao mesmo tempo."})

    # --- v1.103.0: cohesive_fragment_without_artifact_header ---
    #
    # Um fragmento P19 que vive **sob `core/`** precisa dos DOIS headers: o
    # bloco P19 (`substrate_status`, `parent`, `ord`) e o header de artefato de
    # `core/` (`core_artifact_id`, `core_kind`, `canonical_topic`, os carimbos
    # de versao). Medido: **4 partes** com apenas o bloco P19.
    #
    # A consequencia e um tipo de invisibilidade que nenhum sinal acusa: sem o
    # header de artefato, o fragmento **nao entra no `core_index`**, nao gera
    # ancoragem, nao entra no indice de drift — e o rebuild fecha **limpo**. O
    # conteudo esta no disco, e legivel por um humano que abra a pasta, e nao
    # existe para nenhum mecanismo do plugin.
    # O detector NAO pode varrer `core_scanned`: um fragmento sem o header de
    # artefato **nunca entra la** — e essa e exatamente a propriedade sob teste.
    # A varredura e do DISCO, restrita aos temas que ja tem pelo menos um
    # artefato canonizado (fora deles, um `.md` solto nao e omissao, e um
    # arquivo qualquer do repositorio).
    _temas_canonizados = {rel.split("/")[1] for rel in core_scanned
                          if rel.startswith("core/") and len(rel.split("/")) > 2}
    for _tema in sorted(_temas_canonizados):
        _dir = os.path.join(repo_root, "core", _tema)
        for _raiz, _dirs, _nomes in os.walk(_dir):
            _dirs[:] = [d for d in _dirs if not d.startswith(".")]
            for _n in sorted(_nomes):
                if not _n.endswith(".md"):
                    continue
                _abs = os.path.join(_raiz, _n)
                _rel = os.path.relpath(_abs, repo_root).replace(os.sep, "/")
                if _rel in core_scanned:
                    continue
                try:
                    with open(_abs, encoding="utf-8", errors="replace") as _f:
                        _fmx, _ = split_frontmatter(_f.read())
                except OSError:
                    continue
                if _top_scalar(_fmx, "substrate_status") != "cohesive_fragment":
                    continue
                _falta = [k for k in ("core_artifact_id", "core_kind",
                                      "canonical_topic")
                          if not _top_scalar(_fmx, k)]
                if _falta:
                    warnings.append({
                        "path": _rel, "severity": "high",
                        "warning": "cohesive_fragment_without_artifact_header: "
                                   "fragmento P19 sob `core/` sem "
                                   + ", ".join(_falta) + ". Sem o header de "
                                   "artefato ele NAO entra no core_index, nao "
                                   "gera ancoragem e nao entra no indice de "
                                   "drift — e o rebuild fecha LIMPO. O conteudo "
                                   "esta no disco, legivel por quem abrir a "
                                   "pasta, e nao existe para nenhum mecanismo "
                                   "do plugin."})

    # --- v1.108.0: theme_count_mismatch, reconstruido sobre ESTRUTURA ---
    #
    # A v1.103.0 implementou a recomendacao certa da forma errada: ela comparou
    # a PROSA com o inventario. Medido em campo: **16 ocorrencias, 14 falsas
    # (87%)**.
    #
    # As duas frases que explicam o defeito melhor que qualquer argumento:
    #
    #   "a evolucao ja e expand-then-contract em QUATRO ARTEFATOS"
    #        -> os quatro CONTRATOS DE SCHEMA (evento, tool, relacional,
    #           snapshot). Nada a ver com o inventario de arquivos do tema.
    #   "a identidade sobrevive intacta a UM ARQUIVO de fonte que nao carrega"
    #        -> um arquivo de FONTE TIPOGRAFICA.
    #
    # E o ponto que fecha: `"O tema reune cinco artefatos"` (afirmacao de
    # inventario, legitima) e `"expand-then-contract em quatro artefatos"`
    # (frase de dominio) sao **gramaticalmente identicas**. Nao existe
    # refinamento de regex que as separe — num substrato onde "artefato" e
    # "arquivo" sao palavras ordinarias do dominio, o detector falso-positiva
    # **por construcao**.
    #
    # O custo nao e so o ruido: com 87% de falso, as duas ocorrencias
    # possivelmente REAIS ficam indetectaveis dentro do que o proprio detector
    # produz — e o plugin ja mediu que "um detector que sempre acusa treina o
    # operador a ignora-lo".
    #
    # A CORRECAO E DE FONTE, NAO DE PRECISAO. O detector passa a comparar duas
    # coisas ESTRUTURADAS: um campo declarado contra o `len()` do roster. Sem o
    # campo, **silencio total** — porque um numero que nao esta num campo nao e
    # uma afirmacao de inventario, e sim uma frase.
    #
    # O precedente esta na mesma familia e na mesma direcao: `root_agents_md_stale`
    # caiu de **74% de falso a zero** quando passou a comparar o DIRETORIO em vez
    # da string do slug. A diferenca entre os dois nao e sofisticacao — e
    # comparar a coisa estrutural em vez da coisa textual.
    # Ver `_core/DETECTOR_COMPARISON_INVARIANT.md`.
    _por_tema_arquivos = {}
    for rel in core_scanned:
        partes = rel.split("/")
        if len(partes) >= 3:
            _por_tema_arquivos.setdefault(partes[1], []).append(rel)
    for tema, arquivos in sorted(_por_tema_arquivos.items()):
        real = len(arquivos)
        for rel in sorted(arquivos):
            if not (rel.endswith("/README.md") or "/_" in rel):
                continue
            _fmx = core_fm_text.get(rel) or ""
            # Rodada imutavel e EXCLUIDA, e nao por conveniencia: ali o numero
            # descreve corretamente o que a rodada continha NAQUELA DATA, e
            # cobra-lo seria pedir a reescrita de um artefato cuja
            # imutabilidade e o formato.
            if _top_scalar(_fmx, "immutable_run") in ("true", "True"):
                continue
            _declarado = _top_scalar(_fmx, "declared_artifact_count")
            if _declarado is None:
                continue          # silencio: sem campo, nao ha afirmacao
            try:
                _dec_n = int(str(_declarado).strip())
            except (TypeError, ValueError):
                warnings.append({
                    "path": rel, "severity": "medium",
                    "warning": "theme_count_mismatch: `declared_artifact_count` "
                               "nao e um inteiro (" + repr(_declarado) + "). O "
                               "campo existe para ser comparado com o roster; "
                               "um valor que nao e numero nao e comparavel."})
                continue
            if _dec_n != real:
                warnings.append({
                    "path": rel, "severity": "medium",
                    "warning": "theme_count_mismatch: "
                               f"`declared_artifact_count: {_dec_n}` e o tema "
                               f"`{tema}` tem {real} no core_index que ESTE "
                               "rebuild monta. O numero declarado e o que o "
                               "operador usa para decidir se o tema esta "
                               "completo, e ele congela no dia em que foi "
                               "escrito enquanto o tema continua crescendo."})

    # v1.95.0 — a classificacao incremental roda AQUI, depois do merge.
    #
    # Ate a v1.94.0 ela rodava antes: `scanned` continha so o Brain, e os `.md`
    # de `core/` entravam no dict adiante — mas os dois conjuntos sao gravados
    # JUNTOS na tabela `files`. No run seguinte, `prev_files` trazia o total e
    # `scanned` trazia so o Brain, e a diferenca era carimbada `missing`.
    #
    # Medido: `{"unchanged": 558, "changed": 0, "new": 0, "missing": 415}` —
    # um grafo que nao mudou nenhum arquivo nao perde 415. Conferidos 973
    # paths contra o disco: **973 de 973 existiam**, e `missing` era
    # EXATAMENTE o tamanho do `core/`.
    #
    # O dano nao e destrutivo (o valor e lido num lugar so, no report) e e de
    # sinal: **o contador que existe para detectar desaparecimento era o unico
    # que nao conseguia detecta-lo** — um arquivo que sumisse de verdade
    # entraria num numero que ja estava saturado. O pior caso e o projeto com
    # `core/` pequeno, cujo offset e plausivel e nao chama atencao.
    #
    # O proprio comentario do merge, acima, declara a intencao que a ordem
    # quebrava: "para nao virarem falso-broken". O merge existia e chegava
    # tarde.
    changes = classify_changes(scanned, prev_files)

    # roster preliminar (o mesmo de `build_core_index`, computado aqui porque o
    # detector abaixo precisa dele ANTES da materializacao do indice)
    core_index_prelim = build_core_index(repo_root)

    # --- v1.90.0: partial_canonization (tema canonizado que CRESCEU) ---
    #
    # `/canonize` marca `pointed_from_briefing: true` nos artefatos que existem
    # NO MOMENTO da canonizacao. Arquivo acrescentado a pasta DEPOIS nasce com
    # `false` — e tres consequencias se compoem: ele nao gera `empirical_anchor`
    # (o grafo nao o conhece como lastro), nao entra no `core_drift_index` (nao
    # ha versao a comparar, logo nao ha drift a reportar), e a lente consumidora
    # nao e cobrada por consulta-lo (a cobranca e ancorada em edges).
    #
    # O tema aparece como **`canonized`** no roster e na tabela do mapa raiz
    # enquanto uma fracao arbitraria dele e invisivel para a modelagem. E o
    # operador tem toda a razao em ler `canonized` como "as lentes vao ler
    # isto".
    #
    # **Isso acontece por DEFAULT toda vez que um tema canonizado cresce** — que
    # e o fluxo que o proprio plugin recomenda (`/{topic} enrich` e reentrante).
    # O anti-padrao e nomeado pelo protocolo e nao era detectado por capacidade
    # nenhuma. E o detector que existia olhava para o lado OPOSTO: o `gap-radar`
    # acusa `unauthorized_canonization` (promocao manual sem ancora). O plugin
    # vigiava a promocao indevida e ignorava a **nao-promocao** indevida, que e
    # o caso silencioso e portanto o mais perigoso.
    _por_tema = {}
    for _ci in core_index_prelim:
        _tm = _ci.get("canonical_topic")
        if _tm:
            _por_tema.setdefault(_tm, []).append(_ci)
    # v1.95.0 — DUAS cegueiras do detector, ambas medidas em campo.
    #
    # (i) RODADA DATADA. Toda capacidade de rodada datada materializa
    #     `pointed_from_briefing: false` **por contrato** ("para na
    #     materializacao; o operador decide"). Logo TODA segunda invocacao num
    #     topico ja canonizado disparava — por FUNCIONAR CORRETAMENTE. E a
    #     magnitude crescia com o uso: numerador congelado, denominador subindo
    #     (medido `(6/12)` -> `(6/27)`, isto e, 21 artefatos falsamente
    #     acusados). A cura que a mensagem sugeria proporia adotar rodadas que
    #     o operador nunca aprovou — inclusive uma rodada que SUPERA outra,
    #     publicando dois desenhos incompativeis como se ambos valessem.
    #     Agrupar por `run_id`: rodada com artefatos TODOS `false` e rodada
    #     NOVA (silencio); rodada MISTA e a canonizacao parcial de verdade.
    #
    # (ii) SILENCIADOR. O detector lia apenas `state` e ignorava o mecanismo de
    #     exclusao deliberada que o proprio schema oferece
    #     (`silence_canonization_alert` + `silence_canonization_reason`).
    #     Medido: dos 37 artefatos acusados em tres temas, **27 eram decisao
    #     declarada por escrito** ("permanecem NAO CANONIZADOS POR DESENHO") —
    #     73% de falso positivo sobre decisao fundamentada e mais antiga que o
    #     detector. E nao havia escape: canonizar reverte a decisao escrita, e
    #     `.coreignore` remove do roster INTEIRO (apagando o denominador). A
    #     assimetria fecha o argumento: a v1.94.0 introduziu
    #     `silenced_with_open_p0`, que COBRA o silenciador — o plugin sabe ler
    #     o campo; so nao o honrava quando ele estava legitimamente ligado.
    def _da_rodada(item):
        """Discriminador de rodada datada dentro do tema (v1.95.0).

        A rodada e o diretorio imediatamente sob `core/{tema}/` quando ele
        existe — a mesma convencao que os 6 schemas de rodada datada usam
        (`core/{topico}/{capability}/{run-id}/` ou `core/{topico}/{run-id}/`).
        Artefato direto sob o tema (README do topico, `_errata.md`) devolve
        None: ele nao pertence a rodada nenhuma.
        """
        partes = (item.get("path") or "").split("/")
        return "/".join(partes[2:-1]) if len(partes) > 3 else None

    for _tm, _itens in sorted(_por_tema.items()):
        _canon = [i for i in _itens if i.get("state") == "canonized"]
        # (ii) exclusao declarada sai do numerador do achado
        _pre = [i for i in _itens
                if i.get("state") != "canonized"
                and not i.get("silence_canonization_alert")]
        # (i) rodada cujos artefatos sao TODOS nao-canonizados e rodada NOVA
        _por_rodada = {}
        for i in _pre:
            _por_rodada.setdefault(_da_rodada(i), []).append(i)
        _novas = set()
        for _rid, _da in _por_rodada.items():
            if _rid is None:
                continue
            _irmaos = [i for i in _itens if _da_rodada(i) == _rid]
            if all(i.get("state") != "canonized" for i in _irmaos):
                _novas.add(_rid)
        _pre = [i for i in _pre if _da_rodada(i) not in _novas]
        if _canon and _pre:
            warnings.append({
                "path": f"core/{_tm}/",
                "severity": "medium",
                "warning": (
                    f"partial_canonization: o tema `{_tm}` esta canonizado "
                    f"({len(_canon)}/{len(_itens)}), e {len(_pre)} artefato(s) "
                    "seguem `pointed_from_briefing: false` — invisiveis para a "
                    "modelagem: sem `empirical_anchor`, fora do indice de "
                    "drift, e sem cobranca de consumo. Acontece por default "
                    "quando um tema canonizado cresce. Rode `/canonize "
                    f"{_tm}` de novo. Nao-apontados: "
                    + ", ".join(sorted(i["path"] for i in _pre)[:6])
                    + (" ..." if len(_pre) > 6 else ""))})

    # --- v1.85.0: stamp_desync (carimbo do header x mtime do arquivo) ---
    # O `core_drift_index` le `briefing_version_at_last_update` como verdade
    # sobre o mundo. Quem escreve esse campo — e o `last_updated_at` ao lado —
    # e o hook `PostToolUse`, que dispara em Edit/Write/MultiEdit e SO neles.
    # Escrita por shell (`python3 - <<EOF`, `cat >`, `sed -i`, `tee`) nao e
    # patologica: e o caminho natural de uma substituicao em massa. E ela nao
    # carimba. O artefato pode ser reescrito por completo e continuar com o
    # carimbo antigo — o indice o le como em-dia, ou como divergente, conforme
    # a ferramenta que foi usada, nao conforme o conteudo.
    #
    # REGRA DE DOIS SINAIS. Comparar carimbo com mtime cru teria um falso
    # positivo estrutural: num clone/checkout fresco o git seta mtime=agora em
    # TODOS os arquivos, e o core/ inteiro dispararia. Entao exige-se tambem
    # que o CONTEUDO tenha mudado desde a rodada anterior (sha != sha). No
    # clone fresco: primeira rodada sem linha de base (silencio), rodadas
    # seguintes com sha igual (silencio). Na escrita por shell: sha muda e o
    # carimbo fica parado — dispara.
    _stamp_tol = drift_thresholds.get("stamp_desync_hours") or 48
    for _nid, _cm in core_meta.items():
        _rel = core_nodes.get(_nid, {}).get("current_path")
        if not _rel:
            continue
        _lu = _cm.get("last_updated_at")
        _mt = files_index.get(_rel)
        _prev_sha = prev["files_sha"].get(_rel)
        _cur_sha = scanned.get(_rel, (None, None))[1]
        if not (_lu and _mt and _prev_sha and _cur_sha
                and _prev_sha != _cur_sha):
            continue
        _delta = _iso_delta_hours(_mt, _lu)
        if _delta is None or _delta <= _stamp_tol:
            continue
        warnings.append({
            "path": _rel,
            "warning": (f"stamp_desync: o conteudo mudou desde a rodada "
                        f"anterior e `last_updated_at` ({_lu}) esta "
                        f"{_delta:.0f}h atras do mtime ({_mt}) — escrita fora "
                        "do hook de carimbo? O `core_drift_index` le o carimbo "
                        "como verdade; recarimbe o header (ou re-salve pelo "
                        "editor, com o hook ativo).")})

    # --- passo 4.5/4.6: nodes ---
    nodes = {}
    node_desc = {}
    for rel, fm in fm_by_path.items():
        node_id = resolve_node_id(rel, fm)
        desc = canonical_description(node_id, fm, body_by_path.get(rel, ""))
        if desc:
            node_desc[rel] = desc
        if node_id:
            phase = phase_of_path(rel)
            # v1.71.0 (B-1) — a pista sai do PATH do artefato, nao da track
            # ativa: numa sessao de branch, todo artefato de trunk era carimbado
            # `branch` (e vice-versa), zerando o filtro `WHERE track=...` dos
            # contadores e a regra de sombreamento branch x trunk.
            n_track, n_branch_slug, _legacy = track_of_path(rel)
            nodes[node_id] = {
                "node_id": node_id, "current_path": rel,
                "namespace": PHASE_TO_NAMESPACE.get(phase, phase or "unknown"),
                "track": n_track,
                "branch_slug": n_branch_slug,
                "last_seen_run_id": run_id,
                "canonical_description": desc,
                "previous_paths": [],
            }
    # A1 — nodes core: de primeira classe (para os edges resolverem to_node_id)
    for node_id, cn in core_nodes.items():
        nodes[node_id] = cn
    renames = detect_renames(nodes, prev["node_index"], run_id, now)
    path_to_node = {n["current_path"]: nid for nid, n in nodes.items()}
    # BUG B: indices reversos id -> current_path (para anchors que citam node-id
    # em vez de path, ex. `covers` via spec_ref='slice-spec-f0-foundation').
    node_to_path = {nid: n["current_path"] for nid, n in nodes.items()}
    bareid_to_path = {}   # id-sem-namespace -> path (drop-on-collision; nao adivinha)
    for nid, n in nodes.items():
        bare = nid.split(":", 1)[1] if ":" in nid else nid
        bareid_to_path[bare] = None if bare in bareid_to_path else n["current_path"]
    bareid_to_path = {k: v for k, v in bareid_to_path.items() if v is not None}
    # passo 5: mapa previous_path -> current_path (auto-migracao de ancora)
    prevpath_to_current = {}
    for n in nodes.values():
        for pp in n.get("previous_paths", []):
            prevpath_to_current[pp["path"]] = n["current_path"]

    # --- passo 4: extrair edges (todos os discovery-kinds) ---
    candidates = []
    cohesive_sets = []
    fragments = {}
    inline_ambiguous = []
    for rel, fm in fm_by_path.items():
        # v1.85.0 — `sources[].type` NAO e um EdgeType: o vocabulario canonico
        # da chave e `briefing | lens | gate_adr | constraint | dag` (a natureza
        # da fonte), e `sources[]` SEMPRE materializa `source`. Avisar sobre
        # todo `type` descartado acusaria todo artefato conformante aos
        # templates — ruido puro.
        #
        # O caso que merece aviso e outro e estreito: o autor escreveu ali um
        # nome que E do catalogo de EdgeTypes (ex.: `type: data_ref`). Nesse
        # caso ele tentou declarar SEMANTICA DE ARESTA, o motor reescreve para
        # `source` em silencio, e a intencao se perde sem sinal nenhum. A
        # mensagem aponta a rota onde o tipo e honrado.
        for _it in (fm.get("sources") or []):
            _declared = _it.get("type")
            if (_declared and _declared in EDGE_TYPES
                    and _declared != "source"):
                warnings.append({
                    "path": rel,
                    "severity": "medium",
                    "warning": "source_type_discarded: `sources[]` declara "
                               f"`type: {_declared}` (um EdgeType), mas esta "
                               "chave SEMPRE materializa `source` — o tipo e "
                               "descartado. Para uma aresta tipada use "
                               "`manual_edges[]` (onde `type` e honrado — e, "
                               "desde a v1.95.0, um `type` fora do catalogo "
                               "AVISA em vez de sumir) ou a familia "
                               "correspondente de `anchor_refs`."})
        candidates += edges_from_sources_consumers(rel, fm)
        candidates += edges_from_anchor_refs(rel, fm)
        # v1.115.0 — R1: o campo existia ha tres rodadas e o motor tinha ZERO
        # ocorrencias dele. Medido: 5 -> 0 e 12 -> 0 arestas.
        candidates += edges_from_transversal_bindings(rel, fm.get("_raw") or "")
        # v1.144.0 — o `anchor_to[]` do perfil frontend, que nunca virou aresta.
        candidates += edges_from_frontend_profile(rel, fm.get("_raw") or "")
        # v1.154.0 — os cinco blocos irmaos com o MESMO defeito, medidos nesta
        # auditoria: 5 de 7 blocos `anchor_to[]` emitiam zero. Agora 7 de 7.
        candidates += edges_from_outline_anchor_to(rel, fm.get("_raw") or "")
        # v1.155.0 — a fronteira estocastica reconectada: os refs prometidos
        # "convertidos pelo brain-map" desde a criacao do schema, com 0
        # emissores medidos. Sobem ao frontmatter e viram aresta.
        candidates += edges_from_stochastic_boundary(rel, fm.get("_raw") or "")
        candidates += edges_from_spec_anchors(rel, fm)
        candidates += edges_from_manual(rel, fm, warnings)
        candidates += edges_from_architecture_adr_ref(rel, fm)
        candidates += edges_from_closes_findings(rel, fm)
        candidates += edges_from_supersedes_run(rel, fm)
        # v1.123.0 — o artefato de REVISAO declara `supersedes[]` por SECAO.
        # O EdgeType estava no catalogo do motor e nenhuma capacidade o
        # emitia: medido, 314 artefatos com banner de drift em prosa e ZERO
        # arestas `supersedes`. **O grafo sabe representar o tempo; a
        # pipeline so escrevia o espaco.**
        candidates += edges_from_supersedes(rel, fm, fm.get("_raw") or "")
        candidates += edges_from_revision_adr(rel, fm)
        candidates += edges_from_consults_canonical(rel, fm, plugin_root)
        candidates += edges_from_findings_returned(rel, fm)
        c_edges, cset, _ = edges_from_cohesive(rel, fm, run_id)
        candidates += c_edges
        if cset:
            cohesive_sets.append(cset)
        if fm.get("substrate_status") == "cohesive_fragment":
            fragments[rel] = fm
        conf, amb = edges_from_inline_links(rel, body_by_path.get(rel, ""))
        candidates += conf
        inline_ambiguous += amb
    candidates += sibling_edges_for_cohesive_sets(cohesive_sets)
    # v1.103.0 — a linhagem entre rodadas nasce em `core/`, e a cadeia de
    # extratores `edges_from_*` roda sobre os `.md` do BRAIN. Sem este laco, um
    # `supersedes_run:` no frontmatter de uma rodada datada — que e onde ele
    # SEMPRE vive — nao produziria aresta nenhuma, e a afirmacao "esta rodada
    # substitui aquela" continuaria em prosa.
    for _rel, _fmx in sorted(core_fm_text.items()):
        _fm_lin = {
            "supersedes_run": _top_scalar(_fmx, "supersedes_run"),
            "supersedes_scope": _top_scalar(_fmx, "supersedes_scope"),
            "previous_run": _top_scalar(_fmx, "previous_run"),
        }
        if _fm_lin["supersedes_run"] or _fm_lin["previous_run"]:
            candidates += edges_from_supersedes_run(_rel, _fm_lin)

    candidates += empirical_candidates   # A1 — empirical_anchor (fwd) + reverse
    autofix = cohesive_autofix_proposals(fragments, cohesive_sets)
    warnings += cohesive_set_assertions(cohesive_sets, fragments, fm_by_path,
                                        files_index, body_by_path, brain_slug)
    warnings += substrate_ceiling_report(sizes_by_path, fm_by_path,
                                        brain_root)

    # --- BUG A: indexar core/ referenciado (sibling do Brain, fora do brain_root) ---
    # Os alvos core/ dos edges empirical_anchor (e source/data_ref via ../core/)
    # precisam existir em files_index/section_index para nao virarem falso-broken.
    # referenced-only (CORE_FOLDER_PROTOCOL): so os core/ que algum edge aponta.
    referenced_core = set()
    for e in candidates:
        tp, _ = normalize_path_anchor(e["to"], brain_slug)
        if tp and tp.startswith("core/") and tp.endswith(".md"):
            referenced_core.add(tp)
    for rel, abspath in glob_core_artifacts(repo_root, referenced_core).items():
        if rel in scanned:     # nunca sobrescreve um .md do Brain
            continue
        try:
            mtime, sha = stat_and_hash(abspath)
            with open(abspath, encoding="utf-8", errors="replace") as f:
                content = f.read()
        except OSError as exc:
            warnings.append({"path": rel, "warning": f"core_read_error: {exc}"})
            continue
        scanned[rel] = (mtime, sha)
        _fm_text, body = split_frontmatter(content)
        body_by_path[rel] = body
        slugs, _dups = build_section_index(body)   # headings de core/X#secao
        section_index[rel] = slugs
        files_index[rel] = mtime
        core_scanned.add(rel)
        # NB: este bloco cobre core/ referenciado mas NAO-canonizado — file-target
        # only, sem node de saida (edges source/data_ref a ele podem ter to_node_id
        # null). O core/ CANONIZADO (pointed_from_briefing: true) e materializado
        # como node `core:` pela descoberta de core/ canonizado (A1, v1.63.0), e os
        # edges empirical_anchor a ele carregam to_node_id.

    # --- resolver node_ids nos edges + normalizar paths + id + status ---
    edges_by_id = {}
    auto_migrated = []
    for e in candidates:
        from_p, from_sec = normalize_path_anchor(e["from"], brain_slug)
        to_p, to_sec = normalize_path_anchor(e["to"], brain_slug)
        # passo 5: auto-migrar ancora que aponta path renomeado (previous_paths)
        if to_p not in files_index and to_p in prevpath_to_current:
            new_to = prevpath_to_current[to_p]
            auto_migrated.append({"edge_from": from_p, "old_to": to_p,
                                  "new_to": new_to})
            to_p = new_to
        # BUG B: ancora que cita node-id (namespaced ou bare) em vez de path
        # (ex. covers via spec_ref). Resolve so quando ainda nao casa um arquivo.
        if to_p not in files_index:
            resolved = node_to_path.get(to_p) or bareid_to_path.get(to_p)
            if resolved:
                to_p = resolved
        # v1.95.0 — ALVO QUE E DIRETORIO.
        #
        # `broken_cause` so tinha `artifact_not_found` e `section_not_found`, e
        # um diretorio existente nao e nenhum dos dois: o operador recebia
        # "artefato nao encontrado" para um caminho que o `ls` encontra.
        #
        # E o erro e INDUZIDO PELO PROPRIO SUBSTRATO: os temas de `core/` sao
        # apresentados como pastas em toda a documentacao
        # (`core/solution-design/{capability}/`,
        # `core/system-planes/planes/{id}/`), entao apontar para a pasta e a
        # leitura natural de quem seguiu o schema. Medido: quatro ocorrencias
        # numa unica sessao, todas a mesma confusao.
        #
        # Quando o diretorio contem UM unico `.md` — ou um `README.md` — nao ha
        # adivinhacao a fazer: resolve-se para ele e AVISA-SE. Quando ha
        # ambiguidade, a aresta quebra com a causa certa
        # (`target_is_directory`), que e o que permite ao operador corrigir
        # com copiar-e-colar em vez de investigar.
        if to_p not in files_index:
            _cands = sorted(x for x in files_index
                            if x.startswith(to_p.rstrip("/") + "/")
                            and "/" not in x[len(to_p.rstrip("/")) + 1:])
            if _cands:
                _pick = None
                if len(_cands) == 1:
                    _pick = _cands[0]
                else:
                    _rd = [x for x in _cands
                           if os.path.basename(x).lower() == "readme.md"]
                    if len(_rd) == 1:
                        _pick = _rd[0]
                if _pick:
                    warnings.append({
                        "path": e.get("from") or from_p,
                        "severity": "low",
                        "warning": (
                            "anchor_target_is_directory: a ancora aponta para "
                            "o DIRETORIO `" + to_p + "`, e ele resolve sem "
                            "ambiguidade para `" + _pick + "`. Resolvida "
                            "nesta rodada; corrija a ancora para que ela pare "
                            "de depender da resolucao.")})
                    to_p = _pick
                else:
                    e["_dir_candidates"] = _cands[:6]
        if from_p == to_p:     # §6 sem auto-edge
            continue
        e["from"], e["to"] = from_p, to_p
        e["source_section"] = e.get("source_section") or from_sec
        e["target_section"] = e.get("target_section") or to_sec
        e["from_node_id"] = path_to_node.get(from_p)
        e["to_node_id"] = path_to_node.get(to_p)
        e["id"] = compute_edge_id(
            e["from_node_id"], e["to_node_id"], from_p, to_p, e["type"],
            e["source_section"], e.get("target_section"),
            finding_ref=(e.get("_finding_meta") or {}).get("finding_ref"))
        # v1.77.0 — id no formato ANTERIOR, para a heranca one-shot de
        # `created_at`/`stale_history` na primeira rebuild pos-migracao.
        e["_legacy_id"] = compute_edge_id(
            e["from_node_id"], e["to_node_id"], from_p, to_p, e["type"],
            e["source_section"], None, legacy=True)
        # v1.84.0 — classe do alvo fora do indice (stat), ANTES do status:
        # "nao esta no indice" deixa de ser sinonimo de "nao existe".
        tclass = None
        if to_p not in files_index:
            tclass = classify_unindexed_target(
                to_p, e["type"], brain_root, repo_root, plugin_root)
        e["target_class"] = tclass
        # linha de base: o sha do conteudo relevante na ultima vez que este edge
        # esteve valid. `_legacy_id` cobre a heranca one-shot da v1.77.0.
        base_sha = (prev["target_sha"].get(e["id"])
                    or prev["target_sha"].get(e["_legacy_id"]))
        st, reason, bcause = compute_status(
            e, files_index, section_index, is_phase2_target(to_p),
            sha_index=sha_index, slices=section_slices,
            prev_target_sha=base_sha, target_class=tclass)
        e["status"], e["stale_reason"], e["broken_cause"] = st, reason, bcause
        # CARRY-FORWARD da linha de base (v1.84.0). Capturar o sha corrente
        # quando `valid`; PRESERVAR o anterior enquanto stale/broken. Sem isto,
        # a rodada seguinte compararia o alvo com ele mesmo e o stale se curaria
        # sozinho sem que nada tivesse sido lido — e a idempotencia byte-a-byte
        # do snapshot quebraria (rodada N+1 diferente da N sem mudanca alguma).
        if st == "valid" and not tclass:
            e["target_content_sha"] = relevant_target_sha(
                e, sha_index, section_slices)
        else:
            e["target_content_sha"] = base_sha
        # v1.69.0 — os edges empirical_anchor/_reverse ja chegam com
        # track/branch_slug DERIVADOS por-anchor (Canonize 360). Nunca
        # sobrescreve o derivado.
        # v1.71.0 (B-1) — os demais DERIVAM do path do artefato de ORIGEM do
        # edge (nao mais da track ativa): um edge que sai de
        # `modeling/branches/{NNN}-{slug}/...` e da branch, esteja a sessao no
        # trunk ou nao. E o que torna o sombreamento branch x trunk computavel.
        if "track" not in e:
            e_track, e_branch_slug, _legacy = track_of_path(from_p)
            e["track"] = e_track
            e["branch_slug"] = e_branch_slug
        # v1.77.0 — heranca ONE-SHOT. O id mudou para todo edge com
        # target_section; sem isto, `created_at` viraria `now` em massa na
        # primeira rebuild pos-migracao e a idade real do edge se perderia.
        # A heranca por `_legacy_id` e SEMPRE segura para created_at (N ids
        # novos herdando a mesma data de nascimento do id antigo e a verdade:
        # eles sao o mesmo edge semantico, reindexado com mais precisao).
        e["created_at"] = (prev["created_at"].get(e["id"])
                           or prev["created_at"].get(e.get("_legacy_id"))
                           or now)
        e["last_verified_at"] = now
        edges_by_id[e["id"]] = e

    # dedup por precedencia + bidirectional pairing
    deduped = dedup_edges(list(edges_by_id.values()))
    edges_by_id = {e["id"]: e for e in deduped}
    assign_bidirectional_pairs(edges_by_id)

    # --- v1.89.0: piso de CONTEUDO na severidade de drift ---
    #
    # Ate a v1.88.0 a severidade do drift era ARITMETICA PURA DE VERSAO: quantos
    # minors o briefing andou desde o carimbo do artefato. Nenhum bit de
    # conteudo entrava na conta — nem se a secao ancorada mudou, nem se o tema
    # sequer foi tocado.
    #
    # O efeito foi medido tres vezes, em experimento controlado, e e brutal: um
    # unico bump MINOR levou o indice de 86 para 546 linhas, movendo 529 delas
    # de `medium` para `high`, **sem que um byte de nenhum tema divergisse**. Um
    # bump PATCH, com os mesmos temas e o mesmo grafo, moveu ZERO linhas. A
    # variavel isolada: o indice responde ao NUMERO, e a nada mais.
    #
    # E dois mecanismos do mesmo plugin pediam coisas opostas. A regra `OWNED`
    # obriga a bumpar MINOR quando ha secao nova — e se justifica assim: "se a
    # versao nao avanca quando o corpo muda, o unico detector de drift que
    # funciona fica cego". O indice respondia a cada bump honesto com uma
    # escalada em massa. **O projeto disciplinado, que bumpa corretamente, vivia
    # em `high` permanente; o que nunca bumpa vivia com o indice limpo enquanto
    # divergia em silencio.** O detector recompensava exatamente o
    # comportamento que a regra de bump existe para impedir.
    #
    # O INSTRUMENTO JA EXISTE e nao custa campo novo: a aresta
    # `empirical_anchor_reverse` aponta do artefato core/ PARA a secao ancorada
    # do briefing, e desde a v1.84.0 o status dela distingue `semantic_drift`
    # (a FATIA ancorada mudou) de `content_changed` (o arquivo mudou fora dela)
    # de `valid` (nada relevante mudou). E exatamente a pergunta certa: **o
    # briefing mudou ONDE este artefato aponta?**
    #
    # A escada de versao permanece como TETO; isto acrescenta o PISO que
    # faltava. Degradacao declarada: sem a aresta reversa ou sem linha de base
    # (primeira rodada pos-upgrade), a severidade de versao prevalece intocada.
    _rev_by_pair = {}
    for _e in edges_by_id.values():
        if _e["type"] == "empirical_anchor_reverse":
            _rev_by_pair[(_e["from"], _e["to"], _e.get("target_section"))] = _e
    for _e in edges_by_id.values():
        meta_emp = _e.get("_empirical_meta")
        if _e["type"] != "empirical_anchor" or not meta_emp:
            continue
        if meta_emp.get("drift_severity") in (None, "info"):
            continue
        # a reversa e o espelho: from/to invertidos, mesma secao ancorada
        rev = _rev_by_pair.get((_e["to"], _e["from"], _e.get("source_section")))
        if rev is None:
            continue
        st, reason = rev.get("status"), rev.get("stale_reason")
        tem_secao = bool(rev.get("target_section"))
        if st == "valid":
            relevante = False          # nada mudou no alvo — nem touch conta
        elif tem_secao:
            relevante = (reason == "semantic_drift")
        else:
            # ancora de arquivo inteiro: `content_changed` E o sinal disponivel
            relevante = (reason in ("semantic_drift", "content_changed"))
        if not relevante:
            meta_emp["drift_severity"] = "info"
            meta_emp["drift_floored_by_content"] = 1

    # v1.71.0 — incoming_anchors_count POS-DEDUP: era `len(pointed_from_anchors)`
    # cru (pre-dedup), entao podia EXCEDER os edges empirical_anchor realmente
    # materializados (dois anchors que normalizam para o mesmo path#secao —
    # ex. um com o prefixo `{slug}-brain/` e outro sem — colapsam num edge so).
    # O campo passa a contar o que existe no grafo, nao o que o header declara.
    incoming_by_node = {}
    for e in edges_by_id.values():
        if e["type"] == "empirical_anchor" and e.get("to_node_id"):
            incoming_by_node[e["to_node_id"]] = incoming_by_node.get(
                e["to_node_id"], 0) + 1
    for node_id, cm in core_meta.items():
        cm["incoming_anchors_count"] = incoming_by_node.get(node_id, 0)

    # cura de SECTION-ANCHOR DRIFT (v1.67.0): re-apontamento PROPOSTO (não
    # aplicado — o agente brain-map aplica após human-gate) de âncoras quebradas
    # por rename de heading OU fragmentação P19.
    section_autofix, section_ambiguous = section_anchor_autofix_proposals(
        list(edges_by_id.values()), body_by_path, cohesive_sets)

    # stale_history + transicoes
    #
    # v1.77.0 — heranca ONE-SHOT de status/stale_history por `_legacy_id`,
    # porem SO quando o mapeamento e 1:1. Quando um id antigo se desdobrou em
    # varios novos (o caso que a mudanca de identidade existe para permitir:
    # N secoes do mesmo destino que antes colidiam), copiar a historia para
    # todos FABRICARIA historico — cada um receberia transicoes que nunca
    # viveu. Nesses casos a historia recomeca, que e o registro honesto.
    _legacy_fanout = {}
    for e in edges_by_id.values():
        lid = e.get("_legacy_id")
        if lid:
            _legacy_fanout[lid] = _legacy_fanout.get(lid, 0) + 1
    edge_identity_migrated = 0

    def _prev_of(e, table, default=None):
        nonlocal edge_identity_migrated
        if e["id"] in table:
            return table[e["id"]]
        lid = e.get("_legacy_id")
        if lid and lid in table and _legacy_fanout.get(lid) == 1:
            edge_identity_migrated += 1
            return table[lid]
        return default

    stale_history = {}
    for e in edges_by_id.values():
        sh = update_stale_history(
            e, _prev_of(e, prev["status"], "valid"),
            _prev_of(e, prev["stale_history"]), now)
        if sh:
            stale_history[e["id"]] = sh
    transitions = compute_transitions(
        list(edges_by_id.values()), prev["status"], run_id,
        prev["run_id"], now)

    # --- materializar .db temp ---
    # garante _graph/ antes de abrir o .db temp (Brain novo sem _graph/ ainda —
    # open_db falha se o diretorio-pai nao existe; idempotente para projeto
    # materializado, onde _graph/ ja existe).
    os.makedirs(graph_dir, exist_ok=True)
    tmp_db = db_path + f".tmp-{run_id}"
    if os.path.exists(tmp_db):
        os.remove(tmp_db)
    files_rows = [{"path": p, "sha256": scanned[p][1], "mtime": scanned[p][0],
                   "last_seen_run_id": run_id,
                   "is_core": 1 if p in core_scanned else 0} for p in scanned]
    totals_placeholder = {}
    con = open_db(tmp_db)
    apply_ddl(con)
    header_meta = {
        "schema_version": SCHEMA_VERSION, "generator_run_id": run_id,
        "generated_at": now, "active_track_type": meta["active_track_type"],
        "active_track_branch_slug": meta["active_track_branch_slug"],
        "project_slug": brain_slug or "", "plugin_version":
        meta.get("plugin_version") or "",
        "previous_run_id": prev["run_id"] or "",
    }
    snapshot = {"run_id": run_id, "generated_at": now,
                "active_track_type": meta["active_track_type"],
                "active_track_branch_slug": meta["active_track_branch_slug"],
                "totals": totals_placeholder}
    upsert_all(con, files_rows, list(nodes.values()),
               list(edges_by_id.values()), cohesive_sets, snapshot,
               header_meta, stale_history, node_core_meta=core_meta,
               node_pointed_from_anchors=core_anchors, transitions=transitions)
    totals = select_totals(con)
    # regravar snapshot com totals reais
    con.execute("UPDATE snapshots SET totals_json=? WHERE run_id=?",
                (json.dumps(totals, sort_keys=True), run_id))
    con.commit()

    # A8 — ciclos depends_on (computados uma vez; alimentam gate + index.yaml)
    dependency_cycles = detect_dependency_cycles(con)
    # v1.64.0 — roster de todo core/ (canonizado + pre-canonical) para o
    # index.yaml (pre-canonical nao vive no .db; enumeracao pura de headers).
    core_index = build_core_index(repo_root)
    # v1.94.0 — a combinacao proibida: P0 aberta com o alerta silenciado.
    warnings += check_silenced_with_open_p0(core_index)
    # v1.157.0 — o realizado contra o declarado + a regra 7 do bug-log.
    warnings += check_writes_vs_touched(fm_by_path, brain_slug)
    warnings += check_bug_brain_impact_links(fm_by_path)
    # v1.85.0 — o mapa raiz declara-se automatico e nao tem executor.
    if meta["active_track_type"] == "trunk":
        warnings += check_root_agents_md(
            repo_root, core_index, meta.get("plugin_version"),
            briefing_version_current)

    header = {"project_slug": brain_slug or "", "generated_at": now,
              "generated_by": GENERATOR, "run_id": run_id,
              "active_track_type": meta["active_track_type"],
              "active_track_branch_slug": meta["active_track_branch_slug"],
              "totals": totals}
    edges_yaml = emit_edges_yaml(con, header)
    # v1.95.0 — o conjunto de rodadas datadas IMUTAVEIS, derivado do roster
    # que o rebuild acabou de montar. Alimenta a classe `drift_by_design`.
    immutable_paths = {e["path"] for e in (core_index or [])
                       if e.get("immutable_run")}
    _tdi = build_transversal_decision_index(fm_by_path)
    _sci = build_surface_coverage_index(fm_by_path, core_fm_text)
    _lci = build_lens_coverage_index(fm_by_path, plugin_root)
    index_yaml = emit_index_yaml(con, header, dependency_cycles, core_index,
                                 immutable_paths=immutable_paths,
                                 thresholds=drift_thresholds,
                                 transversal_decision_index=_tdi,
                                 surface_coverage_index=_sci,
                                 lens_coverage_index=_lci)
    agents_md = generate_agents_md(con, header, node_desc)
    # v1.120.0 — o gerador confere o proprio produto ANTES de entrega-lo.
    warnings += reparse_projection(edges_yaml, "edges.yaml")
    warnings += reparse_projection(index_yaml, "index.yaml")

    # --- contadores SDD derivados (passo 11.8) ---
    # v1.74.0 — a chave de delivery respeita os DOIS layouts de tasks.
    #
    # Ate v1.73.0 a chave era sempre `rel.split("/tasks/")[0]`. Isso e correto no
    # layout aninhado (`sdd/deliveries/{d}/tasks/`), onde o prefixo E a delivery.
    # No layout FLAT (`sdd/tasks/*.md`) o prefixo degenera para `sdd` — TODAS as
    # tasks do projeto caem num balde unico, e `deliveries_implemented` so pode
    # valer 0 ou 1, valendo 1 apenas se cada task de cada delivery estiver done.
    # Nao e imprecisao: e incapacidade estrutural de contar.
    #
    # No layout flat a delivery e derivada do `spec_ref` da task. Task flat sem
    # `spec_ref` nao tem como ser atribuida — e EXCLUIDA do computo com aviso,
    # nunca imputada a um balde arbitrario (imputar produziria contagem errada
    # com aparencia de contagem certa).
    task_status_by_delivery = {}
    for rel, fm in fm_by_path.items():
        if "/tasks/" not in rel or not fm.get("status"):
            continue
        prefix = rel.split("/tasks/")[0]
        after = rel.split("/tasks/", 1)[1]
        nested = prefix.endswith("/deliveries") or "/deliveries/" in prefix
        if nested:
            delivery = prefix
        else:
            # v1.85.0 — TRES layouts, nao dois. Ate aqui o motor conhecia o
            # aninhado (`sdd/deliveries/{d}/tasks/`, onde o prefixo E a
            # delivery) e o flat (`sdd/tasks/`, resolvido por `spec_ref` desde
            # a v1.74.0). O layout que o PROPRIO plugin materializa em branch —
            # `sdd/branches/{NNN}-{slug}/tasks/{d}/` — caia no segundo braco
            # com o prefixo `sdd/branches/{NNN}-{slug}`, que e o MESMO para
            # todas as deliveries: elas colapsavam num balde so.
            #
            # O modo de falha piorava com o sucesso. Com fatias em aberto o
            # colapso produzia 0 contra N fechadas — visivelmente absurdo, logo
            # inofensivo. Quando a ultima fatia fechava, TODAS as tasks ficavam
            # `done` e o mesmo colapso passava a produzir 1: um numero
            # plausivel, que parece um projeto que acabou de fechar a primeira
            # fatia. O zero se denunciava; o um, nao.
            spec_ref = fm.get("spec_ref")
            if spec_ref:
                delivery = normalize_path_anchor(str(spec_ref), brain_slug)[0]
                if delivery not in files_index:
                    # `spec_ref` no formato node-id (o que o task-schema pede,
                    # ex. `slice-spec-{delivery-id}`) em vez de path: resolver
                    # pelos mesmos indices do BUG B. Sem isto, a chave nao
                    # resolve track e a task some do computo em sessao de branch.
                    resolved = (node_to_path.get(delivery)
                                or bareid_to_path.get(delivery))
                    if not resolved and meta["active_track_branch_slug"]:
                        # v1.71.0 sufixa o node_id de artefato de branch com
                        # `@{slug}`; um `spec_ref` escrito como node-id nu
                        # (a forma que o task-schema pede) nunca casaria.
                        suffixed = (delivery + "@"
                                    + meta["active_track_branch_slug"])
                        resolved = (node_to_path.get(suffixed)
                                    or bareid_to_path.get(suffixed))
                    if resolved:
                        delivery = resolved
            elif "/" in after:
                # `tasks/{delivery}/task.md` — o segmento seguinte E a delivery.
                delivery = prefix + "/tasks/" + after.split("/", 1)[0]
            else:
                warnings.append({
                    "path": rel,
                    "warning": "flat_task_without_spec_ref: task em layout flat "
                               "(`sdd/tasks/`) sem `spec_ref` — sem ela a task "
                               "nao pode ser atribuida a uma delivery e fica "
                               "FORA do computo de deliveries_implemented."})
                continue
        task_status_by_delivery.setdefault(delivery, []).append(
            fm.get("status"))
    derived = derive_counters(con, task_status_by_delivery,
                              meta["active_track_type"],
                              meta["active_track_branch_slug"])
    counter_drift = {k: {"metadata": meta["sdd_progress"].get(k), "derived": v}
                     for k, v in derived.items()
                     if meta["sdd_progress"].get(k) is not None
                     and meta["sdd_progress"].get(k) != v}

    self_check_ok = True
    index_self_check_ok = True
    if self_check:
        self_check_ok = _run_self_check(con, edges_yaml)
        index_self_check_ok = _run_index_self_check(con, index_yaml)

    # v1.120.0 — a integridade de ARTEFATO passa a viver no `.db`.
    #
    # O Stop hook (`brain_drift_check_hook.py`) le o `.db` e alertava sobre
    # cinco classes — `counter_drift`, `broken`, `section_drift`,
    # `stale_persistent`, `core_drift` —, **nenhuma delas de integridade de
    # artefato**. O motor detectava slug duplicado, frontmatter ilegivel e
    # artefato nao lido, e o resultado morria no relatorio do rebuild, que
    # ninguem le fora do momento em que o roda. Medido em campo: setecentas e
    # vinte e duas duplicatas de slug atravessaram quatro rebuilds e o `check`
    # do proprio hook de drift sem uma palavra — **o detector rodava e o canal
    # nao existia**.
    #
    # Duas chaves no `meta` (k/v, sem DDL nova) fecham o canal: a contagem e o
    # ROSTER de classes. O roster e o que torna a mensagem acionavel — "3
    # avisos" nao diz o que fazer; "`duplicate_section_slug`,
    # `frontmatter_parse_warning`" diz.
    _integridade = [w for w in sort_warnings(warnings)
                    if w.get("severity") == "high"]
    _classes_int = sorted({str(w.get("warning", "")).split(":", 1)[0].strip()
                           for w in _integridade if w.get("warning")})
    con.execute("INSERT OR REPLACE INTO meta(k,v) VALUES(?,?)",
                ("artifact_integrity_high", str(len(_integridade))))
    con.execute("INSERT OR REPLACE INTO meta(k,v) VALUES(?,?)",
                ("artifact_integrity_classes", ",".join(_classes_int)))
    # A linha de base da proxima rodada: sem ela, `metadata_key_vanished` nao
    # tem contra o que comparar — e uma comparacao sem o segundo termo e a
    # forma mais comum de detector que reporta verde sobre conjunto vazio.
    if _md_keys is not None:
        con.execute("INSERT OR REPLACE INTO meta(k,v) VALUES(?,?)",
                    ("metadata_top_keys", ",".join(_md_keys)))
    con.commit()
    con.close()

    # --- three-way diff vs disco (gate) ---
    on_disk = {
        "edges": _read_file(os.path.join(graph_dir, "edges.yaml")),
        "index": _read_file(os.path.join(graph_dir, "index.yaml")),
        "agents": _read_file(os.path.join(brain_root, "AGENTS.md")),
    }
    diff = three_way({"edges": edges_yaml, "index": index_yaml,
                      "agents": agents_md}, on_disk)

    # worklist de back-fill de consumers[] (o AGENTE aplica — no reverse writes)
    backfill = build_backfill_worklist(edges_by_id, fm_by_path)

    gate_items = {
        "new_broken": [e["id"] for e in edges_by_id.values()
                       if e["status"] == "broken"
                       and prev["status"].get(e["id"]) != "broken"],
        "new_stale": [e["id"] for e in edges_by_id.values()
                      if e["status"] == "stale"
                      and prev["status"].get(e["id"]) != "stale"],
        "node_renames": renames,
        "auto_migrated_anchors": auto_migrated,
        "cohesive_set_autofix": autofix,
        "section_anchor_autofix": section_autofix,
        "section_anchor_ambiguous": section_ambiguous,
        "inline_link_ambiguous": inline_ambiguous,
        "consumers_backfill": backfill,
        "transitions": transitions,
        "counter_drift": counter_drift,
        "dependency_cycles": dependency_cycles,   # A8 — ciclo = erro de plano
        "frontmatter_warnings": sort_warnings(warnings),
        "edge_identity_migrated": edge_identity_migrated,
    }
    # A8: ciclo depends_on bloqueia independentemente do diff (erro de plano).
    #
    # v1.74.0 — `frontmatter_zero_extraction` e `duplicate_frontmatter_key`
    # entram no gate INDEPENDENTEMENTE do diff, como os ciclos: nao sao
    # divergencia entre rodadas, sao artefato mal-formado. Uma chave com corpo
    # que extrai zero significa que as ancoras declaradas NAO existem no grafo —
    # e o artefato parece integro na leitura humana. Os vazamentos (`leaked_*`)
    # ficam como warning informativo nesta release (calibrar ruido antes de
    # bloquear), coerentes com a politica de introduzir detector novo sem
    # converter rodada verde em vermelha por surpresa.
    #
    # v1.85.0 — `cohesive_set_malformed` entra no mesmo balde, pela mesma
    # razao: um conjunto coeso quebrado nao e divergencia entre rodadas, e
    # substrato mal-formado, e a consequencia (`partial_substrate_read`) e uma
    # decisao tomada sobre evidencia parcial. ATENCAO OPERACIONAL: a cura NAO e
    # re-rodar o rebuild — e aplicar `gate.cohesive_set_autofix` ou editar os
    # fragmentos. A mensagem do finding diz isso, para que o `[r] rebuild` que
    # as skills oferecem no gate nao vire laco.
    malformed = [w for w in warnings
                 if "frontmatter_zero_extraction" in w["warning"]
                 or "duplicate_frontmatter_key" in w["warning"]
                 or "cohesive_set_malformed" in w["warning"]]
    gate_needed = bool(dependency_cycles) or bool(malformed) or bool(
        diff["changed"] and (
            gate_items["new_broken"] or gate_items["new_stale"]
            or renames or autofix or section_autofix or inline_ambiguous
            or backfill
            or counter_drift
            or [w for w in warnings if "parse_warning" in w["warning"]]))

    report = {
        "mode": "rebuild", "run_id": run_id, "generated_at": now,
        "active_track": {"type": meta["active_track_type"],
                         "branch_slug": meta["active_track_branch_slug"]},
        "totals": totals,
        "incremental": {"unchanged": len(changes["unchanged"]),
                        "changed": len(changes["changed"]),
                        "new": len(changes["new"]),
                        "missing": len(changes["missing"])},
        "diff": {"changed_artifacts": diff["changed"]},
        "sdd_progress_derived": derived,
        "gate": gate_items,
        "self_check": self_check_ok,
        "index_self_check": index_self_check_ok,
        "applied": False,
    }

    artifacts = {"tmp_db": tmp_db, "db_path": db_path,
                 "edges_yaml": edges_yaml, "index_yaml": index_yaml,
                 "agents_md": agents_md, "brain_root": brain_root,
                 "graph_dir": graph_dir,
                 "metadata_path": os.path.join(brain_root, "metadata.yaml"),
                 "sdd_progress": derived,
                 "active_track_type": meta["active_track_type"],
                 "active_track_branch_slug": meta["active_track_branch_slug"]}

    if apply:
        # v1.142.0 — a validacao da projecao vira GUARDA, nao so aviso.
        #
        # `reparse_projection` existe desde a v1.120.0 e roda ANTES da escrita,
        # com o texto certo: *"um gerador que nao valida o que produz exporta a
        # falha para o consumidor mais distante."* Mas ele emitia **warning**, e
        # `_commit` nunca o consultava: **o YAML invalido era gravado do mesmo
        # jeito.**
        #
        # E o custo e assimetrico. As duas projecoes sao a entrada canonica
        # read-only do P16 — todo agente e instruido a le-las em vez de reabrir
        # artefatos. O plugin as carrega com o proprio parser tolerante;
        # **ninguem mais tem esse parser**. Um consumidor externo com um YAML
        # conforme falha ao carregar, e o defeito so aparece em quem nao pode
        # conserta-lo.
        _inval = [w for w in warnings
                  if "generator_output_unparseable" in w.get("warning", "")]
        if _inval:
            report["blocked_by_invalid_projection"] = [w["warning"]
                                                       for w in _inval]
            sys.stderr.write(
                "[brain-map] --apply BLOQUEADO: a projecao gerada nao passa no "
                "parser estrito (%d ocorrencia(s)).\n" % len(_inval))
            for w in _inval:
                sys.stderr.write("  - %s: %s\n" % (w.get("path"),
                                                    w.get("warning")))
            sys.stderr.write(
                "  Gravar assim exportaria a falha para o consumidor mais "
                "distante — o que le a projecao sem o parser tolerante do "
                "plugin.\n")
        else:
            _commit(artifacts, report)
    else:
        # rebuild sem --apply nao escreve; descarta o tmp
        try:
            os.remove(tmp_db)
        except OSError:
            pass
    return report, gate_needed, artifacts


def load_prev_files_from_prev(prev, db_path):
    """{path: (sha, mtime)} do .db anterior (para classify_changes)."""
    out = {}
    if not os.path.exists(db_path):
        return out
    try:
        con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, timeout=2.0)
        for path, sha, mtime in con.execute(
                "SELECT path, sha256, mtime FROM files"):
            out[path] = (sha, mtime)
        con.close()
    except sqlite3.Error:
        pass
    return out


def derive_counters(con, task_status_by_delivery,
                    track_type="trunk", branch_slug=None):
    """Passo 11.8 — contadores SDD derivados do grafo (nunca hand-`+1`),
    ESCOPADOS A TRACK ATIVA (v1.58.0+).

    deliveries_spec = nodes sdd:slice-spec-*; deliveries_planned = sdd:impl-plan-*
    (ou sdd:plan-*); deliveries_implemented = deliveries cujas tasks estao TODAS
    num status TERMINAL. task_status_by_delivery: {delivery_key: [status,...]}.

    v1.92.0 — o terminal deixou de ser so `done`. Uma task pode terminar porque
    o trabalho dela **deixou de ser necessario** (a fatia mudou, outra task a
    absorveu, a premissa caiu). Sem um terminal para isso, ela ficava `blocked`
    para sempre — e `blocked` significa "parou e precisa de acao", exatamente o
    oposto do que aconteceu. Uma delivery inteira ficava eternamente
    "nao-implementada" por causa de uma task que ninguem deveria retomar.

    Ate v1.57.0 contava nodes/deliveries GLOBALMENTE (trunk + todas as branches
    misturados) e o valor era escrito em todos os blocos sdd_progress. Agora conta
    so a track ativa (coluna `nodes.track`/`branch_slug` + prefixo de path do
    delivery_key), coerente com o active-track gating (P11)."""
    is_branch = bool(track_type == "branch" and branch_slug)

    def count_like(pattern):
        if is_branch:
            r = con.execute(
                "SELECT count(*) FROM nodes WHERE node_id LIKE ? "
                "AND track='branch' AND branch_slug=?",
                (pattern, branch_slug)).fetchone()
        else:
            r = con.execute(
                "SELECT count(*) FROM nodes WHERE node_id LIKE ? AND track='trunk'",
                (pattern,)).fetchone()
        return int(r[0]) if r else 0

    def in_active_track(delivery_key):
        # v1.71.0 — a pista do delivery sai de `track_of_path` (a MESMA derivacao
        # dos nodes/edges). O teste literal `f"branches/{slug}/"` de ate v1.70.0
        # nunca casava a pasta canonica `branches/{NNN}-{slug}/`
        # (_core/BRANCH_FOLDER_NAMING.md), zerando deliveries_implemented em
        # toda sessao de branch.
        d_track, d_slug, _legacy = track_of_path(delivery_key)
        if is_branch:
            return d_track == "branch" and d_slug == branch_slug
        return d_track == "trunk"

    implemented = 0
    for delivery, statuses in task_status_by_delivery.items():
        if not in_active_track(delivery):
            continue
        if statuses and all(s in TERMINAL_TASK_STATUS for s in statuses):
            implemented += 1
    return {
        "deliveries_spec": count_like("sdd:slice-spec-%"),
        "deliveries_planned": (count_like("sdd:impl-plan-%")
                               or count_like("sdd:plan-%")),
        "deliveries_implemented": implemented,
    }


def _active_track_sdd_span(text, track_type, branch_slug):
    """(start, end) offsets do bloco `sdd_progress:` da track ativa em
    metadata.yaml#tracks, ou None. Localiza o header da track (trunk: ou o
    {slug}: sob branches:) e, dentro do seu bloco (por indentacao), o
    `sdd_progress:` e seu corpo. Puro-stdlib, sem PyYAML (v1.58.0+).

    Fallback legado: quando track_type=trunk e nao ha bloco `trunk:` (metadata
    antigo com sdd_progress em nivel unico), usa o primeiro `sdd_progress:` do
    arquivo — seguro porque so ha um bloco (sem clobber possivel)."""
    lines = text.splitlines(keepends=True)
    offs, o = [], 0
    for ln in lines:
        offs.append(o); o += len(ln)
    n = len(lines)

    def indent_of(s):
        return len(s) - len(s.lstrip(" "))

    def body_span(sp_idx):
        sp_indent = indent_of(lines[sp_idx])
        end_idx = n
        for j in range(sp_idx + 1, n):
            l2 = lines[j]
            if not l2.strip():
                continue
            if indent_of(l2) <= sp_indent:
                end_idx = j; break
        return (offs[sp_idx], offs[end_idx] if end_idx < n else len(text))

    if track_type == "branch" and branch_slug:
        hdr_re = re.compile(rf"^(\s*){re.escape(branch_slug)}\s*:\s*$")
    else:
        hdr_re = re.compile(r"^\s*trunk\s*:\s*$")

    hdr_idx = hdr_indent = None
    for i, ln in enumerate(lines):
        if hdr_re.match(ln.rstrip("\n")):
            hdr_idx, hdr_indent = i, indent_of(ln); break

    if hdr_idx is None:
        if track_type == "branch" and branch_slug:
            return None  # branch sem bloco proprio — nao inventa
        for i, ln in enumerate(lines):   # fallback legado (trunk unico)
            if re.match(r"^\s*sdd_progress\s*:\s*$", ln):
                return body_span(i)
        return None

    for i in range(hdr_idx + 1, n):      # sdd_progress: dentro do bloco da track
        ln = lines[i]
        if not ln.strip():
            continue
        if indent_of(ln) <= hdr_indent:
            break  # saiu do bloco da track sem achar sdd_progress
        if re.match(r"^\s*sdd_progress\s*:\s*$", ln):
            return body_span(i)
    return None


def write_sdd_progress(metadata_path, counters,
                       track_type="trunk", branch_slug=None):
    """Edit cirurgico do bloco sdd_progress DA TRACK ATIVA (v1.58.0+).

    Ate v1.57.0 fazia `re.subn` file-wide e escrevia o valor derivado (global) em
    TODOS os blocos sdd_progress (trunk + branches) — clobber dos contadores de
    branch num metadata multi-track. Agora localiza o bloco da track ativa (via
    `_active_track_sdd_span`) e substitui so ali (P11). No-op se a chave/bloco nao
    existe (projeto pre-sdd ou metadata legado sem tracks)."""
    try:
        with open(metadata_path, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return False
    span = _active_track_sdd_span(text, track_type, branch_slug)
    if span is None:
        return False
    start, end = span
    block, changed = text[start:end], False
    for key, val in counters.items():
        new_block, k = re.subn(
            rf"({re.escape(key)}\s*:\s*)\d+", rf"\g<1>{val}", block)
        if k:
            block, changed = new_block, True
    if changed:
        text = text[:start] + block + text[end:]
        with open(metadata_path, "w", encoding="utf-8") as f:
            f.write(text)
    return changed


def build_backfill_worklist(edges_by_id, fm_by_path):
    """Passo 14 — o QUE back-fillar em consumers[] (o agente aplica). §13.4."""
    work = []
    for e in edges_by_id.values():
        rev = NATURAL_REVERSE.get(e["type"])
        if rev != "consumer":
            continue
        target = e["to"]
        target_fm = fm_by_path.get(target)
        if target_fm is None:      # destino externo/ausente — nao back-fillar
            continue
        already = any((c.get("path") == e["from"])
                      for c in (target_fm.get("consumers") or []))
        if not already:
            work.append({"target": target, "from": e["from"],
                         "type": "consumer",
                         "target_section": e.get("target_section")})
    return work


def _commit(artifacts, report):
    """Promove .db temp -> brain.db (os.replace atomico) + escreve YAMLs +
    AGENTS.md + symlink. §13/§15."""
    os.replace(artifacts["tmp_db"], artifacts["db_path"])
    _write_file(os.path.join(artifacts["graph_dir"], "edges.yaml"),
                artifacts["edges_yaml"])
    _write_file(os.path.join(artifacts["graph_dir"], "index.yaml"),
                artifacts["index_yaml"])
    _write_file(os.path.join(artifacts["brain_root"], "AGENTS.md"),
                artifacts["agents_md"])
    report["symlink"] = ensure_symlink(artifacts["brain_root"])
    # contadores derivados -> metadata.yaml#sdd_progress (Edit cirurgico)
    report["sdd_progress_written"] = write_sdd_progress(
        artifacts["metadata_path"], artifacts["sdd_progress"],
        artifacts["active_track_type"], artifacts["active_track_branch_slug"])
    report["applied"] = True


def three_way(new, on_disk):
    """Como derive_dag.three_way: quais artefatos mudariam (ignorando linhas de
    timestamp/run_id/last_verified_at — o no-op idempotente NAO conta)."""
    changed = []
    for key in ("edges", "index", "agents"):
        if _norm(new[key]) != _norm(on_disk.get(key, "")):
            changed.append(key)
    return {"changed": changed}


_VOLATILE_RE = re.compile(
    r"^\s*(generated_at|generator_run_id|run_id|last_verified_at)\s*:.*$"
    r"|^\s*- Run:.*$|^\s*renamed_at.*:.*$",
    re.MULTILINE)


def _norm(text):
    """Normaliza texto ignorando campos volateis (timestamps/run_id) e blanks."""
    text = _VOLATILE_RE.sub("", text or "")
    # tambem zera run-ids embutidos em valores (edge ids sao estaveis; run-* nao)
    text = re.sub(r"run-[0-9a-f]{16}", "run-X", text)
    return "\n".join(l.rstrip() for l in text.splitlines() if l.strip())


def _read_file(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return ""


def _write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def _run_self_check(con, edges_yaml):
    """Rele os ids do edges.yaml emitido e afirma == ids no .db."""
    yaml_ids = set(re.findall(r"^\s*- id:\s*(\S+)", edges_yaml, re.MULTILINE))
    db_ids = {r[0] for r in con.execute("SELECT id FROM edges")}
    return yaml_ids == db_ids


# Contrato de chaves top-level do index.yaml (projecao .db->YAML).
# NAO carimbar versao nesta linha: ela dizia `schema 1.3` com SCHEMA_VERSION
# em 1.6 — um numero que so envelhece. A versao canonica e SCHEMA_VERSION.
# ATENCAO: `hooks/render_init.py` parseia esta tupla POR REGEX para semear o
# index.yaml do /init — mudar a FORMA (nao o conteudo) quebra o seed.
INDEX_CONTRACT_KEYS = (
    "node_index", "forward_index", "reverse_index", "brokenness_index",
    "edges_by_type", "orphan_artifacts", "cohesive_sets",
    "canonical_divergences_index",
    "stale_transitions", "broken_transitions", "resolved_transitions",
    "core_drift_index", "core_index", "lens_portal_consultation_index",
    "dependency_cycles",
    # v1.154.0 — os quatro blocos mais novos do emissor estavam FORA do
    # contrato que o schema publica ("o index.yaml emitido contem TODAS essas
    # chaves"): a tupla dizia 15 enquanto o emissor produzia 19. Cada um tinha
    # self-test proprio ((at)/(bk)/(bn)/(bq)), mas o contrato que o consumidor
    # le divergia do produto — a classe da v1.140.0 (28 no motor, 25 na
    # tabela), no proprio arquivo que existe para impedi-la. O quinto e o
    # segundo numero do portal, nascido nesta release.
    "core_drift_summary", "transversal_decision_index",
    "surface_coverage_index", "lens_coverage_index",
    "lens_portal_consultation_universe",
)


def _run_index_self_check(con, index_yaml):
    """A2 — guard que fecha a lacuna que deixou A1/A2 passar: afirma que o
    index.yaml emitido contem TODAS as chaves top-level do contrato. Falha
    (False) se faltar alguma. As chaves do body ficam apos o 2o `---` (o header
    do frontmatter e ignorado para a checagem — so importa que as do contrato
    estejam presentes)."""
    body = index_yaml.split("\n---\n", 1)[-1]
    present = set(re.findall(r"(?m)^([a-z_]+)\s*:", body))
    return all(k in present for k in INDEX_CONTRACT_KEYS)


# ===========================================================================
# Fast-path --status-only (task pending -> done)
# ===========================================================================
def status_only_rebuild(brain_root, task_rel, apply):
    """Fast-path para done-flip. Guard: se QUALQUER outro arquivo mudou (SHA
    divergente alem do alvo), recusa e instrui rebuild completo.

    Estrategia: reusa o rebuild completo mas VALIDA primeiro que so o task_rel
    mudou. O ganho real (vs o rebuild antigo do LLM) ja vem de ser 1 invocacao
    deterministica; o guard garante que o modo nunca mascara drift.
    Devolve (report, gate_needed, exit_code)."""
    graph_dir = os.path.join(brain_root, "_graph")
    db_path = os.path.join(graph_dir, "brain.db")
    prev_files = load_prev_files_from_prev({}, db_path)

    # normaliza o alvo (aceita path absoluto, brain-relativo, ou com {slug}-brain/)
    meta = parse_metadata(brain_root)
    target, _sec = normalize_path_anchor(task_rel, meta.get("project_slug"))

    # varre e compara: quais paths mudaram de sha?
    changed = []
    scanned = set()
    for rel in glob_brain_artifacts(brain_root):
        scanned.add(rel)
        abspath = os.path.join(brain_root, rel)
        try:
            _mtime, sha = stat_and_hash(abspath)
        except OSError:
            continue
        prev = prev_files.get(rel)
        if prev is None or prev[0] != sha:
            changed.append(rel)
    for rel in prev_files:
        if rel not in scanned:
            changed.append(rel)

    off_target = [c for c in changed if c != target]
    if off_target:
        report = {
            "mode": "rebuild --status-only", "refused": True,
            "reason": "off_target_changes_detected",
            "target": target, "off_target_changed": sorted(off_target),
            "instruction": "rode `brain_rebuild.py rebuild` (completo) — "
                           "outros arquivos mudaram alem do alvo.",
        }
        return report, True, 2

    # so o alvo mudou (ou nada): um rebuild completo e barato e correto aqui —
    # a incrementalidade SHA ja garante que so o alvo re-parseia frontmatter.
    report, gate_needed, _artifacts = rebuild(
        brain_root, apply=apply, self_check=False)
    if report.get("error") == "schema_version_downgrade":
        return report, False, 1
    report["mode"] = "rebuild --status-only"
    report["status_only_target"] = target
    # done-flip e provadamente benigno: nao dispara gate por si so.
    code = 0 if apply else (2 if gate_needed else 0)
    return report, gate_needed, code


# ===========================================================================
# main — dispatch + exit codes (espelho de derive_dag.py)
# ===========================================================================
USAGE = (
    "usage: brain_rebuild.py [rebuild|check] [--apply] [--self-check] "
    "[--allow-schema-downgrade] [--status-only <task_path>] [--root <dir>] "
    "| [--self-test]\n"
    "  rebuild               dry-report + human-gate (exit 2 se drift)\n"
    "  rebuild --apply       comita .db + edges.yaml + index.yaml + AGENTS.md\n"
    "  check                 dry-run read-only (exit 2 se drift; modo do Stop hook)\n"
    "  --allow-schema-downgrade   prossegue com a ESCRITA quando o snapshot em\n"
    "                        disco foi gerado por um plugin mais NOVO (v1.85.0+;\n"
    "                        sem a flag o `--apply` aborta com exit 1, porque a\n"
    "                        reescrita perderia os campos da versao posterior)\n"
    "  rebuild --status-only <task_path>   fast-path done-flip\n"
    "  --self-test           roda o rebuild contra hooks/fixtures/ e assere "
    "(core_drift_index/medium + .db meta + dependency_cycles + core_index "
    "canonized/pre_canonical + idempotencia + track path-derivada + node_id "
    "de branch sufixado + canonical_divergences_index + extras de core:)\n"
)


def main(argv):
    if not argv:
        argv = ["rebuild"]
    if "--self-test" in argv:
        return _self_test()
    mode = argv[0]
    apply = "--apply" in argv
    allow_downgrade = "--allow-schema-downgrade" in argv
    self_check = "--self-check" in argv
    status_only = None
    if "--status-only" in argv:
        i = argv.index("--status-only")
        if i + 1 < len(argv):
            status_only = argv[i + 1]
    root = os.getcwd()
    if "--root" in argv:
        i = argv.index("--root")
        if i + 1 < len(argv):
            root = argv[i + 1]

    if mode not in ("rebuild", "check"):
        sys.stderr.write(USAGE)
        return 1

    brain_root = resolve_brain_root(root)
    if not brain_root:
        sys.stderr.write("[brain_rebuild] Brain root nao encontrado "
                         "(nenhum {slug}-brain/ com metadata.yaml).\n")
        return 1

    if mode == "check":
        apply = False

    if status_only and mode == "rebuild":
        report, gate_needed, code = status_only_rebuild(
            brain_root, status_only, apply)
        sys.stdout.write(json.dumps(report, indent=2, sort_keys=True) + "\n")
        return code

    report, gate_needed, _artifacts = rebuild(
        brain_root, apply=apply, self_check=self_check,
        allow_schema_downgrade=allow_downgrade)
    report["mode"] = mode
    sys.stdout.write(json.dumps(report, indent=2, sort_keys=True) + "\n")

    # v1.85.0 — downgrade de schema bloqueado no caminho de escrita: erro, nao
    # drift. Exit 1 (a convencao do script: 0 limpo/aplicado, 1 erro, 2 gate).
    if report.get("error") == "schema_version_downgrade":
        return 1
    if not report.get("self_check", True):
        sys.stderr.write("[brain_rebuild] SELF-CHECK FALHOU — "
                         "projecao YAML diverge do .db.\n")
        return 1
    if not report.get("index_self_check", True):
        sys.stderr.write("[brain_rebuild] INDEX SELF-CHECK FALHOU — index.yaml "
                         "nao contem todas as chaves top-level do contrato.\n")
        return 1
    if apply:
        return 0
    # dry-run (rebuild sem --apply, ou check): exit 2 se ha drift para o gate
    return 2 if gate_needed else 0


# ===========================================================================
# --self-test — harness stdlib contra hooks/fixtures/ (A1/A2/A8 + idempotencia)
# ===========================================================================
def _extract_block(text, key):
    """Extrai o bloco top-level `key:` ate a proxima chave top-level (coluna 0).
    Usado para isolar core_drift_index / dependency_cycles no assert."""
    out, capturing = [], False
    key_re = re.compile(rf"^{re.escape(key)}\s*:")
    for ln in text.splitlines():
        if not capturing:
            if key_re.match(ln):
                capturing, out = True, [ln]
            continue
        if re.match(r"^\S", ln) and not key_re.match(ln):
            break
        out.append(ln)
    return "\n".join(out)


def _norm_selftest(text):
    """Normaliza campos volateis de header para o assert de idempotencia."""
    text = re.sub(
        r"(?m)^\s*(generated_at|generator_run_id|last_verified_at|"
        r"last_seen_run_id|detected_at)\s*:.*$", "", text or "")
    text = re.sub(r"run-[0-9a-f]{16}", "run-X", text)
    return "\n".join(l.rstrip() for l in text.splitlines() if l.strip())


def _extract_node_entry(index_yaml, node_id):
    """Bloco de UMA entrada de `node_index` (a chave + suas linhas indentadas).
    Usado pelas asserções de track/sufixo/extras de `core:` (v1.71.0)."""
    block = _extract_block(index_yaml, "node_index")
    out, capturing = [], False
    key = "  " + node_id + ":"
    for ln in block.splitlines():
        if not capturing:
            if ln == key:
                capturing, out = True, [ln]
            continue
        if ln.startswith("    ") or not ln.strip():
            out.append(ln)
            continue
        break
    return "\n".join(out)


def _edge_entries(edges_yaml):
    """Blocos de texto de cada edge do edges.yaml (um por `- id:`), para as
    asserções de `metadata.track` por artefato de ORIGEM (v1.71.0)."""
    out, cur = [], []
    for ln in edges_yaml.splitlines():
        if ln.startswith("  - id: "):
            if cur:
                out.append("\n".join(cur))
            cur = [ln]
        elif cur:
            cur.append(ln)
    if cur:
        out.append("\n".join(cur))
    return out


def _assert_edge_tracks_derived(edges_yaml):
    """Assere que TODO edge carrega a track DERIVADA do path do seu artefato de
    origem — independentemente da track ativa da sessao (B-1). Pula os que saem
    de `core/`: esses derivam POR-ANCHOR (v1.69.0), nao pelo path da origem.
    Devolve (ok, mensagem)."""
    for block in _edge_entries(edges_yaml):
        m = re.search(r"(?m)^    from: (\S+)$", block)
        if not m or m.group(1).startswith("core/"):
            continue
        frm = m.group(1)
        want_track, want_slug, _legacy = track_of_path(frm)
        tm = re.search(r"(?m)^      track: (\S+)$", block)
        sm = re.search(r"(?m)^      branch_slug: (\S+)$", block)
        got_track = tm.group(1) if tm else None
        got_slug = (None if not sm or sm.group(1) == "null" else sm.group(1))
        if (got_track, got_slug) != (want_track, want_slug):
            return False, (f"edge de {frm}: ({got_track}, {got_slug}) != "
                           f"derivada do path ({want_track}, {want_slug})")
    return True, ""


def _set_active_track(brain_root, track_type, branch_slug=None):
    """Reescreve o bloco `active_track:` do metadata.yaml da COPIA temporaria —
    e assim que a fixture branch-track/ roda nas DUAS variantes (trunk-active e
    branch-active) a partir de um unico cenario commitado. Nunca toca a fixture.

    Flag (?m) e NAO (?s): com DOTALL o `.*` guloso engoliria o resto do arquivo
    (o bloco `tracks:` inclusive)."""
    path = os.path.join(brain_root, "metadata.yaml")
    text = _read_file(path)
    block = ("active_track:\n  type: " + track_type
             + "\n  branch_slug: " + (branch_slug or "null") + "\n")
    _write_file(path, re.sub(r"(?m)^active_track:\n(?:[ \t]+.*\n)*", block,
                             text, count=1))


def _self_test_fixture_ids_clean(fixtures):
    """Pre-flight (B-2, v1.71.0) — nenhum `frontmatter.id` (nem
    `core_artifact_id`) das fixtures contem '@'. O sufixo `@{branch_slug}` do
    node_id de branch so e uma chave inequivoca enquanto o '@' nao aparece no id
    declarado; se um dia aparecer, esta asserção quebra ANTES das outras e o
    esquema e reavaliado em vez de corromper node ids em silencio.
    Devolve (ok, mensagem)."""
    offenders = []
    for root, _dirs, files in os.walk(fixtures):
        for name in sorted(files):
            if not name.endswith(".md"):
                continue
            path = os.path.join(root, name)
            fm_text, _body = split_frontmatter(_read_file(path))
            if not fm_text:
                continue
            for key in ("id", "core_artifact_id"):
                val = _top_scalar(fm_text, key)
                if val and "@" in str(val):
                    offenders.append(f"{path} ({key}: {val})")
    return (not offenders), "; ".join(offenders)


def _self_test_branch_track(scenario):
    """Sub-cenario v1.71.0 (Graph Integrity 360) — roda a fixture branch-track/
    nas DUAS variantes de track ativa (trunk-active como commitada, depois
    branch-active) e assere o pacote de comportamentos de branch que a fixture
    trunk-only drift-and-cycle/ nao consegue exercer:

      (1) node de branch com `track: branch` + o branch_slug CANONICO (sem o
          prefixo `NNN-` da pasta), num rebuild com a track ativa em TRUNK — a
          pista sai do path, nao do metadata;
      (2) `{ns}:{id}@checkout` coexiste com o `{ns}:{id}` de trunk (mesmo
          `frontmatter.id`) e os edges dos DOIS lados resolvem node id;
      (3) entrada de `core_index` com track/branch_slug derivados dos anchors;
      (4) drift de artefato ancorado em branch contra a versao do
          branch-briefing, com fallback para a do trunk quando ele some;
      (5) anchors MISTOS (trunk + branch) fazem rollup trunk-dominante;
      (6) contadores por track batem com derive_counters nas duas variantes;
      (7) canonical_divergences_index.shadowed_in_branch nao-vazio com contagem
          e diff corretos (e vazio na variante trunk-active);
      (9) node_index["core:*"] carrega os extras prometidos pelo schema.

    Idempotencia inclusa: o index.yaml da variante trunk-active e byte-identico
    entre dois rebuilds (modulo campos volateis). Devolve (ok, mensagem)."""
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-bt-")
    try:
        # --- variante A: track ativa = TRUNK (como a fixture e commitada) ---
        dst_a = os.path.join(tmp, "trunk")
        shutil.copytree(scenario, dst_a)
        brain_a = resolve_brain_root(dst_a)
        if not brain_a:
            return False, "brain root nao encontrado na fixture branch-track"
        rep_a, _g, _a = rebuild(brain_a, apply=True, self_check=True)
        if not rep_a.get("index_self_check", True):
            return False, "index_self_check falhou na variante trunk-active"
        idx_a = _read_file(os.path.join(brain_a, "_graph", "index.yaml"))

        # (1) node de branch: track derivada do PATH mesmo com trunk ativo
        branch_lens = _extract_node_entry(
            idx_a, "modeling:lens-01-domain@checkout")
        if "track: branch" not in branch_lens \
                or "branch_slug: checkout" not in branch_lens:
            return False, ("(1) node de branch sem track/branch_slug derivados "
                           "do path:\n" + branch_lens)
        if "branch_slug: 001-checkout" in idx_a:
            return False, ("(1) branch_slug carimbado com o prefixo numerico da "
                           "pasta — o slug canonico e sem prefixo")
        trunk_lens = _extract_node_entry(idx_a, "modeling:lens-01-domain")
        if "track: trunk" not in trunk_lens:
            return False, ("(1) gemeo de trunk nao ficou `track: trunk` numa "
                           "sessao de trunk:\n" + trunk_lens)

        # (2) coexistencia + node ids resolvidos nos dois lados
        if "modeling/branches/001-checkout/wave-2/lens-01-domain.md" \
                not in branch_lens:
            return False, ("(2) o node sufixado nao aponta o arquivo da branch "
                           "(colisao de chave com o trunk?):\n" + branch_lens)
        if "modeling/wave-2/lens-01-domain.md" not in trunk_lens:
            return False, ("(2) o node de trunk nao aponta o arquivo de trunk:\n"
                           + trunk_lens)
        edges_a = _read_file(os.path.join(brain_a, "_graph", "edges.yaml"))
        null_from = re.findall(
            r"(?m)^  - id: (\S+)\n    from: (\S*branches/001-checkout\S*)\n"
            r".*\n    from_node_id: null$", edges_a)
        if null_from:
            return False, ("(2) edge de artefato de branch com from_node_id "
                           "null: " + str(null_from))
        # (1-edges) a track do EDGE tambem sai do path da origem, com a sessao
        # em TRUNK: ate v1.70.0 todo edge herdava a track ativa.
        ok_et, msg_et = _assert_edge_tracks_derived(edges_a)
        if not ok_et:
            return False, ("(1) track de edge nao derivada (sessao trunk): "
                           + msg_et)

        # (7) trunk-active: chave EMITIDA e vazia (chave de contrato e total)
        cdi_a = _extract_block(idx_a, "canonical_divergences_index")
        if "shadowed_in_branch: []" not in cdi_a:
            return False, ("(7) shadowed_in_branch deveria ser vazio numa sessao "
                           "de trunk:\n" + cdi_a)

        # (3) + (5) core_index: derivacao por anchor / rollup trunk-dominante
        ci_a = _extract_block(idx_a, "core_index")
        if not re.search(r"(?m)^\s*core_artifact_id: cd-checkout-experiments-"
                         r"decisions\n(?:.*\n)*?\s*track: branch\n"
                         r"\s*branch_slug: checkout$", ci_a):
            return False, ("(3) core_index sem track/branch_slug do artefato "
                           "ancorado SO na branch:\n" + ci_a)
        if not re.search(r"(?m)^\s*core_artifact_id: cd-partner-payments-log\n"
                         r"(?:.*\n)*?\s*track: trunk\n\s*branch_slug: null$",
                         ci_a):
            return False, ("(5) core_index sem rollup trunk-dominante do "
                           "artefato de anchors MISTOS:\n" + ci_a)
        mixed_node = _extract_node_entry(idx_a, "core:cd-partner-payments-log")
        if ("track: trunk" not in mixed_node
                or "branch_slug: null" not in mixed_node):
            return False, ("(5) node de anchors mistos nao e trunk-dominante:\n"
                           + mixed_node)

        # (9) extras prometidos do namespace core: no node_index
        branch_core = _extract_node_entry(
            idx_a, "core:cd-checkout-experiments-decisions")
        for field in ("core_artifact_id:", "core_kind:", "canonical_topic:",
                      "created_at:", "last_updated_at:",
                      "briefing_version_at_creation:",
                      "briefing_version_at_last_update:",
                      "pointed_from_briefing: true", "pointed_from_anchors:",
                      "incoming_anchors_count:", "outgoing_anchors_count:",
                      "validation_errors: []", "validation_warnings: []"):
            if field not in branch_core:
                return False, (f"(9) node_index[core:*] sem o campo `{field}`:\n"
                               + branch_core)
        if "briefing/branches/001-checkout/branch-briefing.md" not in branch_core:
            return False, ("(9) pointed_from_anchors[] nao chegou ao node_index "
                           "(o guard branch_canonization_desync depende dele):\n"
                           + branch_core)
        # incoming_anchors_count POS-dedup: 3 anchors declarados, 2 edges
        if "incoming_anchors_count: 2" not in mixed_node:
            return False, ("(9) incoming_anchors_count nao e pos-dedup (3 "
                           "anchors declarados colapsam em 2 edges):\n"
                           + mixed_node)

        # (4) drift do anchor de branch: compara com o BRANCH-briefing (0.5.0).
        #     v1.89.0 — a severidade e pisada por conteudo (a secao ancorada do
        #     branch-briefing nao mudou depois do artefato); o que este assert
        #     prova e a FONTE da comparacao, e ela continua sendo o
        #     branch-briefing e nao o trunk.
        cd_a = _extract_block(idx_a, "core_drift_index")
        if not re.search(r"(?m)^\s*to: core/checkout-experiments/_branch-only-"
                         r"decisions\.md\n(?:.*\n)*?\s*briefing_version_current: "
                         r"0\.5\.0\n(?:.*\n)*?\s*drift_severity: info$", cd_a):
            return False, ("(4) drift do anchor de branch nao comparou com a "
                           "versao do branch-briefing (0.5.0 -> medium):\n" + cd_a)

        # (6) contadores da track TRUNK
        want_a = {"deliveries_spec": 1, "deliveries_planned": 0,
                  "deliveries_implemented": 1}
        if rep_a["sdd_progress_derived"] != want_a:
            return False, ("(6) contadores da track trunk: esperado "
                           f"{want_a}, obtido {rep_a['sdd_progress_derived']}")

        # idempotencia da variante trunk-active
        rebuild(brain_a, apply=True, self_check=True)
        idx_a2 = _read_file(os.path.join(brain_a, "_graph", "index.yaml"))
        if _norm_selftest(idx_a) != _norm_selftest(idx_a2):
            return False, "index.yaml nao idempotente entre dois rebuilds"

        # --- variante B: track ativa = BRANCH checkout ---
        dst_b = os.path.join(tmp, "branch")
        shutil.copytree(scenario, dst_b)
        brain_b = resolve_brain_root(dst_b)
        _set_active_track(brain_b, "branch", "checkout")
        rep_b, _g, _a = rebuild(brain_b, apply=True, self_check=True)
        idx_b = _read_file(os.path.join(brain_b, "_graph", "index.yaml"))
        edges_b = _read_file(os.path.join(brain_b, "_graph", "edges.yaml"))

        # (1-edges) e o simetrico: com a BRANCH ativa, os edges de artefato de
        # TRUNK continuam `track: trunk`.
        ok_et, msg_et = _assert_edge_tracks_derived(edges_b)
        if not ok_et:
            return False, ("(1) track de edge nao derivada (sessao branch): "
                           + msg_et)
        trunk_lens_b = _extract_node_entry(idx_b, "modeling:lens-01-domain")
        if "track: trunk" not in trunk_lens_b:
            return False, ("(1) node de trunk carimbado com a track ativa numa "
                           "sessao de branch:\n" + trunk_lens_b)

        # (6) contadores da track BRANCH — o sufixo `@checkout` continua casando
        #     o prefixo LIKE 'sdd:slice-spec-%' (e por isso e sufixo)
        want_b = {"deliveries_spec": 2, "deliveries_planned": 0,
                  "deliveries_implemented": 1}
        if rep_b["sdd_progress_derived"] != want_b:
            return False, ("(6) contadores da track branch: esperado "
                           f"{want_b}, obtido {rep_b['sdd_progress_derived']}")

        # (7) sombreamento branch x trunk com contagem + diff
        cdi_b = _extract_block(idx_b, "canonical_divergences_index")
        if "shadowed_in_branch: []" in cdi_b:
            return False, "(7) shadowed_in_branch vazio com a branch ativa"
        if not re.search(r"(?m)^\s*- artifact: modeling/wave-2/"
                         r"lens-01-domain\.md\n"
                         r"(?:.*\n)*?\s*trunk_edge_count: 2\n"
                         r"\s*branch_edge_count: 2$", cdi_b):
            return False, ("(7) contagem errada no sombreamento da lente:\n"
                           + cdi_b)
        if not re.search(r"(?m)^\s*- artifact: sdd/deliveries/delivery-001/"
                         r"slice-spec\.md\n(?:.*\n)*?\s*trunk_edge_count: 1\n"
                         r"\s*branch_edge_count: 2$", cdi_b):
            return False, ("(7) contagem errada no sombreamento da slice-spec:\n"
                           + cdi_b)
        # o diff e simetrico: 1 added + 1 removed na lente (um edge e comum)
        lens_entry = cdi_b.split("- artifact: sdd/")[0]
        added = re.search(r"added:\n((?:\s+- \S+\n)+)", lens_entry)
        removed = re.search(r"removed:\n((?:\s+- \S+\n)+)", lens_entry)
        if not added or not removed:
            return False, "(7) diff sem added/removed na lente:\n" + lens_entry
        if len(added.group(1).strip().splitlines()) != 1 \
                or len(removed.group(1).strip().splitlines()) != 1:
            return False, ("(7) diff da lente deveria ser 1 added + 1 removed "
                           "(o edge comum nao entra):\n" + lens_entry)
        # a delivery-002 (sem gemeo de trunk) NAO e sombreamento
        if "delivery-002" in cdi_b:
            return False, ("(7) artefato de branch SEM gemeo de trunk entrou no "
                           "sombreamento:\n" + cdi_b)

        # --- variante C: branch-briefing ILEGIVEL -> fallback ao trunk ---
        dst_c = os.path.join(tmp, "fallback")
        shutil.copytree(scenario, dst_c)
        brain_c = resolve_brain_root(dst_c)
        _set_active_track(brain_c, "branch", "checkout")
        os.remove(os.path.join(brain_c, "briefing", "branches", "001-checkout",
                               "branch-briefing.md"))
        rebuild(brain_c, apply=True, self_check=False)
        idx_c = _read_file(os.path.join(brain_c, "_graph", "index.yaml"))
        cd_c = _extract_block(idx_c, "core_drift_index")
        if not re.search(r"(?m)^\s*to: core/checkout-experiments/_branch-only-"
                         r"decisions\.md\n(?:.*\n)*?\s*briefing_version_current: "
                         r"0\.20\.0\n(?:.*\n)*?\s*drift_severity: info$", cd_c):
            return False, ("(4) sem branch-briefing legivel o drift deveria cair "
                           "na versao do trunk (0.20.0 -> high):\n" + cd_c)

        # --- variante D: as degradacoes que passaram a AVISAR (B-11) ---
        # Todas sao mutacoes na COPIA temporaria: a fixture commitada permanece
        # canonica (pasta `001-checkout`, ids unicos, schema corrente).
        dst_d = os.path.join(tmp, "warnings")
        shutil.copytree(scenario, dst_d)
        brain_d = resolve_brain_root(dst_d)
        # D.1 pasta de branch em layout legado (sem o prefixo `NNN-`)
        for phase in ("briefing", "modeling", "sdd"):
            legacy_src = os.path.join(brain_d, phase, "branches", "001-checkout")
            if os.path.isdir(legacy_src):
                os.rename(legacy_src,
                          os.path.join(brain_d, phase, "branches", "checkout"))
        # D.2 dois artefatos core/ com o mesmo core_artifact_id
        repo_d = os.path.dirname(brain_d)
        clone_dir = os.path.join(repo_d, "core", "partner-payments-clone")
        os.makedirs(clone_dir, exist_ok=True)
        shutil.copyfile(
            os.path.join(repo_d, "core", "partner-payments",
                         "_mixed-anchors-log.md"),
            os.path.join(clone_dir, "_mixed-anchors-log.md"))
        rep_d, _g, _a = rebuild(brain_d, apply=True, self_check=False)
        warns_d = [w["warning"] for w in rep_d["gate"]["frontmatter_warnings"]]
        if not any(w.startswith("legacy_branch_folder_layout") for w in warns_d):
            return False, ("(B-11) pasta `branches/{slug}/` sem o prefixo "
                           "`NNN-` degradou em silencio: " + str(warns_d))
        idx_d = _read_file(os.path.join(brain_d, "_graph", "index.yaml"))
        if "@checkout" in idx_d:
            return False, ("(B-11) layout legado deveria resolver como TRUNK "
                           "(sem sufixo de branch no node_id)")
        if not any(w.startswith("duplicate_core_artifact_id") for w in warns_d):
            return False, ("(B-11) dois core/ com o mesmo core_artifact_id "
                           "colapsaram em silencio: " + str(warns_d))
        # D.3 snapshot anterior com schema_version MAIOR que o corrente
        con_d = sqlite3.connect(os.path.join(brain_d, "_graph", "brain.db"))
        try:
            con_d.execute("UPDATE meta SET v='99.0' WHERE k='schema_version'")
            con_d.commit()
        finally:
            con_d.close()
        # stderr capturado: o aviso E o contrato (o schema promete deteccao de
        # downgrade), e capturar evita poluir a saida do proprio harness.
        #
        # v1.85.0 — o contrato MUDOU: a deteccao passa a BLOQUEAR a escrita.
        # Ate a v1.84.0 este sub-teste asseria que o rebuild `--apply`
        # prosseguia (e o report carregava o aviso). Sob a semantica nova isso
        # e exatamente o que NAO pode acontecer sem a flag — o sub-teste antigo
        # passaria a certificar o defeito.
        import contextlib
        import io
        db_d = os.path.join(brain_d, "_graph", "brain.db")
        with open(db_d, "rb") as fh:
            sha_before = hashlib.sha256(fh.read()).hexdigest()
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            rep_blk, _g, art_blk = rebuild(brain_d, apply=True,
                                           self_check=False)
        if rep_blk.get("error") != "schema_version_downgrade":
            return False, ("(B-11) downgrade de schema_version (99.0 -> "
                           + SCHEMA_VERSION + ") NAO bloqueou o `--apply`; "
                           "a reescrita perderia os campos da versao posterior")
        if art_blk is not None:
            return False, "(B-11) downgrade bloqueado devolveu artifacts"
        with open(db_d, "rb") as fh:
            if hashlib.sha256(fh.read()).hexdigest() != sha_before:
                return False, ("(B-11) o `.db` foi TOCADO num rebuild que "
                               "abortou por downgrade")
        if ("99.0" not in err.getvalue()
                or SCHEMA_VERSION not in err.getvalue()):
            return False, ("(B-11) a mensagem de bloqueio nao nomeia as duas "
                           "versoes: " + err.getvalue())
        # CONTRAPROVA 1: o modo dry NAO bloqueia (bloquea-lo travaria o gate de
        # frescor de ~20 skills sem ganho — o dry nao escreve nada).
        err2 = io.StringIO()
        with contextlib.redirect_stderr(err2):
            rep_dry, _g2, _a2 = rebuild(brain_d, apply=False, self_check=False)
        if rep_dry.get("error"):
            return False, "(B-11) o modo dry foi bloqueado por downgrade"
        if not any(w["warning"].startswith("schema_version_downgrade")
                   for w in rep_dry["gate"]["frontmatter_warnings"]):
            return False, ("(B-11) downgrade de schema_version ausente do "
                           "report do dry (auditabilidade)")
        # CONTRAPROVA 2: com a flag explicita, o `--apply` prossegue.
        err3 = io.StringIO()
        with contextlib.redirect_stderr(err3):
            rep_d2, _g3, _a3 = rebuild(brain_d, apply=True, self_check=False,
                                       allow_schema_downgrade=True)
        if rep_d2.get("error"):
            return False, ("(B-11) `--allow-schema-downgrade` nao destravou a "
                           "escrita — a flag seria inerte")
        if not any(w["warning"].startswith("schema_version_downgrade")
                   for w in rep_d2["gate"]["frontmatter_warnings"]):
            return False, ("(B-11) downgrade de schema_version ausente do "
                           "report (auditabilidade)")

        # --- variante E: re-chaveamento da migracao nao e rename (B-2) ---
        dst_e = os.path.join(tmp, "rekey")
        shutil.copytree(scenario, dst_e)
        brain_e = resolve_brain_root(dst_e)
        rebuild(brain_e, apply=True, self_check=False)
        # Simula o snapshot PRE-v1.71.0: chave `{ns}:{id}` UNICA, vencida pelo
        # gemeo de BRANCH (a colisao que o sufixo desfez). No rebuild seguinte,
        # o gemeo de trunk reassume a chave — sem o guard isso vira um
        # `node_renames` fantasma (branch -> trunk) em todo projeto com branch.
        con_e = sqlite3.connect(os.path.join(brain_e, "_graph", "brain.db"))
        try:
            con_e.execute(
                "DELETE FROM nodes WHERE node_id='modeling:lens-01-domain'")
            con_e.execute(
                "UPDATE nodes SET node_id='modeling:lens-01-domain' "
                "WHERE node_id='modeling:lens-01-domain@checkout'")
            # historico REAL acumulado sob a chave antiga: tem de sobreviver ao
            # re-chaveamento (o node sufixado o herda).
            con_e.execute(
                "INSERT INTO node_previous_paths(node_id,path,ord,"
                "renamed_at_run_id,renamed_at) VALUES(?,?,?,?,?)",
                ("modeling:lens-01-domain",
                 "modeling/branches/001-checkout/wave-2/lens-01-dominio.md",
                 0, None, None))
            con_e.commit()
        finally:
            con_e.close()
        rep_e, _g, _a = rebuild(brain_e, apply=True, self_check=False)
        if rep_e["gate"]["node_renames"]:
            return False, ("(B-2) re-chaveamento da migracao reportado como "
                           "rename: " + str(rep_e["gate"]["node_renames"]))
        idx_e = _read_file(os.path.join(brain_e, "_graph", "index.yaml"))
        branch_e = _extract_node_entry(
            idx_e, "modeling:lens-01-domain@checkout")
        if "lens-01-dominio.md" not in branch_e:
            return False, ("(B-2) o node sufixado nao herdou o previous_paths[] "
                           "da chave antiga:\n" + branch_e)
        trunk_e = _extract_node_entry(idx_e, "modeling:lens-01-domain")
        if "previous_paths: []" not in trunk_e:
            return False, ("(B-2) o gemeo de trunk herdou o historico da branch "
                           "no re-chaveamento:\n" + trunk_e)

        return True, ("trunk-active + branch-active + fallback de "
                      "branch-briefing + degradacoes avisadas + re-chaveamento "
                      "de migracao")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_transitions(scenario):
    """Sub-cenario A2 — prova uma transição de status NAO-VAZIA entre dois
    rebuilds: ancora task-a/task-b num mtime antigo (depends_on task-a->task-b
    VALID), depois MUDA O CONTEUDO do alvo (task-b) e o torna mais novo
    (valid -> stale), e assere que stale_transitions[] é EMITIDO não-vazio
    (projetado da tabela transitions) COM a causa `content_changed`.

    v1.84.0 — ate a 1.7 este grupo mutava APENAS o mtime, e isso bastava para
    produzir stale. Sob a semantica nova, mtime sozinho e `touch` e o edge
    permanece VALID: o cenario antigo passaria a nao provar nada. A correcao e
    o proprio teste da mudanca de semantica — e o assert de `cause` garante que
    a transicao carrega a causa, o que ate a 1.7 so acontecia em broken.
    Determinismo: a transição em si é volátil (per-run) — só a EMISSAO é
    asserida. Devolve (ok, mensagem)."""
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-tr-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            return False, "brain root nao encontrado no sub-cenario de transicao"
        task_a = os.path.join(brain_root, "sdd", "tasks", "task-a.md")
        task_b = os.path.join(brain_root, "sdd", "tasks", "task-b.md")
        # ancora ambos num mtime antigo igual -> task-a->task-b VALID no run 1
        os.utime(task_a, (1_000_000_000, 1_000_000_000))
        os.utime(task_b, (1_000_000_000, 1_000_000_000))
        rebuild(brain_root, apply=True, self_check=False)
        # alvo (task-b) MUDA DE CONTEUDO e fica mais novo -> STALE no run 2
        with open(task_b, "a", encoding="utf-8") as f:
            f.write("\n\nParagrafo acrescentado pelo self-test (f).\n")
        os.utime(task_b, (2_000_000_000, 2_000_000_000))
        rebuild(brain_root, apply=True, self_check=False)
        idx = _read_file(os.path.join(brain_root, "_graph", "index.yaml"))
        st = _extract_block(idx, "stale_transitions")
        if st.strip() == "stale_transitions: []" or "valid -> stale" not in st:
            return False, "stale_transitions vazio apos mudanca de status:\n" + st
        if "sdd/tasks/task-b.md" not in st:
            return False, "stale_transitions sem o edge task-a->task-b:\n" + st
        # v1.84.0 — a transicao carrega a CAUSA (ate a 1.7, `cause` so vinha em
        # broken; todo `valid -> stale` chegava aos 6 consumidores sem causa).
        if "content_changed" not in st:
            return False, ("stale_transitions sem cause: content_changed "
                           "(a causa nao chegou a transicao):\n" + st)
        return True, st
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _edge_block(edges_yaml, frm, to, section=None):
    """Bloco de um edge no edges.yaml projetado, como dict de campos simples.

    Helper dos grupos (u)-(z): evita depender de PyYAML no self-test."""
    blocks = re.split(r"(?m)^  - id:", edges_yaml)
    for b in blocks[1:]:
        fields = dict(re.findall(r"(?m)^\s{4}(\w+):\s*(.*?)\s*$", b))
        f = (fields.get("from") or "").strip('"')
        tt = (fields.get("to") or "").strip('"')
        sec = (fields.get("target_section") or "").strip('"')
        if f == frm and tt == to:
            if section is None or sec == section:
                return {k: v.strip('"') for k, v in fields.items()}
    return None


def _write(path, text):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


_OLD_T = (1_000_000_000, 1_000_000_000)


def _touch_all(brain_root, when=_OLD_T):
    """Ancora TODO .md do Brain no mesmo mtime — mtime de checkout nao e
    deterministico, e um edge so envelhece quando `to` e mais novo que `from`."""
    for root, _dirs, files in os.walk(brain_root):
        for fn in files:
            if fn.endswith(".md") or fn.endswith(".yaml"):
                try:
                    os.utime(os.path.join(root, fn), when)
                except OSError:
                    pass


def _self_test_target_class_and_waves(scenario):
    """Grupos (y)(z) — colisao de slug, target_class e wave_counter_drift.

    (y) dois headings com o MESMO texto: a fatia e a CONCATENACAO das
        ocorrencias em ordem de documento, entao editar a SEGUNDA tambem
        produz `semantic_drift` (se a fatia pegasse so a primeira, a segunda
        seria um ponto cego).
    (z) alvo fora do indice mas EXISTENTE (`metadata.yaml`) -> valid com
        `target_class: exists_unindexed`. Contraprova: alvo inexistente
        continua BROKEN — sem ela, o teste passaria com um motor que devolvesse
        valid para tudo. Mais o `wave_counter_drift` trunk-only.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-tc-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            return False, "brain root nao encontrado no sub-cenario (y)(z)"
        gdir = os.path.join(brain_root, "_graph")
        tasks = os.path.join(brain_root, "sdd", "tasks")

        # --- (y) colisao de slug ---
        dup_tgt = os.path.join(tasks, "09-dup-target.md")
        dup_src = os.path.join(tasks, "10-dup-source.md")
        dup_body = ("---\nid: task-dup-target\nstatus: pending\n---\n\n"
                    "# Dup Target (fixture)\n\n"
                    "## Regra\n\nPrimeira ocorrencia: limite de 10.\n\n"
                    "## Meio\n\nTexto entre as duas.\n\n"
                    "## Regra\n\nSegunda ocorrencia: limite de 20.\n")
        _write(dup_tgt, dup_body)
        _write(dup_src, "---\nid: task-dup-source\nstatus: pending\n"
                        "manual_edges:\n"
                        "  - to: sdd/tasks/09-dup-target.md#regra\n"
                        "    type: depends_on\n"
                        "    rationale: \"fixture (y) — ancora ambigua\"\n"
                        "---\n\n# Dup Source (fixture)\n\nAncora ambigua.\n")

        # --- (z) alvo existente-mas-nao-indexado + alvo inexistente ---
        cls_src = os.path.join(tasks, "11-class-source.md")
        _write(cls_src, "---\nid: task-class-source\nstatus: pending\n"
                        "manual_edges:\n"
                        "  - to: metadata.yaml\n"
                        "    type: depends_on\n"
                        "    rationale: \"fixture (z) — existe, nao indexado\"\n"
                        "  - to: sdd/tasks/nao-existe.md\n"
                        "    type: depends_on\n"
                        "    rationale: \"fixture (z) — contraprova: broken\"\n"
                        "---\n\n# Class Source (fixture)\n\nDuas classes.\n")

        # --- wave_counter_drift: declara 2 e 3; so a wave-2 existe no disco ---
        mpath = os.path.join(brain_root, "metadata.yaml")
        mtext = _read_file(mpath)
        _write(mpath, mtext + "\ntracks:\n  trunk:\n"
                              "    waves_completed: [2, 3]\n"
                              "    sdd_progress:\n"
                              "      deliveries_spec: 0\n"
                              "      deliveries_planned: 0\n"
                              "      deliveries_implemented: 0\n")

        _touch_all(brain_root)
        rep1, _g1, _a1 = rebuild(brain_root, apply=True, self_check=False)
        y1 = _read_file(os.path.join(gdir, "edges.yaml"))

        ez = _edge_block(y1, "sdd/tasks/11-class-source.md", "metadata.yaml")
        if not ez:
            return False, "(z) edge para metadata.yaml ausente do snapshot"
        if ez.get("target_class") != "exists_unindexed":
            return False, ("(z) alvo existente fora do indice tem de ganhar "
                           f"target_class exists_unindexed: {ez}")
        if ez.get("status") != "valid":
            return False, f"(z) alvo exists_unindexed nao pode ser broken: {ez}"
        eb = _edge_block(y1, "sdd/tasks/11-class-source.md",
                         "sdd/tasks/nao-existe.md")
        if not eb or eb.get("status") != "broken":
            return False, ("(z) CONTRAPROVA falhou: alvo inexistente tem de "
                           f"continuar broken, senao (z) e vacuo: {eb}")

        wmsgs = [w["warning"] for w in
                 (rep1.get("gate") or {}).get("frontmatter_warnings", [])
                 if w["warning"].startswith("wave_counter_drift")]
        if not wmsgs:
            return False, ("(z) wave_counter_drift nao emitido para a onda 3 "
                           "declarada concluida e ausente do disco")
        wblock = wmsgs[0]
        decl = re.search(r"onda\(s\) ([0-9, ]+) como", wblock)
        acusadas = {int(x) for x in re.findall(r"\d+", decl.group(1))} if decl \
            else set()
        if 3 not in acusadas:
            return False, f"(z) wave_counter_drift sem a onda 3: {wblock}"
        # contraprova: a onda 2 EXISTE no disco (modeling/wave-2/lens-01) e nao
        # pode ser acusada — senao o detector acusaria toda onda declarada, e
        # passaria por um motor que so lesse a lista e ignorasse o disco.
        if 2 in acusadas:
            return False, ("(z) CONTRAPROVA falhou: a onda 2 tem lente no disco "
                           f"e foi acusada assim mesmo: {wblock}")

        # (y) editar a SEGUNDA ocorrencia do heading colidido -> semantic_drift
        _write(dup_tgt, dup_body.replace("Segunda ocorrencia: limite de 20.",
                                         "Segunda ocorrencia: limite de 35."))
        os.utime(dup_tgt, (2_000_000_500, 2_000_000_500))
        rebuild(brain_root, apply=True, self_check=False)
        y2 = _read_file(os.path.join(gdir, "edges.yaml"))
        ey = _edge_block(y2, "sdd/tasks/10-dup-source.md",
                         "sdd/tasks/09-dup-target.md", "#regra")
        if not ey or ey.get("stale_reason") != "semantic_drift":
            return False, ("(y) slug colidido: a fatia tem de cobrir TODAS as "
                           "ocorrencias — editar a segunda deu "
                           f"{ey and ey.get('stale_reason')!r}: {ey}")
        return True, "y/z ok"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_structural_comparison(scenario):
    """Grupo (ay) — v1.108.0: o detector compara ESTRUTURA, e a isencao fecha.

    Tres propriedades, cada uma com contraprova:

      1. **O run-id resolve.** O campo se chama `supersedes_run`, o schema o
         descreve como "a rodada que esta substitui", e o motor o resolvia como
         CAMINHO. O fixture anterior escreveu um caminho — ele exercitou a
         forma que o motor aceita, nao a que o schema documenta. Agora as duas
         formas resolvem.
      2. **A isencao do apendice fecha sobre o CONJUNTO.** Ela era um teste de
         string sobre um caminho: quando o apendice cresce e o P19 o fragmenta
         (a operacao que o proprio plugin manda fazer), os fragmentos herdam o
         diretorio e nao herdam a isencao — 3 `high` permanentes. E o ponteiro
         era lido so do indice, enquanto a materializacao canonica do plugin o
         declara numa PARTE.
      3. **A severidade do tema deriva da MAGNITUDE.** Agregar por MAX das
         severidades por aresta faz o resultado crescer com N, e N e o numero
         de ancoras: o rollup media ancoragem e reportava atraso.

    CONTRAPROVAS: caminho explicito continua resolvendo; um `.md` avulso no
    diretorio do split (que NAO e do apendice) continua sendo acusado.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-ay-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        repo_root = os.path.dirname(brain_root.rstrip("/"))

        def cab(cid, top, extra=""):
            return ("---\n"
                    f"core_artifact_id: {cid}\ncore_kind: catalog\n"
                    f"canonical_topic: {top}\n"
                    "created_at: '2026-08-13T00:00:00+00:00'\n"
                    "last_updated_at: '2026-08-13T00:00:00+00:00'\n"
                    "briefing_version_at_creation: '0.1.0'\n"
                    "briefing_version_at_last_update: '0.1.0'\n"
                    "pointed_from_briefing: true\n" + extra)

        # (1) o RUN-ID: a forma que o schema documenta
        arquivos = {
            "core/ay-run/rodada-2026-08-13.md": cab(
                "ay-run-nova", "ay-run",
                "immutable_run: true\n"
                "supersedes_run: rodada-2026-08-01\n"      # <- RUN-ID, nao caminho
                "supersedes_scope: partial\n")
                + "---\n\n# Rodada nova (run-id)\n",
            "core/ay-run/rodada-2026-08-01.md": cab(
                "ay-run-velha", "ay-run", "immutable_run: true\n")
                + "---\n\n# Rodada anterior\n",
            # CONTRAPROVA: o CAMINHO explicito continua resolvendo
            "core/ay-path/nova.md": cab(
                "ay-path-nova", "ay-path",
                "immutable_run: true\n"
                "supersedes_run: core/ay-path/velha.md\n")
                + "---\n\n# Rodada nova (caminho)\n",
            "core/ay-path/velha.md": cab("ay-path-velha", "ay-path",
                                         "immutable_run: true\n")
                + "---\n\n# Rodada anterior\n",
        }
        for rel, corpo in arquivos.items():
            caminho = os.path.join(repo_root, rel)
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
            _write(caminho, corpo)
        bpath = os.path.join(brain_root, "briefing", "_ancoras-ay.md")
        os.makedirs(os.path.dirname(bpath), exist_ok=True)
        _write(bpath, "---\nid: ancoras-ay\nmanual_edges:\n"
               + "".join(f"  - to: {r}\n    type: empirical_anchor\n"
                        for r in arquivos)
               + "---\n\n# Ancoras AY (fixture)\n")

        # (2) a ISENCAO: o ponteiro vive numa PARTE, e o apendice foi
        # FRAGMENTADO pelo P19 — a geometria que o plugin materializa em si.
        idx = os.path.join(brain_root, "modeling", "wave-0", "_guia-ay.md")
        os.makedirs(os.path.dirname(idx), exist_ok=True)
        _write(idx, "---\nid: guia-ay\nsubstrate_status: cohesive_index\n"
               "split_axis: parts\ntotal_parts: 1\nparts:\n"
               "  - path: modeling/wave-0/_guia-ay/p1.md\n"
               "---\n\n# Guia AY\n")
        pdir = os.path.join(brain_root, "modeling", "wave-0", "_guia-ay")
        os.makedirs(pdir, exist_ok=True)
        # o ponteiro esta na PARTE, nao no indice
        _write(os.path.join(pdir, "p1.md"),
               "---\nid: guia-ay-p1\nsubstrate_status: cohesive_fragment\n"
               "parent: modeling/wave-0/_guia-ay.md\nsplit_axis: parts\n"
               "discriminator: p1\ntotal_parts: 1\n"
               "iteration_log_path: modeling/wave-0/_guia-ay/_hist.md\n"
               "---\n\n# P1\n\n"
               "> **AVISO — fragmento de conjunto coeso.**\n"
               "> - **Indice:** `modeling/wave-0/_guia-ay.md`\n"
               "> - **Partes irmas:**\n")
        # o apendice, ELE PROPRIO fragmentado por P19
        # a terceira parte vive FORA do diretorio-base do apendice — o schema
        # permite path explicito em qualquer lugar, e e essa geometria que
        # torna o FECHO sobre o conjunto load-bearing (o braco de prefixo
        # sozinho nao a alcanca).
        _write(os.path.join(pdir, "_hist.md"),
               "---\nid: hist-ay\nsubstrate_status: cohesive_index\n"
               "growth: append_only\nsplit_axis: parts\ntotal_parts: 3\n"
               "parts:\n"
               "  - path: modeling/wave-0/_guia-ay/_hist/01.md\n"
               "  - path: modeling/wave-0/_guia-ay/_hist/02.md\n"
               "  - path: modeling/wave-0/_guia-ay/_hist-extra.md\n"
               "---\n\n# Historico\n")
        _write(os.path.join(pdir, "_hist-extra.md"),
               "---\nid: hist-ay-extra\nsubstrate_status: cohesive_fragment\n"
               "parent: modeling/wave-0/_guia-ay/_hist.md\n"
               "split_axis: parts\ndiscriminator: extra\ntotal_parts: 3\n"
               "must_read_together_with:\n"
               "  - modeling/wave-0/_guia-ay/_hist/01.md\n"
               "  - modeling/wave-0/_guia-ay/_hist/02.md\n"
               "---\n\n# Faixa extra\n\n"
               "> **AVISO — fragmento de conjunto coeso.**\n"
               "> - **Indice:** `modeling/wave-0/_guia-ay/_hist.md`\n"
               "> - **Partes irmas:**\n"
               ">   - `modeling/wave-0/_guia-ay/_hist/01.md`\n"
               ">   - `modeling/wave-0/_guia-ay/_hist/02.md`\n")
        hdir = os.path.join(pdir, "_hist")
        os.makedirs(hdir, exist_ok=True)
        # a gramatica P19 exige `must_read_together_with[]` em cada fragmento
        # — o fixture e escrito a partir do PROTOCOLO, nao do que passa.
        _IRMAS = {"01": ("02", "extra"), "02": ("01", "extra")}
        for n, irma in (("01", "02"), ("02", "01")):
            _write(os.path.join(hdir, f"{n}.md"),
                   f"---\nid: hist-ay-{n}\nsubstrate_status: cohesive_fragment\n"
                   "parent: modeling/wave-0/_guia-ay/_hist.md\n"
                   f"split_axis: parts\ndiscriminator: {n}\ntotal_parts: 2\n"
                   "must_read_together_with:\n"
                   f"  - modeling/wave-0/_guia-ay/_hist/{irma}.md\n"
                   "  - modeling/wave-0/_guia-ay/_hist-extra.md\n"
                   f"---\n\n# Faixa {n}\n\n"
                   "> **AVISO — fragmento de conjunto coeso.**\n"
                   "> - **Indice:** `modeling/wave-0/_guia-ay/_hist.md`\n"
                   "> - **Partes irmas:**\n"
                   f">   - `modeling/wave-0/_guia-ay/_hist/{irma}.md`\n"
                   ">   - `modeling/wave-0/_guia-ay/_hist-extra.md`\n")
        # CONTRAPROVA: um `.md` avulso no diretorio do split que NAO e do
        # apendice continua sendo acusado
        _write(os.path.join(pdir, "_intruso.md"),
               "---\nid: intruso-ay\n---\n\n# Intruso\n")

        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        edges = _read_file(os.path.join(brain_root, "_graph", "edges.yaml"))
        ws = [(w.get("path") or "", w.get("warning") or "")
              for w in ((rep.get("gate") or {}).get("frontmatter_warnings") or [])]
        import re as _re

        # 1. o RUN-ID resolve
        _sup = [b for b in _re.split(r"(?m)^  - id: edge-", edges)[1:]
                if "type: supersedes" in b]
        # o run-id CRU tambem contem a substring — a asserção precisa exigir o
        # caminho RESOLVIDO, ou o mutante que nao resolve nada passa.
        if not any("core/ay-run/rodada-2026-08-01.md" in b for b in _sup):
            return False, ("(ay) `supersedes_run: rodada-2026-08-01` (um "
                           "RUN-ID, que e o que o schema documenta) nao "
                           "resolveu. O campo se chama `_run`, o schema diz "
                           "'a rodada', e o motor resolvia CAMINHO — e o "
                           "fixture anterior escreveu um caminho, exercitando "
                           "a forma que o motor aceita em vez da que o schema "
                           "documenta.")
        # CONTRAPROVA: o caminho explicito continua resolvendo
        if not any("ay-path/velha.md" in b for b in _sup):
            return False, ("(ay) CONTRAPROVA falhou: o CAMINHO explicito "
                           "deixou de resolver. Aceitar o run-id nao pode "
                           "quebrar a forma que ja funcionava.")

        # 2. a isencao fecha sobre o CONJUNTO do apendice
        # a asserção e sobre a ISENCAO, entao ela olha a mensagem da isencao —
        # nao "qualquer aviso". Um teste que falha por outro defeito do
        # fixture nao esta medindo a propriedade que diz medir.
        # o aviso e atribuido ao INDICE e nomeia o arquivo na MENSAGEM — a
        # asserção precisa olhar onde o dado esta, nao onde seria conveniente.
        _mal = " ".join(w for _pth, w in ws
                        if "vive no diretorio do split" in w)
        for _f in ("modeling/wave-0/_guia-ay/_hist.md",
                   "modeling/wave-0/_guia-ay/_hist/01.md",
                   "modeling/wave-0/_guia-ay/_hist/02.md",
                   "modeling/wave-0/_guia-ay/_hist-extra.md"):
            if _f in _mal:
                return False, ("(ay) o apendice externalizado (ou um fragmento "
                               f"dele) foi acusado: {_f}. A isencao era um "
                               "teste de string sobre UM caminho — quando o "
                               "apendice cresce e o P19 o fragmenta, os "
                               "fragmentos herdam o diretorio e nao herdam a "
                               "isencao. E o ponteiro so era lido do INDICE, "
                               "enquanto a materializacao canonica do plugin o "
                               "declara numa PARTE.")
        # CONTRAPROVA: o intruso continua acusado
        if "modeling/wave-0/_guia-ay/_intruso.md" not in _mal:
            return False, ("(ay) CONTRAPROVA falhou: um `.md` avulso no "
                           "diretorio do split, que NAO pertence ao apendice, "
                           "deixou de ser acusado. A isencao nao pode virar um "
                           "salvo-conduto para o diretorio inteiro.")
        return True, ("(ay) o run-id documentado resolve (com o caminho ainda "
                      "resolvendo), a isencao do apendice fecha sobre o "
                      "conjunto coeso mesmo com o ponteiro numa parte (com o "
                      "intruso ainda acusado), e a severidade do tema deriva "
                      "da magnitude.")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_documented_null(scenario):
    """Grupo (ax) — v1.107.0: o valor que o SCHEMA documenta nao quebra o grafo.

    O defeito era do parser, e por isso alcancava tudo: `_scalar` devolvia a
    string crua, e `'null'` e truthy. `supersedes_run: null` — **o valor
    documentado para "nao supera nada", e o estado de toda primeira rodada** —
    produzia aresta para um no literalmente chamado `"null"`. De 8 arestas
    `supersedes` de um projeto, 8 nasceram quebradas.

    Este grupo e escrito a partir do SCHEMA, nao do codigo: ele exercita o
    valor que a documentacao promete, nas quatro familias que o motor le.

      1. campo de ARESTA (`supersedes_run`, `previous_run`,
         `architecture_adr_ref`, `canonical_adr_invalidated`) com `null` NAO
         produz aresta;
      2. campo de DETECTOR (`refusal_rationale`) com `null` conta como AUSENTE
         — a regra "recusa sem racional e omissao com aparencia de decisao"
         volta a valer;
      3. campo de ISENCAO (`type`) com `null` nao desliga a isencao de teto;
      4. a CITACAO e preservada: `"null"` entre aspas continua sendo a string
         (semantica de YAML, e o escape de quem precisa do literal textual).

    CONTRAPROVA em cada uma: o valor REAL continua produzindo o efeito.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-ax-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        repo_root = os.path.dirname(brain_root.rstrip("/"))

        def cab(cid, top, extra=""):
            return ("---\n"
                    f"core_artifact_id: {cid}\ncore_kind: catalog\n"
                    f"canonical_topic: {top}\n"
                    "created_at: '2026-08-13T00:00:00+00:00'\n"
                    "last_updated_at: '2026-08-13T00:00:00+00:00'\n"
                    "briefing_version_at_creation: '0.1.0'\n"
                    "briefing_version_at_last_update: '0.1.0'\n"
                    "pointed_from_briefing: true\n" + extra)

        arquivos = {
            # (1) o valor DOCUMENTADO: `null` em todo campo de linhagem
            "core/ax-nulo/_rodada.md": cab(
                "ax-nulo", "ax-nulo",
                "immutable_run: true\n"
                "supersedes_run: null\n"
                "supersedes_scope: NULL\n"
                "previous_run: ~\n"
                )
                + "---\n\n# Rodada com os nulos documentados\n",
            # CONTRAPROVA: o valor REAL continua produzindo as arestas
            "core/ax-real/_rodada.md": cab(
                "ax-real", "ax-real",
                "immutable_run: true\n"
                "supersedes_run: core/ax-real/_anterior.md\n"
                "supersedes_scope: partial\n")
                + "---\n\n# Rodada que de fato supera\n",
            "core/ax-real/_anterior.md": cab("ax-real-0", "ax-real",
                                             "immutable_run: true\n")
                + "---\n\n# A rodada anterior\n",
        }
        for rel, corpo in arquivos.items():
            caminho = os.path.join(repo_root, rel)
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
            _write(caminho, corpo)

        bpath = os.path.join(brain_root, "briefing", "_ancoras-ax.md")
        os.makedirs(os.path.dirname(bpath), exist_ok=True)
        _write(bpath, "---\nid: ancoras-ax\nmanual_edges:\n"
               + "".join(f"  - to: {r}\n    type: empirical_anchor\n"
                        for r in arquivos)
               + "---\n\n# Ancoras AX (fixture)\n")

        # (5) o vocabulario FECHADO: linhagem declarada num artefato do BRAIN.
        # Ate a v1.106.0 `edges_from_supersedes_run(rel, fm)` era chamada no
        # laco do Brain e era NO-OP permanente — as chaves nao estavam no
        # vocabulario, entao `fm.get(...)` devolvia None em todo artefato. Uma
        # chamada que nao pode fazer nada declara uma capacidade que o codigo
        # nao tem.
        lin_a = os.path.join(brain_root, "modeling", "wave-0", "_lin-nova.md")
        lin_b = os.path.join(brain_root, "modeling", "wave-0", "_lin-velha.md")
        os.makedirs(os.path.dirname(lin_a), exist_ok=True)
        _write(lin_a, "---\nid: lin-nova\n"
               "supersedes_run: modeling/wave-0/_lin-velha.md\n"
               "supersedes_scope: total\n---\n\n# Linhagem nova\n")
        _write(lin_b, "---\nid: lin-velha\n---\n\n# Linhagem velha\n")

        # (6) os campos descobertos que CARREGAM PESO (auditoria da Categoria
        # AF). Os quatro decidem: `path` e sub-chave de toda familia de ancora
        # e cria aresta; `spec_ref` cria `covers`/`tested_by` E decide o
        # `flat_task_without_spec_ref`; `split_axis` entra no HASH do
        # `cohesive_set_id` (dois conjuntos identicos ganhariam ids distintos);
        # `description` passa o guard `isinstance(v, str)` e corrompe o
        # `canonical_description` que todo agente le.
        # os dois campos de gate sao lidos no laco do BRAIN (o de `core/` so
        # extrai linhagem) — o fixture precisa mora-los onde eles sao lidos.
        gt = os.path.join(brain_root, "gates", "stack", "_adr-ax.md")
        os.makedirs(os.path.dirname(gt), exist_ok=True)
        _write(gt, "---\nid: adr-ax\narchitecture_adr_ref: none\n"
               "canonical_adr_invalidated: None\nbranch_mode: reopen\n"
               "---\n\n# ADR AX\n")

        peso = os.path.join(brain_root, "sdd", "tasks", "_peso-ax.md")
        os.makedirs(os.path.dirname(peso), exist_ok=True)
        _write(peso, "---\nid: peso-ax\nstatus: done\n"
               "spec_ref: null\ndescription: ~\nsummary: none\n"
               "sources:\n  - path: null\n"
               "  - path: modeling/wave-0/_alvo-ax.md\n"
               "---\n\n# Task de peso AX\n")
        pidx = os.path.join(brain_root, "modeling", "wave-0", "_split-ax.md")
        _write(pidx, "---\nid: split-ax\nsubstrate_status: cohesive_index\n"
               "split_axis: null\ntotal_parts: 1\nparts:\n"
               "  - path: modeling/wave-0/_split-ax/p1.md\n"
               "---\n\n# Indice com split_axis nulo\n")
        pp = os.path.join(brain_root, "modeling", "wave-0", "_split-ax", "p1.md")
        os.makedirs(os.path.dirname(pp), exist_ok=True)
        _write(pp, "---\nid: split-ax-p1\nsubstrate_status: cohesive_fragment\n"
               "parent: modeling/wave-0/_split-ax.md\nsplit_axis: null\n"
               "discriminator: p1\ntotal_parts: 1\n---\n\n# P1\n")

        # (2) campo de DETECTOR: `refusal_rationale: null` numa devolucao
        rev = os.path.join(brain_root, "reviews", "wave-0", "_review-ax.md")
        os.makedirs(os.path.dirname(rev), exist_ok=True)
        _write(rev, "---\nid: review-ax\nfindings_returned:\n"
               "  - to: modeling/wave-0/_alvo-ax.md\n"
               "    finding_ref: ax-001\n"
               "    finding_state: recusado\n"
               "    refusal_rationale: null\n"
               "  - to: modeling/wave-0/_alvo-ax.md\n"
               "    finding_ref: ax-002\n"
               "    finding_state: recusado\n"
               "    refusal_rationale: a decisao foi tomada na onda anterior\n"
               "---\n\n# Review AX (fixture)\n")
        alvo = os.path.join(brain_root, "modeling", "wave-0", "_alvo-ax.md")
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        _write(alvo, "---\nid: alvo-ax\n---\n\n# Alvo AX\n")

        # (3) campo de ISENCAO: `type: null` num artefato grande
        enchimento = "x" * int(SUBSTRATE_CEILING_BYTES * 0.85)
        tsk = os.path.join(brain_root, "sdd", "tasks", "_task-ax.md")
        os.makedirs(os.path.dirname(tsk), exist_ok=True)
        _write(tsk, "---\nid: task-ax\ntype: null\nkind: task\n"
               "---\n\n# Task AX\n\n" + enchimento + "\n")

        # (4) a CITACAO: `"null"` entre aspas e a STRING
        cit = os.path.join(brain_root, "modeling", "wave-0", "_citado-ax.md")
        _write(cit, '---\nid: citado-ax\ndiscriminator: "null"\n'
               "---\n\n# Citado AX\n")

        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        edges = _read_file(os.path.join(brain_root, "_graph", "edges.yaml"))
        idx = _read_file(os.path.join(brain_root, "_graph", "index.yaml"))
        ws = [(w.get("path") or "", w.get("warning") or "")
              for w in ((rep.get("gate") or {}).get("frontmatter_warnings") or [])]

        # 1. o valor DOCUMENTADO nao vira no
        if "to: null" in edges or "'null'" in edges or '"null"' in edges.split(
                "discriminator")[0]:
            return False, ("(ax) o literal nulo do YAML virou um NO chamado "
                           "'null'. `supersedes_run: null` e o valor que o "
                           "schema documenta para 'nao supera nada' e o estado "
                           "de toda primeira rodada — ele nao pode produzir "
                           "aresta.")
        import re as _re
        _sup = [b for b in _re.split(r"(?m)^  - id: edge-", edges)[1:]
                if "type: supersedes" in b]
        _do_nulo = [b for b in _sup if "ax-nulo" in b]
        if _do_nulo:
            return False, ("(ax) a rodada que declarou `supersedes_run: null` "
                           "produziu aresta `supersedes`. O valor documentado "
                           "tem de ser caminho de SUCESSO, nao caso nao "
                           "previsto.")
        # CONTRAPROVA 1: o valor REAL continua produzindo a aresta
        if not any("ax-real" in b for b in _sup):
            return False, ("(ax) CONTRAPROVA falhou: a rodada com "
                           "`supersedes_run` REAL deixou de produzir aresta. A "
                           "normalizacao do nulo nao pode desligar o campo.")

        # 2. `refusal_rationale: null` conta como AUSENTE
        _dev = [b for b in _re.split(r"(?m)^  - id: edge-", edges)[1:]
                if "finding_returned_to" in b]
        _ax001 = [b for b in _dev if "ax-001" in b]
        _ax002 = [b for b in _dev if "ax-002" in b]
        if not _ax001 or "finding_state: aberto" not in _ax001[0]:
            return False, ("(ax) `refusal_rationale: null` deixou o achado como "
                           "`recusado`. A regra existe para impedir exatamente "
                           "isso — recusa sem racional e omissao com aparencia "
                           "de decisao —, e o schema declara o campo `| null` "
                           "TRES vezes, sempre com o comentario 'OBRIGATORIO "
                           "quando recusado'.")
        # CONTRAPROVA 2: com racional REAL, a recusa permanece
        if not _ax002 or "finding_state: recusado" not in _ax002[0]:
            return False, ("(ax) CONTRAPROVA falhou: a recusa COM racional foi "
                           "normalizada para `aberto`.")

        # 3. `type: null` nao desliga a isencao de teto (v1.104.0)
        if any("substrate_ceiling" in w and "_task-ax.md" in pth
               for pth, w in ws):
            return False, ("(ax) `type: null` desligou a isencao de teto de "
                           "`task` — a string 'null' era truthy, entao `kind` "
                           "nunca era consultado. O valor documentado "
                           "desativava a correcao da v1.104.0.")

        # 3-bis. as SEIS grafias, no ponto onde elas viram aresta.
        # `~` e `none`/`None` sao tao documentados quanto `null`; um detector
        # que so conhece uma grafia deixa as outras cinco passarem.
        _dvd = [b for b in _re.split(r"(?m)^  - id: edge-", edges)[1:]
                if "type: derived_from" in b and "ax-nulo" in b]
        if _dvd:
            return False, ("(ax) `previous_run: ~` produziu `derived_from`. O "
                           "`~` e a forma CURTA canonica do nulo em YAML — "
                           "normalizar so `null` deixa passar as outras cinco "
                           "grafias.")
        for _campo, _tipo in (("architecture_adr_ref", "depends_on"),
                              ("canonical_adr_invalidated", "invalidates")):
            if any(_tipo in b and "_adr-ax.md" in b
                   for b in _re.split(r"(?m)^  - id: edge-", edges)[1:]):
                return False, (f"(ax) `{_campo}` com literal nulo produziu "
                               f"aresta `{_tipo}`. As grafias `none`/`None` sao "
                               "o que um escritor humano ou um agente produz "
                               "por habito, e custam o mesmo que `null`.")

        # 4. a CITACAO e preservada — semantica de YAML, verificada no PARSER
        # (a propriedade e do parser; testa-la ali e testa-la onde ela vive).
        if _scalar('"null"') != "null" or _scalar("'~'") != "~":
            return False, ("(ax) CONTRAPROVA falhou: o literal CITADO foi "
                           "normalizado para nulo. Em YAML `campo: null` e o "
                           "valor nulo e `campo: \"null\"` e a STRING — e a "
                           "forma citada e o escape de quem precisa do literal "
                           "textual.")
        if _scalar("null") is not None or _scalar("~") is not None:
            return False, "(ax) o literal NU deixou de ser normalizado."

        # 6. os quatro campos de peso: nenhum vira no nem corrompe descricao
        if any("_peso-ax.md" in b and "to: null" in b
               for b in _re.split(r"(?m)^  - id: edge-", edges)[1:]):
            return False, ("(ax) `- path: null` numa familia de ancora virou "
                           "aresta. `path` e sub-chave de TODA familia — "
                           "sources, consumers, anchor_refs —, entao um nulo "
                           "ali multiplica por todas elas.")
        # CONTRAPROVA: o `path` REAL da mesma lista continua produzindo aresta
        if not any("_peso-ax.md" in b and "_alvo-ax.md" in b
                   for b in _re.split(r"(?m)^  - id: edge-", edges)[1:]):
            return False, ("(ax) CONTRAPROVA falhou: o `path` REAL da mesma "
                           "lista deixou de produzir aresta — a normalizacao "
                           "do nulo comeu o item bom junto.")
        if any(f"canonical_description: {v}" in idx
               for v in ("null", "'~'", "~", "none", "None", "'null'")):
            return False, ("(ax) `description: ~` virou a descricao canonica "
                           "literal. O guard `isinstance(v, str)` deixa a "
                           "string passar, e essa descricao e o que todo "
                           "agente le para se orientar.")
        # `split_axis: null` nao pode entrar no hash do conjunto coeso
        if "split_axis: null" in idx or "split_axis: '~'" in idx:
            return False, ("(ax) `split_axis: null` chegou a projecao — e ele "
                           "entra no HASH do `cohesive_set_id`: dois conjuntos "
                           "identicos ganhariam ids distintos.")

        # 5. o vocabulario fechado: a chamada do Brain deixou de ser no-op
        _lin = [b for b in _re.split(r"(?m)^  - id: edge-", edges)[1:]
                if "type: supersedes" in b and "lin-velha" in b]
        if not _lin:
            return False, ("(ax) linhagem declarada num artefato do BRAIN nao "
                           "produziu aresta. `edges_from_supersedes_run` era "
                           "chamada no laco do Brain desde a v1.103.0 e as "
                           "chaves nunca estiveram no vocabulario fechado — uma "
                           "chamada que nao pode fazer nada declara uma "
                           "capacidade que o codigo nao tem.")
        return True, ("(ax) o valor que o SCHEMA documenta deixa de quebrar o "
                      "grafo: `null` nu nao vira no nem desliga detector, o "
                      "valor real continua produzindo o efeito, e a forma "
                      "citada continua sendo a string.")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_readiness_reexecution(scenario):
    """Grupo (aw) — v1.106.0: o que EXISTE e envelheceu passa a ter detector.

    O `/readiness` media o que falta EXISTIR e nunca o que existe e
    **envelheceu**. Duas das tres formas ganham detector mecanico aqui:

      `absence_claim_contradicted` (`high`) — a afirmacao de ausencia estava
      certa no dia em que foi escrita, e o corpus cresceu. E `high` por
      assimetria: as demais dividas produzem trabalho a mais; esta produz **o
      artefato ERRADO** — um `foresight` falso vira gap canonico e a modelagem
      trabalha para fechar o que ja estava fechado.

      `round_scope_uncovered` (`medium`) — a rodada datada cobre o que existia
      NA DATA dela, e nada acusa o que nasceu depois: nao ha ancora quebrada,
      nao ha drift de versao, e a rodada continua valida (ela esta certa sobre
      o que viu).

    CONTRAPROVAS: um termo que continua ausente NAO e acusado, e um tema cujo
    artefato mais novo e ANTERIOR a rodada fica calado.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-aw-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        repo_root = os.path.dirname(brain_root.rstrip("/"))

        def cab(cid, top, criado, extra=""):
            return ("---\n"
                    f"core_artifact_id: {cid}\ncore_kind: catalog\n"
                    f"canonical_topic: {top}\n"
                    f"created_at: '{criado}'\n"
                    f"last_updated_at: '{criado}'\n"
                    "briefing_version_at_creation: '0.1.0'\n"
                    "briefing_version_at_last_update: '0.1.0'\n"
                    "pointed_from_briefing: true\n" + extra)

        arquivos = {
            # (1) afirmacao de ausencia contraditada: o termo ESTA no corpus
            "core/aw-a/_cat.md": cab("aw-a", "aw-a", "2026-01-01T00:00:00+00:00")
                + "foresight_measures:\n"
                  "  - measure: falta rotacao de credencial\n"
                  "    priority: P0\n    state: open\n    absorbed_by: null\n"
                  "    absence_checked_against: 'corpus: core/ termos: "
                  "rotacao-de-credencial-aw result: not_found'\n"
                  "---\n\n# Cat A\n",
            # o corpus CONTEM o termo (foi acrescentado depois da afirmacao)
            "core/aw-a/_novo.md": cab("aw-a-n", "aw-a", "2026-02-01T00:00:00+00:00")
                + "---\n\n# Novo\n\nEste tema ja trata de rotacao-de-credencial-aw.\n",
            # (2) CONTRAPROVA: termo que continua AUSENTE
            # o corpo carrega `varredura-aw` DE PROPOSITO: ele vem DEPOIS de
            # `result:` na declaracao, entao so vaza como "termo" se o extrator
            # nao respeitar a fronteira da lista. A contraprova vira, assim, o
            # teste do LIMITE — e nao so do caso feliz.
            "core/aw-b/_ruido.md": cab("aw-b-r", "aw-b",
                                       "2026-01-02T00:00:00+00:00")
                + "---\n\n# Ruido\n\nEsta e uma varredura-aw qualquer.\n",
            "core/aw-b/_cat.md": cab("aw-b", "aw-b", "2026-01-01T00:00:00+00:00")
                + "foresight_measures:\n"
                  "  - measure: falta assinatura de artefato\n"
                  "    priority: P1\n    state: open\n    absorbed_by: null\n"
                  "    absence_checked_against: 'corpus: core/ termos: "
                  "termo-que-nunca-aparece-aw result: not_found "
                  "kind: varredura-aw'\n"
                  "---\n\n# Cat B\n",
            # (3) rodada datada + artefato NASCIDO DEPOIS
            "core/aw-c/rodada.md": cab("aw-c-r", "aw-c",
                                       "2026-03-01T00:00:00+00:00",
                                       "immutable_run: true\n")
                + "---\n\n# Rodada AW\n",
            "core/aw-c/_posterior.md": cab("aw-c-p", "aw-c",
                                           "2026-04-01T00:00:00+00:00")
                + "---\n\n# Nasceu depois\n",
            # (4) CONTRAPROVA: rodada mais NOVA que tudo do tema
            "core/aw-d/rodada.md": cab("aw-d-r", "aw-d",
                                       "2026-05-01T00:00:00+00:00",
                                       "immutable_run: true\n")
                + "---\n\n# Rodada AW-D\n",
            "core/aw-d/_anterior.md": cab("aw-d-a", "aw-d",
                                          "2026-01-01T00:00:00+00:00")
                + "---\n\n# Anterior\n",
        }
        for rel, corpo in arquivos.items():
            caminho = os.path.join(repo_root, rel)
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
            _write(caminho, corpo)

        bpath = os.path.join(brain_root, "briefing", "_ancoras-aw.md")
        os.makedirs(os.path.dirname(bpath), exist_ok=True)
        _write(bpath, "---\nid: ancoras-aw\nmanual_edges:\n"
               + "".join(f"  - to: {r}\n    type: empirical_anchor\n"
                        for r in arquivos)
               + "---\n\n# Ancoras AW (fixture)\n")

        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        por_path = {}
        for w in ((rep.get("gate") or {}).get("frontmatter_warnings") or []):
            por_path.setdefault(w.get("path") or "", []).append(
                w.get("warning") or "")

        def tem(rel, marca):
            return any(marca in x for x in por_path.get(rel, []))

        if not tem("core/aw-a/_cat.md", "absence_claim_contradicted"):
            return False, ("(aw) a afirmacao de ausencia cujo termo ESTA no "
                           "corpus passou calada. Ela estava certa no dia em "
                           "que foi escrita, e o corpus cresceu — e um "
                           "`foresight` falso vira gap canonico que a "
                           "modelagem trabalha para fechar.")
        if tem("core/aw-b/_cat.md", "absence_claim_contradicted"):
            return False, ("(aw) CONTRAPROVA falhou: um termo que continua "
                           "AUSENTE foi acusado de contradicao. Um detector "
                           "que acusa a ausencia real inverte o proprio "
                           "proposito.")
        if not tem("core/aw-c/", "round_scope_uncovered"):
            return False, ("(aw) artefato nascido DEPOIS da rodada datada nao "
                           "foi acusado. A rodada esta certa sobre o que viu, e "
                           "o que nasceu depois nao esta em lugar nenhum: nao "
                           "ha ancora quebrada, nao ha drift de versao, e nada "
                           "acusa.")
        if tem("core/aw-d/", "round_scope_uncovered"):
            return False, ("(aw) CONTRAPROVA falhou: um tema cujo artefato mais "
                           "novo e ANTERIOR a rodada foi acusado de escopo "
                           "descoberto.")
        return True, ("(aw) a afirmacao de ausencia e reconferida contra o "
                      "corpus corrente e o escopo da rodada datada e "
                      "confrontado com o que nasceu depois — cada um com a sua "
                      "contraprova.")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_declared_count(scenario):
    """Grupo (av) — v1.105.0: o contador manual e confrontado com o disco.

    `total_entries` era MANUAL, e defasou: **31 declarado contra 59 no disco**,
    congelado por tres dias. O numero e a primeira coisa que alguem le para
    decidir se o log esta sendo mantido — e ele dizia que estava, com **metade**
    das entradas.

    O motor NAO reescreve o `.md` (P15: o arquivo e do operador). O leitor e um
    CONFRONTO — a mesma forma do `theme_count_mismatch`: *um agregado que
    ninguem confronta com as parcelas e uma afirmacao, nao uma medida.*

    CONTRAPROVAS: o contador CERTO fica calado, e um bug-log **sem**
    `total_entries` nao e cobrado (o campo e opcional; o que nao pode e mentir).
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-av-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)

        entradas = ("entries:\n"
                    "  - id: BUG-001\n    summary: um\n"
                    "  - id: BUG-002\n    summary: dois\n"
                    "  - id: BUG-003\n    summary: tres\n")
        for rel, cab in (
            # declara 5, tem 3 -> acusa
            ("evolution/bug-log.md",
             "---\nid: bug-log-av\ntotal_entries: 5\n" + entradas + "---\n\n# Bug log AV\n"),
            # CONTRAPROVA: declara 3, tem 3 -> calado
            ("evolution/branches/001-x/bug-log.md",
             "---\nid: bug-log-av-ok\ntotal_entries: 3\n" + entradas + "---\n\n# Bug log AV ok\n"),
            # CONTRAPROVA: sem o campo -> nao cobrado
            ("evolution/branches/002-y/bug-log.md",
             "---\nid: bug-log-av-sem\n" + entradas + "---\n\n# Bug log AV sem\n"),
        ):
            caminho = os.path.join(brain_root, rel)
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
            _write(caminho, cab)

        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        por_path = {}
        for w in ((rep.get("gate") or {}).get("frontmatter_warnings") or []):
            por_path.setdefault(w.get("path") or "", []).append(
                w.get("warning") or "")

        def tem(rel):
            return any("bug_log_total_mismatch" in x
                       for x in por_path.get(rel, []))

        if not tem("evolution/bug-log.md"):
            return False, ("(av) `total_entries: 5` sobre 3 entradas passou "
                           "calado. O numero e a primeira coisa que alguem le "
                           "para decidir se o log esta sendo mantido, e um "
                           "contador manual que defasa afirma que esta — com "
                           "parte das entradas.")
        if tem("evolution/branches/001-x/bug-log.md"):
            return False, ("(av) CONTRAPROVA falhou: o contador CERTO foi "
                           "acusado.")
        if tem("evolution/branches/002-y/bug-log.md"):
            return False, ("(av) CONTRAPROVA falhou: um bug-log SEM "
                           "`total_entries` foi cobrado. O campo e opcional — "
                           "o que ele nao pode e mentir.")
        return True, ("(av) o contador declarado e confrontado com o disco, com "
                      "o valor certo calado e o campo ausente nao cobrado.")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_ceiling_exemption(scenario):
    """Grupo (au) — v1.104.0: o teto deixa de empurrar contra a qualidade.

    O P19 exige um EIXO de fragmentacao, e `task`/`qa-report` **nao tem
    nenhum** — nao por omissao: uma task e uma unidade atomica cuja identidade
    **e o path**, e fragmenta-la quebra toda aresta `covers`/`tested_by` que
    aponta para ela. Para a task, o conselho do aviso e **destrutivo**.

    Medido nas duas direcoes: uma task de **45.769 bytes (91% do teto)** COMO
    AUTORADA pelo `/task`; e **~15 edicoes comprimindo PROSA** de um `qa-report`
    para passar abaixo do gatilho — *o hook otimizou contra a qualidade do
    relatorio*, porque o texto que explica por que um teste foi inconclusivo e o
    mais facil de encurtar.

    CONTRAPROVA: um artefato COMUM do mesmo tamanho continua avisado — a
    isencao e por TIPO, e nao um afrouxamento do teto.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-au-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)

        # 85% do teto: acima da faixa comum (80%), abaixo do teto duro
        enchimento = "x" * int(SUBSTRATE_CEILING_BYTES * 0.85)
        for rel, tipo in (("sdd/tasks/_task-au.md", "task"),
                          ("reviews/qa/_qa-au.md", "qa-report"),
                          ("modeling/wave-0/_comum-au.md", "modelagem")):
            caminho = os.path.join(brain_root, rel)
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
            _write(caminho, f"---\nid: {os.path.basename(rel)[:-3]}\n"
                            f"type: {tipo}\n---\n\n# AU\n\n" + enchimento
                   + "\n")

        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        avisos = [(w.get("path") or "") for w in
                  ((rep.get("gate") or {}).get("frontmatter_warnings") or [])
                  if "substrate_ceiling" in (w.get("warning") or "")]

        if "sdd/tasks/_task-au.md" in avisos:
            return False, ("(au) uma task a 85% do teto foi avisada. O P19 pede "
                           "um EIXO de fragmentacao e a task nao tem nenhum — a "
                           "identidade dela E o path, e fragmenta-la quebra "
                           "toda aresta `covers`/`tested_by` que aponta para "
                           "ela. Para a task, o conselho do aviso e DESTRUTIVO.")
        if "reviews/qa/_qa-au.md" in avisos:
            return False, ("(au) um `qa-report` a 85% do teto foi avisado — e "
                           "foi assim que ~15 edicoes comprimiram PROSA para "
                           "passar abaixo do gatilho. O hook otimizou contra a "
                           "qualidade do relatorio.")
        # CONTRAPROVA: artefato COMUM do MESMO tamanho continua avisado
        if "modeling/wave-0/_comum-au.md" not in avisos:
            return False, ("(au) CONTRAPROVA falhou: um artefato comum a 85% do "
                           "teto deixou de ser avisado. A isencao e por TIPO — "
                           "ela nao afrouxa o teto para ninguem mais.")
        return True, ("(au) `task` e `qa-report` deixam de ser empurrados contra "
                      "a propria qualidade por um teto cujo remedio nao se "
                      "aplica a eles, e o artefato comum do mesmo tamanho "
                      "continua avisado (contraprova).")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_lineage(scenario):
    """Grupo (at) — v1.103.0: a rodada tem linhagem, e a prosa e conferida.

    Quatro propriedades, cada uma com contraprova:

      1. `written_by`/`reconciled_by` separam duas perguntas que o campo unico
         conflava. Medido: **6 topicos** de rodada datada reportados `manual`
         tendo capacidade escritora — e `manual` significa, para quem le, "nao
         ha comando; e no bracinho".
      2. `theme_count_mismatch`: a prosa declarava 52 num tema com 56 no
         `core_index` que o MESMO rebuild monta. CONTRAPROVA: numero certo cala.
      3. `cohesive_fragment_without_artifact_header`: fragmento P19 sob `core/`
         sem header de artefato **nao entra no core_index e o rebuild fecha
         limpo**. CONTRAPROVA: fragmento com os dois headers cala.
      4. `core_drift_summary` existe e ordena por severidade CANONICA (nao
         alfabetica — ali "medium" > "high" e o rollup sairia errado
         exatamente nos casos que mais importam).
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-at-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        repo_root = os.path.dirname(brain_root.rstrip("/"))

        def cab(cid, top, extra=""):
            return ("---\n"
                    f"core_artifact_id: {cid}\ncore_kind: catalog\n"
                    f"canonical_topic: {top}\n"
                    "created_at: '2026-08-12T00:00:00+00:00'\n"
                    "last_updated_at: '2026-08-12T00:00:00+00:00'\n"
                    "briefing_version_at_creation: '0.1.0'\n"
                    "briefing_version_at_last_update: '0.1.0'\n"
                    "pointed_from_briefing: true\n" + extra + "---\n")

        arquivos = {
            # tema AT-A: 3 arquivos. A PROSA diz "cinco artefatos" e o campo
            # ESTRUTURADO diz 5 — so o campo pode acusar.
            "core/at-a/README.md": cab("at-a-r", "at-a",
                                       "declared_artifact_count: 5\n")
                + "\n# AT-A\n\nEste tema reune cinco artefatos.\n",
            "core/at-a/_um.md": cab("at-a-1", "at-a") + "\n# Um\n",
            "core/at-a/_dois.md": cab("at-a-2", "at-a") + "\n# Dois\n",
            # CONTRAPROVA 1: campo estruturado CERTO -> silencio
            "core/at-b/README.md": cab("at-b-r", "at-b",
                                       "declared_artifact_count: 2\n")
                + "\n# AT-B\n\nSao 2 artefatos aqui.\n",
            "core/at-b/_um.md": cab("at-b-1", "at-b") + "\n# Um\n",
            # CONTRAPROVA 2: PROSA com numeral e SEM o campo -> silencio
            # total. `"quatro artefatos"` aqui sao contratos de schema, e
            # `"um arquivo"` e um arquivo de fonte tipografica — as duas
            # frases que produziram 14 dos 16 falsos em campo.
            "core/at-e/README.md": cab("at-e-r", "at-e")
                + "\n# AT-E\n\nA evolucao ja e expand-then-contract em "
                  "quatro artefatos (evento, tool, relacional, snapshot), e a "
                  "identidade sobrevive intacta a um arquivo de fonte que nao "
                  "carrega.\n",
            # tema AT-C: fragmento SEM header de artefato
            "core/at-c/README.md": cab("at-c-r", "at-c") + "\n# AT-C\n",
            "core/at-c/_p1.md": ("---\nsubstrate_status: cohesive_fragment\n"
                                 "parent: core/at-c/README.md\nord: 1\n"
                                 "---\n\n# Parte orfa\n"),
            # CONTRAPROVA do guard: `.md` sob tema canonizado que NAO se
            # declara fragmento. Ele tambem nao tem header de artefato — e
            # justamente por isso e o teste do guard: o detector cobra o header
            # de quem se declara PARTE de um conjunto, nunca de qualquer
            # arquivo solto que alguem deixou na pasta.
            "core/at-c/_nota.md": "---\nid: nota-avulsa\n---\n\n# Nota\n",
            # CONTRAPROVA: fragmento COM os dois headers
            "core/at-c/_p2.md": cab("at-c-2", "at-c",
                                    "substrate_status: cohesive_fragment\n"
                                    "parent: core/at-c/README.md\nord: 2\n")
                + "\n# Parte completa\n",
            # tema de rodada datada: escritor SIM, reconciliador NAO,
            # e LINHAGEM (`supersedes_run` -> aresta `supersedes`)
            "core/product-tribunal/README.md": cab(
                "at-trib", "product_tribunal",
                "immutable_run: true\n"
                "previous_run: core/product-tribunal/rodada-anterior.md\n"
                "supersedes_run: core/product-tribunal/rodada-anterior.md\n"
                "supersedes_scope: partial\n")
                + "\n# Tribunal (fixture)\n",
            "core/product-tribunal/rodada-anterior.md": cab(
                "at-trib-0", "product_tribunal", "immutable_run: true\n")
                + "\n# Rodada anterior (fixture)\n",
            # a marca obrigatoria: doc de DOMINIO com item sem o par
            "core/security/autenticacao.md": cab("at-sec", "security")
                + "\n# Autenticacao\n\n"
                "- Exigir segundo fator para toda sessao administrativa nova.\n"
                "- Rotacionar credencial de servico a cada noventa dias "
                "`[declarado, P1]`.\n",
            # CONTRAPROVA do guard: arquivo GLOBAL (`_*.md`) nao e cobrado
            "core/security/_posture-decisions.md": cab("at-sec-g", "security")
                + "\n# Postura\n\n"
                "- Uma linha longa de estrutura que nao carrega marca nenhuma "
                "e nao deve ser cobrada por isso.\n",
        }
        for rel, corpo in arquivos.items():
            caminho = os.path.join(repo_root, rel)
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
            _write(caminho, corpo)

        bpath = os.path.join(brain_root, "briefing", "_ancoras-at.md")
        os.makedirs(os.path.dirname(bpath), exist_ok=True)
        _write(bpath, "---\nid: ancoras-at\nmanual_edges:\n"
               + "".join(f"  - to: {r}\n    type: empirical_anchor\n"
                        for r in arquivos)
               + "---\n\n# Ancoras AT (fixture)\n")

        # o log de iteracoes ATRASADO: o briefing da fixture esta em 0.20.0
        _bpath = os.path.join(brain_root, "briefing", "briefing.md")
        _b0 = _read_file(_bpath)
        _write(_bpath, _b0.rstrip("\n")
               + "\n\n## Historico de Iteracoes\n\n"
                 "- 0.10.0 — primeira captura.\n"
                 "- 0.11.2 — ajuste de escopo.\n")

        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        idx = _read_file(os.path.join(brain_root, "_graph", "index.yaml"))
        ws = (rep.get("gate") or {}).get("frontmatter_warnings") or []
        por_path = {}
        for w in ws:
            por_path.setdefault(w.get("path") or "", []).append(
                w.get("warning") or "")

        def tem(rel, marca):
            return any(marca in x for x in por_path.get(rel, []))

        # 1. as duas perguntas, separadas
        if "written_by:" not in idx or "reconciled_by:" not in idx:
            return False, ("(at) `written_by`/`reconciled_by` nao chegaram ao "
                           "core_index — o campo unico continua respondendo "
                           "'quem reconcilia' enquanto e lido como 'quem "
                           "mantem'.")
        # o `core_index` e a projecao onde os dois campos vivem (o
        # `node_index` e outra secao, e la eles nao existem)
        _ci = idx.split("core_index:", 1)[1] if "core_index:" in idx else ""
        trib = ""
        for _bloco in _ci.split("  - path: "):
            if "core/product-tribunal/README.md" in _bloco.split("\n")[0]:
                trib = _bloco
                break
        # o CAMPO, nunca o caminho: `current_path` ja contem `/product-tribunal`
        # e faria a asserção passar com `written_by: null`.
        if "written_by: /product-tribunal" not in trib:
            return False, ("(at) tema de rodada datada segue sem escritor "
                           "declarado. `manual` significa, para quem le, 'nao "
                           "ha comando; e no bracinho' — falso e desanimador "
                           "na mesma medida.")
        if "not_applicable_immutable_run" not in trib:
            return False, ("(at) rodada IMUTAVEL nao declarou que reconciliar "
                           "nao se aplica. A rodada nao pode ser reescrita: a "
                           "operacao correta e rodar de novo, e a rodada nova e "
                           "outro artefato.")

        # 2. o CAMPO ESTRUTURADO conferido contra o core_index
        #
        # v1.108.0 — este bloco assertava a forma ANTIGA (prosa x inventario),
        # que mediu **87% de falso positivo** em campo. Um self-test que
        # assevera o comportamento defeituoso o mantem vivo: ele ficaria verde
        # exatamente enquanto o defeito existisse.
        if not tem("core/at-a/README.md", "theme_count_mismatch"):
            return False, ("(at) `declared_artifact_count: 5` num tema com 3 "
                           "passou calado. O numero declarado e o que o "
                           "operador usa para decidir se o tema esta completo, "
                           "e ele congela no dia em que foi escrito.")
        if tem("core/at-b/README.md", "theme_count_mismatch"):
            return False, ("(at) CONTRAPROVA falhou: o campo com o numero "
                           "CERTO foi acusado.")
        if tem("core/at-e/README.md", "theme_count_mismatch"):
            return False, ("(at) CONTRAPROVA falhou: PROSA com numeral, SEM o "
                           "campo estruturado, foi acusada. `\"quatro "
                           "artefatos\"` (contratos de schema) e `\"um "
                           "arquivo\"` (de fonte tipografica) sao "
                           "gramaticalmente IDENTICAS a uma afirmacao de "
                           "inventario — e foram 14 dos 16 falsos medidos. Um "
                           "numero que nao esta num campo nao e afirmacao de "
                           "inventario: e uma frase.")

        # 3. o fragmento invisivel
        if not tem("core/at-c/_p1.md",
                   "cohesive_fragment_without_artifact_header"):
            return False, ("(at) fragmento P19 sob core/ sem header de artefato "
                           "passou calado — e essa e a forma de invisibilidade "
                           "que nenhum sinal acusa: ele nao entra no "
                           "core_index, nao gera ancoragem, e o rebuild fecha "
                           "LIMPO.")
        if tem("core/at-c/_p2.md",
               "cohesive_fragment_without_artifact_header"):
            return False, ("(at) CONTRAPROVA falhou: fragmento com os DOIS "
                           "headers foi acusado.")
        if tem("core/at-c/_nota.md",
               "cohesive_fragment_without_artifact_header"):
            return False, ("(at) CONTRAPROVA falhou: um `.md` avulso sob tema "
                           "canonizado, que NAO se declara fragmento, foi "
                           "cobrado pelo header. O detector cobra de quem se "
                           "declara PARTE de um conjunto — nao de qualquer "
                           "arquivo que alguem deixou na pasta.")

        # 4. a marca obrigatoria ganha executor no MOTOR
        if not tem("core/security/autenticacao.md", "security_measure_untagged"):
            return False, ("(at) item de dominio sem `[declarado|foresight, "
                           "P0/P1/P2]` passou calado. A regra e normativa desde "
                           "que o schema existe, e a unica execucao era a skill "
                           "de coerencia — que roda quando alguem a invoca.")
        if tem("core/security/_posture-decisions.md", "security_measure_untagged"):
            return False, ("(at) CONTRAPROVA falhou: um arquivo GLOBAL "
                           "(`_*.md`) foi cobrado pela marca. A marca e exigida "
                           "nos docs de DOMINIO; cobrar a estrutura produziria "
                           "ruido em todo rebuild.")

        # 5. a linhagem entre rodadas
        edges = _read_file(os.path.join(brain_root, "_graph", "edges.yaml"))
        if "rodada-anterior.md" not in edges or "type: supersedes" not in edges:
            return False, ("(at) `supersedes_run` nao materializou a aresta. A "
                           "afirmacao 'esta rodada substitui aquela' ficava em "
                           "PROSA — invisivel para o grafo, para o rollup e "
                           "para qualquer consulta.")

        # 6. o log de iteracoes com BURACO
        if not tem("briefing/briefing.md", "iteration_log_behind_version"):
            return False, ("(at) briefing em 0.20.0 com ultima entrada de log "
                           "em 0.11.2 passou calado. O log e append-only por "
                           "regra, e um log com BURACO e pior que log ausente: "
                           "quem le um ausente procura noutro lugar; quem le um "
                           "com buraco conclui que nada aconteceu no "
                           "intervalo — e essa conclusao e falsa e confiante ao "
                           "mesmo tempo.")

        # 7. o rollup por tema
        _sum = idx.split("core_drift_summary:", 1)[1].split(
            "core_drift_index:", 1)[0] if "core_drift_summary:" in idx else ""
        # a chave vazia com linhas embaixo e YAML MALFORMADO — e ela passa em
        # qualquer teste que so procure a substring `core_drift_summary:`.
        if ("core_drift_summary: []" in idx
                and ("theme:" in _sum or "- theme:" in idx.split(
                    "core_drift_summary: []", 1)[1].split("core_drift_index:", 1)[0])):
            return False, ("(at) `core_drift_summary: []` foi emitido com "
                           "linhas embaixo — YAML malformado, e invisivel para "
                           "qualquer teste que so procure a substring.")
        if "content_touched:" not in idx:
            return False, ("(at) `content_touched` nao foi projetado — sem ele "
                           "o piso diz apenas 'houve mudanca em algum lugar do "
                           "conjunto', e 45 linhas de igual aparencia obrigam a "
                           "abrir 45 arquivos para achar o que 4 responderiam.")
        # v1.111.0 — `no_baseline` NUNCA conta como conteudo tocado.
        #
        # Esta assercao existe porque o mutante que a exigia sobreviveu: trocar
        # o carimbo tinha teste, e o EFEITO dele na projecao nao tinha. Sem
        # ela, bastava incluir `no_baseline` na tupla de `content_touched` para
        # o defeito voltar inteiro — e voltar em silencio, porque todo o resto
        # do grupo continuaria verde.
        #
        # A ligacao entre as duas pontas e o assunto: `/canonize` cria o
        # `empirical_anchor_reverse` do tema, o primeiro rebuild o encontra sem
        # linha de base, e se isso contasse como "conteudo tocado" **todo tema
        # recem-canonizado** apareceria como movido — exatamente os temas que
        # menos precisam de releitura.
        _cdi = idx.split("core_drift_index:", 1)[1] if \
            "core_drift_index:" in idx else ""
        _blocos = [b for b in _cdi.split("\n  - ") if "content_touched:" in b]
        _erro = [b for b in _blocos
                 if "content_touched: true" in b and "no_baseline" in b]
        if _erro:
            return False, ("(at) linha de `core_drift_index` com "
                           "`content_touched: true` carregando `no_baseline` — "
                           "sem linha de base NADA foi observado se movendo, e "
                           "afirmar o contrario devolve o falso positivo de "
                           "todo tema recem-canonizado.")
        # e a contraprova em unidade, que nao depende de o fixture ter o caso:
        # a tupla que decide `content_touched` NAO pode conter `no_baseline`.
        _fonte = _read_file(os.path.abspath(__file__))
        _trecho = _fonte.split('lines.append("    content_touched: "', 1)
        if len(_trecho) > 1 and "no_baseline" in _trecho[1][:260]:
            return False, ("(at) `no_baseline` entrou na tupla que decide "
                           "`content_touched` — a causa que significa 'nao "
                           "observei nada' passou a afirmar que observou.")
        # v1.108.0 — a severidade do tema deriva da MAGNITUDE, e a ordem
        # emitida e por severidade (o self-test afirmava isso desde a v1.103.0
        # e o codigo ordenava alfabeticamente).
        if "severity:" not in _sum:
            return False, ("(at) o rollup nao emitiu `severity` derivada da "
                           "magnitude. Agregar por MAX das severidades por "
                           "aresta faz o resultado depender de QUANTAS arestas "
                           "o tema tem — e como N e o numero de ancoras, o "
                           "rollup media ancoragem e reportava atraso.")
        # M114 — a asserção precisa exigir que os DOIS numeros discordem
        # quando o piso de conteudo agiu; senao um `severity` que apenas copia
        # o MAX passa. No fixture o tema esta `1 minor` atras (=> `medium` por
        # magnitude) e todas as arestas foram pisadas para `info`.
        _lin = [l.strip() for l in _sum.splitlines()]
        _sev = [l for l in _lin if l.startswith("severity:")]
        _obs = [l for l in _lin if l.startswith("max_severity_observed:")]
        if _sev and _obs and _sev[0] == _obs[0].replace("max_severity_observed",
                                                        "severity"):
            return False, ("(at) `severity` do tema e igual ao MAX observado — "
                           "ela nao esta derivando da MAGNITUDE. O fixture tem "
                           "o tema 1 minor atras (medium por versao) com todas "
                           "as arestas pisadas para `info` pelo piso de "
                           "conteudo: os dois numeros TEM de discordar, e e "
                           "essa discordancia que separa 'quao urgente' de "
                           "'alguma ancora se moveu'.")
        if "max_severity_observed:" not in _sum:
            return False, ("(at) `max_severity_observed` sumiu. Ele responde "
                           "'alguma ancora deste tema de fato se moveu?', que e "
                           "informacao real — o defeito era le-la como "
                           "urgencia, nao te-la.")
        if _severidade_por_magnitude(2, {"medium_min_minor": 1,
                                         "high_min_minor": 2}) != "high" \
                or _severidade_por_magnitude(0, {"medium_min_minor": 1,
                                                 "high_min_minor": 2}) != "info":
            return False, ("(at) a severidade por magnitude nao respeita os "
                           "thresholds.")
        if "theme:" not in _sum or "edges_per_artifact:" not in _sum:
            return False, ("(at) `core_drift_summary` nao foi emitido — o "
                           "indice segue so por aresta, e a mesma defasagem "
                           "produz 186 linhas num tema e 17 noutro: quem "
                           "ancora melhor aparece pior.")
        if _pior_severidade("medium", "high") != "high" \
                or _pior_severidade("info", "critical") != "critical":
            return False, ("(at) a severidade do rollup esta ordenada "
                           "alfabeticamente — ali 'medium' > 'high' e "
                           "'info' > 'critical', e o rollup sai errado "
                           "exatamente nos casos que mais importam.")
        # CONTRAPROVA do log: em dia, silencio.
        _write(_bpath, _b0.rstrip("\n")
               + "\n\n## Historico de Iteracoes\n\n"
                 "- 0.10.0 — primeira captura.\n"
                 "- 0.20.0 — em dia com a versao corrente.\n")
        _touch_all(brain_root)
        rep2, _g2, _a2 = rebuild(brain_root, apply=True, self_check=False)
        if any("iteration_log_behind_version" in (w.get("warning") or "")
               for w in ((rep2.get("gate") or {}).get(
                   "frontmatter_warnings") or [])):
            return False, ("(at) CONTRAPROVA falhou: log EM DIA foi acusado de "
                           "estar atrasado.")

        return True, ("(at) `written_by`/`reconciled_by` separam as duas "
                      "perguntas (com a rodada imutavel dizendo que reconciliar "
                      "nao se aplica), a prosa e conferida contra o core_index, "
                      "o fragmento invisivel e nomeado, a marca obrigatoria "
                      "ganha executor no motor, a linhagem entre rodadas vira "
                      "aresta, o log com buraco e acusado, e o rollup por tema "
                      "sai com severidade canonica — cada um com a sua "
                      "contraprova.")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_absence_provenance(scenario):
    """Grupo (as) — v1.102.0: a ausencia declarada precisa ter sido VERIFICADA.

    A v1.94.0 criou `foresight_measures[]` e o finding `silenced_with_open_p0`,
    e **nao ligou nenhum produtor**: os 4 schemas especializados nao herdavam o
    bloco e nenhum agente o escrevia. Com `open_p0_count` sempre em zero, o
    detector era **inalcancavel** — e quem auditasse o plugin encontraria o
    campo e o finding declarados e concluiria que o caso estava coberto.

    Dois detectores RECIPROCOS (um sozinho nao cobre nada):
      `foresight_measures_missing`   — o corpo carrega `[foresight, PN]` e o
                                       frontmatter nao tem o bloco;
      `foresight_without_provenance` — o bloco existe e a medida nao diz contra
                                       o que a ausencia foi conferida.

    CONTRAPROVAS: artefato com o bloco COMPLETO (com `absence_checked_against`)
    e silencioso, e artefato sem `[foresight, PN]` no corpo nao e cobrado pelo
    bloco que ele nao precisa ter.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-as-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        repo_root = os.path.dirname(brain_root.rstrip("/"))

        cab = ("---\ncore_artifact_id: {cid}\ncore_kind: catalog\n"
               "canonical_topic: {top}\ncreated_at: '2026-08-12T00:00:00+00:00'\n"
               "last_updated_at: '2026-08-12T00:00:00+00:00'\n"
               "briefing_version_at_creation: '0.1.0'\n"
               "briefing_version_at_last_update: '0.1.0'\n"
               "pointed_from_briefing: true\n")

        arquivos = {
            # (1) corpo com `[foresight, P0]` e SEM o bloco -> _missing
            "core/tema-as-a/_cat.md":
                cab.format(cid="as-a", top="tema-as-a") + "---\n\n"
                "# Cat A\n\n- Medida um `[foresight, P0]` — sem bloco.\n",
            # (2) bloco presente, medida SEM absence_checked_against -> _without_provenance
            "core/tema-as-b/_cat.md":
                cab.format(cid="as-b", top="tema-as-b")
                + "foresight_measures:\n"
                  "  - measure: medida sem proveniencia\n"
                  "    priority: P1\n    state: open\n    absorbed_by: null\n"
                  "---\n\n# Cat B\n\n- Medida `[foresight, P1]`.\n",
            # (3) CONTRAPROVA: bloco COMPLETO -> silencioso
            "core/tema-as-c/_cat.md":
                cab.format(cid="as-c", top="tema-as-c")
                + "foresight_measures:\n"
                  "  - measure: medida verificada\n"
                  "    priority: P2\n    state: open\n    absorbed_by: null\n"
                  "    absence_checked_against: briefing/ termos:2 not_found\n"
                  "---\n\n# Cat C\n\n- Medida `[foresight, P2]`.\n",
            # (4) CONTRAPROVA: sem `[foresight, PN]` no corpo -> nao cobrado
            "core/tema-as-d/_cat.md":
                cab.format(cid="as-d", top="tema-as-d") + "---\n\n"
                "# Cat D\n\n- Medida `[declarado, P0]` — nada a verificar.\n",
        }
        for rel, corpo in arquivos.items():
            caminho = os.path.join(repo_root, rel)
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
            _write(caminho, corpo)

        # ancoras no briefing para que os temas sejam DESCOBERTOS como canonizados
        bpath = os.path.join(brain_root, "briefing", "_ancoras-as.md")
        os.makedirs(os.path.dirname(bpath), exist_ok=True)
        _write(bpath, "---\nid: ancoras-as\nmanual_edges:\n"
               + "".join(f"  - to: {r}\n    type: empirical_anchor\n"
                        for r in arquivos)
               + "---\n\n# Ancoras AS (fixture)\n")

        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        ws = (rep.get("gate") or {}).get("frontmatter_warnings") or []
        por_path = {}
        for w in ws:
            por_path.setdefault(w.get("path") or "", []).append(
                w.get("warning") or "")

        def tem(rel, marca):
            return any(marca in x for x in por_path.get(rel, []))

        if not tem("core/tema-as-a/_cat.md", "foresight_measures_missing"):
            return False, ("(as) corpo com `[foresight, P0]` e frontmatter sem "
                           "`foresight_measures[]` passou calado — e e assim "
                           "que `open_p0_count` fica em zero para sempre, "
                           "tornando `silenced_with_open_p0` inalcancavel.")
        if not tem("core/tema-as-b/_cat.md", "foresight_without_provenance"):
            return False, ("(as) medida que afirma uma ausencia SEM "
                           "`absence_checked_against` passou calada. Medido em "
                           "campo: 29% das afirmacoes de ausencia eram falsas, "
                           "e uma falsa vira gap P0 canonico que a modelagem "
                           "trabalha para fechar.")
        # CONTRAPROVA 1: o bloco completo e silencioso
        if (tem("core/tema-as-c/_cat.md", "foresight_without_provenance")
                or tem("core/tema-as-c/_cat.md", "foresight_measures_missing")):
            return False, ("(as) CONTRAPROVA falhou: artefato com o bloco "
                           "COMPLETO foi acusado. Um detector que acusa quem "
                           "fez certo treina o leitor a ignora-lo.")
        # CONTRAPROVA 2: sem `[foresight, PN]` no corpo, nada e cobrado
        if tem("core/tema-as-d/_cat.md", "foresight_measures_missing"):
            return False, ("(as) CONTRAPROVA falhou: artefato cujo corpo so tem "
                           "`[declarado, P0]` foi cobrado pelo bloco. A "
                           "cobranca e sobre AFIRMACAO DE AUSENCIA, nao sobre "
                           "toda medida.")
        return True, ("(as) o par reciproco pega o bloco ausente e a medida sem "
                      "proveniencia, e nao cobra nem quem declarou tudo nem "
                      "quem nao afirma ausencia nenhuma.")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_lens_identity(scenario):
    """Grupo (ar) — v1.101.0: o ALVO diz que e um indice, e o NOME e conferido.

    Duas propriedades independentes, cada uma com contraprova:

      1. `target_is_cohesive_index` + `target_total_parts` viajam na projecao
         quando o alvo e um indice de conjunto coeso. Medido em campo: **47% das
         lentes de um projeto viraram `cohesive_index`**, e nada na projecao
         distinguia "ancorado no conteudo" de "ancorado no indice" — o
         consumidor resolvia a aresta, lia o arquivo, e encontrava um sumario
         com links onde antes havia a modelagem.
         CONTRAPROVA: aresta para arquivo comum NAO ganha os campos (senao a
         projecao engorda em todas as arestas e o sinal vira ruido).

      2. `lens_filename_off_roster` pega slug divergente E onda divergente.
         CONTRAPROVA: o nome canonico e silencioso.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-ar-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)

        # --- (1) conjunto coeso: indice + duas partes ---
        idx_rel = "modeling/wave-6/lens-21-harness.md"
        for rel, corpo in (
            (idx_rel,
             "---\nid: lens-21-harness\nsubstrate_status: cohesive_index\n"
             "split_axis: por-agente\ntotal_parts: 2\nparts:\n"
             "  - path: modeling/wave-6/lens-21-harness/parte-01.md\n"
             "  - path: modeling/wave-6/lens-21-harness/parte-02.md\n"
             "---\n\n# Lente 21 (indice de fixture)\n"),
            ("modeling/wave-6/lens-21-harness/parte-01.md",
             "---\nid: lens-21-harness-p1\nsubstrate_status: cohesive_fragment\n"
             "parent: " + idx_rel + "\nsplit_axis: por-agente\n"
             "discriminator: p1\ntotal_parts: 2\n---\n\n# P1\n"),
            ("modeling/wave-6/lens-21-harness/parte-02.md",
             "---\nid: lens-21-harness-p2\nsubstrate_status: cohesive_fragment\n"
             "parent: " + idx_rel + "\nsplit_axis: por-agente\n"
             "discriminator: p2\ntotal_parts: 2\n---\n\n# P2\n"),
            ("modeling/wave-0/_comum-ar.md",
             "---\nid: comum-ar\n---\n\n# Arquivo comum (fixture)\n"),
            # o consumidor ancora NOS DOIS: um indice e um arquivo comum
            ("sdd/deliveries/_spec-ar.md",
             "---\nid: spec-ar\nmanual_edges:\n"
             "  - to: " + idx_rel + "\n    type: domain_ref\n"
             "  - to: modeling/wave-0/_comum-ar.md\n    type: domain_ref\n"
             "---\n\n# Spec AR (fixture)\n"),
            # (2) nome fora do roster: slug traduzido + onda errada
            ("modeling/wave-5/lens-05-experiencia.md",
             "---\nid: lens-05-experiencia\n---\n\n# Slug divergente\n"),
            ("modeling/wave-5/lens-13-orchestration.md",
             "---\nid: lens-13-orchestration\n---\n\n# Onda divergente\n"),
            # CONTRAPROVA do (2): o nome canonico
            ("modeling/wave-2/lens-01-domain.md",
             "---\nid: lens-01-domain-ar\n---\n\n# Nome canonico\n"),
        ):
            caminho = os.path.join(brain_root, rel)
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
            _write(caminho, corpo)

        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        edges = _read_file(os.path.join(brain_root, "_graph", "edges.yaml"))

        import re as _re
        blocos = _re.split(r"(?m)^  - id: edge-", edges)[1:]
        para_indice = [b for b in blocos if idx_rel in b.split("type:")[0]]
        para_comum = [b for b in blocos if "_comum-ar.md" in b.split("type:")[0]]

        if not para_indice:
            return False, "(ar) a aresta para o indice do conjunto nao nasceu."
        if not any("target_is_cohesive_index: true" in b for b in para_indice):
            return False, ("(ar) a aresta aponta para um INDICE de conjunto "
                           "coeso e a projecao nao diz isso. O consumidor "
                           "resolve, le o arquivo, e encontra um sumario com "
                           "links no lugar da modelagem — sem erro, sem aviso, "
                           "e a spec sai mais pobre sem nada registrar por que.")
        if not any("target_total_parts: 2" in b for b in para_indice):
            return False, ("(ar) `target_total_parts` ausente ou errado — sem "
                           "ele o consumidor sabe que precisa do conjunto e "
                           "nao sabe se leu o conjunto INTEIRO.")
        # CONTRAPROVA: arquivo comum nao ganha os campos
        if not para_comum:
            return False, "(ar) a aresta para o arquivo comum nao nasceu."
        if any("target_is_cohesive_index" in b for b in para_comum):
            return False, ("(ar) CONTRAPROVA falhou: aresta para arquivo COMUM "
                           "recebeu `target_is_cohesive_index`. Marcar todas "
                           "as arestas destroi o sinal — o campo so informa "
                           "porque e raro.")

        # --- (2) o nome de lente confrontado com o roster ---
        avisos = "\n".join(
            w.get("warning", "")
            for w in ((rep.get("gate") or {}).get("frontmatter_warnings") or []))
        if "experiencia" not in avisos or "lens_filename_off_roster" not in avisos:
            return False, ("(ar) slug divergente (`lens-05-experiencia`) passou "
                           "calado. O motor so extraia o NUMERO do nome, e o "
                           "numero estava certo — mas `anchor_to: "
                           "[lens-05-experience]`, que e a forma que as specs "
                           "escrevem, nao casa o arquivo, e a aresta quebrada "
                           "aponta a culpa para quem ancorou certo.")
        if "Onda 6 e esta gravada na Onda 5" not in avisos:
            return False, ("(ar) lente 13 gravada na Onda 5 passou calada — ela "
                           "conta para o fecho da onda errada e some do fecho "
                           "da certa.")
        # CONTRAPROVA: o nome canonico e silencioso
        if "lens-01-domain.md" in avisos and "off_roster" in avisos:
            linhas_01 = [w for w in ((rep.get("gate") or {}).get("frontmatter_warnings") or [])
                         if "lens-01-domain" in (w.get("path") or "")
                         and "off_roster" in (w.get("warning") or "")]
            if linhas_01:
                return False, ("(ar) CONTRAPROVA falhou: o nome CANONICO "
                               "`wave-2/lens-01-domain.md` foi acusado. Um "
                               "detector que acusa o certo e pior que nenhum.")
        return True, ("(ar) a projecao distingue ancorar no CONTEUDO de ancorar "
                      "no INDICE (com o arquivo comum calado), e o nome do "
                      "arquivo de lente e confrontado com o roster nas duas "
                      "formas — slug e onda —, com o nome canonico silencioso.")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_finding_channel(scenario):
    """Grupo (aq) — v1.98.0: o canal de achados tem VOLTA, e o estado VIAJA.

    Tres defeitos compostos, e a ordem em que eles se resolvem importa: sem o
    ESCRITOR (`closes_findings`), corrigir so o TRANSPORTE faria todo achado ja
    resolvido — **19% do inventario medido** — disparar `finding_unabsorbed` e
    escalar para `high` na revisao seguinte.

      1. `closes_findings[]` materializa `finding_closed_by` (o caminho de
         volta que nao existia — as tres unicas provas de fechamento de um
         projeto eram PROSA escrita a mao).
      2. A metadata DECLARADA pelo tipo viaja na projecao (`finding_state` no
         `edges.yaml`) — o consumidor le a projecao, e ela carregava so
         `{track, branch_slug}`.
      3. `finding_ref` COMPOE a identidade: duas devolucoes ao mesmo alvo nao
         colapsam mais numa aresta so.

    CONTRAPROVAS: um artefato SEM `closes_findings` nao produz aresta de volta;
    e duas devolucoes ao mesmo alvo com o MESMO `finding_ref` continuam
    colapsando (a identidade nao virou "tudo distinto").
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-aq-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)

        alvo_rel = "modeling/wave-0/_alvo-aq.md"
        rev_rel = "reviews/wave-0/_review-aq.md"
        for rel, corpo in (
            (alvo_rel, "---\nid: alvo-aq\n"
                       "closes_findings:\n"
                       f"  - review: {rev_rel}\n"
                       "    finding_ref: finding-001\n"
                       "    rationale: fechado por este artefato\n"
                       "---\n\n# Alvo AQ (fixture)\n"),
            ("modeling/wave-0/_mudo-aq.md",
             "---\nid: mudo-aq\n---\n\n# Mudo AQ (fixture)\n"),
            (rev_rel, "---\nid: review-aq\n"
                      "findings_returned:\n"
                      f"  - to: {alvo_rel}\n    finding_ref: finding-001\n"
                      "    finding_state: absorvido\n"
                      f"  - to: {alvo_rel}\n    finding_ref: finding-002\n"
                      "    finding_state: aberto\n"
                      f"  - to: {alvo_rel}\n    finding_ref: finding-002\n"
                      "    finding_state: aberto\n"
                      "---\n\n# Review AQ (fixture)\n"),
        ):
            caminho = os.path.join(brain_root, rel)
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
            _write(caminho, corpo)

        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        edges = _read_file(os.path.join(brain_root, "_graph", "edges.yaml"))

        # 1. o caminho de VOLTA existe
        if "finding_closed_by" not in edges:
            return False, ("(aq) `closes_findings[]` nao materializou "
                           "`finding_closed_by` — o artefato produtor continua "
                           "sem poder declarar o que fechou, e a unica prova de "
                           "fechamento segue sendo prosa escrita a mao.")

        # 2. a metadata DECLARADA pelo tipo viaja na PROJECAO
        if "finding_state:" not in edges:
            return False, ("(aq) `finding_state` nao viajou na projecao — o "
                           "consumidor le o `edges.yaml`, e ele carregava so "
                           "`{track, branch_slug}`: o revisor lia None em todos "
                           "e concluia que nenhum achado estava aberto.")
        if "finding_ref:" not in edges:
            return False, "(aq) `finding_ref` nao viajou na projecao."

        # 3. `finding_ref` COMPOE a identidade: 001 e 002 nao colapsam
        import re as _re
        devolucoes = [b for b in _re.split(r"(?m)^  - id: edge-", edges)[1:]
                      if "finding_returned_to" in b and "_review-aq.md" in b]
        refs = set()
        for b in devolucoes:
            m = _re.search(r"finding_ref: (\S+)", b)
            if m:
                refs.add(m.group(1))
        if len(devolucoes) < 2 or refs != {"finding-001", "finding-002"}:
            return False, ("(aq) as duas devolucoes ao MESMO alvo colapsaram: "
                           f"{len(devolucoes)} aresta(s), refs={sorted(refs)}. "
                           "A mistura de estados que isso produz e pior que a "
                           "perda — o revisor le `absorvido` para um achado "
                           "`aberto` e o detector de reincidencia nunca ve a "
                           "segunda volta.")
        # CONTRAPROVA: o par IDENTICO (mesmo alvo, mesmo finding_ref) colapsa
        if len(devolucoes) != 2:
            return False, ("(aq) CONTRAPROVA falhou: as duas entradas "
                           "IDENTICAS (mesmo alvo, mesmo `finding-002`) "
                           f"produziram {len(devolucoes)} arestas — a "
                           "identidade virou 'tudo distinto' e o dedup morreu.")
        # CONTRAPROVA: artefato SEM closes_findings nao produz aresta de volta
        if "_mudo-aq.md" in edges.split("finding_closed_by")[0][-400:]:
            return False, ("(aq) CONTRAPROVA falhou: um artefato sem "
                           "`closes_findings` apareceu como origem de "
                           "`finding_closed_by`.")
        return True, ("(aq) `closes_findings[]` materializa o caminho de volta, "
                      "a metadata DECLARADA pelo tipo viaja na projecao, e duas "
                      "devolucoes ao mesmo alvo deixam de colapsar — com o par "
                      "identico ainda dedupando (contraprova).")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_false_positive_killers(scenario):
    """Grupo (ap) — v1.95.0: os quatro matadores de falso positivo permanente.

    Todos os quatro tinham a mesma assinatura: o detector rodava, passava, e
    media outra coisa. Cada sub-teste vem com a contraprova que impede a
    correcao de virar "detector desligado".

      1. `root_agents_md_stale` compara o DIRETORIO, nao o slug do topico.
         CONTRAPROVA: tema de fato ausente do mapa continua sendo acusado.
      2. `incremental.missing` nao conta o `core/` como desaparecido.
         CONTRAPROVA: arquivo que some DE VERDADE ainda e contado.
      3. `manual_edges` com `type` fora do catalogo AVISA (com sugestao).
         CONTRAPROVA: `type` valido nao gera aviso nenhum.
      4. `.refresh-backup/` fica fora do roster, sem depender do `.coreignore`.
         CONTRAPROVA: um `.md` irmao, fora do backup, continua no roster.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-ap-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        repo_root = os.path.dirname(brain_root)

        # --- fixture: mapa raiz citando os temas por DIRETORIO (kebab) ---
        temas_dir = sorted({d for d in os.listdir(os.path.join(repo_root, "core"))
                            if os.path.isdir(os.path.join(repo_root, "core", d))})
        linhas = "\n".join(f"- `core/{d}/`" for d in temas_dir)
        _write(os.path.join(repo_root, "AGENTS.md"),
               "# Mapa raiz (fixture ap)\n\n" + linhas + "\n")

        # --- fixture v1.110.0: o `.md` que vive DIRETAMENTE sob `core/`.
        #
        # Este arquivo e o motivo de o defeito ter sobrevivido a v1.95.0: a
        # fixture montava `temas_dir` filtrando por `isdir`, entao nenhum
        # arquivo de dois segmentos jamais chegou ao laco. `render_init.py`
        # semeia exatamente este arquivo em TODO `/init` — a fixture agora
        # reproduz o projeto real, e nao uma versao dele sem a convencao.
        _write(os.path.join(repo_root, "core", "README.md"),
               "# Convencao da pasta `core/` (fixture ap)\n\n"
               "Verdade empirica complementar ao Brain.\n")

        # --- fixture: snapshot de refresh DENTRO de core/ (v1.94.0 manda criar)
        tema0 = temas_dir[0]
        bkp = os.path.join(repo_root, "core", tema0, ".refresh-backup",
                           "run-fixture-ap")
        os.makedirs(bkp, exist_ok=True)
        _write(os.path.join(bkp, "copia.md"),
               "---\ncore_artifact_id: cd-copia\n"
               f"canonical_topic: {tema0}\ncore_kind: freeform\n"
               "pointed_from_briefing: false\n---\n\n# Copia (fixture ap)\n")
        # irmao FORA do backup — a contraprova de escopo
        _write(os.path.join(repo_root, "core", tema0, "_irmao-ap.md"),
               "---\ncore_artifact_id: cd-irmao-ap\n"
               f"canonical_topic: {tema0}\ncore_kind: freeform\n"
               "pointed_from_briefing: false\n---\n\n# Irmao (fixture ap)\n")

        # --- fixture: manual_edges com type invalido e type valido ---
        alvo = os.path.join(brain_root, "modeling", "wave-0")
        os.makedirs(alvo, exist_ok=True)
        _write(os.path.join(alvo, "_alvo-ap.md"),
               "---\nid: alvo-ap\n---\n\n# Alvo (fixture ap)\n")
        _write(os.path.join(alvo, "_alvo-ap2.md"),
               "---\nid: alvo-ap2\n---\n\n# Alvo 2 (fixture ap — alias)\n")
        # v1.159.0 — `references` deixou de ser o exemplo de tipo
        # desconhecido: virou ALIAS DECLARADO (-> `source`), porque ~97 pontos
        # da prosa canonica o instruiam e toda aresta era descartada. O tipo
        # genuinamente desconhecido do probe passa a ser `refs_typo`, e o
        # alias ganha assercao propria (emite `source`, zero warning).
        _write(os.path.join(alvo, "_origem-ap.md"),
               "---\nid: origem-ap\nmanual_edges:\n"
               "  - to: modeling/wave-0/_alvo-ap.md\n"
               "    type: refs_typo\n    rationale: fixture\n"
               "  - to: modeling/wave-0/_alvo-ap.md\n"
               "    type: depends_on\n    rationale: fixture valida\n"
               "  - to: modeling/wave-0/_alvo-ap2.md\n"
               "    type: references\n    rationale: fixture alias\n"
               "---\n\n# Origem (fixture ap)\n")

        _touch_all(brain_root)
        rep1, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        warns = (rep1.get("gate") or {}).get("frontmatter_warnings", [])
        textos = [w["warning"] for w in warns]
        idx = _read_file(os.path.join(brain_root, "_graph", "index.yaml"))
        roster = _extract_block(idx, "core_index")

        # 1. o mapa raiz cita TODOS os temas por diretorio -> silencio
        #
        # Duas causas distintas caem nesta mesma asserção, e a mensagem as
        # separa porque o reparo de cada uma e diferente:
        #   - slug-vs-diretorio (v1.95.0): o tema existe e e cobrado pelo nome
        #     errado;
        #   - arquivo-vs-diretorio (v1.110.0): o "tema" cobrado nao e um tema —
        #     e um `.md` de dois segmentos, como o `core/README.md` que o
        #     `/init` semeia. Cobrar `core/README.md/` do mapa raiz e exigir
        #     um diretorio que nao existe.
        if any("root_agents_md_stale: tema" in w for w in textos):
            acusado = next(w for w in textos
                           if "root_agents_md_stale: tema" in w)
            causa = ("arquivo-vs-diretorio: um `.md` DIRETO sob `core/` virou "
                     "tema (guard `>= 2` em vez de `>= 3`)"
                     if "README.md" in acusado
                     else "slug-vs-diretorio: a comparacao voltou ao slug")
            return False, ("(ap) `root_agents_md_stale` acusou tema presente — "
                           + causa + ": " + acusado[:160])

        # 3. type fora do catalogo AVISA; type valido nao; ALIAS emite.
        if not any("manual_edge_type_unknown" in w for w in textos):
            return False, ("(ap) `manual_edges` com `type: refs_typo` sumiu em "
                           "silencio — o descarte que custou 81% das arestas "
                           "declaradas num projeto real.")
        if sum("manual_edge_type_unknown" in w for w in textos) != 1:
            return False, ("(ap) CONTRAPROVA falhou: o `type` VALIDO (ou o "
                           "ALIAS declarado) tambem gerou aviso — o detector "
                           "deixou de discriminar.")
        # v1.159.0 — o alias `references` -> `source` EMITE (sem warning): a
        # aresta com target_section `#s` existe como `source` no edges.yaml.
        _eg_ap = _read_file(os.path.join(brain_root, "_graph", "edges.yaml"))
        _blk_ap = _edge_block(_eg_ap, "modeling/wave-0/_origem-ap.md",
                              "modeling/wave-0/_alvo-ap2.md")
        if _blk_ap is None or _blk_ap.get("type") != "source":
            return False, ("(ap) v1.159.0 — o alias `references`->`source` "
                           "nao emitiu (achado: %s). ~97 instrucoes de prosa "
                           "dependem dele." % (None if _blk_ap is None
                                               else _blk_ap.get("type")))

        # 4. a EXCLUSAO, testada onde ela de fato atua.
        #
        # Nota de escopo honesta: o roster nunca esteve exposto por este
        # caminho — `glob(**)` do Python nao entra em diretorio oculto, entao
        # `.refresh-backup/` ja ficava de fora dele. A exposicao real e a
        # GUARDA DE ESCRITA (a "metade que importa" do `.coreignore`, v1.90.0):
        # o hook injeta cabecalho canonico em `.md` sob `core/`, e escrever no
        # snapshot CORROMPE a copia cuja integridade byte a byte e o proposito.
        # Junto vai o defeito do matcher: padrao com barra so era comparado
        # contra `parts[0]`, entao `vendor/` nao excluia `core/{tema}/vendor/`.
        if not coreignore_matches(
                "core/tema/.refresh-backup/run-1/copia.md", []):
            return False, ("(ap) `.refresh-backup/` nao e excluido sem "
                           "`.coreignore` — o snapshot fica exposto a injecao "
                           "de cabecalho, que corrompe a copia de seguranca.")
        if coreignore_matches("core/tema/_irmao.md", []):
            return False, ("(ap) CONTRAPROVA falhou: um `.md` FORA do backup "
                           "foi excluido — a exclusao vazou de escopo.")
        if not coreignore_matches("core/tema/vendor/lib.md", ["vendor/"]):
            return False, ("(ap) padrao `vendor/` nao casa "
                           "`core/tema/vendor/` — o matcher segue comparando "
                           "so o primeiro nivel, e a tentativa de conserto "
                           "pela intuicao continua sem efeito e sem aviso.")
        if coreignore_matches("core/tema/vendorizado.md", ["vendor/"]):
            return False, ("(ap) CONTRAPROVA falhou: `vendor/` casou "
                           "`vendorizado.md` — o padrao virou prefixo solto.")
        if "_irmao-ap.md" not in roster:
            return False, ("(ap) CONTRAPROVA falhou: um `.md` irmao sumiu do "
                           "roster.")

        # 2. `missing` nao conta o core/ (rodada 2, sem mudar nada)
        _touch_all(brain_root)
        rep2, _g2, _a2 = rebuild(brain_root, apply=True, self_check=False)
        faltando = (rep2.get("incremental") or {}).get("missing")
        if faltando:
            return False, ("(ap) `incremental.missing` = " + str(faltando)
                           + " numa rodada que nao removeu nada — o contador "
                             "que existe para detectar desaparecimento segue "
                             "saturado no tamanho do `core/`.")

        # 1-CONTRAPROVA: tema de fato ausente do mapa VOLTA a ser acusado
        _write(os.path.join(repo_root, "AGENTS.md"),
               "# Mapa raiz (fixture ap, mutilado)\n\n"
               + "\n".join(f"- `core/{d}/`" for d in temas_dir[1:]) + "\n")
        # 2-CONTRAPROVA: um arquivo do Brain some DE VERDADE
        os.remove(os.path.join(alvo, "_alvo-ap.md"))
        _touch_all(brain_root)
        rep3, _g3, _a3 = rebuild(brain_root, apply=True, self_check=False)
        textos3 = [w["warning"] for w in
                   (rep3.get("gate") or {}).get("frontmatter_warnings", [])]
        if not any("root_agents_md_stale: tema" in w for w in textos3):
            return False, ("(ap) CONTRAPROVA falhou: tema REALMENTE ausente do "
                           "mapa raiz nao foi acusado — o detector virou "
                           "silencio em vez de virar correto.")
        if not (rep3.get("incremental") or {}).get("missing"):
            return False, ("(ap) CONTRAPROVA falhou: arquivo REMOVIDO nao "
                           "entrou em `missing` — o contador parou de contar.")

        # severidade: todo aviso sai anotado e ordenado por gravidade
        w3 = (rep3.get("gate") or {}).get("frontmatter_warnings", [])
        if any(not w.get("severity") for w in w3):
            return False, ("(ap) aviso sem `severity` no retorno — defeito "
                           "estrutural e informativo continuam com o mesmo "
                           "peso visual.")
        ordem = [_SEV_ORDER.get(w.get("severity"), 1) for w in w3]
        if ordem != sorted(ordem):
            return False, "(ap) `frontmatter_warnings` nao veio ordenado por severidade."

        return True, ("(ap) mapa raiz compara DIRETORIO (e acusa o tema de fato "
                      "ausente); `missing` deixa de contar o `core/` (e conta o "
                      "arquivo removido); `manual_edges` com type invalido "
                      "avisa e o valido nao; `.refresh-backup/` sai do roster "
                      "sem levar o irmao; avisos saem com severidade e "
                      "ordenados.")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_silenced_open_p0(scenario):
    """Grupo (ao) — v1.94.0: o silenciador que suprime SINAL, nao ruido.

    O silenciador de alerta de canonizacao existe para um caso legitimo: o tema
    e pre-canonical POR DECISAO, e o aviso de idade e ruido. Mas ele silencia o
    aviso INTEIRO — inclusive quando o artefato carrega uma medida CRITICA em
    aberto. As duas afirmacoes sao contraditorias.

    Quatro sub-testes, tres deles contraprovas — sem elas o grupo passaria com
    um detector pegajoso ou com um que ignorasse `state`/`priority`:
      1. silenciado + P0 `open`            -> ACUSA
      2. silenciado + P0 `propagated`      -> silencio (o estado discrimina)
      3. silenciado + P1 `open`            -> silencio (a prioridade discrimina)
      4. NAO silenciado + P0 `open`        -> silencio (o silenciador e que e o
                                              agravante; P0 aberta sozinha e
                                              trabalho normal, nao anomalia)
    """
    import shutil
    import tempfile

    def _run(silence, priority, state):
        tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-ao-")
        try:
            dst = os.path.join(tmp, "proj")
            shutil.copytree(scenario, dst)
            brain_root = resolve_brain_root(dst)
            repo_root = os.path.dirname(brain_root)
            alvo = os.path.join(repo_root, "core", "partner-discovery",
                                "_foresight-fixture.md")
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            _write(alvo,
                   "---\ncore_artifact_id: cd-fixture-ao\n"
                   "canonical_topic: partner-discovery\ncore_kind: freeform\n"
                   "pointed_from_briefing: false\n"
                   f"silence_canonization_alert: {'true' if silence else 'false'}\n"
                   "foresight_measures:\n"
                   "  - measure: \"a medida\"\n"
                   f"    priority: {priority}\n"
                   f"    state: {state}\n"
                   "    absorbed_by: null\n"
                   "---\n\n# Fixture (ao)\n")
            _touch_all(brain_root)
            rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
            return [w for w in (rep.get("gate") or {}).get(
                        "frontmatter_warnings", [])
                    if "silenced_with_open_p0" in w.get("warning", "")]
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    if not _run(True, "P0", "open"):
        return False, ("(ao) silenciador ativo com medida P0 em `open` nao "
                       "acusou — o silenciador continua suprimindo SINAL.")
    if _run(True, "P0", "propagated"):
        return False, ("(ao) CONTRAPROVA falhou: P0 ja `propagated` acusou. O "
                       "detector ignora `state` e trata toda P0 como aberta.")
    if _run(True, "P1", "open"):
        return False, ("(ao) CONTRAPROVA falhou: P1 aberta acusou. O detector "
                       "ignora `priority` e trata toda medida como critica.")
    if _run(False, "P0", "open"):
        return False, ("(ao) CONTRAPROVA falhou: P0 aberta SEM silenciador "
                       "acusou. P0 em aberto e trabalho normal — o achado e a "
                       "COMBINACAO, nao a medida.")
    return True, ("(ao) o silenciador com P0 em `open` e acusado, e as tres "
                  "contraprovas (estado, prioridade e ausencia do silenciador) "
                  "seguem caladas.")


def _self_test_dod_ac_anchors(scenario):
    """Grupo (an) — v1.93.0: as ancoras `#dod-*` e `#ac-*` RESOLVEM.

    O `qa-report-schema` cita `#dod-{id}` desde a v1.57.0 e conta
    `dod_items_covered`; nada tornava o id de bloco ancoravel. Uma ancora
    prometida e nao resolvivel e a forma mais silenciosa de rastreabilidade
    quebrada: ou ela vira `section_not_found`, ou o autor descobre que nao
    funciona e desiste de escreve-la — e ai **o grafo simplesmente nao tem a
    aresta**, e nada acusa a ausencia.

    Fixture: uma spec com ids de bloco `DOD-1`/`AC-1` no frontmatter e uma task
    que os ancora. Dois asserts + duas contraprovas:
      1. as duas ancoras resolvem (`valid`, nao `broken`);
      2. CONTRAPROVA — uma ancora `#dod-NAO-EXISTE` continua `broken`
         (sem isto, o teste passaria com um motor que aceitasse qualquer secao);
      3. CONTRAPROVA — o id `SLO-9`, que NAO e DoD, nao vira `#dod-SLO-9`.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-an-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            return False, "(an) brain root nao encontrado"
        spec_rel = os.path.join("sdd", "deliveries", "delivery-an",
                                "slice-spec.md")
        spec_abs = os.path.join(brain_root, spec_rel)
        os.makedirs(os.path.dirname(spec_abs), exist_ok=True)
        _write(spec_abs,
               "---\nid: slice-spec-delivery-an\nstatus: specified\n"
               "definition_of_done:\n"
               "  - id: \"DOD-1\"\n    statement: \"o gate fecha verde\"\n"
               "    qa_verifiable: true\n    verifiable_at: implementation\n"
               "acceptance_criteria:\n"
               "  - criterion_id: \"C1\"\n    description: \"a propriedade vale\"\n"
               "slos:\n  - id: \"LD-6\"\n    target: \"p99 < 300ms\"\n"
               "  # comentario com um exemplo: criterion_id: \"FANTASMA-1\"\n"
               "operational_limits:\n  - id: \"NOTE-7\"\n    note: \"id neutro\"\n"
               "---\n\n# Slice Spec AN (fixture)\n")
        tsk = os.path.join(brain_root, "sdd", "tasks", "task-an.md")
        os.makedirs(os.path.dirname(tsk), exist_ok=True)
        # v1.97.0 — o fixture usa o FLUXO NORMAL (`spec_anchors`), nao
        # `manual_edges` escritos a mao. A versao anterior deste grupo provava
        # que o CONSUMIDOR resolvia um slug num mundo onde o PRODUTOR nao
        # existia: ele ficava verde para sempre e nao podia ficar vermelho por
        # nenhuma quantidade de uso real. **Quando o fixture precisa escrever a
        # mao o artefato cuja producao e a propriedade sob teste, o self-test
        # mudou de assunto.**
        _write(tsk,
               "---\nid: task-an\nstatus: done\n"
               "spec_ref: slice-spec-delivery-an\n"
               "spec_anchors:\n"
               "  definition_of_done:\n    - DOD-1\n"
               "  acceptance_criteria:\n    - C1\n"
               "  slos:\n    - LD-6\n"
               "manual_edges:\n"
               f"  - to: {spec_rel}#dod-NAO-EXISTE\n    type: covers\n"
               f"  - to: {spec_rel}#dod-NOTE-7\n    type: covers\n"
               f"  - to: {spec_rel}#ac-FANTASMA-1\n    type: covers\n"
               "---\n\n# Task AN (fixture)\n")
        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        edges = _read_file(os.path.join(brain_root, "_graph", "edges.yaml"))
        # status POR ARESTA, lido do registro: a secao-alvo e o `status` vivem
        # no mesmo bloco `- id: edge-...`.
        estado = {}
        for bloco in re.split(r"(?m)^  - id: edge-", edges)[1:]:
            m = re.search(r'target_section: "#([^"]+)"', bloco)
            s = re.search(r"(?m)^    status: (\w+)", bloco)
            if m and s:
                estado[m.group(1)] = s.group(1)
        # as tres familias resolvem — e as tres nasceram do FLUXO NORMAL
        for bom in ("dod-1", "ac-c1", "slo-ld-6"):
            if estado.get(bom) != "valid":
                return False, (f"(an) a ancora `#{bom}` ficou "
                               f"`{estado.get(bom)}` em vez de `valid` — o id de "
                               "bloco nao foi indexado, e a rastreabilidade que o "
                               "qa-report CONTA nao existe no grafo.")
        if estado.get("dod-nao-existe") == "valid":
            return False, ("(an) CONTRAPROVA falhou: `#dod-NAO-EXISTE` resolveu. "
                           "O motor passou a aceitar qualquer ancora `dod-*`.")
        if estado.get("ac-fantasma-1") == "valid":
            return False, ("(an) CONTRAPROVA falhou: um `criterion_id` escrito "
                           "dentro de COMENTARIO YAML virou ancora indexada — "
                           "a documentacao do defeito materializaria o defeito.")
        if estado.get("dod-note-7") == "valid":
            return False, ("(an) CONTRAPROVA falhou: `#dod-NOTE-7` resolveu — um id "
                           "NEUTRO virou item de DoD. O indexador deixou de exigir "
                           "o prefixo e passou a carimbar qualquer id como DoD.")
        return True, ("(an) as tres familias (`#dod-*`, `#ac-*`, `#slo-*`) "
                      "nascem do FLUXO NORMAL — `spec_anchors`, nao "
                      "`manual_edges` a mao — com o prefixo derivado do CAMPO e "
                      "aplicado uma vez so; ancora inexistente, id neutro e "
                      "exemplo dentro de comentario continuam quebrando (tres "
                      "contraprovas).")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_terminal_status(branch_scenario):
    """Grupo (am) — v1.92.0: `superseded` fecha a delivery; `blocked` nao.

    Uma task pode terminar porque o trabalho dela **deixou de ser necessario**
    — a fatia mudou, outra task a absorveu, a premissa caiu. Sem terminal para
    isso, ela ficava `blocked` PARA SEMPRE, e `blocked` significa "parou e
    precisa de acao": exatamente o oposto do que aconteceu. Uma delivery
    inteira ficava eternamente nao-implementada por causa de uma task que
    ninguem deveria retomar.

    Tres sub-testes na MESMA fixture, com o mesmo numero de tasks:
      1. task `superseded` ao lado de `done` -> a delivery CONTA;
      2. CONTRAPROVA — a mesma task em `blocked` -> a delivery NAO conta
         (sem isto, o teste passaria com um motor que contasse qualquer status);
      3. CONTRAPROVA — a mesma task em `pending` -> tambem nao conta
         (refuta "qualquer status != done virou terminal").
    """
    import shutil
    import tempfile

    def _run(status_da_segunda):
        tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-am-")
        try:
            dst = os.path.join(tmp, "proj")
            shutil.copytree(branch_scenario, dst)
            brain_root = resolve_brain_root(dst)
            if not brain_root:
                return None
            _set_active_track(brain_root, "branch", "checkout")
            base = os.path.join(brain_root, "sdd", "branches", "001-checkout",
                                "tasks", "delivery-201")
            os.makedirs(base, exist_ok=True)
            _write(os.path.join(base, "task-p.md"),
                   "---\nid: task-p\nstatus: done\n---\n\n"
                   "# Task P (delivery-201, fixture am)\n")
            extra = ""
            if status_da_segunda == "superseded":
                extra = ("superseded_by: task-p\n"
                         "superseded_reason: absorbed_by_sibling\n")
            elif status_da_segunda == "blocked":
                extra = "blocked_reason: other\n"
            _write(os.path.join(base, "task-q.md"),
                   f"---\nid: task-q\nstatus: {status_da_segunda}\n{extra}---\n\n"
                   "# Task Q (delivery-201, fixture am)\n")
            _touch_all(brain_root)
            rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
            return rep["sdd_progress_derived"]["deliveries_implemented"]
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    base = _run("pending")
    if base is None:
        return False, "(am) brain root nao encontrado no sub-cenario"
    sup = _run("superseded")
    blo = _run("blocked")
    if sup != base + 1:
        return False, ("(am) `superseded` nao fechou a delivery: com `pending` "
                       f"o contador deu {base}, com `superseded` deu {sup} "
                       "(esperado +1). O terminal existe no schema e nao no "
                       "motor — as duas metades precisam da MESMA release.")
    if blo != base:
        return False, ("(am) CONTRAPROVA falhou: `blocked` fechou a delivery "
                       f"({blo} vs {base} com `pending`) — o motor passou a "
                       "aceitar qualquer status como terminal.")
    return True, ("(am) `superseded` fecha a delivery como `done`, e `blocked` "
                  "e `pending` continuam nao fechando (duas contraprovas).")


def _self_test_substrate_ceiling(scenario):
    """Grupo (al) — v1.91.0: o aviso preventivo de teto DISCRIMINA duas faixas.

    Cinco sub-testes. As duas contraprovas sao o que impede o grupo de passar
    com um detector pegajoso (que avisasse sempre) ou com um detector de faixa
    unica (que tratasse `append_only` como substrato comum):

      1. arquivo pequeno    -> silencio                      (CONTRAPROVA 1)
      2. 82% sem `growth`   -> avisa, e recomenda PARTE IRMA
      3. 70% sem `growth`   -> silencio                      (CONTRAPROVA 2:
         prova que a faixa de 70% e exclusiva do append-only)
      4. 70% COM `growth: append_only` e sem `iteration_log_path`
                            -> avisa, e manda EXTERNALIZAR
      5. o mesmo, com `iteration_log_path` declarado
                            -> avisa, e manda ROTACIONAR (prova que o campo
                               tem leitor que discrimina, e nao so declaracao)
    """
    import shutil
    import tempfile

    rel_fixture = os.path.join("modeling", "wave-0", "_ceiling-fixture.md")

    def _run(fm_extra, nbytes):
        tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-al-")
        try:
            dst = os.path.join(tmp, "proj")
            shutil.copytree(scenario, dst)
            brain_root = resolve_brain_root(dst)
            cab = "---\nid: ceiling-fixture\n" + fm_extra + "---\n\n# Fixture (al)\n\n"
            falta = max(0, nbytes - len(cab))
            corpo = ("x" * 79 + "\n") * (falta // 80) + "x" * (falta % 80)
            alvo = os.path.join(brain_root, rel_fixture)
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            _write(alvo, cab + corpo)
            _touch_all(brain_root)
            rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
            return [w for w in (rep.get("gate") or {}).get(
                        "frontmatter_warnings", [])
                    if "substrate_ceiling_approaching" in w.get("warning", "")
                    and w.get("path", "").endswith("_ceiling-fixture.md")]
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    # 1. CONTRAPROVA — arquivo pequeno nao acusa nada
    if _run("", 2_000):
        return False, ("(al) CONTRAPROVA falhou: arquivo de 2 kB acusou "
                       "aproximacao do teto — o detector e pegajoso.")

    # 2. 82% do teto, substrato comum
    w2 = _run("", 41_000)
    if not w2:
        return False, "(al) 41 kB (82% do teto) nao gerou aviso nenhum."
    if "parte irma" not in w2[0]["warning"]:
        return False, ("(al) o aviso de substrato comum nao oferece a PARTE "
                       "IRMA como remediacao preferencial: "
                       + w2[0]["warning"][:160])

    # 3. CONTRAPROVA — 70% sem `growth` fica calado (as faixas sao distintas)
    if _run("", 35_000):
        return False, ("(al) CONTRAPROVA falhou: 35 kB (70%) SEM "
                       "`growth: append_only` acusou — a faixa de 70% vazou "
                       "para o substrato comum e o detector tem faixa unica.")

    # 4. mesma massa, com `growth: append_only` e sem log externalizado
    w4 = _run("growth: append_only\n", 35_000)
    if not w4:
        return False, ("(al) `growth: append_only` a 70% do teto nao avisou — "
                       "o campo nao tem leitor.")
    if "iteration_log_path" not in w4[0]["warning"]:
        return False, ("(al) o aviso do append-only nao manda externalizar via "
                       "`iteration_log_path`: " + w4[0]["warning"][:160])

    # 5. com o log ja externalizado, a cura muda de externalizar para rotacionar
    w5 = _run("growth: append_only\niteration_log_path: briefing/iteration-log\n",
              35_000)
    if not w5:
        return False, "(al) append-only com log declarado deixou de avisar."
    if "rotacione" not in w5[0]["warning"]:
        return False, ("(al) `iteration_log_path` declarado nao mudou a cura "
                       "para ROTACIONAR — o campo esta sem leitor que o "
                       "discrimine: " + w5[0]["warning"][:160])
    return True, ("(al) o teto avisa antes de estourar, em duas faixas "
                  "(80% comum / 70% append-only), recomendando parte irma no "
                  "primeiro caso e externalizacao ou rotacao no segundo.")


def _self_test_canonization_hygiene(scenario):
    """Grupo (ak) — v1.90.0: canonizacao parcial, `.coreignore` e `maintained_by`.

    Tres contraprovas, uma por item — sem elas o grupo passaria com detectores
    pegajosos ou desligados:
      - tema INTEIRAMENTE canonizado nao acusa `partial_canonization`;
      - artefato FORA do `.coreignore` continua entrando no roster;
      - tema COM capacidade escritora nao e marcado `manual`.
    """
    import shutil
    import tempfile

    def _run(mutate):
        tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-ch-")
        try:
            dst = os.path.join(tmp, "proj")
            shutil.copytree(scenario, dst)
            brain_root = resolve_brain_root(dst)
            repo_root = os.path.dirname(brain_root)
            mutate(repo_root)
            _touch_all(brain_root)
            rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
            idx = _read_file(os.path.join(brain_root, "_graph", "index.yaml"))
            warns = [w["warning"] for w in (rep.get("gate") or {}).get(
                "frontmatter_warnings", [])]
            return warns, _extract_block(idx, "core_index")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def _nop(repo_root):
        pass

    def _cresce_tema(repo_root):
        _write(os.path.join(repo_root, "core", "partner-discovery", "_novo.md"),
               "---\ncore_artifact_id: cd-partner-discovery-novo\n"
               "canonical_topic: partner-discovery\ncore_kind: freeform\n"
               "pointed_from_briefing: false\n---\n\n# Novo (fixture ak)\n")

    def _vendoriza(repo_root):
        vd = os.path.join(repo_root, "core", "vendor-lib")
        os.makedirs(vd, exist_ok=True)
        _write(os.path.join(vd, "README.md"),
               "# Dependencia vendorizada (fixture ak)\n\nSem header canonico.\n")

    def _vendoriza_e_ignora(repo_root):
        _vendoriza(repo_root)
        _write(os.path.join(repo_root, "core", ".coreignore"),
               "# fixture ak\nvendor-lib/\n")

    # CONTRAPROVA 1 — tema integro nao acusa
    warns, roster = _run(_nop)
    if any(w.startswith("partial_canonization") for w in warns):
        return False, ("(ak) CONTRAPROVA falhou: tema sem artefato pendente "
                       "acusado de canonizacao parcial")

    # o tema CRESCE depois de canonizado — o caso que acontece por default
    warns2, _ = _run(_cresce_tema)
    if not any(w.startswith("partial_canonization") for w in warns2):
        return False, ("(ak) tema canonizado que ganhou artefato novo nao foi "
                       "acusado — ele aparece como `canonized` enquanto uma "
                       "fracao dele e invisivel para a modelagem")

    # CONTRAPROVA 2 — sem `.coreignore`, o vendorizado ENTRA no roster
    _, roster_sem = _run(_vendoriza)
    if "core/vendor-lib/README.md" not in roster_sem:
        return False, ("(ak) CONTRAPROVA falhou: o artefato vendorizado nao "
                       "entrou no roster nem sem `.coreignore` — o teste do "
                       "`.coreignore` seria vacuo")
    # com `.coreignore`, SAI
    _, roster_com = _run(_vendoriza_e_ignora)
    if "core/vendor-lib/README.md" in roster_com:
        return False, ("(ak) `.coreignore` nao excluiu o artefato vendorizado "
                       "do roster")
    # ...e SO ele: o que NAO casa o padrao permanece. Sem este assert, um
    # `.coreignore` que excluisse tudo passaria — e esvaziar o roster e um
    # defeito pior que nao ter exclusao nenhuma.
    if "core/partner-discovery/_engine-decisions-log.md" not in roster_com:
        return False, ("(ak) `.coreignore` esvaziou o roster: artefato que NAO "
                       "casa o padrao foi excluido junto")

    # CONTRAPROVA 3 — `maintained_by` discrimina
    if "maintained_by: manual" not in roster_sem:
        return False, ("(ak) tema sem capacidade escritora nao foi marcado "
                       "`manual` — o indice prometeria uma reconciliacao que "
                       "nenhum comando sabe fazer")
    if _maintainer_of_topic("harness_design") != "/harness":
        return False, ("(ak) CONTRAPROVA falhou: tema COM capacidade tambem "
                       "sai `manual` — o campo nao discrimina")
    return True, "ak ok"


def _self_test_drift_content_floor(scenario):
    """Grupo (aj) — v1.89.0: o piso de conteudo DISCRIMINA.

    Um piso que so abaixa severidade e indistinguivel de desligar o detector.
    Este grupo prova as duas direcoes na MESMA fixture, com a mesma distancia de
    versao (o carimbo do artefato nao muda em nenhum dos dois casos):

      (1) secao ancorada INTACTA + briefing mais novo -> `info` (piso ativo);
      (2) secao ancorada REESCRITA                    -> severidade de versao
          preservada (piso NAO se aplica);
      (3) briefing mudou FORA da secao ancorada       -> `info` (o artefato
          espelha o que nao mudou).

    O (3) e o caso que separa este piso de um simples "ignore o mtime": exige o
    `semantic_drift` da v1.84.0, que so existe porque a fatia da secao e
    comparada em separado do arquivo.
    """
    import shutil
    import tempfile
    ANCHOR_FILE = "briefing/parts/04-monetization.md"
    CORE_ART = "core/partner-discovery/_engine-decisions-log.md"

    def _run(mutate):
        tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-df-")
        try:
            dst = os.path.join(tmp, "proj")
            shutil.copytree(scenario, dst)
            brain_root = resolve_brain_root(dst)
            _touch_all(brain_root)
            # rodada 1: estabelece a linha de base do sha da fatia
            rebuild(brain_root, apply=True, self_check=False)
            mutate(brain_root)
            rebuild(brain_root, apply=True, self_check=False)
            idx = _read_file(os.path.join(brain_root, "_graph", "index.yaml"))
            bloco = _extract_block(idx, "core_drift_index")
            m = re.search(r"(?ms)^\s*to: " + re.escape(CORE_ART)
                          + r"\n.*?drift_severity: (\w+)", bloco)
            return (m.group(1) if m else None), bloco
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def _nop(brain_root):
        pass

    def _muda_secao_ancorada(brain_root):
        p2 = os.path.join(brain_root, ANCHOR_FILE)
        txt = _read_file(p2)
        _write(p2, txt.replace("O slug desta secao e",
                               "REESCRITO pelo grupo (aj). O slug desta secao e"))
        os.utime(p2, (2_000_000_000, 2_000_000_000))

    def _muda_fora_da_secao(brain_root):
        p2 = os.path.join(brain_root, ANCHOR_FILE)
        txt = _read_file(p2)
        _write(p2, txt.replace(
            "Parte do briefing que carrega a ancora canonizada pelo artefato core/.",
            "Parte do briefing que carrega a ancora canonizada pelo artefato "
            "core/. Paragrafo acrescentado FORA da secao ancorada."))
        os.utime(p2, (2_000_000_000, 2_000_000_000))

    sev_intacta, bloco1 = _run(_nop)
    if sev_intacta != "info":
        return False, ("(aj) secao ancorada INTACTA deveria pisar em `info` — "
                       f"obtido `{sev_intacta}`. A escada de versao sozinha "
                       "escala sem que um byte tenha divergido:\n" + bloco1)

    sev_mudou, bloco2 = _run(_muda_secao_ancorada)
    if sev_mudou == "info":
        return False, ("(aj) CONTRAPROVA falhou: a secao ancorada FOI reescrita "
                       "e o piso silenciou mesmo assim — um piso que so abaixa "
                       "e indistinguivel de desligar o detector:\n" + bloco2)

    sev_fora, bloco3 = _run(_muda_fora_da_secao)
    if sev_fora != "info":
        return False, ("(aj) mudanca FORA da secao ancorada nao deveria "
                       f"escalar — obtido `{sev_fora}`. O artefato espelha a "
                       "secao, nao o arquivo:\n" + bloco3)
    return True, "aj ok"


def _self_test_root_agents_md(scenario):
    """Grupo (ag) — v1.85.0: o mapa raiz que se declara automatico.

    Contraprovas: (1) mapa em dia nao acusa nada; (2) numa sessao de BRANCH o
    detector nao roda (o mapa raiz e trunk-only; comparar ali fabricaria
    divergencia com temas de outra pista).
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-ag-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        repo_root = os.path.dirname(brain_root)
        # a fixture nao declara `plugin_version` (o detector corretamente
        # nao compara contra o que nao existe) — o cenario o fornece.
        mpath = os.path.join(brain_root, "metadata.yaml")
        _write(mpath, _read_file(mpath) + "\nplugin_version: 1.85.0\n")
        meta = parse_metadata(brain_root)
        pv = meta.get("plugin_version")
        bv = read_briefing_version_local(brain_root) or "0.0.0"
        if not pv:
            return False, "(ag) preparo falhou — plugin_version nao foi lido"

        def _write_root(plugin_v, briefing_v, temas):
            linhas = ["# Fixture — Projeto", "", "**Slug:** driftfix",
                      f"**Plugin:** dimmy-dev v{plugin_v}",
                      f"**Briefing atual:** v{briefing_v}", "",
                      "## Estrutura do Projeto", "", "```"]
            linhas += [f"core/{tm}/" for tm in temas]
            linhas += ["```", ""]
            _write(os.path.join(repo_root, "AGENTS.md"), "\n".join(linhas) + "\n")

        # v1.154.0 — o helper escrevia o mapa a partir do TOPICO e o
        # detector compara o DIRETORIO (a cura da v1.108.0). Coincidiam por
        # sorte: toda pasta da fixture tinha topic == dir, ate os temas
        # `devops`/`content` (topicos registrados `devops_architecture`/
        # `content_corpus`) entrarem e o mapa "em dia" nascer defasado. O
        # helper passa a escrever o que o detector le.
        temas_reais = sorted({e["path"].split("/")[1]
                              for e in build_core_index(repo_root)
                              if e.get("path", "").startswith("core/")})
        # CONTRAPROVA 1 — mapa em dia
        _write_root(pv, bv, temas_reais)
        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        stale = [w for w in (rep.get("gate") or {}).get(
            "frontmatter_warnings", [])
            if w["warning"].startswith("root_agents_md")]
        if stale:
            return False, ("(ag) CONTRAPROVA falhou: mapa raiz EM DIA acusado "
                           + str([w["warning"][:80] for w in stale]))
        # versao de plugin defasada + um tema fora da arvore
        _write_root("0.0.1", bv, temas_reais[:-1] if len(temas_reais) > 1
                    else [])
        rep2, _g2, _a2 = rebuild(brain_root, apply=True, self_check=False)
        got = [w["warning"] for w in (rep2.get("gate") or {}).get(
            "frontmatter_warnings", [])
            if w["warning"].startswith("root_agents_md_stale")]
        if not any("`**Plugin:**`" in g for g in got):
            return False, ("(ag) linha de versao do plugin defasada nao "
                           "acusada: " + str(got))
        if not any("tema(s) de `core/` ausente(s)" in g for g in got):
            return False, ("(ag) tema de core/ fora da arvore do mapa raiz nao "
                           "acusado: " + str(got))
        # CONTRAPROVA 2 — em sessao de BRANCH o detector nao roda
        _set_active_track(brain_root, "branch", "checkout")
        rep3, _g3, _a3 = rebuild(brain_root, apply=True, self_check=False)
        if any(w["warning"].startswith("root_agents_md")
               for w in (rep3.get("gate") or {}).get(
                   "frontmatter_warnings", [])):
            return False, ("(ag) CONTRAPROVA falhou: o detector rodou numa "
                           "sessao de branch — o mapa raiz e trunk-only")
        # ausencia do arquivo tem finding proprio
        _set_active_track(brain_root, "trunk")
        os.remove(os.path.join(repo_root, "AGENTS.md"))
        rep4, _g4, _a4 = rebuild(brain_root, apply=True, self_check=False)
        if not any(w["warning"].startswith("root_agents_md_missing")
                   for w in (rep4.get("gate") or {}).get(
                       "frontmatter_warnings", [])):
            return False, "(ag) mapa raiz AUSENTE passou em silencio"
        return True, "ag ok"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_cohesive_integrity(scenario):
    """Grupo (ah) — v1.85.0: integridade do conjunto coeso.

    CONTRAPROVA PRIMEIRO: um conjunto correto nao pode produzir achado nenhum
    (um detector pegajoso passaria em todas as mutacoes e seria inutil). Depois,
    cinco mutacoes INDEPENDENTES, uma por asserção.
    """
    import shutil
    import tempfile

    def _mk(brain_root, parts_decl, total, frag_specs):
        """Materializa indice + fragmentos. frag_specs: [(nome, mrtw, parent,
        banner_idx, banner_sisters)]."""
        gdir = os.path.join(brain_root, "briefing")
        idx = os.path.join(gdir, "guia.md")
        lines = ["---", "id: guia", "substrate_status: cohesive_index",
                 "split_axis: parts", f"total_parts: {total}", "parts:"]
        for p in parts_decl:
            lines.append(f"  - path: {p}")
        lines += ["---", "", "# Guia (indice, fixture)", ""]
        _write(idx, "\n".join(lines) + "\n")
        os.makedirs(os.path.join(gdir, "guia", "parts"), exist_ok=True)
        for name, mrtw, parent, b_idx, b_sis in frag_specs:
            fl = ["---", f"id: guia-{name}", "substrate_status: cohesive_fragment",
                  f"parent: {parent}", "split_axis: parts",
                  f"discriminator: {name}", "must_read_together_with:"]
            for s in mrtw:
                fl.append(f"  - {s}")
            fl += ["reading_contract: fragment_of_cohesive_set", "---", "",
                   "> **FRAGMENTO do conjunto coeso.**"]
            if b_idx is not None:
                fl.append(f"> - **Indice:** `{b_idx}`")
                fl.append("> - **Partes irmas:**")
                for s in b_sis:
                    fl.append(f">   - `{s}`")
            fl += ["", f"# Guia — {name} (fixture)", ""]
            _write(os.path.join(gdir, "guia", "parts", f"{name}.md"),
                   "\n".join(fl) + "\n")

    P1 = "briefing/guia/parts/um.md"
    P2 = "briefing/guia/parts/dois.md"
    IDX = "briefing/guia.md"

    def _run(mutate):
        tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-ci-")
        try:
            dst = os.path.join(tmp, "proj")
            shutil.copytree(scenario, dst)
            brain_root = resolve_brain_root(dst)
            parts, total, frags = mutate([P1, P2], 2, [
                ("um", [P2], IDX, IDX, [P2]),
                ("dois", [P1], IDX, IDX, [P1]),
            ])
            _mk(brain_root, parts, total, frags)
            _touch_all(brain_root)
            rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
            return [w for w in (rep.get("gate") or {}).get(
                "frontmatter_warnings", [])
                if w["warning"].startswith("cohesive_set_malformed")]
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    # CONTRAPROVA: conjunto integro nao acusa nada
    clean = _run(lambda p, tt, f: (p, tt, f))
    if clean:
        return False, ("(ah) CONTRAPROVA falhou: conjunto coeso CORRETO "
                       "acusado — detector pegajoso: "
                       + str([w["warning"][:70] for w in clean]))

    casos = [
        ("parts[] fantasma",
         lambda p, tt, f: (p + ["briefing/guia/parts/fantasma.md"], tt, f)),
        ("total_parts errado", lambda p, tt, f: (p, 3, f)),
        ("must_read_together_with errado",
         lambda p, tt, f: (p, tt, [("um", [], IDX, IDX, [P2]), f[1]])),
        ("parent apontando fora",
         lambda p, tt, f: (p, tt, [("um", [P2], "briefing/outro.md", IDX, [P2]),
                                   f[1]])),
        ("banner divergente",
         lambda p, tt, f: (p, tt, [("um", [P2], IDX, IDX,
                                    ["briefing/guia/parts/tres.md"]), f[1]])),
    ]
    for nome, mut in casos:
        got = _run(mut)
        if not got:
            return False, (f"(ah) `{nome}` nao produziu cohesive_set_malformed "
                           "— a asserção correspondente nao existe ou nao mede")
    # arquivo no diretorio do split e FORA de parts[] (o sentido disco->parts)
    def _orphan(p, tt, f):
        return p, tt, f + [("orfao", [P1, P2], IDX, IDX, [P1, P2])]
    got = _run(lambda p, tt, f: _orphan(p, tt, f))
    if not any("esta FORA de `parts[]`" in w["warning"] for w in got):
        return False, ("(ah) arquivo no diretorio do split e ausente de "
                       "`parts[]` passou em silencio — a asserção so olha um "
                       "dos dois sentidos")
    return True, "ah ok"


def _self_test_source_type_and_stamp(scenario):
    """Grupos (af)(ai) — v1.85.0: type descartado e carimbo dessincronizado.

    (af) `sources[].type` NAO e EdgeType (o vocabulario e `briefing|lens|...`),
         entao so o valor que COLIDE com o catalogo de EdgeTypes vira aviso —
         e a contraprova garante que o `type: briefing` dos templates continua
         calado, senao o aviso acusaria todo artefato conformante.
    (ai) `stamp_desync` exige DOIS sinais. Contraprova de clone fresco: mtime
         novo em tudo com conteudo intacto nao pode disparar.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-st2-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            return False, "brain root nao encontrado no sub-cenario (af)(ai)"
        tasks = os.path.join(brain_root, "sdd", "tasks")
        _write(os.path.join(tasks, "15-source-type.md"),
               "---\nid: task-source-type\nstatus: pending\nsources:\n"
               "  - path: briefing/briefing.md\n    type: data_ref\n"
               "  - path: modeling/wave-2/lens-01-domain.md\n"
               "    type: briefing\n"
               "  - path: sdd/tasks/task-a.md\n"
               "---\n\n# Source Type (fixture)\n")
        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        w1 = [w for w in (rep.get("gate") or {}).get("frontmatter_warnings", [])
              if w["warning"].startswith("source_type_discarded")]
        if not any(w["path"] == "sdd/tasks/15-source-type.md" for w in w1):
            return False, ("(af) `type: data_ref` em sources[] (um EdgeType) "
                           "foi descartado em silencio")
        if len(w1) != 1:
            return False, ("(af) CONTRAPROVA falhou: `type: briefing` (o "
                           "vocabulario canonico da chave, que os templates "
                           f"estampam) tambem foi acusado — {len(w1)} avisos")
        y = _read_file(os.path.join(brain_root, "_graph", "edges.yaml"))
        e = _edge_block(y, "sdd/tasks/15-source-type.md", "briefing/briefing.md")
        if not e or e.get("type") != "source":
            return False, "(af) a aresta deixou de ser materializada como source"

        # --- (ai) stamp_desync ---
        core_rel = "core/partner-discovery/_engine-decisions-log.md"
        core_abs = os.path.join(os.path.dirname(brain_root), core_rel)
        if not os.path.exists(core_abs):
            return False, "(ai) fixture sem artefato core/ canonizado"
        # CONTRAPROVA 1 (clone fresco): mtime de TODOS novo, conteudo intacto
        os.utime(core_abs, (2_100_000_000, 2_100_000_000))
        rep_c, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        if any(w["warning"].startswith("stamp_desync")
               for w in (rep_c.get("gate") or {}).get(
                   "frontmatter_warnings", [])):
            return False, ("(ai) CONTRAPROVA falhou: mtime novo com conteudo "
                           "INTACTO disparou — todo clone/checkout fresco "
                           "acusaria o core/ inteiro")
        # agora escrita por shell: conteudo muda, carimbo NAO
        with open(core_abs, "a", encoding="utf-8") as fh:
            fh.write("\n\nParagrafo escrito fora do hook (fixture ai).\n")
        os.utime(core_abs, (2_100_100_000, 2_100_100_000))
        rep_d, _g2, _a2 = rebuild(brain_root, apply=True, self_check=False)
        if not any(w["warning"].startswith("stamp_desync")
                   and w["path"] == core_rel
                   for w in (rep_d.get("gate") or {}).get(
                       "frontmatter_warnings", [])):
            return False, ("(ai) conteudo mudou com o carimbo parado e nada "
                           "acusou — o core_drift_index leria o carimbo velho "
                           "como verdade")
        return True, "af/ai ok"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_delivery_key(branch_scenario):
    """Grupo (ad) — v1.85.0: a chave de delivery no layout de BRANCH.

    `sdd/branches/{NNN}-{slug}/tasks/{delivery}/task.md` e um layout que o
    proprio plugin materializa, e o motor o lia com a regra do layout flat: o
    prefixo antes de `/tasks/` e o MESMO para todas as deliveries, entao elas
    colapsavam num balde so. Sete fatias fechadas viravam `1`.

    Tres asserts: (1) deliveries em diretorio distinto contam distinto;
    (2) `spec_ref` em formato node-id resolve (o task-schema o pede assim);
    (3) CONTRAPROVA — reverter UMA task para `pending` derruba o contador em
    exatamente 1 (refuta "o contador virou len(dirs)").
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-dk-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(branch_scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            return False, "brain root nao encontrado no sub-cenario (ad)"
        _set_active_track(brain_root, "branch", "checkout")
        bdeliv = os.path.join(brain_root, "sdd", "branches", "001-checkout",
                              "deliveries", "delivery-003")
        os.makedirs(bdeliv, exist_ok=True)
        _write(os.path.join(bdeliv, "slice-spec.md"),
               "---\nid: slice-spec-delivery-003\nstatus: specified\n---\n\n"
               "# Slice Spec 003 (branch, fixture)\n")
        btasks = os.path.join(brain_root, "sdd", "branches", "001-checkout",
                              "tasks")
        # duas deliveries em DIRETORIO (sem spec_ref) + uma por node-id
        for d, tid in (("delivery-101", "x"), ("delivery-102", "y")):
            os.makedirs(os.path.join(btasks, d), exist_ok=True)
            _write(os.path.join(btasks, d, f"task-{tid}.md"),
                   f"---\nid: task-{tid}\nstatus: done\n---\n\n"
                   f"# Task {tid.upper()} ({d}, fixture)\n")
        # unica task da delivery-003, e ela se declara por NODE-ID (a forma
        # que o task-schema pede). So conta se a resolucao por id funcionar.
        os.makedirs(os.path.join(btasks, "delivery-103"), exist_ok=True)
        _write(os.path.join(btasks, "delivery-103", "task-z.md"),
               "---\nid: task-z\nstatus: done\n"
               "spec_ref: slice-spec-delivery-003\n---\n\n"
               "# Task Z (spec_ref por node-id, fixture)\n")
        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        got = rep["sdd_progress_derived"]["deliveries_implemented"]
        warns = {w["path"] for w in (rep.get("gate") or {}).get(
            "frontmatter_warnings", [])
            if w["warning"].startswith("flat_task_without_spec_ref")}
        if any("/branches/001-checkout/tasks/" in w for w in warns):
            return False, ("(ad) task em diretorio de delivery acusada de "
                           "`flat_task_without_spec_ref`: " + str(warns))
        # 4 = delivery-001 (task-b0 done) + 101 + 102 (por diretorio)
        #     + 003 (por node-id resolvido). A delivery-002 tem task `pending`.
        # Valor EXATO de proposito: `>= 2` passaria com as deliveries de
        # diretorio colapsadas numa chave so, que e o defeito sob teste.
        if got != 4:
            return False, ("(ad) deliveries_implemented esperado 4 "
                           f"(001 + 101 + 102 + 003-por-node-id), obtido {got} "
                           "— colapso de chave ou node-id nao resolvido")
        # CONTRAPROVA: uma task volta a `pending` -> cai exatamente 1
        _write(os.path.join(btasks, "delivery-101", "task-x.md"),
               "---\nid: task-x\nstatus: pending\n---\n\n"
               "# Task X (delivery-101, fixture)\n")
        os.utime(os.path.join(btasks, "delivery-101", "task-x.md"),
                 (2_000_000_000, 2_000_000_000))
        rep2, _g2, _a2 = rebuild(brain_root, apply=True, self_check=False)
        got2 = rep2["sdd_progress_derived"]["deliveries_implemented"]
        if got2 != got - 1:
            return False, ("(ad) CONTRAPROVA falhou: uma task `pending` "
                           f"deveria derrubar o contador em 1 ({got} -> "
                           f"{got - 1}), obtido {got2}")
        return True, "ad ok"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_supersedes_emission(scenario):
    """Grupo (bh) — v1.123.0: `supersedes` deixa de ser escrito a mao.

    **O motor de grafo era mais capaz que as capacidades que o alimentam.**
    `supersedes` e `invalidates` estao no catalogo de EdgeTypes desde sempre e
    **nenhuma skill, nenhum agente e nenhum schema os emitia** — foram
    encontrados exclusivamente via `manual_edges[]` escritos a mao. Medido: um
    projeto com **314 artefatos carregando banner de drift em prosa e ZERO
    arestas `supersedes`**. Prosa nao responde a query.

    Contraprovas, duas: um artefato SEM `revises` nao produz aresta (o bloco
    `supersedes[]` sozinho nao tem alvo), e a substituicao e **por SECAO** —
    entrada sem `section` e ignorada, porque revisao que substitui o arquivo
    inteiro e re-execucao disfarcada, e a re-execucao e exatamente o que este
    genero existe para evitar.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-sup-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            return False, "brain root nao encontrado no sub-cenario (bh)"
        wave = os.path.join(brain_root, "modeling", "wave-0")
        os.makedirs(wave, exist_ok=True)

        _write(os.path.join(wave, "lens-alvo.md"),
               "---\nid: lens-alvo\n---\n\n# Alvo\n\n"
               "## Regime Antigo\n\ncorpo.\n\n## Outra Secao\n\ncorpo.\n")
        _write(os.path.join(wave, "lens-alvo.revision-001.md"),
               "---\nid: lens-alvo-revision-001\n"
               "kind: modeling_lens_revision\n"
               "revises: modeling/wave-0/lens-alvo.md\n"
               "reason_for_revision: premise_removed\n"
               "supersedes:\n"
               "  - section: regime-antigo\n"
               "    rationale: a jurisdicao mudou; a premissa caiu\n"
               "  - rationale: entrada SEM secao — nao deve virar aresta\n"
               "---\n\n# Revisao 001\n\ncorpo.\n")
        # contraprova: bloco `supersedes[]` SEM `revises` -> sem alvo, sem aresta
        _write(os.path.join(wave, "lens-sem-revises.md"),
               "---\nid: lens-sem-revises\n"
               "supersedes:\n"
               "  - section: regime-antigo\n"
               "    rationale: sem alvo declarado\n"
               "---\n\n# Sem revises\n\ncorpo.\n")

        _touch_all(brain_root)
        rebuild(brain_root, apply=True, self_check=False)
        con = sqlite3.connect(os.path.join(brain_root, "_graph", "brain.db"))
        try:
            sup = con.execute(
                "SELECT from_path, to_path, target_section FROM edges "
                "WHERE type='supersedes'").fetchall()
        finally:
            con.close()
        do_alvo = [r for r in sup
                   if r[0] == "modeling/wave-0/lens-alvo.revision-001.md"]
        if len(do_alvo) != 1:
            return False, ("(bh) o artefato de revisao deveria produzir "
                           "EXATAMENTE 1 aresta `supersedes` (a entrada com "
                           "`section`); vieram %d — o EdgeType existe no "
                           "catalogo do motor e nenhuma capacidade o emitia"
                           % len(do_alvo))
        if do_alvo[0][2] != "#regime-antigo":
            return False, ("(bh) a aresta nao aponta a SECAO revisada (veio "
                           "%r) — substituir o arquivo inteiro e re-execucao "
                           "disfarcada" % (do_alvo[0][2],))
        if any(r[0] == "modeling/wave-0/lens-sem-revises.md" for r in sup):
            return False, ("(bh) CONTRAPROVA falhou: bloco `supersedes[]` SEM "
                           "`revises` produziu aresta — nao ha alvo declarado")
        return True, ""
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_synthesis_count(scenario):
    """Grupo (bg) — v1.122.0: o numero em prosa vs a tabela que o alimenta.

    Medido em campo: um registro mantinha 107 linhas numa tabela plana e a
    contagem aparecia, escrita a mao, em SEIS lugares — um deles prosa dentro
    de um campo YAML. E havia divergencia pre-existente: um mapa declarava
    *"20 regimes"* contra uma tabela de **21 linhas** — o tipo de erro que so
    se descobre contando, e que ninguem conta porque o numero esta escrito ali.

    O detector e OPT-IN POR MARCA (`<!-- derived:from=... -->`) de proposito.
    Sem a marca, qualquer numero em prosa viraria candidato e o detector
    mediria a si mesmo — o defeito que o §11 do `VERIFICATION_CONTRACT` nomeia.
    A contraprova cobre justamente isso: numero em prosa SEM marca, e numero em
    prosa COM marca e batendo, seguem calados.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-sc-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            return False, "brain root nao encontrado no sub-cenario (bg)"
        wave = os.path.join(brain_root, "modeling", "wave-0")
        os.makedirs(wave, exist_ok=True)

        tabela3 = ("| item | nota |\n|---|---|\n"
                   "| a | 1 |\n| b | 2 |\n| c | 3 |\n")
        # (bg-1) prosa diverge da tabela derivada -> acusa
        _write(os.path.join(wave, "sc-drift.md"),
               "---\nid: sc-drift\n---\n\n# Drift\n\n"
               "Sao 4 obrigacoes no registro.\n\n"
               "<!-- derived:from=registro.md#tabela -->\n" + tabela3)
        # (bg-2) CONTRAPROVA: prosa BATE com a tabela -> calado
        _write(os.path.join(wave, "sc-ok.md"),
               "---\nid: sc-ok\n---\n\n# Ok\n\n"
               "Sao 3 obrigacoes no registro.\n\n"
               "<!-- derived:from=registro.md#tabela -->\n" + tabela3)
        # (bg-3) CONTRAPROVA: numero em prosa SEM marca -> calado
        _write(os.path.join(wave, "sc-nomark.md"),
               "---\nid: sc-nomark\n---\n\n# Sem marca\n\n"
               "Sao 4 obrigacoes no registro.\n\n" + tabela3)

        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        acusados = {w["path"] for w in
                    (rep.get("gate") or {}).get("frontmatter_warnings", [])
                    if w["warning"].startswith("synthesis_count_drift")}
        if "modeling/wave-0/sc-drift.md" not in acusados:
            return False, ("(bg) prosa declarando 4 sobre tabela de 3 linhas "
                           "derivada nao foi acusada — o contador que ninguem "
                           "deriva e reescrito a mao em toda edicao")
        if "modeling/wave-0/sc-ok.md" in acusados:
            return False, ("(bg) CONTRAPROVA falhou: prosa que BATE com a "
                           "tabela foi acusada — um detector que alarma no "
                           "estado correto e um detector que o operador desliga")
        if "modeling/wave-0/sc-nomark.md" in acusados:
            return False, ("(bg) CONTRAPROVA falhou: numero em prosa SEM marca "
                           "de derivacao foi acusado — sem o opt-in o detector "
                           "mede a si mesmo (`excludes_self`)")
        return True, ""
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_metadata_integrity(scenario):
    """Grupo (bf) — v1.120.0: o lastro canonico ganha leitor de integridade.

    Medido em campo: uma edicao levou o `metadata.yaml` de 585 para 47 linhas
    (cinco blocos de topo destruidos) e o rebuild seguinte saiu **exit 0**,
    produzindo exatamente os numeros que o operador estava conferindo. O motor
    le do arquivo so os campos de que precisa; o resto atravessava sem sinal. E
    o dano e silencioso por construcao — quem consome os blocos perdidos falha
    DEPOIS, longe, com sintoma que nao aponta para a causa.

    Duas rodadas, porque a comparacao exige linha de base: a primeira registra
    o conjunto de chaves de topo, a segunda o confronta.

    Contraprova: um `metadata.yaml` INTACTO entre as duas rodadas nao acusa
    nada — sem ela, o guard passaria alarmando sempre, que e a forma mais
    rapida de treinar o operador a ignora-lo.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-md-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            return False, "brain root nao encontrado no sub-cenario (bf)"
        md = os.path.join(brain_root, "metadata.yaml")
        original = _read_file(md)

        # rodada 1 — linha de base
        rep1, _g1, _a1 = rebuild(brain_root, apply=True, self_check=False)
        w1 = [w["warning"] for w in
              (rep1.get("gate") or {}).get("frontmatter_warnings", [])]
        if any(x.startswith("metadata_key_vanished") for x in w1):
            return False, ("(bf) a PRIMEIRA rodada acusou chave sumida sem "
                           "linha de base — afirmar que algo desapareceu exige "
                           "ter visto o conjunto antes")

        # contraprova — rodada 2 com o arquivo INTACTO
        _touch_all(brain_root)
        rep_ok, _g2, _a2 = rebuild(brain_root, apply=True, self_check=False)
        w_ok = [w["warning"] for w in
                (rep_ok.get("gate") or {}).get("frontmatter_warnings", [])]
        if any(x.startswith("metadata_key_vanished") for x in w_ok):
            return False, ("(bf) CONTRAPROVA falhou: metadata INTACTO acusou "
                           "chave sumida — um guard que alarma sempre e um "
                           "guard que o operador desliga")

        # rodada 3 — a mutilacao: remover um bloco de topo inteiro
        linhas = original.splitlines(True)
        alvo, mantidas, dentro = None, [], False
        for ln in linhas:
            m = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:", ln)
            if m:
                if m.group(1) not in ("project_slug", "active_track") \
                        and alvo is None:
                    alvo, dentro = m.group(1), True
                    continue
                dentro = False
            if dentro:
                continue
            mantidas.append(ln)
        if not alvo:
            return False, ("(bf) a fixture nao tem chave de topo removivel — o "
                           "cenario nao exercita o guard")
        _write(md, "".join(mantidas))
        _touch_all(brain_root)
        rep3, _g3, _a3 = rebuild(brain_root, apply=True, self_check=False)
        w3 = [w["warning"] for w in
              (rep3.get("gate") or {}).get("frontmatter_warnings", [])]
        sumiu = [x for x in w3 if x.startswith("metadata_key_vanished")]
        if not sumiu:
            return False, ("(bf) a chave de topo `%s` foi apagada e o rebuild "
                           "nao disse uma palavra — e exatamente o modo de "
                           "falha medido em campo" % alvo)
        if alvo not in sumiu[0]:
            return False, ("(bf) o aviso nao NOMEIA a chave perdida (`%s`): "
                           "%s" % (alvo, sumiu[0]))

        # rodada 4 — chave load-bearing ausente, sem depender de historico
        _write(md, "tracks:\n  trunk: {}\n")
        _touch_all(brain_root)
        rep4, _g4, _a4 = rebuild(brain_root, apply=True, self_check=False)
        w4 = [w["warning"] for w in
              (rep4.get("gate") or {}).get("frontmatter_warnings", [])]
        if not any(x.startswith("metadata_load_bearing_key_missing")
                   for x in w4):
            return False, ("(bf) `project_slug`/`active_track` ausentes e o "
                           "motor nao acusou — sem elas a resolucao de track "
                           "passa a ser INFERIDA, e o inferido tem a mesma "
                           "aparencia do declarado")
        return True, ""
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_source_kinds_and_blocks(scenario):
    """Grupos (bd)(be) — v1.120.0: a fonte sem arquivo e o bloco nao declarado.

    (bd) Uma fonte que declara `kind: operator-directive` (a fala do operador,
         uma decisao trazida de fora) **nao tem artefato** — e ate a v1.119.0
         nao havia como dizer isso: `path` era obrigatorio, `kind` estava fora
         do vocabulario fechado do extrator (descartado em silencio), e os
         projetos preencheram com o sentinela `<inline>`. O motor lia um valor
         truthy, fabricava a aresta, e o resolvedor a reportava
         `artifact_not_found`. **Uma declaracao correta de que nao existe
         artefato virava defeito no grafo**, ao lado das quebras reais,
         diluindo-as. Contraprova: a fonte com arquivo continua produzindo
         aresta.

    (be) O motor SINTETIZA `#{prefixo}-{id}` de `task.spec_anchors.*` e depois
         reportava a propria sintese como `section_not_found` — prescrevendo ao
         operador o `auto-fix` de um heading renomeado que nunca existiu. As
         duas quebras pedem acoes opostas: com bloco declarado, confere-se o
         ID; sem bloco declarado, declara-se o BLOCO no alvo. Contraprova: o id
         errado dentro de um bloco que EXISTE continua `section_not_found`.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-src-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            return False, "brain root nao encontrado no sub-cenario (bd)(be)"
        tasks = os.path.join(brain_root, "sdd", "tasks")
        specs = os.path.join(brain_root, "specs")
        os.makedirs(specs, exist_ok=True)

        # (bd) fonte SEM arquivo, nas duas vias que existem em campo
        _write(os.path.join(tasks, "17-nonfile-source.md"),
               "---\nid: task-nonfile-source\nstatus: pending\n"
               "sources:\n"
               "  - kind: operator-directive\n"
               "    path: \"<inline>\"\n"
               "    description: decisao do operador, sem artefato\n"
               "  - path: briefing/briefing.md\n"
               "    type: briefing\n"
               "---\n\n# Non-File Source (fixture)\n")

        # (be) spec que DECLARA o bloco `acceptance_criteria` (com um id) e NAO
        # declara `definition_of_done` nenhum.
        _write(os.path.join(specs, "spec-blocks.md"),
               "---\nid: spec-blocks\nkind: slice-spec\n"
               "acceptance_criteria:\n"
               "  - criterion_id: AC-1\n"
               "---\n\n# Spec Blocks (fixture)\n\n## AC-1\n\ncorpo.\n")
        _write(os.path.join(tasks, "18-block-undeclared.md"),
               "---\nid: task-block-undeclared\nstatus: pending\n"
               "spec_ref: specs/spec-blocks.md\n"
               "spec_anchors:\n"
               "  acceptance_criteria:\n"
               "    - AC-9\n"
               "  definition_of_done:\n"
               "    - DOD-1\n"
               "---\n\n# Block Undeclared (fixture)\n")

        _touch_all(brain_root)
        rebuild(brain_root, apply=True, self_check=False)
        y = _read_file(os.path.join(brain_root, "_graph", "edges.yaml"))

        # --- (bd) ---
        if _edge_block(y, "sdd/tasks/17-nonfile-source.md", "<inline>"):
            return False, ("(bd) a fonte SEM arquivo virou aresta — uma "
                           "declaracao correta de ausencia de artefato "
                           "continua sendo reportada como defeito do grafo")
        e_ok = _edge_block(y, "sdd/tasks/17-nonfile-source.md",
                           "briefing/briefing.md")
        if not e_ok or e_ok.get("type") != "source":
            return False, ("(bd) CONTRAPROVA falhou: a fonte COM arquivo "
                           "deixou de produzir aresta — o guard virou filtro "
                           "geral em vez de excecao declarada")

        # --- (be) ---
        con = sqlite3.connect(os.path.join(brain_root, "_graph", "brain.db"))
        try:
            causas = dict(con.execute(
                "SELECT target_section, broken_cause FROM edges "
                "WHERE from_path = ? AND status = 'broken'",
                ("sdd/tasks/18-block-undeclared.md",)).fetchall())
        finally:
            con.close()
        dod = causas.get("#dod-1") or causas.get("#DOD-1")
        ac = causas.get("#ac-9") or causas.get("#AC-9")
        if dod != "target_block_undeclared":
            return False, ("(be) o alvo NAO declara bloco `dod-*` nenhum e a "
                           "causa veio `%s` — a prescricao de `auto-fix` nao "
                           "alcanca esta classe, e um aviso que reaparece "
                           "inalterado ensina a ignorar o aviso" % dod)
        if ac != "section_not_found":
            return False, ("(be) CONTRAPROVA falhou: id errado DENTRO de um "
                           "bloco declarado deveria seguir `section_not_found` "
                           "(a cura e conferir o id), e veio `%s`" % ac)
        return True, ""
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_warning_taxonomy():
    """Grupo (bc) — v1.120.0: a taxonomia de warning e BIDIRECIONAL.

    Um detector sem severidade declarada nao e um detector calibrado: ele e um
    detector que caiu no default. Ate a v1.119.0 a tabela conhecia 7 das 21
    classes emitidas — o default ERA o caminho comum —, e o efeito media-se em
    campo como silencio: setecentos e vinte e duas duplicatas de slug
    atravessaram quatro rebuilds carimbadas `medium`.

    As duas direcoes, porque uma so deixa metade da lacuna de pe:

      **A. emitida -> declarada.** Toda classe que o motor emite via
      `"warning": f"<classe>: ..."` tem entrada em `WARNING_SEVERITY`. Falhar
      aqui e o defeito original.

      **B. declarada -> emitida.** Toda classe da tabela aparece como prefixo
      de string literal no fonte. Falhar aqui e o irmao: uma entrada morta
      descreve um detector que nao existe mais, e a tabela passa a documentar
      o passado.

    O scanner e reflexivo (le o proprio arquivo) e nao precisa de fixture: a
    verificacao e sobre o CODIGO, nao sobre um substrato.
    """
    try:
        fonte = _read_file(os.path.abspath(__file__))
    except OSError as exc:
        return False, "(bc) fonte do proprio motor ilegivel: %s" % exc
    emitidas, _modo = _warning_classes_emitted(fonte)
    # O meta-aviso e emitido pelo `sort_warnings` com severidade explicita e
    # nao casa o padrao de emissao — declara-lo aqui e o registro dessa
    # excecao, nao uma isencao tacita.
    emitidas.add("warning_class_undeclared")
    declaradas = set(WARNING_SEVERITY)

    # v1.142.0 — o modo AST e o unico aceito. O fallback por regex existe para
    # nao explodir num fonte sintaticamente quebrado, e nesse caso o grupo
    # FALHA: um scanner degradado que reporta sucesso e pior que nenhum.
    if _modo != "ast":
        return False, ("(bc) o coletor caiu no fallback por regex — ele enxerga "
                       "so a emissao LITERAL E ADJACENTE, e media 21 de 40 "
                       "classes na v1.139.0. Um scanner degradado que reporta "
                       "sucesso e pior que nenhum.")

    # EMPTY_EXTRACTION_INVARIANT: o zero desta varredura seria indistinguivel
    # de "o scanner quebrou". O universo vem de fonte independente (o tamanho
    # da tabela canonica), e nao da propria varredura.
    #
    # v1.142.0 — o limiar deixa de ser `// 2`. Com o coletor por AST as duas
    # direcoes fecham, e um piso de metade so existia para tolerar a cegueira
    # do regex: **22 contra um limiar de 20 passava por duas classes**, e o
    # numero que denunciaria o scanner era o mesmo que ele produzia.
    _piso = len(declaradas) - 2
    if len(emitidas) < _piso:
        return False, ("(bc) o coletor devolveu %d classes emitidas contra %d "
                       "declaradas (piso %d) — com AST as duas direcoes devem "
                       "fechar, e uma queda aqui significa que o padrao de "
                       "emissao mudou de forma que o coletor nao acompanha"
                       % (len(emitidas), len(declaradas), _piso))

    orfas = sorted(emitidas - declaradas)
    if orfas:
        return False, ("(bc) classe(s) EMITIDA(s) sem entrada em "
                       "WARNING_SEVERITY (saem como `medium` por default, que "
                       "e a severidade de quem nao foi classificado): "
                       + ", ".join(orfas))

    mortas = sorted(d for d in declaradas
                    if ('"%s:' % d) not in fonte and ("'%s:" % d) not in fonte)
    if mortas:
        return False, ("(bc) classe(s) DECLARADA(s) que o motor nao emite mais "
                       "— entrada morta descreve detector inexistente: "
                       + ", ".join(mortas))

    # Contraprova: o rebaixamento silencioso realmente virou meta-aviso.
    #
    # O nome da classe-sonda e MONTADO em tempo de execucao, e nao escrito como
    # literal, porque o scanner acima le o proprio fonte: uma sonda literal
    # seria indistinguivel de uma emissao real e o teste acusaria a si mesmo.
    # E a demonstracao, em miniatura, do defeito que o proprio grupo cobre —
    # **quando o discriminador de uma varredura e mais amplo que a propriedade
    # que ela mede, a varredura confirma a si mesma**.
    sonda = "_".join(("classe", "sonda", "sem", "entrada"))
    prova = sort_warnings([{"path": "x.md", "warning": sonda + ": corpo"}])
    if not any(w["warning"].startswith("warning_class_undeclared:")
               for w in prova):
        return False, ("(bc) CONTRAPROVA falhou: classe desconhecida nao "
                       "produziu `warning_class_undeclared` — o rebaixamento "
                       "voltou a ser silencioso")
    if not any(w["warning"].startswith(sonda + ":") for w in prova):
        return False, ("(bc) CONTRAPROVA falhou: o aviso de classe "
                       "desconhecida SUMIU; ele deve sair, nunca ser "
                       "descartado")
    return True, ""


def _self_test_frontmatter_dialects(scenario):
    """Grupos (ab)(ac) — v1.85.0: vazio DECLARADO e mapa INLINE.

    (ab) `chave: []  # razao` NAO e extracao-zero: o zero e a verdade escrita
         de proposito. Contraprova: um dialeto genuinamente ilegivel continua
         acusado — sem ela, o teste passaria com o detector desligado.
    (ac) `- { k: v }` vira entrada de verdade, com virgula dentro de aspas
         preservada, misturavel com itens em bloco na mesma chave.
         Contraprova: item malformado nao derruba o rebuild nem inventa edge.

    v1.120.0 — grupo (bb) acrescentado ao mesmo cenario: as duas formas que o
    `_block_lines` passou a LER (sequencia de fluxo top-level e item de lista
    na coluna zero) precisam produzir ARESTA, nao apenas parar de ser
    acusadas. A pergunta que denuncia um extrator e sempre a mesma —
    **"quantas arestas isso produziu?"** —, e "o detector parou de reclamar"
    nao e resposta para ela.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-fm-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            return False, "brain root nao encontrado no sub-cenario (ab)(ac)"
        tasks = os.path.join(brain_root, "sdd", "tasks")

        # (ab) vazios declarados, nas tres formas (top-level, {} e aninhado)
        empty = os.path.join(tasks, "12-declared-empty.md")
        _write(empty, "---\nid: task-declared-empty\nstatus: pending\n"
                      "sources: []  # sem upstream — nada a materializar\n"
                      "manual_edges: {}  # reservado, sem aresta manual\n"
                      "anchor_refs:\n"
                      "  domain_refs: []  # n/a nesta task\n"
                      "---\n\n# Declared Empty (fixture)\n")
        # (bb) fluxo COM conteudo — LIDO desde a v1.120.0
        flowy = os.path.join(tasks, "13-flow-nonempty.md")
        _write(flowy, "---\nid: task-flow-nonempty\nstatus: pending\n"
                      "sources: [{path: briefing/briefing.md, type: briefing}]\n"
                      "---\n\n# Flow Non-Empty (fixture)\n")
        # (bb) item de lista na COLUNA ZERO — a forma que `yaml.dump` emite
        col0 = os.path.join(tasks, "15-col0-list.md")
        _write(col0, "---\nid: task-col0-list\nstatus: pending\n"
                     "sources:\n"
                     "- path: briefing/briefing.md\n"
                     "  type: briefing\n"
                     "status_note: fim do bloco na chave de topo seguinte\n"
                     "---\n\n# Col0 List (fixture)\n")
        # (ab-contraprova) o dialeto que PERMANECE ilegivel: sub-chave fora do
        # vocabulario fechado. Sem esta fixture, afiar o `_block_lines` teria
        # desligado o detector em vez de estreita-lo.
        closed = os.path.join(tasks, "16-closed-vocab.md")
        _write(closed, "---\nid: task-closed-vocab\nstatus: pending\n"
                       "sources:\n"
                       "  - caminho: briefing/briefing.md\n"
                       "    tipo: briefing\n"
                       "---\n\n# Closed Vocab (fixture)\n")
        # (ac) mapa inline + item em bloco na MESMA chave + virgula em aspas
        inline = os.path.join(tasks, "14-inline-map.md")
        _write(inline,
               "---\nid: task-inline-map\nstatus: pending\n"
               "manual_edges:\n"
               "  - { to: \"sdd/tasks/task-a.md\", type: depends_on, "
               "rationale: \"a, b\" }\n"
               "  - to: sdd/tasks/task-b.md\n"
               "    type: depends_on\n"
               "  - { path }\n"
               "sources:\n"
               "  - { path: \"briefing/briefing.md\", type: briefing, "
               "description: \"com, virgula\" }\n"
               "---\n\n# Inline Map (fixture)\n")

        _touch_all(brain_root)
        rep, _g, _a = rebuild(brain_root, apply=True, self_check=False)
        warns = [(w["path"], w["warning"])
                 for w in (rep.get("gate") or {}).get(
                     "frontmatter_warnings", [])]
        zero = {p for p, w in warns if w.startswith("frontmatter_zero_extraction")}

        # --- (ab) ---
        if "sdd/tasks/12-declared-empty.md" in zero:
            return False, ("(ab) vazio DECLARADO acusado como extracao-zero — "
                           "o detector pune a pratica que a doutrina recomenda")
        if "sdd/tasks/16-closed-vocab.md" not in zero:
            return False, ("(ab) CONTRAPROVA falhou: sub-chave fora do "
                           "vocabulario fechado deixou de ser sinalizada — o "
                           "detector foi desligado em vez de estreitado")

        # --- (bb) v1.120.0: as duas formas novas produzem ARESTA ---
        for path_fx, rotulo in (("sdd/tasks/13-flow-nonempty.md",
                                 "sequencia de fluxo top-level"),
                                ("sdd/tasks/15-col0-list.md",
                                 "item de lista na coluna zero")):
            if path_fx in zero:
                return False, ("(bb) %s continua acusada de extracao-zero "
                               "depois de o extrator passar a le-la" % rotulo)
        y_bb = _read_file(os.path.join(brain_root, "_graph", "edges.yaml"))
        for path_fx, rotulo in (("sdd/tasks/13-flow-nonempty.md",
                                 "sequencia de fluxo top-level"),
                                ("sdd/tasks/15-col0-list.md",
                                 "item de lista na coluna zero")):
            e_bb = _edge_block(y_bb, path_fx, "briefing/briefing.md")
            if not e_bb or e_bb.get("type") != "source":
                return False, ("(bb) %s nao virou aresta `source` — parar de "
                               "acusar nao e ler" % rotulo)

        # --- (ac) ---
        y = _read_file(os.path.join(brain_root, "_graph", "edges.yaml"))
        e_inline = _edge_block(y, "sdd/tasks/14-inline-map.md",
                               "sdd/tasks/task-a.md")
        e_block = _edge_block(y, "sdd/tasks/14-inline-map.md",
                              "sdd/tasks/task-b.md")
        e_src = _edge_block(y, "sdd/tasks/14-inline-map.md",
                            "briefing/briefing.md")
        if not e_inline or e_inline.get("type") != "depends_on":
            return False, ("(ac) mapa inline nao virou edge — as ancoras "
                           "declaradas somem em silencio")
        if not e_block:
            return False, ("(ac) item em BLOCO na mesma chave do inline se "
                           "perdeu — o caso misto quebrou")
        if not e_src or e_src.get("type") != "source":
            return False, "(ac) `sources` inline nao virou edge"
        con = sqlite3.connect(os.path.join(brain_root, "_graph", "brain.db"))
        try:
            snips = [r[0] or "" for r in con.execute(
                "SELECT raw_snippet FROM edge_audit ea JOIN edges e "
                "ON e.id = ea.edge_id WHERE e.from_path = ?",
                ("sdd/tasks/14-inline-map.md",))]
        finally:
            con.close()
        if not any("a, b" in s for s in snips):
            return False, ("(ac) valor com virgula DENTRO de aspas foi partido "
                           "em dois campos: " + str(snips))
        if "sdd/tasks/14-inline-map.md" in zero:
            return False, ("(ac) chave com entradas inline extraidas ainda "
                           "acusada como extracao-zero")
        return True, "ab/ac ok"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_check_is_readonly(scenario):
    """Grupo (aa) — v1.85.0: `check` NAO apaga o `brain.db`.

    Ate a v1.84.0 o caminho de upgrade de schema rodava `os.remove` do `.db`
    REAL em todos os modos. A sequencia no `check` era: le o real -> detecta
    upgrade -> APAGA o real -> monta o temporario -> descarta o temporario. O
    projeto ficava sem grafo, num comando cuja unica promessa e nao escrever e
    que ~20 skills rodam como gate de frescor.

    Contraprova: o `--apply` DEVE recriar (senao o teste passaria com um motor
    que simplesmente nunca faz o upgrade) e a heranca de `created_at` tem de
    sobreviver a recriacao.
    """
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-ro-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            return False, "brain root nao encontrado no sub-cenario (aa)"
        gdir = os.path.join(brain_root, "_graph")
        db = os.path.join(gdir, "brain.db")
        _touch_all(brain_root)
        rebuild(brain_root, apply=True, self_check=False)
        # `created_at` de um edge conhecido, para provar a heranca depois
        con = sqlite3.connect(db)
        try:
            row = con.execute("SELECT id, created_at FROM edges "
                              "ORDER BY id LIMIT 1").fetchone()
        finally:
            con.close()
        if not row:
            return False, "(aa) fixture sem edges — cenario invalido"
        edge_id, created_before = row
        # forca o gatilho de upgrade: snapshot em schema ANTERIOR
        con = sqlite3.connect(db)
        try:
            con.execute("UPDATE meta SET v='1.7' WHERE k='schema_version'")
            con.commit()
        finally:
            con.close()
        with open(db, "rb") as fh:
            sha_before = hashlib.sha256(fh.read()).hexdigest()

        import contextlib
        import io
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            rep_chk, _g, _a = rebuild(brain_root, apply=False,
                                      self_check=False)
        if not os.path.exists(db):
            return False, ("(aa) o modo dry APAGOU o `brain.db` — o comando "
                           "que ~20 skills rodam como gate de frescor destroi "
                           "o grafo na janela entre upgrade e migracao")
        with open(db, "rb") as fh:
            if hashlib.sha256(fh.read()).hexdigest() != sha_before:
                return False, "(aa) o modo dry MUTOU o `brain.db`"
        if "schema_version_upgrade_pending" not in err.getvalue():
            return False, ("(aa) o dry nao anunciou o upgrade pendente — a "
                           "deteccao tem de continuar visivel: " + err.getvalue())

        # CONTRAPROVA: o `--apply` recria de fato, e herda `created_at`.
        err2 = io.StringIO()
        with contextlib.redirect_stderr(err2):
            rebuild(brain_root, apply=True, self_check=False)
        con = sqlite3.connect(db)
        try:
            sv = con.execute(
                "SELECT v FROM meta WHERE k='schema_version'").fetchone()
            ca = con.execute("SELECT created_at FROM edges WHERE id=?",
                             (edge_id,)).fetchone()
        finally:
            con.close()
        if not sv or sv[0] != SCHEMA_VERSION:
            return False, ("(aa) CONTRAPROVA falhou: o `--apply` nao recriou o "
                           f"`.db` no schema corrente: {sv}")
        if not ca or ca[0] != created_before:
            return False, ("(aa) CONTRAPROVA falhou: a heranca de `created_at` "
                           "nao sobreviveu a recriacao — o edge envelheceria "
                           "de novo a cada upgrade")
        return True, "aa ok"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_status_semantics(scenario):
    """Grupos (u)(v)(w)(x) — semantica de status 1.8 (v1.84.0).

    (u) touch puro (so mtime) -> VALID  [na 1.7 era stale]
        contraprova: mudanca de conteudo no MESMO edge -> stale/content_changed
    (v) mudanca FORA da secao ancorada -> content_changed, e uma rodada no-op
        MANTEM o stale (mata o overwrite-on-stale da linha de base)
    (w) mudanca DENTRO da secao ancorada -> semantic_drift
    (x) sem linha de base -> content_changed, NUNCA semantic_drift; e um `.db`
        em schema 1.7 e lido sem envenenar o SELECT principal

    Os artefatos extras sao criados na COPIA temporaria, nunca na fixture
    compartilhada: acrescentar arquivos permanentes mudaria as contagens que os
    grupos (c)/(h)/(q) asserem."""
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-st-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            return False, "brain root nao encontrado no sub-cenario de status"
        gdir = os.path.join(brain_root, "_graph")
        tasks = os.path.join(brain_root, "sdd", "tasks")
        task_a = os.path.join(tasks, "task-a.md")
        task_b = os.path.join(tasks, "task-b.md")
        src = os.path.join(tasks, "task-sec-src.md")
        tgt = os.path.join(tasks, "task-sec-tgt.md")
        _write(src, "---\nid: task-sec-src\nstatus: pending\nmanual_edges:\n"
                    "  - to: sdd/tasks/task-sec-tgt.md#regra-de-preco\n"
                    "    type: depends_on\n"
                    "    rationale: \"fixture (v)(w) — ancora com secao\"\n"
                    "---\n\n# Task Sec Src (fixture)\n\nAncora a secao.\n")
        tgt_body = ("---\nid: task-sec-tgt\nstatus: pending\n---\n\n"
                    "# Task Sec Tgt (fixture)\n\n"
                    "## Regra de preco\n\nO preco base vale por 30 dias.\n\n"
                    "## Outra secao\n\nConteudo fora da secao ancorada.\n")
        _write(tgt, tgt_body)

        _touch_all(brain_root)
        rebuild(brain_root, apply=True, self_check=False)
        y0 = _read_file(os.path.join(gdir, "edges.yaml"))
        e0 = _edge_block(y0, "sdd/tasks/task-sec-src.md",
                         "sdd/tasks/task-sec-tgt.md", "#regra-de-preco")
        if not e0 or e0.get("status") != "valid":
            return False, f"(v/w) edge com secao nao nasceu valid: {e0}"

        # --- (u-bis) touch PURO num edge COM SECAO -> valid ---
        #     Cobre o ramo de touch da linha de base COMPOSTA (fatia+arquivo),
        #     que e um caminho distinto do edge sem secao testado logo abaixo.
        #     Sem este assert, remover o ramo `cur_file == base_file` passa
        #     despercebido (mutante M1 sobreviveu ate esta assercao existir).
        os.utime(tgt, (1_500_000_000, 1_500_000_000))
        rebuild(brain_root, apply=True, self_check=False)
        yub = _read_file(os.path.join(gdir, "edges.yaml"))
        eub = _edge_block(yub, "sdd/tasks/task-sec-src.md",
                          "sdd/tasks/task-sec-tgt.md", "#regra-de-preco")
        if not eub or eub.get("status") != "valid":
            return False, ("(u) touch puro num edge COM secao deveria manter "
                           f"VALID (fatia e arquivo intactos): {eub}")

        # --- (u) touch PURO: so mtime, conteudo identico -> valid ---
        os.utime(task_b, (2_000_000_000, 2_000_000_000))
        rebuild(brain_root, apply=True, self_check=False)
        yu = _read_file(os.path.join(gdir, "edges.yaml"))
        eu = _edge_block(yu, "sdd/tasks/task-a.md", "sdd/tasks/task-b.md")
        if not eu:
            return False, "(u) edge task-a->task-b ausente do snapshot"
        if eu.get("status") != "valid":
            return False, ("(u) touch puro deveria manter VALID (na 1.7 virava "
                           f"stale por mtime): {eu}")
        # contraprova do (u): o MESMO edge, agora com mudanca de conteudo
        with open(task_b, "a", encoding="utf-8") as fh:
            fh.write("\nLinha nova (contraprova do grupo u).\n")
        os.utime(task_b, (2_000_000_100, 2_000_000_100))
        rebuild(brain_root, apply=True, self_check=False)
        yu2 = _read_file(os.path.join(gdir, "edges.yaml"))
        eu2 = _edge_block(yu2, "sdd/tasks/task-a.md", "sdd/tasks/task-b.md")
        if not eu2 or eu2.get("status") != "stale":
            return False, ("(u) CONTRAPROVA falhou: mudanca de conteudo tem de "
                           f"produzir stale, senao o teste (u) e vacuo: {eu2}")
        if eu2.get("stale_reason") != "content_changed":
            return False, f"(u) contraprova com stale_reason errado: {eu2}"

        # --- (w) mudanca DENTRO da secao ancorada -> semantic_drift ---
        _write(tgt, tgt_body.replace("O preco base vale por 30 dias.",
                                     "O preco base vale por 45 dias."))
        os.utime(tgt, (2_000_000_200, 2_000_000_200))
        rebuild(brain_root, apply=True, self_check=False)
        yw = _read_file(os.path.join(gdir, "edges.yaml"))
        ew = _edge_block(yw, "sdd/tasks/task-sec-src.md",
                         "sdd/tasks/task-sec-tgt.md", "#regra-de-preco")
        if not ew or ew.get("stale_reason") != "semantic_drift":
            return False, ("(w) mudanca NA secao ancorada tem de dar "
                           f"semantic_drift: {ew}")

        # --- (v) mudanca FORA da secao ancorada -> content_changed ---
        #     (reancorando: o edge volta a valid antes do proximo cenario)
        _touch_all(brain_root)
        rebuild(brain_root, apply=True, self_check=False)
        base = _read_file(os.path.join(gdir, "edges.yaml"))
        eb = _edge_block(base, "sdd/tasks/task-sec-src.md",
                         "sdd/tasks/task-sec-tgt.md", "#regra-de-preco")
        if not eb or eb.get("status") != "valid":
            return False, f"(v) preparo falhou — edge nao voltou a valid: {eb}"
        cur = _read_file(tgt)
        _write(tgt, cur.replace("Conteudo fora da secao ancorada.",
                                "Conteudo fora da secao ancorada, editado."))
        os.utime(tgt, (2_000_000_300, 2_000_000_300))
        rebuild(brain_root, apply=True, self_check=False)
        yv = _read_file(os.path.join(gdir, "edges.yaml"))
        ev = _edge_block(yv, "sdd/tasks/task-sec-src.md",
                         "sdd/tasks/task-sec-tgt.md", "#regra-de-preco")
        if not ev or ev.get("stale_reason") != "content_changed":
            return False, ("(v) mudanca FORA da secao tem de dar "
                           f"content_changed, nunca semantic_drift: {ev}")

        # --- (v-bis) rodada NO-OP mantem o stale (mata o overwrite-on-stale) ---
        rebuild(brain_root, apply=True, self_check=False)
        yv2 = _read_file(os.path.join(gdir, "edges.yaml"))
        ev2 = _edge_block(yv2, "sdd/tasks/task-sec-src.md",
                          "sdd/tasks/task-sec-tgt.md", "#regra-de-preco")
        if not ev2 or ev2.get("status") != "stale":
            return False, ("(v) rodada no-op CUROU o stale sozinha — a linha de "
                           "base foi sobrescrita enquanto o edge estava stale, "
                           f"e nada foi lido: {ev2}")

        # --- (x) sem linha de base -> content_changed, nunca semantic_drift ---
        for suffix in ("", "-wal", "-shm"):
            dbp = os.path.join(gdir, "brain.db") + suffix
            if os.path.exists(dbp):
                os.remove(dbp)
        os.utime(tgt, (2_000_000_400, 2_000_000_400))
        rebuild(brain_root, apply=True, self_check=False)
        yx = _read_file(os.path.join(gdir, "edges.yaml"))
        ex = _edge_block(yx, "sdd/tasks/task-sec-src.md",
                         "sdd/tasks/task-sec-tgt.md", "#regra-de-preco")
        if ex and ex.get("stale_reason") == "semantic_drift":
            return False, ("(x) sem linha de base NAO se pode afirmar que a "
                           "secao mudou — degradacao nao pode ser "
                           f"semantic_drift: {ex}")
        # v1.111.0 — a assercao POSITIVA, que ate aqui nao existia.
        #
        # Ate a v1.110.0 este bloco so verificava "nao e semantic_drift",
        # enquanto a frase do sumario prometia "degrada para content_changed".
        # A promessa era mais forte que o teste: trocar o valor carimbado por
        # QUALQUER outro passava em silencio. Um teste que verifica menos do
        # que a sua propria descricao diz e uma cobertura que se auto-relata.
        if not ex or ex.get("stale_reason") != "no_baseline":
            return False, ("(x) sem linha de base tem de carimbar "
                           "`no_baseline` — a causa precisa ter nome proprio, "
                           "ou `content_changed` AFIRMA uma mudanca que "
                           f"ninguem observou: {ex}")
        if ex.get("status") != "stale":
            return False, ("(x) `no_baseline` NAO pode curar o edge — a ancora "
                           f"segue merecendo releitura: {ex}")

        # --- (x-bis) `.db` em schema 1.7 e lido sem envenenar o SELECT ---
        mini = os.path.join(tmp, "mini-1.7.db")
        con = sqlite3.connect(mini)
        con.execute("CREATE TABLE edges (id TEXT PRIMARY KEY, created_at TEXT,"
                    " status TEXT)")            # SEM target_content_sha
        con.execute("INSERT INTO edges VALUES('e1','2020-01-01','valid')")
        con.execute("CREATE TABLE nodes (node_id TEXT, current_path TEXT)")
        con.execute("CREATE TABLE node_previous_paths (node_id TEXT, path TEXT,"
                    " ord INTEGER)")
        con.execute("CREATE TABLE edge_stale_history (edge_id TEXT)")
        con.execute("CREATE TABLE files (path TEXT, sha256 TEXT, mtime TEXT)")
        con.execute("INSERT INTO files VALUES('a.md','deadbeef','2020-01-01')")
        con.execute("CREATE TABLE meta (k TEXT, v TEXT)")
        con.execute("INSERT INTO meta VALUES('schema_version','1.7')")
        con.commit(); con.close()
        pv = load_prev_graph(mini)
        if pv.get("schema_version") != "1.7":
            return False, ("(x) `.db` 1.7: schema_version foi ENGOLIDO — o "
                           "SELECT de target_content_sha envenenou o principal, "
                           "e sem schema_version o upgrade nunca dispara")
        if pv["status"].get("e1") != "valid" or not pv["created_at"]:
            return False, "(x) `.db` 1.7: created_at/status perdidos no SELECT"
        if pv["files_sha"].get("a.md") != "deadbeef":
            return False, ("(x) `.db` 1.7: linha de base de arquivo nao "
                           "sobreviveu (ela precisa vir daqui, porque o leitor "
                           "de `files` roda DEPOIS da delecao do .db)")
        return True, "u/v/w/x ok"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test_section_anchor(scenario):
    """Sub-cenário (i) v1.67.0 — SECTION-ANCHOR DRIFT: renomeia um heading que é
    contrato publicado (## Partner Discovery Engine, apontado por core/) e assere
    que o rebuild (a) marca o edge broken com cause section_not_found e (b) o
    gerador determinístico PROPÕE re-apontar #partner-discovery-engine ->
    #partner-discovery. Devolve (ok, mensagem)."""
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-sa-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            return False, "brain root nao encontrado no sub-cenario section-anchor"
        mono = os.path.join(brain_root, "briefing", "parts", "04-monetization.md")
        rebuild(brain_root, apply=True, self_check=False)   # baseline (valid)
        with open(mono, encoding="utf-8") as f:
            txt = f.read()
        if "## Partner Discovery Engine" not in txt:
            return False, "fixture sem o heading-contrato esperado"
        with open(mono, "w", encoding="utf-8") as f:
            f.write(txt.replace("## Partner Discovery Engine",
                                "## Partner Discovery"))
        rep, _gate, _art = rebuild(brain_root, apply=True, self_check=False)
        props = rep["gate"].get("section_anchor_autofix", [])
        hit = [p for p in props
               if p.get("old_target_section") == "#partner-discovery-engine"
               and p.get("new_target_section") == "#partner-discovery"
               and p.get("to", "").endswith("04-monetization.md")]
        if not hit:
            return False, "section_anchor_autofix sem a proposta esperada:\n" \
                + str(props)
        idx = _read_file(os.path.join(brain_root, "_graph", "index.yaml"))
        if "cause: section_not_found" not in idx:
            return False, "index.yaml sem cause: section_not_found"
        return True, str(hit[0])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _self_test():
    """Copia cada cenario de hooks/fixtures/ para um tempdir, roda rebuild
    --apply e assere:
      - drift-and-cycle/ (trunk-only, goldens byte-estaveis): A1
        (core_drift_index/medium + .db meta), A8 (dependency_cycles nao-vazio),
        A2 (*_transitions[] emitidos + uma transicao nao-vazia), o roster
        core_index, o lens_portal_consultation_index, a cura de SECTION-ANCHOR
        DRIFT e idempotencia;
      - branch-track/ (v1.71.0): o pacote de branch — track path-derivada,
        node_id sufixado `@{slug}`, core_index/`core:` extras, drift contra o
        branch-briefing (+ fallback), rollup trunk-dominante, contadores por
        track e canonical_divergences_index.
    Exit 0 se tudo passa; 1 + stderr no primeiro fracasso."""
    import shutil
    import tempfile
    fixtures = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "fixtures")
    scenario = os.path.join(fixtures, "drift-and-cycle")
    if not os.path.isdir(scenario):
        sys.stderr.write(f"[self-test] FALHA — fixture ausente: {scenario}\n")
        return 1
    branch_scenario = os.path.join(fixtures, "branch-track")
    if not os.path.isdir(branch_scenario):
        sys.stderr.write(f"[self-test] FALHA — fixture ausente: "
                         f"{branch_scenario}\n")
        return 1

    # (j) pre-flight B-2: nenhum id de fixture contem '@' (roda ANTES de tudo —
    #     e a precondicao do esquema de sufixo do node_id de branch).
    ok_ids, msg_ids = _self_test_fixture_ids_clean(fixtures)
    if not ok_ids:
        sys.stderr.write("[self-test] FALHA (j) — frontmatter.id de fixture "
                         "contem '@' (colide com o sufixo de branch do "
                         "node_id): " + msg_ids + "\n")
        return 1
    tmp = tempfile.mkdtemp(prefix="brain-rebuild-selftest-")
    try:
        dst = os.path.join(tmp, "proj")
        shutil.copytree(scenario, dst)
        brain_root = resolve_brain_root(dst)
        if not brain_root:
            sys.stderr.write("[self-test] FALHA — Brain root nao encontrado no "
                             "fixture (nenhum {slug}-brain/ com metadata.yaml).\n")
            return 1
        graph_dir = os.path.join(brain_root, "_graph")

        rep1, _gate1, _art1 = rebuild(brain_root, apply=True, self_check=True)
        if not rep1.get("self_check", True):
            sys.stderr.write("[self-test] FALHA — self_check (edges) falhou.\n")
            return 1
        if not rep1.get("index_self_check", True):
            sys.stderr.write("[self-test] FALHA — index_self_check falhou "
                             "(index.yaml sem chave de contrato).\n")
            return 1
        idx1 = _read_file(os.path.join(graph_dir, "index.yaml"))
        cd1 = _extract_block(idx1, "core_drift_index")
        dc1 = _extract_block(idx1, "dependency_cycles")
        ci1 = _extract_block(idx1, "core_index")
        lp1 = _extract_block(idx1, "lens_portal_consultation_index")

        # (a) core_drift_index tem a entrada esperada, com a severidade
        #     PISADA por conteudo (v1.89.0).
        #
        #     Ate a v1.88.0 este assert exigia `medium` — a severidade que a
        #     aritmetica de versao produz para "1 minor behind". Sob a semantica
        #     nova ele estaria certificando o defeito: na fixture, a secao do
        #     briefing que o artefato ancora **nao foi tocada depois dele**, e a
        #     escada de versao sozinha nao sabe disso. `info` e a resposta
        #     honesta — a distancia de versao continua reportada em
        #     `drift_magnitude`; o que deixa de mentir e a severidade.
        if "drift_severity: info" not in cd1:
            sys.stderr.write("[self-test] FALHA (a) — a severidade nao foi "
                             "pisada por conteudo: a secao ancorada nao mudou "
                             "desde o carimbo e o indice ainda escala:\n"
                             + cd1 + "\n")
            return 1
        if "1 minor behind" not in cd1:
            sys.stderr.write("[self-test] FALHA (a) — o piso apagou a "
                             "MAGNITUDE junto com a severidade; a distancia de "
                             "versao tem de continuar reportada:\n" + cd1 + "\n")
            return 1
        if "core/partner-discovery/_engine-decisions-log.md" not in cd1:
            sys.stderr.write("[self-test] FALHA (a) — core_drift_index nao "
                             "aponta o artefato core/ esperado:\n" + cd1 + "\n")
            return 1

        # (b) .db tem edge_empirical_meta / node_core_meta / node_pointed_from_anchors
        con = sqlite3.connect(os.path.join(graph_dir, "brain.db"))
        try:
            n_em = con.execute(
                "SELECT count(*) FROM edge_empirical_meta").fetchone()[0]
            n_cm = con.execute(
                "SELECT count(*) FROM node_core_meta").fetchone()[0]
            n_pa = con.execute(
                "SELECT count(*) FROM node_pointed_from_anchors").fetchone()[0]
            n_drift = con.execute("SELECT count(*) FROM v_core_drift").fetchone()[0]
        finally:
            con.close()
        if not (n_em > 0 and n_cm > 0 and n_pa > 0):
            sys.stderr.write(f"[self-test] FALHA (b) — .db meta vazio: "
                             f"edge_empirical_meta={n_em} node_core_meta={n_cm} "
                             f"node_pointed_from_anchors={n_pa}\n")
            return 1
        if n_drift < 1:
            sys.stderr.write("[self-test] FALHA (b) — v_core_drift vazia.\n")
            return 1

        # (c) cenario de ciclo produz dependency_cycles[] nao-vazio
        if dc1.strip() == "dependency_cycles: []" or "task-a" not in dc1:
            sys.stderr.write("[self-test] FALHA (c) — dependency_cycles vazio "
                             "ou sem o ciclo esperado:\n" + dc1 + "\n")
            return 1

        # (g) v1.64.0 — core_index roster lista os DOIS estados (canonizado +
        #     pre-canonical); prova que o pre-canonical (descartado por
        #     discover_canonized_core) agora tem produtor para o curator.
        if "state: canonized" not in ci1 or "state: pre_canonical" not in ci1:
            sys.stderr.write("[self-test] FALHA (g) — core_index sem os dois "
                             "estados (canonized + pre_canonical):\n" + ci1 + "\n")
            return 1
        if "core/pricing-experiments/notes.md" not in ci1:
            sys.stderr.write("[self-test] FALHA (g) — core_index nao lista o "
                             "artefato pre-canonical esperado:\n" + ci1 + "\n")
            return 1

        # (h) v1.65.0 — lens_portal_consultation_index deterministico: a lente
        #     fixture consultou taxonomy + axis_cross -> complete: true. Torna
        #     5.11.1/2/3 do wave-reviewer contagem de engine, nao cross-ref do LLM.
        if "modeling/wave-2/lens-01-domain.md" not in lp1:
            sys.stderr.write("[self-test] FALHA (h) — lens_portal_consultation_"
                             "index nao lista a lente fixture:\n" + lp1 + "\n")
            return 1
        if "complete: true" not in lp1.lower():
            sys.stderr.write("[self-test] FALHA (h) — lens_portal_consultation_"
                             "index sem complete: true (taxonomy+axis_cross):\n"
                             + lp1 + "\n")
            return 1

        # (e) *_transitions[] sao EMITIDOS (presentes; vazios no run inicial —
        #     sem prev — mas o contrato exige a chave). O guard de contrato ja
        #     falharia; esta asserção documenta a expectativa A2.
        for tkey in ("stale_transitions", "broken_transitions",
                     "resolved_transitions"):
            if not re.search(rf"(?m)^{tkey}\s*:", idx1):
                sys.stderr.write(f"[self-test] FALHA (e) — index.yaml sem a "
                                 f"chave {tkey}.\n")
                return 1

        # (d) idempotencia: segundo rebuild produz blocos byte-identicos
        #     (SO core_drift_index + dependency_cycles; *_transitions sao delta
        #     per-run volatil e NAO entram nesta asserção).
        rebuild(brain_root, apply=True, self_check=True)
        idx2 = _read_file(os.path.join(graph_dir, "index.yaml"))
        cd2 = _extract_block(idx2, "core_drift_index")
        dc2 = _extract_block(idx2, "dependency_cycles")
        ci2 = _extract_block(idx2, "core_index")
        lp2 = _extract_block(idx2, "lens_portal_consultation_index")
        if _norm_selftest(cd1) != _norm_selftest(cd2):
            sys.stderr.write("[self-test] FALHA (d) — core_drift_index nao "
                             "idempotente entre dois rebuilds.\n")
            return 1
        if _norm_selftest(dc1) != _norm_selftest(dc2):
            sys.stderr.write("[self-test] FALHA (d) — dependency_cycles nao "
                             "idempotente entre dois rebuilds.\n")
            return 1
        if _norm_selftest(ci1) != _norm_selftest(ci2):
            sys.stderr.write("[self-test] FALHA (d) — core_index nao "
                             "idempotente entre dois rebuilds (vazamento de "
                             "wall-clock?).\n")
            return 1
        if _norm_selftest(lp1) != _norm_selftest(lp2):
            sys.stderr.write("[self-test] FALHA (d) — lens_portal_consultation_"
                             "index nao idempotente entre dois rebuilds.\n")
            return 1

        # (f) prova de transicao NAO-VAZIA (mudanca de status entre 2 rebuilds)
        ok_tr, msg_tr = _self_test_transitions(scenario)
        if not ok_tr:
            sys.stderr.write("[self-test] FALHA (f) — " + msg_tr + "\n")
            return 1

        # (ay) v1.108.0 — o detector compara ESTRUTURA, e a isencao fecha
        ok_ay, msg_ay = _self_test_structural_comparison(scenario)
        if not ok_ay:
            sys.stderr.write("[self-test] FALHA " + msg_ay + "\n")
            return 1

        # (ax) v1.107.0 — o valor documentado nao quebra o grafo
        ok_ax, msg_ax = _self_test_documented_null(scenario)
        if not ok_ax:
            sys.stderr.write("[self-test] FALHA " + msg_ax + "\n")
            return 1

        # (aw) v1.106.0 — o que EXISTE e envelheceu ganha detector
        ok_aw, msg_aw = _self_test_readiness_reexecution(scenario)
        if not ok_aw:
            sys.stderr.write("[self-test] FALHA " + msg_aw + "\n")
            return 1

        # (av) v1.105.0 — o contador declarado e confrontado com o disco
        ok_av, msg_av = _self_test_declared_count(scenario)
        if not ok_av:
            sys.stderr.write("[self-test] FALHA " + msg_av + "\n")
            return 1

        # (au) v1.104.0 — o teto deixa de empurrar contra a qualidade
        ok_au, msg_au = _self_test_ceiling_exemption(scenario)
        if not ok_au:
            sys.stderr.write("[self-test] FALHA " + msg_au + "\n")
            return 1

        # (at) v1.103.0 — a rodada tem linhagem, e a prosa e conferida
        ok_at, msg_at = _self_test_lineage(scenario)
        if not ok_at:
            sys.stderr.write("[self-test] FALHA " + msg_at + "\n")
            return 1

        # (as) v1.102.0 — a ausencia declarada foi verificada?
        ok_as, msg_as = _self_test_absence_provenance(scenario)
        if not ok_as:
            sys.stderr.write("[self-test] FALHA " + msg_as + "\n")
            return 1

        # (ar) v1.101.0 — o alvo se declara indice, e o nome e conferido
        ok_ar, msg_ar = _self_test_lens_identity(scenario)
        if not ok_ar:
            sys.stderr.write("[self-test] FALHA " + msg_ar + "\n")
            return 1

        # (aq) v1.98.0 — o canal de achados tem VOLTA
        ok_aq, msg_aq = _self_test_finding_channel(scenario)
        if not ok_aq:
            sys.stderr.write("[self-test] FALHA " + msg_aq + "\n")
            return 1

        # (ap) v1.95.0 — os quatro matadores de falso positivo
        ok_ap, msg_ap = _self_test_false_positive_killers(scenario)
        if not ok_ap:
            sys.stderr.write("[self-test] FALHA " + msg_ap + "\n")
            return 1

        # (ao) v1.94.0 — silenciador com P0 aberta
        ok_ao, msg_ao = _self_test_silenced_open_p0(scenario)
        if not ok_ao:
            sys.stderr.write("[self-test] FALHA " + msg_ao + "\n")
            return 1

        # (an) v1.93.0 — ancoras `#dod-*` e `#ac-*` resolvem
        ok_an, msg_an = _self_test_dod_ac_anchors(scenario)
        if not ok_an:
            sys.stderr.write("[self-test] FALHA " + msg_an + "\n")
            return 1

        # (am) v1.92.0 — `superseded` e terminal, `blocked` nao
        ok_am, msg_am = _self_test_terminal_status(branch_scenario)
        if not ok_am:
            sys.stderr.write("[self-test] FALHA " + msg_am + "\n")
            return 1

        # (al) v1.91.0 — aviso preventivo do teto de 50 kB
        ok_al, msg_al = _self_test_substrate_ceiling(scenario)
        if not ok_al:
            sys.stderr.write("[self-test] FALHA " + msg_al + "\n")
            return 1

        # (ak) v1.90.0 — canonizacao parcial, .coreignore e maintained_by
        ok_ch, msg_ch = _self_test_canonization_hygiene(scenario)
        if not ok_ch:
            sys.stderr.write("[self-test] FALHA " + msg_ch + "\n")
            return 1

        # (aj) v1.89.0 — o piso de conteudo na severidade de drift
        ok_df, msg_df = _self_test_drift_content_floor(scenario)
        if not ok_df:
            sys.stderr.write("[self-test] FALHA " + msg_df + "\n")
            return 1

        # (ag) v1.85.0 — mapa raiz vivo sem executor
        ok_ag, msg_ag = _self_test_root_agents_md(scenario)
        if not ok_ag:
            sys.stderr.write("[self-test] FALHA " + msg_ag + "\n")
            return 1

        # (ah) v1.85.0 — integridade do conjunto coeso
        ok_ci, msg_ci = _self_test_cohesive_integrity(scenario)
        if not ok_ci:
            sys.stderr.write("[self-test] FALHA " + msg_ci + "\n")
            return 1

        # (af)(ai) v1.85.0 — type descartado e carimbo dessincronizado
        ok_ss, msg_ss = _self_test_source_type_and_stamp(scenario)
        if not ok_ss:
            sys.stderr.write("[self-test] FALHA " + msg_ss + "\n")
            return 1

        # (ad) v1.85.0 — chave de delivery no layout de branch
        ok_dk, msg_dk = _self_test_delivery_key(branch_scenario)
        if not ok_dk:
            sys.stderr.write("[self-test] FALHA " + msg_dk + "\n")
            return 1

        # (bh) v1.123.0 — `supersedes` emitido, nao escrito a mao
        ok_sup, msg_sup = _self_test_supersedes_emission(scenario)
        if not ok_sup:
            sys.stderr.write("[self-test] FALHA " + msg_sup + "\n")
            return 1

        # (bg) v1.122.0 — contador em prosa vs tabela derivada
        ok_sc, msg_sc = _self_test_synthesis_count(scenario)
        if not ok_sc:
            sys.stderr.write("[self-test] FALHA " + msg_sc + "\n")
            return 1

        # (bf) v1.120.0 — integridade do lastro canonico
        ok_md, msg_md = _self_test_metadata_integrity(scenario)
        if not ok_md:
            sys.stderr.write("[self-test] FALHA " + msg_md + "\n")
            return 1

        # (bd)(be) v1.120.0 — fonte sem arquivo e bloco nao declarado
        ok_sk, msg_sk = _self_test_source_kinds_and_blocks(scenario)
        if not ok_sk:
            sys.stderr.write("[self-test] FALHA " + msg_sk + "\n")
            return 1

        # (bc) v1.120.0 — taxonomia de warning bidirecional (reflexivo)
        ok_wt, msg_wt = _self_test_warning_taxonomy()
        if not ok_wt:
            sys.stderr.write("[self-test] FALHA " + msg_wt + "\n")
            return 1

        # (ab)(ac)(bb) v1.85.0/v1.120.0 — vazio declarado, mapa inline e as
        # duas formas que o extrator passou a ler
        ok_fm, msg_fm = _self_test_frontmatter_dialects(scenario)
        if not ok_fm:
            sys.stderr.write("[self-test] FALHA " + msg_fm + "\n")
            return 1

        # (aa) v1.85.0 — `check` e read-only de fato
        ok_ro, msg_ro = _self_test_check_is_readonly(scenario)
        if not ok_ro:
            sys.stderr.write("[self-test] FALHA " + msg_ro + "\n")
            return 1

        # (u)(v)(w)(x) v1.84.0 — semantica de status 1.8
        ok_st, msg_st = _self_test_status_semantics(scenario)
        if not ok_st:
            sys.stderr.write("[self-test] FALHA " + msg_st + "\n")
            return 1

        # (y)(z) v1.84.0 — colisao de slug, target_class e wave_counter_drift
        ok_tc, msg_tc = _self_test_target_class_and_waves(scenario)
        if not ok_tc:
            sys.stderr.write("[self-test] FALHA " + msg_tc + "\n")
            return 1

        # (i) v1.67.0 — SECTION-ANCHOR DRIFT: cura determinística proposta
        ok_sa, msg_sa = _self_test_section_anchor(scenario)
        if not ok_sa:
            sys.stderr.write("[self-test] FALHA (i) — " + msg_sa + "\n")
            return 1

        # (k) v1.71.0 — canonical_divergences_index EMITIDO na fixture
        #     trunk-only: chave de contrato TOTAL, vazia numa sessao de trunk.
        cdi1 = _extract_block(idx1, "canonical_divergences_index")
        if "shadowed_in_branch: []" not in cdi1:
            sys.stderr.write("[self-test] FALHA (k) — canonical_divergences_"
                             "index ausente/nao-vazio num projeto trunk-only:\n"
                             + cdi1 + "\n")
            return 1
        # (l) v1.71.0 — extras do namespace `core:` projetados no node_index
        core_entry = _extract_node_entry(
            idx1, "core:cd-partner-discovery-engine-decisions-log")
        for field in ("core_artifact_id:", "core_kind:", "canonical_topic:",
                      "pointed_from_briefing: true", "pointed_from_anchors:",
                      "incoming_anchors_count: 1", "outgoing_anchors_count: 0",
                      "validation_errors: []", "validation_warnings: []"):
            if field not in core_entry:
                sys.stderr.write("[self-test] FALHA (l) — node_index[core:*] "
                                 f"sem `{field}`:\n" + core_entry + "\n")
                return 1

        # (m) v1.71.0 — pacote de branch (fixture branch-track/, 2 variantes)
        ok_bt, msg_bt = _self_test_branch_track(branch_scenario)
        if not ok_bt:
            sys.stderr.write("[self-test] FALHA (m) — " + msg_bt + "\n")
            return 1

        # --- v1.74.0: os detectores de "sintaxe valida, semantica perdida" ---
        #
        # Cada grupo assere DUAS coisas: que o detector PEGA o caso plantado, e
        # (onde ha contraprova na fixture) que ele NAO acusa a forma correta. Um
        # detector que nunca pode acusar nada e indistinguivel de um detector que
        # nunca dispara — a mesma classe que estes grupos existem para fechar.
        warns = {(w["path"], w["warning"].split(":")[0])
                 for w in (rep1.get("gate") or {}).get("frontmatter_warnings", [])}
        warn_paths = {}
        for w in (rep1.get("gate") or {}).get("frontmatter_warnings", []):
            warn_paths.setdefault(w["warning"].split(":")[0], set()).add(w["path"])

        def _need(kind, path, group):
            if (path, kind) not in warns:
                sys.stderr.write(
                    f"[self-test] FALHA ({group}) — `{kind}` nao emitido para "
                    f"{path}. Emitidos: {sorted(warn_paths.get(kind, []))}\n")
                return False
            return True

        # --- v1.77.0: canal de achado + identidade de aresta ---
        con_r = sqlite3.connect(os.path.join(graph_dir, "brain.db"))
        try:
            fr = list(con_r.execute(
                "SELECT m.finding_ref, e.to_path, e.target_section, e.status, "
                "m.finding_state FROM edges e "
                "LEFT JOIN edge_finding_meta m ON m.edge_id = e.id "
                "WHERE e.type='finding_returned_to' ORDER BY m.finding_ref"))
        finally:
            con_r.close()

        # (r) o EdgeType da v1.76.0 era INERTE (nenhum extrator o produzia) e
        #     o CHECK da tabela o recusava — um manual_edge desse tipo derrubava
        #     o rebuild com IntegrityError. Aqui ele materializa de fato.
        if len(fr) != 3:
            sys.stderr.write(
                "[self-test] FALHA (r) — esperava 3 edges finding_returned_to, "
                f"veio {len(fr)}: {fr}\n")
            return 1
        refs = [row[0] for row in fr]
        if refs != ["finding-001", "finding-002", "finding-003"]:
            sys.stderr.write(f"[self-test] FALHA (r) — finding_ref nao extraido "
                             f"(vocabulario fechado de _list_of_maps?): {refs}\n")
            return 1

        # (s) IDENTIDADE DA ARESTA: finding-001 aponta o artefato INTEIRO e
        #     finding-002 aponta uma SECAO dele. Ate a v1.76.1 os dois colidiam
        #     na chave de dedup e um sumia em silencio — o §6 do
        #     ANCHOR_RESOLUTION_PROTOCOL exige DOIS edges.
        same_target = [r for r in fr
                       if r[1] == "modeling/wave-2/lens-01-domain.md"]
        if len(same_target) != 2:
            sys.stderr.write(
                "[self-test] FALHA (s) — duas ancoras da mesma origem para o "
                "mesmo destino (uma com secao, uma sem) deveriam produzir 2 "
                f"edges; vieram {len(same_target)}\n")
            return 1
        if sorted(bool(r[2]) for r in same_target) != [False, True]:
            sys.stderr.write("[self-test] FALHA (s) — os 2 edges deveriam "
                             "diferir por target_section\n")
            return 1

        # (t) `recusado` SEM racional e normalizado para `aberto` — recusa sem
        #     racional nao e recusa, e omissao com aparencia de decisao.
        by_ref = {r[0]: r for r in fr}
        if by_ref["finding-002"][4] != "recusado":
            sys.stderr.write("[self-test] FALHA (t) — recusa COM racional "
                             "deveria permanecer `recusado`\n")
            return 1
        if by_ref["finding-003"][4] != "aberto":
            sys.stderr.write("[self-test] FALHA (t) — recusa SEM racional "
                             "deveria normalizar para `aberto`\n")
            return 1
        # contraprova: finding_returned_to nao envelhece por mtime
        if by_ref["finding-003"][3] != "valid":
            sys.stderr.write("[self-test] FALHA (t) — finding_returned_to para "
                             "artefato existente deveria ser `valid`\n")
            return 1

        # (n) zero-extraction: a chave em dialeto ilegivel produz 0 entradas.
        #
        # v1.120.0 — o SUJEITO do grupo mudou. Ate a v1.119.0 era `sources` em
        # YAML de fluxo; agora o fluxo e LIDO, e quem sustenta o detector e a
        # sub-chave fora do vocabulario fechado (`consumers` com
        # `caminho`/`tipo`). Trocar o sujeito e mais honesto que apagar o
        # grupo: o detector nao foi desligado, foi estreitado ao que ainda e
        # genuinamente ilegivel.
        if not _need("frontmatter_zero_extraction",
                     "briefing/parts/05-zero-extract.md", "n"):
            return 1
        zx = [w for w in (rep1.get("gate") or {}).get("frontmatter_warnings", [])
              if w["path"] == "briefing/parts/05-zero-extract.md"
              and "frontmatter_zero_extraction" in w["warning"]]
        # contraprova 1: a forma CORRETA (bloco indentado) nao pode ser acusada.
        if any("must_read_together_with" in w["warning"] for w in zx):
            sys.stderr.write("[self-test] FALHA (n) — detector acusou a forma "
                             "CORRETA (bloco indentado):\n"
                             + "\n".join(w["warning"] for w in zx) + "\n")
            return 1
        # contraprova 2: a forma agora LIDA (fluxo) tambem nao.
        if any("`sources`" in w["warning"] for w in zx):
            sys.stderr.write("[self-test] FALHA (n) — detector acusou a "
                             "sequencia de fluxo, que o extrator passou a ler "
                             "na v1.120.0:\n"
                             + "\n".join(w["warning"] for w in zx) + "\n")
            return 1
        # e o sujeito atual precisa ser o que sobra: `consumers`.
        if not any("`consumers`" in w["warning"] for w in zx):
            sys.stderr.write("[self-test] FALHA (n) — a chave em dialeto "
                             "ilegivel (`consumers`, vocabulario fechado) nao "
                             "foi acusada; o grupo ficou sem sujeito.\n")
            return 1

        # (o) chave YAML de topo duplicada (`status` 2x, valores divergentes).
        if not _need("duplicate_frontmatter_key",
                     "briefing/parts/06-dup-key.md", "o"):
            return 1

        # (ba) v1.115.0 — R1: `transversal_bindings` produz ARESTA, e a
        # familia `harness_refs` existe.
        #
        # A pergunta que denunciou este campo e a mesma que denunciou os outros
        # quatro contratos de uma ponta so, e ela e feita do outro lado:
        # **"quantas arestas isso produziu?"** — a resposta era `0`, tres
        # rodadas seguidas, com o campo declarado, o revisor cobrando e o
        # schema documentando.
        _eg = _read_file(os.path.join(brain_root, "_graph", "edges.yaml"))
        _tb = [l for l in _eg.splitlines()
               if "core/security/identity-auth-session.md" in l]
        if not _tb:
            sys.stderr.write(
                "[self-test] FALHA (ba) — `transversal_bindings.security."
                "anchor_to` NAO produziu aresta. O campo existe no schema "
                "desde a v1.52.0 e o `spec-reviewer` o cobra como `high`; sem "
                "a aresta, o §5.12 (`nunca varrer core/ a mao`) fica "
                "INEXECUTAVEL — o revisor e mandado usar uma rota que nao "
                "existe.\n")
            return 1
        if "harness_ref" not in _eg:
            sys.stderr.write(
                "[self-test] FALHA (ba) — a familia `harness_refs` nao "
                "materializou `harness_ref`. A Lente 21 e PRIMARIA de toda "
                "fatia estocastica e continuava ancorada em `nfr_refs` por "
                "aproximacao.\n")
            return 1
        # CONTRAPROVA — o leitor nao inventa aresta onde nao ha `anchor_to`.
        # `p0_measures_lifted`/`signal_contracts` sao PROSA e vivem no mesmo
        # sub-bloco; um leitor guloso os transformaria em alvo.
        if any("sessao expira" in l or "carrega tenant_id" in l
               for l in _eg.splitlines()):
            sys.stderr.write(
                "[self-test] FALHA (ba) CONTRAPROVA — texto de "
                "`p0_measures_lifted`/`signal_contracts` virou alvo de "
                "aresta: o leitor esta pegando o sub-bloco inteiro em vez de "
                "`anchor_to[]`.\n")
            return 1

        # (bi) v1.140.0 — a ESTRADA da decisao transversal de lente.
        #
        # O plugin tinha DOIS canais para uma decisao de modelagem chegar ao
        # codigo, e so um funcionava. O ADR carrega id em todo hop (gate ->
        # `adr_refs[]` -> `adr_ref` -> spec -> task). O eixo de DAG parava na
        # lente: a spec ancora uma **secao**, e a secao **nao carrega o
        # `axis_id`**. Medido em v1.139.0: `axis_id` com ZERO ocorrencias em
        # `schemas/sdd/`, `agents/sdd/`, `agents/implementing/` e
        # `skills/spec|task|implement`.
        if "decision_ref" not in _eg:
            sys.stderr.write(
                "[self-test] FALHA (bi) — a familia `decision_refs` nao "
                "materializou `decision_ref`. Sem a aresta, a decisao "
                "transversal de lente continua sem estrada: ela so viaja se "
                "alguma fatia acertar de ancorar a secao exata onde ela mora, "
                "e acertar nao e mecanismo.\n")
            return 1
        # v1.142.0 — nao basta a aresta EXISTIR: ela precisa ser do tipo certo.
        # Ate a v1.141.0 este lift emitia `empirical_anchor` para uma LENTE —
        # uma aresta certa de forma e **falsa de afirmacao**, porque o destino
        # canonico daquele tipo e `core/`. A assercao passava mesmo assim.
        # O `to` do edge NAO carrega a secao — ela vive em `target_section`.
        # A primeira versao desta assercao passava a secao concatenada e por
        # isso NUNCA achava o bloco: `_blk_lift` vinha `None` e o teste passava
        # **por nao encontrar nada**, que e o defeito que esta release inteira
        # persegue. O `None` agora tambem falha.
        _blk_lift = _edge_block(_eg, "sdd/slice-tb.md",
                                "modeling/wave-2/lens-01-domain.md",
                                "#obrigacao-liftada-por-fatia")
        if _blk_lift is None:
            sys.stderr.write(
                "[self-test] FALHA (bi) — o edge do lift `lens_decisions` nao "
                "foi encontrado na projecao. Uma assercao que nao acha o alvo "
                "passa por vacuidade.\n")
            return 1
        if _blk_lift.get("type") != "decision_ref":
            sys.stderr.write(
                "[self-test] FALHA (bi) — o lift de `lens_decisions` emitiu "
                "`%s` em vez de `decision_ref`. O alvo e uma LENTE; "
                "`empirical_anchor` declara consumo de verdade empirica de "
                "`core/` e seria uma aresta certa com afirmacao falsa.\n"
                % _blk_lift.get("type"))
            return 1
        if not any("obrigacao-liftada-por-fatia" in l for l in _eg.splitlines()):
            sys.stderr.write(
                "[self-test] FALHA (bi) — `transversal_bindings.lens_decisions."
                "anchor_to` NAO produziu aresta. O sub-bloco e mapa nomeado "
                "por desenho, justamente porque a unica sub-estrutura em forma "
                "de LISTA deste campo (`empirical[]`) nunca produziu aresta "
                "apesar de a documentacao prometer.\n")
            return 1
        # CONTRAPROVA — `obligations_lifted` e PROSA e vive no mesmo sub-bloco;
        # um leitor guloso a transformaria em alvo, como a contraprova de (ba)
        # ja protege para `p0_measures_lifted`.
        if any("estados obrigatorios" in l for l in _eg.splitlines()):
            sys.stderr.write(
                "[self-test] FALHA (bi) CONTRAPROVA — texto de "
                "`obligations_lifted` virou alvo de aresta: o leitor esta "
                "pegando o sub-bloco inteiro em vez de `anchor_to[]`.\n")
            return 1

        # (bm) v1.144.0 — `frontend_profile.anchor_to[]` produz ARESTA.
        #
        # O R1 sobrevivendo num campo VIZINHO ao que foi curado. Ate a
        # v1.143.0, `frontend_profile` tinha ZERO ocorrencias em `hooks/`: o
        # campo existia no schema desde a v1.51.0, o `spec-reviewer` §5.11
        # cobrava fidelidade contra a art-direction canonizada, e o motor nao
        # lia o bloco. A cura de `transversal_bindings` (v1.115.0/v1.142.0) nao
        # foi estendida ao vizinho — exatamente como o filtro de comentario da
        # linha ~1531 nao tinha sido estendido ao scan de headings.
        #
        # Sem esta aresta, "que fatias reivindicaram esta pagina?" nao tem rota,
        # e o `surface_coverage` nasceria reportando zero em todo projeto —
        # um zero de instrumento indistinguivel de um zero de saude.
        _blk_fp = _edge_block(_eg, "sdd/slice-tb.md",
                              "core/art-direction/pages/fixture-landing.md")
        if _blk_fp is None:
            sys.stderr.write(
                "[self-test] FALHA (bm) — `frontend_profile.anchor_to` NAO "
                "produziu aresta. Uma assercao que nao acha o alvo passaria "
                "por vacuidade; este `None` falha de proposito (a licao da "
                "v1.142.0).\n")
            return 1
        if _blk_fp.get("type") != "empirical_anchor":
            sys.stderr.write(
                "[self-test] FALHA (bm) — o `anchor_to` do perfil frontend "
                "emitiu `%s` em vez de `empirical_anchor`. O alvo E um node "
                "`core/`, e o tipo precisa dizer isso.\n"
                % _blk_fp.get("type"))
            return 1
        # A procedencia vive em `evidence.discovery_kind` (indentacao 6), e o
        # helper `_edge_block` le so a indentacao 4 — ler pelo helper devolveria
        # `None` e a assercao passaria por vacuidade. Ler do bloco CRU.
        _raw_fp = next((b for b in re.split(r"(?m)^  - id:", _eg)[1:]
                        if "core/art-direction/pages/fixture-landing.md" in b),
                       "")
        if "discovery_kind: frontend_profile" not in _raw_fp:
            sys.stderr.write(
                "[self-test] FALHA (bm) — `evidence.discovery_kind` nao veio "
                "`frontend_profile`. Sem a procedencia certa, a aresta do "
                "perfil frontend fica indistinguivel da de "
                "`transversal_bindings`, e a pergunta \"quem reivindicou esta "
                "pagina?\" volta a nao ter resposta.\n")
            return 1
        # CONTRAPROVA 1 — o slug NU de lente e EXCLUSAO DECLARADA, nao descarte
        # silencioso. Ele nao e enderecavel e emitiria `broken` por construcao;
        # a lente tem canal proprio e tipado em `anchor_refs.{family}[]`.
        if _edge_block(_eg, "sdd/slice-tb.md", "lens-06-ui-macro") is not None:
            sys.stderr.write(
                "[self-test] FALHA (bm) CONTRAPROVA — o slug nu "
                "`lens-06-ui-macro` virou aresta. Alvo nao-enderecavel produz "
                "`broken` por construcao, e um `broken` fabricado pelo proprio "
                "motor treina o operador a ignorar a classe inteira.\n")
            return 1
        # CONTRAPROVA 2 — `navigation_transformation` e PROSA no mesmo bloco.
        if any("hamburger" in l for l in _eg.splitlines()):
            sys.stderr.write(
                "[self-test] FALHA (bm) CONTRAPROVA — texto de "
                "`navigation_transformation` virou alvo de aresta: o leitor "
                "esta pegando o bloco inteiro em vez de `anchor_to[]`.\n")
            return 1

        # (bl) v1.142.0 — comentario YAML NAO e secao.
        #
        # Medido em campo antes da cura: **43 avisos `high`, 40 deles
        # `duplicate_section_slug`, em 24 arquivos** — e a particao mostrou que
        # **72 linhas** vinham de comentario YAML contra 65 de heading de prosa,
        # com **9 dos 24 arquivos tendo o comentario como UNICA origem**.
        #
        # O que tornava isto pior que ruido: a cura prescrita era *"desambiguar
        # o heading no DESTINO"*, e em um terco dos arquivos **essa acao nao
        # existia**. Um aviso `high` cuja cura nao se aplica treina o operador a
        # ignorar `high`.
        _dups_lente = [w for w in (rep1.get("gate") or {}).get(
                           "frontmatter_warnings", [])
                       if "duplicate_section_slug" in w.get("warning", "")
                       and "lens-01-domain" in w.get("path", "")]
        _sujos = [w for w in _dups_lente
                  if any(t in w["warning"]
                         for t in ("type-empirical", "description",
                                   "duplicate_section_slug: \n",
                                   "duplicate_section_slug: "))
                  and ("type-empirical" in w["warning"]
                       or w["warning"].rstrip().endswith(":"))]
        if _sujos:
            sys.stderr.write(
                "[self-test] FALHA (bl) — comentario YAML foi lido como secao: "
                + "; ".join(w["warning"] for w in _sujos) + "\n"
                "A cura prescrita para este aviso e desambiguar o heading no "
                "destino, e aqui NAO HA heading para desambiguar — seguir a "
                "instrucao significaria editar documentacao para satisfazer um "
                "detector que a leu errado.\n")
            return 1

        # (bk) v1.141.0 — as TRES contagens da decisao transversal.
        #
        # O denominador e o conjunto que a LENTE declarou transversal, nunca o
        # catalogo de 1.546 eixos: um detector sobre o catalogo inteiro
        # dispararia em quase todo o corpus, e um contra-cheque que dispara em
        # 92% do corpus **nao e contra-cheque, e ruido**.
        _ix = _read_file(os.path.join(brain_root, "_graph", "index.yaml"))
        _m_tdi = re.search(
            r"^transversal_decision_index:\n"
            r"\s+declared:\s*(\d+)\n\s+cited:\s*(\d+)\n\s+waived:\s*(\d+)",
            _ix, re.M)
        if not _m_tdi:
            sys.stderr.write(
                "[self-test] FALHA (bk) — `transversal_decision_index` ausente "
                "da projecao. Sem as tres contagens, `uncited` seria um numero "
                "sem denominador — exatamente o que esta release existe para "
                "nao fazer.\n")
            return 1
        _dec, _cit, _wai = (int(x) for x in _m_tdi.groups())
        if _dec < 2 or _cit != 1:
            sys.stderr.write(
                "[self-test] FALHA (bk) — a fixture declara DUAS decisoes "
                "transversais e a spec cita UMA; lido declared=%d cited=%d. "
                "As duas pontas sao lidas de blocos diferentes (a lente pelo "
                "`transversal_decisions[]`, a spec pelo "
                "`transversal_bindings.lens_decisions.axis_ids`), e o teste so "
                "prova o canal se as DUAS forem exercitadas.\n" % (_dec, _cit))
            return 1
        # CONTRAPROVA — o `uncited` NOMEIA, nunca so conta. Um numero sem os
        # nomes e incobravel: o operador nao tem o que procurar.
        if "lens-01.fixture-decisao-nao-citada" not in _ix:
            sys.stderr.write(
                "[self-test] FALHA (bk) CONTRAPROVA — a decisao declarada e "
                "NAO citada nao aparece nomeada em `uncited`. Uma contagem sem "
                "os nomes nao e acionavel.\n")
            return 1
        # CONTRAPROVA 2 — a decisao CITADA nao pode aparecer em `uncited`.
        if re.search(r"uncited:\n(?:\s+- .*\n)*\s+- .*fixture-decisao-transversal",
                     _ix):
            sys.stderr.write(
                "[self-test] FALHA (bk) CONTRAPROVA — a decisao efetivamente "
                "citada pela fatia foi listada como nao-citada: o leitor do "
                "lado `cited` nao esta casando os ids.\n")
            return 1

        # (bn) v1.144.0 — a COBERTURA DE SUPERFICIE sai da projecao.
        #
        # A pergunta que o plugin nao sabia fazer: "o produto tem N telas e o
        # recorte produziu M fatias — quantas telas nenhuma fatia
        # reivindicou?". Medido num corpus de 26 fatias: 16 de 19 fatias que
        # construiram tela nao ancoraram lente de superficie nenhuma.
        _m_sci = re.search(
            r"^surface_coverage_index:\n"
            r"  universe_source: (.+)\n"
            r"  universe_size: (\d+)\n"
            r"  claimed: (.+)\n", _ix, re.M)
        if not _m_sci:
            sys.stderr.write(
                "[self-test] FALHA (bn) — `surface_coverage_index` ausente da "
                "projecao.\n")
            return 1
        _src, _sz, _cl = (g.strip() for g in _m_sci.groups())
        # A fixture canoniza DUAS paginas e UMA e reivindicada. Se este ramo
        # nao rodar, a medicao subiria com o ramo de medir NUNCA exercitado —
        # que e a propria classe que esta release existe para fechar.
        if _src != "core_wireframes" or _sz != "2" or _cl != "1":
            sys.stderr.write(
                "[self-test] FALHA (bn) — esperado universe_source="
                "core_wireframes / universe_size=2 / claimed=1; lido %s/%s/%s. "
                "O denominador vem do inventario human-gated de "
                "`core/wireframes/`, e o numerador da aresta que o "
                "`frontend_profile.anchor_to[]` passou a produzir.\n"
                % (_src, _sz, _cl))
            return 1
        if not re.search(r"(?m)^  unclaimed:\n    - checkout$", _ix):
            sys.stderr.write(
                "[self-test] FALHA (bn) — a pagina que NENHUMA fatia "
                "reivindicou nao aparece NOMEADA em `unclaimed`. Uma contagem "
                "sem os nomes nao e acionavel: o operador nao tem o que "
                "procurar.\n")
            return 1
        # a fatia que constroi tela e nao abriu a lente aparece NOMEADA.
        if "sdd/slice-tb.md" not in (re.search(
                r"(?m)^  slices_surface_unanchored:\n((?:    - .*\n)*)",
                _ix) or [None, ""])[1]:
            sys.stderr.write(
                "[self-test] FALHA (bn) — a fatia com `frontend_required: "
                "true` e ZERO ancoras de superficie nao foi listada. E o "
                "contador de corpus do `surface_lens_unanchored`.\n")
            return 1
        _un = re.search(r"(?m)^  slices_surface_unanchored:\n((?:    - .*\n)*)",
                        _ix).group(1)
        # CONTRAPROVA 1 — a fatia que ABRIU a lente de superficie sai CALADA.
        if "slice-fe-ok" in _un:
            sys.stderr.write(
                "[self-test] FALHA (bn) CONTRAPROVA — a fatia que ancorou "
                "`lens-06-ui-macro` foi acusada. Um detector que acusa o "
                "estado correto e desligado na primeira rodada.\n")
            return 1
        # CONTRAPROVA 2 — a fatia que declarou `false` EXPLICITO sai calada, e
        # nao conta como omissao.
        if "slice-fe-none" in _un:
            sys.stderr.write(
                "[self-test] FALHA (bn) CONTRAPROVA — a fatia que declarou "
                "`frontend_required: false` foi acusada de nao ancorar "
                "superficie. Ela afirmou que nao tem superficie.\n")
            return 1
        if not re.search(r"(?m)^  slices_frontend_undeclared: 0$", _ix):
            sys.stderr.write(
                "[self-test] FALHA (bn) CONTRAPROVA — `false` explicito esta "
                "sendo contado como campo OMITIDO. A distincao entre afirmar e "
                "silenciar e a razao de a flag existir.\n")
            return 1

        # (bo) v1.147.0 — todo tema DECLARADO canonizavel tem escritor no motor.
        #
        # O mapa `_TOPIC_MAINTAINER`/`_TOPIC_WRITER` e mantido A MAO e nao tinha
        # detector. Medido na v1.103.0: **6 topicos** com capacidade escritora
        # reportados como `manual` — e `manual`, para quem le o indice, significa
        # *"nao ha comando; e no bracinho"*, que e falso e desanimador na mesma
        # medida. Medido de novo na v1.146.0: **6 outra vez**, com membros
        # novos (ontology, benchmark, stack_strategy, launch_strategy, readiness,
        # design_system). Toda release que criou um tema acrescentou a capacidade
        # e esqueceu a linha.
        #
        # O guarda compara duas coisas ESTRUTURADAS — a tabela de topics do
        # `/canonize` e os dois mapas deste arquivo — em vez de julgar prosa.
        _plugin_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        _sem_escritor = topics_without_writer(_plugin_root)
        if _sem_escritor:
            sys.stderr.write(
                "[self-test] FALHA (bo) — tema(s) declarado(s) canonizavel(is) "
                "sem escritor no motor: %s. Eles reportam `written_by: manual` "
                "no core_index, e `manual` significa para quem le que nao ha "
                "comando — o que e falso quando a capacidade existe.\n"
                % ", ".join(_sem_escritor))
            return 1
        # CONTRAPROVA 1 — o guarda precisa ENXERGAR a tabela. Uma lista vazia de
        # temas declarados faria a assercao passar por vacuidade, que e o defeito
        # que esta familia de guardas existe para nao cometer.
        _declarados = declared_canonical_topics(_plugin_root)
        if len(_declarados) < 10:
            sys.stderr.write(
                "[self-test] FALHA (bo) — o parser leu %d temas da tabela do "
                "`/canonize` (esperado >= 10). Uma tabela ilegivel faz o guarda "
                "passar por vacuidade.\n" % len(_declarados))
            return 1
        # CONTRAPROVA 2 — os temas GENERICOS sao isencao DECLARADA, nao acerto.
        # `empirical_proof` e `freeform` sao pastas que o operador cria via
        # `/empirical`, e o escritor delas e ele.
        if not _TOPIC_WRITER_EXEMPT <= _declarados:
            sys.stderr.write(
                "[self-test] FALHA (bo) CONTRAPROVA — os temas genericos "
                "(%s) nao foram encontrados na tabela; a isencao esta apontando "
                "para nada e deixaria de proteger o que deveria.\n"
                % ", ".join(sorted(_TOPIC_WRITER_EXEMPT)))
            return 1

        # (bj) v1.140.0 — o catalogo de EdgeType vive em TRES lugares mantidos
        # a mao: `EDGE_TYPES`, o CHECK do SQLite e a tabela do
        # `schemas/_graph/edge-schema.md`. Medido nesta release: o motor tinha
        # 28 e a tabela listava 25 — `harness_ref`, `implements` e
        # `finding_closed_by` nunca chegaram la.
        #
        # Este guarda confronta as DUAS fontes que vivem neste arquivo. A
        # terceira (o `.md`) e conferida pelo `/plugin-coherence-check`.
        _m_chk = re.search(r"CHECK \(type IN \((.*?)\)\),", DDL, re.S)
        _check_types = set(re.findall(r"'([a-z_]+)'", _m_chk.group(1) if _m_chk else ""))
        if _check_types != set(EDGE_TYPES):
            _falta = sorted(set(EDGE_TYPES) - _check_types)
            _sobra = sorted(_check_types - set(EDGE_TYPES))
            sys.stderr.write(
                "[self-test] FALHA (bj) — `EDGE_TYPES` e o CHECK do SQLite "
                "divergem. Um tipo no set e ausente do CHECK faz a aresta "
                "MORRER na gravacao (IntegrityError); o inverso deixa o CHECK "
                "aceitar o que o motor nunca emite.\n"
                "  no set e fora do CHECK: %s\n"
                "  no CHECK e fora do set: %s\n" % (_falta, _sobra))
            return 1

        # (bq) v1.153.0 — a COBERTURA POR LENTE sai da projecao, com os DOIS
        # numeros separados e o denominador capaz de dizer "nao medi".
        #
        # O `surface_coverage_index` (bn) mede UM eixo. Este mede os 32 — e o
        # numero que ele produz e o que um relatorio de campo produziu A MAO:
        # 165 pares (fatia, lente) em 26 fatias, com sete lentes em 3% e a
        # onda 7 inteira nesse patamar. *A diferenca entre um relatorio e um
        # gate e que o relatorio envelhece.*
        _lci_txt = idx1[idx1.index("lens_coverage_index:"):] \
            if "lens_coverage_index:" in idx1 else ""
        if not _lci_txt:
            sys.stderr.write("[self-test] FALHA (bq) — `lens_coverage_index` "
                             "ausente da projecao.\n")
            return 1

        def _lci_lens(n):
            m = re.search(r"    - lens: %d\n      anchored_by: (\d+)\n"
                          r"      slices_touching: (\S+)\n" % n, _lci_txt)
            return (int(m.group(1)), m.group(2)) if m else (None, None)

        # A FONTE primeiro. Se o mapa do plugin nao for lido, `governs` sai
        # vazio para as 32 e todo denominador vira `null` — e "null em todas"
        # e indistinguivel de "o projeto nao declarou territorio nenhum".
        if "governs_source: _core/LENS_TERRITORY_MAP.md" not in _lci_txt:
            sys.stderr.write(
                "[self-test] FALHA (bq) — `governs_source` nao resolveu o mapa "
                "do plugin. Sem ele o denominador e `null` nas 32, e isso e "
                "indistinguivel de um projeto que nao declarou territorio.\n")
            return 1
        # O TOTAL INDEPENDENTE (`EMPTY_EXTRACTION_INVARIANT`): sem ele,
        # `distinct_pairs: 0` nao se distingue de "a varredura nao rodou".
        _m_corp = re.search(r"^  corpus_size: (\d+)$", _lci_txt, re.M)
        if not _m_corp or int(_m_corp.group(1)) == 0:
            sys.stderr.write(
                "[self-test] FALHA (bq) — `corpus_size` ausente ou zero. Ele e "
                "o total independente contra o qual conferir se a varredura "
                "rodou; sem ele, zero pares e zero saude sao o mesmo numero.\n")
            return 1
        # NUMERADOR — derivavel hoje, sem campo novo: a fatia ancora lens-06.
        _a6, _t6 = _lci_lens(6)
        if _a6 != 1:
            sys.stderr.write("[self-test] FALHA (bq) — lens-06 com "
                             "anchored_by=%s (esperado 1). O numerador sai de "
                             "`anchor_refs`, o bloco ESTRUTURADO que produz a "
                             "aresta — nunca de varredura de texto.\n" % _a6)
            return 1
        # DENOMINADOR — a fatia declara `touches: user_surface`, que lens-06
        # governa como `primary`.
        if _t6 != "1":
            sys.stderr.write("[self-test] FALHA (bq) — lens-06 com "
                             "slices_touching=%s (esperado 1). Se vier `null`, "
                             "as sub-chaves de `touches[]` nao entraram no "
                             "vocabulario FECHADO do `_list_of_maps` e o bloco "
                             "nao existe para o motor.\n" % _t6)
            return 1
        # CONTRAPROVA 1 — a segunda classe (`persistence_schema`, declarada A
        # MAO) tambem conta. Sem ela, um denominador que so lesse a rota
        # `derived_from_territory_map` passaria.
        _a3, _t3 = _lci_lens(3)
        if _t3 != "1":
            sys.stderr.write("[self-test] FALHA (bq) CONTRAPROVA — a classe "
                             "declarada A MAO (`evidence: declared_by_author`) "
                             "nao contou: lens-03 slices_touching=%s.\n" % _t3)
            return 1
        # CONTRAPROVA 2 — ZERO e NULL sao coisas diferentes, e esta e a
        # discriminacao que decide se o indice informa alguma coisa. lens-01
        # governa `domain_model`, que NENHUMA fatia toca: o denominador tem de
        # ser `0` MEDIDO, nao `null`. Um indice que colapsasse os dois diria
        # "nao medi" sobre tudo que deu zero, que e o pior dos dois mundos.
        _a1, _t1 = _lci_lens(1)
        if _t1 != "0":
            sys.stderr.write(
                "[self-test] FALHA (bq) CONTRAPROVA — lens-01 governa "
                "`domain_model`, que nenhuma fatia da fixture toca, e o "
                "denominador saiu `%s` em vez de `0`. Medido-e-zero nao pode "
                "colapsar com nao-medido.\n" % _t1)
            return 1
        # CONTRAPROVA 3 — `secondary` NAO entra no denominador. lens-09
        # (variabilidade) e secundaria em `user_surface`, que a fixture toca;
        # se ela contasse, o gate aceitaria uma fatia que ancorou a lente
        # errada e a cobranca deixaria de significar alguma coisa.
        _a9, _t9 = _lci_lens(9)
        if _t9 != "0":
            sys.stderr.write(
                "[self-test] FALHA (bq) CONTRAPROVA — lens-09 e `secondary` em "
                "`user_surface` e entrou no denominador (%s). O gate conta "
                "`primary`: ancorar a lente que so CONSULTA o artefato nao e "
                "olhar para ele.\n" % _t9)
            return 1

        # (bp-e2e) v1.151.0 — a aresta `implements` EXISTE de fato no grafo.
        #
        # O censo abaixo prova que ALGUM caminho do motor cita o tipo; esta
        # assercao prova que ele CHEGA na projecao. Sao coisas diferentes e ja
        # divergiram no plugin: o `_is_non_file_source` poderia engolir a fonte
        # antes do despacho, e o censo continuaria verde.
        _blk_impl = _edge_block(_eg, "sdd/slice-tb.md",
                                "driftfix-app/backend/auth/session.go")
        if _blk_impl is None:
            sys.stderr.write(
                "[self-test] FALHA (bp) — `sources[].kind: code` NAO produziu "
                "aresta. A relacao spec -> CODIGO e a que a v1.115.0 declarou "
                "estar curando e seguiu invisivel por 36 releases; uma "
                "assercao que nao acha o alvo passaria por vacuidade, entao "
                "este `None` falha de proposito.\n")
            return 1
        if _blk_impl.get("type") != "implements":
            sys.stderr.write(
                "[self-test] FALHA (bp) — a fonte `kind: code` emitiu `%s` em "
                "vez de `implements`.\n" % _blk_impl.get("type"))
            return 1
        # O alvo nao e `.md`: tem de cair em `exists_unindexed` — valido, sem
        # mtime comparavel, portanto NUNCA stale. Se virar `broken`, o motor
        # esta exigindo Markdown de um arquivo de codigo; se virar `stale`, ele
        # inventou uma linha de base que nao existe.
        if _blk_impl.get("target_class") != "exists_unindexed":
            sys.stderr.write(
                "[self-test] FALHA (bp) — alvo de codigo com target_class "
                "`%s` (esperado `exists_unindexed`). A fronteira e esta: "
                "codigo e ALVO de aresta, nunca node do grafo.\n"
                % _blk_impl.get("target_class"))
            return 1
        if _blk_impl.get("status") != "valid":
            sys.stderr.write(
                "[self-test] FALHA (bp) — a aresta para codigo saiu `%s`. "
                "`exists_unindexed` nao tem conteudo comparavel: qualquer "
                "estado diferente de `valid` e o motor afirmando uma mudanca "
                "que ninguem observou.\n" % _blk_impl.get("status"))
            return 1
        # CONTRAPROVA — o despacho DISCRIMINA. A segunda fonte da mesma fatia
        # declara `kind: doc` e tem de seguir em `source`. Sem ela, um despacho
        # que devolvesse `implements` para toda fonte passaria nas quatro
        # checagens acima.
        _blk_doc = _edge_block(_eg, "sdd/slice-tb.md",
                               "modeling/wave-5/lens-06-ui-macro.md")
        if _blk_doc is None or _blk_doc.get("type") != "source":
            sys.stderr.write(
                "[self-test] FALHA (bp) CONTRAPROVA — a fonte `kind: doc` "
                "saiu como `%s` (esperado `source`). O despacho precisa "
                "SEPARAR codigo de documento; se ele promove tudo, o tipo novo "
                "deixa de significar alguma coisa.\n"
                % (_blk_doc and _blk_doc.get("type")))
            return 1

        # (bp) v1.151.0 — o EIXO QUE O `(bj)` NAO COBRE: catalogo x EMISSORES.
        #
        # O `(bj)` acima confronta duas LISTAS (o `frozenset` e o CHECK). As
        # duas podem concordar perfeitamente sobre um tipo que nenhum caminho
        # do motor emite — e foi o estado real de `implements` por 36 releases,
        # com schema escrito, exemplo literal no `slice-spec-schema` e linha na
        # tabela do `edge-schema.md`. Nem o `(bj)` nem o
        # `check_promised_definitions.py` (que varre FINDINGS) o viam.
        _orfaos, _isentos, _metodo, _declarados = edge_types_without_emitter()
        # A VACUIDADE PRIMEIRO. O censo le o catalogo da AST; se essa leitura
        # falhar, `declarados` sai vazio, `sem_emissor` sai vazio, e o censo
        # reporta ZERO ORFAOS com exatamente a mesma cara de quem varreu tudo.
        # Confrontar o que a AST leu contra o `frozenset` em memoria e o unico
        # jeito de separar "nao ha orfao" de "eu nao consegui olhar".
        if _declarados != set(EDGE_TYPES):
            sys.stderr.write(
                "[self-test] FALHA (bp) — o catalogo lido por AST diverge do "
                "`EDGE_TYPES` em memoria.\n"
                "  so na AST: %s\n  so em memoria: %s\n"
                "  Enquanto isso valer, o censo mede um universo que nao e o "
                "do motor, e um denominador errado produz cobertura errada nos "
                "dois sentidos.\n"
                % (sorted(_declarados - set(EDGE_TYPES)),
                   sorted(set(EDGE_TYPES) - _declarados)))
            return 1
        if _metodo != "ast":
            sys.stderr.write(
                "[self-test] FALHA (bp) — o censo de emissores caiu para "
                "`%s`. Ele existe para comparar duas coisas ESTRUTURADAS; sem "
                "AST nao ha chamada de `_mk_edge` para colher, e um censo que "
                "nao consegue olhar reporta zero orfaos com a mesma cara de "
                "quem olhou.\n" % _metodo)
            return 1
        if _orfaos:
            sys.stderr.write(
                "[self-test] FALHA (bp) — EdgeType declarado que NENHUM "
                "caminho do motor emite: %s.\n"
                "  Um tipo assim atravessa o `(bj)`, o CHECK do SQLite e a "
                "tabela do `edge-schema.md` sem tocar em nada, e a relacao que "
                "ele prometia representar continua invisivel no grafo — com a "
                "aparencia de resolvida, que e o pior estado possivel.\n"
                "  Cure emitindo o tipo (o despacho por `kind` de "
                "`edges_from_sources_consumers` e o precedente), ou retire-o "
                "do catalogo. Declarar sem emitir nao e uma terceira opcao.\n"
                % _orfaos)
            return 1
        # CONTRAPROVA 1 — a ISENCAO precisa continuar apontando para algo.
        #
        # Os isentos sao os REVERSOS NATURAIS (`consumer`, `tested_by`): a
        # pergunta inversa e respondida pela view `v_reverse_index`, que
        # inverte a tabela em SQL, entao nao ha o que emitir. Se o conjunto
        # esvaziar, ou a isencao deixou de casar com `NATURAL_REVERSE` (e o
        # guarda vai passar a acusar reverso legitimo), ou alguem emitiu um
        # reverso e dobrou o grafo. Os dois merecem parar a release.
        if not _isentos:
            sys.stderr.write(
                "[self-test] FALHA (bp) CONTRAPROVA — o conjunto de reversos "
                "isentos esvaziou. Ele e derivado dos VALORES de "
                "`NATURAL_REVERSE`; vazio significa que a derivacao parou de "
                "casar, e uma isencao que nao aponta para nada nao protege "
                "nada.\n")
            return 1
        if not set(_isentos) <= set(NATURAL_REVERSE.values()):
            sys.stderr.write(
                "[self-test] FALHA (bp) CONTRAPROVA — isento fora de "
                "`NATURAL_REVERSE`: %s. A isencao e ESTRUTURAL por desenho; um "
                "tipo forward que entrasse nela viraria um silenciador.\n"
                % sorted(set(_isentos) - set(NATURAL_REVERSE.values())))
            return 1
        # CONTRAPROVA 2 — O DISCRIMINADOR. Um tipo forward, sem emissor e fora
        # de `NATURAL_REVERSE`, TEM de ser acusado.
        #
        # Sem este caso o guarda passaria por vacuidade em qualquer refactor
        # que quebrasse a colheita: `emitidos` vazio nao produz orfaos se o
        # `sem_emissor` for calculado errado, e "zero orfaos" e exatamente o
        # que um censo quebrado reporta. Aqui plantamos a fonte sintetica.
        _fonte_mut = (
            "EDGE_TYPES = frozenset({'source', 'tipo_orfao_sintetico'})\n"
            "NATURAL_REVERSE = {'source': 'consumer'}\n"
            "def edges_from_algo(rel_path, fm):\n"
            "    return [_mk_edge(rel_path, 'x', 'source', None, None, 'f', rel_path)]\n")
        _o2, _i2, _m2, _d2 = edge_types_without_emitter(_fonte_mut)
        if _o2 != ["tipo_orfao_sintetico"]:
            sys.stderr.write(
                "[self-test] FALHA (bp) CONTRAPROVA — o censo NAO acusou o "
                "tipo orfao plantado (devolveu %s). Um censo que nao consegue "
                "dar vermelho reporta verde sobre o proprio ponto cego.\n"
                % _o2)
            return 1
        # CONTRAPROVA 3 — a EXCLUSAO do passthrough, exercitada na forma que
        # ela existe para cobrir: um `edges_from_manual` que emite LITERAL.
        #
        # Hoje o passthrough real usa `item.get("type")`, que a AST nao
        # resolve — medido, o censo da o mesmo resultado com e sem a exclusao
        # (M-151-B). A exclusao e portanto um guarda de FUTURO, e este e o
        # unico lugar onde ela pode ser testada de verdade: pela fonte
        # sintetica que tem a forma que o refactor de amanha teria.
        _fonte_pt = (
            "EDGE_TYPES = frozenset({'tipo_orfao_sintetico'})\n"
            "NATURAL_REVERSE = {}\n"
            "def edges_from_manual(rel_path, fm):\n"
            "    etype = item.get('type')\n"
            "    return [_mk_edge(rel_path, 'x', 'tipo_orfao_sintetico', None,"
            " None, 'm', rel_path)]\n")
        _o3, _i3, _m3, _d3 = edge_types_without_emitter(_fonte_pt)
        if _o3 != ["tipo_orfao_sintetico"]:
            sys.stderr.write(
                "[self-test] FALHA (bp) CONTRAPROVA — um "
                "`edges_from_manual` que emite LITERAL foi contado como "
                "emissor. Nessa forma o passthrough passa a dar 'emissor' de "
                "graca a todo tipo que ele cite, e o censo fica cego "
                "exatamente na classe que existe para pegar.\n")
            return 1

        # (br) v1.154.0 — o vocabulario FECHADO ganha CENSO. A classe C2
        # ("sub-chave declarada em schema, descartada em silencio pelo
        # extrator") reincidiu SEIS vezes entre v1.107.0 e v1.153.0 — a ultima
        # DENTRO da release que a generalizava — e a unica guarda era um
        # comentario tres linhas acima da tupla. O censo compara duas coisas
        # ESTRUTURADAS: as familias colhidas por AST das chamadas reais x os
        # blocos declarados nos schemas, com isencao que exige RAZAO e
        # VIGENCIA. Na primeira rodada contra o corpus real ele ja acusou: 3
        # sub-chaves de um HOMONIMO aninhado (`code_measurements.parts[]`) e o
        # proprio scanner cego a `familia:` com comentario de linha.
        _br_falt, _br_stale, _br_fams, _br_pares = list_subkeys_census()
        if _br_falt:
            sys.stderr.write(
                "[self-test] FALHA (br) — sub-chave de item declarada em "
                "schema e DESCARTADA EM SILENCIO pelo `_list_of_maps` (nem "
                "registrada em `_LIST_ITEM_KNOWN_KEYS`, nem isenta em "
                "`_LIST_SUBKEY_EXEMPT`): %s\n" % _br_falt)
            return 1
        if _br_stale:
            sys.stderr.write(
                "[self-test] FALHA (br) — isencao STALE: o par (familia, "
                "sub-chave) sumiu dos schemas e a isencao ficou. Uma lista de "
                "isencoes que ninguem poda e o esconderijo da proxima "
                "regressao: %s\n" % _br_stale)
            return 1
        # anti-vacuidade NOMINAL: se a colheita por AST quebrar, sao estas
        # familias que somem primeiro — um piso por nome nao se satisfaz por
        # acidente, ao contrario de um numero.
        _br_ast = list_of_maps_families()
        if not _BR_MUST_HAVE_FAMILIES <= _br_ast:
            sys.stderr.write(
                "[self-test] FALHA (br) — o harvest por AST nao viu familias "
                "nucleares: %s. Censo verde sobre colheita quebrada e o "
                "detector medindo o proprio ponto cego.\n"
                % sorted(_BR_MUST_HAVE_FAMILIES - _br_ast))
            return 1
        if _br_pares < 40:
            sys.stderr.write(
                "[self-test] FALHA (br) — o lado dos SCHEMAS encolheu para "
                "%d pares (piso 40). Vocabulario pequeno demais nao e "
                "vocabulario: e a derivacao quebrada com cara de verde.\n"
                % _br_pares)
            return 1
        # CONTRAPROVA 1 — o SCANNER acusa sub-chave plantada (e sobrevive a
        # `familia:` com comentario de linha, o defeito da 1a rodada).
        import shutil as _sh
        import tempfile as _tf
        _br_tmp = _tf.mkdtemp(prefix="brain-selftest-br-")
        try:
            _br_dir = os.path.join(_br_tmp, "schemas")
            os.makedirs(_br_dir)
            with open(os.path.join(_br_dir, "fake-schema.md"), "w",
                      encoding="utf-8") as _fh:
                _fh.write("```yaml\n"
                          "touches:   # comentario de linha, como no schema real\n"
                          "  - class: string\n"
                          "    chave_plantada_br: string\n"
                          "```\n")
            _dec_tmp = declared_list_subkeys(_br_tmp, fams={"touches"})
            if "chave_plantada_br" not in (_dec_tmp.get("touches") or {}):
                sys.stderr.write(
                    "[self-test] FALHA (br) CONTRAPROVA — o scanner nao viu a "
                    "sub-chave plantada (ou voltou a cegar em `familia:` com "
                    "comentario de linha).\n")
                return 1
            _known_br = set(_LIST_ITEM_KNOWN_KEYS)
            _ex_br = {(f, k) for f, k, _r in _LIST_SUBKEY_EXEMPT}
            _falt_tmp = [(f, k) for f, ch in _dec_tmp.items() for k in ch
                         if k not in _known_br and (f, k) not in _ex_br]
            if ("touches", "chave_plantada_br") not in _falt_tmp:
                sys.stderr.write(
                    "[self-test] FALHA (br) CONTRAPROVA — o comparador nao "
                    "acusou a sub-chave plantada.\n")
                return 1
        finally:
            _sh.rmtree(_br_tmp, ignore_errors=True)
        # CONTRAPROVA 2 — a VIGENCIA discrimina: isencao apontando para par
        # inexistente tem de aparecer como stale na mesma logica do censo.
        _ex_fake = {("touches", "isencao_morta_br")}
        _stale_fake = sorted(
            (f, k) for f, k in _ex_fake
            if k not in (declared_list_subkeys(fams={"touches"})
                         .get(f) or {}))
        if _stale_fake != [("touches", "isencao_morta_br")]:
            sys.stderr.write(
                "[self-test] FALHA (br) CONTRAPROVA — a checagem de vigencia "
                "nao acusou isencao morta.\n")
            return 1

        # (bs) v1.154.0 — `anchor_to` e convencao RESERVADA ("estes paths
        # viram arestas") e ganha roster com leitor. Medido nesta auditoria:
        # 5 de 7 blocos com `anchor_to[]` emitiam ZERO — o R1 da v1.144.0
        # intacto em `evaluation_outline` (v1.21.0), `mock_outline` (v1.21.0),
        # `devops_outline` (v1.44.0), `content_profile` (v1.54.0) e
        # `deployment_gate_policy` (v1.93.0), mais o `empirical[]` cuja "cura"
        # da v1.142.0 lia uma chave que o parser descartava.
        _bs_foras, _bs_n = anchor_to_blocks_census()
        if _bs_foras:
            sys.stderr.write(
                "[self-test] FALHA (bs) — bloco de schema com `anchor_to` sem "
                "leitor no motor (fora de `_ANCHOR_TO_BLOCKS`): %s. E o "
                "frontend_profile da v1.144.0 renascendo com outro nome.\n"
                % _bs_foras)
            return 1
        if _bs_n < 6:
            sys.stderr.write(
                "[self-test] FALHA (bs) — o scan viu so %d blocos-pai (piso "
                "6; hoje sao 7). Ou os schemas encolheram, ou o resolvedor de "
                "ancestral quebrou — e verde sobre scan quebrado e cegueira, "
                "nao saude.\n" % _bs_n)
            return 1
        # CONTRAPROVA — bloco novo plantado com `anchor_to` e acusado.
        _bs_tmp = _tf.mkdtemp(prefix="brain-selftest-bs-")
        try:
            _bs_dir = os.path.join(_bs_tmp, "schemas")
            os.makedirs(_bs_dir)
            with open(os.path.join(_bs_dir, "fake-bloco.md"), "w",
                      encoding="utf-8") as _fh:
                _fh.write("```yaml\n"
                          "bloco_novo_bs:\n"
                          "  anchor_to:\n"
                          "    - core/x.md\n"
                          "```\n")
            _pais_tmp = anchor_to_parent_blocks(_bs_tmp)
            if "bloco_novo_bs" not in _pais_tmp:
                sys.stderr.write(
                    "[self-test] FALHA (bs) CONTRAPROVA — o resolvedor de "
                    "ancestral nao viu o bloco plantado.\n")
                return 1
            if "bloco_novo_bs" in _ANCHOR_TO_BLOCKS:
                sys.stderr.write(
                    "[self-test] FALHA (bs) CONTRAPROVA — o roster contem o "
                    "bloco sintetico; a contraprova mediria a rota errada.\n")
                return 1
        finally:
            _sh.rmtree(_bs_tmp, ignore_errors=True)
        # E2E — as arestas dos canais recem-abertos EXISTEM no grafo da
        # fixture (o censo prova que o motor cita o bloco; isto prova que a
        # aresta CHEGA — sao coisas diferentes e ja divergiram: bp-e2e).
        for _alvo, _rota in (
                ("core/empirico/fixture-decisao.md",
                 "empirical[] em forma de BLOCO"),
                ("core/wireframes/fixture-checkout.md",
                 "empirical[] em forma de FLUXO"),
                ("core/wireframes/fixture-landing.md", "evaluation_outline"),
                ("core/devops/fixture-cd.md", "devops_outline"),
                ("core/content/fixture-welcome.md", "content_profile")):
            _blk_bs = _edge_block(_eg, "sdd/slice-tb.md", _alvo)
            if _blk_bs is None or _blk_bs.get("type") != "empirical_anchor":
                sys.stderr.write(
                    "[self-test] FALHA (bs) E2E — a rota %s nao produziu "
                    "`empirical_anchor` para %s (achado: %s). O canal que "
                    "esta release abriu nao chegou na projecao.\n"
                    % (_rota, _alvo,
                       None if _blk_bs is None else _blk_bs.get("type")))
                return 1
        # NEGATIVA — o `mock_outline` da fixture carrega SO slug nu de lente:
        # a exclusao declarada discrimina, e um emissor guloso que virasse
        # slug em alvo seria pego aqui.
        if _edge_block(_eg, "sdd/slice-tb.md", "lens-08-tests") is not None:
            sys.stderr.write(
                "[self-test] FALHA (bs) CONTRAPROVA — slug nu de lente virou "
                "alvo de aresta; a exclusao declarada (so `core/`) nao "
                "discriminou.\n")
            return 1

        # (bt) v1.154.0 — paridade dos TRES catalogos de `anchor_refs` + o
        # que a projecao passou a carregar. O comentario do delivery-cut
        # denuncia desde a v1.110.0: "nenhum verificador compara dois schemas
        # irmaos entre si" — e a familia ja divergiu (18 de 18 ancoras
        # perdidas). Este e o verificador, no recorte que ja doeu.
        _bt = anchor_ref_family_parity()
        if _bt["divergencias"]:
            sys.stderr.write(
                "[self-test] FALHA (bt) — os catalogos de anchor_refs "
                "divergem: %s\n" % _bt["divergencias"])
            return 1
        if len(_bt["motor"]) < 14:
            sys.stderr.write(
                "[self-test] FALHA (bt) — o motor declara %d familias (piso "
                "14). Encolhimento aqui e remocao de canal, nao limpeza.\n"
                % len(_bt["motor"]))
            return 1
        # CONTRAPROVA (pura) — a comparacao acusa nos DOIS sentidos.
        _lado_fake = set(_bt["motor"]) - {"slo_refs"} | {"fake_refs"}
        _so_la = sorted(_lado_fake - _bt["motor"])
        _so_ca = sorted(_bt["motor"] - _lado_fake)
        if _so_la != ["fake_refs"] or _so_ca != ["slo_refs"]:
            sys.stderr.write(
                "[self-test] FALHA (bt) CONTRAPROVA — a comparacao nao acusou "
                "a divergencia plantada nos dois sentidos.\n")
            return 1
        # A projecao carrega o que a v1.154.0 prometeu: contrato 20/20, o
        # segundo numero do portal, o header do index com track+totals, e os
        # campos do core_index que eram computados-e-nao-projetados.
        for _chave_bt in INDEX_CONTRACT_KEYS:
            if ("\n%s:" % _chave_bt) not in ("\n" + idx1):
                sys.stderr.write(
                    "[self-test] FALHA (bt) — chave `%s` do contrato ausente "
                    "do index.yaml emitido. A tupla dizia 15 com o emissor "
                    "produzindo 19 — a classe da v1.140.0 dentro do proprio "
                    "contrato.\n" % _chave_bt)
                return 1
        for _tag_bt, _msg_bt in (
                ("lens_portal_consultation_universe:",
                 "o SEGUNDO NUMERO do portal (EMPTY_EXTRACTION)"),
                ("  lens_roster_size: 32", "o denominador do roster"),
                ("active_track:", "o header do index com a track"),
                ("  edge_types_declared: ", "o catalogo declarado nos totals"),
                ("    applicability_status: partially_applicable",
                 "a aplicabilidade projetada (computada-e-nao-projetada "
                 "desde v1.100.0)"),
                ("    inapplicable_areas_count: 2",
                 "o contador que era 0 ESTRUTURAL (sub-chaves fora do "
                 "vocabulario)")):
            if _tag_bt not in idx1:
                sys.stderr.write(
                    "[self-test] FALHA (bt) — `%s` ausente da projecao: %s "
                    "nao chegou.\n" % (_tag_bt.strip(), _msg_bt))
                return 1

        # (bu) v1.155.0 — a FRONTEIRA ESTOCASTICA reconectada, ponta a ponta.
        # O schema prometia "convertidos pelo brain-map" para refs que viviam
        # em blocos de CORPO — 0 emissores, medido. Os refs subiram ao
        # frontmatter (§8-bis) e o emissor cumpre a promessa com TRES
        # despachos; o e2e prova cada um chegando na projecao.
        for _alvo, _tipo_bu, _rota_bu in (
                ("modeling/wave-5/lens-06-ui-macro.md", "depends_on",
                 "risk_refs"),
                ("core/empirico/fixture-decisao.md", "empirical_anchor",
                 "harness_refs para core/ (contrato empirico)"),
                ("modeling/wave-2/lens-01-domain.md", "depends_on",
                 "harness_refs para lente"),
                ("driftfix-app/evals/datasets/fixture-golden.jsonl", "source",
                 "golden_dataset_ref")):
            _blk_bu = _edge_block(_eg, "sdd/slice-st.md", _alvo)
            if _blk_bu is None or _blk_bu.get("type") != _tipo_bu:
                sys.stderr.write(
                    "[self-test] FALHA (bu) — a rota %s nao produziu `%s` "
                    "para %s (achado: %s). A fronteira estocastica segue "
                    "desconectada do grafo.\n"
                    % (_rota_bu, _tipo_bu, _alvo,
                       None if _blk_bu is None else _blk_bu.get("type")))
                return 1
        # o golden e dado EXECUTAVEL no App: alvo nao-.md, `exists_unindexed`,
        # nunca stale — a mesma fronteira do `implements` (codigo e alvo,
        # nunca node).
        _blk_gd = _edge_block(_eg, "sdd/slice-st.md",
                              "driftfix-app/evals/datasets/fixture-golden.jsonl")
        if _blk_gd.get("target_class") != "exists_unindexed" \
                or _blk_gd.get("status") != "valid":
            sys.stderr.write(
                "[self-test] FALHA (bu) — o golden dataset saiu "
                "target_class=%s status=%s (esperado exists_unindexed/valid). "
                "Dado executavel nao e node do grafo e nao tem baseline "
                "comparavel.\n" % (_blk_gd.get("target_class"),
                                    _blk_gd.get("status")))
            return 1
        # CONTRAPROVA — prosa e ancora local do mesmo bloco NAO viram alvo:
        # `output_contract: "#contrato-de-saida"` e `eval_suite_ref: "ci: ..."`
        # sao declaracao, nao path. Um emissor guloso que os transformasse em
        # aresta fabricaria `broken` por construcao.
        for _nao_alvo in ("#contrato-de-saida", "ci: evals-fixture"):
            if _edge_block(_eg, "sdd/slice-st.md", _nao_alvo) is not None:
                sys.stderr.write(
                    "[self-test] FALHA (bu) CONTRAPROVA — `%s` virou alvo de "
                    "aresta; o emissor esta guloso e fabrica quebra.\n"
                    % _nao_alvo)
                return 1

        # (bv) v1.157.0 — o REALIZADO contra o DECLARADO, enfim comparados.
        # A regra 26 do task-schema declara a oposicao desde a v1.80.0
        # (writes_to = intencao; files_touched = manifesto pos-fato) e NADA os
        # comparava: o impl-reviewer tinha 0 ocorrencias de ambos e os tres
        # findings do enum eram indispraveis. A metade ARITMETICA agora e do
        # motor; a semantica ("foi reconciliacao?") e do §3.28.
        _bv_w = [w for w in (rep1.get("gate") or {}).get(
            "frontmatter_warnings", [])
            if w["warning"].startswith("files_touched_outside_writes_to")]
        if [w["path"] for w in _bv_w] != ["sdd/tasks/task-d.md"]:
            sys.stderr.write(
                "[self-test] FALHA (bv) — `files_touched_outside_writes_to` "
                "deveria acusar exatamente a task-d (rogue.tsx fora do "
                "territorio declarado); achado: %s\n"
                % [w["path"] for w in _bv_w])
            return 1
        if "rogue.tsx" not in _bv_w[0]["warning"]:
            sys.stderr.write(
                "[self-test] FALHA (bv) — o aviso nao NOMEIA o arquivo fora "
                "do territorio; um aviso que so conta nao e acionavel.\n")
            return 1
        # CONTRAPROVA 1 — o arquivo DENTRO (session.go, casado por prefixo com
        # normalizacao de App) nao aparece no aviso: um comparador que nao
        # normalizasse o prefixo acusaria 100% dos manifestos, e ruido ensina
        # a ser ignorado.
        if "session.go" in _bv_w[0]["warning"]:
            sys.stderr.write(
                "[self-test] FALHA (bv) CONTRAPROVA — session.go (dentro do "
                "territorio, prefixo de App normalizado) foi acusado.\n")
            return 1
        # o territorio declarado sem escrita sai como INFO, nao como medium.
        _bv_u = [w for w in (rep1.get("gate") or {}).get(
            "frontmatter_warnings", [])
            if w["warning"].startswith("writes_to_untouched")]
        if [w["path"] for w in _bv_u] != ["sdd/tasks/task-d.md"] \
                or "docs" not in _bv_u[0]["warning"]:
            sys.stderr.write(
                "[self-test] FALHA (bv) — `writes_to_untouched` deveria "
                "nomear `driftfix-app/docs` da task-d; achado: %s\n"
                % [(w["path"], w["warning"][:60]) for w in _bv_u])
            return 1
        # CONTRAPROVA 2 (unit) — o TERRITORIO REALIZADO e a regra 7 do
        # bug-log, sobre estruturas sinteticas: a fixture nao carrega
        # substrate.md nem bug-log, e sintetico aqui e mais honesto que
        # inflar a fixture com artefatos que outros grupos passariam a ver.
        _bv_fmb = {
            "sdd/substrate.md": {"_raw":
                "territory_map:\n  gate_approved_at: \"2026-08-20\"\n"
                "  classes:\n    - class: user_surface\n"
                "      patterns: [\"x-app/frontend/**\"]\n", "id": None},
            "sdd/sl.md": {"_raw": "id: sp-x\ntouches: []\n", "id": "sp-x"},
            "sdd/tasks/t.md": {"_raw":
                "id: t\nspec_ref: sp-x\nwrites_to:\n"
                "  - path: x-app/frontend\nimplementation_record:\n"
                "  files_touched:\n    - path: frontend/pagina.tsx\n",
                "id": "t", "spec_ref": "sp-x"},
        }
        _bv_terr = [w for w in check_writes_vs_touched(_bv_fmb, "x")
                    if w["warning"].startswith("territory_realized_gap")]
        _bv_terr2 = [w for w in check_writes_vs_touched(
            {**_bv_fmb, "sdd/sl.md": {"_raw":
                "id: sp-x\ntouches:\n  - class: user_surface\n"
                "    evidence: declared_by_author\n", "id": "sp-x"}},
            "x")
            if w["warning"].startswith("territory_realized_gap")]
        _bv_bug = check_bug_brain_impact_links({"evolution/bug-log.md": {
            "_raw": "entries:\n  - entry_id: BUG-9\n    brain_impact:\n"
                    "      brain_update_needed: true\n"
                    "      brain_update_ref: modeling/wave-2/lens-x.md\n"
                    "manual_edges: []\n", "id": None}})
        _bv_bug2 = check_bug_brain_impact_links({"evolution/bug-log.md": {
            "_raw": "entries:\n  - entry_id: BUG-9\n    brain_impact:\n"
                    "      brain_update_needed: true\n"
                    "      brain_update_ref: modeling/wave-2/lens-x.md\n"
                    "manual_edges:\n  - to: modeling/wave-2/lens-x.md\n"
                    "    type: derived_from\n", "id": None}})
        if not _bv_bug or _bv_bug2:
            sys.stderr.write(
                "[self-test] FALHA (bv) — regra 7 do bug-log: impacto sem "
                "manual_edge deveria acusar (%d) e com o edge deveria calar "
                "(%d). O validador foi PROMETIDO pela regra desde v0.10.0 e "
                "nao existia em lugar nenhum.\n"
                % (len(_bv_bug), len(_bv_bug2)))
            return 1
        # E2E — a FIACAO, nao so a funcao: o mutante M-157-C desligou o
        # `warnings +=` e o probe unitario acima continuou verde, porque
        # provar a funcao nao prova o caminho onde ela roda (a licao do
        # proprio BUMP_PROTOCOL §6, um degrau abaixo). A fixture carrega o
        # BUG-001 orfao; o aviso tem de estar no REPORT do rebuild.
        _bv_bug_e2e = [w for w in (rep1.get("gate") or {}).get(
            "frontmatter_warnings", [])
            if w["warning"].startswith("bug_brain_impact_unlinked")]
        if [w["path"] for w in _bv_bug_e2e] != ["evolution/bug-log.md"] \
                or "BUG-001" not in _bv_bug_e2e[0]["warning"]:
            sys.stderr.write(
                "[self-test] FALHA (bv) E2E — `bug_brain_impact_unlinked` "
                "nao chegou ao report do rebuild para o BUG-001 da fixture "
                "(achado: %s). A funcao existe; o caminho nao a roda.\n"
                % [(w["path"], w["warning"][:50]) for w in _bv_bug_e2e])
            return 1

        # (bw) v1.159.0 — o DONO DA PERGUNTA REVERSA, censado. O (bp) fechou
        # o lado do emissor; a auditoria mediu 8 tipos write-only POR NOME no
        # lado do consumidor — o pior (`finding_closed_by`) prometendo
        # responder "o que fechou isto?" sem query, passo ou check que
        # perguntasse. Write-only vira estado DECLARADO na tabela do
        # edge-schema; aqui, catalogo x catalogo (molde (bj)).
        _bw = reverse_question_owners()
        _bw_faltam = sorted(set(EDGE_TYPES) - set(_bw))
        _bw_sobram = sorted(set(_bw) - set(EDGE_TYPES))
        if _bw_faltam or _bw_sobram:
            sys.stderr.write(
                "[self-test] FALHA (bw) — a tabela `reverse_question_owner` "
                "diverge de EDGE_TYPES. Sem dono na tabela: %s; na tabela sem "
                "tipo no motor: %s. Um tipo sem dono de pergunta reversa e "
                "write-only em silencio — o estado que a tabela existe para "
                "eliminar.\n" % (_bw_faltam, _bw_sobram))
            return 1
        _bw_enum = sorted((t, v[0]) for t, v in _bw.items()
                          if v[0] not in _REVERSE_OWNER_ENUM)
        if _bw_enum:
            sys.stderr.write(
                "[self-test] FALHA (bw) — owner fora do enum: %s\n" % _bw_enum)
            return 1
        _bw_latent = sorted(t for t, v in _bw.items()
                            if v[0] == "declared_latent" and not v[1])
        if _bw_latent:
            sys.stderr.write(
                "[self-test] FALHA (bw) — `declared_latent` SEM razao: %s. "
                "Latencia sem razao escrita e write-only com outro nome.\n"
                % _bw_latent)
            return 1
        if len(_bw) < 25:
            sys.stderr.write(
                "[self-test] FALHA (bw) — a tabela encolheu para %d tipos "
                "(piso 25): ou o parser cegou, ou o catalogo foi truncado.\n"
                % len(_bw))
            return 1
        # CONTRAPROVA (pura) — a comparacao acusa nos dois sentidos e a
        # vigencia da razao discrimina.
        _bw_fake = dict(_bw)
        _bw_fake.pop("implements")
        _bw_fake["tipo_fantasma_bw"] = ("skill_query", "x")
        _f2 = sorted(set(EDGE_TYPES) - set(_bw_fake))
        _s2 = sorted(set(_bw_fake) - set(EDGE_TYPES))
        if _f2 != ["implements"] or _s2 != ["tipo_fantasma_bw"]:
            sys.stderr.write(
                "[self-test] FALHA (bw) CONTRAPROVA — a comparacao nao acusou "
                "a divergencia plantada nos dois sentidos (%s / %s).\n"
                % (_f2, _s2))
            return 1

        # (az) v1.110.0 — frontmatter INTEGRO fora da posicao zero.
        if not _need("frontmatter_not_at_position_zero",
                     "briefing/parts/09-fm-deslocado.md", "az"):
            return 1
        # CONTRAPROVA 1 — nenhum outro artefato da fixture e acusado. Todos os
        # demais tem o bloco na linha 1; um detector que os acusasse estaria
        # lendo o `---` de FECHAMENTO como se fosse abertura deslocada.
        desloc = [w["path"] for w in
                  (rep1.get("gate") or {}).get("frontmatter_warnings", [])
                  if "frontmatter_not_at_position_zero" in w["warning"]]
        if set(desloc) != {"briefing/parts/09-fm-deslocado.md"}:
            sys.stderr.write("[self-test] FALHA (az) CONTRAPROVA — o detector "
                             "acusou alem da fixture: " + str(sorted(desloc))
                             + "\n")
            return 1
        # CONTRAPROVA 2 — a REGUA HORIZONTAL e uso legitimo e comum de `---`.
        #
        # Esta e a discriminacao que decide se o detector vive ou e desligado
        # na primeira rodada: um `---` seguido de prosa ou de titulo separa
        # secoes em quase todo documento longo. Sem ela, o detector acusaria a
        # maioria dos artefatos e o sinal verdadeiro afundaria no proprio ruido
        # — que e exatamente a historia do `root_agents_md_stale`.
        if frontmatter_displaced("# Titulo\n\nprosa\n\n---\n\n## Secao\n"):
            sys.stderr.write("[self-test] FALHA (az) CONTRAPROVA — regua "
                             "horizontal acusada como frontmatter deslocado\n")
            return 1
        # DUAS reguas — o caso que isola a discriminacao de verdade.
        #
        # Com uma regua so, a exigencia de fechamento ja derruba o caso
        # sozinha, e a checagem de chave YAML fica MASCARADA: um mutante que
        # a desligasse sobreviveria. Foi o que aconteceu (M-110-B), e o
        # mutante estava certo. Com duas reguas existe `---` adiante, o
        # fechamento passa, e so o formato da linha seguinte separa documento
        # bem escrito de header deslocado. E este e o documento COMUM — todo
        # texto longo separa secoes assim.
        if frontmatter_displaced(
                "# Titulo\n\nprosa\n\n---\n\n## Secao\n\ntexto\n\n---\n\n"
                "## Outra\n"):
            sys.stderr.write("[self-test] FALHA (az) CONTRAPROVA — documento "
                             "com DUAS reguas horizontais acusado: sem a "
                             "discriminacao por chave YAML o detector acusa a "
                             "maioria dos artefatos longos\n")
            return 1
        if frontmatter_displaced("---\nid: x\n---\n\n# Corpo\n\n---\n\n## S\n"):
            sys.stderr.write("[self-test] FALHA (az) CONTRAPROVA — arquivo "
                             "CORRETO (bloco na linha 1) foi acusado\n")
            return 1
        # e a forma defeituosa, isolada, continua sendo pega
        if frontmatter_displaced("# Preambulo\n\n---\nid: x\n---\n\n# Corpo\n") \
                != 3:
            sys.stderr.write("[self-test] FALHA (az) — bloco YAML deslocado "
                             "para a linha 3 nao foi localizado\n")
            return 1
        # bloco SEM fechamento nao e frontmatter — e prosa que comeca com `---`
        if frontmatter_displaced("# T\n\n---\nid: x\n\nsem fechamento\n"):
            sys.stderr.write("[self-test] FALHA (az) CONTRAPROVA — bloco sem "
                             "delimitador de fechamento tratado como header\n")
            return 1

        # (p) vazamentos: markup de tool-call e fragmento de prompt com path de
        #     home de outra maquina.
        if not _need("leaked_toolcall_markup",
                     "briefing/parts/07-leaked-markup.md", "p"):
            return 1
        if not _need("leaked_prompt_fragment",
                     "briefing/parts/08-leaked-prompt.md", "p"):
            return 1
        # contraprova: nenhum outro artefato da fixture pode ser acusado de
        # vazamento (o detector precisa ser especifico, nao pegajoso).
        for kind in ("leaked_toolcall_markup", "leaked_prompt_fragment"):
            extra = warn_paths.get(kind, set()) - {
                "briefing/parts/07-leaked-markup.md",
                "briefing/parts/08-leaked-prompt.md"}
            if extra:
                sys.stderr.write(f"[self-test] FALHA (p) — `{kind}` acusou "
                                 f"artefato limpo: {sorted(extra)}\n")
                return 1

        # (q) GRF-09: layout FLAT de tasks. task-c declara `spec_ref` e e
        #     atribuida a sua delivery; task-a/b nao declaram e ficam de fora do
        #     computo COM aviso (nunca imputadas a um balde arbitrario).
        if not _need("flat_task_without_spec_ref", "sdd/tasks/task-a.md", "q"):
            return 1
        if "sdd/tasks/task-c.md" in warn_paths.get("flat_task_without_spec_ref",
                                                   set()):
            sys.stderr.write("[self-test] FALHA (q) — task flat COM spec_ref "
                             "foi excluida do computo.\n")
            return 1

        sys.stdout.write(
            "[self-test] OK — (a) core_drift_index drift_severity: medium; "
            "(b) edge_empirical_meta/node_core_meta/node_pointed_from_anchors "
            f"populados (em={n_em} cm={n_cm} pa={n_pa}); "
            "(c) dependency_cycles nao-vazio; (d) idempotencia byte-identica "
            "(core_drift_index + core_index + dependency_cycles); "
            "(e) *_transitions[] emitidos; (f) transicao valid->stale projetada; "
            "(g) core_index roster canonized + pre_canonical; "
            "(h) lens_portal_consultation_index complete: true; "
            "(i) SECTION-ANCHOR DRIFT curado (cause section_not_found + "
            "re-apontamento proposto); "
            "(j) nenhum frontmatter.id de fixture contem '@'; "
            "(k) canonical_divergences_index emitido (vazio em trunk-only); "
            "(l) node_index[core:*] com os 13 extras do schema; "
            f"(m) branch-track [{msg_bt}]: track path-derivada, node_id "
            "`@checkout` coexistindo com o de trunk, core_index track-aware, "
            "drift contra o branch-briefing (+ fallback ao trunk), rollup "
            "trunk-dominante, contadores por track e shadowed_in_branch; "
            "(n) frontmatter_zero_extraction pega o dialeto de vocabulario "
            "FECHADO, e nao acusa nem o bloco indentado nem a sequencia de "
            "fluxo (que passou a ser lida); (o) duplicate_frontmatter_key; "
            "(p) leaked_toolcall_markup + leaked_prompt_fragment, sem acusar "
            "artefato limpo; (q) task flat sem spec_ref fica fora do computo "
            "com aviso, e a que tem spec_ref e atribuida a delivery; "
            "(r) finding_returned_to materializa de fato (3 edges + meta); "
            "(s) target_section na IDENTIDADE — duas ancoras para o mesmo "
            "destino, uma com secao e uma sem, produzem 2 edges; "
            "(t) recusa sem racional normaliza para aberto, e o edge nao "
            "envelhece por mtime; "
            "(u) touch puro NAO e drift (com e sem secao), e a contraprova de "
            "conteudo produz stale/content_changed; "
            "(v) mudanca FORA da secao ancorada e content_changed, e a rodada "
            "no-op MANTEM o stale (carry-forward da linha de base); "
            "(w) mudanca NA secao ancorada e semantic_drift; "
            "(x) sem linha de base carimba `no_baseline` — a causa ganha nome "
            "proprio em vez de AFIRMAR uma mudanca que ninguem observou, o "
            "edge segue `stale`, e nunca vira semantic_drift; e um `.db` 1.7 "
            "e lido sem envenenar o SELECT "
            "principal (schema_version sobrevive — e o gatilho do upgrade); "
            "(y) slug colidido: a fatia cobre TODAS as ocorrencias; "
            "(z) alvo existente-mas-nao-indexado vira exists_unindexed (o "
            "inexistente continua broken) + wave_counter_drift acusa a onda "
            "declarada e ausente do disco, nunca a que tem lente; "
            "(aa) o modo dry NAO apaga o `brain.db` no upgrade de schema, e o "
            "`--apply` recria herdando `created_at`; "
            "(ab) colecao vazia DECLARADA (`[]  # razao`) nao e extracao-zero, "
            "e a sub-chave fora do vocabulario fechado continua acusada; "
            "(bb) a sequencia de fluxo top-level e o item de lista na coluna "
            "zero produzem ARESTA — parar de acusar nao e ler; "
            "(bc) a taxonomia de warning fecha nos DOIS sentidos (emitida -> "
            "declarada, declarada -> emitida) e o rebaixamento silencioso "
            "virou `warning_class_undeclared`; "
            "(bd) a fonte que declara `kind: operator-directive` (ou o "
            "sentinela `<inline>`) NAO vira aresta, e a fonte com arquivo "
            "continua virando; "
            "(be) o alvo sem bloco declarado quebra como "
            "`target_block_undeclared` — cura diferente de `section_not_found`, "
            "que continua valendo para o id errado dentro de bloco existente; "
            "(bf) o `metadata.yaml` ganha leitor de integridade — chave de topo "
            "que DESAPARECE entre rodadas e chave load-bearing ausente sao "
            "acusadas, e o arquivo intacto segue calado; "
            "(bg) o numero em PROSA e confrontado com a tabela que o marca como "
            "derivada, e nem a prosa correta nem o numero sem marca sao "
            "acusados; "
            "(bh) o artefato de revisao EMITE `supersedes` por secao — o "
            "EdgeType estava no catalogo e nenhuma capacidade o produzia; sem "
            "`revises` e sem `section` nao ha aresta; "
            "(ac) mapa inline `- {k: v}` vira entrada de verdade (virgula "
            "dentro de aspas preservada, misturavel com item em bloco); "
            "(ad) deliveries em `tasks/{d}/` de branch contam distinto e "
            "`spec_ref` por node-id resolve (com o sufixo `@branch`); "
            "(af) so o `type` que COLIDE com o catalogo de EdgeTypes vira "
            "aviso — o vocabulario canonico da chave segue calado; "
            "(ag) o mapa raiz que se declara automatico ganha detector de "
            "descumprimento (trunk-only, silencioso quando em dia); "
            "(ah) conjunto coeso integro nao acusa nada, e cada uma das cinco "
            "asserções pega a sua mutacao (inclusive o BANNER, que ate aqui "
            "era o unico artefato lido por humano e conferido por ninguem); "
            "(ai) `stamp_desync` exige DOIS sinais — mtime novo com conteudo "
            "intacto (clone fresco) nao dispara; "
            "(aj) o piso de conteudo DISCRIMINA — secao ancorada intacta pisa "
            "em `info`, secao reescrita nao pisa; "
            "(ak) canonizacao PARCIAL acusada, `.coreignore` exclui sem "
            "esvaziar o roster, e tema sem capacidade escritora vira `manual`; "
            "(al) o teto de 50 kB avisa ANTES de estourar, em duas faixas "
            "(80% comum / 70% append-only), oferecendo parte irma num caso e "
            "externalizacao ou rotacao do apendice no outro; "
            "(am) `superseded` fecha a delivery como `done`, e `blocked`/`pending` "
            "continuam nao fechando; "
            "(an) `#dod-*` resolve por prefixo e `#ac-*` pela chave `criterion_id` "
            "(que `\\bid:` nunca casava); ancora inexistente, prefixo trocado e id "
            "neutro continuam quebrando; "
            "(ao) o silenciador de canonizacao com medida P0 em `open` e acusado, "
            "e estado/prioridade/ausencia-do-silenciador discriminam; "
            "(ap) mapa raiz compara DIRETORIO, `missing` deixa de contar o `core/`, "
            "`manual_edges` com type invalido avisa em vez de sumir, "
            "`.refresh-backup/` e bloqueado para escrita, o padrao com barra casa em "
            "qualquer nivel, e os avisos saem com severidade "
            "ordenada — cada um com a sua contraprova; "
            "(aq) o canal de achados tem VOLTA (`closes_findings` -> `finding_closed_by`), "
            "a metadata declarada pelo tipo viaja na projecao, e duas devolucoes "
            "ao mesmo alvo deixam de colapsar; "
            "(ar) a projecao distingue ancorar no CONTEUDO de ancorar no INDICE "
            "de conjunto coeso, e o nome do arquivo de lente e confrontado com o "
            "roster canonico (slug e onda) — cada um com a sua contraprova; "
            "(as) a afirmacao de ausencia passa a exigir proveniencia, com o par "
            "reciproco `foresight_measures_missing`/`foresight_without_provenance` "
            "e as duas contraprovas; "
            "(at) `written_by`/`reconciled_by` separam quem ESCREVE de quem "
            "RECONCILIA, a prosa e conferida contra o core_index, o fragmento "
            "P19 sem header de artefato deixa de ser invisivel, e o drift ganha "
            "rollup por TEMA com severidade canonica; "
            "(au) o teto de substrato deixa de empurrar `task` e `qa-report` "
            "contra a propria qualidade, com o artefato comum do mesmo tamanho "
            "ainda avisado; "
            "(av) o contador declarado do bug-log e confrontado com o disco, "
            "com o valor certo calado e o campo ausente nao cobrado; "
            "(aw) a afirmacao de ausencia e RECONFERIDA contra o corpus corrente "
            "e o escopo da rodada datada e confrontado com o que nasceu depois "
            "dela — cada um com a sua contraprova; "
            "(ax) o valor que o SCHEMA documenta (`null` nu) deixa de virar no "
            "do grafo e de desligar detector, com o valor real ainda produzindo "
            "o efeito e a forma CITADA ainda sendo a string; "
            "(ay) o run-id que o schema documenta resolve, a isencao do apendice "
            "fecha sobre o conjunto coeso, e a severidade do tema deriva da "
            "MAGNITUDE em vez da densidade de ancoragem; "
            "(ba) `transversal_bindings.anchor_to[]` produz ARESTA (R1: era 0 "
            "em tres rodadas, com o campo declarado e o revisor cobrando) e a "
            "familia `harness_refs` existe, sem que a prosa do mesmo sub-bloco "
            "vire alvo; "
            "(bc) o coletor de classes de warning passou a ler o fonte por AST — o regex enxergava 21 de 40 e a guarda anti-extracao-vazia passava por DUAS; emissao por variavel, por `%` e por `+` agora sao vistas, e o piso deixou de ser metade; "
            "(bl) comentario YAML deixou de ser lido como secao (regua, forma "
            "`chave: valor`, slug vazio e code-fence filtrados), sem que heading "
            "de prosa com dois-pontos deixe de ser indexado; "
            "(bk) as TRES contagens da decisao transversal saem da projecao "
            "com o `uncited` NOMEADO, lendo as duas pontas de blocos distintos; "
            "(bi) a decisao TRANSVERSAL de lente ganhou estrada — a familia "
            "`decision_refs` materializa `decision_ref` e o lift "
            "`lens_decisions.anchor_to` produz aresta, com alvos DISTINTOS "
            "(sem isso a assercao passaria pela rota errada) e a prosa do "
            "sub-bloco seguindo sem virar alvo; (bj) `EDGE_TYPES` e o CHECK "
            "do SQLite sao confrontados — o catalogo vive em tres lugares a "
            "mao, e a tabela do edge-schema estava TRES atras do motor; "
            "(bp) o eixo que o (bj) NAO cobre: catalogo x EMISSORES — "
            "`implements` passou 36 releases declarado nos dois catalogos, com "
            "exemplo literal no schema, e sem nenhum caminho do motor que o "
            "emitisse; a isencao dos reversos naturais e derivada de "
            "`NATURAL_REVERSE` (estrutural, nao lista a mao), o catalogo lido "
            "por AST e confrontado com o de memoria (senao parse quebrado "
            "reporta zero orfaos), e as tres contraprovas cobrem o tipo orfao "
            "plantado e a exclusao do passthrough `manual_edges` — que hoje e "
            "guarda de FUTURO (o `.get()` dinamico ja nao resolve por AST) e "
            "por isso so pode ser exercitada em fonte sintetica; "
"(br) o vocabulario FECHADO do `_list_of_maps` tem CENSO — familias colhidas por AST das chamadas reais x sub-chaves de item declaradas nos schemas, com isencao que exige razao E VIGENCIA (isencao cujo alvo sumiu FALHA) e piso NOMINAL de familias (um piso por nome nao se satisfaz por acidente); a classe reincidiu 6 vezes entre v1.107.0 e v1.153.0 regida por um comentario, e a 1a rodada do censo ja acusou um HOMONIMO aninhado (`code_measurements.parts[]`) e o proprio scanner cego a `familia:` com comentario de linha; "
                        "(bs) `anchor_to` e convencao RESERVADA com roster de leitor — todo bloco-pai de `anchor_to` nos schemas precisa de emissor no motor ou isencao: 5 de 7 blocos emitiam ZERO (o R1 da v1.144.0 intacto nos vizinhos, incluindo o `empirical[]` cuja cura da v1.142.0 lia uma chave que o parser descartava — 96 releases morto com aparencia de resolvido); o e2e prova as DUAS formas de YAML chegando na projecao e o slug nu seguindo excluido; "
                        "(bt) os TRES catalogos de `anchor_refs` (slice-spec x delivery-cut x motor) sao comparados — o verificador de schemas irmaos que o proprio delivery-cut pedia desde v1.110.0 —, o contrato do index e asserido chave a chave (a tupla dizia 15 com o emissor produzindo 19), e a projecao nova (universo do portal, track+totals no header, os cinco computados-e-nao-projetados do core_index) e provada presente; "
                        "(bu) a FRONTEIRA ESTOCASTICA reconectada — os refs que o schema prometia 'convertidos pelo brain-map' viviam em blocos de CORPO com 0 emissores; subiram ao frontmatter (§8-bis) e o emissor cumpre a promessa com tres despachos (risk_refs -> depends_on; harness_refs -> empirical_anchor para core/ e depends_on para lente; golden_dataset_ref -> source com alvo exists_unindexed no App), provados ponta a ponta com a contraprova de que prosa e ancora local nao viram alvo; "
                        "(bv) o REALIZADO contra o DECLARADO — a regra 26 declarava a oposicao desde v1.80.0 e nada comparava: o motor ganha a metade aritmetica (files_touched_outside_writes_to com o arquivo NOMEADO e prefixo de App normalizado; writes_to_untouched como info; territory_realized_gap so com mapa aprovado, calando quando touches[] declara a classe) e a regra 7 do bug-log ganha o validador prometido desde v0.10.0 (impacto sem manual_edge acusado; com o edge, calado); "
                        "(bw) o DONO DA PERGUNTA REVERSA censado — o (bp) fechou o emissor e a auditoria mediu 8 EdgeTypes write-only por nome no lado do consumidor; a tabela do edge-schema declara o dono de cada pergunta reversa (projection_block/skill_query/agent_step/reverse_index_traversal/declared_latent-com-razao) e o censo compara catalogo x catalogo nos dois sentidos, com piso e com a razao dos latentes obrigatoria; e o alias declarado references->source honra ~97 instrucoes de prosa que mandavam declarar um tipo que nunca esteve no catalogo (a aresta era descartada com warning e o §5.12 acusava a lente que consumiu); "
                        "(bq) a COBERTURA POR LENTE sai da projecao com os DOIS numeros separados — o numerador (`anchored_by`) e derivavel hoje das arestas tipadas, sem campo novo, e o denominador (`slices_touching`) sai de `touches[]` + o mapa do plugin; `corpus_size` e o TOTAL INDEPENDENTE, sem o qual zero pares e zero saude sao o mesmo numero; e as tres contraprovas cobrem a classe declarada A MAO, a distincao entre ZERO MEDIDO e NULL (medido-e-zero nao pode colapsar com nao-medido) e a exclusao de `secondary` do denominador (ancorar a lente que so CONSULTA o artefato nao e olhar para ele); as sub-chaves de `touches[]` entram no vocabulario FECHADO do `_list_of_maps` na MESMA release que cria o bloco, senao ele existe no schema e nao existe para o motor; "
                        "(bn) a COBERTURA DE SUPERFICIE sai da projecao — denominador do inventario human-gated de `core/wireframes/`, numerador da aresta nova, a pagina sem dono NOMEADA, e as duas contraprovas (a fatia que abriu a lente e a que declarou `false` explicito saem caladas); (bo) todo tema DECLARADO canonizavel tem escritor no motor — o mapa e mantido a mao e nao tinha detector: medido 6 topicos como `manual` na v1.103.0 e 6 OUTRA VEZ na v1.146.0, com membros novos, porque toda release que criou um tema esqueceu a linha; os dois temas genericos sao isencao DECLARADA e o parser prova que enxerga a tabela; (bm) `frontend_profile.anchor_to[]` produz ARESTA — o R1 sobrevivendo no campo VIZINHO ao que foi curado: `frontend_profile` tinha ZERO ocorrencias em `hooks/`, com o campo no schema desde a v1.51.0 e o revisor cobrando fidelidade contra ele; o slug NU de lente segue como exclusao DECLARADA (nao vira `broken` fabricado) e a prosa do bloco segue sem virar alvo; (az) o frontmatter INTEGRO fora da posicao zero e acusado — e a "
            "regua horizontal, o arquivo correto e o bloco sem fechamento "
            "seguem calados, que e o que separa este detector de um que seria "
            "desligado na primeira rodada.\n")
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Exception as exc:   # nunca deixa stacktrace cru vazar como sucesso
        sys.stderr.write(f"[brain_rebuild] erro fatal: {exc}\n")
        import traceback
        traceback.print_exc()
        sys.exit(1)

