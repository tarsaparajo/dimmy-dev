---
# Template: Local Architecture Decision Record (escopo de fatia/subsistema/named_set)
# Localização (trunk): {project-slug}-brain/sdd/plans/local-adrs/{adr-id}-{slug}.md
# Localização (branch, v1.7.0+): {project-slug}-brain/sdd/branches/{NNN}-{branch-slug}/plans/local-adrs/{adr-id}-{slug}.md (NNN = indice cronologico zero-padded — ver _core/BRANCH_FOLDER_NAMING.md)
# Schema: schemas/sdd/impl-plan-schema.md (campo local_adrs[])
# Schemas do grafo: schemas/_graph/edge-schema.md, schemas/_graph/graph-snapshot-schema.md
# Anchor format: paths em sources[]/manual_edges[]/global_adr_ref sao SEMPRE relativos ao Brain root (sem prefixo {slug}-brain/).
#
# Diferenca para ADR global: local-ADR vive sob `sdd/plans/local-adrs/`, escopo restrito a slice/subsystem/named_set,
# nunca contradiz ADR global (refina). Promotable=true sinaliza candidatura a promocao a ADR global em ciclo futuro.
id: "local-adr-{sequential-id}"
type: local
project_slug: "{project-slug}"
impl_plan_ref: "impl-plan-{delivery-id}"
date: "{ISO-8601}"
status: accepted | superseded | deprecated
enforced_by: string | null      # v1.80.0+ — o que FORCA esta decisao a valer: um teste
# v1.101.0+ — vale aqui a mesma tripla do ADR de gate: `string` resolvivel = mecanismo;
#   `null` explicito = convencao registrada; PROSA descrevendo ausencia = o terceiro
#   estado, que passa por mecanismo em qualquer contagem. Ver `templates/brain/adr.md`.
                                #   arquitetural, um lint, um check de CI, um finding de reviewer.
                                #   `null` EXPLICITO e resposta legitima e informativa (a decisao
                                #   vale por convencao); campo AUSENTE nao e. Uma garantia
                                #   verificavel sem `enforced_by` e prosa aspiracional — o ADR
                                #   promete uma propriedade e nada a converte em checagem.

# --- O ADR que se auto-falsifica (v1.92.0+) --------------------------------
# `enforced_by` (v1.80.0+) cobre o que FORCA a decisao a valer. Falta a outra
# metade: o que **derruba** a decisao quando o mundo muda. Um ADR local afirma
# algo sobre o sistema — "o servico X nao expoe o campo Y", "o limite e N",
# "esta operacao nao e atomica" — e essas afirmacoes **apodrecem**. Nao e
# hipotese: o ADR local de maior consequencia observada em campo apodreceu em
# **oito horas**, e continuou governando decisoes por dias depois disso, porque
# nada no registro dizia como conferir.
#
# `null` EXPLICITO continua sendo resposta legitima quando a afirmacao nao e
# mecanicamente conferivel (juizo de design, trade-off aceito). Campo AUSENTE
# nao e — e a diferenca entre "nao ha como falsificar isto" e "ninguem pensou
# em como".
verification_command: string | null   # o comando que CONFIRMA ou REFUTA a afirmacao do ADR
verification_predicate: string | null # a condicao DECIDIVEL sobre a saida ("exit 0", "0 ocorrencias",
                                      #   "o campo aparece"). Escrever o predicate REVELA comando
                                      #   indecidivel: sem predicate, o comando nao serve de verificacao.
verification_last_run:                # null ate a primeira execucao
  ran_at: string | null               # ISO-8601 (helper canonico)
  exit_code: integer | null
  output_tail: string | null          # as ultimas linhas da saida — evidencia, nao resumo
  verdict: confirmed | refuted | inconclusive | not_runnable | null
  # v1.119.0+ — o ciclo de vida do ADR local, e COMO ele foi derrubado.
  #
  # Medido: **3 de 19 refutados** e **8 de 13 nao-aplicaveis**. Os dois numeros
  # sao informacao, e nenhum dos dois tinha campo: um ADR local sem `status`
  # nao distingue "vale", "foi trocado" e "nunca se aplicou".
  #
  # `refutation_mode` importa porque **uma decisao trocada por gosto e uma
  # derrubada por medicao ensinam coisas diferentes** — a segunda vale para
  # todo projeto com o mesmo substrato; a primeira, so para este.
  status: active | superseded | refuted | not_applicable
  refutation_mode: external_measurement | implementation | mutation | null
                                  # obrigatorio quando status: refuted
  adr_reexecution: applicable | not_applicable
                                  # `not_applicable` e a resposta honesta para 8 de 13:
                                  #   a decisao nao tem comando que a reexecute, e exigir
                                  #   um produz comando inventado — que e pior que campo vazio.
  # v1.114.0+ — `not_runnable`: a reexecucao NAO foi possivel (a dependencia
  # sumiu, o ambiente nao existe mais, o comando exige credencial que o
  # verificador nao tem). Nao e `inconclusive`, que significa "rodou e nao
  # decidiu": aqui **nao rodou**, e tratar os dois como um so faz a decisao
  # parecer conferida.
  verification_requires: [string]
  # v1.114.0+ — as pre-condicoes que a reexecucao EXIGE. O campo tinha **0
  # ocorrencias** no plugin, e projetos ja o preenchiam por conta propria — um
  # campo que o substrato inventa e o sinal mais forte de que ele faltava.
  # LEITOR: o `impl-orchestrator` no passo 3.5 (carimbo de `verification_last_run`),
  # que sem ele nao sabe distinguir "o comando falhou" de "o comando nao podia rodar".
# LEITOR: `impl-reviewer` pela Rota 3 (roda o comando e compara) e `/qa`.
#   ADR com `verification_command` e `verification_last_run` vazio ou mais velho
#   que a mudanca que o ADR governa = finding `local_adr_unverified`.
#   Veredito `refuted` NAO e falha do revisor: e o ADR cumprindo a funcao — a
#   decisao deve transitar para `superseded` com o novo fato registrado.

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

> **Convencao de nome (v1.80.0+): o slug nomeia o ASSUNTO, nunca o veredito.** Um ADR e emendavel — `status` transita para `superseded`/`deprecated` — e um nome de arquivo que carrega a decisao continua **afirmando o veredito revogado** depois disso. Toda ancora que aponte para ele (`adr_refs[]`, `canonical_adr_invalidated`, `supersedes`) le o nome como afirmacao, e nenhum campo do corpo contradiz o nome. O veredito vive no `title` e no `status`, que sao emendaveis; o slug vive no assunto, que nao muda. ADRs ja materializados **nao sao renomeados** (as ancoras apontam para eles) — a convencao vale para os novos.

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

## Riscos Residuais (v1.98.0+)

Mesma estrutura do ADR global (`templates/brain/adr.md`): `residual_risks[]` com `premise`, `load_bearing_for`, `if_fails` e **`verification_state`** (`verified | refuted | partial | unverified`, default `unverified`).

A tabela em prosa tinha coluna para *"se falhar"* e nenhuma para *"eu medi"* — e o ADR congela enquanto a medicao chega depois. Medido: quatro pre-condicoes load-bearing, **dois meses, zero medicoes**, uma delas governando diferenca de custo de quase **10x**.

## Verificacao da afirmacao (v1.92.0+)

{Qual afirmacao sobre o sistema este ADR faz, e como confirma-la ou refuta-la. Se `verification_command` e `null`, dizer POR QUE a afirmacao nao e mecanicamente conferivel — juizo de design e trade-off aceito sao razoes legitimas; "ninguem pensou em como" nao e.}

**Ultima verificacao:** {ran_at} — {verdict} (exit {exit_code}).

> Veredito `refuted` nao e falha da verificacao: e o ADR cumprindo a funcao. A decisao transita para `superseded`, e o fato novo entra no ADR que a substitui.

## Promocao a Global (se promotable=true)

<!-- Criterios para promover a ADR global; sinais que indicariam que o escopo deve se expandir -->
