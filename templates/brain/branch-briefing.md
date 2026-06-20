# Template: Briefing de Branch
# Localizacao (v1.7.0+): {project-slug}-brain/briefing/branches/{NNN}-{branch-slug}/branch-briefing.md (NNN = indice cronologico zero-padded — ver _core/BRANCH_FOLDER_NAMING.md)
# Schema: schemas/briefing/briefing-schema.md (briefing-mestre + delta-branch)
# Schemas do grafo: schemas/_graph/edge-schema.md, schemas/_graph/graph-snapshot-schema.md
# Anchor format: paths em sources[]/manual_edges[] sao SEMPRE relativos ao Brain root (sem prefixo {slug}-brain/).

---
id: "branch-briefing-{branch-slug}"
version: "0.1.0"
project_slug: "{project-slug}"
parent_briefing_version: "{versao-do-trunk-quando-branch-foi-criada}"
branch_ref: "briefing/branches/{NNN}-{branch-slug}/"   # v1.7.0+ — pasta numerada cronologicamente
scope: "{resumo-do-escopo}"
last_updated: "{ISO-8601}"
readiness_score: null
readiness_gaps: []

# Substrato (fragmentacao coesa P19). Branches geralmente sao curtas — manter monolith.
# Se a branch crescer alem de ~50kB / 20k tokens, fragmentacao pode ser ativada.
substrate_status: monolith   # monolith | cohesive_index
cohesive_set_id: null        # preenchido pelo brain-map quando substrate_status = cohesive_index

# Active Track (Principio 11 — este artefato vive na pista da branch)
active_track:
  type: branch
  branch_slug: "{branch-slug}"

# Fontes (briefing trunk + manifest da branch — v1.7.0+: briefing-consolidated.md descontinuado)
sources:
  - path: "briefing/briefing.md"
    type: briefing
    description: "Briefing trunk usado como contexto macro pela branch (v1.7.0+ — fonte unica)"
  - path: "briefing/branches/{NNN}-{branch-slug}/branch-manifest.md"
    type: manifest
    description: "Manifest da branch declarando intent, escopo e impacto"

# Consumidores (lentes da branch, specs da branch — back-filled pelo brain-map)
consumers: []

# Edges manuais (depends_on do briefing trunk e/ou outras branches)
# Tipos seguem catalogo canonico: schemas/_graph/edge-schema.md
manual_edges: []
---

# Branch Briefing — {branch-slug}

<!--
Este arquivo descreve a demanda da branch. Cresce a partir do que o operador
injeta via /ingest em modo branch.

FORMA: prosa tecnica densa e agnostica de stack. Paragrafos narrativos.
Tabelas quando estrategicas. Negrito em termos canonicos.

TOPOLOGIA: titulos (##) e subtitulos (###) emergem do escopo da branch.
Branch estreita (i18n para um locale) pode ter 3 titulos; branch ampla
(novo subdominio com novas integracoes) pode ter 15 titulos. NAO ha
esqueleto fixo. A topologia da branch reflete branch-manifest.md#intent.

PROIBIDO: blocos de codigo de qualquer linguagem, bullet points como forma
narrativa primaria, numeracao posicional de secoes, secoes vazias.

UNICO APENDICE FIXO: ## Historico de Iteracoes ao final, com log
append-only DESTA branch (nao toca o trunk nem o consolidado).

Ver schemas/briefing/briefing-schema.md (Contrato de Forma + Decomposicao
Semantica em Secoes Dinamicas).
-->

## Historico de Iteracoes

<!-- Append-only. Iteracoes desta branch apenas. -->
