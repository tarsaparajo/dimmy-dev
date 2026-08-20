---
id: "dag-wave-{wave-number}"
type: decision-axes-gate
wave: {wave-number}
status: in_progress
created_at: "{ISO-8601}"
completed_at: null
project_slug: "{project-slug}"
active_track:
  type: {trunk | branch}
  branch_slug: {null | <slug>}

# Fontes (briefing + ondas anteriores + gates fechados que orientaram as decisoes)
sources:
  - path: "briefing/briefing.md"
    type: briefing
    description: "Briefing consultado pelo gate"
  # adicione ondas anteriores e gates fechados consumidos

# Consumidores (lentes desta onda — preenchido pelo brain-map quando lentes ancorarem)
consumers: []

manual_edges: []
---

# Decision Axes Gate — Onda {wave-number}

## Contexto consumido

- **Briefing:** `{path-briefing-track-ativa}`
- **Ondas anteriores na track ativa:**
  - Onda {N}: lentes {lista}, em `{path}`
- **Gates consultados:**
  - Architecture Gate: ADRs `{lista}` (se aplicavel)
  - Stack Gate: ADRs `{lista}` (se aplicavel, em DAG da Onda 8 ou Phase 2)
- **Branches ativas no momento:** `{lista de slugs ou "apenas trunk"}`

## Alvos desta onda (v1.133.0+)

O **segundo denominador** do gate. O `total_axes` fecha contra o catalogo de eixos do Portal; esta secao fecha contra o **briefing**, via `modeling/wave-{N}/_distillation/_inventory.md`.

```yaml
wave_targets:
  distillation_present: true | false      # false = Rota B (legado); os campos abaixo ficam null
  inventory_ref: "modeling/wave-{N}/_distillation/_inventory.md" | null
  universe_size: {N} | null               # alvos com state != extinct
  targets_delivered: {N} | null
  targets_waived: {N} | null
  verdict: aprovado | refazer | null      # de _distillation/_verdict.md
```

- **`distillation_present: false` e legitimo e precisa ser DECLARADO.** Projeto anterior a v1.133.0, ou onda que o operador escolheu nao destilar, opera como sempre operou — o gate avisa e segue. *O que nao pode e a ausencia se parecer com a presenca.*
- **`verdict: refazer` NAO bloqueia o gate.** Ele e reportado ao operador, que decide (Principio Inviolavel 1). O que nao pode e o veredito **nao existir** quando a destilacao existe.

## Lentes desta onda

Cada lente abaixo lista seus eixos com a decisao tomada. Este artefato e o **input estruturado** das lentes desta onda.

---

### Lente {N} — {Nome}

#### Eixo: {Nome do eixo}

```yaml
# BLOCO AUTORITATIVO do eixo (v1.78.0+). A prosa abaixo e ESPELHO para leitura
# humana; em divergencia, este bloco prevalece.
#
# Por que existe: ate a v1.77.0 o eixo era APENAS prosa (`#### Eixo:` +
# `**Decisao do usuario.**`), enquanto `schemas/gates/decision-axes-gate-schema.md`
# declarava YAML. Todo consumidor — as lentes da onda, o `wave-reviewer` §5.4 —
# tinha de RE-DERIVAR o formato por conta propria, e a forma errada perdia eixos
# em silencio. E, sem identificador, o eixo so podia ser referenciado pelo NOME.
axis_id: "lens-{NN}.{axis-slug}"   # chave canonica. Slug ASCII, kebab-case.
                                   # Prefixado pela lente porque prefixos curtos
                                   # (A1, B3, D1) COLIDEM entre lentes da mesma
                                   # onda: uma extracao indexada por id guardaria
                                   # so o ultimo e perderia o resto em silencio.
axis_name: "{Nome do eixo}"        # rotulo verbatim do catalogo (nunca parafrasear)
axis_description: "{parafrase do eixo}"
options:
  - label: "{Opcao A}"
    description: "{descricao}"
  - label: "{Opcao B}"
    description: "{descricao}"
recommendation:
  option_label: "{Opcao recomendada}"
  rationale: "{racional ancorado no briefing/ondas anteriores}"
  risk_level: low | medium | high
  trade_offs: ["{...}"]
  attention_points: ["{...}"]
chosen:
  option_label: "{Opcao escolhida}"      # VERBATIM de options[].label
  rationale_user: "{breve}"
  deviation_from_recommendation: true | false
  confirmed_at: "{ISO-8601}"
choice_authority: dag | architecture_gate | stack_gate | lens_proposal_pending_ratification
  # QUEM decidiu. `dag` = decidido aqui, neste gate. `architecture_gate`/`stack_gate`
  # = pre-decidido por ADR de gate e apenas HERDADO aqui (o DAG nao reabre o que o
  # gate congelou). `lens_proposal_pending_ratification` = a lente propos e o
  # operador ainda nao ratificou — NAO e decisao, e proposta.
decided_by: "{quem}"                     # operador | gate | heranca de {ADR}
pre_decided_from: "{ancora}" | null      # o ADR/metadata de onde a decisao veio
```

**Espelho legivel** (a fonte e o bloco acima):

**Descricao.** {parafrase do eixo}

**Opcoes:**
- {Opcao A}: {descricao}
- {Opcao B}: {descricao}

**Recomendacao do gate.** {Opcao escolhida com racional ancorado no briefing/ondas anteriores}.
- **Risco:** {low | medium | high}.
- **Trade-offs:** {lista}.
- **Pontos de atencao:** {lista}.

**Decisao do usuario.** {Opcao escolhida}.
- **Racional do usuario:** {breve}.
- **Desvio da recomendacao:** {sim/nao}.
- **Confirmado em:** {ISO-8601}.

**Relacao com o trunk (obrigatorio quando `active_track.type=branch`).**

```yaml
canonical_relation:
  type: inherited | reopened | independent
  # inherited: branch herda a escolha do trunk sem reabrir o eixo. Sem human-gate adicional.
  # reopened: branch INVALIDA a escolha do trunk para este eixo. Exige human-gate em 2 etapas
  #           e registro em branch-manifest.md#canonical_divergences.dag_axis_reopened[]
  #           com severidade `critical`. Reabertura silenciosa = drift critico
  #           detectado pelo wave-reviewer (categoria `dag_drift_from_canonical`).
  # independent: eixo so existe nesta branch (nao havia precedente no trunk).
  canonical_choice: "{opcao escolhida no trunk}"        # obrigatorio quando type=inherited|reopened
  canonical_dag_path: "modeling/wave-{N}/_dag.md#{axis_id}" # obrigatorio quando type=inherited|reopened
  #   v1.78.0+: ancora pelo `axis_id`, nao pelo NOME do eixo. Ancorar pelo nome
  #   torna a referencia refem da redacao — renomear o eixo quebrava o ponteiro.
  rationale_for_relation: "{por que herdou, reabriu ou e independente}"
```

> Em `active_track.type=trunk`, o bloco `canonical_relation` nao se aplica e pode ser omitido. Em branch, ele e **obrigatorio para cada eixo**.

**Cross-links:**
- Lente {M}: {depends_on | feeds | constrains} — {nota}.
  - `relationship_kind: data_dependency | sequence_convention` (v1.78.0+).
    **So a primeira e violavel.** `data_dependency` = a lente M precisa do
    OUTPUT desta para modelar; inverter a ordem produz decisao sobre dado que
    nao existe. `sequence_convention` = as duas leem a mesma fonte read-only e
    a ordem e habito, nao contrato. Tratar convencao como dependencia produz
    bloqueio ficticio; tratar dependencia como convencao produz drift real.

---

(repetir bloco "Eixo" para cada eixo da lente)

(repetir bloco "Lente N" para cada lente da onda)

---

## Sumario

- **Total de eixos:** {N}.
- **Eixos decididos:** {N}.
- **Eixos com default assumido:** {N}. ({lista — usuario nao aprofundou, gate assumiu recomendacao})
- **Desvios da recomendacao:** {N}.
- **Bloqueadores:** {lista — eixos com decisao pendente bloqueante; vazio se gate completo}.
- **Notas:** {livre — observacoes do gate sobre o estado das ondas anteriores ou ausencia de inputs}.

**Cross-check aritmetico (v1.78.0+ — NAO remover).**

```
total_axes ({N}) == blocos `axis_id:` neste arquivo ({N})
total_axes ({N}) == axes_decided ({N}) + axes_default_assumed ({N}) + len(blockers) ({N})

# v1.133.0+ — o segundo denominador (so quando distillation_present: true)
universe_size ({N}) == targets_delivered ({N}) + targets_waived ({N})
#   `extinct` NAO entra em nenhum dos lados: a pergunta deixou de existir,
#   e somar uma pergunta extinta aos entregues inflaria a cobertura.
```

> Um agregado escrito UMA vez e nunca re-verificado envelhece a cada mudanca de
> parte, enquanto o especifico e tocado sempre — e a autoridade percebida
> **inverte** a confiabilidade. O cross-check e o que torna o agregado
> falseavel. **Removê-lo ao herdar este artefato transforma o numero num numero
> solto**, e a regra 16 do schema o exige de volta.

## Proximos passos

- Iniciar modelagem das lentes desta onda usando este DAG como input.
- Apos a onda completa, rodar `/wave-review {wave}` para revisao semantica.

---

## Append-log de mudancas

> Mudancas de decisao em eixos ja gravados sao registradas aqui em ordem cronologica. A entrada mais recente prevalece.

- {ISO-8601} — Lente {N}, eixo "{nome}": de "{opcao anterior}" para "{nova opcao}". Racional: {texto}.
