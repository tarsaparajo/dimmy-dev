# Schema: Abstraction Decisions (Output Canonico do Abstraction Foresight Gate)

**Tipo:** Schema de saida estruturada (v1.11.0+).
**Consumidor primario:** `abstraction-foresight` (agente que grava).
**Consumidores secundarios:** `decision-axes-gate` (le como input), lentes de modelagem com decisao de abstracao tocando seu escopo, wave-reviewer, spec-reviewer.
**Fase:** Modeling (gate ondular antes do DAG).
**Versao do schema:** 1.0 (introduzido em v1.11.0).

---

## Proposito

Quando o operador roda `/abstraction-foresight {N}`, o agente conduz human-gate de decisoes de abstracao e grava o resultado em `abstraction-decisions.md` da onda N. Este schema declara estrutura canonica.

Diferenca de `_dag.md` (do DAG): `_dag.md` trava **escolhas dos eixos** das lentes; `abstraction-decisions.md` trava **decisoes estrategicas de abstracao** que **influenciam quais eixos viram o DAG**. Abstraction Decisions precede DAG.

---

## Frontmatter

```yaml
---
id: "abstraction-decisions-wave-{N}"   # N = numero da onda
type: abstraction-decisions
wave: {N}                              # 0..8
status: in_progress | completed
created_at: "{ISO-8601}"
completed_at: "{ISO-8601} | null"
project_slug: "{slug}"
active_track:
  type: trunk | branch
  branch_slug: null | "{slug}"

# Versao do plugin no momento do gate (auditoria)
plugin_version_at_gate: "{semver}"

# Sources consumidos
sources:
  - path: "briefing/briefing.md"
    type: briefing
    description: "Briefing consultado pelo gate"
  # ondas anteriores e gates fechados consumidos:
  - path: "modeling/wave-{M}/lens-NN-{nome}.md"
    type: modeling
    description: "Lente da onda anterior que orientou a decisao"

# Consumidores (populados pelo brain-map quando DAG e lentes ancorarem)
consumers: []

manual_edges: []
---
```

---

## Estrutura do corpo

### Secao 1 — Contexto consumido (texto narrativo)

```markdown
## Contexto consumido

- **Briefing:** caminho + resumo do que foi considerado.
- **Ondas anteriores:** resumo de decisoes de modelagem ja travadas.
- **Gates fechados:** ADRs do Architecture Gate / Stack Gate (quando aplicavel).
- **Decisoes de abstracao ja tomadas em ondas anteriores:** lista (read-only).
```

### Secao 2 — Decisoes (lista estruturada)

Cada decisao e bloco autossuficiente:

```yaml
decisions:
  - decision_id: "ad-{wave-N}-{seq}"           # ex.: ad-2-001
    abstraction_name: string                    # nome canonico, ex.: "Provider Abstraction em Pagamento"
    abstraction_kind: enum                      # ver lista abaixo
    detection_level: explicit | quasi_explicit | implicit | strategic_recommended
    outcome: modeled | deferred | discarded
    decided_at: "{ISO-8601}"

    # Onde a abstracao se materializa
    lenses_touched:                             # lentes que vao receber esta abstracao
      - lens-NN
    waves_touched:                              # ondas em que a abstracao se materializa
      - {N}

    # Eixos novos sugeridos para o DAG da onda
    dag_axes_suggested:
      - axis_name: string                       # nome do eixo sugerido
        target_lens: lens-NN                    # lente que recebe o eixo
        options: [string, ...]                  # opcoes propostas para o eixo
        rationale: string                       # por que este eixo emerge desta decisao
    # Nota: eixos sugeridos aqui sao consumidos pelo decision-axes-gate como input;
    # gate apresenta para confirmacao humana antes de virarem eixos efetivos.

    # Racional, trade-offs, heuristicas
    rationale: string                           # por que esta decisao faz sentido neste briefing
    trade_offs: [string, ...]                   # custos / riscos / dependencias
    heuristics_applied: [string, ...]           # ex.: "ABSTRACTION/core/TAXONOMY.md heuristica 1 (nao abstraia antes do 2o provider)"
    risks_if_skipped: [string, ...]             # opcional — quando outcome=deferred|discarded

    # Evidencia no briefing
    evidence:
      briefing_sections: [string, ...]           # caminhos / headings que motivaram a decisao
      raw_snippets: [string, ...]                # citacoes literais opcionais
```

### Lista canonica de `abstraction_kind`

Derivada de `_core/ABSTRACTION/core/AXES_CATALOG.md` (18 eixos canonicos):

```
provider | environment | tenant | feature | workflow | policy |
role_permission | content | template | resource | pricing |
identity | schema_data | execution | experience | localization |
event | state | custom
```

`custom` permite abstracoes especificas do projeto que nao se encaixam nos 18 — declarar `abstraction_name` explicativo.

### Secao 3 — Resumo executivo (texto narrativo)

```markdown
## Resumo executivo

Total de decisoes consideradas: N
- Modeled: X
- Deferred: Y
- Discarded: Z

Lentes da Onda {N} que serao tocadas: [lens-NN, lens-MM, ...]
Eixos novos sugeridos para o DAG: [lista resumida]

Decisoes que dependem de gate futuro:
- Lista de decisoes que precisam re-avaliacao no Stack Gate ou em onda posterior.
```

---

## Regras de validacao

1. **Path canonico.** Trunk: `{slug}-brain/modeling/wave-{N}/abstraction-decisions.md`. Branch: `{slug}-brain/modeling/branches/{NNN}-{slug}/wave-{N}/abstraction-decisions.md`.
2. **Decision_id unico** dentro da onda. Formato `ad-{wave-N}-{seq}` zero-padded.
3. **`outcome` obrigatorio.** Nao permitir `null` em `completed` status.
4. **Quando `outcome: modeled`, `lenses_touched` nao-vazio.** Decisao modelada precisa apontar onde se materializa.
5. **Quando `outcome: deferred`, `risks_if_skipped` recomendado.** Documenta o que se perde adiando.
6. **Eixos sugeridos respeitam catalogo do DAG.** Eixos sugeridos devem se encaixar na taxonomia de lentes. Eixos novos passam pelo `decision-axes-gate` para confirmacao.
7. **Edges automaticos pelo brain-map:**
   - Forward: `consults_canonical` apontando para `_core/ABSTRACTION/core/TAXONOMY.md` + `_core/ABSTRACTION/core/AXES_CATALOG.md`.
   - Sources: declarados em `sources[]` viram edges `source`.
   - Consumers: populados quando DAG e lentes ancorarem (`reverse_index`).

---

## Integracao com `_dag.md`

O `decision-axes-gate` da onda N, no passo 4 (Carregar contexto), agora:

```
4.4. Le abstraction-decisions-wave-N.md (se existir).
4.5. Para cada decisao com outcome=modeled, importa dag_axes_suggested[] como eixos candidatos.
4.6. Apresenta eixos candidatos ao operador junto com eixos canonicos do DECISION_AXES_BY_LENS.md.
4.7. Operador confirma cada eixo (canonico ou derivado).
4.8. _dag.md grava cada eixo com `axis_source: canonical | abstraction-decisions-wave-N`.
```

Sem `abstraction-decisions.md`, DAG opera como antes (apenas eixos canonicos).

---

## Integracao com lentes (passo 4.5 preservado de v1.10.0)

Lentes que tem passo 4.5 (lens-01, lens-12, lens-14, lens-15) e qualquer outra lente que receber decisao de abstracao tocando seu escopo:

```
4.5. Detectar abstracao tocando esta lente:
     a) Le abstraction-decisions-wave-{N atual ou anterior}.md.
     b) Filtra decisions[] onde lenses_touched contem esta lente.
     c) Para cada decisao com outcome=modeled, consulta:
        - ABSTRACTION/core/TAXONOMY.md (camadas, padroes, heuristicas)
        - ABSTRACTION_AXES_CATALOG.md (eixos transversais)
     d) Modela respeitando heuristicas.
     e) Declara edges:
        - consults_canonical -> ABSTRACTION/core/TAXONOMY.md (consultation_kind: abstraction_modeling)
        - consults_canonical -> ABSTRACTION_AXES_CATALOG.md (consultation_kind: abstraction_modeling)
        - derived_from -> abstraction-decisions-wave-N.md
```

---

## Re-execucao do gate

Operador pode re-rodar `/abstraction-foresight {N}` em qualquer momento (antes do DAG ou apos modelagem). Re-execucao **substitui** o `abstraction-decisions.md` da onda — historico de decisoes anteriores preservado em `decision_history[]` (append-only):

```yaml
# Em frontmatter:
decision_history:
  - run_id: "{ISO-8601}"
    plugin_version: "{semver}"
    outcomes_summary: "{N modeled, X deferred, Y discarded}"
```

Brain-map detecta re-execucao e propaga `stale` para edges downstream (DAG e lentes derivadas). Reviewers reportam drift.

---

## Cuidados

- Operador nunca e obrigado a rodar este gate. Onda pode prosseguir sem `abstraction-decisions.md` — neste caso o DAG opera apenas com eixos canonicos.
- Decisoes de abstracao **acumulam ao longo das ondas** — gate da Onda N ve decisoes de Ondas 0..N-1 como read-only (nao re-abre).
- **Override de heuristica** registrado em `heuristics_applied` com flag `overridden_by_operator: true` + racional.
