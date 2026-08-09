# Template: Local Architecture Decision Record (escopo de fatia/subsistema/named_set)
# Localização (trunk): {project-slug}-brain/sdd/plans/local-adrs/{adr-id}-{slug}.md
# Localização (branch, v1.7.0+): {project-slug}-brain/sdd/branches/{NNN}-{branch-slug}/plans/local-adrs/{adr-id}-{slug}.md (NNN = indice cronologico zero-padded — ver _core/BRANCH_FOLDER_NAMING.md)
> **Convencao de nome (v1.80.0+): o slug nomeia o ASSUNTO, nunca o veredito.** Um ADR e emendavel — `status` transita para `superseded`/`deprecated` — e um nome de arquivo que carrega a decisao continua **afirmando o veredito revogado** depois disso. Toda ancora que aponte para ele (`adr_refs[]`, `canonical_adr_invalidated`, `supersedes`) le o nome como afirmacao, e nenhum campo do corpo contradiz o nome. O veredito vive no `title` e no `status`, que sao emendaveis; o slug vive no assunto, que nao muda. ADRs ja materializados **nao sao renomeados** (as ancoras apontam para eles) — a convencao vale para os novos.
# Schema: schemas/sdd/impl-plan-schema.md (campo local_adrs[])
# Schemas do grafo: schemas/_graph/edge-schema.md, schemas/_graph/graph-snapshot-schema.md
# Anchor format: paths em sources[]/manual_edges[]/global_adr_ref sao SEMPRE relativos ao Brain root (sem prefixo {slug}-brain/).
#
# Diferenca para ADR global: local-ADR vive sob `sdd/plans/local-adrs/`, escopo restrito a slice/subsystem/named_set,
# nunca contradiz ADR global (refina). Promotable=true sinaliza candidatura a promocao a ADR global em ciclo futuro.

---
id: "local-adr-{sequential-id}"
type: local
project_slug: "{project-slug}"
impl_plan_ref: "impl-plan-{delivery-id}"
date: "{ISO-8601}"
status: accepted | superseded | deprecated
enforced_by: string | null      # v1.80.0+ — o que FORCA esta decisao a valer: um teste
                                #   arquitetural, um lint, um check de CI, um finding de reviewer.
                                #   `null` EXPLICITO e resposta legitima e informativa (a decisao
                                #   vale por convencao); campo AUSENTE nao e. Uma garantia
                                #   verificavel sem `enforced_by` e prosa aspiracional — o ADR
                                #   promete uma propriedade e nada a converte em checagem.

# Active Track (Princípio 11 — resolucao de path antes da escrita)
active_track:
  type: "{trunk | branch}"
  branch_slug: "{branch-slug-or-null}"

# Escopo da decisao local
scope: slice | subsystem | named_set
scope_name: "{nome-do-escopo}"

# ADR global que esta decisao refina (NUNCA contradiz)
global_adr_ref: null  # string (path-ancora) | null

# Se a decisao local e candidata a promocao para ADR global em ciclo futuro
promotable: false

# Fontes (spec/plano/lentes que motivaram a decisao local)
sources: []
# Exemplo:
#   - path: "sdd/plans/impl-plan-{delivery-id}.md"
#     type: impl_plan
#     description: "Plano que motivou a decisao local"

# Consumidores (tasks/contratos derivados — back-filled pelo brain-map)
consumers: []

# Edges manuais
# - "depends_on" ADR global (refinamento)
# - "supersedes" outro local-ADR substituido
manual_edges: []
# Exemplo:
#   - to: "gates/architecture/adr-001-monolito-modular.md"
#     type: depends_on
#     rationale: "refina decisao global de monolito modular para escopo da fatia"
#     target_section: null
---

## Titulo

<!-- Titulo descritivo da decisao local -->

## Contexto

<!-- O que da spec/plano motivou esta decisao local -->

## Decisao

<!-- A decisao tomada no escopo (slice/subsystem/named_set) -->

## Refinamento sobre ADR Global

<!-- Como esta decisao refina (sem contradizer) o ADR global referenciado em global_adr_ref -->

## Racional

<!-- Racional completo da decisao -->

## Consequencias

### Positivas
<!-- Consequencias positivas no escopo -->

### Negativas (trade-offs aceitos)
<!-- Consequencias negativas aceitas conscientemente no escopo -->

## Promocao a Global (se promotable=true)

<!-- Criterios para promover a ADR global; sinais que indicariam que o escopo deve se expandir -->
