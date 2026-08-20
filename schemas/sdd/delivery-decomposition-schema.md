# Schema: sdd/_decomposition/ — Delivery Decomposition

**Tipo:** Schema canonico para os artefatos materializados pelo agente `delivery-distiller`.
**Introduzido em:** v1.138.0
**Localizacao (trunk):** `{slug}-brain/sdd/_decomposition/`
**Localizacao (branch):** `{slug}-brain/sdd/branches/{NNN}-{slug}/_decomposition/`
**Consumidores:** `skills/spec/SKILL.md` (bloqueia fatia fora do mapa), `agents/sdd/sdd-slice.md` §1, `agents/quality/spec-reviewer.md` §5.1 (`universe_source` do `coverage_gaps`), `hooks/brain_rebuild.py` (`sdd_progress.deliveries_expected`), `/status`.
**Metodo:** `skills/delivery-decompose-method/SKILL.md`. **Doutrina:** `_core/DISTILLATION_PROTOCOL.md`. **O gate que ele executa:** `schemas/sdd/delivery-cut-schema.md#delivery-decomposition-gate`.

---

## Natureza

E o **momento que decide a FORMA da fase SDD** — o que o DAG e para a modelagem e os gates sao para arquitetura e stack.

> `schemas/sdd/delivery-cut-schema.md`: *"A entrada no SDD e **a unica transicao do pipeline sem um passo que decide a FORMA da fase seguinte**."* A v1.119.0 nomeou o gate, declarou `delivery_map[]`, `task_flag_matrix[]` e `slice_id_convention` — e **nao criou produtor**. Este schema descreve os artefatos do produtor.

- **vs `sdd/substrate.md`:** aquele consolida **topologia** (subsistemas, contratos, ownership) e e **insumo** deste; este enumera **entregaveis**. O substrato responde *"onde a fatia pode viver"*; a decomposicao responde *"quais fatias existem"*.
- **vs `delivery-cut`:** este produz **o mapa** de `F1..Fn`; aquele e o recorte **de uma fatia**, escrito depois, pelo `sdd-slice`.
- **vs `/wave-distill`:** mesmo molde, um andar abaixo. La o universo e o **briefing** (prosa, `model_proposed`); aqui e **a modelagem** (ids fechados, `deterministic`).

---

## Anatomia

```
sdd/_decomposition/
├── _inventory.md          # delivery_inventory  — as unidades entregaveis (estavel)
├── _map.md                # delivery_map        — F1..Fn (ESTAVEL + versionado)
├── {slice-id}.md          # delivery_substrate  — um por fatia, nao-decisorio (imutavel)
└── _verdict.md            # delivery_verdict    — o veredito adversarial (imutavel)
```

**`_map.md` e estavel e versionado, nao rodada datada** — o downstream o cita continuamente (`/spec`, `sdd-slice`, `spec-reviewer`, `/status`), e *uma ancora que muda de endereco a cada revisao quebra todo mundo que a cita*.

---

## `_inventory.md`

```yaml
---
id: "delivery-decomposition-inventory"
type: delivery_inventory
active_track: { type: "trunk | branch", branch_slug: "... | null" }
distill_run_id: string

enumeration_method: deterministic | model_proposed
enumeration_command: string | null     # OBRIGATORIO quando `deterministic` — re-executavel
enumeration_crosscheck: string | null  # OBRIGATORIO quando `model_proposed`
universe_source: []                    # os substratos lidos — os que EXISTEM e os que NAO
universe_size: 0                       # derived — unidades com state != extinct

units:
  - unit_id: string
    title: string
    source_anchor: string              # modeling/wave-N/lens-NN-*.md#id
    source_lens: string                # lens-NN
    read_in_full: boolean
    crosscheck: both | pass1_only | pass2_only | n_a   # n_a quando `deterministic`
    classification:
      nature: bdd_scenario | invariant | state_transition | surface | contract | nfr_slo | integration | agentic_capability
      coupling: none | low | medium | high | total
      disposition: core | translate | concept | discard | already_covered
    already_covered_by: string | null  # a fatia anterior que a entregou
    depends_on: [string]
    precedence_rule: string | null
    assigned_slice: string | null      # F{n} — preenchido no gate
    state: pending | assigned | waived | extinct
    waive_reason: string | null
---
```

**`nature` e enum FECHADO.** Unidade que nao cabe em nenhum valor e sinal de que **ela nao e entregavel** — provavelmente e contexto (um bounded context, um principio) — ou de que o enum precisa crescer. As duas hipoteses vao ao relatorio; **nenhuma se resolve com um valor generico**.

**`already_covered` cobre o caso do projeto que ja rodou SDD.** Sem ela, *"esta decomposicao nao cobriu"* e *"ja foi entregue"* saem iguais — e o primeiro e lacuna, o segundo e saude.

---

## `_map.md` — o produtor que faltava

```yaml
---
id: "delivery-decomposition-map"
type: delivery_map
map_revision: 1                        # ESTAVEL e versionado, nao datado
supersedes: string | null
slice_id_convention: "F{n}"            # conferido contra a tabela de prefixos ocupados

delivery_map:
  - slice_id: "F1"
    boundary: string                   # o que esta dentro e o que fica de fora
    boundary_criterion: contract_boundary | subsystem_boundary | journey_completeness | dependency_cut | risk_isolation
    order: integer                     # DEPENDENCIA, nunca cronograma
    rationale: string                  # "por que ESTA fronteira e nao a vizinha"
    units: [string]                    # unit_id do inventario
    subsystems: [string]               # conferidos contra substrate.subsystem_map

task_flag_matrix:                      # POR UNIDADE, nunca escalar global
  - unit: string
    tests_required: boolean
    evaluation_required: boolean
    devops_required: boolean

units_total: 0                         # derived:from=_inventory.md#units
units_assigned: 0                      # derived — as DUAS contagens
slices_total: 0                        # derived
---
```

**`rationale` responde a pergunta que a v1.119.0 fez e nao tinha quem respondesse.** *Um recorte sem racional e indefensavel, e e o primeiro que a execucao vai querer violar quando o prazo apertar.*

**`task_flag_matrix` por unidade.** *Medido na v1.119.0: `evaluation_required` era verdadeiro para **1 de 13** unidades sob um escalar global — um flag global que vale para 1/13 nao e um default: e uma afirmacao errada sobre 12 unidades.*

---

## `{slice-id}.md` e `_verdict.md`

```yaml
# delivery_substrate — nao-decisorio
non_decisory: true
consolidated_from: []                  # [{anchor, claim}] — toda afirmacao ancorada
assumes_from_previous_slices: []       # [{slice_id, anchor, assumption}]
subsystems_touched: []
open_questions: []                     # lacuna NAO preenchida
returned_to_wave: []                   # [{unit_id, wave, reopening_reason}]

# delivery_verdict
reviewer_context: fresh                # D6
set_verdict: aprovado | refazer        # reprovacao devolve o MAPA INTEIRO
acceptance:
  every_core_unit_assigned: boolean
  no_unit_in_two_slices: boolean
  every_slice_has_rationale: boolean
  order_acyclic: boolean
  prefix_uncollided: boolean
```

---

## Regras de validacao

1. **`enumeration_method` declarado**, com `enumeration_command` **re-executavel** quando `deterministic`. Sem -> `enumeration_method_undeclared` (`high`).
2. **Toda unidade `disposition: core` tem `assigned_slice`.** Sem -> `unit_unassigned` (`high`).
3. **Nenhuma unidade em duas fatias.** Violacao -> `unit_in_multiple_slices` (`high`).
4. **Toda fatia tem `boundary_criterion` E `rationale`.** Sem -> `slice_boundary_unrationalized` (`high`).
5. **`order` aciclico e sem referencia orfa.** -> `slice_order_broken` (`high`).
6. **`slice_id_convention` nao colide** com `S`/`D`/`V`/`C`. -> `slice_id_prefix_collision` (`high`).
7. **`task_flag_matrix` e por unidade**, nunca escalar. -> `task_flag_global_scalar` (`medium`).
8. **`nature` pertence ao enum.** Fora -> `unit_nature_unlisted` (`medium`).
9. **Substrato nao decide:** afirmacao sem ancora -> `assumption_unanchored` (`high`).
10. **`waived` exige `waive_reason`; `already_covered` exige `already_covered_by`.**
11. **Veredito com `reviewer_context: fresh`.** Sem -> `verdict_self_reviewed` (`high`).
12. **As contagens derivadas** com `derived:from=`.
13. **`_map.md` versionado**, nunca rodada datada; revisao com `supersedes` + human-gate.
14. **P15 / P17 / P19.**

---

## Findings emitidos

| Finding | Severidade | Quando |
|---|---|---|
| `unit_unassigned` | `high` | unidade `core` fora de toda fatia |
| `unit_in_multiple_slices` | `high` | unidade reivindicada por duas fatias |
| `slice_boundary_unrationalized` | `high` | fatia sem critério ou sem racional |
| `slice_order_broken` | `high` | `order` com ciclo ou órfão |
| `slice_id_prefix_collision` | `high` | prefixo sob outro dono (herdado da v1.119.0) |
| `enumeration_method_undeclared` | `high` | inventário sem método |
| `assumption_unanchored` | `high` | pressuposto sem âncora |
| `verdict_self_reviewed` | `high` | veredito sem contexto fresco |
| `delivery_decomposition_absent` | `medium` | specs produzidas sem mapa (o estado anterior, agora nomeado) |
| `slice_outside_map` | `medium` | `/spec` invocado para fatia fora do mapa |
| `task_flag_global_scalar` | `medium` | flags por escalar global |
| `unit_nature_unlisted` | `medium` | `nature` fora do enum |

---

## Contraprova obrigatoria

O estado correto sai **calado**. Inventário com método declarado e comando re-executável, mapa em que toda unidade `core` cai em exatamente uma fatia com racional, ordem acíclica e veredito de contexto fresco **não emitem nada**. Projeto legado sem mapa emite **apenas** `delivery_decomposition_absent`, uma vez — e o `/spec` segue funcionando.

## Referencias

- `skills/delivery-decompose-method/SKILL.md`; `_core/DISTILLATION_PROTOCOL.md`; `schemas/sdd/delivery-cut-schema.md` (o gate); `agents/sdd/sdd-substrate.md` (o insumo); `_core/LENS_RELATION_MATRIX.md`; `_core/REOPENING_VOCABULARY_PROTOCOL.md` (unidade que volta para a onda); `schemas/modeling/wave-distillation-schema.md` (o molde, um andar acima).
