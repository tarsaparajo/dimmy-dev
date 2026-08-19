# Schema: core/stack-strategy/ — Stack Decision Dossier

**Tipo:** Schema canonico para artefatos materializados pelo agente `stack-strategy-writer` em `core/stack-strategy/`.
**Introduzido em:** v1.130.0
**Consumidor primario:** `stack-strategy-writer` (escritor); `/canonize`; apos canonizacao — **primarios** `architecture-gate` e `stack-gate` (entrada de evidencia, com finding `stack_strategy_canonical_not_consulted`); **lentes** 23 (Platform), 25 (Release), 19 (Cost), 22 (Systems) primarias; 3 (Data), 12 (Integrations), 21 (Harness) secundarias gated.
**Skill de metodologia:** `skills/stack-strategy-method/SKILL.md`.

---

## Natureza (o que distingue este artefato)

E o **dossie de evidencia que os gates decidem SOBRE** — nunca a decisao.

- **vs `/devops`:** aquele descreve a **postura de entrega** (como sobe, como opera); este monta a **evidencia** de quais materias servem aquela postura, com custo, maturidade e lock-in.
- **vs Architecture Gate:** aquele **congela a FORMA** (as 14 camadas de `STRATEGIC_ARCHITECTURAL_CHOICES`); este e materia. Slot que e na verdade escolha de forma vai para `form_slots_observed[]` como **observacao**.
- **vs Stack Gate:** aquele **congela a MATERIA** e escreve o ADR; este entrega o campo, a matriz e a recomendacao **com premissa**.
- **vs `/benchmark`:** aquele investiga o **mercado do produto** (concorrentes, cobranca, decupagem); este investiga o **mercado de tecnologia** (bibliotecas, servicos, custo). Compartilham a disciplina de fonte, nao o alvo.

---

## Anatomia da pasta

```
core/stack-strategy/
├── README.md                                        # stack_strategy_readme
├── _recon.md                                        # stack_strategy_recon (estavel)
├── {slot-id}/
│   └── stack-strategy-{run-id}/
│       └── _dossier.md                              # stack_strategy_dossier (imutavel)
└── _synthesis-{run-id}/
    └── _synthesis.md                                # stack_strategy_synthesis (imutavel)
```

---

## Header canonico

```yaml
---
core_artifact_id: "stack-strategy-{slot-id|synthesis}-{run-id}-{file_kind}-{nanoid-curto}"
canonical_topic: "stack_strategy"                    # remap stack-strategy -> stack_strategy (v1.130.0+)
file_kind: "stack_strategy_readme | stack_strategy_recon | stack_strategy_dossier | stack_strategy_synthesis"
strategy_run_id: "2026-08-19T14-32-09Z"
universe_source: []                                  # os substratos EFETIVAMENTE lidos — os que existem E os que nao
non_binding_upstream: true
immutable_run: true                                  # dossies e sintese; _recon e README sao estaveis
superseded_items: []
# --- so em stack_strategy_dossier ---
decision_slot:
  slot_id: "primary-persistence"
  title: "..."
  source_anchor: "core/data-vision/...#secao"        # a EXIGENCIA que justifica o slot
  layer_hint: "materia"                              # materia | forma_observada
candidates: []                                       # [{name, kind, notes}]
tradeoff_matrix_anchor: "#matriz-de-trade-off"
signal_inputs: []                                    # [{signal_origin, signal_class, content}] — origem PRESERVADA
open_decisions: []
deferred_axes: []
not_runnable_reason: null
# --- so em stack_strategy_synthesis ---
recommendations: []                                  # ver §Recomendacao
migration_postures: []                               # ver §Postura de migracao
form_slots_observed: []                              # escolhas de FORMA vistas — observacao, nao decisao
slots_enumerated: 0                                  # derived:from=_recon.md#targets
slots_with_dossier: 0                                # derived — as DUAS contagens
---
```

---

## O registro — `_recon.md`

Segue `_core/RECONNAISSANCE_PROTOCOL.md`. Catalogo de `kind` (**semente, nao gaiola**): `architecture_pattern_survey`, `dependency_inventory`, `library_candidates`, `maturity_check`, `cost_model`, `scale_posture`, `migration_path`, `lock_in_probe`, `operational_burden`, `compliance_constraint`, `team_fit`, `web_research`.

**Litmus do slot:** *uma escolha de materia precisa ser feita e ha mais de um caminho defensavel.* Se so existe um caminho, **nao e slot — e consequencia**; se a escolha nao muda custo, operacao nem o que da para fazer depois, e preferencia.

**`source_anchor` obrigatorio.** *Um slot sem exigencia que o justifique e uma tecnologia procurando um problema.*

---

## Recomendacao — a premissa nomeada

```yaml
recommendations:
  - slot_id: string
    candidate: string
    premise: string                 # a frase que, se cair, derruba a recomendacao junto
    premise_falsifier: string       # o que faria a premissa cair, e COMO se perceberia
    runner_up: string
    runner_up_premise: string       # sob que premissa ELE ganharia
    reversal_cost: low | medium | high | irreversible
    evidence_anchor: string
```

> **Uma recomendacao sem a premissa que a sustenta e um palpite com formatacao melhor** — e, pior, e **irreabrivel**: quando o mundo muda, ninguem sabe o que revisitar. Com a premissa declarada, o gate reabre **exatamente** o slot cuja premissa caiu (`_core/REOPENING_VOCABULARY_PROTOCOL.md`, `reason_for_revision: premise_ceased`), em vez de reabrir tudo ou nada.

---

## Postura de migracao — e os seams

```yaml
migration_postures:
  - slot_id: string
    start_with: string
    move_to: string
    trigger: string                 # a CONDICAO, nunca a data
    seams_required: [string]        # o que a FASE 1 precisa ter para a migracao nao ser reescrita
    cost_if_seam_absent: string
    seam_refs: []                   # seam_id do core/launch-strategy/ quando o seam ja existe la
```

**`seams_required` e o campo load-bearing.** *Uma postura de migracao sem os seams declarados nao e um plano: e uma intencao, e intencao nao sobrevive ao primeiro prazo. O custo de migrar depois e decidido hoje, quando ainda nao parece caro decidir errado.*

Seams aqui sao de **materia**; seams de **capacidade** sao do `/launch-strategy`. Referencia por `seam_id` — **nunca duplicacao**.

---

## Disciplina de fonte

Identica a `schemas/core/benchmark-artifact-schema.md`: `claim` + `source_url` + `observed_at` + `confidence`; afirmacao de ausencia com `absence_command` + `absence_universe_size` + `counter_test`.

> **Preco e maturidade envelhecem.** Um dossie de stack desatualizado nao erra com duvida: ele **decide errado com conviccao**, porque um numero escrito parece medido mesmo quando e lembrado.

---

## Regras de validacao

1. **Todo slot tem `source_anchor`.** Sem -> `stack_slot_unanchored` (`medium`).
2. **Nenhum vencedor coroado no dossie do slot** — a recomendacao mora na sintese. Violacao -> `stack_slot_premature_verdict` (`medium`).
3. **Toda recomendacao tem `premise` E `premise_falsifier`.** Sem -> `stack_recommendation_unpremised` (`high`).
4. **Toda `migration_posture` tem `seams_required` nao-vazio** ou a declaracao explicita de que nao ha migracao prevista. Sem -> `migration_posture_seamless` (`high`).
5. **Toda afirmacao sobre produto de terceiro tem `source_url` + `observed_at`.** Sem -> `stack_claim_unsourced` (`high`).
6. **`signal_inputs[]` preserva `signal_origin` e `signal_class`.** Sem -> `stack_signal_origin_lost` (`medium`).
7. **Escolha de FORMA nao vira slot** — vai para `form_slots_observed[]`. Violacao -> `stack_form_invasion` (`medium`).
8. **As duas contagens derivadas** (`slots_enumerated`, `slots_with_dossier`) com `derived:from=`.
9. **`not_runnable_reason` impede `delivered`.**
10. **Slots nomeados com termos de `core/ontology/`.**
11. **P15 / P17 / P19** — `fragment_axis: "## {dimensao}"`.

---

## Findings emitidos

| Finding | Severidade | Quando |
|---|---|---|
| `stack_recommendation_unpremised` | `high` | recomendacao sem premissa ou sem falsificador |
| `migration_posture_seamless` | `high` | postura de migracao sem seams declarados |
| `stack_claim_unsourced` | `high` | afirmacao sobre biblioteca/servico/preco sem fonte ou data |
| `stack_strategy_canonical_not_consulted` | `high` | dossie canonizado e **nao lido** pelo Architecture Gate ou pelo Stack Gate (registro C) |
| `stack_slot_unanchored` | `medium` | slot sem a exigencia que o justifica |
| `stack_slot_premature_verdict` | `medium` | vencedor coroado dentro do dossie do slot |
| `stack_signal_origin_lost` | `medium` | sinal irmao absorvido sem origem |
| `stack_form_invasion` | `medium` | escolha de forma tratada como slot de materia |
| `stack_strategy_absent_before_gate` | `low` | Stack Gate prestes a rodar sem dossie (irmao de ausencia) |

**`stack_strategy_canonical_not_consulted` e `high`, e nao `medium` como o do benchmark.** A razao e a consequencia: o dossie de mercado informa posicionamento e o erro se corrige na proxima iteracao; **o gate de stack congela a materia**, e uma decisao tomada sem o dossie que existia ao lado e uma decisao que sera desfeita a custo de migracao.

---

## Contraprova obrigatoria

O estado correto sai **calado**. Recomendacao com premissa e falsificador nao emite `stack_recommendation_unpremised`; postura com seams nao emite `migration_posture_seamless`; gate que leu o dossie canonizado nao emite `stack_strategy_canonical_not_consulted`.

## Referencias

- `skills/stack-strategy-method/SKILL.md`; `_core/RECONNAISSANCE_PROTOCOL.md`; `_core/ABSENCE_CLAIM_PROTOCOL.md`; `_core/REOPENING_VOCABULARY_PROTOCOL.md`; `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`; `_core/DERIVED_COUNTER_INVARIANT.md`; `schemas/core/benchmark-artifact-schema.md` (disciplina de fonte); `schemas/core/launch-strategy-artifact-schema.md` (os seams de capacidade).
