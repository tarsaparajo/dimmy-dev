# Schema: modeling/wave-N/_distillation/ — Wave Distillation

**Tipo:** Schema canonico para os artefatos materializados pelo agente `wave-distiller`.
**Introduzido em:** v1.133.0
**Localizacao (trunk):** `{slug}-brain/modeling/wave-{N}/_distillation/`
**Localizacao (branch):** `{slug}-brain/modeling/branches/{NNN}-{slug}/wave-{N}/_distillation/`
**Consumidores:** `decision-axes-gate` (o `_dag.md` fecha contra o inventario), os **32 agentes de lente** (passo 4-bis), `wave-reviewer` §5.1 (`coverage_gaps` passa a ter `universe_source`), `/wave-distill status`.
**Metodo:** `skills/wave-distill-method/SKILL.md`. **Doutrina:** `_core/DISTILLATION_PROTOCOL.md`. **Perfil por onda:** `_core/MODELING_PORTAL/waves/wave-{N}/intake-profile.md`.

---

## Natureza

E a **consolidacao nao-decisoria entre o briefing e a modelagem** — o analogo, uma fase acima, do que o `sdd-substrate` faz entre a modelagem e a spec. Ele **reune e enumera**; nao decide.

- **vs `_dag.md`:** aquele declara o denominador de **eixos** (catalogo do Portal); este declara o denominador de **alvos** (o briefing). Sao dois denominadores diferentes, e ate a v1.132.0 so um existia.
- **vs `wave-review`:** aquele revisa a **modelagem produzida**, depois; este declara a **cobertura esperada**, antes.
- **vs `briefing-radar`:** aquele avalia **9 dimensoes semanticas do briefing inteiro**, global e one-shot, e nao roteia por onda; este enumera **itens**, por onda.
- **vs as lentes (P3):** nao modela. Lacuna vira `open_question` ou `deferred_axes[]`.

---

## Anatomia

```
modeling/wave-{N}/_distillation/
├── _inventory.md        # wave_inventory  — o registro (mutavel, evolui de estado)
├── {target-id}.md       # wave_substrate  — um por alvo, nao-decisorio
└── _verdict.md          # wave_verdict    — o veredito + a revisao adversarial
```

---

## `_inventory.md` — o registro

```yaml
---
id: "wave-{N}-distillation"
type: wave_inventory
wave: {N}
active_track: { type: "trunk | branch", branch_slug: "... | null" }
distill_run_id: "2026-08-19T14-32-09Z"        # fs-safe
profile_ref: "_core/MODELING_PORTAL/waves/wave-{N}/intake-profile.md"
profile_version: "1.0.0"

# --- D1: o metodo da enumeracao ---
enumeration_method: model_proposed             # briefing em prosa nao e mecanicamente enumeravel
enumeration_crosscheck: "pass1=por secao; pass2=por gatilho do perfil"
universe_source: "briefing/briefing.md@{version}"
universe_size: 0                               # derived:from=targets[]

targets:
  - target_id: string                          # slug estavel — e o ENDERECO do alvo
    title: string
    source_anchor: string                      # path#secao onde foi lido
    read_in_full: boolean                      # D2 — nunca inferido por rotulo
    read_evidence: string | null
    crosscheck: both | pass1_only | pass2_only  # D1 — divergencia REGISTRADA, nao reconciliada
    classification:                             # D3 — enum FECHADO
      nature: string                            # do enum da ONDA (intake-profile §2)
      coupling: none | low | medium | high | total
      disposition: core | translate | concept | discard | already_covered
    already_covered_by: string | null           # obrigatorio quando `already_covered`
    concept_destination: string | null          # obrigatorio quando `concept`
    depends_on: [string]                        # D4 — target_id; a ordem REAL
    precedence_rule: string | null              # qual dos cinco principios justifica
    claimed_by_lenses: [string]                 # lens-NN desta onda que tocam o alvo
    also_in_waves: [integer]                    # onde mais este alvo aparece
    state: pending | in_progress | delivered | waived | extinct
    delivered_by: string | null
    waive_reason: string | null                 # obrigatorio quando `waived`
    extinct_reason: string | null

unclaimed_targets:                               # o que NENHUMA onda reivindica
  - title: string
    source_anchor: string
    reason: string

awaiting_gate: string | null                     # o id do gate quando suspenso
gate_decisions: []                               # [{target_id, decision, justification, decided_at}]
---
```

**`unclaimed_targets[]` nao e sobra.** Um conceito do briefing que nenhuma onda reivindica e um conceito que **a modelagem inteira vai ignorar** — e o silencio sobre ele e indistinguivel de nao existir. Finding: `briefing_target_unclaimed`.

**`already_covered` e o valor que mais trabalha.** Sem ele, *"esta onda nao modelou"* e *"outra ja modelou"* saem iguais no relatorio — e a primeira e um gap, a segunda e saude.

---

## `{target-id}.md` — o substrato

```yaml
---
id: "wave-{N}-substrate-{target-id}"
type: wave_substrate
wave: {N}
target_id: string
non_decisory: true                              # invariante: reune, NAO decide
consolidated_from: []                           # [{anchor, claim}] — toda afirmacao ancorada
lens_order: []                                  # lens-NN em ordem TOPOLOGICA (arestas intra-onda)
lens_contracts:                                 # o contrato entre lentes desta onda
  - from: "lens-01"
    to: "lens-04"
    keys: [string]                              # CHAVES, nunca prosa
    note: string
assumes_from_previous_waves: []                 # [{wave, anchor, assumption}]
open_questions: []                              # lacuna encontrada — NAO preenchida
deferred_axes: []                               # eixo de modelagem -> deferido ao DAG
launch_increment: string | null                 # quando core/launch-strategy/ canonizado
seam_refs: []                                   # os seam_id que sustentam o alvo, se diferido
---
```

**`lens_contracts[].keys` declara chaves.** *"Recebe os dados do usuario"* nao e contrato — e adivinhar na fronteira, que e onde os defeitos de integracao nascem. Os nomes vem de `core/ontology/`.

---

## `_verdict.md` — o veredito

```yaml
---
id: "wave-{N}-distillation-verdict"
type: wave_verdict
wave: {N}
reviewer_context: fresh                          # D6 — sem historico de autoria
verdicts: []                                     # [{target_id, verdict: aprovado|refazer, evidence}]
set_verdict: aprovado | refazer                  # reprovacao em QUALQUER alvo devolve o CONJUNTO
acceptance:
  coverage_closed: boolean                       # todo alvo delivered/waived-com-razao/extinct
  read_in_full_ratio: string                     # "N/M" — derivado
  relations_reciprocal: boolean
  unclaimed_resolved: boolean
targets_enumerated: 0                            # derived:from=_inventory.md#targets
targets_delivered: 0                             # derived — as DUAS contagens
# v1.145.0+ — D5: o controle de qualidade sobre quem inventaria.
# Obrigatorio quando o inventario foi produzido por MAIS DE UM trabalhador
# (fan-out por lote). `null` quando um so trabalhador inventariou.
sampling_audit:
  sample_ratio: string | null                    # a fracao relida pelo orquestrador ("5%" e a referencia)
  items_audited: integer                         # quantos itens a amostra cobriu — o denominador
  divergences: integer                           # em quantos auditor e inventario discordaram
  divergence_threshold: string                   # o limiar DECLARADO ANTES de auditar
  adjudication_ref: string | null                # a terceira leitura, quando a divergencia passou do limiar
  adjudication_outcome: auditor_wrong | inventory_wrong | split | null
  worker_contract_version: string                # v1, v2, ... — o contrato do trabalhador e VERSIONADO
---
```

---

## Regras de validacao

1. **`enumeration_method` declarado**, e `enumeration_crosscheck` preenchido quando `model_proposed`. Sem -> `enumeration_method_undeclared` (`high`).
2. **Os dois eixos do contra-cheque sao diferentes.** Iguais -> `crosscheck_same_axis` (`high`) — *confirma o criterio, nao o universo*.
3. **Todo alvo `delivered` tem `read_in_full: true`.** Sem -> `target_not_read_in_full` (`medium`).
4. **`nature` pertence ao enum do perfil daquela onda.** Fora -> `target_nature_unlisted` (`medium`).
5. **`depends_on` nao-vazio exige `precedence_rule`.** Sem -> `distillation_order_unrationalized` (`medium`).
6. **`waived` exige `waive_reason`; `concept` exige `concept_destination`; `already_covered` exige `already_covered_by`.**
7. **`depends_on` resolve** sem ciclo e sem referencia orfa. -> `target_dependency_broken` (`high`).
8. **O substrato nao decide.** Afirmacao sem `anchor` em `consolidated_from[]` -> `substrate_unanchored_claim` (`high`).
9. **`lens_contracts[].keys` nao-vazio** quando ha aresta entre as duas lentes. Sem -> `lens_contract_prose_only` (`medium`).
10. **`lens_order` e topologica** pelas arestas intra-onda da matriz. Fora de ordem -> `lens_order_violates_matrix` (`medium`).
11. **O veredito existe e tem `reviewer_context: fresh`.** Sem -> `verdict_self_reviewed` (`high`).
12. **As duas contagens derivadas** com `derived:from=`.
13. **P15 / P17 / P19** — `fragment_axis: "## {classe de nature}"`.
14. **Auditoria por amostragem calibrada (D5, v1.145.0+).** Quando o inventario foi produzido por **mais de um trabalhador**, `sampling_audit` e obrigatorio (nao-null) com `divergence_threshold` **declarado antes de auditar**. Divergencia acima do limiar **sem** `adjudication_ref` -> `audit_uncalibrated` (`high`). *A auditoria pode estar errada, e a divergencia nao se resolve por autoridade do auditor*: abre-se uma terceira leitura que aplica a taxonomia **literalmente** e conta acertos de cada lado. **Um auditor com criterio ligeiramente diferente reprova tudo, e "tudo reprovado" e indistinguivel de "o inventario esta ruim"** — a adjudicacao e o que separa os dois, e o limiar declarado antes e o que impede que ele seja escolhido depois de ver o resultado. O `worker_contract_version` fica arquivado com a rodada, porque uma auditoria so e comparavel contra o contrato sob o qual o lote foi produzido.

---

## Findings emitidos

| Finding | Severidade | Quando |
|---|---|---|
| `enumeration_method_undeclared` | `high` | registro sem metodo de enumeracao |
| `crosscheck_same_axis` | `high` | as duas passadas usaram o mesmo eixo |
| `verdict_self_reviewed` | `high` | veredito sem contexto fresco |
| `substrate_unanchored_claim` | `high` | afirmacao consolidada sem ancora |
| `audit_uncalibrated` | `high` | auditoria por amostragem com divergencia acima do limiar declarado e **sem adjudicacao registrada** (D5, v1.145.0+) |
| `target_dependency_broken` | `high` | `depends_on` com ciclo ou orfao |
| `wave_distillation_absent` | `medium` | a onda modelou sem inventario (o estado anterior do plugin, agora nomeado) |
| `briefing_target_unclaimed` | `medium` | conceito do briefing que nenhuma onda reivindica |
| `target_not_read_in_full` | `medium` | alvo entregue sem leitura integral |
| `target_nature_unlisted` | `medium` | `nature` fora do enum do perfil |
| `distillation_order_unrationalized` | `medium` | dependencia sem principio de precedencia |
| `lens_contract_prose_only` | `medium` | contrato entre lentes sem chaves |
| `lens_order_violates_matrix` | `medium` | ordem das lentes contraria as arestas intra-onda |
| `crosscheck_divergence_high` | `low` | proporcao alta de `pass1_only` — achado **sobre o perfil**, nao sobre o projeto |

---

## Contraprova obrigatoria

O estado correto sai **calado**. Inventario com metodo declarado, eixos diferentes, leitura integral e veredito de contexto fresco **nao emite nada**. **(v1.145.0+)** Auditoria com divergencia **abaixo** do limiar sai calada; auditoria acima do limiar **com** adjudicacao registrada sai calada; e inventario de **um so trabalhador** nao e cobrado (`sampling_audit: null` e valido) — *o controle existe para o fan-out, e cobra-lo fora dele seria ruido em toda onda pequena*. Uma onda que legitimamente nao tem aresta intra-onda **nao emite** `lens_order_violates_matrix` — ausencia de aresta e informacao, nao lacuna.

## Referencias

- `skills/wave-distill-method/SKILL.md`; `_core/DISTILLATION_PROTOCOL.md`; `_core/RECONNAISSANCE_PROTOCOL.md`; `_core/LENS_RELATION_MATRIX.md`; `_core/ONTOLOGY_PROTOCOL.md`; `agents/sdd/sdd-substrate.md` (o precedente nao-decisorio); `schemas/gates/decision-axes-gate-schema.md` (o outro denominador).
