# Template: Architecture Decision Record
# Localização (trunk): {project-slug}-brain/gates/{gate-type}/adr-{id}.md
# Localização (branch, v1.7.0+): {project-slug}-brain/gates/branches/{NNN}-{branch-slug}/{gate-type}/adr-{id}-(extend|revision)-{nome}.md (NNN = indice cronologico zero-padded — ver _core/BRANCH_FOLDER_NAMING.md)
> **Convencao de nome (v1.80.0+): o slug nomeia o ASSUNTO, nunca o veredito.** Um ADR e emendavel — `status` transita para `superseded`/`deprecated` — e um nome de arquivo que carrega a decisao continua **afirmando o veredito revogado** depois disso. Toda ancora que aponte para ele (`adr_refs[]`, `canonical_adr_invalidated`, `supersedes`) le o nome como afirmacao, e nenhum campo do corpo contradiz o nome. O veredito vive no `title` e no `status`, que sao emendaveis; o slug vive no assunto, que nao muda. ADRs ja materializados **nao sao renomeados** (as ancoras apontam para eles) — a convencao vale para os novos.
# Schema: schemas/gates/architecture-gate-schema.md ou schemas/gates/stack-gate-schema.md
# Schemas do grafo: schemas/_graph/edge-schema.md, schemas/_graph/graph-snapshot-schema.md
# Anchor format: paths em sources[]/manual_edges[]/supersedes/canonical_adr_invalidated sao SEMPRE relativos ao Brain root (sem prefixo {slug}-brain/).

---
id: "adr-{sequential-id}"
gate: architecture | stack
status: accepted | superseded | deprecated
date: "{ISO-8601}"
enforced_by: string | null      # v1.80.0+ — o que FORCA esta decisao a valer: um teste
                                #   arquitetural, um lint, um check de CI, um finding de reviewer.
                                #   `null` EXPLICITO e resposta legitima e informativa (a decisao
                                #   vale por convencao); campo AUSENTE nao e. Uma garantia
                                #   verificavel sem `enforced_by` e prosa aspiracional — o ADR
                                #   promete uma propriedade e nada a converte em checagem.
project_slug: "{project-slug}"

# Active Track (Princípio 11 — resolucao de path antes da escrita)
active_track:
  type: "{trunk | branch}"
  branch_slug: "{branch-slug-or-null}"

# Modo de operacao em branch (NOVO em v0.4.0 — Princípio 13)
# - null em ADRs do trunk
# - "extend" em ADRs de branch que decidem slot novo (nao invalida ADR canonico)
# - "reopen" em ADRs de branch que invalidam ADR canonico (cria revision-ADR)
branch_mode: null  # null | extend | reopen

# Apenas quando branch_mode = "reopen": path do ADR canonico invalidado pela revision-ADR
# Sincronizado com branch-manifest.md#canonical_divergences.adr_invalidations[]
# Exemplo (revision-ADR em branch que invalida decisao canonica):
#   canonical_adr_invalidated: "gates/architecture/adr-001-monolito-modular.md"
# Este campo e lido automaticamente pelo brain-map para emitir edge tipado "invalidates".
# Se omitido em revision-ADR, o edge nao e emitido — fallback: declarar em manual_edges[].
canonical_adr_invalidated: null  # string (path-ancora) | null

# Apenas quando este ADR substitui outro (status=superseded ou revision-ADR consolidado pos-merge)
# Path-ancora relativo ao Brain root do ADR substituido
supersedes: null  # string (path-ancora) | null

# Fontes (modelagens e premissas que motivaram esta decisao — alimenta o grafo)
sources: []
# Exemplo:
#   - path: "modeling/wave-2/lens-01-domain.md"
#     type: lens
#     description: "Bounded contexts identificados que orientam a topologia"

# Consumidores (lentes, specs, ADRs filhos — back-filled pelo brain-map)
consumers: []

# Edges manuais
# - "depends_on" outro ADR (decisao predecessora obrigatoria)
# - "invalidates" outro ADR (revision em branch — sincronizado com canonical_adr_invalidated)
# - "supersedes" outro ADR (substituicao formal apos merge — sincronizado com supersedes)
manual_edges: []
# Exemplo (revision-ADR em branch):
#   - to: "gates/architecture/adr-001-monolito-modular.md"
#     type: invalidates
#     rationale: "branch decide microservicos por requisito de escalabilidade isolada"
#     target_section: null
# Exemplo (ADR consolidado pos-merge que substitui canonico):
#   - to: "gates/architecture/adr-001-monolito-modular.md"
#     type: supersedes
#     rationale: "decisao de microservicos consolidada apos merge da branch"
#     target_section: null
---

## Titulo

<!-- Titulo descritivo da decisao -->

## Contexto

<!-- O que das modelagens anteriores motivou esta decisao -->

## Decisao

<!-- A decisao tomada -->

## Opcoes Consideradas

| Opcao | Status | Racional |
|-------|--------|----------|
| <!-- opcao --> | chosen / rejected / deferred | <!-- por que --> |

## Racional

<!-- Racional completo da decisao -->

## Consequencias

### Positivas
<!-- Consequencias positivas -->

### Negativas (trade-offs aceitos)
<!-- Consequencias negativas aceitas conscientemente -->

### Riscos Residuais
<!-- Riscos que permanecem -->

## Dependencias

<!-- ADRs que esta decisao depende ou afeta -->

## Fontes de Modelagem

<!-- Artefatos que informaram a decisao (paths ancora) -->

## Premissas de Revisao

<!-- Premissas que, se invalidadas, justificam revisao desta decisao -->

## Regras Praticas Aplicadas

<!-- Regras praticas que influenciaram (ex: multi-superficie -> Headless+BFF) -->
