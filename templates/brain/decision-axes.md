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

## Lentes desta onda

Cada lente abaixo lista seus eixos com a decisao tomada. Este artefato e o **input estruturado** das lentes desta onda.

---

### Lente {N} — {Nome}

#### Eixo: {Nome do eixo}

**Descricao.** {parafrase do eixo}

**Opcoes:**
- {Opcao A}: {descricao}
- {Opcao B}: {descricao}
- {Opcao C}: {descricao}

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
  canonical_dag_path: "modeling/wave-{N}/_dag.md#{eixo}" # obrigatorio quando type=inherited|reopened
  rationale_for_relation: "{por que herdou, reabriu ou e independente}"
```

> Em `active_track.type=trunk`, o bloco `canonical_relation` nao se aplica e pode ser omitido. Em branch, ele e **obrigatorio para cada eixo**.

**Cross-links:**
- Lente {M}: {depends_on | feeds | constrains} — {nota}.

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

## Proximos passos

- Iniciar modelagem das lentes desta onda usando este DAG como input.
- Apos a onda completa, rodar `/wave-review {wave}` para revisao semantica.

---

## Append-log de mudancas

> Mudancas de decisao em eixos ja gravados sao registradas aqui em ordem cronologica. A entrada mais recente prevalece.

- {ISO-8601} — Lente {N}, eixo "{nome}": de "{opcao anterior}" para "{nova opcao}". Racional: {texto}.
