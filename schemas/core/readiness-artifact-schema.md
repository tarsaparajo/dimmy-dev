# Schema: core/readiness/ — Readiness Distillation

**Tipo:** Schema canonico para artefatos materializados pelo agente `readiness-distiller` em `core/readiness/`.
**Introduzido em:** v1.134.0
**Consumidor primario:** `readiness-distiller`; `/readiness` (todos os modos); `/status` (a linha de prontidao).
**Skill:** `skills/readiness/SKILL.md` — **onde vive o registro de dimensoes**, que e a fonte da verdade do universo.

---

## Natureza

E o **plano de ataque** da avaliacao de prontidao, e a evidencia que ele produz. Nao e o relatorio.

> **O relatorio do `/readiness` continua `read-only` e continua sem ser materializado** — ele e uma **medicao datada**, e medicao se refaz. O que passa a viver em disco e o **inventario** de dimensoes e a **evidencia** por dimensao, porque inventario que nao persiste obriga a proxima execucao a reconstrui-lo. Era assim que o `/readiness` operava, e e a razao de nenhuma execucao saber o que a anterior cobriu.

- **vs os outros `core/`:** aqueles carregam verdade **do produto**; este carrega verdade **sobre o estado do processo**. Por isso ele **nao e canonizado no briefing** por padrao — `pointed_from_briefing: false` permanente, como o `core/design-system/`.
- **vs `briefing-radar`:** aquele avalia **9 dimensoes semanticas do briefing** e alimenta o escopo `briefing`; este enumera **as dimensoes de prontidao de qualquer escopo**.

---

## Anatomia

```
core/readiness/
├── README.md                                # readiness_readme
├── _recon.md                                # readiness_recon (estavel — o registro instanciado)
└── readiness-{run-id}/
    ├── {dimension-id}.md                    # readiness_dimension (imutavel)
    └── _verdict.md                          # readiness_verdict (imutavel)
```

---

## Header canonico

```yaml
---
core_artifact_id: "readiness-{escopo}-{run-id}-{file_kind}-{nanoid-curto}"
canonical_topic: "readiness"                       # sem remap
file_kind: "readiness_readme | readiness_recon | readiness_dimension | readiness_verdict"
readiness_scope: "briefing | wave-N | gate-arch | gate-stack | phase2 | sdd | launch"
readiness_run_id: "2026-08-19T14-32-09Z"
non_binding_upstream: true
pointed_from_briefing: false                       # PERMANENTE — este substrato nao e canonizado
immutable_run: true                                # rodadas; o _recon.md e o README sao estaveis
graph_snapshot_run_id: string | null               # P16 — a leitura declara o snapshot
graph_snapshot_stale: boolean                      # snapshot defasado NAO silencia: declara
---
```

---

## `_recon.md` — o registro instanciado

```yaml
recon:
  enumeration_method: deterministic                # o universo vem de um CATALOGO FECHADO
  enumeration_command: "skills/readiness/SKILL.md#o-registro-de-dimensoes — escopo {escopo}"
  universe_source: "skills/readiness/SKILL.md"
  universe_size: 0                                 # derived — dimensoes ELEGIVEIS
  registry_size: 0                                 # derived — dimensoes no registro do escopo
  dimensions:
    - dimension_id: string                         # do registro do SKILL.md — NUNCA inventado
      weight: integer
      source: string
      applicability: eligible | not_applicable
      reason: string | null                        # OBRIGATORIO quando `not_applicable`
      revisit_when: string | null                  # OBRIGATORIO quando `not_applicable`
      depends_on: [string]
      precedence_rule: string | null
      state: pending | assessed | waived
      assessed_by: string | null
      evidence_anchor: string | null
```

**As tres contagens, nunca uma:** *"N dimensoes no registro, M elegiveis, K nao-aplicaveis com razao."*

`registry_size` e `universe_size` sao **numeros diferentes e ambos importam**: o primeiro diz o que o plugin conhece, o segundo o que este projeto precisa. Um projeto com `universe_size` muito menor que `registry_size` **e informacao** — ou o projeto e simples, ou alguem excluiu demais, e a razao escrita em cada exclusao e o que distingue os dois casos.

---

## `{dimension-id}.md` — a evidencia

```yaml
---
dimension_id: string
status: satisfied | partial | unsatisfied | not_runnable
evidence:
  - claim: string
    command: string | null                         # o comando que produziu a afirmacao
    measured_at: string
    anchor: string | null
absence_claims:                                    # ABSENCE_CLAIM_PROTOCOL
  - claim: string
    absence_command: string
    absence_measured_at: string
    absence_universe_size: integer
    counter_test: string                           # INSTRUMENT_CONTRACT §5
not_runnable_reason: string | null
---
```

---

## `_verdict.md` — o veredito

```yaml
---
reviewer_context: fresh                            # D6
formula: "score = soma(peso x status) / soma(peso das ELEGIVEIS)"
divisor: integer                                   # visivel, sempre
score: number
registry_size: 0                                   # derived
eligible_count: 0                                  # derived
assessed_count: 0                                  # derived
not_applicable_count: 0                            # derived
blocking: false                                    # o /readiness e consultivo por natureza
---
```

**A regra do divisor, que e onde o numero se corrompe:**

- `not_applicable` **sai do divisor** — a dimensao nao se aplica a este projeto.
- Dimensao **elegivel e nao avaliada FICA no divisor** e conta como zero.

> *Tirar do divisor o que nao foi avaliado e a forma mais silenciosa de inflar um score* — e e exatamente o que acontece quando o divisor e o conjunto do que se olhou.

---

## Regras de validacao

1. **Todo `dimension_id` pertence ao registro do escopo** em `skills/readiness/SKILL.md`. Fora -> `readiness_dimension_unlisted` (`high`).
2. **`not_applicable` exige `reason` E `revisit_when`.** Sem -> `readiness_exclusion_unjustified` (`high`).
3. **O divisor e `soma(peso das elegiveis)`**, e dimensao elegivel nao avaliada permanece nele. Violacao -> `readiness_divisor_inflated` (`high`).
4. **Toda afirmacao de ausencia tem `absence_command` + `absence_universe_size` + `counter_test`.** Sem -> `readiness_absence_undenominated` (`high`).
5. **`graph_snapshot_stale: true` e declarado no relatorio**, nunca silenciado -> `readiness_stale_snapshot_silent` (`medium`).
6. **O veredito tem `reviewer_context: fresh`.** Sem -> `verdict_self_reviewed` (`high`).
7. **`registry_size` e `universe_size` derivados** com `derived:from=`.
8. **`pointed_from_briefing` permanece `false`.** Canonizacao -> `unauthorized_canonization` (`critical`).
9. **P15 / P17 / P19.**

---

## Findings emitidos

| Finding | Severidade | Quando |
|---|---|---|
| `readiness_dimension_unlisted` | `high` | dimensao inventada em runtime, fora do registro do plugin |
| `readiness_exclusion_unjustified` | `high` | `not_applicable` sem razão ou sem `revisit_when` |
| `readiness_divisor_inflated` | `high` | dimensão não avaliada retirada do divisor |
| `readiness_absence_undenominated` | `high` | afirmação de ausência sem comando, denominador ou contra-teste |
| `verdict_self_reviewed` | `high` | veredito sem contexto fresco |
| `readiness_stale_snapshot_silent` | `medium` | snapshot defasado não declarado |
| `readiness_distillation_absent` | `low` | escopo avaliado sem registro instanciado (o comportamento anterior, agora nomeado) |

---

## Contraprova obrigatoria

O estado correto sai **calado**. Registro instanciado com razão em cada exclusão, divisor visível, ausências com comando e contra-teste, e veredito de contexto fresco **não emitem nada**. Projeto pequeno cujo `universe_size` é legitimamente muito menor que `registry_size` **não emite** `readiness_exclusion_unjustified` desde que cada exclusão tenha razão — *o finding cobra a razão, nunca a quantidade de exclusões*.

## Referencias

- `skills/readiness/SKILL.md` — o registro de dimensões (a fonte do universo).
- `_core/DISTILLATION_PROTOCOL.md` — D1-D6, o divisor, os critérios de aceite.
- `_core/APPLICABILITY_VOCABULARY.md` — os três estados e a razão obrigatória.
- `_core/ABSENCE_CLAIM_PROTOCOL.md` + `_core/INSTRUMENT_CONTRACT.md` §5 — a evidência e o contra-teste.
- `_core/CORE_FOLDER_PROTOCOL.md` — pasta canônica de nome fixo.
