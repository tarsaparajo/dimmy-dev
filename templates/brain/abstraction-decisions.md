---
id: "abstraction-decisions-wave-{wave-number}"
type: abstraction-decisions
wave: {wave-number}
status: in_progress
created_at: "{ISO-8601}"
completed_at: null
project_slug: "{project-slug}"
active_track:
  type: {trunk | branch}
  branch_slug: {null | <slug>}

plugin_version_at_gate: "{plugin-version}"

# Fontes (briefing + ondas anteriores + gates fechados + decisoes de ondas anteriores)
sources:
  - path: "briefing/briefing.md"
    type: briefing
    description: "Briefing consultado pelo gate"
  # adicione ondas anteriores, gates fechados, e abstraction-decisions de ondas anteriores

# Consumidores (populados pelo brain-map quando DAG e lentes ancorarem)
consumers: []

# Re-execucoes (append-only)
decision_history: []

manual_edges: []
---

# Abstraction Foresight Gate — Onda {wave-number}

## Contexto consumido

- **Briefing:** `{path-briefing-track-ativa}`
- **Ondas anteriores na track ativa:**
  - Onda {N}: resumo de decisoes de modelagem relevantes.
- **Gates fechados:**
  - Architecture Gate: ADRs `{lista}` (se aplicavel).
  - Stack Gate: ADRs `{lista}` (se aplicavel).
- **Decisoes de abstracao de ondas anteriores (read-only):**
  - Onda {M}: lista de abstracoes modeled previamente.

## Resumo executivo

Total de candidatos considerados: {N}
- **Modeled:** {X}
- **Deferred:** {Y}
- **Discarded:** {Z}

Lentes da Onda {wave-number} tocadas por abstracoes: `[lens-NN, lens-MM, ...]`
Eixos novos sugeridos para o DAG: `{count}` (ver decisoes abaixo).

Decisoes que dependem de gate futuro:
- Lista de decisoes que precisam re-avaliacao no Stack Gate ou em onda posterior.

---

## Decisoes

### Decisao ad-{wave-number}-001 — {Abstraction Name}

- **Kind:** {provider | environment | tenant | feature | workflow | policy | role_permission | content | template | resource | pricing | identity | schema_data | execution | experience | localization | event | state | custom}
- **Nivel de deteccao:** {explicit | quasi_explicit | implicit | strategic_recommended}
- **Outcome:** {modeled | deferred | discarded}
- **Decidido em:** {ISO-8601}

**Lentes tocadas:** `[lens-NN, lens-MM]`
**Ondas em que se materializa:** `[N]`

**Racional:**
{texto narrativo descrevendo por que esta abstracao faz sentido no contexto do briefing}

**Trade-offs:**
- Trade-off 1
- Trade-off 2

**Heuristicas aplicadas:**
- `ABSTRACTION/core/TAXONOMY.md` heuristica X: descricao
- Override de heuristica Y: `{racional do operador}` (quando aplicavel)

**Risks se adiado/descartado:** (apenas se outcome=deferred|discarded)
- Risco 1
- Risco 2

**Evidencia no briefing:**
- Secao: `briefing/parts/0X-{nome}.md` heading "{...}"
- Citacao literal: "..."

**Eixos sugeridos para o DAG da Onda {wave-number}:**

```yaml
dag_axes_suggested:
  - axis_name: "{nome do eixo derivado}"
    target_lens: lens-NN
    options:
      - "{opcao A}"
      - "{opcao B}"
    rationale: "{por que este eixo emerge desta decisao}"
```

---

### Decisao ad-{wave-number}-002 — {Abstraction Name}

(mesmo template — repetir para cada decisao)

---

## Notas finais

- **Cumulatividade:** decisoes desta onda complementam (nao substituem) decisoes de ondas anteriores.
- **Re-execucao:** rodar `/abstraction-foresight {wave-number}` novamente substitui este artefato. Historico preservado em `decision_history[]` do frontmatter.
- **Proximo passo:** rodar `/dag {wave-number}` — DAG le este artefato como input e apresenta eixos canonicos + derivados para confirmacao.
