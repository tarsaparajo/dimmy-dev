# Template: Briefing do Trunk
# Localizacao: {project-slug}-brain/briefing/briefing.md
# Schema: schemas/briefing/briefing-schema.md
# Schemas do grafo: schemas/_graph/edge-schema.md, schemas/_graph/graph-snapshot-schema.md
# Anchor format: paths em sources[]/manual_edges[] sao SEMPRE relativos ao Brain root (sem prefixo {project-slug}-brain/).

---
id: briefing
version: "0.1.0"
project_slug: "{project-slug}"
last_updated: "{ISO-8601}"
readiness_score: null
readiness_gaps: []

# Substrato (fragmentacao coesa P19) — atualizado pelo briefing-ingest quando o briefing
# atinge o gatilho de fragmentacao (~50kB / 20k tokens). Default: monolito.
substrate_status: monolith   # monolith | cohesive_index
cohesive_set_id: null        # preenchido pelo brain-map quando substrate_status = cohesive_index

# Active Track (Principio 11 — briefing canonico vive no trunk)
active_track:
  type: trunk
  branch_slug: null

# Branches abertas que evoluem o briefing (mantido pelo evolving-router e skill /track).
active_branches: []

# Fontes externas que alimentaram o briefing (entrevistas, documentos, etc.)
# Para fontes fora do Brain, use type: external e path descritivo.
sources: []

# Consumidores (lentes que ancoram no briefing — back-filled pelo brain-map)
consumers: []

# Edges manuais (raros para briefing; reservar para depends_on de outro briefing)
# Tipos seguem catalogo canonico: schemas/_graph/edge-schema.md
manual_edges: []
---

# Briefing — {project-slug}

<!--
Este arquivo cresce a partir do que o operador injeta via /ingest.

FORMA: prosa tecnica densa e agnostica de stack. Paragrafos narrativos
descrevem visao, atores, jornadas, integracoes, restricoes — o que o
operador disser. Tabelas quando estrategicas (matriz, comparacao,
listagem com atributos). Negrito em termos canonicos do dominio.

TOPOLOGIA: titulos (##) e subtitulos (###) emergem do conteudo capturado.
NAO ha esqueleto fixo. Secoes nascem com pelo menos um paragrafo inicial
e crescem em iteracoes posteriores. Topologia e funcao do produto, nao
do template.

PROIBIDO: blocos de codigo de qualquer linguagem. Codigo embutido pelo
operador e transformado em paragrafo descritivo do que o codigo faz.
Codigo pertence a modelagem (lentes), nao ao briefing.

PROIBIDO: bullet points como forma narrativa primaria, numeracao posicional
de secoes (## 1., ## Secao 3), secoes vazias aguardando preenchimento.

UNICO APENDICE FIXO: ## Historico de Iteracoes ao final, com log
append-only em prosa.

Ver schemas/briefing/briefing-schema.md (Contrato de Forma + Decomposicao
Semantica em Secoes Dinamicas) e _core/COHESIVE_FRAGMENTATION_PROTOCOL.md
quando substrate_status virar cohesive_index.
-->

## Historico de Iteracoes

<!-- Append-only. Cada entrada em paragrafo proprio com timestamp ISO-8601,
identificador da iteracao, action e resumo. Vide schema regra 9. -->
