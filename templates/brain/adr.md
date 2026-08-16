---
# Template: Architecture Decision Record
# Localização (trunk): {project-slug}-brain/gates/{gate-type}/adr-{id}.md
# Localização (branch, v1.7.0+): {project-slug}-brain/gates/branches/{NNN}-{branch-slug}/{gate-type}/adr-{id}-(extend|revision)-{nome}.md (NNN = indice cronologico zero-padded — ver _core/BRANCH_FOLDER_NAMING.md)
# Schema: schemas/gates/architecture-gate-schema.md ou schemas/gates/stack-gate-schema.md
# Schemas do grafo: schemas/_graph/edge-schema.md, schemas/_graph/graph-snapshot-schema.md
# Anchor format: paths em sources[]/manual_edges[]/supersedes/canonical_adr_invalidated sao SEMPRE relativos ao Brain root (sem prefixo {slug}-brain/).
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
                                #
                                # v1.101.0+ — O CAMPO MORRIA NO ARQUIVO ONDE NASCIA. Zero leitores
                                #   no fecho do gate, zero no `wave-reviewer`, zero nos schemas de
                                #   gate: o valor era escrito e nunca somado. Um campo que ninguem
                                #   agrega responde por UM ADR e nao responde a pergunta que o fez
                                #   existir — *"desta decisao inteira, quanto vale por mecanismo e
                                #   quanto vale por lembranca?"*
                                #
                                # v1.101.0+ — O TERCEIRO ESTADO, e e ele que mente. A doutrina
                                #   previu dois (`string` = mecanismo; `null` = convencao,
                                #   registrada). A medicao encontrou um terceiro: **PROSA
                                #   descrevendo a ausencia** — `enforced_by: "nenhum — a decisao
                                #   vale por convencao entre os times"`. Sintaticamente e uma
                                #   `string`, entao todo contador de "ADRs com enforcement" o conta
                                #   como MECANIZADO. O `null` explicito e honesto e visivel; a prosa
                                #   e a *unica* das tres formas que produz um numero errado.
                                #   Detector: `adr_enforcement_prose` (`medium`) — `enforced_by`
                                #   textual sem referencia resolvivel (caminho de arquivo, nome de
                                #   check de CI, id de finding, comando). A cura e trocar por `null`
                                #   explicito, que diz a MESMA coisa sem enganar o contador.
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

> **Convencao de nome (v1.80.0+): o slug nomeia o ASSUNTO, nunca o veredito.** Um ADR e emendavel — `status` transita para `superseded`/`deprecated` — e um nome de arquivo que carrega a decisao continua **afirmando o veredito revogado** depois disso. Toda ancora que aponte para ele (`adr_refs[]`, `canonical_adr_invalidated`, `supersedes`) le o nome como afirmacao, e nenhum campo do corpo contradiz o nome. O veredito vive no `title` e no `status`, que sao emendaveis; o slug vive no assunto, que nao muda. ADRs ja materializados **nao sao renomeados** (as ancoras apontam para eles) — a convencao vale para os novos.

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

<!-- v1.98.0+ — ESTRUTURADO. A tabela em prosa tinha coluna para "se falhar" e
     NENHUMA para "eu medi". O ADR fecha `status: accepted`, a medicao chega
     depois, e nao tinha casa: medido, QUATRO pre-condicoes declaradas como
     risco residual atravessaram DOIS MESES com ZERO medicoes ate alguem pedir —
     e as quatro eram consulta a documentacao de fornecedor, nenhuma exigindo
     uma linha de codigo. Uma delas governava diferenca de custo de quase 10x no
     item mais caro da operacao. A alternativa foi INVENTAR uma secao ad-hoc,
     que cada projeto reinventaria de um jeito diferente — tornando a
     informacao nao consultavel por nenhum mecanismo. -->

```yaml
residual_risks:
  - id: "RR-1"
    premise: string                # a afirmacao sobre o mundo que a decisao pressupoe
    load_bearing_for: string       # O QUE cai junto se ela for falsa
    if_fails: string               # o que fazer entao (o ADR ja escrevia isto)
    verification_state: unverified # verified | refuted | partial | unverified
                                   #   default `unverified` — e o estado honesto
                                   #   de uma premissa que ninguem leu de volta
    verified_at: null              # ISO-8601 (helper canonico)
    verified_by: null              # comando, documento ou pessoa
    finding: null                  # o achado aberto quando `refuted`
```

> **`verification_state: refuted` NAO e falha da verificacao — e o ADR cumprindo a funcao.** Uma das quatro medicoes de campo **refutou** a premissa, e o ADR **ja dizia o que fazer**; nao havia passo que lesse um risco refutado, nem detector, nem aresta. A refutacao derrubava a premissa de um achado `high` a jusante — que continuaria vivo, apoiado num pressuposto **sabidamente falso**, se ninguem tivesse escrito a conexao a mao.
>
> **`residual_risk_refuted` (`high`)** cobre exatamente isso: risco com `verification_state: refuted` e sem finding aberto que carregue a consequencia. A assimetria que ele fecha: *o plugin tem detector para achado nao absorvido, para consumo canonico ausente, para drift de DAG, para canonizacao parcial e para conjunto coeso malformado — e nenhum para a premissa que o proprio ADR declarou que precisaria ser conferida.*
>
> **Consumidor natural:** `/readiness launch` lista os `unverified` como **dimensao propria** — *um risco que ninguem leu de volta e uma premissa disfarcada de ressalva, e o gate de go-live e o ultimo lugar onde ainda da para le-la.*

## Dependencias

<!-- ADRs que esta decisao depende ou afeta -->

## Fontes de Modelagem

<!-- Artefatos que informaram a decisao (paths ancora) -->

## Premissas de Revisao

<!-- Premissas que, se invalidadas, justificam revisao desta decisao -->

## Regras Praticas Aplicadas

<!-- Regras praticas que influenciaram (ex: multi-superficie -> Headless+BFF) -->
